"""python3 r.py CLAVE v f0 f1 sal.mp4 | CLAVE s t,t… sal.jpg"""
import sys,os,json,math,pickle,numpy as np,cv2,skia,subprocess
import motor as m
A=os.path.dirname(os.path.abspath(__file__))+'/';W,H,FPS=1080,1920,60;P=1.3730;C0=.226;FIN=49.36
K=sys.argv[1];J=json.load(open(A+'rank.json'))[K];GE=pickle.load(open(A+'geo.pkl','rb'));L=[c for l in J['L'] for c in l]
_T=dict(CN=(.60,-.03,.25),NP=(.80,0,0),VN=(.36,.0,-.36),BD=(.74,-.04,0),MA=(.62,.17,-.20),JP=(.62,.06,.06),PT=(1.0,.14,0))
TR={k:[(GE[k]['b'],*v)] for k,v in _T.items() if k in GE}
if 'MY' in GE:TR['MY']=[((99.5,1.2,104.6,6.8),1.02,0,0),((109.4,.8,119.4,7.5),1.02,0,0)]
TR['NZ']=[]
COL=['#ff2e43','#ffb52e','#35e052','#fff04a','#35e6ff','#ff4df0','#3dff5c','#42f5e6','#ffe52e'];BL={2,4,6,7,8}
MP=m.Mapa(W,H);BM=skia.BlendMode;cl,eo,eio,eb,lerp=m.cl,m.eo,m.eio,m.eb,m.lerp
def img(f):
    a=cv2.imread(f,-1);a=a if a.shape[2]==4 else np.dstack([a,np.full(a.shape[:2],255,np.uint8)]);return skia.Image.fromarray(a.copy(),colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
CAMPO={}
for _c in L:_a=cv2.imread(A+f"fl/{_c['c']}.png",-1)[6,6];CAMPO[_c['c']]='#%02x%02x%02x'%(int(_a[2]),int(_a[1]),int(_a[0]))
FL={c['c']:img(A+f"fl/{c['c']}.png") for c in L};G={}
def geo(k):
    if k not in G:q=m.Geo.__new__(m.Geo);q.g=GE[k]['g'];q.n=k;q._p={};b=q.g.bounds;q.box=(b[0],m.Y(b[3]),b[2],m.Y(b[1]));G[k]=q
    return G[k]
def vista(c):
    """encuadre: país a ~64 % del ancho o 40 % del alto"""
    b=GE[c]['b'];y0,y1=m.Y(b[3]),m.Y(b[1]);w,h=b[2]-b[0],y1-y0;vw=max(w/.66,h/.40*W/H,4.3);vw=min(vw,190);return (b[0]+b[2])/2,(y0+y1)/2,vw
VS=[vista(c['c']) for c in L]
for i in range(1,36):   # camino corto por el antimeridiano no: el mapa base se repite a ±360 pero los países no
    pass
def corte(n):return C0+P*n
def camara(t):
    """(x,y,ancho) con empuje lento y latigazo que empieza .20 antes y termina .24 después del corte"""
    n=max(0,min(35,math.floor((t-C0)/P)));u=(t-corte(n))/P
    def est(i,tt):
        x,y,w=VS[i];s=(tt-corte(i))/P;g=lambda q,d:d*math.sin(math.pi*cl((s-q)/.22)) if q<=s<q+.22 else 0;return x+w*.012*math.sin(s*2.2+i),y+w*.02,w*(1.05-.07*s-g(.5,.022)-g(.75,.014)-.05*max(0,1-abs(s-.02)/.09))
    a,b=.27,.035
    if n<35 and t>corte(n+1)-a:i,q=n,(t-corte(n+1)+a)/(a+b)
    elif n>0 and t<corte(n)+b:i,q=n-1,(t-corte(n)+a)/(a+b)
    else:return est(n,t),n
    A_,B_=est(i,t),est(i+1,t);e=q*q*q*(q*(6*q-15)+10);d=math.hypot(B_[0]-A_[0],B_[1]-A_[1]);lw=lerp(math.log(A_[2]),math.log(B_[2]),e);z=math.log(max(1,d/(max(A_[2],B_[2])*1.5)))*.62
    return (lerp(A_[0],B_[0],e),lerp(A_[1],B_[1],e),math.exp(lw+z*math.sin(math.pi*e))),(i if t<corte(i+1) else i+1)
def senda(k,v):
    q=skia.Path(geo(k).p(v.s));q.transform(v.m);return q
_g=None
def grunge():
    global _g
    if _g is None:
        r=np.random.default_rng(3);n=np.zeros((512,512),np.float32)
        for o in(4,5,6,7,8,9):k=np.pad(r.standard_normal((2**o,2**o)).astype(np.float32),2,mode='wrap');z=cv2.resize(k,None,fx=512/2**o,fy=512/2**o,interpolation=cv2.INTER_CUBIC);q=2*512//2**o;n+=z[q:q+512,q:q+512]*.75**(o-4)
        g=np.clip(128+n*19,60,190).astype(np.uint8);_g=skia.Image.fromarray(np.dstack([g,g,g,np.full_like(g,255)]).copy(),colorType=skia.kBGRA_8888_ColorType,copy=True)
    return _g
def placa(k,x0,y0,w,h,v,t,am):
    """bandera colocada en su caja y ondeando (deformación + luz de los pliegues)"""
    f=min(1.,900/max(w,h));m_=.10;X0,Y0=x0-w*m_,y0-h*m_;bw,bh=w*(1+2*m_),h*(1+2*m_);WW,HH=max(8,int(bw*f)),max(8,int(bh*f));S=skia.Surface(WW,HH);c=S.getCanvas();c.clear(m.col('#dc143c' if k=='NP' else CAMPO[k]));c.scale(f,f);c.translate(-X0,-Y0);im=FL[k];r=im.width()/im.height();p=skia.Paint(AntiAlias=True);cx,cy=x0+w/2,y0+h/2
    if k=='NZ':
        for bx in((166.4,-47.4,174.4,-40.4),(172.5,-41.7,178.6,-34.3)):
            A0,B0=v.xy(bx[0],bx[3]);A1,B1=v.xy(bx[2],bx[1]);w_,h_=A1-A0,B1-B0;f_=(w_,w_/r) if w_/h_>r else (h_*r,h_);c.save()
            if bx[0]>170:z=skia.Path();z.addPoly([skia.Point(*v.xy(*q)) for q in((174.45,-42),(174.45,-41),(172,-40.0),(172,-33),(180,-33),(180,-42))],True);c.clipPath(z,skia.ClipOp.kIntersect,True)
            c.drawImageRect(im,skia.Rect.MakeXYWH((A0+A1)/2-f_[0]/2,(B0+B1)/2-f_[1]/2,*f_),m.LIN,p);c.restore()
    elif k in TR:
        for bx,z,ox,oy in TR[k]:
            A0,B0=v.xy(bx[0],bx[3]);A1,B1=v.xy(bx[2],bx[1]);w_,h_=A1-A0,B1-B0;f_=(w_,w_/r) if w_/h_>r else (h_*r,h_);f_=(f_[0]*z,f_[1]*z);X,Y_=(A0+A1)/2+ox*w_,(B0+B1)/2+oy*h_;q=900 if len(TR[k])==1 else 2;c.save();c.clipRect(skia.Rect.MakeLTRB(A0-q,B0-900,A1+q,B1+900));c.drawImageRect(im,skia.Rect.MakeXYWH(X-f_[0]/2,Y_-f_[1]/2,*f_),m.LIN,p);c.restore()
    else:
        fw,fh=(w,w/r) if w/h>r else (h*r,h);(fw:=min(fw,w*(1.0 if k in('IE','IT','FR','RO','BE','NG','PE') else 1.5)));fw*=1.03;fh*=1.03;c.drawImageRect(im,skia.Rect.MakeXYWH(cx-fw/2,cy-fh/2,fw,fh),m.LIN,p)
    a=np.array(S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType));u=(np.arange(WW)/WW)[None].astype(np.float32);q=(np.arange(HH)/HH)[:,None].astype(np.float32);kx=max(1.4,min(3.2,1.7*w/h))
    fa=2*np.pi*(kx*u+.55*q-t*1.15);fb=2*np.pi*(kx*1.9*u-.8*q-t*1.7+.3);g=.35+.65*u;hh=(np.sin(fa)*.7+np.sin(fb)*.3)*g;dx=(np.cos(fa)*.7+np.cos(fb)*.45)*g
    A_=.030*min(WW,HH)*am;mx=np.broadcast_to(np.arange(WW,dtype=np.float32)[None],(HH,WW))+dx*A_*.35;my=np.broadcast_to(np.arange(HH,dtype=np.float32)[:,None],(HH,WW))+hh*A_
    a=cv2.remap(a[...,:3],mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);lz=dx*.20*min(1.2,am);a=a*(1+np.minimum(lz,0)*1.25)[...,None]+np.maximum(lz,0)[...,None]*(70+a*.35)
    a=np.dstack([np.clip(a,0,255).astype(np.uint8),np.full((HH,WW),255,np.uint8)]).copy();return skia.Image.fromarray(a,colorType=skia.kBGRA_8888_ColorType,copy=True),skia.Rect.MakeXYWH(X0,Y0,bw,bh)
