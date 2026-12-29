import json,sys
from faster_whisper import WhisperModel
import wave,numpy as np
def lee(f): w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
m=WhisperModel('medium.en',device='cpu',compute_type='int8');o={}
for f in sys.argv[1:]:
    s,_=m.transcribe(lee(f),language='en',beam_size=5,word_timestamps=True,condition_on_previous_text=False);o[f]=[[round(w.start,3),round(w.end,3),w.word] for q in s for w in q.words]
    json.dump(o[f],open('salida/'+f.replace('.mp3','.json').replace('.wav','.json'),'w'))
