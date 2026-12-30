"""python3 comp9.py mapas | v f0 f1 salida.mp4 | s t,t,... | audio"""
import sys,os,json,math,numpy as np,cv2,skia,glob
H8=__import__('os').environ.get('H8','/home/claude/n8/');W,H=1080,1920;FPS=60;B=.6562;T0=.075;BT=lambda k:T0+B*k;FIN=31.62
Y0,Y1=620,1640;CH=Y1-Y0
# NOMBRES: cambia aquí el rótulo si el retrato 5 no es Hernán Cortés
P=[dict(k='alejandro',n='ALEXANDER THE GREAT',a='"THE UNDEFEATED"',d=['FROM GREECE TO THE EDGE OF INDIA:','HE NEVER LOST A MAJOR BATTLE.'],o=['escudo','casco','xifos'],c=['falange','m_alejandro','nudo','faro']),
 dict(k='carlos',n='CHARLES V',a='"THE SUN NEVER SETS"',d=['HE RULED LANDS IN EUROPE','AND THE AMERICAS, UNDER','MORE THAN ONE CROWN.'],o=['corona','orbe','barco'],c=['galeon','globo','m_carlos','corona']),
 dict(k='napoleon',n='NAPOLEON BONAPARTE',a='"THE LITTLE CORPORAL"',d=['FROM ARTILLERY OFFICER TO EMPEROR:','BY 1812 HE DOMINATED MOST OF EUROPE.'],o=['canon','tambor','balas'],c=['arco','m_napoleon','nieve','duelo']),
 dict(k='cesar',n='JULIUS CAESAR',a='"THE DIE IS CAST"',d=['HE CONQUERED GAUL, CROSSED THE','RUBICON AND CHANGED ROME FOREVER.'],o=['scutum','spqr','gladius'],c=['testudo','m_cesar','dado','columnas']),
 dict(k='cortes',n='HERNÁN CORTÉS',a='"NO WAY BACK"',d=['HE SCUTTLED HIS SHIPS IN 1519. WITH','THOUSANDS OF NATIVE ALLIES, HE TOOK','TENOCHTITLAN IN 1521.'],o=['brujula','ancla','ropera'],c=['flota','hunde','m_cortes','templo'])]
cl=lambda x:max(0.,min(1.,x));eo=lambda x:1-(1-cl(x))**4
LIN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
_t={n:skia.Typeface.MakeFromFile(H8+f'f/{n}.ttf') for n in('MM','S7')}
def F(n,s):f=skia.Font(_t[n],s);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);return f
def tx(c,s,x,y,n,z,a=1.,g=255,esp=0,mx=1010):
    if a<=0:return
    f=F(n,z);w=sum(f.measureText(q)+esp for q in s)-esp
    if w>mx:k=mx/w;z*=k;esp*=k;f=F(n,z);w=mx
    p=skia.Paint(AntiAlias=True);p.setColor(skia.Color(g,g,g,int(255*cl(a))));X=x-w/2
    for q in s:c.drawString(q,X,y,f,p);X+=f.measureText(q)+esp
_i={}
def im(f):
    if f not in _i:
        a=cv2.imread(f,-1)
        if a.ndim==2:a=cv2.cvtColor(a,cv2.COLOR_GRAY2BGRA)
        if a.shape[2]==3:a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
        g=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY);a=np.dstack([g,g,g,a[...,3]])
        a[...,:3]=(a[...,:3].astype(np.uint16)*a[...,3:]//255).astype(np.uint8);_i[f]=skia.Image.fromarray(a,colorType=skia.kBGRA_8888_ColorType,copy=True).withDefaultMipmaps()
        if len(_i)>90:_i.pop(next(iter(_i)))
    return _i[f]
def graba(g,al):
    """contraste + trama de grabado sobre objetos 3D"""
    x=g.astype(np.float32)/255;x=np.clip((x-.06)*1.22,0,1);x=x*x*(3-2*x)*.55+x*.45;h,w=x.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);l=.5+.5*np.sin((yy*.95+xx*.30+6*np.sin(xx*.02))*1.05);l2=.5+.5*np.sin((yy*.35-xx*.95)*1.05);t=np.clip(1-(1-x)*(.42*l+.22*l2*(x<.45)),0,1);return np.clip(x*t*1.18*255,0,255).astype(np.uint8)
def objeto(n):
    f=H8+f'f9/g_{n}.png'
    if not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime(H8+f'f9/o_{n}.png'):
        a=cv2.imread(H8+f'f9/o_{n}.png',-1);g=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY);cv2.imwrite(f,np.dstack([graba(g,0)]*3+[a[...,3]]))
    return im(f)