def brasas(c,cx,cy,rx,ry,s,col,n,sem,vel=1.):
    if not 0<=s<1.0:return
    R=np.random.default_rng(sem);an=R.uniform(0,2*math.pi,n);sp=R.uniform(.35,1.25,n)*vel;ta=R.uniform(3,9,n);vi=R.uniform(.35,.95,n)
    for i in range(n):
        q=s/vi[i]
        if q>=1:continue
        d=eo(q)*sp[i];x=cx+math.cos(an[i])*(rx+d*330);y=cy+math.sin(an[i])*(ry+d*330)+260*q*q;d2=eo(max(0,q-.07))*sp[i];x2=cx+math.cos(an[i])*(rx+d2*330);y2=cy+math.sin(an[i])*(ry+d2*330)+260*max(0,q-.07)**2;al=(1-q)**.8;k='#ffffff' if i%3==0 else col
        c.drawLine(x2,y2,x,y,m.pt(k,al,w=ta[i]*(1-q*.6)+1,bm=BM.kPlus))
def rayos(c,cx,cy,t,col,a,R=1700,n=14):
    if a<=0:return
    q=skia.Path()
    for i in range(n):
        g=2*math.pi*i/n+t*.35;w=math.pi/n*.52;q.moveTo(cx,cy);q.lineTo(cx+R*math.cos(g-w),cy+R*math.sin(g-w));q.lineTo(cx+R*math.cos(g+w),cy+R*math.sin(g+w));q.close()
    p=skia.Paint(AntiAlias=True);p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx,cy),1050,[m.col(col,.55*a),m.col(col,.16*a),m.col(col,0)],[0,.45,1]));p.setBlendMode(BM.kScreen);c.drawPath(q,p)
