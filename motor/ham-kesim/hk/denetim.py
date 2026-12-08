# denetim.py: kesimin denetimi. Kesilmiş sesi kurar ve yeniden döker, tutulması beklenen sözlerle karşılaştırır; kalmış tekrar,
# beklenmeyen söz, uzun kelime, sesli boşluk ve ilk dökümün kaçırdığı sözleri (VAD'sız, pencere pencere ve blok blok) arar.
# Hepsini tek dosyada toplar: kesim_denetim.txt (Claude'un sabah okuyacağı tek dosya).
# 25 Kasım hattının kes16, dokum2, dogrula, ekler2, tekrar_bak, uzun_bak, bosluk_ses, uzun_pencere ve bloklar betiklerinden.
import os, json, wave, difflib, re
import numpy as np
from . import kelime as K
from . import dokum as D
from .ortak import joku, jyaz, P, bugun, parmak
from .wavio import Wav


def _ar(v):
    a = joku(v.k('kesim_aralik.json')); fn, fd = (int(x) for x in a['fps'].split('/'))
    return a, fn, fd


def kes16(v):
    a, fn, fd = _ar(v); x = Wav(v.zaman16()); sr = x.sr
    s = x.oku()[:, 0].astype(np.float32)
    parts = []; fdur = int(0.02 * sr); prev_end = None
    for f0, n in a['aralik']:
        s0, s1 = P(f0, sr, fn, fd), P(f0 + n, sr, fn, fd); seg = s[s0:s1].copy()
        if prev_end is not None and prev_end != f0:
            seg[:fdur] *= np.linspace(0, 1, fdur); parts[-1][-fdur:] *= np.linspace(1, 0, fdur)
        parts.append(seg); prev_end = f0 + n
    y = np.concatenate(parts).clip(-32768, 32767).astype('<i2')
    p = v.i('kesilmis_16k.wav'); tmp = p + '.yazilir.wav'
    w = wave.open(tmp, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes()); w.close(); os.replace(tmp, p)


def _zaman(a, fn, fd):
    FPS = fn / fd; sp = [(f0 / FPS, (f0 + n) / FPS) for f0, n in a['aralik']]
    ek = []; F = 0
    for f0, n in a['aralik'][:-1]: F += n; ek.append(F / FPS)
    def kay(t):   # kesilmiş zaman -> kaynak zaman
        acc = 0
        for x, y in sp:
            if t < acc + y - x: return x + t - acc
            acc += y - x
        return sp[-1][1]
    def kes_t(t):   # kaynak zaman -> kesilmiş zaman (tutulmuyorsa None)
        acc = 0
        for x, y in sp:
            if x <= t < y: return acc + t - x
            acc += y - x
        return None
    return sp, ek, kay, kes_t


