# transcribe cada frase ya cortada: verif.py k n
import sys,json,glob,numpy as np
from faster_whisper import WhisperModel
import os
k,n=map(int,sys.argv[1:]);m=WhisperModel('large-v3',device='cpu',compute_type='int8');os.makedirs('fr',exist_ok=True);R={}
for f in sorted(glob.glob('voz/w/*.f32'))[k::n]:
    x=np.fromfile(f,np.float32);x=np.concatenate([np.zeros(12000,np.float32),x,np.zeros(12000,np.float32)]);x=np.convolve(x,np.ones(3)/3,'same')[::3]
    s,_=m.transcribe(x,language='es' if os.path.basename(f)[0]=='s' else 'en',beam_size=5,condition_on_previous_text=False);R[os.path.basename(f)[:-4]]=' '.join(q.text.strip() for q in s)
json.dump(R,open(f'fr/v{k}.json','w'),ensure_ascii=False)