def pais(c,v,k,t,tn,n):
    q=senda(k,v);b=GE[k]['b'];x0,y0=v.xy(b[0],b[3]);x1,y1=v.xy(b[2],b[1]);w,h=x1-x0,y1-y0
    if x1<-W or x0>2*W:return
    s=t-tn;ni=min(8,n//4);co=COL[ni];cae=cl((s+.17)/.17);alt=(1-cae**2.2)*230*(1 if n or t>0 else 1);gol=max(0,1-s/.20) if s>=0 else 0
    pu=max(0,1-abs(s-P*.5)/.13)*.7+max(0,1-abs(s-P*.75)/.12)*.9+gol;e=1+.10*(1-cae**2)+(.045*math.exp(-s*9)*math.cos(s*34) if s>=0 else 0)+.012*max(0,1-abs(s-P*.75)/.10)
    cx,cy=(x0+x1)/2,(y0+y1)/2;hv=1.6*math.sin(s*3.1) if s>.3 else 0
    # sombra en el suelo
    c.save();c.translate(10+alt*.14,30+alt*.20);c.drawPath(q,m.pt('#00060c',.62-.25*(1-cae),blur=14+alt*.10));c.restore()
    if s>=0:
        rz=eo(s/.55)
        if s<.55:
            for z,al in((1,.85),(.72,.45)):
                rr=(max(w,h)*.5+520*rz*z);c.save();c.translate(cx,cy+20);c.scale(1,.86);c.drawCircle(0,0,rr,m.pt(co,al*(1-rz),w=26*(1-rz)+3,bm=BM.kPlus));c.restore()
    c.save();c.translate(cx,cy-alt+hv);c.scale(e,e);c.translate(-cx,-cy)
    c.drawPath(q,m.pt(co,min(1,.50+.45*pu),w=30+26*pu,blur=20+10*pu));c.drawPath(q,m.pt(co,.65+.3*min(1,pu),w=11,blur=5))
    E_=22;ba=m.mez(CAMPO[k],'#0a0d14',.70)
    for i in range(E_,0,-2):c.save();c.translate(0,i);c.drawPath(q,m.pt(m.mez(ba,'#000000',.75*i/E_),1));c.restore()
    c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);im,R=placa(k,x0,y0,w,h,v,t,1+.9*max(0,1-abs(s-.12)/.35));c.drawImageRect(im,R,m.LIN,skia.Paint(AntiAlias=True))
    p=skia.Paint();p.setShader(grunge().makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,m.LIN,skia.Matrix.Translate(cx,cy)));p.setBlendMode(BM.kOverlay);p.setAlphaf(.22);c.drawRect(skia.Rect.MakeLTRB(x0-9,y0-9,x1+9,y1+9),p)
    c.save();c.translate(-4,-6);c.drawPath(q,m.pt('#000000',.55,w=13,blur=5));c.restore();c.save();c.translate(3,5);c.drawPath(q,m.pt('#ffffff',.60,w=9,blur=3));c.restore()
    z=cl((s-P*.5+.03)/.40)
    if 0<z<1:
        X=lerp(x0-h*.5-140,x1+h*.5+140,z);c.save();c.translate(X,cy);c.skew(-.45,0);c.drawRect(skia.Rect.MakeXYWH(-60,-h,95,2*h),m.pt('#ffffff',.55,blur=16));c.drawRect(skia.Rect.MakeXYWH(62,-h,22,2*h),m.pt('#ffffff',.38,blur=6));c.restore()
    if gol>0:c.drawPaint(m.pt('#ffffff',.62*gol**1.6))
    c.restore();c.drawPath(q,m.pt('#ffffff',.97,w=3.4));c.restore()
    if s>=0:brasas(c,cx,cy,w*.38,h*.38,s,co,26+ni*5,n*7+1,1+.05*ni)
    s2=s-P*.75
    if s2>=0:brasas(c,cx,cy,w*.42,h*.42,s2,co,10+ni*2,n*7+3,.7)
