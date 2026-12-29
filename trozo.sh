#!/bin/bash
# trozo.sh V f0 f1 (GitHub): 4 procesos por maquina, cifrado
P=4; rm -f p*.mp4; for i in 0 1 2 3; do A=$(($2+($3-$2)*i/P)); Z=$(($2+($3-$2)*(i+1)/P)); ( for t in 1 2 3; do node --expose-gc play.mjs $1 render $A $Z p$i.mp4 >p$i.log 2>&1 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 p$i.mp4)" = "$(($Z-$A))" ] && break; done; tail -n 2 p$i.log ) & done; wait
for i in 0 1 2 3; do echo "file p$i.mp4"; done > l.txt; ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy s.mp4
[ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4)" = "$(($3-$2))" ] || { echo FALTAN; tail -c 1500 p*.log; exit 1; }
ffmpeg -v error -y -i s.mp4 -vf "fps=1/2,scale=640:-2" -q:v 4 h%03d.jpg; tar cf s.tar s.mp4 h*.jpg; ls -la s.mp4; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.tar -out v.bin; split -b 90M v.bin salida/v.bin.; rm k.txt
