#!/bin/bash
# job.sh foto ARCH x0 x1 n | job.sh vid F0 F1
(sudo apt-get install -y -qq libegl1 libgl1 libcairo2 libglib2.0-0 ffmpeg; pip install -q skia-python cairosvg numpy opencv-python-headless shapely) >/dev/null 2>&1
if [ $1 = foto ]; then python3 vid.py foto s.jpg $2 $3 $4 && cp s.jpg s.out; else F=$(($3-$2)); for t in 1 2 3; do python3 vid.py $2 $3 s.mp4 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4)" = "$F" ] && break; done; cp s.mp4 s.out; fi
openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.out -out salida/v.bin; rm k.txt
