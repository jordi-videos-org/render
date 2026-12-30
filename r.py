"""python3 r.py CLAVE v f0 f1 sal.mp4 | CLAVE s t,t… sal.jpg"""
import sys,os,json,math,pickle,numpy as np,cv2,skia,subprocess
import motor as m
A=os.path.dirname(os.path.abspath(__file__))+'/';W,H,FPS=1080,1920,60;P=1.376;C0=.014;FIN=49.36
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
    b=GE[c]['b'];y0,y1=m.Y(b[3]),m.Y(b[1]);w,h=b[2]-b[0],y1-y0;vw=max(w/.66,h/.40*W/H,6.6);vw=min(vw,190);return (b[0]+b[2])/2,(y0+y1)/2,vw
VS=[vista(c['c']) for c in L]
for i in range(1,36):   # camino corto por el antimeridiano no: el mapa base se repite a ±360 pero los países no
    pass
def corte(n):return C0+P*n
def camara(t):
    """(x,y,ancho) con empuje lento y latigazo que empieza .20 antes y termina .24 después del corte"""
    n=max(0,min(35,int((t-C0)/P)));u=(t-corte(n))/P
    def est(i,tt):
        x,y,w=VS[i];s=(tt-corte(i))/P;return x,y+w*.02,w*(1.045-.075*s)
    a,b=.20,.24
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
def pais(c,v,k,t,tn):
    """bandera ajustada a la silueta, con canto 3D, grano, brillo que cruza y salto de entrada"""
    q=senda(k,v);b=GE[k]['b'];x0,y0=v.xy(b[0],b[3]);x1,y1=v.xy(b[2],b[1]);w,h=x1-x0,y1-y0
    if x1<-W or x0>2*W:return
    s=t-tn;gol=max(0,1-abs(s-.20)/.16);e=1+.055*math.sin(math.pi*cl((s-.10)/.26)) if s>.1 else 1
    cx,cy=(x0+x1)/2,(y0+y1)/2;c.save();c.translate(cx,cy);c.scale(e,e);c.translate(-cx,-cy)
    for r in GE[k]['r']:
        z=m.senda(r);z.transform(v.m);c.drawPath(z,m.pt('#ffffff',.0))
    c.save();c.translate(6,18);c.drawPath(q,m.pt('#000000',.55,blur=16));c.restore()
    for i in range(12,0,-2):c.save();c.translate(0,i);c.drawPath(q,m.pt('#141414' if i>2 else '#3a3a3a',1));c.restore()
    c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);im=FL[k];r=im.width()/im.height();fw,fh=(w,w/r) if w/h>r else (h*r,h);fw*=1.01;fh*=1.01
    c.drawRect(skia.Rect.MakeLTRB(x0-900,y0-900,x1+900,y1+900),m.pt('#dc143c' if k=='NP' else CAMPO[k]));p=skia.Paint(AntiAlias=True)
    if k=='NZ':
        for bx,lat0,lat1 in(((166.4,-47.4,174.4,-40.4),-60,-40.42),((172.5,-41.7,178.6,-34.3),-60,-20)):
            X0,Y0=v.xy(bx[0],bx[3]);X1,Y1=v.xy(bx[2],bx[1]);w_,h_=X1-X0,Y1-Y0;f_=(w_,w_/r) if w_/h_>r else (h_*r,h_);c.save()
            if bx[0]>170:z=skia.Path();z.addPoly([skia.Point(*v.xy(*q)) for q in((174.45,-42),(174.45,-41),(172,-40.0),(172,-33),(180,-33),(180,-42))],True);c.clipPath(z,skia.ClipOp.kIntersect,True)
            c.drawImageRect(im,skia.Rect.MakeXYWH((X0+X1)/2-f_[0]/2,(Y0+Y1)/2-f_[1]/2,*f_),m.LIN,p);c.restore()
    elif k in TR:
        for bx,z,ox,oy in TR[k]:
            X0,Y0=v.xy(bx[0],bx[3]);X1,Y1=v.xy(bx[2],bx[1]);w_,h_=X1-X0,Y1-Y0;f_=(w_,w_/r) if w_/h_>r else (h_*r,h_);f_=(f_[0]*z,f_[1]*z);X,Y_=(X0+X1)/2+ox*w_,(Y0+Y1)/2+oy*h_;c.save();c.clipRect(skia.Rect.MakeLTRB(X0-(900 if len(TR[k])==1 else 2),Y0-900,X1+(900 if len(TR[k])==1 else 2),Y1+900));c.drawImageRect(im,skia.Rect.MakeXYWH(X-f_[0]/2,Y_-f_[1]/2,*f_),m.LIN,p);c.restore()
    else:c.drawImageRect(im,skia.Rect.MakeXYWH(cx-fw/2,cy-fh/2,fw,fh),m.LIN,p)
    p=skia.Paint();p.setShader(grunge().makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,m.LIN,skia.Matrix.Translate(cx,cy)));p.setBlendMode(BM.kOverlay);p.setAlphaf(.5);c.drawRect(skia.Rect.MakeLTRB(x0-9,y0-9,x1+9,y1+9),p)
    p=skia.Paint();p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,y0),skia.Point(0,y1)],[m.col('#ffffff',.18),m.col('#000000',.0),m.col('#000000',.30)]));c.drawRect(skia.Rect.MakeLTRB(x0-9,y0-9,x1+9,y1+9),p)
    c.drawPath(q,m.pt('#000000',.38,w=14,blur=6));z=cl((s-.30)/.45)
    if 0<z<1:
        X=lerp(x0-h*.5-120,x1+h*.5+120,z);c.save();c.translate(X,cy);c.skew(-.45,0);c.drawRect(skia.Rect.MakeXYWH(-42,-h,84,2*h),m.pt('#ffffff',.42,blur=16));c.restore()
    if gol>0:c.drawPaint(m.pt('#ffffff',.55*gol))
    c.restore();c.drawPath(q,m.pt('#ffffff',.92,w=2.6));c.restore()
