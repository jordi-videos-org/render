import json,glob,os
from faster_whisper import WhisperModel
m=WhisperModel('large-v3',device='cpu',compute_type='int8');os.makedirs('fr',exist_ok=True)
import sys,subprocess,numpy as np
def lee(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
for f in sys.argv[1:]:
    s,_=m.transcribe(lee(f+'.mp3'),language='es' if f[0]=='s' else 'en',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
    json.dump([[round(w.start,3),round(w.end,3),w.word] for q in s for w in q.words],open(f'fr/{f}.json','w'))
