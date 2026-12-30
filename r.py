"""python3 r.py CLAVE v f0 f1 sal.mp4 | CLAVE s f,f,… n sal.jpg"""
import sys,os,json,math,pickle,numpy as np,cv2,subprocess,skia
os.environ['OPENCV_IO_MAX_IMAGE_PIXELS']=str(2**40)
from vista import *
A=os.path.dirname(os.path.abspath(__file__))+'/';K=sys.argv[1];J=json.load(open(A+'rank.json'))[K];Q=pickle.load(open(A+'geo.pkl','rb'));GE=Q['F'];NB=Q['nb']
R=J['r'];N=len(R);NF=3310;S0=lambda k:2*(20.1+23.03*k);DM=24.   # cuadros a 60
CT=[(255,46,46),(255,255,255),(70,240,70),(70,225,255),(255,146,30),(180,90,255),(255,226,40)]
tier=lambda i:sum(i>=c for c in J['c'])
V=[vista(GE[c]['b']) for c,_ in R]
W2,H2=1080,1920;WC,HC=1728,3072
cl=lambda x:0. if x<0 else 1. if x>1 else x
def bez(u,x1=.46,y1=0.,x2=.30,y2=1.):
    if u<=0:return 0.
    if u>=1:return 1.
    a,b=0.,1.
    for _ in range(30):
        t=(a+b)/2;x=3*(1-t)**2*t*x1+3*(1-t)*t*t*x2+t**3
        if x<u:a=t
        else:b=t
    return 3*(1-t)**2*t*y1+3*(1-t)*t*t*y2+t**3
def fase(f):
    """k = tramo k->k+1 y progreso; en reposo devuelve (i,None)"""
    k=int(math.floor((f/2-20.1)/23.03))
    if k<0:return 0,None
    if k>=N-1:return N-1,None
    s=S0(k);return (k,(f-s)/DM) if f-s<DM else (k+1,None)
def cam(f):
    k,u=fase(f)
    if u is None:
        x,y,w=V[k]
        if k==0 and f<24:w*=1+.05*(1-bez(cl((f+8)/32)))
        return x,y,w
    e=bez(u);a,b=V[k],V[k+1];return a[0]+(b[0]-a[0])*e,a[1]+(b[1]-a[1])*e,math.exp(math.log(a[2])*(1-e)+math.log(b[2])*e)
