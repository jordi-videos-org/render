import sys,json,glob,os
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8');d,l=sys.argv[1:3];o={}
for f in sorted(glob.glob(d+'/*.ogg')):
    s,_=m.transcribe(f,language=l,beam_size=5,condition_on_previous_text=False);o[os.path.basename(f)[:-4]]=' '.join(x.text.strip() for x in s)
json.dump(o,open('salida/oido.json','w'),ensure_ascii=False)
