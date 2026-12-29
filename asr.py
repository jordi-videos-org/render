import json,sys
from faster_whisper import WhisperModel
k=sys.argv[1];M=WhisperModel('medium',compute_type='int8',cpu_threads=4)
s,_=M.transcribe(f'{k}.ogg',language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
json.dump([[round(w.start,2),round(w.end,2),w.word] for z in s for w in z.words],open('w.json','w'),ensure_ascii=False)
