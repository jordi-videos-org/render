from faster_whisper import WhisperModel
import soundfile as sf
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4);o=open('salida/r.txt','w')
for f,l in (('i','es'),('l5','pt'),('a7','pt')):
    for s in m.transcribe(sf.read(f+'.wav',dtype='float32')[0],language=l,condition_on_previous_text=False)[0]: print(f,round(s.start,1),s.text,file=o)