def listeler(v):
    """dökümler hazırken yapılan saf karşılaştırmalar; satırlar ve VAD'sız pencere/blok bölgeleri döner."""
    W = K.load(v.k('dokum_ham.jsonl')); drop = {int(k) for k in joku(v.k('kesim_karar.json'))['drop']}
    a, fn, fd = _ar(v); sp, ek, kay, kes_t = _zaman(a, fn, fd); E = K.env(v.zaman16()); Dk = K.kaydirma(E)   # gürültülü kayıtta eşik kayması (2 Ara 2026)
    out = {}
    bek = [(x, w['i']) for w in W if w['i'] not in drop and w['n'] for x in K.tok_sayi(w['t'])]
    gor = [(x, s) for l in open(v.k('dokum_kesilmis.jsonl')) for t, s, e, p in json.loads(l)['w'] for x in K.tok_sayi(t)]
    sm = difflib.SequenceMatcher(None, [x for x, _ in bek], [x for x, _ in gor], autojunk=False)
    esit = sum(b.size for b in sm.get_matching_blocks()); out['eslesme'] = round(100 * esit / max(1, len(bek)), 1)
    fark = []
    for op, a0, a1, b0, b1 in sm.get_opcodes():
        if op == 'equal' or not gor: continue
        t = gor[min(b0, len(gor) - 1)][1]; y = min((abs(t - e) for e in ek), default=99)
        fazla = (b1 - b0) - (a1 - a0)
        if fazla >= 2 or (y < 1.0 and op != 'insert' and not any(c.isdigit() for c in ' '.join(x for x, _ in gor[b0:b1]))):
            fark.append(f"{K.fmt(t)} (kaynak {K.fmt(kay(t))}, ek {y:.1f}) {op}: beklenen «{' '.join(x for x, _ in bek[a0:a1])[:60]}» döküm «{' '.join(x for x, _ in gor[b0:b1])[:80]}»")
    out['fark'] = fark
    T = [(re.sub(r"[^\wçğıöşüâîû']", '', x.lower()), s) for x, s in gor]; T = [(x, s) for x, s in T if x]
    bul = []; i = 0
    while i < len(T) - 3:
        hit = None
        for n in (5, 4, 3):
            g = [x for x, _ in T[i:i + n]]
            if sum(len(x) for x in g) < 10: continue
            for j in range(i + n, min(len(T) - n, i + 60)):
                if T[j][1] - T[i][1] > 20: break
                if [x for x, _ in T[j:j + n]] == g: hit = (n, j); break
            if hit: break
        if hit:
            n, j = hit; bul.append(f"{K.fmt(T[i][1])} → {K.fmt(T[j][1])} (kaynak {K.fmt(kay(T[i][1]))}): {' '.join(x for x, _ in T[i:j + n])[:150]}"); i = j
        else: i += 1
    out['tekrar'] = bul
    uzun = []; pen = []
    for w in W:
        if w['i'] in drop or w['e'] - w['s'] <= 1.3: continue
        k = kes_t(w['s'] + 0.05)
        if k is None: continue
        uzun.append(f"[{w['i']}] «{w['t']}» kaynak {K.fmt(w['s'])}–{K.fmt(w['e'])} ({w['e'] - w['s']:.1f} sn) kesilmiş {K.fmt(k)}")
        pen.append((w['s'] - 2.0, w['e'] + 2.0))
    out['uzun'] = uzun
    x = Wav(v.i('kesilmis_16k.wav')); sr = x.sr; ks = x.oku()[:, 0].astype(np.float32) / 32768
    n = int(0.02 * sr); m = len(ks) // n; e = 20 * np.log10(np.sqrt((ks[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9); act = e > -45 + Dk
    ses_siz = []; blok = []; i = 0
    while i < m:
        if act[i]: i += 1; continue
        j = i
        while j < m and not act[j]: j += 1
        d = (j - i) * 0.02
        if d >= 1.2:
            t = i * 0.02; s0 = kay(t)
            on = [w for w in W if s0 - 3 < w['e'] <= s0 + 0.6]; so = [w for w in W if s0 <= w['s'] < s0 + d + 3]
            ses_siz.append(f"kesilmiş {K.fmt(t)} ({d:.1f} sn) kaynak {K.fmt(s0)}: …{' '.join(w['t'] for w in on[-3:])} ‖ {' '.join(w['t'] for w in so[:3])}…")
        i = j
    out['sessizlik'] = ses_siz
    def ic(t0, t1): return any(x0 <= t0 and t1 <= x1 for x0, x1 in sp)
    Tk = [w for w in W if w['i'] not in drop]; bos = []
    for w1, w2 in zip(Tk[:-1], Tk[1:]):
        g0, g1 = w1['e'], w2['s']
        if g1 - g0 < 0.8 or not ic(g0, g1): continue
        seg = E[int(g0 * 100) + 5:int(g1 * 100) - 5]
        if len(seg) == 0: continue
        sesli = (seg > -38 + Dk).sum() / 100
        if sesli >= 0.25:
            bos.append(f"{K.fmt(g0)}–{K.fmt(g1)} ({g1 - g0:.1f} sn, sesli {sesli:.1f} sn) «{w1['t']}» ‖ «{w2['t']}»"); blok.append((g0 - 0.3, g1 + 0.3))
    out['bosluk'] = bos
    def birles(L):
        L = sorted(L); mm = []
        for x0, x1 in L:
            if mm and x0 <= mm[-1][1]: mm[-1] = (mm[-1][0], max(mm[-1][1], x1))
            else: mm.append((x0, x1))
        return [(round(max(0.0, x0), 2), round(x1, 2)) for x0, x1 in mm]
    out['pencereler'] = birles(pen); out['bloklar'] = birles(blok)
    return out, W, drop


