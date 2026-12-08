#!/usr/bin/env python3
"""Döküm kıyası (Mac'in kendisinde): aynı sesi üç yoldan döker, süreleri ve kelime zamanlı metinleri yazar.
  mlx_turbo     MLX, whisper-large-v3-turbo (Apple çipinin GPU'su)
  mlx_large_v3  MLX, whisper-large-v3 (Türkçede daha az hata yaptığı bildirilen model)
  fw_turbo      faster-whisper large-v3-turbo, int8, CPU: ham kesim motorunun bugünkü ayarı (beam 5, VAD açık)
Kullanım: python whisper_kiyas.py SES_16K_MONO.wav"""
import json, os, sys, time, wave, platform, subprocess
import numpy as np

wav = sys.argv[1]
with wave.open(wav) as w:
    assert w.getframerate() == 16000 and w.getnchannels() == 1, '16 kHz mono bekleniyor'
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
T = len(x) / 16000
try:
    cip = subprocess.run(['sysctl', '-n', 'machdep.cpu.brand_string'], capture_output=True, text=True).stdout.strip()
except Exception:
    cip = platform.processor()
sonuc = {'ses_sn': round(T, 1), 'makine': cip, 'cekirdek': os.cpu_count(), 'motorlar': []}


def log(s):
    print(s, flush=True)
    with open('kiyas_cikti.txt', 'a', encoding='utf-8') as f:
        f.write(s + '\n')


def kaydet():
    with open('kiyas_sonuc.json', 'w', encoding='utf-8') as f:
        json.dump(sonuc, f, ensure_ascii=False, indent=1)


def mlx(repo):
    import mlx_whisper
    t0 = time.time()
    mlx_whisper.transcribe(x[:16000 * 8], path_or_hf_repo=repo, language='tr', word_timestamps=True)  # indirme ve ısınma
    yukle = time.time() - t0
    t1 = time.time()
    r = mlx_whisper.transcribe(x, path_or_hf_repo=repo, language='tr', word_timestamps=True,
                               condition_on_previous_text=False)
    sure = time.time() - t1
    out = [dict(s=round(s['start'], 3), e=round(s['end'], 3), t=s['text'],
                w=[[w['word'], round(w['start'], 3), round(w['end'], 3), round(float(w.get('probability', 0)), 3)]
                   for w in s.get('words', [])]) for s in r['segments']]
    return yukle, sure, out


def fw():
    from faster_whisper import WhisperModel
    t0 = time.time()
    m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=max(2, (os.cpu_count() or 4) - 1))
    ayar = dict(language='tr', beam_size=5, vad_filter=True, word_timestamps=True, condition_on_previous_text=False)
    segs, _ = m.transcribe(x[:16000 * 8], **ayar); list(segs)  # ısınma
    yukle = time.time() - t0
    t1 = time.time()
    segs, _ = m.transcribe(x, **ayar)
    out = [dict(s=round(s.start, 3), e=round(s.end, 3), t=s.text,
                w=[[w.word, round(w.start, 3), round(w.end, 3), round(w.probability, 3)] for w in (s.words or [])])
           for s in segs]
    return yukle, time.time() - t1, out


open('kiyas_cikti.txt', 'w').close(); kaydet()
log(f'Mac: {cip}, {os.cpu_count()} çekirdek · ses {T:.0f} sn')
motorlar = [('mlx_turbo', lambda: mlx('mlx-community/whisper-large-v3-turbo')),
            ('mlx_large_v3', lambda: mlx('mlx-community/whisper-large-v3-mlx')),
            ('fw_turbo', fw)]
for ad, f in motorlar:
    log(f'{ad}: başladı (ilk seferde model indiriliyor)')
    o = {'ad': ad}
    try:
        yukle, sure, out = f()
        with open(f'kiyas_{ad}.jsonl', 'w', encoding='utf-8') as g:
            for s in out:
                g.write(json.dumps(s, ensure_ascii=False) + '\n')
        o.update(yukleme_ve_isinma_sn=round(yukle, 1), dokum_sn=round(sure, 1), gercek_zamanin_kati=round(T / sure, 1),
                 kelime=sum(len(s['w']) for s in out))
        log(f"{ad}: döküm {o['dokum_sn']} sn (gerçek zamanın {o['gercek_zamanin_kati']} katı), {o['kelime']} kelime")
    except Exception as e:
        o['hata'] = f'{type(e).__name__}: {e}'[:300]
        log(f'{ad}: HATA {o["hata"]}')
    sonuc['motorlar'].append(o); kaydet()
log('BİTTİ')
