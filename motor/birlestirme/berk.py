# berk.py: kameradan parça çizer. Dört tür parça:
#   şerit   Berk tam ekran: kesilmiş (ya da renkli) videodan kamera eğrisiyle (ortak/kamera.py) kadraj, alt piksel hassasiyetiyle.
#           Kendini Eğit ilk 5 dk'nın berk_serit2.py'sinin genel hali: 4K'dan 1080p'de aynı kareyi verir.
#   split   Berk solda sütunda (kadraj yüzü izler), slayt sağda (duzen.py). Masterclass yerleşiminin (duzen2.py, ciz2.py) genel hali.
#   slayt   slayt tam ekran (duzen.py; kamera yok).
#   yank    yan kadraj: Berk yüzü izlenerek sağa alınır, sol taraf kararır; üstüne yan metin katmanı biner (liste ya da kitin paneli).
# Renk dönüşümü yok: kameranın YUV düzlemleri olduğu gibi taşınır (kaynak tam aralıktaysa yalnız aralık TV'ye çevrilir).
# Küçültürken (a < 1) luma ve kroma s kat örneklenip alan ortalamasıyla küçültülür (kenar titremesi olmasın); büyütürken (a ≥ 1)
# doğrudan kübik. Kroma konumu (yatayda sola yaslı, dikeyde ortalı) hesaba katılır.
# Kaynağın kare hızı plandan farklıysa (CapCut 29,97'yi 60 kare/sn dışa aktarıyor) plan karesi kaynakta kare_no ile bulunur.
# Parça kısa tutulur (varsayılan 10 sn): Mac VM'inin 180 sn'lik çağrısında biter; yarıda kalan parça geçici klasörde kalır.
import os, sys, math, json, time, shutil, subprocess
import numpy as np

_KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _KOK not in sys.path: sys.path.insert(0, _KOK)
from ortak import kamera as K                                         # noqa: E402
from ortak.ortak import tmp_klasoru, vsync0                           # noqa: E402


def cv():
    import cv2                                                          # Kurulum: opencv-python-headless
    return cv2


def kaynak_bilgisi(yol):
    """genişlik, yükseklik, kare hızı (pay, payda), piksel biçimi, aralık, kare sayısı (başlıktan)."""
    j = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
        'stream=width,height,r_frame_rate,avg_frame_rate,pix_fmt,color_range,color_space,nb_frames,duration,start_time:format=duration,start_time',
        '-of', 'json', yol]))
    r = j['streams'][0]
    fn, fd = (int(x) for x in r['r_frame_rate'].split('/'))
    if str(r.get('nb_frames', '')).isdigit(): n = int(r['nb_frames'])
    elif os.path.getsize(yol) < 300_000_000: n = kare_say(yol)                 # webm gibi başlığında kare sayısı olmayan küçük dosya
    else: n = int(round(float(r.get('duration') or j.get('format', {}).get('duration') or 0) * fn / fd))
    def sn(x):
        try: return float(x)
        except (TypeError, ValueError): return 0.0
    return dict(IW=int(r['width']), IH=int(r['height']), fn=fn, fd=fd, pix_fmt=r.get('pix_fmt'), aralik=r.get('color_range') or 'tv',
                renk=r.get('color_space'), kare=n, bas=sn(r.get('start_time')), dosya_bas=sn(j.get('format', {}).get('start_time')))


def kaydir(bilgi, kare):
    """kaynağın ilk `kare` karesini atlatır: plan karesi 0, kaynağın kare. karesine düşer. Kare zamanı (bas) kayar, kare sayısı azalır;
    okuma (ilk_kare) ve yüz izi (iz.ornekle) zamanı bas'tan sayar. 30 Kas 2026: 7 Yapay Zekâ İşi'nin yan renkli dosyası iki katı uzun."""
    if not kare: return bilgi
    fs = bilgi['fn'] / bilgi['fd']
    return dict(bilgi, bas=bilgi.get('bas', 0.0) + kare / fs, kare=bilgi['kare'] - kare, kaydirma=kare)


