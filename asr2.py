import sys,json;from faster_whisper import WhisperModel
z,f,lg=sys.argv[1:4];m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4);T=json.load(open(('BR' if z=='PT' else z)+'/tl.json'))['L'];X={l['id']:l['tx'] for l in json.load(open(z+'/L.json'))}
import soundfile as sf
a,sr=sf.read(f,dtype='float32');assert sr==16000
s,_=m.transcribe(a,language=lg,word_timestamps=True,beam_size=5,condition_on_previous_text=False);W=[w for q in s for w in q.words]
with open(f'salida/{z}.txt','w') as o:
    for l in T: o.write(f"{l['id']}|{l['a']:.1f}|{X[l['id']]}|{''.join(w.word for w in W if l['a']-.12<(w.start+w.end)/2<l['b']+.25).strip()}\n")