def titulo(c,t):
    i=max(0,min(8,int((t-C0)/(4*P))));tt=t-C0-4*P*i;a,b=J['n'][i]+' ',J['pal'];z=1+.42*(1-eo(tt/.20)) if i else 1+.12*(1-eo(tt/.25));z*=1+.018*math.sin(math.pi*cl(((t-C0)%P)/.22));T=104;w=m.ancho(a+b,'M9',T)
    if w>980:T*=980/w;w=980
    z=min(z,1066/w);wa=m.ancho(a,'M9',T);c.save();c.translate(W/2,392);c.scale(z,z);x=-w/2
    for s,X,k in((a,x,COL[i]),(b,x+wa,'#ffffff')):
        f=m.fuente('M9',T);bl=skia.TextBlob.MakeFromString(s,f)
        for o,al,bu in((14,.55,13),(6,.5,4)):c.drawTextBlob(bl,X,o,m.pt('#000000',al,blur=bu))
        for d in range(7,0,-1):c.drawTextBlob(bl,X,d,m.pt(m.mez(k,'#000000',.62)))
        p=m.pt('#ffffff');p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-T*.75),skia.Point(0,0)],[m.col(m.mez(k,'#ffffff',.30)),m.col(k)]));c.drawTextBlob(bl,X,0,p)
        if k!='#ffffff':c.drawTextBlob(bl,X,0,m.pt(k,.35,blur=18,bm=BM.kPlus))
    c.restore()
def ficha(c,t,n):
    s=t-corte(n);f=min(cl((s-.20)/.20),cl((P-.13-s)/.10)) if n<35 else cl((s-.2)/.2)
    if f<=0:return
    d=L[n];y=1452;c.save();c.translate(W/2,y);g=.6+.4*eb(f);c.scale(g,g);w1=m.ancho(d['n'],'M9',46);w2=m.ancho(d['v'],'M9',62);k2=min(1,900/w2);w=max(w1+0,w2*k2)+76
    R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-62,w,168),30,30);c.drawRRect(R,m.pt('#000000',.45*f,blur=18));c.drawRRect(R,m.pt('#07121f',.80*f));c.drawRRect(R,m.pt(COL[min(8,n//4)],f,w=4))
    m.texto(c,d['n'],0,0,'M9',46,'#ffffff',f,sombra=False);m.texto(c,d['v'],0,76,'M9',62*k2,COL[min(8,n//4)],f,sombra=False);c.restore()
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
def cuadro(t):
    (x,y,w),n=camara(t);(x2,y2,w2),_=camara(min(FIN,t+1/FPS));v=m.Vista(W,H,x,m.inv(y),w);s=skia.Surface(W,H);c=s.getCanvas();MP.fondo(c,v,None);sp=math.hypot(x2-x,y2-y)/w*W
    borde(c,v)
    if sp<60:c.drawRect(skia.Rect.MakeWH(W,H),m.pt('#000a12',.12))
    vecinos(c,v,t,n)
    for i in(n-1,n+1,n):
        if 0<=i<36 and (i==n or abs(t-corte(max(i,n)))<.26):
                k=1. if i==n else cl((t-corte(i)+.25)/.10) if i>n else cl((corte(n)+.25-t)/.10)
                if k<1:c.saveLayerAlpha(None,int(255*k))
                pais(c,v,L[i]['c'],t,corte(i))
                if k<1:c.restore()
    im=np.array(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType))
    if sp>14:im=blur(im,(x2-x)/w*W*.85,(y2-y)/w*W*.85)
    s=skia.Surface(W,H);c=s.getCanvas();c.drawImage(skia.Image.fromarray(im,colorType=skia.kBGRA_8888_ColorType,copy=True),0,0)
    i=max(0,min(8,int((t-C0)/(4*P))));m.degrada(c,W,H,0,640,a=.42,arriba=True);m.vineta(c,W,H,.35+.06*i)
    ficha(c,t,n);titulo(c,t);tt=t-C0-4*P*i
    if i in BL:
        a=(1-cl(tt/.62))**1.5
        if a>0:c.drawRect(skia.Rect.MakeWH(W,H),m.pt('#ffffff',a))
    b=max([0]+[1-cl((corte(4*j)-t)/.09) for j in BL if 0<corte(4*j)-t<.09])
    if b:c.drawRect(skia.Rect.MakeWH(W,H),m.pt('#ffffff',b))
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
