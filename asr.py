import sys,json
from faster_whisper import WhisperModel
l,n=sys.argv[1:];m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
import soundfile as sf;x,_=sf.read(n+'.flac',dtype='float32');s,_=m.transcribe(x,language=l,beam_size=5,word_timestamps=True,condition_on_previous_text=False)
json.dump([[round(w.start,2),round(w.end,2),w.word.strip(),round(w.probability,2)] for q in s for w in q.words],open('salida/'+n+'.json','w'),ensure_ascii=False)
