import sys,json,subprocess,numpy as np
from faster_whisper import WhisperModel
f=sys.argv[1];ini=float(sys.argv[2]) if len(sys.argv)>2 else 0;du=float(sys.argv[3]) if len(sys.argv)>3 else 0
l=f[:2];l=None if l=='xx' else l
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ini)]+(['-t',str(du)] if du else [])+['-i',f+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
s,i=m.transcribe(x,language=l,beam_size=5,word_timestamps=True,condition_on_previous_text=False)
json.dump([[round(ini+w.start,3),round(ini+w.end,3),w.word.strip(),round(w.probability,2)] for q in s for w in q.words],open('salida/w.json','w'),ensure_ascii=False)