MU=None;PM=[]
def mundo():
    global PM
    if not PM:
        a=cv2.imread(A+'arte/mundo.jpg');PM=[a]
        for _ in range(3):PM.append(cv2.resize(PM[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return PM
CA={}
FE=None
def recorte(c):
    global FE
    if c not in CA:
        if len(CA)>8:CA.pop(next(iter(CA)))
        a=cv2.imread(A+f'arte/c/{c}.jpg');CA[c]=a
        if FE is None:
            h,w=a.shape[:2];x=np.minimum(np.arange(w),np.arange(w)[::-1])/140.;y=np.minimum(np.arange(h),np.arange(h)[::-1])/140.;z=np.clip(np.minimum(x[None],y[:,None]),0,1);FE=(z*z*(3-2*z)*255).astype(np.uint8)
    return CA[c]
CP={}
CAMPO=dict(NP=(220,20,60))
TR=dict(SA=[(None,.80,.0,.02)],CN=[(None,.60,-.03,.25)],NP=[(None,.80,0,0)],VN=[(None,.36,.0,-.36)],BD=[(None,.74,-.04,0)],MA=[(None,.62,.17,-.20)],JP=[(None,.62,.06,.06)],NZ=[((166.4,-47.4,174.4,-40.4),.98,0,0),((172.5,-41.7,178.6,-34.3),.98,0,0)],MY=[((99.5,1.2,104.6,6.8),1.02,0,0),((109.4,.8,119.4,7.5),1.02,0,0)])
def col(c,a=1.):return skia.Color(*[int(x) for x in c],int(255*a))
def capa(i):
    """país pintado a resolución de su encuadre: RGBA premultiplicado"""
    if i in CP:return CP[i]
    if len(CP)>5:CP.pop(next(iter(CP)))
    c=R[i][0];x,y,v=V[i];e=W2/v;ss=2;sf=skia.Surface(WC*ss,HC*ss);cv=sf.getCanvas();cv.clear(0);cv.scale(ss,ss)
    T=lambda p:np.stack([(p[:,0]-x)*e+WC/2,(np.array([Y(q) for q in p[:,1]])-y)*e+HC/2],1)
    def senda(ps):
        q=skia.Path();q.setFillType(skia.PathFillType.kEvenOdd)
        for pol in ps:
            for r in pol:q.addPoly([skia.Point(float(a),float(b)) for a,b in T(r)],True)
        return q
    if K=='surrounded':
        for b in NB[c]:
            if b in GE:
                for z in('m','r'):
                    q=senda(GE[b][z]);cv.drawPath(q,skia.Paint(AntiAlias=True,Color=col((255,255,255),.20)));cv.drawPath(q,skia.Paint(AntiAlias=True,Color=col((255,255,255),.75),Style=skia.Paint.kStroke_Style,StrokeWidth=2.4,StrokeJoin=skia.Paint.kRound_Join))
    im=skia.Image.open(A+f'fl/{c}.png');rr=im.width()/im.height()
    def pinta(ps,bb,minw=0):
        q=senda(ps);x0,x1=[(z-x)*e+WC/2 for z in(bb[0],bb[2])];y0,y1=[(Y(z)-y)*e+HC/2 for z in(bb[3],bb[1])];w,h=x1-x0,y1-y0
        if w/h>rr:fw=w;fh=max(h,min(w/rr,h*1.42))
        else:fh=h;fw=max(w,min(h*rr,w*1.42))
        cx,cy=(x0+x1)/2,(y0+y1)/2
        for o,bl,al in((8,9,.55),(2,3,.5)):
            cv.save();cv.translate(0,o);cv.drawPath(q,skia.Paint(AntiAlias=True,Color=col((0,0,0),al),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl)));cv.restore()
        cv.save();cv.clipPath(q,skia.ClipOp.kIntersect,True)
        SM=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
        def cont(bb,z,ox,oy,xf=1.):
            A0,A1=[(q-x)*e+WC/2 for q in(bb[0],bb[2])];B0,B1=[(Y(q)-y)*e+HC/2 for q in(bb[3],bb[1])];a,b=A1-A0,B1-B0;gw,gh=(a,a/rr) if a/b>rr else (b*rr,b);gw*=z*xf;gh*=z;X,Yy=(A0+A1)/2+ox*a,(B0+B1)/2+oy*b;cv.drawImageRect(im,skia.Rect.MakeXYWH(X-gw/2,Yy-gh/2,gw,gh),SM,skia.Paint(AntiAlias=True))
        if c in TR:
            cp=CAMPO.get(c) or tuple(int(v) for v in cv2.imread(A+f'fl/{c}.png')[9,9][::-1]);cv.clear(col(cp))
            for t in TR[c]:cont(t[0] or bb,*t[1:])
        elif c=='IQ':
            for j,h_ in enumerate(((206,17,38),(255,255,255),(0,0,0))):cv.drawRect(skia.Rect.MakeXYWH(x0-9,y0-9 if j==0 else y0+h*j/3,w+18,h/3+(9 if j!=1 else 0)),skia.Paint(Color=col(h_)))
            cv.save();cv.clipRect(skia.Rect.MakeXYWH(cx-w*.36,y0+h*.345,w*.72,h*.315));cv.drawImageRect(im,skia.Rect.MakeXYWH(cx-w*.52,y0,w*.92,h),SM,skia.Paint(AntiAlias=True));cv.restore()
        else:
            mt=skia.Matrix();mt.setRectToRect(skia.Rect.MakeWH(im.width(),im.height()),skia.Rect.MakeXYWH(cx-fw/2-1,cy-fh/2-1,fw+2,fh+2),skia.Matrix.kFill_ScaleToFit);cv.drawPaint(skia.Paint(AntiAlias=True,Shader=im.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,SM,mt)))
        cv.drawPath(q,skia.Paint(AntiAlias=True,Color=col((0,0,0),.45),Style=skia.Paint.kStroke_Style,StrokeWidth=5,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,2.2)));cv.restore();cv.drawPath(q,skia.Paint(AntiAlias=True,Color=col((255,255,255),.62),Style=skia.Paint.kStroke_Style,StrokeWidth=1.7,StrokeJoin=skia.Paint.kRound_Join))
    for pol in GE[c]['r']:
        r=pol[0];bb=(r[:,0].min(),r[:,1].min(),r[:,0].max(),r[:,1].max())
        if c in('US','FR') or True:
            if abs((bb[0]+bb[2])/2-x)*e<WC and c in('US','MY'):pinta([pol],bb)
    pinta(GE[c]['m'],GE[c]['b'])
    p=sf.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);p[...,:3]*=p[...,3:]/255
    CP[i]=np.clip(cv2.resize(p,(WC,HC),interpolation=cv2.INTER_AREA)+.5,0,255).astype(np.uint8);return CP[i]
