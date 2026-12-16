#!/bin/bash
# Uso: ./renderall.sh [01 02 ...]  → MP4 + PNG (último cuadro) en ../entrega/
set -e
cd "$(dirname "$0")"
OUT=../entrega; mkdir -p $OUT/Videos $OUT/Imagenes
IDS=${@:-01 02 03 04 05 06 07 08 09 10}
for id in $IDS; do
  node frames.js $id 30
  ffmpeg -loglevel error -y -framerate 30 -i frames/$id/%04d.png -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -movflags +faststart $OUT/Videos/GRETA_$id.mp4
  last=$(ls frames/$id | tail -1); cp frames/$id/$last $OUT/Imagenes/GRETA_$id.png
  ffmpeg -v error -i $OUT/Videos/GRETA_$id.mp4 -f null - && echo "ok $id"
done
