"""Uzun videonun 9:16 vekilinden ses dalgası (Shorts şeridinin arkasındaki dalga, 23 Kas).
Kullanım: python3 dalga_cikar.py cikti.json parca_00.mp4 parca_01.mp4 ...
Parçaların sesi sırayla açılır (mono, 2000 Hz); 0,5 sn'lik pencerelerde RMS, dB'ye çevrilir,
5. ve 99. yüzdelik arası 0–100'e yayılır. Çıktı: {"adim": 0.5, "v": [...], "sure": sn}. ffmpeg ister, numpy istemez."""
import sys, json, subprocess, math, array

HZ, ADIM = 2000, 0.5
cikti, parcalar = sys.argv[1], sys.argv[2:]
pcm = array.array('h')
for p in parcalar:
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '1', '-ar', str(HZ), '-f', 's16le', '-'], capture_output=True, check=True)
    a = array.array('h'); a.frombytes(r.stdout[:len(r.stdout) // 2 * 2]); pcm.extend(a)
n = int(HZ * ADIM); db = []
for i in range(0, len(pcm), n):
    w = pcm[i:i + n]
    if len(w) < n // 4: break
    rms = math.sqrt(sum(s * s for s in w) / len(w)) or 1e-9
    db.append(20 * math.log10(rms / 32768))
s = sorted(db); lo, hi = s[int(len(s) * .05)], s[max(0, int(len(s) * .99) - 1)]
v = [max(0, min(100, round((d - lo) / ((hi - lo) or 1) * 100))) for d in db]
json.dump({'adim': ADIM, 'v': v, 'sure': round(len(pcm) / HZ, 2)}, open(cikti, 'w'), separators=(',', ':'))
print(cikti, len(v), 'değer,', round(len(pcm) / HZ, 1), 'sn, dB', round(lo, 1), 'ile', round(hi, 1))
