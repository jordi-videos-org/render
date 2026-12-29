set -e; (sudo apt-get install -y -qq libcairo2 fontconfig; pip install -q cairocffi) >/dev/null 2>&1; export HILOS=4
for t in 1 2; do python3 eng.py trozo $1 $2 s.mp4 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 s.mp4)" = "$(($2-$1))" ] && break; done
openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in s.mp4 -out salida/v.bin; rm k.txt
