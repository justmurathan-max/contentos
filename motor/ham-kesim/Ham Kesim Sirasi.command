#!/bin/bash
# ContentOS ham kesim sırası: ham.json'u olan ve sırada bekleyen bütün videoları aşama aşama işler (ses, eşleme, döküm, karar, aralık,
# denetim, çizim, son ses, kare denetimi, kayıt). Süre sınırı yok; yarıda kalırsa yeniden çift tıklayınca kaldığı yerden sürer.
cd "$(dirname "$0")" || exit 1
VENV="$HOME/Library/Application Support/ContentOS/hk-venv"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
if [ ! -x "$VENV/bin/python" ]; then
  echo "Önce «Ham Kesim Kurulum» dosyasına çift tıkla."
  read -n1 -r -p "Kapatmak için bir tuşa bas."; exit 1
fi
echo "Ham kesim sırası başladı ($(date '+%d.%m %H:%M')). Bu pencere açık kalsın; iş bitene kadar Mac uyumaz."
echo "Durum: bu klasördeki SIRA.md"
echo
caffeinate -ims "$VENV/bin/python" -u hamkes.py calis "$@" 2>&1 | tee -a "sira_gunlugu.txt"
echo
echo "Sıra bitti ($(date '+%d.%m %H:%M'))."
read -n1 -r -p "Kapatmak için bir tuşa bas."
