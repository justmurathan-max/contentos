# fin.py: kameraların çizimi bitince kesilmiş sesi kurar (ses kaynağının 48 kHz sesi; ek yerlerinde 20 ms yumuşatma), WAV'ı diske yazar,
# AAC'yi her çıktıya ekler ve moov'u yazar. 25 Kasım hattının fin2.py'sinden; kare hızı, ses kaynağı ve yollar ayardan gelir.
import os, json, time, subprocess, struct, shutil, wave, math
import numpy as np
from . import mp4lib as M
from .ortak import joku, jyaz, tmp_klasoru, P, parmak
from .cizim import Is
from .wavio import Wav


def ses_kaynagi(v):
    """(48 kHz WAV yolu, kanal, c, k): ana kameranın zamanı t için kaynağın zamanı = t - (c + k t)."""
    es = v.eslem()
    if v.ses_dosya:
        p = v.i('ayri_ses_48k.wav')
        if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(v.ses_dosya):
            tmp = p + '.yazilir.wav'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v.ses_dosya, '-ar', '48000', '-c:a', 'pcm_s16le', tmp], check=True); os.replace(tmp, p)
        s = es.get('ses') or {}; return p, v.ses_kanal, s.get('c', 0.0), s.get('k', 0.0)
    sk = v.ses_kamera; e = es.get('kameralar', {}).get(sk, {'c': 0.0, 'k': 0.0})
    return v.ses48(sk), v.ses_kanal, e['c'], e['k']


def cikis_parcalari(v):
    """çıkış sesi (5 Ara 2026): eslem_cikis.json'daki parçalar ya da None"""
    if not v.cikis_dosya: return None
    e = joku(v.i('eslem_cikis.json'))
    if not e or not os.path.exists(v.cikis48()): raise RuntimeError('çıkış sesi eşlenmemiş (ses ve eşleme aşamaları yeniden çalışmalı)')
    return e['parcalar']


def ses_kur(v, m4a, wav_out):
    ar = joku(v.k('kesim_aralik.json')); FN, FD = (int(x) for x in ar['fps'].split('/'))
    cp = cikis_parcalari(v); dis = 0
    if cp: src, kanal, c, k = v.cikis48(), 0, 0.0, 0.0
    else: src, kanal, c, k = ses_kaynagi(v)
    w = Wav(src); ch = w.ch; SR = w.sr; assert SR == 48000, 'ses 48 kHz olmalı'
    x = w.oku()[:, min(kanal, ch - 1)].astype(np.float32)
    spans = []
    for f0, n in ar['aralik']:
        t = f0 * FD / FN
        if cp:                                             # aralığın başının parçası; aralık parçanın dışına taşarsa sayılır
            e = next((q for q in cp if q['t0'] <= t < q['t1']), None)
            if e is None or (f0 + n) * FD / FN > e['t1'] + 0.02: dis += 1
            if e is None: e = min(cp, key=lambda q: min(abs(t - q['t0']), abs(t - q['t1'])))
            a = int(math.floor((t - (e['c'] + e['k'] * t)) * SR + 0.5))
        elif c == 0.0 and k == 0.0: a = P(f0, SR, FN, FD)
        else: a = int(math.floor((t - (c + k * t)) * SR + 0.5))
        spans.append(dict(a=a, n=n))
    total = sum(s['n'] for s in spans)
    N = P(total, SR, FN, FD); o = np.zeros(N, dtype=np.float32); FADE = 960; miss = 0
    ramp = (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, FADE))).astype(np.float32)
    F0s = np.cumsum([0] + [s['n'] for s in spans])[:-1].tolist()
    L = [P(F0 + s['n'], SR, FN, FD) - P(F0, SR, FN, FD) for F0, s in zip(F0s, spans)]
    for i, s in enumerate(spans):
        n = L[i]; a = int(s['a']); seg = np.zeros(n, dtype=np.float32); lo = max(a, 0); hi = min(a + n, len(x))
        if hi > lo: seg[lo - a:hi - a] = x[lo:hi]
        miss += max(0, lo - a) + max(0, (a + n) - hi)
        pc = i > 0 and int(spans[i - 1]['a']) + L[i - 1] == a
        nc = i + 1 < len(spans) and a + n == int(spans[i + 1]['a'])
        if not pc: seg[:FADE] *= ramp
        if not nc: seg[-FADE:] *= ramp[::-1]
        p0 = P(F0s[i], SR, FN, FD); o[p0:p0 + n] = seg
    pcm = np.clip(np.round(o), -32768, 32767).astype('<i2'); del o, x
    tmpw = os.path.join(tmp_klasoru(), f'{v.id}_ses.wav')
    with wave.open(tmpw, 'wb') as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(pcm.tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmpw, '-c:a', 'aac', '-b:a', '192k', m4a + '.yazilir.m4a'], check=True)
    os.makedirs(os.path.dirname(wav_out), exist_ok=True)
    shutil.copyfile(tmpw, wav_out + '.yazilir'); os.replace(wav_out + '.yazilir', wav_out); os.remove(tmpw)
    os.replace(m4a + '.yazilir.m4a', m4a)
    ek = f", çıkış sesi {os.path.basename(v.cikis_dosya)} ({len(cp)} parça{', parça dışına taşan aralık ' + str(dis) if dis else ''})" if cp else ''
    return f'ses {N / SR:.2f} sn, eksik örnek {miss}{ek}', total


