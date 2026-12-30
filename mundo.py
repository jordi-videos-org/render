# base (equirectangular 8192x4096) con relieve cocido + capa llena + ids, por mundo
import sys,os,json,pickle,math,numpy as np,cv2
W,H=8192,4096;RK=dict(moon=1737.4,pluto=1188.3,mercury=2439.7,titan=2574.7,mars=3389.5,venus=6051.8,jupiter=69911,earth=6371.)
def ruido(s,oct=8,per=.55,i0=2):
    r=np.random.default_rng(s);w,h=W//2,H//2;o=np.zeros((h,w),np.float32);a=1;t=0;la=np.linspace(math.pi/2,-math.pi/2,h);
    for i in range(oct):
        n=2**(i+i0);q=r.random((n//2+3,n)).astype(np.float32);q=np.hstack([q,q[:,:2]]);X=(np.arange(w,dtype=np.float32)/w*n)[None].repeat(h,0);Y=(np.arange(h,dtype=np.float32)/h*(n//2))[:,None].repeat(w,1);o+=a*cv2.remap(q,X,Y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);t+=a;a*=per
    return cv2.resize(o/t,(W,H),interpolation=cv2.INTER_CUBIC)
def crat(s,n,rmin,rmax,pw=2.6,rayo=0):
    """crateres sobre la esfera: r en grados"""
    r=np.random.default_rng(s);h=np.zeros((H,W),np.float32);al=np.zeros((H,W),np.float32) if rayo else None
    for i in range(n):
        R=math.radians(rmin*(rmax/rmin)**(r.random()**pw));z=1-2*r.random();la0=math.asin(z);lo0=r.random()*2*math.pi;m=1.75;y0,y1=int((.5-(la0+R*m)/math.pi)*H),int((.5-(la0-R*m)/math.pi)*H)+1;y0,y1=max(0,y0),min(H,y1);co=max(math.cos(min(1.5,abs(la0)+R*m)),.02);dx=min(W//2,int(R*m/co/(2*math.pi)*W)+2);x=np.arange(int(lo0/(2*math.pi)*W)-dx,int(lo0/(2*math.pi)*W)+dx);y=np.arange(y0,y1)
        if len(y)<2:continue
        la=(.5-(y+.5)/H)*math.pi;c=np.sin(la)[:,None]*z+np.cos(la)[:,None]*math.cos(la0)*np.cos((x+.5)/W*2*math.pi-lo0)[None];d=np.arccos(np.clip(c,-1,1))/R;p=np.where(d<1,np.maximum(d*d*1.25-1.05,-.72)+.30*d**8,.50*np.exp(-(d-1)*4.5))*np.clip((m-d)*3,0,1);p+=(R>math.radians(1.2))*.35*np.exp(-(d/.14)**2);h[np.ix_(y,x%W)]+=(p*R*(.55 if R<.03 else .40)).astype(np.float32)
    return h
def luz(h,k):
    """relieve en marco tangente, luz fija arriba-izquierda (como Doubled)"""
    la=(.5-(np.arange(H)+.5)/H)*math.pi;c=np.maximum(np.cos(la),.06)[:,None].astype(np.float32);d=math.pi/H;gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*d)/c;gy=np.zeros_like(h);gy[1:-1]=(h[2:]-h[:-2])/(2*d);r=(gx*.72+gy*.72)*k;return np.clip(1+r,.42,1.62)[...,None]
def lee(f,b=0,sh=0):
    a=cv2.imread(f).astype(np.float32)/255;a=cv2.resize(np.hstack([a[:,-8:],a,a[:,:8]]),(W+16*W//a.shape[1],H),interpolation=cv2.INTER_CUBIC);q=8*W//(a.shape[1]-0) if 0 else (a.shape[1]-W)//2;a=a[:,q:q+W];a=cv2.GaussianBlur(a,(0,0),b) if b else a;return np.roll(a,sh,1)
C=lambda *v:np.array(v,np.float32)
def base(n):
    if n=='moon':
        m=cv2.GaussianBlur(lee('src/moonmap1k.jpg'),(0,0),4).mean(2,keepdims=True);m=np.clip((m-.13)*2.2+.06,0,1);h=crat(1,40,5,13,1.6)*.55+crat(2,520,1.1,5,2.6)*.9+crat(3,7000,.32,1.5,2.)+ruido(4,9)*.016;r=ruido(5,8)[...,None];o=(.30+.66*m)*(.84+.32*r)*C(1.06,1.0,.965);return o*luz(h,.92)
    if n=='pluto':
        a=lee('src/plutomap1k.jpg',2);b=lee('src/Pluto_nasa.jpg',3);m=a.mean(2,keepdims=True);co=C(.70,.86,1.0)*(1-m)+C(1.0,.985,.96)*m;o=(m*.92+.16)*co;o=o*(.80+.4*ruido(7,8)[...,None]);h=crat(8,120,2,8,2)*.7+crat(9,2600,.4,2,2)+ruido(10,9)*.035;return o*luz(h,1.1)*1.06
    if n=='mercury':
        m=cv2.GaussianBlur(lee('src/mercurymap.jpg'),(0,0),22).mean(2,keepdims=True);r=ruido(23,8,.6)[...,None];o=(.34+.42*m+.22*(ruido(22,7)[...,None]-.5))*C(.74,.92,1.12)*(.80+.40*r)*1.18;h=crat(11,55,4,12,1.7)*.6+crat(12,900,1,4.5,2.5)+crat(13,8000,.3,1.4,2)+ruido(14,9)*.016;return o*luz(h,.95)
    if n=='mars':
        a=lee('src/Mars_nasa.jpg',1.2);L_=a.mean(2,keepdims=True);d=lee('src/Mars_nasa.jpg',0).mean(2);h=(d-cv2.GaussianBlur(d,(0,0),14))*.05+crat(15,420,.9,4,2.4)*.8+crat(16,3800,.28,1.2,2)*.8+ruido(17,10,.6)*.024;osc=np.clip((a[...,2:]-a[...,:1])*2.4,0,1);o=(C(.10,.30,.86)*osc+C(.13,.17,.36)*(1-osc))*(.45+1.15*L_)*1.18*(.82+.36*ruido(18,8)[...,None]);la=np.abs(np.linspace(1,-1,H))[:,None,None];hi=np.clip((L_-.62)*5,0,1)*np.clip((la-.72)*8,0,1);hi=np.maximum(hi,np.clip((la+(ruido(19,7)[...,None]-.5)*.12-.93)*22,0,1));o=o*(1-hi)+C(1.,.97,.95)*hi;return o*luz(h,1.15)
    if n=='venus':
        a=lee('src/Venus_nasa.jpg',1.);l=a.mean(2);h=(l-cv2.GaussianBlur(l,(0,0),18))*.06+ruido(20,10,.6)*.028+crat(21,260,.6,2.2,2)*.7;L_=l[...,None];o=(C(.06,.30,.78)*(1-L_)+C(.45,.86,1.0)*L_)*(.55+1.0*L_);cr=np.clip(1-np.abs(ruido(24,9,.62)-.5)*30,0,1)[...,None]*np.clip((ruido(25,5)[...,None]-.42)*6,0,1);o=o*(1-.5*cr)+cr*C(.10,.42,1.)*.75;return np.clip(o*1.12,0,1)*luz(h,1.1)
    if n=='titan':
        b=ruido(13,9);la=np.linspace(1,-1,H)[:,None];d=np.clip((b-.47+.14*np.exp(-(la/.33)**2))*9,0,1)[...,None];m=C(.20,.55,.90)*(1-d)+C(.10,.27,.50)*d;e=ruido(14,9,.6);mar=np.clip((e-.80+.36*np.clip((la-.45)*2.2,0,1)+.12*np.clip((-la-.7)*3,0,1)+.13*np.clip((ruido(26,4)-.6)*6,0,1))*40,0,1)[...,None];ri=np.clip(1-np.abs(mar-.5)*2.4,0,1);h=ruido(16,10,.6)*.10*(1-mar[...,0]);o=m*(.75+.5*ruido(15,8)[...,None])*luz(h,1.1);o=o*(1-mar)+(C(.20,.12,.06)*(.9+.35*ruido(27,9)[...,None]))*mar;return o+ri*C(.35,.60,.75)*.55
    if n=='jupiter':
        a=lee('src/jupitermap.jpg',1.2);l=ruido(28,9);y,x=np.mgrid[0:H,0:W].astype(np.float32);a=cv2.remap(a,(x+(l-.5)*70)%W,y+(ruido(29,9)-.5)*46,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);g=a.mean(2,keepdims=True);return np.clip((g+(a-g)*1.35)*1.12,0,1)
def capa(o,pk,n):
    """pinta las piezas de un encaje; ids 1.."""
    Z=json.load(open('pz.json'));R=RK[n];F=o.copy();ID=np.zeros((H,W),np.uint8);K=sorted(pk,key=lambda k:-Z[k]['a']);lo=((np.arange(W)+.5)/W-.5)*2*math.pi;la=(.5-(np.arange(H)+.5)/H)*math.pi;T=256
    for j,k in enumerate(K):
        z=Z[k];B=pk[k].astype(np.float32);im=cv2.imread(f'pz/{k}.png',-1);cm=2*math.asin(min(.9999,(z['rm']+12/z['e'])/(2*R)));c=B[:,2]
        for y0 in range(0,H,T):
            y=slice(y0,min(H,y0+T));l=la[y];d_=min(abs(l[0]-math.asin(np.clip(c[2],-1,1))),abs(l[-1]-math.asin(np.clip(c[2],-1,1))));
            if d_>cm and not(l[0]>math.asin(np.clip(c[2],-1,1))>l[-1]):continue
            for x0 in range(0,W,T):
                x=slice(x0,x0+T);cl,sl=np.cos(l)[:,None],np.sin(l)[:,None];co,so=np.cos(lo[x])[None],np.sin(lo[x])[None];N=np.stack([cl*co,cl*so,np.broadcast_to(sl,(len(l),T))],-1).astype(np.float32);v=N@B;ct=math.cos(cm);
                if v[...,2].max()<ct:continue
                q=np.sqrt(2/np.maximum(1+v[...,2],1e-6))*R;X=(v[...,0]*q-z['b'][0])*z['e']-.5;Y=(z['b'][3]-v[...,1]*q)*z['e']-.5;p=cv2.remap(im,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT);a=p[...,3:].astype(np.float32)/255*(v[...,2:]>=ct)
                if a.max()<=0:continue
                F[y,x]=F[y,x]*(1-a)+p[...,:3].astype(np.float32)/255*a;ID[y,x][a[...,0]>.5]=j+1
        if a is not None and not (ID==j+1).any():
            la0,lo0=math.asin(np.clip(c[2],-1,1)),math.atan2(c[1],c[0]);xx,yy=int((lo0/(2*math.pi)+.5)*W),int((.5-la0/math.pi)*H);ID[yy-2:yy+3,xx-2:xx+3]=j+1;F[yy-2:yy+3,xx-2:xx+3]=im[im.shape[0]//2,im.shape[1]//2,:3]/255.
    return F,ID,K
if __name__=='__main__':
    n=sys.argv[1];o=np.clip(base(n),0,1).astype(np.float32);cv2.imwrite(f's/{n}.jpg',(o*255).astype(np.uint8),[1,93]);print(n,o.mean(),flush=True)
    for p in sys.argv[2:]:
        F,ID,K=capa(o,pickle.load(open(p+'.pkl','rb')),n);cv2.imwrite(f's/{p}.jpg',(np.clip(F,0,1)*255).astype(np.uint8),[1,93]);cv2.imwrite(f's/{p}_id.png',ID);json.dump(K,open(f's/{p}.json','w'));print(p,len(K),len(np.unique(ID))-1,flush=True)
