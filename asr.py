import sys,json,subprocess,os,numpy as np
from faster_whisper import WhisperModel
f,g=sys.argv[1:];m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
s,_=m.transcribe(a,language=g,beam_size=5,word_timestamps=True,condition_on_previous_text=False)
os.makedirs('salida',exist_ok=True);json.dump([[w.start,w.end,w.word] for q in s for w in q.words],open(f'salida/{f}.json','w'),ensure_ascii=False)
