import json,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4);o={}
for l in('en','es'):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'salida/audio_{l}.m4a','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy();s,_=m.transcribe(x,language=l,beam_size=5,word_timestamps=True,condition_on_previous_text=False);o[l]=[[w.start,w.end,w.word.strip()] for z in s for w in z.words]
json.dump(o,open('salida/w.json','w'),ensure_ascii=False)
