import glob,json
from faster_whisper import WhisperModel
m=WhisperModel('large-v3',device='cpu',compute_type='int8',cpu_threads=4);import sys
f=sys.argv[1];s,_=m.transcribe(f,language='es',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
json.dump([[w.start,w.end,w.word,round(w.probability,2)] for g in s for w in g.words],open('out.json','w'),ensure_ascii=False)
