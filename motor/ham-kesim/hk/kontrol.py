# kontrol.py: çıktının kare denetimi. Örnek noktalarda çıktının karelerini kaynakta beklenen karelerle karşılaştırır (kayma 0 olmalı) ve
# iki kamerada aynı anların hareket izini karşılaştırır (kamera kayması 0 olmalı). 25 Kasım hattının kare_matris.py ve kontrol_es2.py'sinden.
# 5 Ara 2026: kare kayması 384x216'da; beklenen karenin farkı en iyiden kaynağın ardışık kare farkının yarısından az fazlaysa kayma 0 sayılır
# (durgun sahnede yanlış alarm, 1-video 21658. kare); hareket izi
# ana kameranın zamanıyla ve kare hızıyla okunur (parçalı, başka kare hızlı kamera), kameranın siyah kaldığı pencere atlanır.
import os, json, subprocess
import numpy as np
from .ortak import joku, vsync0, yol_coz
from .cizim import Is, konum, _yuvarla


def _kareler(p, f, n, fn, fd, w=192, h=108):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.6f' % (max(0.0, f - 0.5) * fd / fn), '-i', p] + vsync0() +
                         ['-frames:v', str(n), '-vf', f'scale={w}:{h},format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.uint8).reshape(-1, h, w).astype(np.float32)


def kare_kayma(jb, N0, K=6):
    fn, fd = jb['fn'], jb['fd']
    def kaynak(N):
        acc = 0
        for s in jb['spans']:
            if N < acc + s['n']: return (s['f'] + N - acc) if s['k'] == 'src' else None
            acc += s['n']
    f0 = kaynak(N0)
    if f0 is None or f0 < 4: return None
    yol, lf, son = konum(jb, f0)                      # ardışık dosyalarda f0'ın dosyası (2 Ara 2026)
    if lf < 4 or f0 + K + 4 > son or any(kaynak(N0 + i) != f0 + i for i in range(K)): return None   # dosya ya da ek sınırına çok yakın
    o = _kareler(jb['out'], N0, K, fn, fd, 384, 216); s = _kareler(yol, lf - 4, K + 8, fn, fd, 384, 216)
    esik = 0.5 * float(np.median([np.abs(s[q + 1] - s[q]).mean() for q in range(len(s) - 1)]))   # kaynağın ardışık kare farkının yarısı
    out = []
    for i in range(len(o)):
        if kaynak(N0 + i) is None: continue
        d = [float(np.abs(o[i] - x).mean()) for x in s]; j = int(np.argmin(d)); je = kaynak(N0 + i) - (f0 - 4)
        if 0 <= je < len(d) and d[je] - d[j] <= max(esik, 0.05): out.append(0); continue   # beklenen kare en iyiden ayırt edilemiyor (durgun sahne)
        out.append((f0 - 4 + j) - kaynak(N0 + i))
    return out


def _kareler_t(p, t, n, fn, fd, w, h):
    """p'nin t. saniyesinden n kare, fn/fd kare hızına çevrilerek (başka kare hızlı kamera ana kameranın hızında okunur)"""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.6f' % t, '-i', p, '-frames:v', str(n), '-vf', f'fps={fn}/{fd},scale={w}:{h},format=gray',
                          '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.uint8).reshape(-1, h, w).astype(np.float32)


def kaynakli_mi(jb, a, b):
    """jb'nin [a, b) çıktı kareleri hep kaynaktan mı (siyah değil)"""
    acc = 0
    for s in jb['spans']:
        if acc < b and a < acc + s['n'] and s['k'] != 'src': return False
        acc += s['n']
    return True


def tutarli_kayma(r):
    """gerçek kayma bütün karelerde aynı yöndedir ([1, 1, 1, 1, 1, 1]); durgun ya da yinelenen karede dağınık çıkar ([0, -1, -2, -3, 0, 0]).
    Sorun: sıfır olmayan en sık kayma karelerin en az K-1'inde (5 Ara 2026)."""
    nz = [x for x in r if x != 0]
    if not nz: return False
    en = max(set(nz), key=nz.count)
    return nz.count(en) >= max(1, len(r) - 1)


def hareket_kayma_ms(ja, jb, N, n=300):
    """başka kare hızlı kamera: iki çıktının hareket izi kendi kare hızlarında okunur, kesim zamanında 5 ms'lik ızgaraya taşınır ve
    ±200 ms içinde kaydırılarak karşılaştırılır. Dönen: (en iyi kayma ms, korelasyon)"""
    def iz(j, F0, F1):
        x = _kareler(j['out'], F0, F1 - F0, j['fn'], j['fd'], 96, 54); d = np.abs(np.diff(x, axis=0)).mean((1, 2))
        return (F0 + 1 + np.arange(len(d))) * j['fd'] / j['fn'], d          # fark, ikinci karenin anına
    ta, a = iz(ja, N, N + n)
    tb, b = iz(jb, _yuvarla(N, ja['fn'], ja['fd'], jb['fn'], jb['fd']), _yuvarla(N + n, ja['fn'], ja['fd'], jb['fn'], jb['fd']))
    g = np.arange(max(ta[0], tb[0]) + 0.25, min(ta[-1], tb[-1]) - 0.25, 0.005)
    A = np.interp(g, ta, a); A = (A - A.mean()) / (A.std() + 1e-9); r = {}
    for L in range(-40, 41):
        B = np.interp(g + L * 0.005, tb, b); B = (B - B.mean()) / (B.std() + 1e-9); r[L * 5] = float((A * B).mean())
    best = max(r, key=r.get); return best, r[best]


def hareket_kayma(ja, jb, N, n=300):
    fn, fd = ja['fn'], ja['fd']
    def iz(p):
        x = _kareler(p, N, n, fn, fd, 96, 54); return np.abs(np.diff(x, axis=0)).mean((1, 2))
    a = iz(ja['out']); b = iz(jb['out']); m = min(len(a), len(b)); a, b = a[:m], b[:m]; r = {}
    for L in range(-6, 7):
        x = a[max(0, L):m + min(0, L)]; y = b[max(0, -L):m - max(0, L)]; r[L] = float(np.corrcoef(x, y)[0, 1])
    best = max(r, key=r.get); return best, r[best]


def girdiler(v):
    out = []
    for kam in v.kameralar:
        jb = joku(v.i(f"cizim_{kam['ad']}/job.json"))
        out.append(yol_coz(jb['out']) if jb else None); out.append(v.i(f"cizim_{kam['ad']}/idx.json"))   # çıktının yolu bu ortamda (Mac VM'inde de aynı parmak)
    return out


def calis(v, butce):
    satir = []; sorun = []; jobs = {}
    for kam in v.kameralar:
        I = Is(v.i(f"cizim_{kam['ad']}")); jb = I.job(); ix = joku(f'{I.SD}/idx.json')
        if not ix or not ix.get('done'): return 'bekliyor', f"{kam['etiket']} çıktısı bitmedi"
        jobs[kam['ad']] = jb; tot = ix['nframes']
        for N0 in (int(tot * 0.1), int(tot * 0.5), int(tot * 0.9)):
            r = kare_kayma(jb, N0)
            if r is None: continue
            satir.append(f"{kam['etiket']} kare {N0}: kayma {r}")
            if tutarli_kayma(r): sorun.append(f"{kam['etiket']} {N0}. karede {r}")
    ana = v.ana['ad']
    for kam in v.digerleri():
        ja, jo = jobs[ana], jobs[kam['ad']]; acc = 0; pen = []
        for s in ja['spans']:
            if s['n'] >= 450: pen.append(acc + (s['n'] - 300) // 2)
            acc += s['n']
        if (jo['fn'], jo['fd']) != (ja['fn'], ja['fd']):   # başka kare hızlı kamera: pencere onun karelerinde de kaynaktan olmalı
            pen = [N for N in pen if kaynakli_mi(jo, _yuvarla(N, ja['fn'], ja['fd'], jo['fn'], jo['fd']), _yuvarla(N + 300, ja['fn'], ja['fd'], jo['fn'], jo['fd']))]
        pen = pen[::max(1, len(pen) // 6)][:6]
        for N in pen:
            if not butce.yeter(25): break
            if (jo['fn'], jo['fd']) != (ja['fn'], ja['fd']):
                ms, r = hareket_kayma_ms(ja, jo, N)
                satir.append(f"{kam['etiket']} ↔ {v.ana['etiket']} pencere {N}: en iyi kayma {ms:+d} ms (korelasyon {r:.2f})")
                if abs(ms) > 25 and r > 0.5: sorun.append(f"{kam['etiket']} {N}. karede {ms:+d} ms kayıyor")
                continue
            best, r = hareket_kayma(ja, jo, N)
            satir.append(f"{kam['etiket']} ↔ {v.ana['etiket']} pencere {N}: en iyi kayma {best:+d} kare (korelasyon {r:.2f})")
            if best != 0 and r > 0.5: sorun.append(f"{kam['etiket']} {N}. karede {best:+d} kare kayıyor")
    open(v.i('kontrol.txt'), 'w').write('\n'.join(satir + (['SORUN: ' + s for s in sorun] or ['sorun yok'])))
    return 'tamam', ('kare denetimi temiz' if not sorun else 'SORUN: ' + '; '.join(sorun))
