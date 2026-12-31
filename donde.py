# donde.py <dir tomas> <fuentes...> : localiza cada toma en su original y mira si el corte cae dentro de voz
import sys,glob,os,json,subprocess,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,resample_poly
SR=48000
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def L(f):
    x=np.fromfile(f,np.float32) if f.endswith('.f32') else sf.read(f,dtype='float32')[0];return x if x.ndim==1 else x.mean(1)
def carga(fs):
    S={}
    for f in fs:
        a=rd(f);d=resample_poly(a,1,6).astype(np.float32);n=len(a)//240;e=np.sqrt((a[:n*240].reshape(n,240)**2).mean(1));S[f]=(a,d,np.r_[0,np.cumsum(d.astype(np.float64)**2)],e,np.percentile(e,95))
    return S
def loc(x,S):
    # usa el centro de la toma
    y=resample_poly(x,1,6).astype(np.float32);n=len(y);c0,c1=(int(n*.15),int(n*.85));q=y[c0:c1];q=q[:24000];b=(0,)
    for f,(a,d,cs,e,p) in S.items():
        if len(d)<len(q)+8:continue
        r=fftconvolve(d,q[::-1],'valid');nr=np.sqrt(np.maximum(cs[len(q):]-cs[:-len(q)],1e-6)*(q.astype(float)**2).sum());r=r/nr;k=int(r.argmax())
        if r[k]>b[0]:b=(float(r[k]),f,(k-c0)*6/SR)
    return b
if __name__=='__main__':
    D=sys.argv[1];S=carga(sys.argv[2:]);R={}
    for g in sorted(glob.glob(D+'/*.f32')+glob.glob(D+'/*.wav')):
        i=os.path.basename(g)[:-4];x=L(g);b=loc(x,S)
        if b[0]<.9:print(i,'NO LOCALIZADA',round(b[0],2));continue
        r,f,s=b;e=s+len(x)/SR;a,d,cs,en,p=S[f];th=p*.05;T=200
        def sil(k,w=5):return (en[max(0,k):max(0,k)+w]<th).all()  # 25 ms de silencio
        ks=max(0,int(round(s*T)));ke=min(len(en)-1,int(round(e*T)))
        # hacia atrás hasta silencio desde el borde inicial
        j=ks
        while j>0 and not sil(j-5):j-=1
        m=ke
        while m<len(en) and not sil(m):m+=1
        ci=(ks-j)/T;cf=(m-ke)/T
        # voz fundida: primer/ultimo silencio interior
        R[i]=dict(f=f,s=round(s,3),e=round(e,3),ci=ci,cf=cf)
        if ci>.03 or cf>.03:print(i,os.path.basename(f),round(s,2),round(e,2),'come inicio' if ci>.03 else '',ci if ci>.03 else '','come final' if cf>.03 else '',cf if cf>.03 else '')
    json.dump(R,open('d_'+D.strip('/').replace('/','_').replace('.','')+'.json','w'))