def titulo(c,t):
    i=max(0,min(8,math.floor((t-C0+.13)/(4*P))));tt=t-C0-4*P*i;a,b=J['n'][i]+' ',J['pal'];T=132;w=m.ancho(a+b,'M9',T)
    if w>985:T*=985/w;w=985
    ca=cl((tt+.13)/.13);z=1+1.35*(1-ca**1.8) if i and tt<0 else 1+.10*math.exp(-max(0,tt)*10)*math.cos(max(0,tt)*38);bt=((t-C0)%P);z*=1+.020*max(0,1-bt/.16);z=min(z,1050/w) if (tt>=0 or not i) else z;al=ca if i else 1;wa=m.ancho(a,'M9',T)
    c.save();c.translate(W/2,395);c.rotate((-7*(1-ca) if i else 0)+.5*math.sin(t*1.7));c.scale(z,z);x=-w/2;f=m.fuente('M9',T)
    for s,X,k in((a,x,COL[i]),(b,x+wa,'#ffffff')):
        bl=skia.TextBlob.MakeFromString(s,f)
        for o,al_,bu in((22,.70,16),(12,.6,5)):c.drawTextBlob(bl,X,o,m.pt('#000000',al_*al,blur=bu))
        c.drawTextBlob(bl,X,0,m.pt(k,(.45+.35*max(0,1-bt/.25))*al,blur=26,bm=BM.kPlus))
        c.drawTextBlob(bl,X,5,m.pt('#04070d',al,w=20))
        for d in range(13,0,-1):c.drawTextBlob(bl,X,d,m.pt(m.mez(k,'#05070c',.55+.03*d),al))
        p=m.pt('#ffffff',al);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-T*.76),skia.Point(0,0)],[m.col(m.mez(k,'#ffffff',.62),al),m.col(k,al),m.col(m.mez(k,'#000000',.22),al)],[0,.52,1]));c.drawTextBlob(bl,X,0,p)
    zz=cl((tt-P*.5)/.45)
    if 0<zz<1:
        c.save();bl=skia.TextBlob.MakeFromString(a+b,f);c.saveLayer();c.drawTextBlob(bl,x,0,m.pt('#ffffff'));p=skia.Paint();p.setBlendMode(BM.kSrcIn);X=lerp(x-120,-x+120,zz);p.setShader(skia.GradientShader.MakeLinear([skia.Point(X-80,-40),skia.Point(X+80,40)],[m.col('#ffffff',0),m.col('#ffffff',.85),m.col('#ffffff',0)]));c.drawPaint(p);c.restore();c.restore()
    c.restore()
    # escalera de niveles
    n=max(0,min(35,math.floor((t-C0)/P)));bw=96;x0=W/2-(9*bw+8*8)/2
    for j in range(9):
        X=x0+j*(bw+8);R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X,470,bw,14),7,7);c.drawRRect(R,m.pt('#000000',.55,w=6));c.drawRRect(R,m.pt('#0b1826',.85));q=cl((n+1-4*j)/4) if n//4>=j else 0
        if q:
            if j==n//4 and bt<.2:q-=.25*(1-eo(bt/.2))
            if q>0:R2=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X,470,bw*q,14),7,7);c.drawRRect(R2,m.pt(COL[j],.8,blur=9,bm=BM.kPlus)) if j==n//4 else None;c.drawRRect(R2,m.pt(COL[j]))
