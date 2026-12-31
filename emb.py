import json,numpy as np
from resemblyzer import VoiceEncoder
e=VoiceEncoder('cpu');s=json.load(open('seg.json'));Y={};o={}
for i,(c,a,b) in s.items():
    if c not in Y:Y[c]=np.fromfile('src/'+c+'.raw',np.int16).astype(np.float32)/32768
    y=Y[c][int(a*16000):int(b*16000)];y=y*.05/(np.sqrt((y**2).mean())+1e-9);y=np.tile(y,int(np.ceil(32000/len(y))))
    o[i]=[round(float(x),4) for x in e.embed_utterance(y)]
import os;os.makedirs('o',exist_ok=True);json.dump(o,open('o/emb.json','w'))
