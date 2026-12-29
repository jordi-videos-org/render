import sys,json,subprocess,numpy as np
from faster_whisper import WhisperModel
f=sys.argv[1];m=WhisperModel('medium',device='cpu',compute_type='int8')
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
s,_=m.transcribe(x,language='en' if f[0]=='e' else 'de',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
json.dump([[round(w.start,3),round(w.end,3),w.word.strip()] for x in s for w in x.words],open('salida/'+f+'.json','w'),ensure_ascii=False)
