# escenarios nuevos de España v2. VAR: d día · n noche · s amanecer
import esc
from esc import *
from base import *
import base
def V(): return esc.VAR
def luzE(az=-.75,el=.95,cal=(1,.88,.70),arr='#2f8fe6',aba='#ffe9cc'):
    v=esc.VAR
    if v=='n':
        cielo('#0a1238','#2c3a7c',.62); sol(.95,az,.95,(.50,.66,1),.06); area(-6,-12,7,0,0,1,240,7,(.55,.68,1)); area(6,-9,3,0,0,1,90,3,(1,.72,.42))
        q=random.Random(1); m=mat('#ffffff',.4,em=26); [esf(q.uniform(-85,85),130,q.uniform(8,75),q.choice([.12,.16,.26]),m,n=6) for _ in range(150)]
    elif v=='s':
        cielo('#4a74cc','#ffb068',1.); sol(1.28,az,4.2,(1,.62,.34),.04); area(-4,-12,6,0,0,1,420,7,(1,.80,.66)); area(5,-10,5,0,0,1,220,5,(.70,.78,1))
    else:
        cielo(arr,aba,.92); sol(el,az,4.3,cal,.035); area(5,-12,6,0,0,1.5,330,6,(.74,.86,1))
def hierba(q,zx,zy,n,col,h=(.06,.2),z=lambda x,y:0):
    vv,ff=[],[]
    for _ in range(n):
        x,y=q.uniform(*zx),q.uniform(*zy); a=q.uniform(0,3.14); k=len(vv); dx,dy=math.cos(a)*.014,math.sin(a)*.014; zz=z(x,y); vv+=[(x-dx,y-dy,zz),(x+dx,y+dy,zz),(x+q.uniform(-.06,.06),y+q.uniform(-.06,.06),zz+q.uniform(*h))]; ff.append((k,k+1,k+2))
    malla(vv,ff,mat(col,.9,var=.25,esc=2.5))
def cordillera(y,n,h,r,col='#6f86a8',nieve='#f6faff',sd=1,x0=-60,x1=60):
    q=random.Random(sd); [monte(x0+(x1-x0)*(i+.5)/n+q.uniform(-4,4),y+q.uniform(-6,8),r*q.uniform(.8,1.25),h*q.uniform(.7,1.25),col,nieve,sd*7+i,n=80) for i in range(n)]
def bosque(q,zx,zy,n,z=lambda x,y:0,evita=lambda x,y:False,cols=('#2f7a3a','#3f8a3c','#4a963e','#27683a')):
    for i in range(n):
        x,y=q.uniform(*zx),q.uniform(*zy)
        if evita(x,y): continue
        if q.random()<.55: pino(x,y,q.uniform(3,6),mat(q.choice(cols),.9,bump=.6,esc=8),None,None,i,z=z(x,y)-.1)
        else: arbol(x,y,q.uniform(2.6,4.2),q.choice(cols),None,i,z(x,y)-.1)
