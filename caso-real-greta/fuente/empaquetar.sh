#!/bin/bash
# Vista previa del carrusel completo + ZIP de entrega
set -e
cd "$(dirname "$0")/../entrega"
ls Videos/GRETA_*.mp4 | sort | sed "s|^|file '|;s|$|'|" > lista.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i lista.txt -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -movflags +faststart 00_Vista-previa_carrusel-completo.mp4
rm lista.txt
ffmpeg -v error -i 00_Vista-previa_carrusel-completo.mp4 -f null - && echo "vista previa ok"
D=Tryangle_Caso-real_GRETA; rm -rf /tmp/$D; mkdir -p /tmp/$D
cp -r Videos Imagenes 00_Vista-previa_carrusel-completo.mp4 /tmp/$D/
(cd /tmp && rm -f $D.zip && zip -qr $D.zip $D) && mv /tmp/$D.zip ../$D.zip && echo "zip ok"