def warp(src,sx,sy,sv,sw,sh,cx,cy,cw,alfa=False):
    """src: imagen de sw px que cubre sv grados centrada en (sx,sy)"""
    k=(cw/W2)*(sw/sv);M=np.float32([[k,0,(cx-sx)*sw/sv+(sw-1)/2-k*(W2-1)/2],[0,k,(cy-sy)*sw/sv+(sh-1)/2-k*(H2-1)/2]])
    return cv2.warpAffine(src,M,(W2,H2),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_CONSTANT if alfa else cv2.BORDER_REPLICATE)
def base(cx,cy,cw,ks,quieto=False):
    if not quieto:
        P=mundo();k=(cw/W2)*60;l=max(0,min(3,int(math.floor(math.log2(max(1,k))))));q=P[l];h,w=q.shape[:2];o=warp(q,0,-49.,450,w,h,cx,cy,cw).astype(np.float32)
    else:o=np.zeros((H2,W2,3),np.float32)
    for i in ks:
        x,y,v=V[i];v*=1.6
        if abs(x-cx)>(v+cw)/2 or abs(y-cy)>(v+cw)/2*H/W or cw/v>1.5:continue
        a=recorte(R[i][0]);r=warp(a,x,y,v,a.shape[1],a.shape[0],cx,cy,cw)
        if quieto:return r.astype(np.float32)
        m=warp(FE,x,y,v,a.shape[1],a.shape[0],cx,cy,cw,True).astype(np.float32)[...,None]/255;o=o*(1-m)+r*m
    return o
def gris(o,g):
    if g<=0:return o
    L=o@np.float32([.05,.50,.45]);q=np.clip(L*1.02,0,255)[...,None]*np.float32([1.,.985,.96]);return o*(1-g)+q*g
yy=np.linspace(0,1,H2,dtype=np.float32);VI=(1-.62*np.clip(1-yy/.20,0,1)**1.3-.40*np.clip((yy-.80)/.20,0,1)**1.4)[:,None,None]
_f={}
def fu(n,t):
    if n not in _f:_f[n]=skia.Typeface.MakeFromFile(A+n+'.ttf')
    f=skia.Font(_f[n],t);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);return f
def texto(cv,s,y,T,c,a=1.,n='M900',mx=1000,cx=540):
    f=fu(n,T);w=f.measureText(s)
    if w>mx:f=fu(n,T*mx/w);w=mx
    b=skia.TextBlob.MakeFromString(s,f)
    for o,bl,al in((5,10,.75),(2,3,.7)):cv.drawTextBlob(b,cx-w/2,y+o,skia.Paint(AntiAlias=True,Color=col((0,0,0),al*a),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl)))
    cv.drawTextBlob(b,cx-w/2,y,skia.Paint(AntiAlias=True,Color=col(c,a)))
def fmt(v,i):
    if K=='green':return f'{v:.1f}%'
    v=int(round(v));return (f'{v:,}' )+(J['s'] if not(K=='surrounded' and v==1) else ' neighbor')