def girdiler(v):
    out = [v.k('kesim_aralik.json')]
    for kam in v.kameralar: out.append(v.i(f"cizim_{kam['ad']}/job.json"))
    if v.cikis_dosya: out += [v.i('eslem_cikis.json'), v.cikis48()]   # çıkış sesi ya da eşlemesi değişince kesilmiş ses yeniden kurulur
    return out


def calis(v, butce):
    ar = joku(v.k('kesim_aralik.json')); FN, FD = (int(x) for x in ar['fps'].split('/'))
    total = sum(n for _, n in ar['aralik']); kams = []
    for kam in v.kameralar:
        I = Is(v.i(f"cizim_{kam['ad']}"))
        if not I.video_bitti(): return 'bekliyor', f"{kam['etiket']} çizimi bitmedi"
        ix = joku(f'{I.SD}/idx.json'); bek = sum(s['n'] for s in I.job()['spans'])   # parçalı kamera kendi kare hızında (5 Ara 2026)
        if ix['nframes'] != bek or (I.job()['fn'], I.job()['fd']) == (FN, FD) and bek != total:
            return 'bekliyor', f"{kam['etiket']}: kare sayısı aralıklarla uyuşmuyor ({ix['nframes']} ≠ {bek})"
        kams.append((kam, I))
    m4a = os.path.join(tmp_klasoru(), f'{v.id}.m4a'); imza = v.i('fin_ses_parmak.txt')
    pm = parmak(v.k('kesim_aralik.json'), *([v.i('eslem_cikis.json'), v.cikis48()] if v.cikis_dosya else []))
    msg = []
    if not (os.path.exists(m4a) and os.path.exists(v.cikti_ses()) and os.path.exists(imza) and open(imza).read() == pm):
        s, _ = ses_kur(v, m4a, v.cikti_ses()); open(imza, 'w').write(pm); msg.append(s)
    _f, amoov, atr = M.parse_file(m4a); a = [t for t in atr if t.handler == 'soun'][0]
    assert M.contiguous(a), 'ses bitişik değil'
    abytes = int(a.sizes.sum())
    for kam, I in kams:
        SD = I.SD; ix = joku(f'{SD}/idx.json'); jb = I.job()
        if ix.get('done'): continue
        sizes = np.load(f'{SD}/sizes.npy'); sync = np.load(f'{SD}/sync.npy'); out = jb['out']
        data_start = ix['ftyp_len'] + 16; exp = data_start + ix['data_bytes']
        if os.path.getsize(out) > exp: os.truncate(out, exp)
        assert os.path.getsize(out) == exp, ('boyut', os.path.getsize(out), exp)
        with open(out, 'ab') as fo:
            M.copy_range(m4a, int(a.offsets[0]), abytes, fo)
            tm = open(f'{SD}/tmpl_moov.bin', 'rb').read(); tp = M.find_path(tm, ['moov', 'trak']); vt = tm[tp[0]:tp[0] + tp[2]]
            vtrak, vdur = M.build_video_trak(vt, sizes, sync, [p_[2] for p_ in ix['pieces']], data_start, jb['fd'], 1000)
            atrak, adur = M.build_audio_trak(a, exp, 1000)
            moov = M.box('moov', M.set_mvhd(M.sub(tm, ['moov', 'mvhd']), max(vdur, adur), 3) + vtrak + atrak)
            fo.write(moov); fo.flush(); os.fsync(fo.fileno())
        with open(out, 'r+b') as fo:
            fo.seek(ix['ftyp_len'] + 8); fo.write(struct.pack('>Q', 16 + ix['data_bytes'] + abytes)); fo.flush(); os.fsync(fo.fileno())
        ix['done'] = True; jyaz(f'{SD}/idx.json', ix, girinti=None)
        pr = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,nb_frames:format=duration,size', '-of', 'compact=p=0', out],
                            capture_output=True).stdout.decode().replace('\n', ' ')
        msg.append(f"{kam['etiket']}: {ix['nframes']} kare = {ix['nframes'] * jb['fd'] / jb['fn'] / 60:.2f} dk, {os.path.getsize(out) / 1e9:.2f} GB | {pr.strip()}")
    return 'tamam', '; '.join(msg) or 'çıktılar zaten tamam'
