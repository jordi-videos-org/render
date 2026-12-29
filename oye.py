import sys,json,glob,os,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8');d,l=sys.argv[1:3];o={}
for f in sorted(glob.glob(d+'/*.ogg')):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(x,language=l,beam_size=5,condition_on_previous_text=False);o[os.path.basename(f)[:-4]]=' '.join(z.text.strip() for z in s)
json.dump(o,open('salida/oido.json','w'),ensure_ascii=False)
