#!/usr/bin/env python3
# dokum_mlx.py: MLX döküm. Mac'in kendisinde, Apple çipinde, ayrı ortamda (~/Library/Application Support/ContentOS/mlx-venv) çalışır;
# dokum.py bunu ayrı süreç olarak çağırır. 16 kHz mono WAV'ı whisper-large-v3-turbo (MLX) ile kelime zamanlı döker.
# Çıktı satırı dokum.py ile aynı: {s, e, t, w=[[kelime, s, e, olasılık], ...]}.
# 27 Kasım kıyası (7-yapay-zeka-isi, 5 dk): faster-whisper ile aynı model, kelime farkı %2,1, zaman farkı ortanca 0 ms, 2,6 kat hızlı.
# Kullanım: python dokum_mlx.py SES_16K.wav CIKTI.jsonl
import json, sys, time, wave
import numpy as np
import mlx_whisper

MODEL = 'mlx-community/whisper-large-v3-turbo'

wav, out = sys.argv[1], sys.argv[2]
with wave.open(wav) as w:
    assert w.getframerate() == 16000 and w.getnchannels() == 1 and w.getsampwidth() == 2, '16 kHz mono 16 bit bekleniyor'
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
t0 = time.time()
r = mlx_whisper.transcribe(x, path_or_hf_repo=MODEL, language='tr', word_timestamps=True, condition_on_previous_text=False)
with open(out, 'w', encoding='utf-8') as f:
    for s in r['segments']:
        f.write(json.dumps(dict(s=round(s['start'], 3), e=round(s['end'], 3), t=s['text'],
                                w=[[k['word'], round(k['start'], 3), round(k['end'], 3), round(float(k.get('probability', 0)), 3)]
                                   for k in s.get('words', [])]), ensure_ascii=False) + '\n')
print(json.dumps({'ses_sn': round(len(x) / 16000, 1), 'sure_sn': round(time.time() - t0, 1), 'parca': len(r['segments'])}))
