pip install -q demucs soundfile "torchaudio<2.9" "torch<2.9" 2>&1 | tail -1
python3 -m demucs --two-stems=vocals -n htdemucs_ft $1.mp3
mkdir s; for v in vocals no_vocals; do ffmpeg -v error -i separated/htdemucs_ft/$1/$v.wav -c:a flac s/$1_$v.flac; done
tar cf v.tar -C s .; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in v.tar -out salida/v.bin; rm k.txt
