import sys,os,math,time,random
_a=sys.argv[:]; sys.argv=['x','0','f']
from util import *
import sit,cv2,numpy as np
K,(W,H,SP),OUT=_a[1],map(int,_a[2].split('x')),_a[3]
q=random.Random(7)
SH=dict(sm=-.35,cej=(1.0,-.18),ojo=1.32,op=.62,w=.27)   # susto
MI=dict(sm=-.7,cej=(.95,-.45),ojo=1.28,op=.55,w=.33)     # miedo
EN=dict(sm=-.65,cej=(-.30,.46),ojo=1.0,op=.75,w=.36)     # enfado
RI=dict(sm=1.1,cej=(.55,-.05),ojo=1.0,op=.85,w=.36)      # risa
PI=dict(sm=1.0,cej=(.25,.30),ojo=.98,op=.45,w=.34)       # pícaro
AS=dict(sm=-.85,cej=(.35,.30),ojo=1.05,op=.35,w=.34)     # asco
def pon(c,x,y,r,gesto,gira=0,mira=(0,0),z0=0,gorro=0,**k):
    p=Pais(c,r,GO_.get(c) if gorro==0 else gorro); d=dict(gesto); d.update(k); p.pon((x,y),.6,z0=z0,gira=gira,mira=mira,**d); return p
def cam(p,o,l): 
    p,o=Vector(p),Vector(o); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l
def pub(L,r=.62,g=SH):
    for i,(c,x,y,gi) in enumerate(L): pon(c,x,y,r*q.uniform(.92,1.08),g if i%3 else MI,gi,(cl(-x*.25,-1,1),.1),fase=i)
def gota(x,y,z,s): esf(x,y,z,s,mat('#4fc3ff',.08,co=1,em=.25),None,(.75,.6,1.25),24); torno([(s*.62,0),(s*.30,s*.9),(.004,s*1.7)],mat('#4fc3ff',.08,co=1,em=.25),None,x,y,z+s*.55,n=24)
if K=='1':
    sit.VAR='n'; luz(); jardin(False,5,'#3f7f4a'); nubes(70,17,5,3)
    LU=esf(-13,46,17,2.6,mat('#fff6d8',1,em=3),None,n=40)
    # fronteras de luz: a la izquierda encendidas, a la derecha apagadas y rotas
    on=mat('#ff2f3f',.4,em=16); off=mat('#3a2f38',.8,bump=.3,esc=20)
    for x0,x1 in((-2.4,-9),(-4.6,-17),(-7.5,-27)): tubo([(x0*.9,-6,.09),(x0,-1.5,.09),(x0+.3,1.6,.09),((x0+x1)/2,7,.09),(x1,16,.2)],.075,on)
    for z in(3.1,8.2): tubo([(-14,z,.09),(-8,z+.3,.09),(-1.6,z,.09)],.065,on)
    for x,y in((-3.2,-1.2),(-5.4,1.2),(-3.6,4)): punto(x,y,.8,120,(1,.18,.22),.4)
    for x0,x1 in((2.4,9),(4.6,17)):
        for i in range(26):
            u=i/26; y=-5+u*20; x=x0+(x1-x0)*ss((y+1)/17); 
            if q.random()<.75: caja(x+q.uniform(-.12,.12),y+q.uniform(-.1,.1),.07,.12,.5,.11,off,None,.03,rz=q.uniform(-.7,.7))
    # cuadro eléctrico con palanca
    CB=vac(0,.55,0); am=mat('#ffc21e',.42,co=.5,bump=.06,esc=20); ne=mat('#17171f',.4,co=.4); me=mat('#c9d0da',.25,me=.9)
    caja(0,0,1.35,2.5,.75,2.7,mat('#33405e',.45,co=.5),CB,.12); caja(0,-.36,1.35,2.2,.08,2.4,am,CB,.08)
    for i in range(9): malla([(-1.1+.275*i-.0,-.405,.16),(-1.1+.275*i+.14,-.405,.16),(-1.1+.275*i+.26,-.405,.42),(-1.1+.275*i+.12,-.405,.42)],[(0,1,2,3)],ne,CB) if i<8 else 0
    caja(0,-.42,2.23,1.96,.08,.44,ne,CB,.05); texto3('FRONTERAS',0,-.48,2.23,.335,mat('#ffffff',.5,em=2.6),CB,.02)
    texto3('ON',-.74,-.42,1.66,.30,mat('#7a6a30',.6),CB,.015); texto3('OFF',-.70,-.42,.78,.36,mat('#ff2f3f',.5,em=6),CB,.02); caja(.10,-.42,1.22,.30,.06,1.25,ne,CB,.04)
    PA=vac(.10,-.44,1.22,CB); PA.rotation_euler=(.62,0,0); tubo([(0,0,0),(0,-.95,0)],.085,me,PA); k=torno([(.16,-.62),(.19,-.55),(.19,.55),(.16,.62)],mat('#ff2f3f',.3,co=.7,em=.4),PA,0,-1.0,0,n=32); k.rotation_euler=(0,math.pi/2,0); esf(0,0,0,.2,me,PA)
    # chispas
    for i in range(70): a=q.uniform(-.3,3.4); d=q.uniform(.3,1.9)**1.0; esf(1.1+math.cos(a)*d*.8,-.1-q.uniform(0,.6),2.5+math.sin(a)*d*.7,q.uniform(.012,.04),mat(q.choice(['#fff3a0','#ffc21e','#8fe0ff']),.4,em=26),None,(1,1,1),8)
    for s in range(5): 
        P=[(1.1,-.2,2.6)]; 
        for j in range(5): P.append((P[-1][0]+q.uniform(.05,.35),-.25,P[-1][2]+q.uniform(-.28,.36)))
        for A,B in zip(P,P[1:]): tubo([A,B],.018,mat('#bff0ff',.4,em=30))
    punto(1.6,-1.2,2.8,420,(.6,.85,1),.3); punto(-.2,-2.2,1.2,120,(1,.4,.35),.4)
    pon('ar',2.75,-1.15,1.32,PI,-.42,(-.75,.05),incl=-.10); pon('br',-2.75,-1.15,1.32,SH,.42,(.8,.15),incl=.06)
    pub([('mx',-4.9,2.2,.4),('es',-3.4,3.4,.3),('fr',-6.6,3.6,.5),('jp',-2.0,4.6,.2),('it',4.9,2.2,-.4),('de',3.4,3.4,-.3),('gb',6.7,3.5,-.5),('us',2.1,4.7,-.2),('cn',-5.2,5.6,.3),('in',5.2,5.6,-.3),('cl',0,6.2,0)],.80)
    area(-5,-8,5,-1,0,1,760,3,(.72,.82,1)); area(6,-7,4,2,0,1,620,3,(1,.86,.62)); area(-6,5,5,-2,0,1.4,900,2.5,(.5,.7,1)); area(6,5,5,2,0,1.4,900,2.5,(.5,.8,1)); cam((0,-10.2,2.35),(0,.4,2.28),41); FO=(0,-1,1.5)
