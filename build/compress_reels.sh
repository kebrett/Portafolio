#!/bin/sh
# Comprime los reels finales para la web. Solo lee los originales.
set -e
SRC="/c/Projects/contentSkills/reels"
OUT="/c/Projects/professional-profile/portfolio/media"
enc() { # $1 entrada  $2 salida(sin ext)  $3 portada
  ffmpeg -y -v error -i "$1" -vf "scale=720:-2,fps=30" -c:v libx264 -preset slow -crf 27 -profile:v high -pix_fmt yuv420p \
    -c:a aac -b:a 96k -ac 2 -movflags +faststart "$OUT/$2.mp4"
  ffmpeg -y -v error -i "$3" -vf "scale=720:-2" -q:v 4 "$OUT/$2.jpg"
  echo "$2: $(stat -c %s "$OUT/$2.mp4") bytes"
}
enc "$SRC/el sistema mas facil de usar/edicion/el-sistema-mas-facil-v2.mp4" reel-sistema-facil "$SRC/el sistema mas facil de usar/edicion/portadas/portada_final.jpg"
enc "$SRC/2026-10-29-dos-duenos-caja/edicion/video-final-dos-duenos-v4.mp4" reel-dos-duenos "$SRC/2026-10-29-dos-duenos-caja/portadas/portada_C_caja.jpg"
enc "$SRC/comanda caos/salida/reel_completo.mp4" reel-comanda-caos "$SRC/comanda caos/salida/portadas/portada_A_comanda.jpg"
