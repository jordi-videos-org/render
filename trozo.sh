#!/bin/bash
set -e; F=$(($3-$2)); for t in 1 2 3; do node --expose-gc play.mjs $1 render $2 $3 s.mp4 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4)" = "$F" ] && break; done
mkdir -p t; ffmpeg -v error -y -i s.mp4 -vf "fps=1/2,scale=400:-2" t/$(printf %06d $2)_%03d.jpg; mv s.mp4 t/; tar cf t.tar t; ls -la t.tar
openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in t.tar -out v.bin; split -b 90M v.bin salida/v.bin.; rm k.txt
