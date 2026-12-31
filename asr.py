import json,sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8');f=sys.argv[1]
s,_=m.transcribe(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32),language='id',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
json.dump([[round(w.start,3),round(w.end,3),w.word] for x in s for w in x.words],open('salida/'+f+'.json','w'),ensure_ascii=False)