def ficha(c,t,n):
    s=t-corte(n)-P*.25;f=min(cl((s+.10)/.10),cl((P*.75-.20-s)/.09)) if n<35 else cl((s+.1)/.1)
    if f<=0:return
    d=L[n];y=1452;co=COL[min(8,n//4)];g=.55+.45*f if s<0 else 1+.09*math.exp(-s*11)*math.cos(s*36);c.save();c.translate(W/2,y+40*(1-f));c.scale(g,g);w1=m.ancho(d['n'],'M9',54);w2=m.ancho(d['v'],'M9',72);k1=min(1,860/w1);k2=min(1,860/w2);w=max(w1*k1,w2*k2)+100
    R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-76,w,200),36,36);c.drawRRect(R,m.pt('#000000',.6*f,blur=24));c.drawRRect(R,m.pt(co,.55*f,w=16,blur=14));p=m.pt('#07121f',.93*f);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-76),skia.Point(0,124)],[m.col(m.mez('#10243a',co,.18),.95*f),m.col('#050b14',.95*f)]));c.drawRRect(R,p);c.drawRRect(R,m.pt(co,f,w=6))
    m.texto(c,d['n'],0,-4,'M9',54*k1,'#ffffff',f,sombra=False);m.texto(c,d['v'],0,84,'M9',72*k2,m.mez(co,'#ffffff',.12),f,sombra=False);c.restore()
def borde(c,v):
    k=MP.cap[0];X0,_,X1,_=v.vb;P=22.
    if v.vb[1]>k.y0+P and v.vb[3]<k.y1-P:return
    c.save();c.concat(v.m);k1='#0c3a4e'
    for y,d in((k.y0,1),(k.y1,-1)):
        p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,y+P*d),skia.Point(0,y+1.5*d)],[m.col(k1,0),m.col(k1,1)]));c.drawRect(skia.Rect.MakeLTRB(X0-5,min(y+P*d,y-200*d),X1+5,max(y+P*d,y-200*d)),p)
    c.restore()
