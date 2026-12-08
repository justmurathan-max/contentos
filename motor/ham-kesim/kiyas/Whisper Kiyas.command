#!/bin/bash
# Döküm kıyası: 7 yapay zeka işi videosunun yaka mikrofonundan 5 dakikayı mevcut araçla (faster-whisper) ve MLX ile döker.
# Sonuç bu klasörde: kiyas_sonuc.json, kiyas_cikti.txt, kiyas_*.jsonl. İlk seferde paketler ve modeller indirilir (yaklaşık 6 GB).
cd "$(dirname "$0")" || exit 1
export PATH="/opt/homebrew/bin:/usr/local/bin:$HOME/.local/bin:$PATH"
bitir() { echo; read -n1 -r -p "Kapatmak için bir tuşa bas."; exit "${1:-0}"; }
DESTEK="$HOME/Library/Application Support/ContentOS"
VENV="$DESTEK/whisper-kiyas-venv"
command -v ffmpeg >/dev/null || { echo "ffmpeg bulunamadı. Claude'a yazman yeterli."; bitir 1; }
mkdir -p "$DESTEK"
if [ ! -x "$VENV/bin/python" ]; then
  echo "Deneme ortamı kuruluyor (bir kere)..."
  if command -v uv >/dev/null; then
    uv venv -q --python 3.12 "$VENV" || { echo "Ortam kurulamadı. Claude'a yazman yeterli."; bitir 1; }
  else
    PY=""
    for p in /opt/homebrew/bin/python3.12 /opt/homebrew/bin/python3.13 /opt/homebrew/bin/python3 /usr/local/bin/python3 /usr/bin/python3; do
      [ -x "$p" ] && PY="$p" && break
    done
    [ -n "$PY" ] || { echo "Python bulunamadı. Claude'a yazman yeterli."; bitir 1; }
    "$PY" -m venv "$VENV" || { echo "Ortam kurulamadı. Claude'a yazman yeterli."; bitir 1; }
  fi
fi
echo "Paketler kuruluyor (mlx-whisper, faster-whisper)..."
if command -v uv >/dev/null && grep -q "uv" "$VENV/pyvenv.cfg" 2>/dev/null; then
  VIRTUAL_ENV="$VENV" uv pip install -q mlx-whisper faster-whisper numpy || { echo "Paketler kurulamadı. Claude'a yazman yeterli."; bitir 1; }
else
  "$VENV/bin/python" -m pip install -q --upgrade pip >/dev/null 2>&1
  "$VENV/bin/python" -m pip install -q mlx-whisper faster-whisper numpy || { echo "Paketler kurulamadı. Claude'a yazman yeterli."; bitir 1; }
fi
SES="../../../videolar/7-yapay-zeka-isi/kurgu/ses_yan_16k.wav"
ffmpeg -v error -y -ss 300 -t 300 -i "$SES" -ac 1 -ar 16000 deneme_5dk.wav || { echo "Ses kesilemedi."; bitir 1; }
echo "Kıyas başladı ($(date '+%H:%M')). İlk seferde modeller indirilir, 15-20 dakika sürebilir. Pencere açık kalsın."
echo
caffeinate -ims "$VENV/bin/python" -u whisper_kiyas.py deneme_5dk.wav
echo
echo "Bitti. Claude'a 'bitti' yazman yeterli."
bitir 0