if K=='2':
    luz((.8,-.6),3.4,(1,.92,.76),'#2f8ff0','#ffeccc'); jardin(True,3,'#6fb83a'); nubes(75,15,6,3.6); flores(q,(-7,7),(1.5,6),70)
    R=1.62; X=1.30; 
    A=pon('br',-X,0,R,AS,.34,(.95,.12),gorro=None,incl=.05); B=pon('ar',X,0,R,EN,-.34,(-.95,.12),gorro=None,incl=-.05)
    ZC=A.g.location.z
    am=mat('#ffd21e',.32,co=.7,var=.04,esc=8); ne=mat('#191920',.38,co=.5)
    def cinta(z0,z1,sl,ph,e):
        """banda que abraza las dos bolas"""
        n=240; m=7; v=[]
        L=[]; 
        for j in range(m):
            dz=z0+(z1-z0)*j/(m-1)
            for i in range(n):
                a=2*math.pi*i/n; cx=X if math.cos(a)>0 else -X; zz=dz+sl*math.cos(a); rho=math.sqrt(max(.02,(R*1.0)**2-zz*zz))+e; v.append((cx+rho*math.cos(a),rho*math.sin(a),ZC+zz))
        f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m-1) for i in range(n)]; o=malla(v,f,am,None,True); o.data.materials.append(ne)
        # franjas inclinadas según longitud de arco
        s=[0]; 
        for i in range(1,n+1): s.append(s[-1]+math.dist(v[i%n],v[i-1]))
        for k,pg in enumerate(o.data.polygons): j,i=divmod(k,n); pg.material_index=1 if ((s[i]+(j-3)*.09*(1))/.62+ph)%1<.38 else 0
        so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.045; so.offset=1; return o
    cinta(-1.36,-.98,.10,0,.035); cinta(.96,1.34,-.12,.4,.035)
    # cabo suelto y rollo
    torno([(.30,-.21),(.62,-.21),(.62,.21),(.30,.21),(.30,-.21)],am,None,3.75,-1.35,.62,n=48,tapa=False).rotation_euler=(math.pi/2,0,.35); torno([(.26,-.22),(.31,-.22),(.31,.22),(.26,.22),(.26,-.22)],mat('#c89a62',.8),None,3.75,-1.35,.62,n=48,tapa=False).rotation_euler=(math.pi/2,0,.35)
    for x,z,s in((-2.72,2.55,.13),(2.76,2.62,.15),(-2.95,1.95,.10),(3.0,2.0,.10)): gota(x,-.75,z,s)
    pub([],1); 
    for i,(c,x,y,gi) in enumerate([('fr',-4.7,2.4,.45),('it',4.8,2.4,-.45),('es',-3.3,4.2,.3),('de',3.4,4.2,-.3),('mx',-6.6,4.2,.5),('jp',6.6,4.2,-.5),('us',0,4.6,0)]): pon(c,x,y,.95 if i<2 else .9,RI,gi,(cl(-x*.25,-1,1),-.05),z0=.0 if c!='us' else 2.05,fase=i)
    area(-6,-7,5,-1,0,1.5,520,3,(.85,.92,1)); area(-5,5,6,-1,0,2,900,2.5,(1,.95,.8)); area(5,5,6,1,0,2,900,2.5,(1,.95,.8)); cam((0,-9.4,2.0),(0,.2,2.18),42); FO=(0,-1.4,1.6)
