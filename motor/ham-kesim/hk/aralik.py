# aralik.py: atılan kelimelerden, ses zarfına oturan kesim aralıklarını kurar (ana kameranın kareleriyle) ve kamera eşlemesini ekler.
# Kurallar (ContentOS ham kesim + masterclass notları): kesim sessizlikte ve kare sınırında; ek yerinde konuşma bitişinden sonra 0,18 sn,
# sonraki konuşmadan önce 0,27 sn (en az 80/120 ms); tutulan konuşmanın içinde cümle sonunda 0,7 (enerjiyle 0,9) sn'yi aşan sessizlik 0,45 sn'ye,
# cümle içinde 1,0 sn'yi aşan duraksama 0,5 sn'ye iner; kısa kelime aralarına dokunulmaz; atılan kısımda konuşma düzeyinde ses varsa kısaltılmaz.
# 25 Kasım hattının aralik.py'si ve disa.py'si ile aynı algoritma; kare hızı kaynaktan okunur.
import os, json, bisect
import numpy as np
from . import kelime as K
from .ortak import joku, jyaz


def hesapla(v):
    fn, fd, ana_kare, _w, _h = v.kare_bilgisi(v.ana['ad']); FPS = fn / fd
    W = K.load(v.k('dokum_ham.jsonl')); _kr = joku(v.k('kesim_karar.json')); drop = {int(k) for k in _kr['drop']}
    ATZ = _kr.get('atzaman', []); TTZ = _kr.get('tutzaman', [])
    E = K.env(v.zaman16()); T = len(E) / 100.0; D = K.kaydirma(E)   # gürültü tabanına göre sessizlik eşiklerinin kayması (2 Ara 2026)
    POST, PRE = 0.18, 0.27; MINPOST, MINPRE = 0.08, 0.12

    def act_mask():
        loud = E > K.THR + D; m = loud.copy(); i = 0; n = len(m)
        while i < n:
            if loud[i]:
                j = i
                while j < n and loud[j]: j += 1
                if j - i <= 8 and E[i:j].max() <= -20: m[i:j] = False      # dudak sesi, tık
                i = j
            else: i += 1
        return m
    A = act_mask()
    _ak = []; _i = 0
    while _i < len(A):
        if A[_i]:
            _j = _i
            while _j < len(A) and A[_j]: _j += 1
            if _ak and _i - _ak[-1][1] < 5: _ak[-1][1] = _j
            else: _ak.append([_i, _j])
            _i = _j
        else: _i += 1
    AK = np.array(_ak, dtype=float) / 100.0

    def baslangic(w, alt):
        c = [r for r in AK if r[0] <= w['s'] + 0.3 and r[1] >= w['s'] - 0.05 and r[1] > alt]
        return max(alt, c[0][0]) if c else max(alt, w['s'] - 0.04)
    def bitis(w, ust):
        c = [r for r in AK if r[0] <= w['e'] + 0.05 and r[1] >= w['e'] - 0.3 and r[0] < ust]
        return min(ust, c[-1][1]) if c else min(ust, w['e'] + 0.04)
    def onceki_kosu_sonu(t):
        c = [r[1] for r in AK if r[1] <= t - 0.005]
        return c[-1] if c else 0.0
    def sonraki_kosu_basi(t):
        c = [r[0] for r in AK if r[0] >= t + 0.005]
        return c[0] if c else T
    def en_sessiz(t0, t1):
        i0, i1 = int(t0 * 100), max(int(t0 * 100) + 1, int(t1 * 100))
        return (i0 + int(np.argmin(E[i0:i1]))) / 100.0 + 0.005
    def komsu_once(i): return W[i - 1] if i > 0 else None
    def komsu_sonra(i): return W[i + 1] if i + 1 < len(W) else None

    kept = [w for w in W if w['i'] not in drop and w['n']]
    runs = []
    for w in kept:
        if runs and runs[-1][-1]['i'] == w['i'] - 1: runs[-1].append(w)
        elif runs and all((W[q]['i'] not in drop) or not W[q]['n'] for q in range(runs[-1][-1]['i'] + 1, w['i'])): runs[-1].append(w)
        else: runs.append([w])
    spans = []; rapor = dict(ek=0, kisalan=0, kisalan_sn=0.0, kisaltilmayan=0); temizsiz = []
    for r in runs:
        w0, w1 = r[0], r[-1]; p = komsu_once(w0['i']); q = komsu_sonra(w1['i'])
        mid = w0['s'] + min(0.25, (w0['e'] - w0['s']) / 2); r0 = next((r for r in AK if r[0] <= mid <= r[1]), None)
        if r0 is None: r0 = next((r for r in AK if r[0] > mid), None)
        sinir = (p['e'] - 0.15) if p else 0.0
        if r0 is not None and r0[0] >= sinir:
            onset = r0[0]
            while True:
                pr = [r for r in AK if onset - 0.15 <= r[1] < onset - 0.005 and r[1] > w0['s'] - 0.03 and r[0] >= sinir]
                if not pr: break
                onset = pr[-1][0]
            pe = onceki_kosu_sonu(onset)
            a = max(onset - PRE, pe + 0.015) if onset - pe >= 0.03 else en_sessiz(onset - 0.2, onset + 0.03)
        else:
            a = en_sessiz((p['e'] - 0.12) if p else max(0.0, w0['s'] - 0.5), w0['s'] + 0.1); temizsiz.append((K.fmt(a), 'giriş', round(float(E[int(a * 100)]), 1)))
        mid = w1['e'] - min(0.25, (w1['e'] - w1['s']) / 2); r1 = next((r for r in AK if r[0] <= mid <= r[1]), None)
        if r1 is None: r1 = next((r for r in AK[::-1] if r[1] < mid), None)
        sinir = (q['s'] + 0.15) if q else T
        if r1 is not None and r1[1] <= sinir:
            off = r1[1]
            while True:
                nx = [r for r in AK if off + 0.005 < r[0] <= off + 0.15 and r[0] < w1['e'] + 0.03 and r[1] <= sinir]
                if not nx: break
                off = nx[0][1]
            ns = sonraki_kosu_basi(off)
            b = min(off + POST, ns - 0.015) if ns - off >= 0.03 else en_sessiz(off - 0.03, off + 0.2)
        else:
            b = en_sessiz(w1['e'] - 0.1, (q['s'] + 0.12) if q else min(T, w1['e'] + 0.5)); temizsiz.append((K.fmt(b), 'çıkış', round(float(E[int(b * 100)]), 1)))
        cur = a
        for w1, w2 in zip(r[:-1], r[1:]):
            if w2['s'] - w1['e'] < 0.5: continue
            cs = w1['t'][-1:] in '.?!…:'
            e1 = bitis(w1, w2['s']); s2 = baslangic(w2, e1)
            g = s2 - e1; hedef, esik = (0.45, 0.7) if cs else (0.5, 1.0)
            if g <= esik: continue
            x0 = e1 + (0.18 if cs else 0.2); x1 = s2 - (hedef - (0.18 if cs else 0.2))
            i0, i1 = int(x0 * 100), int(x1 * 100)
            if i1 - i0 < 10: continue
            if (E[i0:i1][A[i0:i1]] >= -33).any() or E[max(0, i0 - 3):i0 + 3].max() >= -40 + D or E[max(0, i1 - 3):i1 + 3].max() >= -40 + D:
                rapor['kisaltilmayan'] += 1; continue
            spans.append((cur, x0)); cur = x1; rapor['kisalan'] += 1; rapor['kisalan_sn'] += x1 - x0
        spans.append((cur, b))
    for t0, t1 in ATZ:   # zamanla atılan kısımlar: kesim sessizliğe oturur
        kos = [r for r in AK if r[1] > t0 + 0.03 and r[0] < t1 - 0.03]
        c0 = max(t0 - 0.1, min(r[0] for r in kos)) if kos else t0
        c1 = min(t1 + 0.1, max(r[1] for r in kos)) if kos else t1
        pe = onceki_kosu_sonu(c0); nx = sonraki_kosu_basi(c1)
        if c0 - pe >= POST + 0.015: b_ = pe + POST
        elif c0 - pe >= 0.03: b_ = en_sessiz(min(pe + MINPOST, c0 - 0.02), c0 - 0.01)
        else: b_ = en_sessiz(c0 - 0.2, c0 + 0.02)
        if nx - c1 >= PRE + 0.015: a_ = nx - PRE
        elif nx - c1 >= 0.03: a_ = en_sessiz(c1 + 0.01, max(c1 + 0.02, nx - MINPRE))
        else: a_ = en_sessiz(c1 - 0.02, c1 + 0.2)
        yeni = []
        for a, b in spans:
            if b <= b_ or a >= a_: yeni.append((a, b)); continue
            if a < b_: yeni.append((a, b_))
            if b > a_: yeni.append((a_, b))
        spans = yeni
    for t0, t1 in TTZ:   # zamanla tutulan kısımlar
        kos = [r for r in AK if r[1] > t0 and r[0] < t1]
        c0 = min(r[0] for r in kos) if kos else t0; c1 = max(r[1] for r in kos) if kos else t1
        pe = onceki_kosu_sonu(c0); nx = sonraki_kosu_basi(c1)
        spans.append((max(c0 - PRE, pe + 0.015), min(c1 + POST, nx - 0.015)))
    spans.sort(); _m = []
    for a, b in spans:
        if _m and a <= _m[-1][1] + 0.04: _m[-1] = (_m[-1][0], max(_m[-1][1], b))
        else: _m.append((a, b))
    spans = _m
    _ws = [w['s'] for w in W]
    _y = []; rapor['enerji_kisalan'] = 0; rapor['enerji_sn'] = 0.0; rapor['kenar_kirpilan'] = 0
    for a, b in spans:
        ov = [r for r in AK if r[1] > a and r[0] < b]
        if ov:
            if ov[0][0] >= a and ov[0][0] - a > PRE + 0.05: a = float(ov[0][0]) - PRE; rapor['kenar_kirpilan'] += 1
            if ov[-1][1] <= b and b - ov[-1][1] > POST + 0.05: b = float(ov[-1][1]) + POST; rapor['kenar_kirpilan'] += 1
        ic = [r for r in AK if r[0] >= a and r[1] <= b]; cur = a
        for r1, r2 in zip(ic[:-1], ic[1:]):
            g0, g1 = float(r1[1]), float(r2[0]); k = bisect.bisect_right(_ws, g0) - 1
            cs = k >= 0 and W[k]['t'][-1:] in '.?!…:'
            p, q, esik = (0.18, 0.27, 0.9) if cs else (0.2, 0.3, 1.0)
            if g1 - g0 <= esik: continue
            _y.append((cur, g0 + p)); cur = g1 - q; rapor['enerji_kisalan'] += 1; rapor['enerji_sn'] += g1 - q - g0 - p
        _y.append((cur, b))
    spans = _y
    for t0, t1 in _kr.get('es', []): spans.append((t0, t1))   # scriptte BEKLE/ES yazan yerde bırakılan ara
    spans.sort(); _m = []
    for a, b in spans:
        if _m and a <= _m[-1][1] + 0.04: _m[-1] = (_m[-1][0], max(_m[-1][1], b))
        else: _m.append((a, b))
    spans = _m
    def _icinde(t): return any(r[0] < t < r[1] for r in AK)
    rapor['cilalanan'] = 0; _c = []
    for a, b in spans:   # ek yeri cilası
        if a > 0.05 and not _icinde(a) and E[max(0, int(a * 100) - 4):int(a * 100) + 5].max() >= -42 + D:
            nx = sonraki_kosu_basi(a - 0.005); pe = onceki_kosu_sonu(a + 0.005)
            lo, hi = max(a - 0.06, pe + 0.02), min(a + 0.15, nx - MINPRE)
            if hi - lo >= 0.02: a = en_sessiz(lo, hi); rapor['cilalanan'] += 1
        if b < T - 0.05 and not _icinde(b) and E[max(0, int(b * 100) - 4):int(b * 100) + 5].max() >= -42 + D:
            pe = onceki_kosu_sonu(b + 0.005); nx = sonraki_kosu_basi(b - 0.005)
            lo, hi = max(b - 0.10, pe + MINPOST), min(b + 0.06, nx - 0.02)
            if hi - lo >= 0.02: b = en_sessiz(lo, hi); rapor['cilalanan'] += 1
        _c.append((a, b))
    spans = _c
    fr = []
    for a, b in spans:
        f0 = int(round(a * FPS)); f1 = int(round(b * FPS))
        if fr and f0 <= fr[-1][1]: fr[-1][1] = max(fr[-1][1], f1); continue
        if f1 - f0 >= 6: fr.append([f0, f1])
    fr = [[max(0, f0), min(ana_kare, f1)] for f0, f1 in fr if min(ana_kare, f1) - max(0, f0) >= 6]
    ek_kotu = []
    for f0, f1 in fr:
        for t in (f0 / FPS, f1 / FPS):
            e = float(E[max(0, int(t * 100) - 3):int(t * 100) + 3].max())
            if e >= -40 + D: ek_kotu.append((K.fmt(t), round(e, 1)))
    toplam = sum(f1 - f0 for f0, f1 in fr) / FPS
    return dict(video=v.id, fps=f'{fn}/{fd}', kaynak_sure=round(T, 2), kesilmis_sure=round(toplam, 2), aralik=[[f0, f1 - f0] for f0, f1 in fr],
                rapor=dict(rapor, ek=len(fr), sesli_ek=ek_kotu, sessizliksiz=temizsiz, esik_kaydirma_db=round(D, 1)))


