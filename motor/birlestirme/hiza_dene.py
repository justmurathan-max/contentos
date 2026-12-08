#!/usr/bin/env python3
"""Katman hizası denemesi (27 Kas, 7 beceri): sıra numarası karesinde yazılı saydam bir katman (kare k'de k. kutu yanar) siyah bir
videonun üstüne birleştirme motorunun süzgeciyle bindirilir; her çıktı karesinde hangi katman karesinin göründüğü okunur. Ana video
motorun bölümü gibi kurulur: art arda mp4 parçaları (concat), katman bir parçanın başında başlar ve o parçanın sonunda biter.
Kullanım: python3 hiza_dene.py KLASOR [fps_pay fps_payda]"""
import sys, os, subprocess, numpy as np
D = sys.argv[1]; FN, FD = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (30000, 1001); FPS = f'{FN}/{FD}'
os.makedirs(D, exist_ok=True); N = 61; W, H, K = 16 * N, 32, 16
L = os.path.join(D, f'katman_{FN}_{FD}_{N}.webm')
a = np.zeros((N, H, W, 4), np.uint8)
for k in range(N): a[k, :, k * K:(k + 1) * K] = 255
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-framerate', FPS, '-i', '-', '-c:v', 'libvpx-vp9',
                '-pix_fmt', 'yuva420p', '-b:v', '0', '-crf', '24', '-auto-alt-ref', '0', L], input=a.tobytes(), check=True)
def parca(n):
    p = os.path.join(D, f'parca_{FN}_{FD}_{W}_{n}.mp4')
    if not os.path.exists(p):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=black:s={W}x{H}:r={FPS}', '-frames:v', str(n), '-c:v', 'libx264', '-preset', 'ultrafast',
                        '-bf', '0', '-r', FPS, '-pix_fmt', 'yuv420p', p], check=True)
    return p
SUZGEC = {
 'eski': lambda ofs: f"trim=start_frame=0:end_frame={N},setpts=PTS-STARTPTS+{ofs}/({FPS})/TB",
 'yeni': lambda ofs: f"trim=start_frame=0:end_frame={N},tpad=stop_mode=clone:stop=1,settb=AVTB,setpts=(N+{ofs}-0.5+0.5*not(N+{ofs}))*{FD}/{FN}/TB",
}
def dene(ad, once, sonra=(7,)):
    ofs = sum(once); gir = []; fl = []; k = 0
    for n in list(once) + [N] + list(sonra):
        gir += ['-i', parca(n)]; fl.append(f"[{k}:v]trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v{k}]"); k += 1
    fl.append(''.join(f'[v{i}]' for i in range(k)) + f'concat=n={k}:v=1:a=0[c0]')
    fl = ';'.join(fl) + f";[{k}:v]{SUZGEC[ad](ofs)}[u1];[c0][u1]overlay=0:0:eof_action=pass:format=auto,format=gray[o]"
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y'] + gir + ['-c:v', 'libvpx-vp9', '-i', L, '-filter_complex', fl, '-map', '[o]', '-f', 'rawvideo', '-'], capture_output=True)
    if r.returncode: print(ad, 'HATA', r.stderr.decode()[-300:]); return False
    z = np.frombuffer(r.stdout, np.uint8).reshape(-1, H, W).astype(np.float32)
    gor = [(int(m.argmax()) if m.max() > 100 else None) for m in (f.reshape(H, N, K).mean(axis=(0, 2)) for f in z)]
    beklenen = [None] * ofs + list(range(N)) + [None] * sum(sonra); tamam = gor == beklenen and len(z) == len(beklenen)
    yanlis = [(i - ofs, g) for i, (g, b) in enumerate(zip(gor, beklenen)) if g != b]
    print(f"{ad:5s} önceki parçalar {str(list(once)):32s} başlangıç {ofs:5d}: {'TAMAM' if tamam else 'YANLIŞ'} · {len(z)} kare"
          + ('' if tamam else f' · yanlış {len(yanlis)} kare (katmana göre kare, görünen): {yanlis[:5]} … {yanlis[-3:]}'))
    return tamam
v = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True).stdout.split('\n')[0]; print(v, '·', FPS)
sonuc = {}
for once in ([], [35], [41], [20, 21], [105], [131], [74, 238, 300, 133, 103, 162], [596], [132, 152, 312], [74, 238, 300, 133, 103, 162, 367, 133, 140, 148, 101, 31], [1798, 132]):
    for ad in SUZGEC: sonuc.setdefault(ad, []).append(dene(ad, once))
print({ad: f'{sum(x)}/{len(x)}' for ad, x in sonuc.items()})
