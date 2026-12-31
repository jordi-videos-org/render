import json,sys,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('medium.en',device='cpu',compute_type='int8')
for f in sys.argv[1:]:
    s,_=m.transcribe(np.fromfile(f+'.raw',np.int16).astype(np.float32)/32768,word_timestamps=True,beam_size=5,condition_on_previous_text=False,language='en')
    json.dump([[round(w.start,3),round(w.end,3),w.word] for x in s for w in x.words],open(f+'.json','w'))
