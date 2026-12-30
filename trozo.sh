#!/bin/bash
# trozo.sh f0 f1
set -e
(which ffmpeg >/dev/null && dpkg -s libcairo2 >/dev/null) 2>/dev/null || { sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg libcairo2 libegl1 libgl1; } >/dev/null 2>&1
pip install -q --break-system-packages skia-python opencv-python-headless numpy shapely cairosvg 2>&1 | tail -1
N=$(nproc); A=$1; B=$2; P=""; for i in $(seq 0 $((N-1))); do a=$((A+(B-A)*i/N)); b=$((A+(B-A)*(i+1)/N)); python3 rend.py $a $b s$i.mp4 & P="$P $!"; echo "file s$i.mp4" >> l.txt; done
for p in $P; do wait $p; done
ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy v.mp4; n=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 v.mp4); echo "cuadros $n de $((B-A))"; [ -n "$PASO$LISTA" ] || [ "$n" = "$((B-A))" ]
if [ -n "$DOS" ]; then ffmpeg -v error -y -i v.mp4 -vf scale=1920:1080:flags=lanczos -c:v libx264 -preset slow -crf 24 -maxrate 1650k -bufsize 3300k -g 120 -pix_fmt yuv420p -an l.mp4; mv v.mp4 g.mp4; tar cf v.mp4 g.mp4 l.mp4; fi
bash cifra.sh v.mp4