def eslem_blogu(v):
    es = v.eslem(); kam = {}
    parc = (joku(v.i('eslem_parcali.json')) or {}).get('kameralar', {})     # parçalı kamera ayrı dosyada (5 Ara 2026)
    for k in v.kameralar:
        if k['ad'] in parc: continue
        fn, fd, kare, w, h = v.kare_bilgisi(k['ad']); e = es.get('kameralar', {}).get(k['ad'], {'c': 0.0, 'k': 0.0})
        kam[k['ad']] = dict(c=e['c'], k=e['k'], kare=kare, fn=fn, fd=fd, etiket=k['etiket'])
        if 'artik_ms' in e: kam[k['ad']]['artik_ms'] = e['artik_ms']
    out = dict(ana=v.ana['ad'], kameralar=kam, ses=es.get('ses'), yontem='ana kameranın zamanı t için diğerinin zamanı = t - (c + k*t); GCC-PHAT, 12 nokta')
    names = set(kam)
    if v.ana['ad'] == 'yan' and 'on' in names and len(names) == 2:   # eski araçlar için
        out.update(c=kam['on']['c'], k=kam['on']['k'], on_kare=kam['on']['kare'], yan_kare=kam['yan']['kare'], artik_ms=kam['on'].get('artik_ms', []))
    return out


def girdiler(v): return [v.k('kesim_karar.json'), v.k('dokum_ham.jsonl'), v.zaman16(), v.i('eslem.json')]


def calis(v, butce):
    out = hesapla(v); out['eslem'] = eslem_blogu(v)
    p = v.k('kesim_aralik.json'); eski = joku(p)
    if eski and eski.get('aralik') != out['aralik']:   # önceki sürüm saklanır
        n = 1
        while os.path.exists(v.k(f'kesim_aralik_v{n}.json')): n += 1
        jyaz(v.k(f'kesim_aralik_v{n}.json'), eski, girinti=None)
    jyaz(p, out, girinti=None)
    r = out['rapor']
    return 'tamam', (f"{len(out['aralik'])} aralık, {K.fmt(out['kaynak_sure'])} → {K.fmt(out['kesilmis_sure'])} ({100 * out['kesilmis_sure'] / max(1, out['kaynak_sure']):.0f}%), "
                     f"kısalan sessizlik {r['kisalan'] + r['enerji_kisalan']} yer, sesli ek yeri {len(r['sesli_ek'])}")
