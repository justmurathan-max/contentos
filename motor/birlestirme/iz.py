# iz.py: Berk'in yüzünü izler (YuNet). Split sütununun Berk'i izlemesi ve Berk şeridinin sabit noktası (yakınlaşmanın merkezi) için.
# Kaynak 960x540'a küçültülüp her `ADIM` plan karesinde bir bakılır; sonuç kurgu/birlestir_is/iz_<kamera>.json'da birikir.
# Seçim: yüz bir önceki yerine en yakın adaydır (perdedeki fotoğraf ya da seyirci başka yüz olarak görünebilir); kesim birleşiminde
# ve kayıptan sonra boyu o güne kadarki ortancaya en yakın aday alınır. Çekim (iki kesim arası) içinde yol yumuşatılır, kesimde sıçrar.
import os, sys, math, json, subprocess
import numpy as np

_KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _KOK not in sys.path: sys.path.insert(0, _KOK)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak.ortak import joku, jyaz, vsync0                      # noqa: E402

MODEL = os.path.join(_KOK, 'ortak', 'model', 'yunet.onnx')
GW, GH, ADIM = 960, 540, 5


def kare_no(m, oran):
    return m if oran is None else int(math.floor((m + 0.5) * oran))


def ornekle(kaynak, bilgi, oran, f0, f1, adim=ADIM):
    """[f0, f1) aralığından her `adim` plan karesinde bir (plan karesi, 960x540 BGR görüntü) üretir."""
    fs = bilgi['fn'] / bilgi['fd']; n0 = kare_no(f0, oran)
    K = adim if oran is None else max(1, int(round(adim * oran)))
    n1 = kare_no(f1 - 1, oran); M = (n1 - n0) // K + 1
    import berk
    ara, sec = berk.ilk_kare(bilgi, n0)                          # ilk kareyi arama değil karenin zamanı seçer
    cmd = ['ffmpeg', '-v', 'error'] + ara + ['-i', kaynak, '-map', '0:v:0', '-vf',
           f"{sec},select='not(mod(n\\,{K}))',scale={GW}:{GH}:flags=area,format=bgr24"] + vsync0() + ['-frames:v', str(M), '-f', 'rawvideo', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=GW * GH * 3 * 2)
    try:
        for j in range(M):
            b = p.stdout.read(GW * GH * 3)
            if len(b) < GW * GH * 3: break
            n = n0 + j * K
            m = n if oran is None else int(math.floor(n / oran + 1e-6))
            yield m, np.frombuffer(b, np.uint8).reshape(GH, GW, 3)
    finally:
        p.kill(); p.wait()


def bul(kaynak, bilgi, oran, f0, f1, adim=ADIM, esik=0.6):
    """örnek karelerdeki bütün yüz adayları: [(plan karesi, [[cx, cy, w, h, skor], ...])], kaynak pikseliyle."""
    import cv2
    det = cv2.FaceDetectorYN.create(MODEL, '', (GW, GH), esik, 0.3, 50)
    kx, ky = bilgi['IW'] / GW, bilgi['IH'] / GH; out = []
    for m, g in ornekle(kaynak, bilgi, oran, f0, f1, adim):
        r = det.detect(g)[1]
        a = [] if r is None else [[round(float((x + w / 2) * kx), 1), round(float((y + h / 2) * ky), 1), round(float(w * kx), 1), round(float(h * ky), 1),
                                   round(float(s), 3)] for x, y, w, h, *_, s in r]
        out.append((m, a))
    return out


def sec(adaylar, kesimler, onceki=None):
    """her örnekte Berk'in yüzünü seçer. adaylar: [(m, [[cx, cy, w, h, skor]...])]. Dönüş: {m: [cx, cy, w, h, skor] ya da None}."""
    iz = {}; son = None; son_m = None; kayip = 0; boylar = [] if onceki is None else list(onceki); bakilan = None
    for m, A in adaylar:
        # yeni çekim: arada kesim birleşimi var, ya da bakılan aralıklar arasında boşluk var (iz parça parça birikir)
        yeni = son is not None and (any(son_m < c <= m for c in kesimler) or (bakilan is not None and m - bakilan > 3 * ADIM))
        bakilan = m
        ort = float(np.median(boylar)) if boylar else None
        A = [a for a in A if a[4] >= 0.6]
        sec_ = None
        if A:
            if son is None or yeni or kayip > 12:
                if ort is None: sec_ = max(A, key=lambda a: a[4])
                else:
                    uy = [a for a in A if 0.6 <= a[2] / ort <= 1.6] or A
                    yak = (lambda a: abs(math.log(a[2] / ort)) + (0 if son is None else 0.15 * math.hypot(a[0] - son[0], a[1] - son[1]) / ort))
                    sec_ = min(uy, key=yak)
            else:
                yaricap = min(5.0, 1.2 + 0.5 * kayip) * son[2]
                uy = [a for a in A if math.hypot(a[0] - son[0], a[1] - son[1]) <= yaricap and 0.6 <= a[2] / son[2] <= 1.6]
                if uy: sec_ = min(uy, key=lambda a: math.hypot(a[0] - son[0], a[1] - son[1]))
        iz[m] = sec_
        if sec_ is None: kayip += 1
        else: son, son_m, kayip = sec_, m, 0; boylar.append(sec_[2])
        if son_m is None: son_m = m
    return iz