def girdiler(v): return [v.k('kesim_aralik.json'), v.k('dokum_ham.jsonl')]


def temizle(v):
    for p in (v.k('dokum_kesilmis.jsonl'), v.k('dokum_kesilmis.jsonl.yazilir'), v.k('dokum_kesilmis.jsonl.ilerleme.json'), v.i('denetim_ilerleme.json'), v.i('denetim_tamam.txt')):
        if os.path.exists(p): os.replace(p, v.i('eski_' + os.path.basename(p)))


def calis(v, butce):
    ap0 = parmak(v.k('kesim_aralik.json')); im = v.i('denetim_tamam.txt')
    if os.path.exists(im) and open(im).read() == ap0 and os.path.exists(v.k('kesim_denetim.txt')): return 'tamam', 'denetim hazır'
    if not D.whisper_var(): return 'bekliyor', 'bu ortamda whisper yok (denetim dökümü Mac kurulumunda ya da bulutta yapılır)'
    if not os.path.exists(v.i('kesilmis_16k.wav')) or os.path.getmtime(v.i('kesilmis_16k.wav')) < os.path.getmtime(v.k('kesim_aralik.json')):
        kes16(v)
    d, msg = D.dok(v.i('kesilmis_16k.wav'), v.k('dokum_kesilmis.jsonl'), v.hotwords, butce)
    if d != 'tamam': return 'suruyor', 'kesilmiş sesin dökümü: ' + msg
    L, W, drop = listeler(v)
    os.makedirs(v.k('denetim'), exist_ok=True)
    il = joku(v.i('denetim_ilerleme.json'), {'pencere': 0, 'blok': 0})
    ap = parmak(v.k('kesim_aralik.json'))
    if il.get('aralik') != ap: il = {'pencere': 0, 'blok': 0, 'aralik': ap}
    if il['pencere'] == 0: open(v.k('denetim/vadsiz_pencereler.jsonl'), 'w').close()
    if il['blok'] == 0: open(v.k('denetim/ses_bloklari.jsonl'), 'w').close()
    x = D.ses_oku(v.zaman16())
    while il['pencere'] < len(L['pencereler']):
        if butce.sinirli() and not butce.yeter(30): jyaz(v.i('denetim_ilerleme.json'), il); return 'suruyor', f"VAD'sız pencereler {il['pencere']}/{len(L['pencereler'])}"
        t0, t1 = L['pencereler'][il['pencere']]
        segs = D.vadsiz(x, t0, t1)
        yeni = ' '.join(f"{K.fmt(t0 + ww.start)[3:]}·{ww.word.strip()}" for s in segs for ww in (s.words or []))
        eski = ' '.join((f"⟦{w['t']}⟧" if w['i'] in drop else w['t']) + (f"({w['e'] - w['s']:.1f})" if w['e'] - w['s'] > 1.3 else '') for w in W if t0 <= w['s'] < t1)
        with open(v.k('denetim/vadsiz_pencereler.jsonl'), 'a') as f: f.write(json.dumps({'v': v.id, 't0': t0, 't1': t1, 'yeni': yeni, 'eski': eski}, ensure_ascii=False) + '\n')
        il['pencere'] += 1; jyaz(v.i('denetim_ilerleme.json'), il)
    E = K.env(v.zaman16()); Dk = K.kaydirma(E)
    while il['blok'] < len(L['bloklar']):
        if butce.sinirli() and not butce.yeter(30): jyaz(v.i('denetim_ilerleme.json'), il); return 'suruyor', f"ses blokları {il['blok']}/{len(L['bloklar'])}"
        t0, t1 = L['bloklar'][il['blok']]; i0, i1 = int(t0 * 100), int(t1 * 100); act = E[i0:i1] > -45 + Dk
        bl = []; i = 0
        while i < len(act):
            if not act[i]: i += 1; continue
            j = i
            while j < len(act) and act[j]: j += 1
            if bl and (i - bl[-1][1]) < 15: bl[-1][1] = j
            else: bl.append([i, j])
            i = j
        bl = [(t0 + a / 100, t0 + b / 100) for a, b in bl if b - a >= 6]; metin = []
        for a, b in bl:
            s = x[max(0, int((a - 0.1) * 16000)):int((b + 0.1) * 16000)]
            s = np.concatenate([np.zeros(4800, np.float32), s, np.zeros(4800, np.float32)])
            segs, _ = D.model().transcribe(s, language='tr', beam_size=5, vad_filter=False, condition_on_previous_text=False)
            metin.append(f"{a:.2f}–{b:.2f} «{' '.join(g.text.strip() for g in segs)}»")
        with open(v.k('denetim/ses_bloklari.jsonl'), 'a') as f: f.write(json.dumps({'v': v.id, 'bolge': f'{K.fmt(t0)}–{K.fmt(t1)}', 'bloklar': metin}, ensure_ascii=False) + '\n')
        il['blok'] += 1; jyaz(v.i('denetim_ilerleme.json'), il)
    yaz_dosya(v, L); open(im, 'w').write(ap0)
    return 'tamam', f"eşleşme %{L['eslesme']}, kalmış tekrar adayı {len(L['tekrar'])}, fark {len(L['fark'])}, uzun kelime {len(L['uzun'])}, sesli boşluk {len(L['bosluk'])}"


