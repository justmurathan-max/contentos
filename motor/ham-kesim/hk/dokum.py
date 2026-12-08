# dokum.py: 16 kHz sesi faster-whisper ile kelime zamanlı döker. Çıktı satırı: {s, e, t, w=[[kelime, s, e, olasılık], ...]}.
# 25 Kasım hattının dokum.py'si ile aynı ayarlar (large-v3-turbo, int8, VAD açık, beam 5, önceki metne bağlanmadan).
# Süre bütçesi varsa (Mac VM'i, bulut) ses sessizlik noktalarında ~120 sn'lik pencerelere bölünür ve kaldığı yerden sürer; bütçe yoksa tek seferde.
import os, json, time, wave, math, platform, subprocess
import numpy as np
from .ortak import MODEL, jyaz, joku, MAC, parmak
from .wavio import Wav

_model = None

# MLX (27 Kasım): Mac'in kendisinde, Apple çipinde döküm MLX ile yapılır (aynı model, 2,6 kat hızlı; kıyas «ContentOS - Ham Kesim Motoru»).
# Ayrı ortamda (mlx-venv) ayrı süreç olarak çalışır; ortamı «Ham Kesim Kurulum» kurar ve HAZIR işaretini yazar. HK_MLX=0 ile kapatılır.
# MLX'te hotwords yok (kıyasta hotwords'süz iki yol aynı metni verdi); VAD'sız pencere denetimi (vadsiz) faster-whisper'da kalır.
MLX_DESTEK = os.path.expanduser('~/Library/Application Support/ContentOS/mlx-venv')
MLX_PY = os.path.join(MLX_DESTEK, 'bin', 'python')
MLX_BETIK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dokum_mlx.py')


def mlx_var():
    return (MAC and platform.machine() == 'arm64' and os.path.exists(MLX_PY) and os.path.exists(os.path.join(MLX_DESTEK, 'HAZIR'))
            and os.environ.get('HK_MLX', '1') != '0')


