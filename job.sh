#!/bin/bash
# job.sh foto ARCH x0 x1 n | job.sh vid F0 F1
(sudo apt-get install -y -qq libegl1 libgl1 libcairo2 libglib2.0-0 ffmpeg; pip install -q skia-python cairosvg numpy opencv-python-headless shapely) >/dev/null 2>&1
if [ $1 = foto ]; then python3 vid.py foto s.jpg $2 $3 $4 && cp s.jpg s.out; else F=$(($3-$2)); Q=$(((F+3)/4)); rm -f l.txt
 for p in 0 1 2 3; do A=$(($2+p*Q)); B=$((A+Q)); [ $B -gt $3 ] && B=$3; [ $A -ge $B ] && continue; echo "file p$p.mp4" >> l.txt
  (for t in 1 2 3; do python3 vid.py $A $B p$p.mp4 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 p$p.mp4)" = "$((B-A))" ] && break; done) & done; wait
 ffmpeg -v error -y -f concat -i l.txt -c copy s.mp4; [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4)" = "$F" ] || exit 1; cp s.mp4 s.out; fi
openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.out -out salida/v.bin; rm k.txt
