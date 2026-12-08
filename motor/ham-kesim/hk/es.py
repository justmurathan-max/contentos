# es.py: kameraları (ve varsa ayrı mikrofon kaydını) ana kameraya eşler. Önce ses zarfıyla kaba kayma, sonra dosya boyunca 12 noktada
# GCC-PHAT ile ince kayma ve saat farkı (eğim). Kural: ana kameranın zamanı t için diğerinin zamanı = t - (c + k*t).
# 25 Kasım hattının es.py (kaba) ve es2.py (ince) betiklerinden alındı.
# Parçalı kamera (5 Ara 2026): ana olmayan, birden çok ardışık dosyalı kamera (kayıt arada durmuş olabilir) dosya dosya eşlenir; her dosyanın
# doğrusu ayrı. Bu eşleme eslem_parcali.json'a yazılır, eslem.json değişmez (aralık aşaması ona bağlı; kesim yeniden hesaplanmasın diye).
import os, wave, json
import numpy as np
from numpy.fft import rfft, irfft
from .ortak import jyaz, joku, parmak
from .wavio import oku_mono_f32

SR = 16000


def oku(p):
    return oku_mono_f32(p)[0]


def zarf(x, sr=16000, hz=500):
    k = sr // hz; n = len(x) // k * k; return np.abs(x[:n]).reshape(-1, k).mean(1)


def kaba(a, b, sr=500):
    """b'nin a'ya göre gecikmesi (sn): a[t] ~ b[t - d] => d"""
    a = a - a.mean(); b = b - b.mean(); n = 1
    while n < len(a) + len(b): n *= 2
    c = irfft(rfft(a, n) * np.conj(rfft(b, n)), n)
    i = int(np.argmax(c)); d = i if i < n // 2 else i - n
    return d / sr, float(c[i] / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))


def gcc(A, B, maxlag):
    n = 1
    while n < len(A) + len(B): n *= 2
    X = rfft(A, n) * np.conj(rfft(B, n)); X /= np.abs(X) + 1e-9
    c = irfft(X, n); c = np.concatenate((c[-maxlag:], c[:maxlag + 1]))
    i = int(np.argmax(c))
    if 0 < i < len(c) - 1:
        y0, y1, y2 = c[i - 1], c[i], c[i + 1]; ds = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2 + 1e-12)
    else: ds = 0.0
    return i - maxlag + ds, float(c[i] / (np.median(np.abs(c)) + 1e-9))


def olc(ana, x):
    """ana ve x 16 kHz mono. Dönen: c (sn), k (eğim), noktalar, artık (ms)."""
    d0, tepe = kaba(zarf(ana), zarf(x)); L = 30.0; pts = []
    bas = max(5.0, d0 + 5.0); son = min(len(ana) / SR, len(x) / SR + d0) - L - 5
    if son <= bas: raise RuntimeError('ortak kayıt çok kısa, eşleme yapılamadı')
    for t0 in np.linspace(bas, son, 12):
        A = ana[int(t0 * SR):int((t0 + L) * SR)]
        b0 = int((t0 - d0 - 1.0) * SR); B = x[max(0, b0):int((t0 - d0 + L + 1.0) * SR)]
        lag, guc = gcc(A, B, int(1.5 * SR))
        pts.append((round(float(t0), 1), round(t0 - max(0, b0) / SR + lag / SR, 5), round(guc, 1)))
    t = np.array([p[0] for p in pts]); dd = np.array([p[1] for p in pts]); g = np.array([p[2] for p in pts])
    iyi = g > 8
    if iyi.sum() < 4: raise RuntimeError(f'eşleme zayıf: yalnız {int(iyi.sum())} nokta güvenilir (güç {g.tolist()})')
    k, c = np.polyfit(t[iyi], dd[iyi], 1); art = dd[iyi] - (k * t[iyi] + c)
    return dict(c=round(float(c), 5), k=round(float(k), 10), egim_ppm=round(float(k) * 1e6, 2), kaba=round(d0, 3), tepe_kaba=round(tepe, 3),
                noktalar=pts, artik_ms=[round(float(a) * 1000, 1) for a in art], guvenilir=int(iyi.sum()))


