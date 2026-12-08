#!/bin/bash
# ContentOS panosunu açar ve kayıtlar değiştikçe yeniler.
# Bu pencere açık kaldıkça pano canlıdır; kapatınca pano son haliyle kalır.
cd "$(dirname "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1

# python3: önce Homebrew, sonra geliştirici araçları kuruluysa sistemdeki.
PY=""
for aday in /opt/homebrew/bin/python3 /usr/local/bin/python3; do
  if [ -x "$aday" ]; then PY="$aday"; break; fi
done
if [ -z "$PY" ] && xcode-select -p >/dev/null 2>&1 && [ -x /usr/bin/python3 ]; then
  PY=/usr/bin/python3
fi
if [ -z "$PY" ]; then
  bulunan="$(command -v python3 2>/dev/null)"
  if [ -n "$bulunan" ] && [ "$bulunan" != "/usr/bin/python3" ]; then PY="$bulunan"; fi
fi

if [ -z "$PY" ]; then
  echo "python3 bulunamadı. Pano son yazılan veriyle açılıyor; canlı yenileme için python3 gerekir."
  open pano.html
  exit 1
fi
exec "$PY" pano-arac.py izle --ac