def yol(iz, kesimler, f0, f1, fps, sigma_sn=0.7):
    """izden kare kare yumuşak yol: (cx, cy, w) dizileri, [f0, f1). Çekim içinde yumuşatılır; kesim birleşiminde sıçrar."""
    N = f1 - f0; cx = np.zeros(N); cy = np.zeros(N); w = np.zeros(N)
    sinir = [f0] + [c for c in sorted(kesimler) if f0 < c < f1] + [f1]
    ms = sorted(m for m, v in iz.items() if v is not None)
    hepsi = np.array([[m] + iz[m][:3] for m in ms], dtype=np.float64) if ms else np.zeros((0, 4))
    sg = max(1.0, sigma_sn * fps); r = int(3 * sg); g = np.exp(-0.5 * (np.arange(-r, r + 1) / sg) ** 2); g /= g.sum()
    for a, b in zip(sinir[:-1], sinir[1:]):
        S = hepsi[(hepsi[:, 0] >= a) & (hepsi[:, 0] < b)] if len(hepsi) else hepsi
        if len(S) == 0:                                       # çekimde yüz hiç bulunmadı: en yakın örnek, o da yoksa kadrajın ortası
            if len(hepsi): S = hepsi[[int(np.argmin(np.abs(hepsi[:, 0] - (a + b) / 2)))]]
            else: cx[a - f0:b - f0] = np.nan; cy[a - f0:b - f0] = np.nan; w[a - f0:b - f0] = np.nan; continue
        t = np.arange(a, b)
        for hedef, kol in ((cx, 1), (cy, 2), (w, 3)):
            v = np.interp(t, S[:, 0], S[:, kol])
            if len(v) > 2:
                vp = np.pad(v, r, mode='edge'); v = np.convolve(vp, g, mode='valid')
            hedef[a - f0:b - f0] = v
    return cx, cy, w


class Iz:
    """bir kameranın izi: dosyada birikir, eksik aralık istenince hesaplanır."""
    def __init__(self, dosya, kaynak, bilgi, oran, kaynak_parmak):
        self.dosya, self.kaynak, self.bilgi, self.oran = dosya, kaynak, bilgi, oran
        d = joku(dosya) or {}
        if d.get('kaynak') != kaynak_parmak or d.get('adim') != ADIM: d = dict(kaynak=kaynak_parmak, adim=ADIM, araliklar=[], adaylar={})
        self.d = d

    def eksik(self, f0, f1):
        """[f0, f1) içinde henüz bakılmamış aralıklar."""
        out = []; a = f0
        for x, y in sorted(self.d['araliklar']):
            if y <= a: continue
            if x >= f1: break
            if x > a: out.append((a, min(x, f1)))
            a = max(a, y)
        if a < f1: out.append((a, f1))
        return out

    def hazirla(self, f0, f1, butce=None, parca=1800):
        """eksik aralıkları bulur (bütçe yeterse). Dönüş: hepsi hazır mı."""
        for a, b in self.eksik(f0, f1):
            x = a
            while x < b:
                y = min(b, x + parca)
                if butce is not None and not butce.yeter(8 + (y - x) / 40): return False
                for m, A in bul(self.kaynak, self.bilgi, self.oran, x, y): self.d['adaylar'][str(m)] = A
                self.d['araliklar'] = _birlestir(self.d['araliklar'] + [[x, y]]); jyaz(self.dosya, self.d, girinti=None); x = y
        return True

    def sec(self, kesimler):
        A = sorted((int(m), a) for m, a in self.d['adaylar'].items())
        return sec(A, kesimler)


def _birlestir(L):
    out = []
    for a, b in sorted(L):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
