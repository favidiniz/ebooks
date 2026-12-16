#!/bin/bash
cd /tmp/claude-0/s/581630502066/scratchpad
OUT=/home/user/ebooks/caso-real-jhara
for spec in "$@"; do n=${spec%%:*}; d=${spec##*:}
  rm -rf fr_$n; node frames.js anim/$n.html fr_$n $d 30 || exit 1
  ffmpeg -y -loglevel error -framerate 30 -i fr_$n/f%04d.jpg -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -movflags +faststart $OUT/${n}_animada.mp4
  last=$(ls fr_$n | tail -1); python3 -c "from PIL import Image;Image.open('fr_$n/$last').save('$OUT/${n}.png')"
  echo "$n done"; done
