import json,sys
from faster_whisper import WhisperModel
m=WhisperModel('medium.en',device='cpu',compute_type='int8')
for f in sys.argv[1:]:
    s,_=m.transcribe(f+'.mp3',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    json.dump([[round(w.start,3),round(w.end,3),w.word] for x in s for w in x.words],open(f+'.json','w'))
