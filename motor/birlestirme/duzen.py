# duzen.py: slaytın ekrandaki yeri ve geçişleri. Masterclass yerleşiminin (duzen2.py, 22 Kasım) genel hali.
#   split      Berk'in sütunu solda (%40, keskin kenar), slayt alanı sağda. Düz zeminli slayt alanın genişliğine oturur; üstte ve altta
#              kalan boşluk slaydın ilk ve son satırıyla dolar. («bant»lı slayt: en çok «zoom» kadar yakınlaşır, yatay kırpılır, koyu bant.)
#   tam ekran  slayt bütün kareyi kaplar.
# Slayt izi: [{'f': giriş karesi, 'dosya': yol, 'tur': geçiş}], f artan. Geçiş türleri (masterclass ölçüleri):
#   A2  yeni slayt: kesme + yumuşak oturma (1,03 → 1; 0,35 sn), cümle anında başlar
#   B2  yerinde değişim (aynı slaydın sonraki adımı): yumuşak beliriş (0,20 sn), değişim anını ortalar
#   B3  slayta ekleme: yalnız eklenen öğe 14 px aşağıdan kayarak belirir (0,35 sn)
#   A3  çapraz geçiş (0,50 sn)
#   yok kesme
# Çıktı YUV 4:2:0 (BT.709, sınırlı aralık): durağan slaydın düzlemleri bir kez hesaplanır, geçiş kareleri kare kare.
import numpy as np

TUR = {'A2': (.35, True), 'A3': (.50, False), 'B2': (.20, False), 'B3': (.35, False)}       # ad -> (süre sn, cümle anında mı başlar)
ZEMIN = (10, 8, 7)


def bezier(p1x, p1y, p2x, p2y):
    def f(x):
        x = min(1.0, max(0.0, x)); lo, hi = 0.0, 1.0
        for _ in range(40):
            s = (lo + hi) / 2
            if 3 * (1 - s) ** 2 * s * p1x + 3 * (1 - s) * s * s * p2x + s ** 3 < x: lo = s
            else: hi = s
        s = (lo + hi) / 2
        return 3 * (1 - s) ** 2 * s * p1y + 3 * (1 - s) * s * s * p2y + s ** 3
    return f


IMZA, KOLAY = bezier(.45, 0, .1, 1), bezier(.333, 0, .667, 1)
def ss(t): t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)
def u8(x): return np.clip(x + .5, 0, 255).astype(np.uint8)


def rgb_yuv(a):
    """RGB (H, W, 3; 0–255) -> Y (H, W), U, V (H/2, W/2): BT.709, sınırlı aralık; kroma yatayda sola yaslı (1 2 1)/4, dikeyde ikili ortalama."""
    a = a.astype(np.float32); R, G, B = a[..., 0], a[..., 1], a[..., 2]
    Yl = 0.2126 * R + 0.7152 * G + 0.0722 * B

    def alt(C):
        Cp = np.pad(C, ((0, 0), (1, 1)), mode='edge'); h = (Cp[:, :-2] + 2 * Cp[:, 1:-1] + Cp[:, 2:]) * 0.25
        h = h[:, 0::2]; return (h[0::2] + h[1::2]) * 0.5
    return (u8(16 + Yl * (219 / 255)), u8(alt(128 + (B - Yl) * (224 / 255 / 1.8556))), u8(alt(128 + (R - Yl) * (224 / 255 / 1.5748))))