def kaba_sonra(ana, x, alt, sr=500):
    """x'in ana içindeki yeri (sn), yalnız alt saniyesinden sonrası aranır (dosyalar çekim sırasıyla). Dönen: (d, tepe)"""
    A = zarf(ana[int(max(0.0, alt) * SR):]); B = zarf(x)
    a = A - A.mean(); b = B - B.mean(); n = 1
    while n < len(a) + len(b): n *= 2
    c = irfft(rfft(a, n) * np.conj(rfft(b, n)), n)[:max(1, len(a) - len(b) // 2)]   # yalnız artı gecikme: x alt'tan sonra başlar
    i = int(np.argmax(c))
    return max(0.0, alt) + i / sr, float(c[i] / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))


def ince(ana, x, d0, L=None, n=12):
    """kaba yer d0 (ana zamanında x'in başı) etrafında GCC-PHAT; olc gibi: x'in zamanı = t - (c + k t)."""
    sure = len(x) / SR; L = L or min(30.0, max(6.0, sure / 4)); pts = []
    bas = d0 + 1.5; son = d0 + sure - L - 1.5
    if son <= bas: raise RuntimeError(f'dosya eşleme için çok kısa ({sure:.1f} sn)')
    for t0 in np.linspace(bas, son, n):
        A = ana[int(t0 * SR):int((t0 + L) * SR)]
        if len(A) < int(L * SR): continue
        b0 = int((t0 - d0 - 1.0) * SR); B = x[max(0, b0):int((t0 - d0 + L + 1.0) * SR)]
        lag, guc = gcc(A, B, int(1.5 * SR))
        pts.append((round(float(t0), 2), round(t0 - max(0, b0) / SR + lag / SR, 5), round(guc, 1)))
    t = np.array([p[0] for p in pts]); dd = np.array([p[1] for p in pts]); g = np.array([p[2] for p in pts])
    iyi = g > 8
    if iyi.sum() < 4: raise RuntimeError(f'eşleme zayıf: yalnız {int(iyi.sum())} nokta güvenilir (güç {g.tolist()})')
    for _ in range(2):                                    # aykırı noktaları at (aynı cümlenin başka okunuşuna kayan pencere)
        k, c = np.polyfit(t[iyi], dd[iyi], 1); r = dd - (k * t + c)
        yeni = iyi & (np.abs(r) < max(0.004, 3 * np.std(r[iyi])))
        if yeni.sum() < 4 or (yeni == iyi).all(): break
        iyi = yeni
    k, c = np.polyfit(t[iyi], dd[iyi], 1); art = dd[iyi] - (k * t[iyi] + c)
    return dict(c=round(float(c), 5), k=round(float(k), 10), egim_ppm=round(float(k) * 1e6, 2), noktalar=pts,
                artik_ms=[round(float(a) * 1000, 1) for a in art], guvenilir=int(iyi.sum()))


def parcali_mi(v, kam):
    return kam['ad'] != v.ana['ad'] and len(kam['yollar']) > 1


def olc_parcali(v, kam, ana):
    """parçalı kameranın dosyalarını tek tek ana kameraya eşler. Her dosya: kameranın birleşik zamanı = t - (c + k t), t0 ≤ t < t1."""
    x = oku(v.ses16(kam['ad'])); V = (joku(v.ses_bilgi(kam['ad'])) or {}).get('video') or {}
    fn, fd = V['fn'], V['fd']; pr = V.get('parcalar')
    if not pr: raise RuntimeError(f"{kam['etiket']}: dosya sınırları yok (ses aşaması yeniden çalışmalı)")
    out = []; alt = 0.0
    for p in pr:
        y0 = p['ilk'] * fd / fn; L = p['kare'] * fd / fn
        xs = x[int(round(y0 * SR)):int(round((y0 + L) * SR))]
        d0, tepe = kaba_sonra(ana, xs, alt - 5.0)
        r = ince(ana, xs, d0)
        c = r['c'] - y0; k = r['k']                        # birleşik zamana: y0 + (t - (c_ + k t)) = t - ((c_ - y0) + k t)
        t0 = (y0 + c) / (1 - k); t1 = (y0 + L + c) / (1 - k)
        en = max(abs(a) for a in r['artik_ms'])
        if en > 20: raise RuntimeError(f"{p['dosya']}: eşleme tutarsız (artık en çok {en:.1f} ms)")
        out.append(dict(dosya=p['dosya'], ilk=p['ilk'], kare=p['kare'], c=round(c, 5), k=r['k'], egim_ppm=r['egim_ppm'], t0=round(t0, 4), t1=round(t1, 4),
                        kaba=round(d0, 3), tepe_kaba=round(tepe, 3), guvenilir=r['guvenilir'], artik_ms=r['artik_ms']))
        alt = t1
    return dict(fn=fn, fd=fd, kare=V['kare'], parcalar=out)


def olc_cikis(ana, x, pen=20.0, adim=10.0):
    """çıkış sesinin (ayrı kayıt) ana kameraya parça parça eşlenmesi (5 Ara 2026). Kayıt cihazı arada örnek atlayabilir (1-video'nun Rode
    kaydında bir sessiz arada 85 ms): kayma 10 sn'de bir ölçülür, 15 ms'den büyük kalıcı sıçramada yeni parça başlar, sınır aradaki en uzun
    sessizliğin ortasına konur. Her parça: çıkış sesinin zamanı = t - (c + k t), t0 ≤ t < t1 (ana kameranın zamanı)."""
    sure = len(x) / SR
    d0, tepe = kaba(zarf(ana), zarf(x))
    pts = []
    for tr in np.arange(2.0, sure - pen - 2.0, adim):
        B = x[int(tr * SR):int((tr + pen) * SR)]
        if np.sqrt((B ** 2).mean()) < 0.004: continue
        a0 = d0 + tr - 1.5
        if a0 < 0 or (a0 + pen + 3.0) * SR > len(ana): continue
        A = ana[int(a0 * SR):int((a0 + pen + 3.0) * SR)]
        lag, g = gcc(A, B, int(3.0 * SR))
        if g > 12: pts.append((tr, a0 + lag / SR - tr, g))          # ana zamanı = kayıt zamanı + kayma
    if len(pts) < 6: raise RuntimeError(f'çıkış sesi eşlenemedi: yalnız {len(pts)} güvenilir pencere')
    T = np.array([p[0] for p in pts]); D = np.array([p[1] for p in pts])
    med = np.array([np.median(D[max(0, i - 3):i + 4]) for i in range(len(D))])
    T, D = T[np.abs(D - med) < 0.010], D[np.abs(D - med) < 0.010]
    # parçalara böl: kalıcı sıçrama (sonraki iki nokta da yeni düzeyde)
    kes = [0]
    for i in range(1, len(D)):
        ref = np.median(D[max(kes[-1], i - 5):i])
        yeni = D[i:min(i + 3, len(D))]
        if len(yeni) >= 2 and abs(np.median(yeni) - ref) > 0.015 and abs(D[i] - ref) > 0.015 and np.ptp(yeni) < 0.015: kes.append(i)
    kes.append(len(D))
    zar = np.sqrt(np.convolve(x.astype(np.float64) ** 2, np.ones(SR // 10) / (SR // 10), mode='same'))   # 0,1 sn'lik enerji
    out = []
    for j in range(len(kes) - 1):
        t, d = T[kes[j]:kes[j + 1]], D[kes[j]:kes[j + 1]]
        if len(t) >= 3:
            k, c0 = np.polyfit(t, d, 1); m = np.ones(len(t), bool)
            for _ in range(2):
                r = d - (k * t + c0); m = np.abs(r) < max(0.004, 3 * np.std(r[m]))
                if m.sum() >= 3: k, c0 = np.polyfit(t[m], d[m], 1)
            r = (d - (k * t + c0))[m]
        else: k, c0, r = 0.0, float(np.median(d)), d - np.median(d)
        out.append(dict(c0=float(c0), k=float(k), a=float(t[0]), b=float(t[-1]), n=int(len(t)), artik_ms=round(float(np.abs(r).max()) * 1000, 1),
                        sapma_ms=round(float(np.std(r)) * 1000, 2)))
    sinir = [0.0]
    for p0, p1 in zip(out, out[1:]):                       # sınır: iki parçanın son ve ilk ölçümü arasındaki en sessiz yerin ortası
        lo, hi = int((p0['b'] + pen) * SR), int(p1['a'] * SR)
        if hi <= lo: sinir.append((p0['b'] + pen + p1['a']) / 2); continue
        seg = zar[lo:hi] < max(0.004, np.percentile(zar[lo:hi], 20) * 1.5)
        en, bas, cur = 0, lo, None
        for i, sv in enumerate(seg):
            if sv and cur is None: cur = i
            if (not sv or i == len(seg) - 1) and cur is not None:
                if i - cur > en: en, bas = i - cur, lo + cur
                cur = None
        sinir.append((bas + en / 2) / SR if en else (lo + hi) / 2 / SR)
    sinir.append(sure)
    P = []
    for j, p in enumerate(out):                            # ana zamanı t = tr (1 + k) + c0  →  tr = t - (c + k' t)
        k, c0 = p['k'], p['c0']; kk = k / (1 + k); c = c0 / (1 + k)
        a0, a1 = sinir[j], sinir[j + 1]
        P.append(dict(c=round(c, 6), k=round(kk, 10), egim_ppm=round(k * 1e6, 2), kayit0=round(a0, 3), kayit1=round(a1, 3),
                      t0=round(a0 * (1 + k) + c0, 4), t1=round(a1 * (1 + k) + c0, 4), nokta=p['n'], artik_ms=p['artik_ms'], sapma_ms=p['sapma_ms']))
    return dict(kaba=round(d0, 3), tepe_kaba=round(tepe, 3), parcalar=P)


def hizali_yaz(v, x, c, k):
    """ayrı mikrofon kaydını ana kameranın zamanına taşır (16 kHz): çıkış[t] = x[t - (c + k t)]."""
    n = len(oku(v.ses16(v.ana['ad'])))
    t = np.arange(n, dtype=np.float64) / SR; src = (t - (c + k * t)) * SR
    y = np.interp(src, np.arange(len(x)), x, left=0.0, right=0.0)
    y = np.clip(np.round(y * 32768), -32768, 32767).astype('<i2')
    tmp = v.zaman16() + '.yazilir.wav'
    with wave.open(tmp, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
    os.replace(tmp, v.zaman16())


def girdiler(v):
    return [v.ses16(k['ad']) for k in v.kameralar] + ([v.ayri16()] if v.ses_dosya else []) + [v.ana['ad']] + ([v.cikis16()] if v.cikis_dosya else [])


def calis(v, butce):
    out = {'ana': v.ana['ad'], 'kural': 'ana kameranın zamanı t için diğerinin zamanı = t - (c + k*t)', 'kameralar': {}, 'ses': None}
    ana = oku(v.ses16(v.ana['ad'])); msg = []; parc = {}
    out['kameralar'][v.ana['ad']] = dict(c=0.0, k=0.0)
    for kam in v.digerleri():
        if parcali_mi(v, kam):
            r = olc_parcali(v, kam, ana); parc[kam['ad']] = r
            msg.append(f"{kam['etiket']}: {len(r['parcalar'])} dosya ayrı ayrı eşlendi; " + ', '.join(
                f"{p['dosya']} {p['t0']:.2f}–{p['t1']:.2f} sn (artık en çok {max(abs(a) for a in p['artik_ms']):.1f} ms)" for p in r['parcalar']))
            continue
        r = olc(ana, oku(v.ses16(kam['ad']))); out['kameralar'][kam['ad']] = r
        msg.append(f"{kam['etiket']}: kayma {r['c']:.3f} sn, saat farkı {r['egim_ppm']:.2f} ppm, artık en çok {max(abs(a) for a in r['artik_ms']):.1f} ms")
    if v.ses_dosya:
        x = oku(v.ayri16()); r = olc(ana, x); out['ses'] = dict(r, kaynak='ayri')
        hizali_yaz(v, x, r['c'], r['k'])
        msg.append(f"ayrı ses: kayma {r['c']:.3f} sn, {r['egim_ppm']:.2f} ppm, artık en çok {max(abs(a) for a in r['artik_ms']):.1f} ms")
    else:
        sk = v.ses_kamera; out['ses'] = dict(out['kameralar'][sk], kaynak=sk)
    jyaz(v.i('eslem.json'), out)
    pc = v.i('eslem_cikis.json')
    if v.cikis_dosya:
        r = olc_cikis(ana, oku(v.cikis16()))
        jyaz(pc, dict(r, kural='ana kameranın zamanı t (t0 ≤ t < t1) için çıkış sesinin zamanı = t - (c + k*t)', kaynak=v.cikis_dosya))
        msg.append('çıkış sesi: ' + ', '.join(f"{p['t0']:.1f}–{p['t1']:.1f} sn (sapma {p['sapma_ms']:.1f} ms, en çok {p['artik_ms']:.1f})" for p in r['parcalar']))
    elif os.path.exists(pc): os.replace(pc, v.i('eski_eslem_cikis.json'))
    pp = v.i('eslem_parcali.json')
    if parc: jyaz(pp, {'kural': 'ana kameranın zamanı t (t0 ≤ t < t1) için kameranın birleşik zamanı = t - (c + k*t); dosya dışı siyah', 'kameralar': parc})
    elif os.path.exists(pp): os.replace(pp, v.i('eski_eslem_parcali.json'))
    return 'tamam', '; '.join(msg) or 'tek kaynak, eşleme gerekmedi'
