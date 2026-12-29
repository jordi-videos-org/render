import glob,json,sys
from faster_whisper import WhisperModel
m=WhisperModel('large-v3',device='cpu',compute_type='int8',cpu_threads=4);j=int(sys.argv[1]);o={}
for f in sorted(glob.glob('c/*.flac'))[j::8]:
    s,_=m.transcribe(f,language='es',beam_size=5,condition_on_previous_text=False);o[f[2:5]]=' '.join(g.text.strip() for g in s)
json.dump(o,open('out.json','w'),ensure_ascii=False)