def kare_say(yol):
    try:
        return int(subprocess.check_output(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                                            'stream=nb_read_packets', '-of', 'csv=p=0', yol]).decode().strip().strip(','))
    except Exception:
        return -1


def kare_no(m, oran):
    """plan karesi m'nin kaynaktaki karesi. oran: kaynağın kare hızı / planın kare hızı (aynıysa None).
    Kaynak planın katı hızla dışa aktarıldıysa her plan karesi kaynakta 2-3 kez yinelenir. CapCut'ın 60 kare/sn dosyasında n. kare
    planın round(n / oran). karesidir (27 Kas ölçümü: 7 beceri ön ve yan renkli; m = 452 → n 904, 905; m = 500 → 1000, 1001, 1002).
    floor((m + 0,5)·oran) bu kuralda grubun son karesi, «son kareyi tut» kuralında (n. kare = floor(n / oran)) grubun ilk karesidir:
    ikisinde de doğru kareyi verir (ölçüm: başta, ortada ve sonda 235'te 235)."""
    return m if oran is None else int(math.floor((m + 0.5) * oran))


def ornekleme(z0, W, IW):
    """videonun tamamı için sabit örnekleme katı: en geniş kadrajda küçültme varsa s ≥ 2 (alan ortalaması), yoksa 1 (kübik)."""
    a = z0 * W / IW
    return 1 if a >= 1 - 1e-9 else int(math.ceil(1 / a - 1e-9))


def matrisler(z, k, IW, IH, W, H, s):
    """şeridin dönüşümü: çıkış = M · kaynak (piksel merkezleri tam sayıda). s = 2 iken berk_serit2.py'deki işlemlerin aynısı."""
    a = z * (W / IW)
    x0, y0 = K.kadraj(z, k, IW, IH)
    return _matris(a, x0, y0, s)


def _matris(a, x0, y0, s):
    """kaynakta sol üst köşesi (x0, y0) olan kadrajı a ölçeğiyle çıkışa taşıyan luma ve kroma matrisleri."""
    bx, by = a * (0.5 - x0) - 0.5, a * (0.5 - y0) - 0.5
    My = np.float32([[s * a, 0, s * bx + (s - 1) / 2], [0, s * a, s * by + (s - 1) / 2]])
    Mc = np.float32([[s * a, 0, (s / 2) * bx + (s - 1) / 2], [0, s * a, (s / 2) * by + (s / 4) * a + ((s - 1) / 2 - s / 4)]])
    return My, Mc


