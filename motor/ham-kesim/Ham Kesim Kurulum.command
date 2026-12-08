#!/bin/bash
# ContentOS motorları (ham kesim, harita, birleştirme): bu Mac'te tek seferlik kurulum.
# Python ortamı ve döküm modeli iCloud'un dışına, ~/Library/Application Support/ContentOS altına kurulur. Hiçbir sistem ayarına dokunmaz.
cd "$(dirname "$0")" || exit 1
DESTEK="$HOME/Library/Application Support/ContentOS"
VENV="$DESTEK/hk-venv"
export PATH="/opt/homebrew/bin:/usr/local/bin:$HOME/.local/bin:$PATH"
bitir() { echo; read -n1 -r -p "Kapatmak için bir tuşa bas."; exit "${1:-0}"; }

echo "ContentOS ham kesim kurulumu başlıyor."
command -v ffmpeg >/dev/null || { echo "ffmpeg bulunamadı. Homebrew ile kurulu olmalı (brew install ffmpeg)."; bitir 1; }
mkdir -p "$DESTEK"

if [ ! -x "$VENV/bin/python" ]; then
  if command -v uv >/dev/null; then
    echo "Python ortamı kuruluyor (uv, Python 3.12)."
    uv venv --python 3.12 "$VENV" || bitir 1
  else
    PY=""
    for p in /opt/homebrew/bin/python3 /usr/local/bin/python3 /usr/bin/python3; do [ -x "$p" ] && PY="$p" && break; done
    [ -n "$PY" ] || { echo "Python bulunamadı."; bitir 1; }
    echo "Python ortamı kuruluyor ($("$PY" --version 2>&1))."
    "$PY" -m venv "$VENV" || bitir 1
  fi
fi

echo "Paketler kuruluyor (numpy, rapidfuzz, faster-whisper, pypdf, OpenCV, Pillow)."
if command -v uv >/dev/null && [ -f "$VENV/pyvenv.cfg" ] && grep -q "uv" "$VENV/pyvenv.cfg"; then
  VIRTUAL_ENV="$VENV" uv pip install -q numpy rapidfuzz faster-whisper pypdf opencv-python-headless pillow || bitir 1
else
  "$VENV/bin/python" -m pip install -q --upgrade pip
  "$VENV/bin/python" -m pip install -q numpy rapidfuzz faster-whisper pypdf opencv-python-headless pillow || bitir 1
fi

echo "Döküm modeli indiriliyor (bir kere, yaklaşık 1,6 GB)."
"$VENV/bin/python" -c "from faster_whisper import WhisperModel; WhisperModel('mobiuslabsgmbh/faster-whisper-large-v3-turbo', device='cpu', compute_type='int8'); print('model hazır')" || bitir 1

"$VENV/bin/python" -c "import sys, cv2, PIL; print('Python', sys.version.split()[0], '· OpenCV', cv2.__version__)" || bitir 1
# MLX (27 Kasım): Apple çipinde döküm MLX ile (aynı model, 2,6 kat hızlı). Ayrı ortam; olmazsa döküm faster-whisper ile sürer.
if [ "$(uname -m)" = "arm64" ]; then
  MLX="$DESTEK/mlx-venv"
  if [ ! -x "$MLX/bin/python" ]; then
    echo "MLX ortamı kuruluyor (Apple çipinde hızlı döküm)."
    if command -v uv >/dev/null; then
      uv venv -q --python 3.12 "$MLX"
    else
      PYM=""
      for p in /opt/homebrew/bin/python3.12 /opt/homebrew/bin/python3.13 /usr/local/bin/python3.12 /usr/local/bin/python3.13 /usr/bin/python3; do [ -x "$p" ] && PYM="$p" && break; done
      [ -n "$PYM" ] && "$PYM" -m venv "$MLX"
    fi
  fi
  if [ -x "$MLX/bin/python" ]; then
    if command -v uv >/dev/null && grep -q "uv" "$MLX/pyvenv.cfg" 2>/dev/null; then
      VIRTUAL_ENV="$MLX" uv pip install -q mlx-whisper numpy
    else
      "$MLX/bin/python" -m pip install -q --upgrade pip >/dev/null 2>&1
      "$MLX/bin/python" -m pip install -q mlx-whisper numpy
    fi
    if "$MLX/bin/python" -c "import mlx_whisper" 2>/dev/null; then
      echo "MLX modeli hazırlanıyor (bir kere, yaklaşık 1,6 GB; indirildiyse atlanır)."
      if "$MLX/bin/python" -c "import numpy as np, mlx_whisper; mlx_whisper.transcribe(np.zeros(16000, np.float32), path_or_hf_repo='mlx-community/whisper-large-v3-turbo', language='tr')" >/dev/null 2>&1; then
        date '+%Y-%m-%d %H:%M' > "$MLX/HAZIR"
        echo "MLX hazır: döküm bundan sonra MLX ile yapılır."
        DENEME="kiyas/deneme_5dk.wav"
        if [ -f "$DENEME" ]; then
          echo "Döküm denemesi (5 dakikalık ses)..."
          "$VENV/bin/python" hamkes.py dokum "$DENEME" "kiyas/motor_mlx_$(date +%H%M%S).jsonl"
        fi
      else
        echo "MLX modeli hazırlanamadı; döküm faster-whisper ile sürer."
      fi
    else
      echo "MLX kurulamadı; döküm faster-whisper ile sürer."
    fi
  fi
fi

"$VENV/bin/python" hamkes.py durum
echo
echo "Kurulum tamam. Sırayı başlatmak için «Ham Kesim Sirasi» dosyasına çift tıkla."
bitir 0
