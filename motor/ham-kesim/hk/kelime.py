# kelime.py: kelime dökümünü okuma, ses zarfı, tekrar ve takılma bulma, scriptin kelimeleri.
# 25 Kasım sunum hattının kes2.py'sinden alındı (tekrar bulma masterclass hattının kes.py'sinden); algoritma aynı, yalnız yollar ayardan gelir.
import json, re, wave
import numpy as np
from .wavio import oku_mono_f32

THR = -45.0


def kaydirma(E):
    """Kaydın gürültü tabanı yüksekse (kamera mikrofonu, oda sesi) sessizlik eşiklerinin kayması, dB (2 Ara 2026). Eşikler (THR -45, ek
    yerlerindeki -40 ve -42) gürültü tabanı -50 dB ve altındaki yaka mikrofonu kayıtlarına göre kuruldu; taban (zarfın %10'luk dilimi) bunun
    üstündeyse eşikler aynı kadar yukarı alınır, en çok 12 dB. Konuşma düzeyi eşikleri (-33, -20) değişmez."""
    return float(min(12.0, max(0.0, np.percentile(E, 10) + 50.0)))
REDUP = {'yavaş', 'tek', 'adım', 'tıkır', 'zaman', 'çok', 'geç', 'ses', 'hadi', 'bir', 'baştan', 'devam', 'yok', 'tamam', 'ayrı', 'teker', 'sık', 'uzun', 'kısa', 'ağır', 'hızlı', 'iç', 'art', 'gün', 'yan', 'üst', 'birer', 'ikişer', 'kat', 'kimi', 'kendi', 'başka', 'aynı', 'bile', 'kapı', 'sabah', 'gece', 'her', 'daha', 'en', 'ne'}


def trl(s): return s.replace('I', 'ı').replace('İ', 'i').lower()
def norm(w): return re.sub(r"[^\wçğıöşüâîû]+", '', trl(w)).replace('â', 'a').replace('î', 'i').replace('û', 'u')
def fmt(t): return f"{int(t // 60):02d}:{t % 60:05.2f}"


def load(jsonl):
    W = []
    for si, l in enumerate(open(jsonl)):
        d = json.loads(l)
        for w, s, e, p in d['w']:
            t = w.strip()
            if t: W.append(dict(t=t, n=norm(t), s=float(s), e=float(e), p=p, seg=si))
    W.sort(key=lambda w: (w['s'], w['e']))
    for i, w in enumerate(W): w['i'] = i
    return W


_env = {}
def env(wav16):
    """10 ms'lik pencerelerde ses düzeyi (dB), 3 pencerelik ortalama."""
    if wav16 not in _env:
        x = oku_mono_f32(wav16)[0]
        n = len(x) // 160 * 160; p = (x[:n] ** 2).reshape(-1, 160).mean(1); p = np.convolve(p, np.ones(3) / 3, mode='same')
        _env[wav16] = 10 * np.log10(p + 1e-10)
    return _env[wav16]


def phrase_start(W, i):
    if i == 0: return True
    a = W[i - 1]
    return (W[i]['s'] - a['e'] >= 0.30) or a['t'][-1:] in '.?!…,;:' or W[i]['seg'] != a['seg']


_RF = None
def _rf():
    """rapidfuzz yalnız karar aşamasında gerekir (çizim yapan ortamda olmayabilir)."""
    global _RF
    if _RF is None:
        from rapidfuzz import fuzz
        from rapidfuzz.distance import LCSseq
        _RF = (fuzz, LCSseq)
    return _RF


def sim_tok(a, b):
    if a == b: return True
    fuzz = _rf()[0]
    if len(a) >= 4 and len(b) >= 4 and (a.startswith(b) or b.startswith(a)): return True
    return fuzz.ratio(a, b) >= (88 if max(len(a), len(b)) <= 6 else 80)