def pinta(c,m,x,y,h,bl=0,a=1.,rot=0,al='c',osc=1.):
    """imagen con borde inferior en y; bl=desenfoque horizontal"""
    w=h*m.width()/m.height();x0=x-(w/2 if al=='c' else 0);p=skia.Paint();p.setAlphaf(cl(a))
    if bl>1:p.setImageFilter(skia.ImageFilters.Blur(bl,.01))
    if osc<1:p.setColorFilter(skia.ColorFilters.Matrix([osc,0,0,0,0,0,osc,0,0,0,0,0,osc,0,0,0,0,0,1,0]))
    c.save()
    if rot:c.translate(x0+w/2,y-h/2);c.rotate(rot);c.translate(-x0-w/2,-y+h/2)
    c.drawImageRect(m,skia.Rect.MakeXYWH(x0,y-h,w,h),LIN,p);c.restore()
def desliza(t,d,t0,dur=.30):
    """(desplazamiento, desenfoque) de una entrada con latigazo desde d px"""
    u=(t-t0)/dur
    if u<0:return None,0
    e=eo(u);v=(1-cl(u))**3*4*abs(d)/dur/60
    return d*(1-e),min(90,v*.55)
_v=cv2.GaussianBlur(np.pad(np.ones((60,60),np.float32),30),(0,0),16)[30-8:98-0-0,30-8:98][:76,:76]
def clip(n,q):
    """fotograma q (a 60) de un clip, gris 1080x900 float"""
    q=min(43,max(0,q))
    if n=='duelo':n='canones'
    a=cv2.imread(H8+f'f9/c_{n}_{q:03d}.jpg',0)
    if a is None and n=='canones':a=cv2.addWeighted(cv2.imread(H8+f'f9/c_{n}_{q-1:03d}.jpg',0),.5,cv2.imread(H8+f'f9/c_{n}_{min(42,q+1):03d}.jpg',0),.5,0)
    if a is None:raise SystemExit(f'falta {n} {q}')
    if n.startswith('m_'):x=a.astype(np.float32)/255
    else:
        x=a.astype(np.float32)/255;lo,hi=np.percentile(x[::6,::6],(1,99.4));lo=min(lo,.30);x=np.clip((x-lo)/(max(hi,.5)-lo),0,1);x=.62*x*x*(3-2*x)+.38*x**1.25
    
    if n.startswith('m_'):return x
    return cv2.resize(x,(1224,1020),interpolation=cv2.INTER_CUBIC)[:,72:1152]