def kes(ham, IW, IH, My, Mc, W, H, s):
    """bir kaynak karesinden (yuv420p baytları) W×H kadraj: (Y, U, V) düzlemleri."""
    cv2 = cv()
    ny, nc = IW * IH, (IW // 2) * (IH // 2)
    Y = np.frombuffer(ham, np.uint8, ny, 0).reshape(IH, IW)
    U = np.frombuffer(ham, np.uint8, nc, ny).reshape(IH // 2, IW // 2)
    V = np.frombuffer(ham, np.uint8, nc, ny + nc).reshape(IH // 2, IW // 2)
    if s == 1:
        Yo = cv2.warpAffine(Y, My, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        Uo = cv2.warpAffine(U, Mc, (W // 2, H // 2), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        Vo = cv2.warpAffine(V, Mc, (W // 2, H // 2), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    else:
        Yo = cv2.resize(cv2.warpAffine(Y, My, (s * W, s * H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), (W, H),
                        interpolation=cv2.INTER_AREA)
        Uo = cv2.resize(cv2.warpAffine(U, Mc, (s * W // 2, s * H // 2), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE),
                        (W // 2, H // 2), interpolation=cv2.INTER_AREA)
        Vo = cv2.resize(cv2.warpAffine(V, Mc, (s * W // 2, s * H // 2), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE),
                        (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    return Yo, Uo, Vo


def ilk_kare(bilgi, n0):
    """kaynağın n0. karesinden okumaya başlatan ffmpeg girdileri: (arama, süzgeç). Arama yarım saniye erken yapılır, ilk kareyi kendi
    zamanı (pts) seçer. Aramaya güvenilmez: açık GOP'lu HEVC'de (CapCut'ın dosyası) bir anahtar kareden 1-2 kare öncesine yapılan arama
    o anahtar kareye düşer ve aradaki kareler gelmez (27 Kas: 7 beceri ön, 4955. kare yerine 4956'dan başladı; parça bir kare kaydı)."""
    fs = bilgi['fn'] / bilgi['fd']
    esik = bilgi.get('bas', 0.0) + (n0 - 0.3) / fs                       # n0. kareden hemen önce, dosyanın kendi zamanıyla
    ara = esik - bilgi.get('dosya_bas', 0.0) - max(0.5, 12 / fs)
    return (['-ss', f'{ara:.4f}'] if ara > 0 else []) + ['-copyts'], f"select='gte(t\\,{esik:.6f})'"


class Okuyucu:
    """kaynaktan [m0, m0 + n) plan karelerini sırayla verir (yuv420p baytları)."""
    def __init__(self, kaynak, bilgi, m0, n, oran=None):
        self.IW, self.IH, self.oran, self.m = bilgi['IW'], bilgi['IH'], oran, m0
        self.nb = self.IW * self.IH + 2 * (self.IW // 2) * (self.IH // 2)
        if oran is None: n0, adet, self.n = m0, n, None
        else:
            n0, n1 = kare_no(m0, oran), kare_no(m0 + n - 1, oran); adet, self.n = n1 - n0 + 1, n0
        ara, sec = ilk_kare(bilgi, n0)
        if bilgi.get('aralik') in ('pc', 'jpeg'): sec += ',scale=in_range=pc:out_range=tv'
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error'] + ara + ['-i', kaynak, '-map', '0:v:0', '-vf', sec, '-frames:v', str(adet)] +
                                  vsync0() + ['-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE, bufsize=self.IW * self.IH * 3)

    def oku(self):
        """sıradaki plan karesi; kaynak bittiyse None."""
        if self.oran is None:
            b = self.p.stdout.read(self.nb)
        else:
            hedef = kare_no(self.m, self.oran)
            while True:
                b = self.p.stdout.read(self.nb)
                if len(b) < self.nb or self.n == hedef: break
                self.n += 1
            self.n += 1
        self.m += 1
        return b if len(b) == self.nb else None

    def kapat(self):
        self.p.kill(); self.p.wait()


def kodlayici_ara(W, H, fps_str, G, crf, cikti):
    return ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}', '-r', fps_str,
            '-color_range', 'tv', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf), '-g', str(G),
            '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709',
            '-color_trc', 'bt709', '-movflags', '+faststart', cikti]


def _yaz(kareler, n, W, H, fn, fd, cikti, crf):
    """kareler: (Y, U, V) üreten yineleyici. Parçayı geçici klasörde kodlar, tam ise yerine taşır. Dönüş: (yazılan kare, süre sn)."""
    fps = fn / fd; fps_str = f'{fn}/{fd}' if fd != 1 else str(fn); G = int(round(2 * fps))
    gec = os.path.join(tmp_klasoru(), 'birlestirme'); os.makedirs(gec, exist_ok=True)
    gecici = os.path.join(gec, f'{os.getpid()}_{os.path.basename(cikti)}')
    t0 = time.time(); yazilan = 0
    yaz = subprocess.Popen(kodlayici_ara(W, H, fps_str, G, crf, gecici), stdin=subprocess.PIPE)
    try:
        for Yo, Uo, Vo in kareler:
            yaz.stdin.write(Yo.tobytes()); yaz.stdin.write(Uo.tobytes()); yaz.stdin.write(Vo.tobytes())
            yazilan += 1
    finally:
        try: yaz.stdin.close()
        except BrokenPipeError: pass
        yaz.wait()
    if yazilan == n and yaz.returncode == 0 and kare_say(gecici) == n:
        os.makedirs(os.path.dirname(os.path.abspath(cikti)), exist_ok=True)
        shutil.move(gecici, cikti + '.yazilir.mp4'); os.replace(cikti + '.yazilir.mp4', cikti)
        return yazilan, time.time() - t0
    if os.path.exists(gecici): os.remove(gecici)
    return yazilan, time.time() - t0


def ciz(kaynak, bilgi, p, kam, zoomlar, W, H, cikti, crf=14, oran=None, fps=None):
    """Berk şeridi. p: {'s0', 'f0', 'f1'}: şerit s0'da başladı, parça çıkışın [f0, f1) kareleri (plan karesi).
    kam: kamera ayarı (K.ayar). zoomlar: [[a, b), ...]. fps: planın (pay, payda) kare hızı; verilmezse kaynağınki."""
    IW, IH = bilgi['IW'], bilgi['IH']; fn, fd = fps or (bilgi['fn'], bilgi['fd'])
    s0, f0, f1 = p['s0'], p['f0'], p['f1']; n = f1 - f0
    s = ornekleme(kam['z0'], W, IW)
    oku = Okuyucu(kaynak, bilgi, f0, n, oran)

    def kareler():
        for i in range(n):
            ham = oku.oku()
            if ham is None: break
            z = K.olcek(f0 + i, s0, zoomlar, fn / fd, kam)
            My, Mc = matrisler(z, kam, IW, IH, W, H, s)
            yield kes(ham, IW, IH, My, Mc, W, H, s)
    try: return _yaz(kareler(), n, W, H, fn, fd, cikti, crf)
    finally: oku.kapat()


def split_kadraj(cx, cy, z, IW, IH, Wc, H, yuz_y=0.30):
    """split sütununun kaynaktaki kadrajı: ölçek a ve sol üst köşe. z = 1 sütun kaynağın bütün yüksekliğini gösterir; z > 1 yakınlaşır
    ve yüz sütunun üstten yuz_y oranında durur. Yüz yatayda ortadadır; kadraj kaynağın dışına taşmaz."""
    a = z * H / IH; cw, ch = Wc / a, H / a
    x0 = min(max(0.0, cx - cw / 2), IW - cw); y0 = min(max(0.0, cy - yuz_y * ch), IH - ch)
    return a, x0, y0


def ciz_split(kaynak, bilgi, f0, f1, yol, z, duzen, W, H, cikti, crf=14, oran=None, fps=None, yuz_y=0.30):
    """Berk solda, slayt sağda. yol(f) -> (cx, cy): yüzün kaynaktaki yeri (yumuşatılmış). duzen: duzen.Duzen."""
    IW, IH = bilgi['IW'], bilgi['IH']; fn, fd = fps or (bilgi['fn'], bilgi['fd']); n = f1 - f0
    Wc = duzen.W; a0 = z * H / IH; s = 1 if a0 >= 1 - 1e-9 else int(math.ceil(1 / a0 - 1e-9))
    oku = Okuyucu(kaynak, bilgi, f0, n, oran)

    def kareler():
        Y = np.empty((H, W), np.uint8); U = np.empty((H // 2, W // 2), np.uint8); V = np.empty((H // 2, W // 2), np.uint8)
        for i in range(n):
            ham = oku.oku()
            if ham is None: break
            cx, cy = yol(f0 + i)
            a, x0, y0 = split_kadraj(cx, cy, z, IW, IH, Wc, H, yuz_y)
            My, Mc = _matris(a, x0, y0, s)
            Y[:, :Wc], U[:, :Wc // 2], V[:, :Wc // 2] = kes(ham, IW, IH, My, Mc, Wc, H, s)
            Y[:, Wc:], U[:, Wc // 2:], V[:, Wc // 2:] = duzen.alan_yuv(f0 + i)
            yield Y, U, V
    try: return _yaz(kareler(), n, W, H, fn, fd, cikti, crf)
    finally: oku.kapat()


def egri(p, x1, x2):
    """cubic-bezier(x1, 0, x2, 1): Ajan hattının kamera rampaları (kamera_plan2.py) ve yan metin kitinin imza eğrisi."""
    p = min(1.0, max(0.0, p)); lo, hi = 0.0, 1.0
    for _ in range(40):
        t = (lo + hi) / 2
        if 3 * (1 - t) ** 2 * t * x1 + 3 * (1 - t) * t * t * x2 + t ** 3 < p: lo = t
        else: hi = t
    t = (lo + hi) / 2
    return 3 * (1 - t) * t * t + t ** 3


def sol_maskesi(W, duz=None):
    """yan metinde sol tarafın kararması. Varsayılan Ajan'ınki (kurgu_mac.py): sol kenarda tam, genişliğin %64'ünde biter (koyu stüdyo).
    duz = (a, b): genişliğin a oranına kadar tam, b oranında biter (aydınlık zeminde yazının arkası düz kararsın diye)."""
    x = np.arange(W, dtype=np.float32)
    if duz:
        t = np.clip((x - duz[0] * W) / max(1.0, (duz[1] - duz[0]) * W), 0, 1); return 1.0 - t * t * (3 - 2 * t)
    return np.clip(1.0 - x / (W * 0.64), 0, 1) ** 1.3


def ciz_kadraj(kaynak, bilgi, f0, f1, kadraj, W, H, cikti, crf=14, oran=None, fps=None, sol_duz=None):
    """serbest kadrajlı kamera parçası (yan kadraj: Berk sağda, sol taraf metne ayrılır).
    kadraj(f) -> (a, x0, y0, sol): ölçek, kadrajın kaynaktaki sol üst köşesi, sol tarafın kararması (0–1)."""
    IW, IH = bilgi['IW'], bilgi['IH']; fn, fd = fps or (bilgi['fn'], bilgi['fd']); n = f1 - f0
    oku = Okuyucu(kaynak, bilgi, f0, n, oran)
    my = sol_maskesi(W, sol_duz)[None, :]; mc = sol_maskesi(W, sol_duz)[None, 0::2]

    def kareler():
        for i in range(n):
            ham = oku.oku()
            if ham is None: break
            a, x0, y0, sol = kadraj(f0 + i)
            s = 1 if a >= 1 - 1e-9 else int(math.ceil(1 / a - 1e-9))
            My, Mc = _matris(a, x0, y0, s)
            Y, U, V = kes(ham, IW, IH, My, Mc, W, H, s)
            if sol > 1e-4:
                Y = np.clip(16.0 + (Y.astype(np.float32) - 16.0) * (1.0 - sol * my) + 0.5, 0, 255).astype(np.uint8)
                U = np.clip(128.0 + (U.astype(np.float32) - 128.0) * (1.0 - sol * mc) + 0.5, 0, 255).astype(np.uint8)
                V = np.clip(128.0 + (V.astype(np.float32) - 128.0) * (1.0 - sol * mc) + 0.5, 0, 255).astype(np.uint8)
            yield Y, U, V
    try: return _yaz(kareler(), n, W, H, fn, fd, cikti, crf)
    finally: oku.kapat()


def ciz_slayt(f0, f1, duzen, W, H, fn, fd, cikti, crf=14):
    """slayt tam ekran: [f0, f1) kareleri."""
    return _yaz((duzen.tam_yuv(f) for f in range(f0, f1)), f1 - f0, W, H, fn, fd, cikti, crf)


if __name__ == '__main__':      # deneme: berk.py KAYNAK CIKTI S0 F0 F1 [--zoom A,B ...] [--4k] [--px .. --py .. --z0 ..]
    a = sys.argv[1:]
    kay, cik, s0, f0, f1 = a[0], a[1], int(a[2]), int(a[3]), int(a[4])
    zl = [[int(x) for x in a[i + 1].split(',')] for i in range(len(a)) if a[i] == '--zoom']
    ka = K.ayar({o[2:]: float(a[i + 1]) for i, o in enumerate(a) if o in ('--px', '--py', '--z0')})
    b = kaynak_bilgisi(kay); W, H = (3840, 2160) if '--4k' in a else (1920, 1080)
    print(ciz(kay, b, dict(s0=s0, f0=f0, f1=f1), ka, zl, W, H, cik))