def _dok_mlx(wav, out):
    """bütün sesi tek seferde MLX ile döker; olmazsa None döner ve eski yol (faster-whisper) devralır."""
    gecici = out + '.mlx.yazilir'; t0 = time.time()
    r = subprocess.run([MLX_PY, MLX_BETIK, wav, gecici], capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(gecici):
        son = (r.stderr or r.stdout or '').strip().splitlines()[-1:]
        print('MLX dökümü olmadı, faster-whisper ile sürüyor:', son[0][:200] if son else r.returncode, flush=True)
        return None
    os.replace(gecici, out)
    try: T = json.loads(r.stdout.strip().splitlines()[-1])['ses_sn']
    except Exception: T = 0
    return 'tamam', f'döküm tamam (MLX): {fmt_sn(T)} ses, {time.time() - t0:.0f} sn'


def whisper_var():
    if mlx_var(): return True
    try:
        import faster_whisper  # noqa
        return True
    except Exception:
        return False


def model():
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        th = max(2, (os.cpu_count() or 4) - (1 if MAC else 0))
        _model = WhisperModel(MODEL, device='cpu', compute_type='int8', cpu_threads=th)
    return _model


def ses_oku(p):
    w = Wav(p); assert w.sr == 16000 and w.ch == 1, '16 kHz mono bekleniyor'
    return w.oku()[:, 0].astype(np.float32) / 32768


def pencereler(x, hedef=120.0, ara=15.0):
    """sesi hedef uzunlukta pencerelere böler; her sınır, hedefin ±ara saniyesindeki en sessiz 10 ms'ye oturur."""
    n = len(x) // 160; p = (x[:n * 160] ** 2).reshape(-1, 160).mean(1); e = 10 * np.log10(np.convolve(p, np.ones(30) / 30, mode='same') + 1e-10)
    T = len(x) / 16000; sinir = [0.0]; t = hedef
    while t < T - hedef * 0.5:
        i0, i1 = int((t - ara) * 100), int((t + ara) * 100); i = i0 + int(np.argmin(e[i0:i1])); sinir.append(i / 100); t = i / 100 + hedef
    sinir.append(T)
    return [[round(a, 2), round(b, 2)] for a, b in zip(sinir[:-1], sinir[1:])]


def _yaz_parcalar(f, segs, ofs):
    n = 0
    for s in segs:
        f.write(json.dumps(dict(s=round(s.start + ofs, 3), e=round(s.end + ofs, 3), t=s.text,
                                w=[[w.word, round(w.start + ofs, 3), round(w.end + ofs, 3), round(w.probability, 3)] for w in (s.words or [])]), ensure_ascii=False) + '\n')
        n += 1
    f.flush(); return n


def dok(wav, out, hotwords, butce, hiz_tahmini=2.2):
    """wav'ı döker, out'a yazar. Dönen: ('tamam'|'suruyor', mesaj)."""
    if os.path.exists(out): return 'tamam', 'döküm zaten var'
    if mlx_var() and not butce.sinirli():
        s = _dok_mlx(wav, out)
        if s: return s
    x = ses_oku(wav); T = len(x) / 16000
    ilerleme = out + '.ilerleme.json'; parca = out + '.yazilir'
    il = joku(ilerleme); kp = parmak(wav)
    if il is None or not os.path.exists(parca) or il.get('kaynak') != kp:
        pen = [[0.0, round(T, 2)]] if not butce.sinirli() else pencereler(x)
        il = dict(pencereler=pen, biten=0, hiz=hiz_tahmini, kaynak=kp); open(parca, 'w').close(); jyaz(ilerleme, il)
    m = None; t0 = time.time()
    while il['biten'] < len(il['pencereler']):
        a, b = il['pencereler'][il['biten']]
        gerek = (b - a) / il['hiz'] + (25 if m is None else 5)
        if butce.sinirli() and not butce.yeter(gerek + 10):
            return 'suruyor', f"döküm {il['biten']}/{len(il['pencereler'])} pencere, {fmt_sn(a)} / {fmt_sn(T)}"
        m = m or model()
        t1 = time.time()
        segs, _ = m.transcribe(x[int(a * 16000):int(b * 16000)], language='tr', beam_size=5, vad_filter=True, word_timestamps=True,
                               condition_on_previous_text=False, hotwords=hotwords)
        with open(parca, 'a') as f: _yaz_parcalar(f, segs, a)
        il['hiz'] = round(max(0.5, (b - a) / max(1.0, time.time() - t1)), 2); il['biten'] += 1; jyaz(ilerleme, il)
    os.replace(parca, out)
    return 'tamam', f'döküm tamam: {fmt_sn(T)} ses, {time.time() - t0:.0f} sn (gerçek zamanın {il["hiz"]:.1f} katı)'


def vadsiz(wav_ya_da_dizi, t0, t1, kelimeli=True):
    """kısa bir pencereyi VAD'sız döker (ilk dökümün atladığı sözler için)."""
    x = wav_ya_da_dizi if isinstance(wav_ya_da_dizi, np.ndarray) else ses_oku(wav_ya_da_dizi)
    a = x[int(t0 * 16000):int(t1 * 16000)]
    segs, _ = model().transcribe(a, language='tr', beam_size=5, vad_filter=False, word_timestamps=kelimeli, condition_on_previous_text=False)
    return list(segs)


def fmt_sn(t): return f"{int(t // 60):02d}:{int(t % 60):02d}"


def girdiler(v): return [v.zaman16(), v.hotwords]


def temizle(v):
    for p in (v.k('dokum_ham.jsonl'), v.k('dokum_ham.jsonl.yazilir'), v.k('dokum_ham.jsonl.ilerleme.json')):
        if os.path.exists(p): os.replace(p, v.i('eski_' + os.path.basename(p)))


def calis(v, butce):
    if os.path.exists(v.k('dokum_ham.jsonl')): return 'tamam', 'döküm hazır'
    if not whisper_var(): return 'bekliyor', 'bu ortamda whisper yok (döküm Mac kurulumunda ya da bulutta yapılır)'
    return dok(v.zaman16(), v.k('dokum_ham.jsonl'), v.hotwords, butce)
