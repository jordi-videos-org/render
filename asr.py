import sys,json,glob
from faster_whisper import WhisperModel
f=sys.argv[1];m=WhisperModel('medium.en',device='cpu',compute_type='int8')
s,_=m.transcribe(f+'.mp3',language='en',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
import os;os.makedirs('salida',exist_ok=True);json.dump([[w.start,w.end,w.word] for q in s for w in q.words],open(f'salida/{f}.json','w'))
