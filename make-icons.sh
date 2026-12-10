#!/bin/sh
# Genera icone e banner PNG dalle immagini SVG (serve rsvg-convert)
set -e
cd "$(dirname "$0")"
python3 gen.py
R=../app/src/main/res
rsvg-convert -w 1024 icon.svg -o /tmp/icon_round.png
printf '<svg xmlns="http://www.w3.org/2000/svg" width="108" height="108" viewBox="0 0 108 108"><image x="21" y="21" width="66" height="66" href="/tmp/icon_round.png"/></svg>' > /tmp/fg.svg
for d in mdpi:1 hdpi:1.5 xhdpi:2 xxhdpi:3 xxxhdpi:4; do
  n=${d%%:*}; m=${d##*:}
  mkdir -p $R/mipmap-$n
  rsvg-convert -w $(python3 -c "print(int(48*$m))") icon.svg -o $R/mipmap-$n/ic_launcher.png
  rsvg-convert -w $(python3 -c "print(int(108*$m))") /tmp/fg.svg -o $R/mipmap-$n/ic_launcher_fg.png
done
mkdir -p $R/drawable-xhdpi
rsvg-convert -w 640 banner.svg -o $R/drawable-xhdpi/banner.png
echo "Icone generate"
