#!/bin/bash
# ContentOS akışı: sıradaki bütün videolarda makinenin işlerini yürütür (ham kesim, harita girdisi, plan, önizleme, bütün video),
# Claude'un ya da Murathan'ın işine gelince durur. Durum: bu klasördeki AKIS.md. Kurulum bir kere: «ham-kesim/Ham Kesim Kurulum».
cd "$(dirname "$0")" || exit 1
VENV="$HOME/Library/Application Support/ContentOS/hk-venv"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
if [ ! -x "$VENV/bin/python" ]; then
  echo "Önce ham-kesim klasöründeki «Ham Kesim Kurulum» dosyasına çift tıkla."
  read -n1 -r -p "Kapatmak için bir tuşa bas."; exit 1
fi
echo "ContentOS akışı başladı ($(date '+%d.%m %H:%M')). Bu pencere açık kalsın; iş bitene kadar Mac uyumaz."
echo
caffeinate -ims "$VENV/bin/python" -u akis.py calis "$@" 2>&1 | tee -a "akis_gunlugu.txt"
echo
echo "Akış durdu ($(date '+%d.%m %H:%M')). Kimde ne beklediği: AKIS.md"
read -n1 -r -p "Kapatmak için bir tuşa bas."
