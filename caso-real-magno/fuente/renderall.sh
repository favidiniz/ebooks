#!/bin/bash
# uso: ./renderall.sh 01:6.5 02:7 ...   → MP4 (H.264 30fps CRF15 yuv420p faststart) + PNG del último cuadro
set -e
HERE=$(cd "$(dirname "$0")" && pwd); WORK=${WORK:-/tmp/magno_frames}; OUT=${OUT:-$HERE/../entrega}
export NODE_PATH=${NODE_PATH:-/opt/node22/lib/node_modules}
mkdir -p "$OUT/Videos" "$OUT/Imagenes"
for spec in "$@"; do n=${spec%%:*}; d=${spec##*:}
  rm -rf "$WORK/fr_$n"; node "$HERE/frames.js" $n.html "$WORK/fr_$n" $d 30
  ffmpeg -y -loglevel error -framerate 30 -i "$WORK/fr_$n/f%04d.jpg" -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -movflags +faststart "$OUT/Videos/MAGNO_$n.mp4"
  node "$HERE/frames.js" $n.html "$WORK/png_$n" 0 30 $d >/dev/null && cp "$WORK/png_$n/f0000.png" "$OUT/Imagenes/MAGNO_$n.png"
  ffmpeg -v error -i "$OUT/Videos/MAGNO_$n.mp4" -f null - && echo "$n ok ($d s)"; done
