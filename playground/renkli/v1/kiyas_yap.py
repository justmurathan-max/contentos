"""Panoya giden karşılaştırma klipleri: önce yeni hali, sonra şu anki hali (720p, sağ üstte küçük ad).
python3 kiyas_yap.py <yeni.mp4> <şu_anki.mov> <yeni_adı> <çıktı.mp4>"""
import subprocess, sys

yeni, eski, ad, cik = sys.argv[1:5]
F = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"


def etiket(metin):
    m = metin.replace(":", "\\:").replace("'", "’")
    return (f"drawtext=fontfile={F}:text='{m}':fontcolor=white:fontsize=30:x=w-tw-40:y=34:"
            "shadowcolor=black@0.7:shadowx=2:shadowy=2")


fc = (f"[0:v]scale=1280:720:flags=lanczos,setsar=1,fps=25,{etiket(ad)}[a];"
      f"[1:v]scale=1280:720:flags=lanczos,setsar=1,fps=25,{etiket('ŞU ANKİ (Ajan v19)')}[b];"
      "[0:a]aresample=48000[aa];[1:a]aresample=48000[ba];"
      "[a][aa][b][ba]concat=n=2:v=1:a=1[v][au]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", yeni, "-i", eski, "-filter_complex", fc, "-map", "[v]", "-map", "[au]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", cik], check=True)
print("tamam", cik)
