"""compone.py CORTO [t…]  → rótulos 2D sobre los trozos 3D + audio.  Con tiempos: solo una hoja de prueba"""
import sys,cv2,glob,math,random,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from linea import *
K=sys.argv[1]; l=L(K); g=l.g; W,H=1080,1920; F_=lambda s:ImageFont.truetype('lilita.ttf',int(s))
COL=dict(IN=(255,140,30),PK=(16,140,70),BR=(20,160,70),PT=(225,35,45),CA=(225,35,45),US=(45,85,205)); TIN=(26,16,44)
def pega(F,I,cx,cy,z=1.,rot=0.,al=1.):
    """pega un RGBA (numpy) centrado en cx,cy"""
    h,w=I.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),rot,z); r=abs(math.radians(rot)); nw,nh=int((w*math.cos(r)+h*math.sin(r))*z)+4,int((h*math.cos(r)+w*math.sin(r))*z)+4
    if nw<6 or nh<6: return
    x0,y0=int(cx-nw/2),int(cy-nh/2); M[0,2]+=nw/2-w/2+(cx-nw/2-x0); M[1,2]+=nh/2-h/2+(cy-nh/2-y0); R=cv2.warpAffine(I,M,(nw,nh),flags=cv2.INTER_AREA if z<.8 else cv2.INTER_LINEAR); a,b,c,d=max(0,x0),max(0,y0),min(W,x0+nw),min(H,y0+nh)
    if c<=a or d<=b: return
    R=R[b-y0:d-y0,a-x0:c-x0].astype(np.float32); m=R[...,3:]/255*al; F[b:d,a:c]=(F[b:d,a:c]*(1-m)+R[...,:3]*al).astype(np.uint8)
def np_(I):
    A=np.asarray(I).astype(np.float32); A=np.dstack([A[...,2],A[...,1],A[...,0],A[...,3]]); A[...,:3]*=A[...,3:]/255; return A.astype(np.uint8)
def linea_(s,tam,col,borde=TIN,b=.13,sombra=True):
    f=F_(tam); x0,y0,x1,y1=f.getbbox(s,stroke_width=int(tam*b)); p=int(tam*.25); I=Image.new('RGBA',(x1-x0+2*p,y1-y0+2*p)); d=ImageDraw.Draw(I)
    if sombra: d.text((p-x0,p-y0+tam*.09),s,font=f,fill=borde+(255,),stroke_width=int(tam*b),stroke_fill=borde+(255,))
    d.text((p-x0,p-y0),s,font=f,fill=col+(255,),stroke_width=int(tam*b),stroke_fill=borde+(255,)); return I
# ------------------------------------------------ bocadillos
def parte(ws,f,an):
    L_=[[]]
    for w in ws:
        if L_[-1] and f.getlength(' '.join(L_[-1]+[w]))>an: L_.append([])
        L_[-1].append(w)
    return L_
def bocadillo(s,col,grito,seed):
    ws=s.split()
    for tam in range(132,56,-3):
        f=F_(tam); ls=parte(ws,f,740); w=max(f.getlength(' '.join(a)) for a in ls); 
        if w<=745 and len(ls)*tam*1.08<=(290 if len(s)>18 else 250) and (len(ls)<=2 or len(s)>30): break
    for an in range(200,745,6):
        q_=parte(ws,f,an)
        if len(q_)==len(ls) and max(f.getlength(' '.join(a)) for a in q_)<=an: ls=q_; w=max(f.getlength(' '.join(a)) for a in ls); break
    al=tam*1.08; bw,bh=int(max(w+110,250)),int(len(ls)*al+84); P=60; S_=2; I=Image.new('RGBA',((bw+2*P)*S_,(bh+2*P)*S_)); d=ImageDraw.Draw(I); cx,cy=(bw/2+P)*S_,(bh/2+P)*S_; q=random.Random(seed)
    if grito:
        n=26; pts=lambda e:[(cx+math.copysign(abs(math.cos(a))**.62,math.cos(a))*(bw/2+(e if i%2 else 6+e*.6)+(R[i]*18 if i%2 else 0))*S_,cy+math.copysign(abs(math.sin(a))**.62,math.sin(a))*(bh/2+(e if i%2 else 4+e*.6)+(R[i]*18 if i%2 else 0))*S_) for i in range(n) for a in[2*math.pi*(i+.5)/n]]; R=[q.random() for _ in range(n)]
        d.polygon(pts(34),fill=TIN+(255,)); d.polygon(pts(20),fill=col+(255,)); d.polygon(pts(8),fill=(255,255,255,255))
    else:
        for e,c in((18,TIN),(10,col),(0,(255,255,255))): d.rounded_rectangle([(P-e)*S_,(P-e)*S_,(P+bw+e)*S_,(P+bh+e)*S_],radius=(46+e)*S_,fill=c+(255,))
    I=I.resize((bw+2*P,bh+2*P),Image.LANCZOS); V=[]; X=[]
    y=P+bh/2-len(ls)*al/2; k=0
    for a in ls:
        x=P+bw/2-f.getlength(' '.join(a))/2
        for w_ in a: X.append((x,y,w_)); x+=f.getlength(w_+' ')
        y+=al
    for m in range(1,len(ws)+1):
        J=I.copy(); d=ImageDraw.Draw(J)
        for i,(x,y,w_) in enumerate(X[:m]): d.text((x,y-tam*.02),w_,font=f,fill=(col if w_.isupper() and len(w_)>2 and any(not v.isupper() for v in ws if len(v)>2) else TIN)+(255,))
        V.append(np_(J))
    return V,bw,bh
