from faster_whisper import WhisperModel
import soundfile as sf,glob
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4);o=open('salida/r.txt','w')
for f in sorted(glob.glob('*.wav')): print(f,''.join(s.text for s in m.transcribe(sf.read(f,dtype='float32')[0],language='es')[0]),file=o)
