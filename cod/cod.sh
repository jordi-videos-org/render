#!/bin/bash
# cod.sh i BITRATEk : crea una clave de un solo uso, espera la parte cifrada, la recodifica (2 pasadas) y deja s/cop_i.mp4
i=$1; BR=$2; (sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg) >/dev/null 2>&1
R=$PWD; mkdir -p /tmp/k; openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out /tmp/k/p.pem 2>/dev/null; mkdir /tmp/w; cd /tmp/w; git init -q -b o; openssl pkey -in /tmp/k/p.pem -pubout -out pub.pem; git add pub.pem; git -c user.name=atlas -c user.email=atlas@users.noreply.github.com commit -qm k
cd $R; git fetch -q /tmp/w o:refs/heads/kk_$i; git push -q -f origin kk_$i:refs/heads/hi2k-$i && echo clave publicada
for n in $(seq 400); do git fetch -q --depth 1 origin refs/heads/hi2m-$i:refs/heads/mm_$i 2>/dev/null && break; sleep 10; done
mkdir /tmp/m; git archive mm_$i | tar x -C /tmp/m; cd /tmp/m; openssl pkeyutl -decrypt -inkey /tmp/k/p.pem -in k.enc -out /tmp/k/k.txt; cat v.* | openssl enc -d -aes-256-cbc -pbkdf2 -pass file:/tmp/k/k.txt > /tmp/e.mp4; ls -la /tmp/e.mp4
X="-c:v libx264 -preset medium -b:v ${BR}k -maxrate $((BR*3))k -bufsize $((BR*6))k -g 240 -bf 3 -profile:v high -level 5.2 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -video_track_timescale 15360"
cd /tmp; ffmpeg -v error -y -i e.mp4 -an $X -pass 1 -f null - && ffmpeg -v error -y -i e.mp4 -an $X -pass 2 $R/s/cop_$i.mp4; ls -la $R/s/cop_$i.mp4; rm -f /tmp/k/*
