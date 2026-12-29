import json,subprocess,numpy as np,sys
from faster_whisper import WhisperModel
q=sys.argv[1];P=json.load(open(f'P{q}.json'));a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f't{q}.ogg','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
M=WhisperModel('small',compute_type='int8',cpu_threads=4);t=0;R={}
for i,d in P:
    x=a[int(t*16000):int((t+d)*16000)];t+=d;x=np.concatenate([np.zeros(4800,np.float32),x,np.zeros(8000,np.float32)]);s,_=M.transcribe(x,language='es',beam_size=3,condition_on_previous_text=False,without_timestamps=True);R[i]=' '.join(z.text.strip() for z in s)
json.dump(R,open('R.json','w'),ensure_ascii=False)
