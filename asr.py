import json,sys,subprocess,numpy as np
from faster_whisper import WhisperModel
k=sys.argv[1];M=WhisperModel('medium',compute_type='int8',cpu_threads=4)
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{k}.ogg','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
s,_=M.transcribe(a,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
json.dump([[round(w.start,2),round(w.end,2),w.word] for z in s for w in z.words],open('w.json','w'),ensure_ascii=False)
