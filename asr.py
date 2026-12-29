import sys,json
from faster_whisper import WhisperModel
f=sys.argv[1];m=WhisperModel('medium',device='cpu',compute_type='int8')
s,_=m.transcribe(f+'.mp3',language='en' if f[0]=='e' else 'de',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
json.dump([[round(w.start,3),round(w.end,3),w.word.strip()] for x in s for w in x.words],open('salida/'+f+'.json','w'),ensure_ascii=False)
