import json,glob,subprocess,numpy as np,sys
from faster_whisper import WhisperModel
M=WhisperModel('medium',compute_type='int8',cpu_threads=4); q,n=int(sys.argv[1]),int(sys.argv[2]); R={}
for f in sorted(glob.glob('*.mp3'))[q::n]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); s,_=M.transcribe(a,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False,vad_filter=False); R[f[:-4]]=[(round(w.start,2),round(w.end,2),w.word) for z in s for w in z.words]
json.dump(R,open('A.json','w'),ensure_ascii=False)