def auto_retakes(W, pre=None, max_dt=150.0, max_dw=420):
    pre = pre or {}; drop = {}
    act = [w['i'] for w in W if w['i'] not in pre and w['n']]
    p = 0
    while p < len(act):
        hit = False
        for k in range(6, 0, -1):
            if p + 2 * k > len(act): continue
            A = act[p:p + k]; B = act[p + k:p + 2 * k]
            if W[B[0]]['s'] - W[A[0]]['s'] > 12: continue
            if all(sim_tok(W[x]['n'], W[y]['n']) for x, y in zip(A, B)):
                if k == 1:
                    a = W[A[0]]
                    if a['n'] in REDUP or len(a['n']) < 3: continue
                    if not (a['t'][-1:] in ',.…' or W[B[0]]['s'] - a['e'] >= 0.12): continue
                for x in A: drop[x] = 'kekeme'
                p += k; hit = True; break
        if not hit: p += 1
    act2 = [x for x in act if x not in drop]
    def is_start(q):
        if q == 0: return True
        x, y = act2[q], act2[q - 1]
        if y != x - 1: return True
        return phrase_start(W, x)
    starts = [q for q in range(len(act2)) if is_start(q)]; sset = set(starts); q = 0; n2 = len(act2)
    while q < n2:
        if q in sset:
            i = act2[q]; best = None
            for r in starts:
                if r <= q: continue
                j = act2[r]
                if W[j]['s'] - W[i]['s'] > max_dt or r - q > max_dw: break
                k = 0
                while k < 10 and q + k < r and r + k < n2 and sim_tok(W[act2[q + k]]['n'], W[act2[r + k]]['n']): k += 1
                chars = sum(len(W[act2[q + t]]['n']) for t in range(k)); d = r - q
                need_k, need_c = (d, 5) if d <= 6 else ((3, 11) if d <= 25 else (4, 16))
                if k >= need_k and chars >= need_c:
                    A = [W[x]['n'] for x in act2[q:r]]; B = [W[x]['n'] for x in act2[r:min(n2, r + int(1.8 * d) + 15)]]
                    cov = _rf()[1].similarity(A, B) / max(1, len(A))
                    if k >= d or cov >= 0.66 or (k >= 6 and cov >= 0.5):
                        best = r; break
            if best is not None:
                for x in act2[q:best]: drop.setdefault(x, 'tekrar')
                q = best; continue
        q += 1
    return drop


BIR = ['', 'bir', 'iki', 'üç', 'dört', 'beş', 'altı', 'yedi', 'sekiz', 'dokuz']; ON = ['', 'on', 'yirmi', 'otuz', 'kırk', 'elli', 'altmış', 'yetmiş', 'seksen', 'doksan']
def sayi(n):
    if n == 0: return ['sıfır']
    out = []
    for deger, ad in ((10**9, 'milyar'), (10**6, 'milyon'), (1000, 'bin')):
        if n >= deger:
            k = n // deger; n %= deger
            if not (ad == 'bin' and k == 1): out += sayi(k)
            out.append(ad)
    if n >= 100:
        k = n // 100; n %= 100
        if k > 1: out.append(BIR[k])
        out.append('yüz')
    if n >= 10: out.append(ON[n // 10]); n %= 10
    if n: out.append(BIR[n])
    return out


def tok_sayi(t):
    """'86'sı' -> ['seksen', 'altısı'] gibi; rakam yoksa [norm]"""
    m = re.match(r"^(\d[\d.,]*)(.*)$", trl(t).strip(".,!?;:\"“”'’"))
    if not m: return [norm(t)] if norm(t) else []
    try: n = int(m.group(1).replace('.', '').replace(',', ''))
    except ValueError: return [norm(t)]
    w = sayi(n) if n < 10**12 else [m.group(1)]
    suf = norm(m.group(2))
    if suf and w: w[-1] = w[-1] + suf
    return [x for x in w if x]


def script_tok(txt_yolu):
    """script metni (ilk satır başlık); [köşeli] yönergeler ve / işaretleri atılır."""
    t = open(txt_yolu).read().split('\n', 1)[1]
    t = re.sub(r'\[[^\]]*\]', ' ', t).replace('//', ' ').replace('/', ' ')
    return [x for x in (norm(y) for y in t.split()) if x]
