import subprocess,numpy as np,sys
def seg(f,a,b,g=16):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{f}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32);h=480;e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1));t=np.percentile(e,95)*.05;v=e>t;S=[];i=int(a*100)
    while i<min(len(v),int(b*100)):
        if v[i]:
            j=i
            while j<len(v) and v[j:j+g].any():j+=1
            S.append((i/100,j/100));i=j
        else:i+=1
    print(f,S)
seg('n0_es',119,134);seg('q1_es',22,34);seg('q1',18,31);seg('q0',16,30);seg('q0_es',52,58);seg('n0',5,16)
