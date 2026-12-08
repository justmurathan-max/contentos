"""Karşılaştırma panosu ve sırayla gösteren klip: Mevcut, A, B, C, D (aynı an, 3. madde söyleniyor)."""
import shutil, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

KOK = Path(__file__).resolve().parent
C = KOK / "cikti"
shutil.copy("/mnt/user-data/uploads/Claude Video Edit/ContentOS/playground/yan_liste/kaynak/mevcut_168_4.png", C / "mevcut.png")
F = "/usr/share/fonts/opentype/inter/"
f_bas = lambda s: ImageFont.truetype(F + "Inter-Bold.otf", s)
f_yazi = lambda s: ImageFont.truetype(F + "Inter-Medium.otf", s)

KARELER = [
    ("mevcut", "Şu anki hali", "Ajan v19, 2:48"),
    ("A", "A · Büyük halka", "Kuralın büyütülmüş hali; söylenen parlar, biten söner"),
    ("B", "B · Neon rakam", "Halka yok; rakam ışıktan, uzun madde iki satır"),
    ("C", "C · Tek odak", "Söylenen madde büyük; bitenler üstte küçük"),
    ("D", "D · Neon başlık", "Başlık ışıktan; maddeler sıkı yığın"),
]


def etiket(im, bas, alt, olcek=1.0):
    """Karenin sağ üstüne küçük ad: gölgeli beyaz yazı, kutu yok."""
    d = ImageDraw.Draw(im)
    fb, fa = f_bas(round(30 * olcek)), f_yazi(round(20 * olcek))
    W = im.width
    pad = round(36 * olcek)
    wb = d.textlength(bas, font=fb)
    wa = d.textlength(alt, font=fa)
    katman = Image.new("RGBA", im.size, (0, 0, 0, 0))
    k = ImageDraw.Draw(katman)
    for dx, dy in ((2, 2), (0, 2), (2, 0)):
        k.text((W - pad - wb + dx, pad + dy), bas, font=fb, fill=(0, 0, 0, 200))
        k.text((W - pad - wa + dx, pad + round(42 * olcek) + dy), alt, font=fa, fill=(0, 0, 0, 200))
    katman = katman.filter(ImageFilter.GaussianBlur(2))
    im.alpha_composite(katman)
    d = ImageDraw.Draw(im)
    d.text((W - pad - wb, pad), bas, font=fb, fill=(255, 255, 255, 255))
    d.text((W - pad - wa, pad + round(42 * olcek)), alt, font=fa, fill=(205, 205, 210, 255))


# 1) sırayla gösteren klip (1280x720, her kare 2,5 sn)
kare_dir = KOK / "klip_kareleri"
kare_dir.mkdir(exist_ok=True)
for i, (ad, bas, alt) in enumerate(KARELER):
    im = Image.open(C / f"{ad}.png").convert("RGBA")
    etiket(im, bas, alt)
    im.convert("RGB").save(kare_dir / f"{i}.png")
liste = KOK / "klip_liste.txt"
liste.write_text("".join(f"file '{kare_dir / f'{i}.png'}'\nduration 2.5\n" for i in range(len(KARELER))) + f"file '{kare_dir / f'{len(KARELER)-1}.png'}'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(liste),
                "-vf", "scale=1280:720:flags=lanczos,fps=25,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                "-movflags", "+faststart", str(KOK / "yan_liste_v1_klip.mp4")], check=True)

# 2) pano: 3x2, son hücre açıklama
W, H = 1920, 1080
pano = Image.new("RGB", (W, H), (14, 14, 16))
cw, ch = 624, 351
ox, oy, gx, gy = 12, 60, 12, 120
d = ImageDraw.Draw(pano)
d.text((ox + 4, 16), "Yan liste varyasyonları · aynı an: 3. madde söyleniyor (1–2 bitti, 4 sırada)", font=f_bas(24), fill=(235, 235, 238))
for i, (ad, bas, alt) in enumerate(KARELER):
    x, y = ox + (i % 3) * (cw + gx), oy + (i // 3) * (ch + gy)
    pano.paste(Image.open(C / f"{ad}.png").convert("RGB").resize((cw, ch), Image.LANCZOS), (x, y))
    d.text((x + 2, y + ch + 12), bas, font=f_bas(24), fill=(255, 255, 255) if ad != "mevcut" else (190, 190, 195))
    d.text((x + 2, y + ch + 46), alt, font=f_yazi(18), fill=(160, 160, 166))
x, y = ox + 2 * (cw + gx), oy + (ch + gy)
satirlar = ["Ortak olanlar", "Berk sağda, biraz daha geniş kadraj;", "sol taraf düz kararır; neon ışık ve", "yazı gölgesi kanalın kendi dilinden.",
            "", "Sıradaki madde yazısıyla gelmez,", "yalnız yeri sönük durur.", "", "Beğendiğini söyle, onu hareketle çizeyim."]
for j, s in enumerate(satirlar):
    d.text((x + 8, y + 18 + j * 34), s, font=f_bas(22) if j == 0 else f_yazi(20), fill=(235, 235, 238) if j == 0 else (170, 170, 176))
pano.save(KOK / "yan_liste_v1_pano.jpg", quality=90)
pano.resize((1280, 720), Image.LANCZOS).save(KOK / "yan_liste_v1_kare.jpg", quality=88)
print("tamam")