def yaz_dosya(v, L):
    a, fn, fd = _ar(v)
    s = [f"# {v.id} · ham kesim denetimi ({bugun()})", '',
         f"Kaynak {K.fmt(a['kaynak_sure'])} → kesilmiş {K.fmt(a['kesilmis_sure'])} ({len(a['aralik'])} aralık). Kesilmiş sesin dökümü tutulması beklenen sözlerle %{L['eslesme']} eşleşiyor.",
         'Karar verilecek her şey aşağıda. Düzeltme kesim_ayar.json\'a yazılır (at, tut: kelime sırası; atzaman, tutzaman, es: kaynak saniyesi), sonra motor karardan sürer.', '']
    inc = [x for x in open(v.k('kesim_inceleme.txt')).read().split('\n') if x]
    blk = [('Atılanlar (kesim_inceleme.txt)', [x for x in inc if x.startswith('AT')]),
           ('Kesilmiş videoda kalmış olabilecek tekrar', L['tekrar']),
           ('Beklenmeyen söz ve ek yeri farkı', L['fark']),
           ('Uzun kelime (gizli tekrar ya da duraksama)', L['uzun']),
           ('Kesilmiş seste 1,2 sn üstü sessizlik', L['sessizlik']),
           ('Sesli boşluk (gizli söz adayı)', L['bosluk'])]
    pv = [json.loads(l) for l in open(v.k('denetim/vadsiz_pencereler.jsonl')) if l.strip()]
    fazla = []
    for p in pv:
        ny = len(p['yeni'].split()); ne = len([w for w in p['eski'].split() if not w.startswith('⟦')])
        if ny >= ne + 2: fazla.append(f"{K.fmt(p['t0'])}–{K.fmt(p['t1'])} VAD'sız: {p['yeni'][:220]} | ilk döküm: {p['eski'][:160]}")
    blk.append(("VAD'sız dökümde fazladan söz çıkan pencere", fazla))
    sb = [json.loads(l) for l in open(v.k('denetim/ses_bloklari.jsonl')) if l.strip()]
    blk.append(('Ses blokları (sesli boşlukların blok blok dökümü)', [f"{b['bolge']}: {' '.join(b['bloklar'])[:260]}" for b in sb if b['bloklar']]))
    blk.append(('Scriptte olmayan söz (DIŞ)', [x for x in inc if x.startswith('DIŞ')]))
    blk.append(('Söylenmemiş script parçası (EKSİK)', [x for x in inc if x.startswith('EKSİK')]))
    for baslik, satirlar in blk:
        s.append(f'## {baslik} ({len(satirlar)})')
        s += [f'- {x}' for x in satirlar] or ['- yok']
        s.append('')
    open(v.k('kesim_denetim.txt'), 'w').write('\n'.join(s))