def puesto(i):return 1+sum(b>R[i][1] for _,b in R)
CR,CR_K=None,None
def rot(o,f):
    """rótulo de arriba y puesto de los 5 primeros"""
    k,u=fase(f);d=k+1 if u is not None else k;v=R[d][1]
    if u is not None:v=R[k][1]+(R[k+1][1]-R[k][1])*cl(u)
    elif d==0 and f<20:v=R[0][1]*cl((f+3)/22)
    s=skia.Surface(W2,H2);cv=s.getCanvas();cv.clear(0);t=tier(d);T=J['t'][t]
    texto(cv,T,212,64,CT[t]);texto(cv,fmt(v,d),284,64,(255,255,255))
    if not(K=='green') or True:
        def lab(i,a):
            if K=='green':
                if tier(i)<6:return
                z='100%'
            else:
                if i<N-5:return
                z=f'#{puesto(i)}'
            if a>0:texto(cv,z,1330,118,(255,255,255),a)
        if u is not None:
            m=f-S0(k);lab(k,1-cl((m-14)/6))
        else:lab(k,1 if k==0 else cl((f-S0(k-1)-DM-2)/7))
    a=s.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);q=a[...,3:]/255;return o*(1-q)+a[...,:3]*q
def osc(i):return 1. if tier(i)>=4 else 0.
FIJO={}
def cuadro(f):
    k,u=fase(f)
    if u is None:
        d=k;q=1. if d>0 else cl((f-12)/9)
        ka=(d,q,f if d==0 and f<26 else -1)
        if d>0 and f-S0(d-1)<30:q=cl((f-S0(d-1)-13)/11);ka=(d,q,-1)
        if FIJO.get('k')!=ka:
            x,y,w=cam(f);o=gris(base(x,y,w,[d],True),osc(d))*VI;p=capa(d);p=warp(p,*V[d][:2],V[d][2]*1.6,WC,HC,x,y,w,True).astype(np.float32)*q;FIJO.update(k=ka,o=o*(1-p[...,3:]/255)+p[...,:3])
        o=FIJO['o']
    else:
        # obturador de 180 grados, más muestras cuanto más corre
        a,b=cam(f-.28),cam(f+.28);px=math.hypot(b[0]-a[0],b[1]-a[1])/((a[2]+b[2])/2)*W2+abs(math.log(b[2]/a[2]))*700;n=int(max(1,min(40,math.ceil(px/2.5))));o=0;m=f-S0(k);qa=1-cl((m-13)/9);qb=cl((m-13)/11)
        for j in range(n):
            x,y,w=cam(f+(-.28+.56*(j+.5)/n if n>1 else 0));z=gris(base(x,y,w,[k,k+1]),osc(k)+(osc(k+1)-osc(k))*cl(u*1.15))*VI
            for i,q in((k,qa),(k+1,qb)):
                X,Y_,v=V[i]
                if q<=0 or abs(X-x)>(v*1.6+w)/2 or abs(Y_-y)>(v*1.6+w)/2*H/W:continue
                p=warp(capa(i),X,Y_,v*1.6,WC,HC,x,y,w,True).astype(np.float32)*q;z=z*(1-p[...,3:]/255)+p[...,:3]
            o=o+z
        o=o/n
    return np.clip(rot(o,f),0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[2]=='s':
        F=[int(x) for x in sys.argv[3].split(',')];n=int(sys.argv[4]);w=int(os.environ.get('AN','270'));h=w*16//9;q=np.zeros((h*math.ceil(len(F)/n),w*n,3),np.uint8)
        for i,f in enumerate(F):q[i//n*h:i//n*h+h,i%n*w:i%n*w+w]=cv2.resize(cuadro(f),(w,h),interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[5],q,[1,92])
    else:
        a,b=int(sys.argv[3]),int(sys.argv[4]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',sys.argv[5]],stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(cuadro(f).tobytes())
        p.stdin.close();sys.exit(p.wait())