if K=='3':
    cielo('#0a0f3c','#3a1a6e',.9); a=cv2.imread('fl/_gb.png')[:,:,:3]; tie=((a[:,:,1].astype(int)>a[:,:,0]+10)|(a.min(2)>200)).astype(np.uint8); tie=cv2.medianBlur(tie,7); bor=cv2.dilate(tie,np.ones((13,13)))-cv2.erode(tie,np.ones((5,5))); o=np.zeros_like(a); hh=np.linspace(0,1,a.shape[0])[:,None,None]; o[:]=(np.array((206,96,18))*(1-hh*.5)+np.array((150,50,10))*hh*.5).astype(np.uint8); o[tie>0]=(40,52,236); o[bor>0]=(250,252,255); o=np.roll(o,int(_a[4]) if len(_a)>4 else 0,1); cv2.imwrite('fl/_uno.png',o)
    m=D.materials.new('uno'); m.use_nodes=True; n=m.node_tree; b=next(z for z in n.nodes if z.type=='BSDF_PRINCIPLED'); i=n.nodes.new('ShaderNodeTexImage'); i.image=D.images.load(os.path.abspath('fl/_uno.png')); tc=n.nodes.new('ShaderNodeTexCoord'); n.links.new(tc.outputs['UV'],i.inputs[0]); n.links.new(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.38; b.inputs['Coat Weight'].default_value=.5
    T=Pais('us',2.75,None,m=m); T.pon((0,2.2),.6,z0=.15,gira=0,mira=(0,-.75),sm=-.75,cej=(1.0,-.42),ojo=1.30,op=.62,w=.30)
    for x,z,s in((-1.95,4.75,.24),(2.05,4.55,.27),(-2.5,3.75,.17),(2.62,3.55,.17)): gota(x,.35,z,s)
    # atmósfera y estrellas
    for k in range(420): 
        a_=q.uniform(-1.1,1.1); e_=q.uniform(-.12,.75); esf(70*math.sin(a_),70*math.cos(a_),70*math.sin(e_),q.uniform(.05,.20),mat(q.choice(['#ffffff','#bcd4ff','#ffe6b0']),1,em=8),None,n=8)
    caja(0,2,-1.6,60,30,.1,mat('#1a1040',.25,co=.5),None,0)
    # los países, abajo, mirando hacia arriba asustados
    for j,(c,x,y,r,g) in enumerate([('br',-4.5,-.9,1.12,SH),('mx',-6.3,.6,1.0,MI),('fr',-3.0,-2.1,.86,SH),('us',4.5,-.9,1.14,SH),('jp',6.3,.6,.95,MI),('es',3.0,-2.1,.86,SH),('de',-7.9,2.2,1.0,SH),('it',7.9,2.2,1.0,SH)]): pon(c,x,y,r,g,.45 if x<0 else -.45,(.75 if x<0 else -.75,.75),z0=-1.5+.55*abs(x)*.42,cab=-.16,fase=j)
    area(-7,-8,7,0,1,2.4,1500,4,(1,.93,.82)); area(7,-7,3,0,0,2,700,4,(.75,.65,1)); area(-8,7,6,0,2,3,2600,3,(.35,.75,1)); area(8,7,6,0,2,3,2600,3,(1,.35,.75)); cam((0,-11.6,2.3),(0,1,2.72),40); FO=(0,0,3)
cd.dof.use_dof=True; cd.dof.focus_distance=(Vector(FO)-CAM.location).length; cd.dof.aperture_fstop=1.6
prep(W,H,SP); S.cycles.adaptive_threshold=.02; S.cycles.max_bounces=6; S.cycles.denoising_quality='HIGH'; S.render.image_settings.quality=98
C.view_layer.update(); S.render.filepath=os.path.abspath(OUT); z=time.time(); bpy.ops.render.render(write_still=True); print('HECHO',K,round(time.time()-z,1))
