#!/bin/bash
# rr.sh COMP muestra N escala | rr.sh COMP tramo A B
set -e; mkdir -p s; npm ci --no-audit --no-fund >/dev/null 2>&1; npx remotion browser ensure >/dev/null 2>&1; npx remotion bundle src/index-hw.ts --out-dir=build 2>&1 | tail -3
if [ "$2" = muestra ]; then npx remotion render build $1 s/f --sequence --every-nth-frame=$3 --scale=$4 --image-format=jpeg --jpeg-quality=85 --muted --concurrency=4 --log=error
else F=$(($4-$3)); for k in 1 2 3; do npx remotion render build $1 s/v.mp4 --frames=$3-$(($4-1)) --muted --concurrency=4 --crf=15 --x264-preset=medium --jpeg-quality=95 --log=error && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s/v.mp4)" = $F ] && break; done; fi
bash cifra.sh s
