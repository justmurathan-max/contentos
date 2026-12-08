"""B (yan liste) için arka plan: Ajan Renkli V2 179,60 sn'den 4K kareler, kamera geniş planla Berk'in sağa alındığı plan arasında.
Kamera imza eğrisiyle (0.45, 0, 0.1, 1) 180,55 -> 181,35 sn. Çıktı: bg/b_0000.jpg ... (1920x1080)."""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

KAYNAK = "/mnt/user-data/uploads/Claude Video Edit/ContentOS/playground/yan_liste/v2/kaynak/ham_4a_179_6.mov"
CIK = Path(__file__).resolve().parent / "bg"
CIK.mkdir(exist_ok=True)
T0, FPS, W4, H4 = 179.60, 25, 3840, 2160
GENIS = (0.0, 0.0, 3840.0, 2160.0)
HEDEF = (57.0, 59.0, 57.0 + 2648.0, 59.0 + 1489.5)
K0, K1 = 180.55, 181.35


def bez(x1, y1, x2, y2, p):
    p = min(1, max(0, p)); t = p
    for _ in range(14):
        x = 3*(1-t)**2*t*x1 + 3*(1-t)*t*t*x2 + t**3 - p
        dx = 3*(1-t)**2*x1 + 6*(1-t)*t*(x2-x1) + 3*t*t*(1-x2)
        t = min(1, max(0, t - x / max(dx, 1e-6)))
    return 3*(1-t)**2*t*y1 + 3*(1-t)*t*t*y2 + t**3


def kutu(t):
    u = bez(.45, 0, .1, 1, (t - K0) / (K1 - K0))
    return tuple(a + (b - a) * u for a, b in zip(GENIS, HEDEF))


p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", KAYNAK, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
n = 0
boy = W4 * H4 * 3
while True:
    b = p.stdout.read(boy)
    if len(b) < boy:
        break
    t = T0 + n / FPS
    im = Image.frombuffer("RGB", (W4, H4), b, "raw", "RGB", 0, 1)
    im.resize((1920, 1080), Image.LANCZOS, box=kutu(t)).save(CIK / f"b_{n:04d}.jpg", quality=93)
    n += 1
p.wait()
print("kare", n)
