import json,sys,wave,numpy as np
from faster_whisper import WhisperModel
f=sys.argv[1];es='_es' in f;w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
m=WhisperModel('medium' if es else 'medium.en',device='cpu',compute_type='int8');s,_=m.transcribe(x,language='es' if es else 'en',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
json.dump([[round(w.start,3),round(w.end,3),w.word] for q in s for w in q.words],open('salida/w.json','w'))