def vecinos(c,v,t,n):
    if K!='surrounded':return
    N=[b for b in L[n]['b'] if b in GE];s=t-corte(n)
    for i,b in enumerate(N):
        f=eo((s-.30-i*min(.055,.6/max(1,len(N))))/.16)*cl((P-.02-s)/.12)
        if f>0:
            q=senda(b,v);k=COL[min(8,n//4)];c.drawPath(q,m.pt(k,.46*f));c.drawPath(q,m.pt('#000000',.5*f,w=6));c.drawPath(q,m.pt('#ffffff',.95*f,w=3))
CP={k.nom:k for k in MP.cap}
def capas(n,t):
    q=[L[i]['c'] for i in(n-1,n,n+1) if 0<=i<36 and(i==n or(i<n and t<corte(n)+.05) or(i>n and t>corte(n+1)-.3))]
    for k in CP.values():
        if k.nom!='mundo' and k.nom[2:] not in q:k._i=None
    return sorted([CP['mundo']]+[CP['p_'+k] for k in set(q) if 'p_'+k in CP],key=lambda z:z.ppd)
def cuadro(t):
    (x,y,w),n=camara(t);(x2,y2,w2),_=camara(min(FIN,t+1/FPS));sg=t-corte(n);sh=(16+1.6*(n//4))*math.exp(-sg*13) if 0<=sg<.4 else 0;v=m.Vista(W,H,x+sh*math.sin(sg*95)*w/W,m.inv(y+sh*math.cos(sg*80)*w/W),w);s=skia.Surface(W,H);c=s.getCanvas();MP.cap=capas(n,t);MP.fondo(c,v,None);sp=math.hypot(x2-x,y2-y)/w*W
    borde(c,v);i=max(0,min(8,math.floor((t-C0)/(4*P))));tt=t-C0-4*P*i
    # el entorno se oscurece y el país queda iluminado
    q=GE[L[n]['c']]['b'];cx,cy=v.xy((q[0]+q[2])/2,m.inv((m.Y(q[3])+m.Y(q[1]))/2));p=skia.Paint();p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx,cy),1250,[m.col('#020812',0),m.col('#020812',.10),m.col('#020812',.62)],[0,.42,1]));c.drawPaint(p)
    rayos(c,cx,cy,t,COL[i],(max(0,1-tt/1.1) if tt>=0 and i else 0)*.9+(.05*i if i>=5 else 0)+(.55 if n==35 else 0))
    vecinos(c,v,t,n)
    for i_ in(n-1,n,n+1):
        if 0<=i_<36:
            u=t-corte(i_)
            if i_==n or (i_==n+1 and u>-.17):pais(c,v,L[i_]['c'],t,corte(i_),i_)
            elif i_==n-1 and u<P+.04:pais(c,v,L[i_]['c'],t,corte(i_),i_)
    if n==35:
        for j in range(4):brasas(c,W*(.2+.2*j),900,20,20,(sg-.25*j)%1.0 if sg>.25*j else -1,['#ffe52e','#35e6ff','#ff4df0','#3dff5c'][j],16,90+j,1.5)
    im=np.array(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType))
    if sp>14:im=blur(im,(x2-x)/w*W*.85,(y2-y)/w*W*.85)
    # halo de las luces
    g=cv2.resize(im[...,:3],(W//6,H//6),interpolation=cv2.INTER_AREA).astype(np.float32);g=cv2.GaussianBlur(np.maximum(g-205,0),(0,0),7);g=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR);im=np.dstack([np.clip(im[...,:3]+g*.60,0,255).astype(np.uint8),im[...,3]]).copy()
    s=skia.Surface(W,H);c=s.getCanvas();c.drawImage(skia.Image.fromarray(im,colorType=skia.kBGRA_8888_ColorType,copy=True),0,0)
    m.degrada(c,W,H,0,600,a=.45,arriba=True);m.vineta(c,W,H,.32)
    ficha(c,t,n);titulo(c,t)
    if i and 0<=tt<.42:c.drawRect(skia.Rect.MakeWH(W,H),m.pt(m.mez(COL[i],'#ffffff',.72),.72*(1-tt/.42)**2))
    return np.array(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType))[...,:3]
def blur(a,dx,dy):
    """desenfoque direccional largo"""
    L_=math.hypot(dx,dy);L_=min(L_,420);an=math.atan2(dy,dx);r=4 if L_>60 else 2;s=cv2.resize(a[...,:3],None,fx=1/r,fy=1/r,interpolation=cv2.INTER_AREA);h,w=s.shape[:2];n=max(3,int(L_/r/1.5));o=np.zeros_like(s,dtype=np.float32)
    for k in range(n):
        q=(k/(n-1)-.5)*L_/r;o+=cv2.warpAffine(s,np.float32([[1,0,math.cos(an)*q],[0,1,math.sin(an)*q]]),(w,h),borderMode=cv2.BORDER_REPLICATE)
    o=cv2.resize((o/n).astype(np.uint8),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC);f=cl((L_-14)/40);o=cv2.addWeighted(o,f,a[...,:3],1-f,0);return np.dstack([o,np.full(o.shape[:2],255,np.uint8)]).copy()
if sys.argv[2]=='s':
    import time;ts=[float(z) for z in sys.argv[3].split(',')];n=9;w,h=240,427;q=np.zeros((h*math.ceil(len(ts)/n),w*n,3),np.uint8);z=time.time()
    for i,t in enumerate(ts):q[i//n*h:i//n*h+h,i%n*w:i%n*w+w]=cv2.resize(cuadro(t),(w,h),interpolation=cv2.INTER_AREA)
    cv2.imwrite(sys.argv[4],q);print((time.time()-z)/len(ts),'s/cuadro')
else:
    f0,f1=int(sys.argv[3]),int(sys.argv[4]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf','17','-bf','0','-g','60','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',sys.argv[5]],stdin=subprocess.PIPE)
    for i in range(f0,f1):p.stdin.write(cuadro(i/60).tobytes())
    p.stdin.close();p.wait();print('OK',f1-f0)