BO=[bocadillo(d['s'],COL[g[d['w']]],d['ex'] in('susto','enfado') and len(d['s'])<20,i) for i,d in enumerate(l.D)]
def cola(F,x,y,tx,ty,col,k):
    dx,dy=tx-x,ty-y; n=math.hypot(dx,dy) or 1; px,py=-dy/n,dx/n; L_=min(n,250)
    for e,w,c in((14,44,TIN),(6,38,col),(-6,30,(255,255,255))): cv2.fillConvexPoly(F,np.int32([[x+px*w*k,y+py*w*k],[x-px*w*k,y-py*w*k],[x+dx/n*(L_+e)*k,y+dy/n*(L_+e)*k]]),c[::-1],cv2.LINE_AA)
YB=1335; XB=505
def pop(u,d=.22): return 0 if u<=0 else 1+(.0 if u>.6 else -math.exp(-u*16)*math.cos(u*26))
def habla(F,t):
    for i,d in enumerate(l.D):
        if d['t']<=t<d['e']:
            u=t-d['t']; V,bw,bh=BO[i]; k=pop(u+.03)*(1 if d['e']-t>.07 else max(.2,(d['e']-t)/.07)); c=l.cen(d['w'],min(t,l.suel) if t>=l.suel else t); r=l.proy((c[0],-.6,c[2]-1.02),t); q=random.Random(int(t*30)//2); sh=6 if d['ex'] in('susto','enfado') else 0; x,y=XB+q.uniform(-sh,sh),YB+q.uniform(-sh,sh); tx,ty=min(980,max(80,r[0])),min(y-bh/2-40,max(250,r[1]))
            if t<l.suel: cola(F,min(XB+bw*.3,max(XB-bw*.3,tx)),y-bh/2+16,tx,ty,COL[g[d['w']]],k)
            n=min(len(V),1+int(u/.075)); pega(F,V[n-1],x,y,k,math.sin(t*2)*.8)
            if d['ex']=='enfado' and l.cam[max(j for j,(a,_) in enumerate(l.cam) if a<=t+1e-6)][1] in('H','G'):
                p=l.proy((c[0]-.62,-.8,c[2]+.62),t); pega(F,VENA,p[0],p[1],1+.12*math.sin(t*22),0)
def vena():
    I=Image.new('RGBA',(400,400)); d=ImageDraw.Draw(I)
    for e,c in((46,TIN),(26,(255,60,60))):
        for sx,sy in((-1,-1),(1,-1),(-1,1),(1,1)): X=200+sx*105; Y=200+sy*105; d.arc([X-85,Y-85,X+85,Y+85],*{(-1,-1):(-5,95),(1,-1):(85,185),(-1,1):(265,365),(1,1):(175,275)}[(sx,sy)],fill=c+(255,),width=e)
    return np_(I.resize((190,190),Image.LANCZOS))
VENA=vena()
# ------------------------------------------------ sellos
def sello(s,col,ico):
    t=150 if len(s)<9 else 118 if len(s)<13 else 98; T=linea_(s,t,(255,255,255),TIN,.10); w,h=T.size; I=Image.new('RGBA',(w+190,h+70)); d=ImageDraw.Draw(I); d.rounded_rectangle([6,6,w+184,h+64],44,fill=TIN+(255,)); d.rounded_rectangle([20,18,w+170,h+44],34,fill=col+(255,)); I.alpha_composite(T,(135,24)); cx,cy=88,h//2+31
    if ico=='x': [d.line([cx-32,cy-32*s_,cx+32,cy+32*s_],fill=(255,255,255,255),width=24) for s_ in(-1,1)]
    else: d.line([cx-36,cy+2,cx-10,cy+30,cx+38,cy-32],fill=(255,255,255,255),width=24,joint='curve')
    return np_(I)
SM={s:sello(s,(228,30,50),'x') for *_,s in l.bad}; SB={k[2]:sello(k[2],(24,170,82),'v') for k in l.ok}
RG=[np_(linea_(s,sz,c)) for s,sz,c in zip(g['reg'],(96,112,120),((255,255,255),(255,214,50),(255,92,40)))]; NU=[np_(linea_(str(n),430,(255,220,60),TIN,.07)) for n in(3,2,1)]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VI=np.clip(((xx-W/2)/(W/2))**2*.55+((yy-H/2)/(H/2))**2*.55,0,1)[...,None]
def pinta(F,t):
    z=l.zh(t); cal=max(0,1-(z-2.2)/4.5) if t<l.ok[-1][0] else 0
    fl=max([math.exp(-7*(t-b[0]-.1)) for b in l.bad if t>b[0]+.1]+[0]); al=.30*cal*(.8+.2*math.sin(t*9))+.45*fl
    if al>.02: m=VI*al; F[:]=(F*(1-m)+np.array([20,50,255],np.float32)*m).astype(np.uint8)
    if l.reg and l.reg[0]<=t<l.reg[1]:
        a,b=l.reg; p=(b-a)/len(RG)
        for i,I in enumerate(RG):
            u=t-a-i*2*PASO
            if u>0: pega(F,I,540,(150,285,425)[i],pop(u)*(1+.05*math.sin(t*14)*(i==2)),(-2,1.5,-2)[i])
    for a,b,s in l.bad:
        if a<=t<b: u=t-a; q=random.Random(int(t*30)); k=math.exp(-6*u)*26; pega(F,SM[s],540+q.uniform(-k,k),255+q.uniform(-k,k),pop(u)+1.2*math.exp(-22*u),-5)
    for a,b,s,_ in l.ok:
        if a<=t<b: u=t-a; pega(F,SB[s],540,255,pop(u)+.8*math.exp(-22*u),3*math.cos(u*9)*math.exp(-3*u)-2)
    if l.cta and l.cta[0]<=t<l.cta[-1]:
        i=max(j for j,a in enumerate(l.cta) if a<=t); u=t-l.cta[i]; I=NU[min(2,i*3//(len(l.cta)-1))]; pega(F,I,520,1330,pop(u)+1.0*math.exp(-14*u),0)
    habla(F,t)
    f=max([math.exp(-14*(t-a)) for a in(l.swap,l.suel) if t>=a]+[0])
    if f>.03: F[:]=cv2.addWeighted(F,1-f*.85,np.full_like(F,255),f*.85,0)
if __name__=='__main__':
    P=sorted(glob.glob(f'p/{K}/*.mp4'))
    if len(sys.argv)>2:
        I=[]
        for t in map(float,sys.argv[2:]):
            n=round(t*30); f=f'p/{K}/{K}_{n//36*36:05d}.mp4'; c=cv2.VideoCapture(f); c.set(1,n%36); ok,F=c.read(); F=cv2.resize(F,(W,H),interpolation=cv2.INTER_CUBIC) if ok else np.full((H,W,3),(90,40,90),np.uint8); pinta(F,n/30); I.append(cv2.resize(F,(330,587),interpolation=3))
        while len(I)%6: I.append(I[0]*0)
        cv2.imwrite('/dev/shm/n3/h.jpg',np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]),[1,88]); sys.exit()
    X=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','unsharp=5:5:.5','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',f'{K}_v.mp4'],stdin=subprocess.PIPE); n=0
    for f in P:
        assert int(f[-9:-4])==n,(f,n); c=cv2.VideoCapture(f)
        while True:
            ok,F=c.read()
            if not ok: break
            F=cv2.resize(F,(W,H),interpolation=cv2.INTER_CUBIC); pinta(F,n/30); X.stdin.write(F.tobytes()); n+=1
    X.stdin.close(); X.wait(); print(n,'de',l.N)
