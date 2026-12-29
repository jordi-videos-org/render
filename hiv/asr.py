import sys,json,subprocess,numpy as np
def L(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[1],device='cpu',compute_type='int8'); o={}
for n in sys.argv[2:]:
    s,_=m.transcribe(L(f'hiv/{n}.mp3'),language='hi',word_timestamps=True,beam_size=5,condition_on_previous_text=False,vad_filter=True)
    o[n]=[[w.start,w.end,w.word] for x in s for w in x.words]
json.dump(o,open(f's/{sys.argv[2]}.json','w'),ensure_ascii=False)
