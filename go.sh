pip install -q uv --break-system-packages 2>&1 | tail -1; uv venv -q -p 3.11 /tmp/e; uv pip install -q -p /tmp/e/bin/python demucs soundfile "torch==2.5.1" "torchaudio==2.5.1" "numpy<2" faster-whisper --extra-index-url https://download.pytorch.org/whl/cpu 2>&1 | tail -3
/tmp/e/bin/python -m demucs --two-stems=vocals -n htdemucs_ft $1.mp3 2>&1 | tail -2
mkdir s; for v in vocals no_vocals; do ffmpeg -v error -i separated/htdemucs_ft/$1/$v.wav -c:a flac s/$1_$v.flac; done
for v in vocals no_vocals; do /tmp/e/bin/python - s/$1_$v.flac <<'P'
import sys
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
s,i=m.transcribe(sys.argv[1],vad_filter=True)
t=[(round(x.start,1),round(x.no_speech_prob,2),x.text) for x in s]
open(sys.argv[1]+'.txt','w').write(i.language+'\n'+'\n'.join(map(str,t)))
P
done
tar cf v.tar -C s .; openssl rand -hex 32 > k.txt; openssl pkeyutl -encrypt -pubin -inkey render_pub.pem -in k.txt -out salida/k.enc; openssl enc -aes-256-cbc -pbkdf2 -pass file:k.txt -in v.tar -out salida/v.bin; rm k.txt