def mastil(x,y,h,f,p=None,s=1.5,an=0):
    """bandera ondeando"""
    g=vac(x,y,0,p); torno([(.05,0),(.04,h)],mat('#c9d0da',.35,me=.8),g,n=12); esf(0,0,h+.06,.09,mat('#e8b83a',.3,me=.9),g,n=14); m=D.materials.new('ba'); m.use_nodes=True; n=m.node_tree; b=next(a for a in n.nodes if a.type=='BSDF_PRINCIPLED'); im=n.nodes.new('ShaderNodeTexImage'); im.image=D.images.load(os.path.abspath(f'fl/{f}.png')); n.links.new(im.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.8
    N=24; w,hh=s*1.5,s; v=[]; F=[]
    for i in range(N+1):
        u=i/N
        for j in(0,1): v.append((u*w,.16*math.sin(u*7+x)*u*s,h-.05-hh*j-.10*u*u*s))
    F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(N)]; me=D.meshes.new('b'); me.from_pydata(v,[],F); me.materials.append(m); uv=me.uv_layers.new(); 
    for p_ in me.polygons:
        for li in p_.loop_indices: k=me.loops[li].vertex_index; uv.data[li].uv=((k//2)/N,1-(k%2))
        p_.use_smooth=True
    o=link(D.objects.new('b',me),g); g.rotation_euler=(0,0,an); return g
def prado():
    luzE(-.8,1.0); hg=lambda x,y:.05*rui(x,y,.9)+(3.4*ss((y-9)/26)*(1+.6*rui(x,y,.10,2)) if y>9 else 0); ter(hg,'#5fae3c',bump=.8,esc=7,var=.2,n=(150,130)); q=random.Random(3); hierba(q,(-11,11),(-8.6,13),26000,'#7ccb48',z=hg); hierba(q,(-11,11),(-8.6,9),2500,'#c9d85a',(.12,.3),hg)
    flores(q,(-10,10),(1.6,9),150,None,lambda x,y:abs(x)<1.2); flores(q,(-7,7),(-7.6,-3),46)
    bosque(q,(-40,40),(20,40),70,hg); cordillera(92,7,27,20,sd=4); cordillera(66,5,13,15,'#5c8a62',None,9)
    # mojón de la frontera
    M=mat('#b9b3a6',.92,bump=.9,esc=5,var=.18); caja(0,3.4,.75,.8,.55,1.6,M,None,.09); torno([(.42,0),(.34,.16),(.05,.36)],M,None,0,3.4,1.52,n=18); texto3('262',0,3.10,.95,.42,mat('#7a1d12',.8),None,.012); [piedra(q.uniform(-1.1,1.1),3.3+q.uniform(-.7,.7),q.uniform(.14,.34),'#a8a296',i) for i in range(9)]
    mastil(-4.6,6.2,3.4,'es',s=1.0); mastil(4.4,6.2,3.4,'fr',s=1.0)
    casa(8.2,15,5,3.6,2.7,'#cfc3ae',(2,1),'#6b5a50',p=vac(0,0,1.2)); W=mat('#8a6238',.9,bump=.7,esc=7,var=.15)
    for i in range(26): x=-14+i*1.1; (caja(x,8.6,.5,.12,.12,1.1,W,None,.02,rz=q.uniform(-.2,.2)) if abs(x)>1.1 else 0)
    for z in(.42,.82):
        for s in(-1,1): tubo([(s*1.5,8.6,z),(s*7,8.6,z+.05),(s*14,8.6,z)],.035,W)
    nubes(120,34,6,7,3); fg(piedra(-6.7,-4.3,.9,'#8f8b82',2,None,-.5)); fg(hojas(6.7,-4.4,-.5,1.0,12,3,'#4f9a3a')); fg(hojas(-6.0,-4.8,-.6,.9,10,5,'#5fae3c'))
def isla():
    luzE(.7,1.0,aba='#fff0d8'); agua('#1f86a8',-.28,(-9,60),.10,.55,1.3); q=random.Random(8)
    ter(lambda x,y:.04*rui(x,y,1.)-1.1*ss((y-1.8)/1.5),'#6cb04a',y=(-9,5),bump=.9,esc=6,var=.2,n=(120,60)); hierba(q,(-10,10),(-8.6,2.2),14000,'#84cf55')
    # la isla: alargada, con arboles y monolito
    ter(lambda x,y:1.05*max(0,1-((x+0)/6.6)**4)*max(0,1-((y-11)/2.4)**2)**.5-.62,'#5fa53e',(-7.4,7.4),(8,14),(110,60),.9,6,.2); hierba(q,(-5.6,5.6),(9.6,12.4),7000,'#79c14c',z=lambda x,y:.36)
    for i in range(17): x=-5.4+i*.68+q.uniform(-.2,.2); (arbol(x,11.4+q.uniform(-.6,.8),q.uniform(2.2,3.6),q.choice(['#3f8f3a','#57a640','#2f7d44']),None,i,.3) if abs(x)>1.0 else 0)
    M=mat('#d8d0c0',.85,bump=.5,esc=6,var=.1); caja(0,10.4,.5,1.5,.9,.34,M,None,.04); caja(0,10.4,1.55,.62,.42,1.9,M,None,.05); caja(0,10.4,2.6,.86,.6,.2,M,None,.04)
    # orillas con casas
    for s,cs in((-1,('#f4ead8','#e8b48a','#f2d28a','#f7f2e8')),(1,('#fffaf0','#d8b8a0','#c9dbe4','#f0e0c4'))):
        ter(lambda x,y,s=s:-.6+2.2*ss((s*x-11)/7)+.2*rui(x,y,.4),'#6aa84a',(s*8 if s>0 else -46,46 if s>0 else -8),(14,60),(60,40),.8,5,.2)
        for i in range(9): casa(s*(14.5+(i%5)*4.4),20+(i//5)*7+q.uniform(-1,1),3.6,3.2,q.uniform(3.6,6),cs[i%4],(2,2),'#b5482f' if s<0 else '#8a4a3a',p=vac(0,0,1.4),marco='#7a3a2a' if s>0 else '#f4efe4')
    mastil(-9.6,12.5,5.6,'es',s=1.6,p=vac(0,0,.2)); mastil(9.0,12.5,5.6,'fr',s=1.6,p=vac(0,0,.2))
    ter(lambda x,y:-1+5*ss((y-44)/40)*(1+.6*rui(x,y,.06)),'#4f8f4a',y=(42,120),bump=1,var=.25); cordillera(120,6,16,24,'#6a8f8a',None,3); nubes(110,30,6,6,5)
    for i in range(14): a,b=q.uniform(-9,9),q.uniform(2.2,3.2); piedra(a,b,q.uniform(.12,.34),'#8d8a86',i,None,-.2)
    fg(hojas(-6.6,-4.4,-.5,1.2,14,3,'#4f9a3a')); fg(hojas(6.8,-4.5,-.5,1.1,14,8,'#5fae3c')); fg(esf(6.1,-4.4,.55,.16,mat('#ff9ab8',.6),None,n=12))
def pueblo():
    luzE(-.8,.9,(1,.86,.66)); losas('#c9b696',(-9,9),(-14,14),.8,'#b8a382'); q=random.Random(5); P=lambda c:c
    st=['#cdb592','#bfa680','#d8c4a4','#c4ad8a','#b89c78']
    for i,(x,y,w,h) in enumerate(((-9.6,8.5,4.2,5.4),(-5.4,10.5,4.0,6.6),(5.6,10,4.2,5.8),(9.8,8,4.4,5.0),(-13.5,6,4,6),(13.8,6,4,6))): casa(x,y,w,4,h,st[i%5],(2,2),'#8a4a34',balcon=i%2==0,marco='#6b4a34')
    M=mat('#cbb38e',.9,bump=.7,esc=5,var=.16); caja(0,17,3.4,7,8,6.8,M,None,.05); malla([(-3.8,12.8,6.8),(3.8,12.8,6.8),(0,12.8,9.4),(-3.8,21,6.8),(3.8,21,6.8),(0,21,9.4)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],mat('#8a4a34',.85,bump=.5,esc=9,var=.12)); torno([(1.1,0),(1.1,.05)],mat('#2d4a66',.15,co=1),None,0,12.95,6.3,n=36).rotation_euler=(1.57,0,0); caja(0,12.96,1.5,1.9,.14,3.0,mat('#5d3a22',.7,bump=.5,esc=6),None,.04)
    caja(-4.4,16,5.6,2.8,2.8,11.2,M,None,.06); [caja(-4.4,14.56,8.6+1.4*k*0,1.0,.1,1.6,mat('#2a2018',.9),None,.02) for k in(0,)]; malla([(-6,14.4,11.2),(-2.8,14.4,11.2),(-2.8,17.6,11.2),(-6,17.6,11.2),(-4.4,16,14)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],mat('#8a4a34',.85,bump=.5,esc=9)); esf(-4.4,14.7,8.5,.42,mat('#c9973a',.35,me=.9),None,(1,1,1.1),20)
    cordillera(80,6,24,19,sd=6); ter(lambda x,y:-1+7*ss((y-24)/36)*(1+.5*rui(x,y,.09)),'#4f9346',y=(22,90),bump=1,var=.25)
    for x in(-7.4,-2.6,3.0,7.6): torno([(.32,0),(.42,.5),(.38,.5)],mat('#b5563a',.8,bump=.3),None,x,7.2,0,n=22); copa(x,7.2,.95,.55,'#4a963e',None,int(x*3)); [esf(x+.4*math.cos(k*1.05),7.2+.4*math.sin(k*1.05)-.1,1.0+.18*(k%3),.10,mat('#ff4a5e',.6),None,n=10) for k in range(6)]
    farola(-3.6,5.2,3.6); farola(4.6,5.2,3.6); bomb([(-8,6,5.2),(-2.7,6,4.6),(2.7,6,4.6),(8,6,5.2)],16,('#e8323c','#ffd23f'),.09,.5); nubes(100,30,5,6,4)
    fg(caja(-6.7,-4.3,.1,1.2,.8,1.2,mat('#b5563a',.8,bump=.3),None,.08),copa(-6.7,-4.3,1.1,.8,'#4a963e')); fg(hojas(6.8,-4.4,-.4,1.1,12,4,'#4f9a3a'))
def tirolina():
    luzE(.75,1.0,arr='#2f93ea',aba='#ffeccc'); agua('#2a86b0',-.9,(4,60),.08,.5,1.2); q=random.Random(4)
    hh=lambda x,y:.05*rui(x,y,.9)-1.6*ss((y-3.2)/2.2); ter(hh,'#b7a653',y=(-9,7),bump=.9,esc=5,var=.2,n=(120,60)); hierba(q,(-10,10),(-8.6,3.2),13000,'#cbc060'); hierba(q,(-10,10),(-8.6,3.2),5000,'#7fb04a')
    H=lambda x,y:-1.4+7.5*ss((y-20)/16)*(1+.5*rui(x,y,.10,3)); ter(H,'#9aa850',(-60,60),(18,100),(150,90),1,4,.25)
    cs=('#ffffff','#fdf6ea','#fff9f0'); 
    for i in range(46):
        x=-15+q.uniform(0,30); y=23+q.uniform(0,11); z=H(x,y); casa(x,y,q.uniform(1.8,2.8),2,q.uniform(1.5,2.4),cs[i%3],(2,1),'#c0603a',p=vac(0,0,z-.3),marco=q.choice(['#3f7ab8','#e0a83a','#f4efe4']))
    x,y=5,31; z=H(x,y); casa(x,y,3,3,5,'#ffffff',(1,2),None,p=vac(0,0,z),marco='#e0a83a'); torno([(1.1,0),(.9,.8),(.2,1.5)],mat('#e0a83a',.7),None,x,y,z+5,n=20)
    M=mat('#a8926a',.95,bump=.9,esc=3,var=.2); cx,cy=-9,46; cz=H(cx,cy); caja(cx,cy,cz+1.6,9,5,4.6,M,None,.05); [caja(cx+a,cy-1.6,cz+2.6,2.2,2.2,7.2,M,None,.05) for a in(-4.4,4.4)]; [caja(cx-4+i*.95,cy-2.55,cz+4.2,.5,.3,.6,M,None,.03) for i in range(9)]
    for i in range(60): x=q.uniform(-40,40); y=q.uniform(19,60); copa(x,y,H(x,y)+.5,q.uniform(.5,1.1),q.choice(['#5a7a3a','#6a8a40','#4a7038']),None,i,4)
    # torre de la tirolina
    W=mat('#7a5230',.85,bump=.6,esc=6,var=.15); [caja(-6.2+a,3.0+b,2.3,.2,.2,5.6,W,None,.03) for a in(-.8,.8) for b in(-.6,.6)]; caja(-6.2,3,3.3,2.3,1.8,.16,W,None,.03); caja(-6.2,3,5.0,2.5,2.0,.14,mat('#c0603a',.8),None,.03); [caja(-6.2,3.7,z,1.8,.08,.08,W,None,.01) for z in(3.9,4.3)]
    tubo([(-5.4,3.2,4.7),(0,14,2.6),(5.6,27,2.7)],.035,mat('#3a3a44',.4,me=.8)); g=vac(-3.0,13,-.75)
    malla([(-1.6,-.5,.5),(1.7,-.5,.5),(2.4,0,.6),(1.7,.5,.5),(-1.6,.5,.5),(-1.3,-.3,0),(1.4,-.3,0),(1.4,.3,0),(-1.3,.3,0)],[(0,1,6,5),(1,2,6),(2,3,7,6),(3,4,8,7),(4,0,5,8),(5,6,7,8)],mat('#e0483a',.4,co=.5),g); 
    cartel3('ESPAÑA',-3.2,4.2,1.7,.42,'#c8323c','#ffe08a',2.2); [caja(-3.2+a,4.3,.7,.09,.09,2.,W,None,.01) for a in(-.7,.7)]; nubes(110,34,6,7,7)
    fg(hojas(-6.8,-4.4,-.5,1.1,14,3,'#8a9a4a')); fg(piedra(6.7,-4.4,.9,'#b09a72',4,None,-.5))
def orillapt():
    """la orilla portuguesa, de noche o al amanecer"""
    luzE(-.7,1.0,aba='#ffeccc'); losas('#d8cdb8',(-9,4.4),(-14,14),.7,'#8a8a92'); agua('#2a7aa8',-.7,(4.4,60),.08,.5,1.2); q=random.Random(9)
    H=lambda x,y:-1.4+6*ss((y-24)/18)*(1+.5*rui(x,y,.10,6)); ter(H,'#a8a850',(-60,60),(22,100),(130,80),1,4,.25)
    for i in range(26): x=-20+q.uniform(0,40); y=27+q.uniform(0,10); casa(x,y,2.4,2,q.uniform(1.6,2.4),'#ffffff',(2,1),'#c0603a',p=vac(0,0,H(x,y)-.3))
    for x,c in((-8.6,'#ffffff'),(8.8,'#fff6e4')): casa(x,3.4,4,4,4.6,c,(2,2),'#c0603a',balcon=True,marco='#3f7ab8')
    # azulejos y torre con reloj
    caja(-3.6,4.0,.5,5.2,.4,1.,mat('#ffffff',.3,co=.6),None,.03); [caja(-5.9+i*.42,3.78,.5,.36,.04,.8,mat(['#2f6fc0','#cfe0f7'][i%2],.25,co=.8),None,.02) for i in range(12)]
    caja(4.2,6.2,3.4,1.9,1.7,8,mat('#ffffff',.7,bump=.2),None,.05); torno([(.72,0),(.72,.08)],mat('#fffdf4',.4,em=2.5 if V()=='n' else .1),None,4.2,5.32,5.9,n=40).rotation_euler=(1.57,0,0); torno([(.80,0),(.80,.05)],mat('#3f7ab8',.4),None,4.2,5.36,5.9,n=40).rotation_euler=(1.57,0,0); malla([(3.0,5.1,7.4),(5.4,5.1,7.4),(5.4,7.3,7.4),(3.0,7.3,7.4),(4.2,6.2,9.2)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],mat('#c0603a',.8,bump=.4,esc=9))
    farola(-1.0,3.2,3.6); farola(7.0,2.6,3.6); g=vac(-.6,10,-.62); esf(0,0,.1,1.,mat('#3f7ab8',.4,co=.5),g,(2.2,.8,.5),24); caja(0,0,.42,3.6,1.1,.08,mat('#f4efe4',.6),g,.02); torno([(.05,.4),(.04,3.4)],mat('#8a6238',.8),g,n=10); malla([(0,.02,3.3),(0,.02,.9),(1.7,.02,1.)],[(0,1,2)],mat('#ff8a3a',.8),g)
    [torno([(.26,0),(.34,.42),(.3,.42)],mat('#b5563a',.8),None,x,2.6,0,n=20) or copa(x,2.6,.8,.42,'#4a963e',None,i) for i,x in enumerate((-6.2,1.6))]; nubes(110,32,5,6,2); fg(hojas(6.8,-4.4,-.4,1.1,12,4,'#4f9a3a')); fg(caja(-6.8,-4.4,.3,1.,.9,1.6,mat('#2f6fc0',.35,co=.7),None,.08))
def andorra():
    luzE(-.8,1.05,(1,.92,.80),arr='#3f9ae8',aba='#e8f2ff'); _nv=mat('#f2f7ff',.55,bump=.35,esc=5); ter(lambda x,y:.06*rui(x,y,.9),'#eaf2ff',y=(-9,26),bump=.35,esc=5,var=.04,ro=.55); q=random.Random(6)
    cs=('#a87848','#c9a878','#8a5c38','#b89068','#9a6a42'); T=('RELOJES','PERFUMES','ESQUÍ','CHOCOLATE','CÁMARAS'); K=('#1f4a8a','#a83a6a','#c8323c','#6b3a22','#2a6a5a')
    for i in range(5):
        x=-11.6+i*5.8; casa(x,10,5.2,4,6.0+.8*(i%2),cs[i],(3,2),None,balcon=True,marco='#5a3a24',toldo=None); caja(x,7.9,1.25,4.6,.12,1.9,mat('#ffd9a0',.3,em=5 if V()=='n' else 1.3,co=.6),None,.03); [caja(x-1.5+k*1.5,7.8,1.25,.1,.12,1.9,mat('#4a2f1c',.7),None,.02) for k in range(3)]; cartel3(T[i],x,7.7,2.7,.42,K[i],'#fff2cf',4.4)
        h=6.0+.8*(i%2); malla([(x-3.1,7.2,h-.1),(x+3.1,7.2,h-.1),(x+3.1,12.6,h-.1),(x-3.1,12.6,h-.1),(x,7.0,h+2.2),(x,12.6,h+2.2)],[(0,1,4),(2,3,5),(0,4,5,3),(1,2,5,4)],_nv); [torno([(.05,0),(.01,-.5)],mat('#dff2ff',.05,co=1),None,x-2.8+k*.5,7.2,h-.1,n=8) for k in range(12)]
    for x in(-8.7,-2.9,2.9,8.7): farola(x,6.6,3.4); pino(x+1.0,6.9,2.4,mat('#2f6a48',.9,bump=.6,esc=8),None,_nv,int(x))
    [esf(q.uniform(-11,11),q.uniform(3.6,6.2),0,q.uniform(.4,.9),_nv,None,(1.6,1,.45),18) for _ in range(16)]; cordillera(60,6,30,17,'#5f7a96','#ffffff',5)
    for i in range(50): x=q.uniform(-34,34); y=q.uniform(22,40); pino(x,y,q.uniform(3,6),mat('#2f5f48',.9,bump=.6,esc=8),None,_nv,i,z=max(0,(y-20)*.16))
    for a in(-.12,.1): caja(-6.4,4.9,1.1,.14,.05,2.2,mat('#e0392b' if a<0 else '#ffc83a',.35,co=.6),None,.02,ry=a,rx=-.15)
    bomb([(-12,7,5.4),(-4,7,5),(4,7,5),(12,7,5.4)],24,('#ffd98a','#ff8a6a','#8ad0ff'),.08,.5); nubes(95,38,5,6,4); fg(esf(-6.7,-4.4,-.3,1.2,_nv,None,(1.5,1,.75),28)); fg(pino(6.9,-4.0,3.2,mat('#2f6a48',.9,bump=.6,esc=8),None,_nv,77,z=-.6))
def peaje():
    luzE(-.75,1.0,aba='#ffe9d0'); q=random.Random(2); ter(lambda x,y:-.04+(4*ss((y-26)/30)*(1+.6*rui(x,y,.09)) if y>26 else 0),'#5f9f45',bump=.9,var=.22); hierba(q,(-20,20),(12,24),9000,'#79bb4c',(.1,.3))
    A=mat('#4c5260',.92,bump=.35,esc=14,var=.10); caja(0,2,-.03,60,20,.1,A,None,0); Bl=mat('#f4f4ee',.8); [caja(x,-9+k*2.4,.024,.13,1.3,.01,Bl,None,0) for x in(-3.1,3.1) for k in range(8)]
    # marquesina
    W=mat('#eef2f6',.4,co=.3); caja(0,8.2,5.0,27,6.4,.5,W,None,.08); caja(0,4.95,5.0,27,.12,.75,mat('#1f4fa0',.4,co=.4),None,.03); texto3('PÉAGE',-6.6,4.85,5.0,.62,mat('#ffffff',.5,em=2.5 if V()=='n' else .4),None,.02); texto3('PEAJE',6.6,4.85,5.0,.62,mat('#ffffff',.5,em=2.5 if V()=='n' else .4),None,.02); [caja(-12+i*3,7.2,4.72,2.0,.5,.06,mat('#ffffff',.4,em=9 if V()=='n' else 1.2)) for i in range(9)]
    for x in(-9.3,-3.1,3.1,9.3):
        caja(x,8.2,2.4,.36,.36,4.9,W,None,.04); caja(x,7.4,.18,1.5,6.6,.34,mat('#c9ccd2',.8),None,.08); g=vac(x,6.6,.34); caja(0,0,.75,1.2,1.5,1.5,mat('#e8323c' if abs(x)<4 else '#f2b824',.4,co=.5),g,.06); caja(0,0,1.95,1.14,1.44,1.0,mat('#bfe6ff',.05,co=1),g,.04); caja(0,0,2.55,1.4,1.7,.2,W,g,.05); [caja(x+s*.55,4.05,.55,.12,.12,.8,mat('#ffc83a' if k%2 else '#2a2630',.6),None,.02) for s in(-1,1) for k in(0,)]
    for x,ok in((-6.2,1),(0,1),(6.2,0)): torno([(.34,0),(.34,.1)],mat('#3fe07a' if ok else '#ff3a3a',.4,em=12),None,x,4.86,4.3,n=24).rotation_euler=(1.57,0,0)
    for x,c in((-7.2,'#3f8ab8'),(6.0,'#e0a03a')): coche(x,13,c,1.57)
    bosque(q,(-40,40),(26,50),46,lambda x,y:4*ss((y-26)/30)*(1+.6*rui(x,y,.09))); cordillera(95,6,20,19,'#7a92b0','#f6faff',8); nubes(110,32,6,6,9)
    fg(torno([(.36,-.5),(.10,.9)],mat('#ff6a1e',.5,co=.4),None,-6.6,-4.4,0,n=24),torno([(.27,.1),(.2,.36)],mat('#ffffff',.5),None,-6.6,-4.4,0,n=24)); fg(torno([(.36,-.5),(.10,.9)],mat('#ff6a1e',.5,co=.4),None,6.7,-4.4,0,n=24),torno([(.27,.1),(.2,.36)],mat('#ffffff',.5),None,6.7,-4.4,0,n=24))
def estudio():
    """mesa de trabajo junto a una ventana con la Luna"""
    cielo('#101830','#28305a',.35); W=mat('#a8693a',.45,bump=.35,esc=3,var=.16,co=.35); caja(0,2.5,-.16,26,13,.3,W,None,.1); [caja(0,-3.4+k*1.7,-.004,26,.03,.012,mat('#6b3f22',.7),None,0) for k in range(7)]
    P=mat('#3a4a86',.85,bump=.15,esc=12); caja(0,9.4,5,30,.3,13,P,None,0); caja(0,9.15,4.3,6.4,.12,5.2,mat('#f4efe4',.5),None,.05); caja(0,9.06,4.3,5.9,.05,4.7,mat('#0c1644',.3,em=1.2),None,0); esf(1.2,8.95,5.1,.8,mat('#fff3cf',.8,em=5,bump=.3,esc=3),None,(1,.12,1),40); q=random.Random(3); [esf(q.uniform(-2.8,2.8),8.98,q.uniform(2.3,6.4),.03,mat('#ffffff',.4,em=14),n=6) for _ in range(40)]; caja(0,9.0,4.3,.12,.08,4.7,mat('#f4efe4',.5),None,.02); caja(0,9.0,4.3,5.9,.08,.12,mat('#f4efe4',.5),None,.02)
    for s in(-1,1): N=16; malla([(s*(3.2+.09*i),8.7+.13*math.sin(i*1.9),z) for i in range(N) for z in(7.2,1.2)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(N-1)],mat('#e0483a',.85),None,True)
    # estantería
    for s in(-1,1):
        for k in range(4): caja(s*8.2,8.6,1.3+k*1.9,5.2,1.1,.14,W,None,.02); x=s*8.2-2.4; 
        for k in range(3):
            x=s*8.2-2.4
            while x<s*8.2+2.3: w=q.uniform(.14,.34); h=q.uniform(.9,1.5); caja(x+w/2,8.5,1.38+k*1.9+h/2,w*.93,.8,h,mat(q.choice(['#e0483a','#3f7ab8','#f2b824','#3f9a6a','#8a5ac0','#f4efe4','#e88a3a']),.6,co=.2),None,.02); x+=w
    g=vac(-6.2,4.6,0); torno([(.7,0),(.68,.1),(.1,.16)],mat('#23262e',.4,me=.6),g,n=30); tubo([(0,0,.1),(-.5,0,2.),(.7,0,3.4)],.06,mat('#23262e',.4,me=.6),g); k=torno([(.7,0),(.24,.62),(.2,.7)],mat('#2f9a6a',.35,co=.6),g,.85,0,2.85,n=30); k.rotation_euler=(0,.35,0); esf(.85,0,2.95,.24,mat('#ffe2a0',.4,em=26),g,n=16); punto(-5.2,4.4,2.5,520,(1,.78,.45),.3)
    torno([(.42,0),(.46,.95),(.42,.95),(.38,.1)],mat('#3f7ab8',.3,co=.7),None,6.4,3.6,0,n=30); [torno([(.05,0),(.05,1.6),(.01,1.8)],mat(c,.5),None,6.4+.14*math.cos(i*1.6),3.6+.14*math.sin(i*1.6),.12,n=8) for i,c in enumerate(('#ffc83a','#e0392b','#3fd06a','#ff7ad0'))]; torno([(.40,0),(.44,.8),(.40,.8)],mat('#fffaf0',.3,co=.7),None,4.7,4.2,0,n=30); torno([(.40,.7),(.01,.7)],mat('#4a2a18',.2,co=.8),None,4.7,4.2,0,n=30)
    area(-3,-9,7,0,0,1,560,6,(1,.86,.68)); area(6,-8,5,0,0,1,240,5,(.62,.74,1)); area(2,6,7,0,0,0,160,4,(.6,.72,1)); fg(caja(6.8,-4.3,-.1,1.6,1.1,.5,mat('#e0483a',.5),None,.05),caja(6.9,-4.3,.32,1.4,1.,.34,mat('#3f7ab8',.5),None,.05)); fg(torno([(.4,-.5),(.44,.7)],mat('#f2b824',.4,co=.6),None,-6.8,-4.3,0,n=28))
def carrera():
    luzE(-.8,1.0,(1,.90,.70),arr='#2f93ea'); q=random.Random(4); R=lambda y:3.0*math.sin((y-4)*.11)
    H=lambda x,y:(0 if y<8 else 6.5*ss((y-9)/44)*(1+.45*rui(x,y,.08,2)*min(1,abs(x-R(y))/6)))
    ter(H,'#86a848',y=(-9,90),bump=.9,var=.22,n=(140,140))
    A=mat('#5a606c',.9,bump=.3,esc=14); Y=[-9+i*1.1 for i in range(70)]; malla([(R(y)+s*(6.4 if y<6 else max(1.7,6.4-(y-6)*.6)),y,(H(R(y),y) if y>8 else 0)+.05) for y in Y for s in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(69)],A,None,True)
    # lavanda en hileras
    for s in(-1,1):
        for r in range(9):
            for j in range(26): y=5+j*.95; x=s*(8.2+r*1.5)+R(y)*.4; esf(x,y,H(x,y)+.16,.42,mat('#8a5ad8' if (r+j)%3 else '#a878e8',.9,bump=1,esc=18,var=.2),None,(.8,1.1,.8),10)
    # vallas, pancarta y público
    V_=mat('#e8edf2',.4,co=.3); 
    for s in(-1,1):
        for i in range(8): x=s*(5.5+.0*i); y=1.2+i*1.5; caja(s*6.6,y,.55,.08,1.4,.9,mat(['#f2d024','#ffffff'][i%2],.6),None,.02)
    g=vac(0,8.4,0); [torno([(.34,0),(.34,5.0)],mat('#f2d024',.45,co=.3),g,a,0,0,n=22) for a in(-5.4,5.4)]; caja(0,0,5.0,11.6,.8,1.5,mat('#f2d024',.45,co=.3),g,.2); texto3('META',0,-.44,5.0,1.0,mat('#1c1c26',.6),g,.03)
    for s in(-1,1):
        for i in range(24): x=s*(7.2+q.uniform(0,2.6)); y=1.0+q.uniform(0,12); esf(x,y,.62+q.uniform(0,.3),.42,mat(q.choice(['#e0483a','#3f7ab8','#f4efe4','#3f9a6a','#f2b824','#8a5ac0','#ff8ab8']),.6),None,n=18); [esf(x-s*.0+a,y-.36,.78,.10,mat('#ffffff',.4),None,n=10) for a in(-.13,.13)]; [esf(x+a,y-.44,.78,.05,mat('#1c1c26',.4),None,n=8) for a in(-.13,.13)]
    mastil(-7.6,9.5,5.5,'fr',s=1.4); mastil(7.6,9.5,5.5,'es',s=1.4); cordillera(105,7,34,20,'#6f86a8','#f6faff',11); bosque(q,(-50,50),(34,60),50,H,lambda x,y:abs(x-R(y))<6); nubes(120,44,5,6,3)
    fg(esf(-6.8,-4.4,-.1,.8,mat('#8a5ad8',.9,bump=1,esc=18,var=.2),None,(1.2,1,.9),18)); fg(esf(6.9,-4.4,-.1,.8,mat('#a878e8',.9,bump=1,esc=18,var=.2),None,(1.2,1,.9),18))
def riad():
    luzE(-.85,1.0,(1,.84,.60),aba='#ffe2b8'); q=random.Random(7); losas('#d98a5a',(-9,9),(-14,14),.62,'#2f8a90'); P=mat('#e8a070',.9,bump=.3,esc=10,var=.08); C=mat('#fff2dc',.8,bump=.2)
    caja(0,12.6,4.2,30,.6,8.4,P,None,.05)
    # arcos
    for i in range(5):
        x=-10+i*5; o=mat('#7a3a22',.9) if V()!='n' else mat('#ffb060',.6,em=2.5); caja(x,12.25,1.7,2.4,.12,3.4,o,None,0); torno([(1.2,0),(1.2,.1)],o,None,x,12.31,3.4,n=40).rotation_euler=(1.57,0,0); [caja(x+s*1.42,12.1,1.8,.34,.4,3.6,C,None,.03) for s in(-1,1)]
        for k in range(13): a=math.pi*k/12; caja(x+1.42*math.cos(a),12.1,3.4+1.42*math.sin(a),.40,.4,.34,C if k%2 else mat('#2f8a90',.3,co=.6),None,.03,ry=math.pi/2-a)
    [caja(-14+i*.5,12.22,6.1,.44,.08,.44,mat(['#2f6fc0','#ffffff','#2f8a90','#f2b824'][(i+k)%4],.25,co=.8),None,.02,ry=.785) for i in range(57) for k in(0,)]; caja(0,12.2,6.7,30,.12,.12,C,None,.02); [caja(-14+i*1.2,12.4,8.7,.7,.5,.7,P,None,.04) for i in range(24)]
    for s in(-1,1): casa(s*11.6,6,5,9,8,'#e09a68',(1,1),None,marco='#fff2dc'); palmera(s*7.4,9.2,6.4,3+s)
    # fuente, alfombra, mesa con té y farolillos
    torno([(1.7,0),(1.75,.5),(1.5,.55),(1.4,.2)],mat('#2f8a90',.3,co=.7,bump=.1),None,0,8.8,0,n=8,liso=False); torno([(1.45,.44),(.01,.44)],mat('#3fb0d0',.05,co=1),None,0,8.8,0,n=30); torno([(.2,.4),(.14,1.2),(.7,1.34),(.72,1.44),(.1,1.38)],C,None,0,8.8,0,n=30)
    caja(0,2.2,.02,8.4,3.6,.05,mat('#b5322c',.95,bump=.5,esc=30),None,.02); caja(0,2.2,.045,7.6,2.9,.02,mat('#f2b824',.95,bump=.4,esc=30),None,.01); caja(0,2.2,.055,7.2,2.5,.02,mat('#8a2434',.95,bump=.4,esc=30),None,.01); [caja(-3+i*1.0,2.2,.07,.44,.44,.02,mat('#fff2dc',.9),None,.01,rz=.785) for i in range(7)]
    for x,c in((-4.4,'#e0483a'),(4.4,'#2f6fc0'),(-5.4,'#f2b824'),(5.4,'#8a5ac0')): esf(x,3.6,.32,.62,mat(c,.9,bump=.3,esc=16),None,(1.2,1,.5),22)
    for i,(x,z) in enumerate(((-6,5.4),(-3,6.1),(3,6.1),(6,5.4),(0,5.7))): g=vac(x,5.2,z); torno([(.05,.5),(.26,.3),(.30,0),(.24,-.32),(.05,-.5)],mat(['#ff8a3a','#3fb0d0','#e0483a','#ffc83a','#8a5ac0'][i],.3,em=7 if V()=='n' else 1.2),g,n=8,liso=False); tubo([(0,0,.5),(0,0,5)],.012,mat('#2a2230',.8),g)
    nubes(100,30,4,5,2); fg(hojas(-6.7,-4.4,-.4,1.2,14,3,'#3f8a4a')); fg(torno([(.5,-.6),(.7,0),(.4,.7),(.5,.8)],mat('#c0623a',.6,bump=.3,co=.3),None,6.8,-4.3,0,n=30))
def coliseo():
    luzE(-.8,.95,(1,.88,.66),aba='#ffe8c8'); losas('#c9bba0',(-9,15),(-22,22),.8,'#a89a82'); q=random.Random(3); M=mat('#e2cba4',.9,bump=.6,esc=4,var=.16); O=mat('#4a3626',.95); M2=mat('#cfb58c',.9,bump=.7,esc=4,var=.16)
    R=17; cx,cy=0,34; HT=lambda a:4 if 0<=(a/math.pi*180)%360<=360 and math.cos(a-3.9)>-.35 else 2.6
    N=54
    for i in range(N):
        a=2*math.pi*i/N; x,y=cx+R*math.cos(a),cy+R*.82*math.sin(a); 
        n=4 if (i%N)>38 or (i%N)<8 or 20<i<30 else 3 if i>34 or i<12 else 2
        if y>cy+3 : n=3
        w=2*math.pi*R/N*1.0; g=vac(x,y,0); g.rotation_euler=(0,0,math.atan2(math.sin(a)*R*.82,math.cos(a)*R)+math.pi/2)
        for k in range(n):
            z=k*3.0; 
            if k<3: [caja(s*w*.40,0,z+1.25,w*.26,1.1,2.5,M,g,.03) for s in(-1,1)]; caja(0,.0,z+2.72,w*1.02,1.15,.56,M2,g,.04); caja(0,.42,z+1.2,w*.6,.1,2.4,O,g,0); [caja(w*.27*math.cos(math.pi*j/6),0,z+1.95+w*.27*math.sin(math.pi*j/6)*.9,.20,1.08,.26,M,g,.02,ry=math.pi/2-math.pi*j/6) for j in range(7)]; [torno([(.12,0),(.10,2.4)],M2,g,s*w*.44,.62,z+.05,n=10) for s in(-1,)]
            else: caja(0,0,z+1.3,w*1.02,1.0,2.6,M,g,.04); caja(0,.52,z+1.4,.5,.1,.7,O,g,.02); caja(0,0,z+2.7,w*1.04,1.25,.3,M2,g,.03)
    for i in range(26): piedra(q.uniform(-15,15),q.uniform(7.5,13.5),q.uniform(.2,.7),q.choice(['#d8c4a0','#cbb48c']),i)
    for x,y,h,ro in((-8.4,7.4,4.6,0),(8.6,7.2,3.0,1),(10.6,9,5.0,0)): torno([(.62,0),(.62,.22),(.45,.32)],M,None,x,y,0,n=24); torno([(.44,.3),(.38,h)],M,None,x,y,0,n=28,on=lambda a,j:.05*math.sin(a*14)); (torno([(.38,h),(.62,h+.3),(.64,h+.46)],M,None,x,y,0,n=24) if not ro else 0)
    for i in range(16): x=q.choice([-1,1])*q.uniform(19,34); y=q.uniform(14,40); torno([(.16,0),(.12,1.4)],mat('#6a4a30',.9),None,x,y,0,n=8); [esf(x+q.uniform(-1.3,1.3),y,4.6+q.uniform(-.2,.4),q.uniform(.9,1.4),mat('#3f7a3c',.9,bump=.8,esc=7),None,(1.3,1,.55),14) for _ in range(4)] if i%2 else esf(x,y,3.8,1.1,mat('#2f6a38',.9,bump=.7,esc=7),None,(.55,.55,3.2),18)
    mastil(-5.8,6.6,4.4,'it',s=1.2); nubes(110,30,6,6,6); fg(torno([(.62,-.6),(.6,.0),(.46,.1),(.42,1.0)],M,None,-6.8,-4.3,0,n=26)); fg(piedra(6.8,-4.3,.9,'#d8c4a0',3,None,-.4),hojas(6.0,-4.8,-.5,.8,9,2,'#5a8a3c'))
def londres():
    esc.VAR='n' if esc.VAR=='n' else 's'; cielo('#3a4f8a','#ff9a5e',.8) if esc.VAR=='s' else cielo('#101a44','#3a3f7a',.6); sol(1.3,.8,2.6,(1,.66,.42),.05); area(-4,-12,6,0,0,1,400,7,(1,.84,.70)); area(5,-10,5,0,0,1,260,5,(.66,.76,1)); q=random.Random(6)
    losas('#8f8f96',(-9,6.2),(-14,14),.75,'#7c7c86'); agua('#2f5f86',-1.0,(7,34),.06,.5,1.4); B=mat('#d9c59a',.8,bump=.3,esc=8,var=.10); caja(0,6.6,.45,30,.5,.9,B,None,.04); [caja(-14+i*2.0,6.6,.98,.5,.6,.3,B,None,.04) for i in range(15)]
    # parlamento
    S_=mat('#cfa868',.85,bump=.5,esc=6,var=.12); D_=mat('#a88148',.85,bump=.5,esc=6); LV=mat('#ffd98a',.4,em=5)
    caja(5,42,3.6,40,6,9,S_,None,.05)
    for i in range(34): x=-14+i*1.16; caja(x,38.85,3.2,.26,.3,9.6,D_,None,.03); torno([(.2,0),(.02,1.5)],D_,None,x,38.85,8.0,n=6); [caja(x+.58,38.93,1.2+k*2.1,.5,.1,1.3,LV if q.random()<.6 else mat('#3a4a66',.2,co=.8),None,.02) for k in range(4)]
    # torre del reloj
    x,y=-5.2,30; caja(x,y,6.2,3.6,3.6,15,S_,None,.05); [caja(x+a,y-1.86,5.6,.16,.14,13,D_,None,.02) for a in(-1.5,-.9,-.3,.3,.9,1.5)]; caja(x,y,14.6,4.3,4.3,4.4,S_,None,.06); torno([(1.62,0),(1.62,.10)],mat('#e0b050',.3,me=.8),None,x,y-2.14,14.7,n=50).rotation_euler=(1.57,0,0); torno([(1.44,0),(1.44,.16)],mat('#fffbe8',.5,em=2.6),None,x,y-2.16,14.7,n=50).rotation_euler=(1.57,0,0)
    [caja(x+1.18*math.sin(k*math.pi/6),y-2.36,14.7+1.18*math.cos(k*math.pi/6),.09,.05,.28,mat('#1c1c26',.5),None,0,ry=k*math.pi/6) for k in range(12)]; caja(x,y-2.40,14.7-.42,.13,.05,.95,mat('#1c1c26',.5),None,.01); caja(x,y-2.42,14.7+.52,.10,.05,1.15,mat('#1c1c26',.5),None,.01)
    malla([(x-2.3,y-2.3,16.8),(x+2.3,y-2.3,16.8),(x+2.3,y+2.3,16.8),(x-2.3,y+2.3,16.8),(x-1.,y-1.,19.4),(x+1.,y-1.,19.4),(x+1.,y+1.,19.4),(x-1.,y+1.,19.4)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],mat('#3f5f58',.6,bump=.3)); torno([(1.0,0),(.8,1.),(.06,3.2)],mat('#3f5f58',.6),None,x,y,19.4,n=8)
    # puente, noria y cabina
    for i in range(5): z=vac(14+i*5,24,-1.0); [caja(2.5*math.cos(math.pi*k/8),0,1.9*math.sin(math.pi*k/8),.6,2.,.3,mat('#5f8a72',.7),z,.03,ry=math.pi/2-math.pi*k/8) for k in range(9)]
    caja(24,24,1.3,26,2.2,.5,mat('#5f8a72',.7),None,.04)
    g=vac(5.6,4.4,0); Rj=mat('#d0202c',.35,co=.6); caja(0,0,1.45,1.15,1.15,2.9,Rj,g,.06); caja(0,0,3.0,1.3,1.3,.3,Rj,g,.1); [caja(0,-.59,.75+k*.38,.86,.03,.30,mat('#ffe2a0',.2,em=2.2),g,.01) for k in range(5)]; [caja(-.0+a,-.61,1.5,.03,.03,1.95,Rj,g,0) for a in(-.15,.15)]; caja(0,-.62,2.72,.9,.03,.22,mat('#fffaf0',.5,em=1),g,.01); farola(-7.6,5.6,3.8); farola(2.6,5.8,3.8); farola(8.4,5.6,3.8)
    mastil(-9.0,5.0,4.6,'gb',s=1.2); nubes(120,30,7,7,8); fg(farola(-6.9,-4.0,2.2,vac(0,0,-1.6))); fg(hojas(6.8,-4.4,-.4,1.,12,4,'#3f7a4a'))
def giza():
    luzE(-.8,.95,(1,.86,.60),arr='#3f9ae0',aba='#ffe0a8'); q=random.Random(5); H=lambda x,y:.05*rui(x,y,.7)+.7*ss((y-6)/12)*(rui(x,y,.18,3)+.3); ter(H,'#e6bd72',bump=.6,esc=5,var=.12,n=(150,130)); M=mat('#dcb068',.92,bump=.5,esc=3,var=.18); M2=mat('#f2e2bc',.8,bump=.3)
    def pir(x,y,b,h,n,tapa=False):
        for k in range(n): u=k/n; w=b*(1-u); caja(x,y,h*(k+.5)/n,w*2,w*2,h/n*1.02,M if not(tapa and u>.76) else M2,None,.03,rz=.62)
    pir(-13,58,13,19,34); pir(9,70,13.5,20,34,True); pir(27,74,7,10,22); pir(-26,66,3,4,10)
    # esfinge
    g=vac(8.4,17,.3); S_=mat('#d8a860',.92,bump=.8,esc=4,var=.16); caja(1.4,1.4,.9,5.0,1.9,1.8,S_,g,.4); [caja(-1.9,1.4+s*.75,.35,2.6,.55,.7,S_,g,.2) for s in(-1,1)]; esf(-.8,1.4,2.6,.82,S_,g,(.9,.9,1.05),24); caja(-.6,1.4,2.5,1.0,2.1,1.6,S_,g,.25); caja(-1.35,1.4,2.45,.4,1.0,1.1,S_,g,.2)
    for x,y,h in((-8.8,9,5.4),(-7.4,10.4,4.4),(9.6,9,5.6),(-15,16,5),(17,20,5.4)): palmera(x,y,h,int(h*7),None,H(x,y))
    for i in range(20): piedra(q.uniform(-11,11),q.uniform(2.4,9),q.uniform(.08,.34),'#c99a58',i,None,0)
    g=vac(-6.6,5.8,0); [caja(a,b,1.5,.12,.12,3.0,mat('#7a5230',.8),g,.02) for a in(-1.6,1.6) for b in(-1,1)]; [malla([(-1.8+k*.45,-1.3,2.7),(-1.35+k*.45,-1.3,2.7),(-1.35+k*.45,1.3,3.3),(-1.8+k*.45,1.3,3.3)],[(0,1,2,3)],mat(['#e0483a','#fff2dc'][k%2],.9),g) for k in range(8)]; mesa(-6.6,5.6,2.8,1.,.7,'#8a5a34','#2f8a90'); [torno([(.12,0),(.2,.3),(.08,.55),(.12,.6)],mat(c,.4,co=.5),None,-7.6+i*.5,5.5,.76,n=18) for i,c in enumerate(('#c0623a','#2f6fc0','#e0a83a','#3f9a6a','#c0623a'))]
    mastil(5.0,6.0,3.8,'eg',s=1.1) if os.path.exists('fl/eg.png') else 0; nubes(140,40,4,5,9); fg(piedra(-6.8,-4.4,.8,'#d8a860',3,None,-.4)); fg(hojas(6.8,-4.4,-.5,1.1,11,6,'#6a9a4a'))
def laponia():
    esc.VAR='n'; cielo('#0a1440','#24487a',.7); sol(.9,-.7,1.1,(.55,.72,1),.08); area(-4,-12,7,0,0,1,380,7,(.66,.78,1)); area(5,-9,3,0,0,1,200,4,(1,.70,.42)); q=random.Random(14); Nv=mat('#f0f6ff',.5,bump=.3,esc=5); HH=lambda x,y:.10*rui(x,y,.7)+(2.4*ss((y-12)/26)*(1+.6*rui(x,y,.09)) if y>12 else 0); ter(HH,'#e8f1ff',bump=.35,esc=5,var=.04,ro=.5,n=(130,110))
    [esf(q.uniform(-90,90),130,q.uniform(10,80),q.choice([.12,.18,.28]),mat('#ffffff',.4,em=26),n=6) for _ in range(170)]
    # aurora
    for k,(col,z,e) in enumerate((('#3affa0',30,2.6),('#38d8ff',37,1.7),('#a86aff',44,1.4))):
        N=70; v=[]; 
        for i in range(N+1): x=-80+160*i/N; y=112+5*math.sin(x*.05+k)+3*math.sin(x*.13+k*2); v+=[(x,y,z-6+3*math.sin(x*.06+k*1.7)),(x,y,z+4+3*math.sin(x*.06+k*1.7)+2*math.sin(x*.31+k))]
        m=D.materials.new('au'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o=n.nodes.new('ShaderNodeOutputMaterial'); em=n.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(*lin(col),1); em.inputs[1].default_value=e; tr=n.nodes.new('ShaderNodeBsdfTransparent'); mx=n.nodes.new('ShaderNodeMixShader'); at=n.nodes.new('ShaderNodeAttribute'); at.attribute_name='a'; no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.25; tc=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.05); n.links.new(tc.outputs['Object'],mp.inputs[0]); n.links.new(mp.outputs[0],no.inputs['Vector']); mu=n.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; n.links.new(at.outputs['Fac'],mu.inputs[0]); n.links.new(no.outputs[0],mu.inputs[1]); n.links.new(mu.outputs[0],mx.inputs[0]); n.links.new(tr.outputs[0],mx.inputs[1]); n.links.new(em.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],o.inputs[0])
        ob=malla(v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N)],m,None,True); a=ob.data.attributes.new('a','FLOAT','POINT'); [setattr(d,'value',.95 if i%2==0 else .0) for i,d in enumerate(a.data)]
    P=mat('#2a5a4a',.9,bump=.6,esc=8)
    for i in range(60): x=q.uniform(-32,32); y=q.uniform(12,44); (pino(x,y,q.uniform(4,8),P,None,Nv,i,z=HH(x,y)-.1) if not(-13<x<-2 and y<18) else 0)
    # cabaña de troncos
    g=vac(-6.6,9.6,0); W=mat('#8a5230',.8,bump=.6,esc=4,var=.18); [torno([(.2,-2.9),(.2,2.9)],W,g,0,-2.0,.2+.38*k,n=14).__setattr__('rotation_euler',(0,1.57,0)) for k in range(8)]; caja(0,0,1.5,5.6,3.7,3.0,W,g,.05); LV=mat('#ffc060',.4,em=9); [caja(x,-2.24,1.7,1.0,.1,1.0,LV,g,.03) for x in(-1.7,1.7)]; [caja(x,-2.3,1.7,.07,.08,1.0,W,g,0) for x in(-1.7,1.7)]; [caja(x,-2.3,1.7,1.0,.08,.07,W,g,0) for x in(-1.7,1.7)]; caja(0,-2.24,1.2,1.1,.1,2.2,mat('#b5322c',.5),g,.04); torno([(.36,-.05),(.36,.05)],mat('#2f8a48',.9,bump=1,esc=14),g,0,-2.36,1.75,n=24).rotation_euler=(1.57,0,0); malla([(-3.6,-2.9,2.9),(3.6,-2.9,2.9),(3.6,2.4,2.9),(-3.6,2.4,2.9),(-3.6,-.2,5.2),(3.6,-.2,5.2)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],Nv,g); bomb([(-10.0,6.7,3.0),(-6.6,6.7,2.8),(-3.2,6.7,3.0)],16,('#ff5a5a','#ffd23f','#5aff8a','#5ab4ff'),.09,.25); punto(-6.6,6.0,1.7,260,(1,.68,.34),.4); caja(1.7,0,5.1,.8,.8,1.6,mat('#8a7a72',.9,bump=.5),g,.04); [esf(-4.9+.25*i,9.7,6.4+.7*i,.3+.2*i,mat('#c9d4ea',1,em=.15),None,(1.1,1,.9),16) for i in range(5)]
    # árbol de Navidad, trineo y regalos
    pino(5.6,7.6,5.6,mat('#2f7a48',.9,bump=.6,esc=8),None,None,5,z=0); [esf(5.6+(1.75*(1-u))*math.cos(u*31),7.6+(1.75*(1-u))*math.sin(u*31),.9+u*4.6,.13,mat(CO[int(u*40)%5],.3,em=8),n=12) for u in [i/40 for i in range(40)]]; esf(5.6,7.6,5.9,.26,mat('#ffd23f',.4,em=18),n=10); punto(5.6,5.6,2.4,160,(1,.72,.5),.5)
    for i,(x,y,s,c,d) in enumerate(((3.6,5.8,.9,'#e0392b','#ffd23f'),(4.6,5.2,.7,'#3f7ab8','#ffffff'),(6.9,5.6,.85,'#3f9a6a','#ff5a5a'),(7.8,6.4,.7,'#8a5ac0','#ffd23f'),(3.0,6.6,.6,'#f2b824','#e0392b'))): caja(x,y,s*.45,s,s,s*.9,mat(c,.4,co=.4),None,.04,rz=.3*i); caja(x,y,s*.45,s*.16,s*1.03,s*.93,mat(d,.4),None,.01,rz=.3*i); caja(x,y,s*.45,s*1.03,s*.16,s*.93,mat(d,.4),None,.01,rz=.3*i)
    [esf(q.uniform(-10,10),q.uniform(3.2,6),0,q.uniform(.4,1.),Nv,None,(1.5,1,.4),18) for _ in range(12)]; fg(esf(-6.8,-4.4,-.3,1.2,Nv,None,(1.5,1,.75),28)); fg(pino(6.9,-4.,3.3,P,None,Nv,77,z=-.6))
def terraza():
    """mesa larga en una plaza de colores"""
    luzE(-.8,1.0,(1,.88,.66),aba='#ffeac8'); q=random.Random(9); losas('#d8b48a',(-9,10),(-16,16),.8,'#c99a70'); cs=('#ff7a5a','#ffc93f','#3fb8a8','#ff6a9a','#5a9ae0','#f2a03a')
    for i in range(6): x=-13+i*5.2; casa(x,13,5.0,4,6.0+.9*(i%3),cs[i],(2,2),'#b5482f',balcon=True,marco='#fffaf0',toldo=['#ffffff','#3f7ab8','#e0483a'][i%3])
    cordillera(70,5,16,18,'#4f8a5a',None,3); [palmera(x,y,h,i) for i,(x,y,h) in enumerate(((-8.6,8.4,6.4),(8.8,8.6,6.8),(-3.0,10,5.8),(3.4,10,6.0)))]
    for k in range(3):
        n=22
        for i in range(n): u=(i+.5)/n; x=-9+18*u; z=5.6-k*.0-1.0*4*u*(1-u)*.7+.35*k; caja(x,7.0-k*1.2,z,.5,.02,.6,mat(['#e0392b','#3f9a6a','#ffffff','#f2b824','#8a5ac0','#3f7ab8'][(i+k*2)%6],.8),None,.0,ry=q.uniform(-.1,.1))
        tubo([(-9+18*j/12,7.0-k*1.2,5.95+.35*k-1.0*4*(j/12)*(1-j/12)*.7) for j in range(13)],.015,mat('#fffaf0',.8))
    farola(-6.6,6.6,3.6); farola(6.8,6.6,3.6)
    for x,c in((-7.0,'#c0623a'),(7.2,'#3f7ab8')): torno([(.4,0),(.55,.8),(.5,.8)],mat(c,.6,co=.3),None,x,4.0,0,n=24); hojas(x,4.0,.7,.9,14,int(x),'#3f9a48')
    nubes(100,28,5,5,3); fg(hojas(-6.8,-4.4,-.4,1.2,14,3,'#3f9a48')); fg(hojas(6.8,-4.4,-.4,1.1,14,7,'#4aa844'))
def anden(tren=False):
    luzE(-.75,1.0,(1,.93,.84),arr='#4aa4ee',aba='#f2f6ff'); q=random.Random(4); G=mat('#c9cdd4',.55,bump=.15,esc=12,var=.06,co=.2); caja(0,-2,-.25,60,13.4,.5,G,None,.04); [caja(-29+i*1.0,3.6,.02,.86,.5,.03,mat('#ffd23f',.6),None,.03) for i in range(59)]; caja(0,4.35,.02,60,.12,.03,mat('#ffffff',.6),None,0); [caja(-20+i*2,-2,.012,.03,13,.01,mat('#a8adb8',.6),None,0) for i in range(21)]
    ter(lambda x,y:-1.4+(6*ss((y-46)/40)*(1+.6*rui(x,y,.07)) if y>46 else 0),'#6aa84e',y=(4,130),bump=.9,var=.2); caja(0,8.2,-1.3,80,6.4,.2,mat('#7a7a80',.95,bump=.9,esc=6),None,0); [caja(0,y,-1.1,80,.12,.2,mat('#a8adb8',.25,me=.9),None,0) for y in(6.6,8.0)]; [caja(-38+i*1.3,7.3,-1.18,.34,2.4,.14,mat('#8a8580',.9),None,0) for i in range(60)]
    caja(0,13.6,-.4,80,3.4,1.4,G,None,.05)
    for x in range(-20,24,8): caja(x,13.8,2.2,.2,.2,4.4,mat('#f4f7fa',.4,co=.3),None,.02)
    caja(0,13.6,4.5,70,3.6,.18,mat('#f4f7fa',.4,co=.3),None,.04); [caja(-24+i*8,12.6,1.6,3.4,.12,1.7,mat(['#ff7a9a','#4aa8ff','#ffd23f','#3fd0a0'][i%4],.4,em=.8),None,.04) for i in range(7)]
    # ciudad, cerezos y monte nevado
    for i in range(30): x=-44+i*3+q.uniform(-1,1); h=q.uniform(4,13); caja(x,34+q.uniform(0,8),h/2-1.4,2.6,2.6,h,mat(q.choice(['#d8dee8','#c0cad8','#e8e2da','#b0bccc']),.7,var=.05),None,.05); [caja(x-.7+.7*a,32.6,z*1.1,.42,.1,.6,mat('#ffe2a0' if q.random()<.3 else '#5a7a9a',.2,co=.7),None,0) for a in range(3) for z in range(int(h/1.2))] if 0 else 0
    monte(-14,118,46,34,'#6a86b0','#ffffff',2,n=120,pico=1.35); 
    for i in range(13): x=-26+i*4.3; y=18+q.uniform(0,3); torno([(.2,-1.4),(.14,1.6)],mat('#5a3a30',.9),None,x,y,0,n=10); [esf(x+q.uniform(-1.2,1.2),y+q.uniform(-.6,.6),2.2+q.uniform(-.2,1.1),q.uniform(.7,1.1),mat(q.choice(['#ffb8d0','#ff9ec0','#ffd0e0']),.9,bump=.8,esc=10,var=.1),None,n=14) for _ in range(8)]
    # techo del andén y reloj
    B=mat('#f4f7fa',.4,co=.3); caja(0,1.0,6.0,60,7,.2,B,None,.04); [caja(x,2.6,3.,.26,.26,6,B,None,.04) for x in(-8.2,8.2)]; caja(0,.6,5.86,50,.24,.05,mat('#ffffff',.4,em=4)); g=vac(0,3.0,4.75); caja(0,0,0,3.4,.26,1.25,mat('#1c2030',.4,co=.4),g,.06); [caja(a,0,.9,.06,.06,.7,B,g,0) for a in(-1.2,1.2)]
    cartel3('東京  TOKYO',-5.6,3.2,4.55,.42,'#1f4fa0','#ffffff',4.2); cartel3('SHINKANSEN',5.6,3.2,4.55,.42,'#1f4fa0','#ffffff',4.2)
    for x in(-6.8,6.6): caja(x,3.0,.45,2.4,.7,.12,mat('#e08a3a',.5,co=.3),None,.04); [caja(x+a,3.0,.2,.1,.6,.4,mat('#8a9098',.3,me=.8),None,.01) for a in(-.9,.9)]
    fg(caja(-6.8,-4.3,.5,1.1,.9,1.9,mat('#e0392b',.35,co=.6),None,.08),caja(-6.8,-4.78,.8,.8,.04,.9,mat('#bfe6ff',.1,em=1.2),None,.02)); fg(caja(6.9,-4.3,.2,.9,.7,1.5,mat('#1f4fa0',.4,co=.5),None,.1))
def tren():
    """sólo el tren: capa aparte para que se mueva"""
    luzE(-.75,1.0,(1,.93,.84),arr='#4aa4ee',aba='#f2f6ff'); g=vac(0,7.3,-.95); m=mat('#f7fafd',.2,co=1); N=60; v,f=[],[]; L=54
    for i in range(N):
        u=i/(N-1); X=-L+u*(L+13); r=ss((X-0)/13) if X>0 else 0; k=math.sqrt(max(.0004,1-r**1.7))
        for a in range(25): b=math.pi*a/24; v.append((X,-1.55*math.cos(b)*(.35+.65*k),.35+3.3*(math.sin(b)**.5)*(.10+.90*k)))
    malla(v,[(i*25+a,i*25+a+1,(i+1)*25+a+1,(i+1)*25+a) for i in range(N-1) for a in range(24)],m,g,True); caja(-24,-1.56,1.3,50,.05,.34,mat('#1f5fc0',.3,co=1),g,.01); caja(-24,-1.57,1.72,50,.05,.08,mat('#1f5fc0',.3,co=1),g,.01); [caja(-47+i*1.5,-1.50,2.35,.86,.10,.66,mat('#14202e',.06,co=1),g,.1) for i in range(31)]; [caja(-40+k*12,-1.54,1.75,1.1,.09,2.4,mat('#dfe6ee',.3,co=.8),g,.05) for k in range(4)]; caja(4.4,-1.02,2.75,2.4,.5,.6,mat('#14202e',.06,co=1),g,.2,rz=.10,ry=.34); esf(11.4,-.6,.95,.17,mat('#fff6d8',.3,em=14),g,(1.5,.5,.8),14)
def luna():
    cielo('#000004','#02030a',.02); sol(1.12,-.95,5.4,(1,.97,.92),.012); area(5,-12,6,0,0,1,120,7,(.55,.70,1)); q=random.Random(8); CR=[(q.uniform(-30,30),q.uniform(5,60),q.uniform(.6,4.5)) for _ in range(70)]+[(-4.4,1.6,1.0),(4.8,2.6,1.3),(-1.5,6.,1.7)]
    def H(x,y):
        z=.10*rui(x,y,.8)+.4*rui(x,y,.13,4)*ss((y-3)/8)+3.2*ss((y-34)/40)*(1+.7*rui(x,y,.07,2))
        for a,b,r in CR:
            d=math.hypot(x-a,y-b)/r
            if d<1.7: z+=r*(.16*math.exp(-((d-1)/.16)**2)-.17*(1-ss((d-.55)/.45)) )
        return z
    ter(H,'#a9a8a6',y=(-9,110),bump=.8,esc=5,var=.12,n=(260,220),ro=1); cordillera(100,6,16,24,'#8f8e8c',None,5)
    for i in range(46): x,y=q.uniform(-12,12),q.uniform(1.6,16); piedra(x,y,q.uniform(.06,.4),'#8f8e8c',i,None,H(x,y)-.02)
    m=mat('#ffffff',.4,em=22); [esf(q.uniform(-95,95),135,q.uniform(6,80),q.choice([.10,.14,.24]),m,n=6) for _ in range(260)]
    g=vac(7.8,12.5,H(7.8,12.5)); Or=mat('#d8a03a',.25,me=.9,bump=.6,esc=9); torno([(1.5,1.1),(1.55,2.0)],Or,g,n=8,liso=False); torno([(1.1,2.0),(1.3,2.7),(1.0,3.5),(.4,3.8)],mat('#c9d0da',.35,me=.7),g,n=8,liso=False); [tubo([(1.2*math.cos(a),1.2*math.sin(a),1.7),(2.3*math.cos(a),2.3*math.sin(a),.1)],.07,Or,g) for a in(.8,2.36,3.93,5.5)]; [torno([(.35,0),(.35,.08)],Or,g,2.3*math.cos(a),2.3*math.sin(a),0,n=16) for a in(.8,2.36,3.93,5.5)]; caja(0,-1.2,2.6,.7,.1,.8,mat('#14202e',.1,co=1),g,.05)
    mastil(3.6,9.0,3.4,'us',s=1.0); fg(piedra(-6.8,-4.4,1.,'#7f7e7c',3,None,-.5)); fg(piedra(6.9,-4.5,.9,'#7f7e7c',6,None,-.5))
def control():
    """carretera de luz en el espacio, con control"""
    cielo('#05020f','#0a0a24',.10); q=random.Random(3); A=mat('#1c1f3a',.22,co=.8,bump=.1,esc=10); caja(0,16,-.1,13.6,50,.2,A,None,.05); [caja(s*6.7,16,.06,.22,50,.18,mat('#39d8ff',.4,em=13),None,.03) for s in(-1,1)]; [caja(0,-8+k*3,.012,.26,1.5,.02,mat('#ffffff',.4,em=6),None,0) for k in range(17)]
    for k in range(7): y=9+k*6; torno([(7.6,-.07),(7.75,0),(7.6,.07)],mat(['#39d8ff','#a86aff','#ff5ac8'][k%3],.4,em=9),None,0,y,2.2,n=70).rotation_euler=(1.57,0,0)
    m=mat('#ffffff',.4,em=22); [esf(q.uniform(-95,95),135,q.uniform(-60,75),q.choice([.12,.16,.28]),m,n=6) for _ in range(360)]
    esf(-26,96,24,9,mat('#d88a4a',.8,bump=.3,esc=.4,var=.25),None,n=60); torno([(13,-.05),(18,-.05),(18,.05),(13,.05)],mat('#e8c89a',.7,var=.2,esc=2),None,-26,96,24,n=90).rotation_euler=(.45,.25,0); esf(30,104,34,5,mat('#4a7ad8',.7,bump=.3,esc=.5,var=.2),None,n=50)
    g=vac(5.0,4.4,0); caja(0,0,1.3,.5,.4,2.6,mat('#e8edf2',.4,co=.5),g,.05); caja(0,-.1,2.9,2.2,.34,1.3,mat('#101426',.4,co=.5),g,.08); texto3('LÍMITE',0,-.32,3.22,.36,mat('#ffffff',.4,em=4),g,.01); texto3('300.000 km/s',0,-.32,2.72,.30,mat('#ff5a4a',.4,em=9),g,.01)
    for i in range(6): x=-5.6+i*.0+i*2.2; caja(x,3.6,.55,2.0,.16,.42,mat('#ff3a3a' if i%2 else '#ffffff',.4,em=1.5),None,.04) if abs(x)<9 and i<3 else 0
    [caja(-6.4+i*2.2,3.6,.25,.12,.3,.5,mat('#c9d0da',.4,me=.7),None,.01) for i in range(4)]; esf(-6.4,3.6,1.0,.2,mat('#3a7aff',.3,em=22),n=14); esf(.2,3.6,1.0,.2,mat('#ff3a3a',.3,em=22),n=14); punto(-6.2,2.6,1.2,260,(.3,.5,1),.2); punto(.4,2.6,1.2,200,(1,.3,.3),.2); area(-3,-10,6,0,0,1,430,6,(.70,.80,1)); area(5,-8,4,0,0,1,230,4,(1,.62,.86)); fg(torno([(.36,-.5),(.10,.9)],mat('#39d8ff',.5,em=3),None,-6.8,-4.4,0,n=24)); fg(torno([(.36,-.5),(.10,.9)],mat('#ff5ac8',.5,em=3),None,6.9,-4.4,0,n=24))
LISTA=dict(prado='nsd',isla='nd',pueblo='nd',tirolina='d',orillapt='ns',andorra='d',peaje='ns',estudio='n',carrera='d',riad='d',coliseo='d',londres='s',giza='d',laponia='n',terraza='d',anden='d',tren='d',luna='n',control='n')
def lejos_mat():
    m=D.materials.new('z'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o=n.nodes.new('ShaderNodeOutputMaterial'); e=n.nodes.new('ShaderNodeEmission'); c=n.nodes.new('ShaderNodeCameraData'); d=n.nodes.new('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[0].default_value=6.; n.links.new(c.outputs['View Z Depth'],d.inputs[1]); n.links.new(d.outputs[0],e.inputs[0]); n.links.new(e.outputs[0],o.inputs[0]); return m
if __name__=='__main__':
    import time; n,esc.VAR,W,H,sp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); v0=esc.VAR; z=time.time(); globals()[n](); os.makedirs('fr',exist_ok=True); esc.acerca(); esc.camara(*CAM0); cd.lens=CAM0[2]*.93  # 7 % de margen para mover la cámara
    prep(W,H,sp,n=='tren'); S.cycles.max_bounces=6; S.cycles.diffuse_bounces=3; esc.tapa(False); S.render.image_settings.quality=94; S.render.filepath=os.path.abspath(f'fr/{n}_{v0}'+('.png' if n=='tren' else '.jpg')); bpy.ops.render.render(write_still=True); print('CUADRO',n,v0,round(time.time()-z,1),flush=True)
    if n=='tren': sys.exit()
    if FG and v0==LISTA[n][-1] or FG and v0=='n': prep(W,H,max(16,sp//2),True); esc.tapa(True); S.render.filepath=os.path.abspath(f'fr/{n}_{v0}_fg.png'); bpy.ops.render.render(write_still=True)
    if v0==LISTA[n][0]:
        esc.tapa(False); prep(W//2,H//2,4); S.cycles.use_denoising=False; S.view_layers[0].material_override=lejos_mat(); S.world=None; S.view_settings.view_transform='Raw'; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='BW'; S.render.image_settings.color_depth='16'; S.render.filepath=os.path.abspath(f'fr/{n}_z.png'); bpy.ops.render.render(write_still=True)
    print('CUADRO fin',round(time.time()-z,1))
