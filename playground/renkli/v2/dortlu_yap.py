"""Dört renk varyantı: her biri ayrı 1080p mp4 ve 2x2 ızgara (aynı anda oynar), v19 sesiyle."""
import subprocess

SES = "/mnt/user-data/uploads/Claude Video Edit/ContentOS/playground/renkli/kaynak/v19_dongu_1080.mov"
F = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
AD = {"A": "A · Tek renk, gümüş ikon", "B": "B · İki renk, gümüş ikon", "C": "C · Beyaz neon, renkli ikon", "D": "D · Tek renk, renkli ikon"}
ff = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)

for v in "ABCD":
    ff("-framerate", "25", "-i", f"cikti_kare/{v}_%04d.jpg", "-i", SES, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast",
       "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"renkli_dongu_v2{v}_1080.mp4")

girdiler, fc = [], []
for i, v in enumerate("ABCD"):
    girdiler += ["-framerate", "25", "-i", f"cikti_kare/{v}_%04d.jpg"]
    fc.append(f"[{i}:v]scale=960:540:flags=lanczos,drawtext=fontfile={F}:text='{AD[v]}':fontcolor=white:fontsize=28:x=24:y=20:"
              f"shadowcolor=black@0.8:shadowx=2:shadowy=2[v{i}]")
fc.append("[v0][v1][v2][v3]xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0[g]")
ff(*girdiler, "-i", SES, "-filter_complex", ";".join(fc), "-map", "[g]", "-map", "4:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
   "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", "renkli_dongu_v2_dortlu.mp4")
print("tamam")