def donustur(img, z=1.0, cx=0.0, cy=0.0, dy=0.0):
    if z != 1 or dy:
        import cv2
        M = np.array([[z, 0, cx - z * cx], [0, z, cy - z * cy + dy]], np.float32)
        img = cv2.warpAffine(img, M, (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return img


class Duzen:
    def __init__(self, slaytlar, W, H, fps, oran=0.40, onbellek=4):
        self.FW, self.FH, self.fps = W, H, fps
        self.W = int(round(W * oran / 4)) * 4                   # Berk'in sütunu (kroma için de çift)
        self.AW = W - self.W                                    # slayt alanı
        self.S = slaytlar; self.kare = np.array([s['f'] for s in slaytlar])
        self.onb = onbellek; self._a = {}
        self.sure = {t: max(2, int(round(d * fps))) for t, (d, _) in TUR.items()}

    # ---- slaydın alanı
    def alan_kur(self, img, s):
        """slayt alanı (FH x AW x 3, float32)."""
        from PIL import Image
        FH, AW = self.FH, self.AW; iw, ih = img.size
        if s.get('bant'):
            z = float(s.get('zoom', 1.0)); cx = float(s.get('cx', iw / 2))
            sc = AW / iw * z; wz, hz = int(round(iw * sc)), int(round(ih * sc))
            r = np.asarray(img.resize((wz, hz), Image.LANCZOS))
            x = int(round(cx * sc - AW / 2)); x = min(max(0, x), wz - AW)
            a = np.empty((FH, AW, 3), np.uint8); a[:] = ZEMIN
            hz_ = min(hz, FH); y = (FH - hz_) // 2; ky = (hz - hz_) // 2; a[y:y + hz_] = r[ky:ky + hz_, x:x + AW]
        else:
            sh = min(FH, int(round(AW * ih / iw))); y0 = (FH - sh) // 2
            r = np.asarray(img.resize((AW, sh), Image.LANCZOS))
            a = np.empty((FH, AW, 3), np.uint8); a[y0:y0 + sh] = r; a[:y0] = r[0:1]; a[y0 + sh:] = r[-1:]
        return a.astype(np.float32)

    def veri(self, i, tam):
        key = (i, tam)
        if key not in self._a:
            from PIL import Image
            img = Image.open(self.S[i]['dosya']).convert('RGB')
            if tam:
                A = np.asarray(img.resize((self.FW, self.FH), Image.LANCZOS) if img.size != (self.FW, self.FH) else img).astype(np.float32)
            else:
                A = self.alan_kur(img, self.S[i])
            self._a[key] = dict(A=A, yuv=rgb_yuv(A))
            for k in [k for k in self._a if abs(k[0] - i) > self.onb]: del self._a[k]
        return self._a[key]

    # ---- hangi karede ne var
    def sira(self, n):
        return max(0, int(np.searchsorted(self.kare, n, side='right')) - 1)

    def durum(self, n):
        """(slayt,) durağan ya da (önceki, sonraki, tür, ilerleme 0–1) geçiş."""
        i = self.sira(n)
        if i + 1 < len(self.S):
            t = self.S[i + 1].get('tur')
            if t and not TUR[t][1]:
                d = self.sure[t]; ns = self.S[i + 1]['f'] - d // 2
                if n >= ns: return (i, i + 1, t, (n - ns + .5) / d)
        t = self.S[i].get('tur')
        if t and i > 0:
            d = self.sure[t]; n0 = self.S[i]['f']
            if TUR[t][1]:
                if n < n0 + d: return (i - 1, i, t, (n - n0) / d)
            else:
                ns = n0 - d // 2
                if n < ns + d: return (i - 1, i, t, (n - ns + .5) / d)
        return (i,)

    def gecis(self, i0, i1, tur, P, tam):
        v0, v1 = self.veri(i0, tam), self.veri(i1, tam)
        h, w = v1['A'].shape[:2]
        if tur == 'A2': return donustur(v1['A'], 1 + .03 * (1 - IMZA(P)), w / 2, h / 2)
        if tur == 'B3':
            e, a = IMZA(P), ss(P / .7)
            return v0['A'] + a * donustur(v1['A'] - v0['A'], dy=14 * self.FH / 1080 * (1 - e))
        if tur in ('B2', 'A3'):
            wt = KOLAY(P); return v0['A'] * (1 - wt) + v1['A'] * wt
        raise ValueError(tur)

    def _yuv(self, n, tam):
        d = self.durum(n)
        if len(d) == 1: return self.veri(d[0], tam)['yuv']
        return rgb_yuv(self.gecis(*d, tam))

    def alan_yuv(self, n): return self._yuv(n, False)          # split: slayt alanı (FH x AW)
    def tam_yuv(self, n): return self._yuv(n, True)            # tam ekran (FH x FW)

    def gorunen(self, a, b):
        """[a, b) karelerinde görünen slaytların sırası (geçişte önceki de)."""
        i0 = max(0, self.sira(a) - 1); i1 = self.sira(b - 1) + 1
        return list(range(i0, min(len(self.S), i1 + 1)))