yy,xx=np.mgrid[0:CH,0:W].astype(np.float32);VI=1-.62*np.clip(((xx/W-.5)**2*3.0+(yy/CH-.5)**2*2.6)-.22,0,1)
def cuadro(t):
    s=skia.Surface(W,H);c=s.getCanvas();c.clear(skia.ColorBLACK);k=(t-T0)/B;fi=round(t*FPS);cap=None
    if k<4-.07/B:
        i=max(0,int(k));u=k-i;S=['MOST','FAMOUS','CONQUERORS','IN THE WORLD'][i];z=1+.10*u+.16*(1-eo(u*4));c.save();c.translate(W/2,960);c.scale(z,z);tx(c,S,0,24,'MM',74,1,255,6);c.restore()
        if i==2:
            for n,x,y,r,sx in(('escudo',90,560,-14,-1),('corona',960,520,12,1),('spqr',120,1690,8,-1),('canon',930,1560,-8,1),('barco',540,470,0,0),('casco',540,1740,0,0)):
                d,b=desliza(t,sx*500 if sx else 0,BT(2));e=eo((t-BT(2))/.25);pinta(c,objeto(n),x+(d or 0)+sx*14*u,y+ (0 if sx else (-1 if y<960 else 1)*(1-e)*300),400 if n!='spqr' else 520,b,1,r+4*u)
    elif k<8:
        tx(c,'LEARNING WITH EDITS',W/2,430,'MM',76,1,255,4);tx(c,'CONQUERORS EDITION',W/2,506,'S7',50,1,235,3)
        c.save();c.clipRect(skia.Rect.MakeLTRB(0,Y0-60,W,Y1))
        E=[4,5,6,7,7.5];X=[-170,110,325,535,725];ZZ=[1000,945,890,835,780]
        for j in range(4,-1,-1):
            d,b=desliza(t,-700 if j==0 else -420,BT(E[j])-(.07 if j==0 else 0))
            if d is None:continue
            pinta(c,im(H8+f"ret_{P[j]['k']}.png"),X[j]+d+10*(t-BT(4)),Y1,ZZ[j],b,1,0,'l',1-.13*j)
        c.restore()
    else:
        j=min(4,int((k-8)/8));q=P[j];u=k-8-8*j;t1=BT(8+8*j);tt=t-t1
        z=1+.06*(1-eo(tt/.2));c.save();c.translate(W/2,358);c.scale(z,z);tx(c,q['n'],0,24,'MM',80,1,255,4);c.restore()
        if u<4:
            tx(c,q['a'],W/2,478,'S7',54,eo((tt-.08)/.2),235,3)
            c.save();c.clipRect(skia.Rect.MakeLTRB(0,Y0-60,W,Y1));OX=[610,800,960]
            for i in(2,1,0):
                d,b=desliza(t,-460,t1+B*(i+1))
                if d is None:continue
                o=objeto(q['o'][i]);r=o.width()/o.height();h=min([750,660,590][i],[530,455,385][i]/r);h=max(h,410);pinta(c,o,OX[i]+d+16*(t-t1-B*(i+1)),Y1-[50,340,70][i],h,b,1,{'xifos':14,'gladius':12,'ropera':16,'spqr':4}.get(q['o'][i],0),'c',1-.12*i)
            d,b=desliza(t,-760,t1);w=940*2/3;pinta(c,im(H8+f"ret_{q['k']}.png"),-70+d+12*tt,Y1,1030,b,1,0,'l');c.restore()
        else:
            i=min(3,int(u-4));f=tt-B*(4+i);a=1
            for m,l in enumerate(q['d']):tx(c,l,W/2,(458 if len(q['d'])==3 else 484)+m*(54 if len(q['d'])==3 else 58),'S7',44,eo((tt-B*4+.02-.07*m)/.15),240,1)
            x=clip(q['c'][i],int(round(f*60)))
            e=(1-eo(f/.22));zz=1+.13*e+.03*cl(f/.66)
            if zz>1.001:M=np.float32([[zz,0,W/2*(1-zz)],[0,zz,CH/2*(1-zz)]]);x=cv2.warpAffine(x,M,(W,CH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            if f<.10 and i%2:n=int(90*(1-f/.10))|1;x=cv2.blur(x,(n,1))
            cap=np.clip(x*VI+.85*max(0,1-f/.09)**1.5*(1 if i in(0,2) else .35),0,1)
        if j==4 and t>FIN-.35:c.drawColor(skia.Color(0,0,0,int(255*cl((t-FIN+.35)/.3))))
    a=np.array(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType))[...,0].astype(np.float32)/255
    if cap is not None:
        fa=1-cl((t-FIN+.35)/.3);a[Y0:Y1]=cap*fa
    r=np.random.default_rng(fi//2);g=cv2.resize(r.standard_normal((H//2,W//2)).astype(np.float32),(W,H));a=a+g*.030*np.clip(a*3,.0,1);return np.clip(a*255,0,255).astype(np.uint8)
def mapas():
    sys.path.insert(0,'/home/claude/plantilla_mapa');os.environ['LIGERO']='1';import motor as m;from shapely.geometry import shape;MP=m.Mapa(1080,1020);fl=m.filtro(0,.62);G=lambda f,S:m.Geo([shape(x['geometry']).buffer(0) for x in json.load(open(H8+'h/'+f))['features'] if x['properties']['NAME'] in S])
    A=G('world_bc323.json',{'Empire of Alexander'});C=G('world_1530.json',{'Spain','Habsburg Netherlands','Naples','Sicily','Sardinia','Holy Roman Empire'});N=G('world_1530.json',{'Cuba (Spain)','Hispaniola (Spain)','Viceroyalty of New Spain'})
    fr=[g for x in json.load(open('/mnt/user-data/outputs/_archivo/dbl/ne/geojson/ne_10m_admin_0_countries.geojson'))['features'] if x['properties']['ADM0_A3']=='FRA' for g in shape(x['geometry']).geoms if g.centroid.y>41 and -6<g.centroid.x<8];GA=m.Geo([*fr,m.paises()['BE']['g'],m.paises()['LU']['g']])
    D=dict(alejandro=((48,33.5,62),(50,33.5,52),[(A,(22.5,40.8))],[[(22.5,40.76),(27.3,40.3),(36.2,36.8),(35.2,33.3),(29.9,31.2),(34.5,31.5),(38,35.5),(43.2,36.5),(44.4,32.5),(52.9,29.9),(59.5,36.3),(66.9,36.75),(70,34),(73.6,32.8)]],[('PELLA',22.5,40.76,0),('BABYLON',44.4,32.5,.45),('HYDASPES',73.0,32.8,.8)]),
     carlos=((4,45.5,40),(5,45.5,34),[(C,(-4,40))],[],[('MADRID',-3.7,40.4,.05),('GHENT',3.7,51.05,.2),('VIENNA',16.4,48.2,.35),('NAPLES',14.25,40.85,.5)]),
     napoleon=((15,48.5,58),(16.5,48.5,52),[],[[(2.35,48.85),(-3.7,40.4)],[(2.35,48.85),(8.6,45.2)],[(2.35,48.85),(11.6,50.9)],[(2.35,48.85),(16.76,49.13)],[(2.35,48.85),(12,51.2),(21,53.5),(30,54.6),(37.6,55.75)]],[('PARIS',2.35,48.85,0),('MADRID',-3.7,40.4,.3),('AUSTERLITZ',16.76,48.6,.42),('MOSCOW',36.6,55.75,.72)]),
     cesar=((5.5,45.6,30),(4.5,46.6,24),[(GA,(5.5,45))],[[(12.45,41.9),(12.4,44.1),(9.2,45.4),(6.15,46.2),(4.5,47.54),(2.3,50.4),(1.2,51.3)]],[('ROME',12.45,41.9,0),('RUBICON',12.4,44.1,.15),('ALESIA',4.5,47.54,.5)]),
     cortes=((-89,20.6,26),(-92.5,20.2,19),[],[[(-82.4,23.1),(-85,21.9),(-86.7,20.6),(-87.6,21.7),(-90.5,21.4),(-92.6,18.8),(-96.1,19.2),(-98.2,19.3),(-99.13,19.43)]],[('HAVANA',-82.4,23.1,0),('VERACRUZ',-95.9,19.0,.62),('TENOCHTITLAN',-99.13,19.43,.85)]))
    for n,(a,b,R,L,E) in D.items():
        for i in range(44):
            u=i/40;e=m.eo(u);v=m.Vista(1080,1020,*[m.lerp(a[z],b[z],e) for z in range(3)],tilt=26);s=skia.Surface(1080,1020);c=s.getCanvas();MP.fondo(c,v,fl)
            m.oscuro(c,1080,1020,.38,'#000000')
            for g,o in R:m.relleno(c,v,g,'#ffffff',.30,crece=(*o,m.eio(u*1.35)),bw=5,glow=1.2,realza=.6)
            for l in L:q=m.ruta(l,60);w=m.eio(u*1.25);p=m.linea(c,v.xyn(q),w,'#ffffff',7,1.0);c.drawCircle(float(p[0]),float(p[1]),11,m.pt('#ffffff'))
            for s_,lo,la,f in E:
                f_=m.eo((u-f*.75)/.18)
                if f_>0:
                    x,y=v.xy(lo,la);c.drawCircle(x,y,9*f_,m.pt('#000000'));c.drawCircle(x,y,6*f_,m.pt('#ffffff'));fo=F('MM',36);w=fo.measureText(s_);X=min(max(x-w/2,44),1080-44-w);Yt=y+48 if s_ in('VERACRUZ','AUSTERLITZ','ROME') else y-22;c.drawString(s_,X,Yt,fo,m.pt('#000000',f_,w=9));c.drawString(s_,X,Yt,fo,m.pt('#ffffff',f_))
            z=np.array(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType))[...,:3];g=cv2.cvtColor(z,cv2.COLOR_BGR2GRAY).astype(np.float32)/255;g=np.clip(g*1.6-.02,0,1);cv2.imwrite(H8+f'f9/c_m_{n}_{i:03d}.jpg',(g*255).astype(np.uint8),[1,95])
        print(n,flush=True)
if __name__=='__main__':
    o=sys.argv[1]
    if o=='mapas':os.makedirs(H8+'f9',exist_ok=True);mapas()
    if o=='s':
        ts=[float(x) for x in sys.argv[2].split(',')];n=8;w=270;hh=480;q=np.zeros((hh*math.ceil(len(ts)/n),w*n),np.uint8)
        for i,t in enumerate(ts):q[i//n*hh:i//n*hh+hh,i%n*w:i%n*w+w]=cv2.resize(cuadro(t),(w,hh),interpolation=cv2.INTER_AREA)
        cv2.imwrite('/dev/shm/n8/s.jpg',q)
    if o=='v':
        import subprocess;f0,f1=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gray','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',sys.argv[4]],stdin=subprocess.PIPE)
        for i in range(f0,f1):p.stdin.write(cuadro(i/60).tobytes())
        p.stdin.close();p.wait()
