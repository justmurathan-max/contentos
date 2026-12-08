"""Kendini Eğit 'Google gibi' sahnesi: dört hal ayrı 1080p mp4 ve 2x2 ızgara, V2'nin sesiyle."""
import subprocess

SES = "/mnt/user-data/uploads/Claude Video Edit/ContentOS/playground/kendini_egit/kaynak/ke_ses_444_85.wav"
F = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
AD = {"A": "A · Tek renk, gümüş ikon", "B": "B · İki renk, gümüş ikon", "C": "C · Beyaz neon, renkli ikon", "D": "D · Tek renk, renkli ikon"}
ff = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)

for v in "ABCD":
    ff("-framerate", "25", "-i", f"cikti_kare/{v}_%04d.jpg", "-i", SES, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast",
       "-crf", "17", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"ke_google_{v}_1080.mp4")

girdiler, fc = [], []
for i, v in enumerate("ABCD"):
    girdiler += ["-framerate", "25", "-i", f"cikti_kare/{v}_%04d.jpg"]
    fc.append(f"[{i}:v]scale=960:540:flags=lanczos,drawtext=fontfile={F}:text='{AD[v]}':fontcolor=white:fontsize=28:x=24:y=h-th-22:"
              f"shadowcolor=black@0.8:shadowx=2:shadowy=2[v{i}]")
fc.append("[v0][v1][v2][v3]xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0[g]")
ff(*girdiler, "-i", SES, "-filter_complex", ";".join(fc), "-map", "[g]", "-map", "4:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
   "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", "ke_google_dortlu.mp4")
ff("-ss", "12.2", "-i", "ke_google_dortlu.mp4", "-frames:v", "1", "-vf", "scale=1280:720", "-q:v", "3", "ke_google_kare.jpg")
print("tamam")
