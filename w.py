import json,sys
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4);f=sys.argv[1]
s,_=m.transcribe(f'a/{f}.mp3',language=f[:2],beam_size=5,word_timestamps=True,condition_on_previous_text=False,vad_filter=False)
json.dump([[w.start,w.end,w.word.strip()] for x in s for w in x.words],open(f'salida/{f}.json','w'),ensure_ascii=False)
