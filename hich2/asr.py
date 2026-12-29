import sys,json,glob,subprocess,numpy as np
from faster_whisper import WhisperModel
L=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
i,t=int(sys.argv[1]),int(sys.argv[2]); m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8'); o={}
for f in sorted(glob.glob('hich2/*.flac'))[i::t]:
    s,_=m.transcribe(L(f),language='hi',beam_size=5,condition_on_previous_text=False); o[f[6:-5]]=' '.join(x.text for x in s)
json.dump(o,open(f's/x{i}.json','w'),ensure_ascii=False)
