# karar.py: tekrar ve takılma kararları, elle verilen kararlar (kesim_ayar.json: at, tut) ve scripte hizalama.
# Çıktı: kesim_karar.json (atılan kelimeler ve zamanla kararlar) ve kesim_inceleme.txt (AT / DIŞ / EKSİK listesi).
# 25 Kasım hattının karar.py'si ile aynı algoritma.
import os, json, difflib, subprocess, shutil
from . import kelime as K
from .ortak import joku, jyaz


def script_txt(v):
    """script dosyasını düz metne çevirir (ilk satır başlık). PDF için pypdf, yoksa pdftotext."""
    src = v.script_yolu()
    if not src: return None
    out = v.i('script.txt')
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src): return out
    if src.lower().endswith('.pdf'):
        metin = None
        try:
            from pypdf import PdfReader
            metin = '\n'.join((p.extract_text() or '') for p in PdfReader(src).pages)
        except Exception:
            if shutil.which('pdftotext'):
                metin = subprocess.run(['pdftotext', '-layout', src, '-'], capture_output=True, text=True).stdout
        if not metin: return None
    else:
        metin = open(src).read()
    open(out, 'w').write(f'# script: {os.path.basename(src)}\n' + metin)
    return out


def ayar(v): return joku(v.k('kesim_ayar.json'), {})


def girdiler(v):
    s = v.script_yolu()
    return [v.k('dokum_ham.jsonl'), v.k('kesim_ayar.json'), s]


def calis(v, butce):
    try: K._rf()
    except ImportError: return 'bekliyor', 'bu ortamda rapidfuzz yok (pip install rapidfuzz)'
    W = K.load(v.k('dokum_ham.jsonl')); a = ayar(v); drop = K.auto_retakes(W)
    for x, y, why in a.get('at', []):
        for q in range(x, y + 1): drop[q] = why
    for x, y in a.get('tut', []):
        for q in range(x, y + 1): drop.pop(q, None)
    satir = []
    i = 0
    while i < len(W):
        if W[i]['i'] in drop:
            j = i
            while j + 1 < len(W) and W[j + 1]['i'] in drop and drop[W[j + 1]['i']] == drop[W[i]['i']]: j += 1
            txt = ' '.join(w['t'] for w in W[i:j + 1]); sonra = ' '.join(w['t'] for w in W[j + 1:j + 7])
            satir.append(f"AT {i}-{j} {K.fmt(W[i]['s'])} [{drop[W[i]['i']]}] {txt[:220]}{'…' if len(txt) > 220 else ''}  ⟶ {sonra}")
            i = j + 1
        else: i += 1
    eks = []; kapsama = None; nd = 0
    st_yol = script_txt(v)
    if st_yol:
        tt, tmap = [], []
        for w in W:
            if w['i'] in drop: continue
            for x in K.tok_sayi(w['t']): tt.append(x); tmap.append(w['i'])
        st = K.script_tok(st_yol)
        sm = difflib.SequenceMatcher(None, tt, st, autojunk=False); eslesen = set(); s_kapsanan = set()
        for blk in sm.get_matching_blocks():
            for k in range(blk.size): eslesen.add(tmap[blk.a + k]); s_kapsanan.add(blk.b + k)
        i = 0
        while i < len(W):
            w = W[i]
            if w['i'] not in drop and w['i'] not in eslesen and w['n']:
                j = i
                while j + 1 < len(W) and W[j + 1]['i'] not in drop and W[j + 1]['i'] not in eslesen: j += 1
                tek = (i == 0 or W[i]['s'] - W[i - 1]['e'] > 0.5) and (j + 1 >= len(W) or W[j + 1]['s'] - W[j]['e'] > 0.5)
                if j - i + 1 >= 3 or tek:
                    once = ' '.join(x['t'] for x in W[max(0, i - 4):i])
                    satir.append(f"DIŞ {i}-{j} {K.fmt(W[i]['s'])} «{' '.join(x['t'] for x in W[i:j + 1])}»  (önce: …{once[-60:]})"); nd += 1
                i = j + 1
            else: i += 1
        k = 0
        while k < len(st):
            if k not in s_kapsanan:
                m = k
                while m + 1 < len(st) and m + 1 not in s_kapsanan: m += 1
                if m - k + 1 >= 4: eks.append(f"EKSİK script {k}-{m}: {' '.join(st[k:m + 1])[:200]}")
                k = m + 1
            else: k += 1
        satir += eks; kapsama = f'{len(s_kapsanan)}/{len(st)}'
    open(v.k('kesim_inceleme.txt'), 'w').write('\n'.join(satir))
    jyaz(v.k('kesim_karar.json'), {'drop': {str(k): x for k, x in drop.items()}, 'n_kelime': len(W), 'atzaman': a.get('atzaman', []),
                                    'tutzaman': a.get('tutzaman', []), 'es': a.get('es', [])}, girinti=None)
    na = sum(1 for x in satir if x.startswith('AT'))
    return 'tamam', (f"{len(W)} kelime, atılan {len(drop)} kelime ({na} yer)" + (f", scriptte olmayan {nd} yer, eksik script parçası {len(eks)}, script kapsama {kapsama}" if st_yol else ', script yok'))
