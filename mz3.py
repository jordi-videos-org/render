"""mz3.py VIDEO WxHxSP out f q…(pulsos) | r f0 f1 (cuadros a 30)"""
import sys,os,time,math,subprocess
K=sys.argv[1]; sys.argv=[sys.argv[0]]+sys.argv[2:]
from props import *
import base,cara as CA
from guion import *
Y=V[K]; A,B_,R_=Y['A'],Y['B'],Y['R']; G=Y['G']; q0=random.Random(5)
sg=lambda t,a,b:cl((t-a)/(b-a)); eio=lambda x:(4*x**3 if x<.5 else 1-(-2*x+2)**3/2) if 0<x<1 else cl(x)
def back(x,c=1.9): x=cl(x); return 1+(c+1)*(x-1)**3+c*(x-1)**2
def reb(d,k=7,f=3.2): return math.exp(-k*d)*math.cos(6.283*f*d) if d>=0 else 0     # rebote tras un golpe (d en pulsos)
def hop(t,t0,h=1.,d=1.): u=(t-t0)/d; return h*4*u*(1-u) if 0<u<1 else 0
W,H,SP=map(int,sys.argv[1].split('x')); MODO=sys.argv[3]; fr=[T(float(a)) for a in sys.argv[4:]] if MODO=='f' else [i/30 for i in range(int(sys.argv[4]),int(sys.argv[5]))]
ESC=lambda q:1 if q<C1-1e-6 else 2 if q<C2-1e-6 else 3
USA=set(ESC(t/BE) for t in fr)
HX=lambda c:c.upper()
def cil(r,h,m,p=None,x=0,y=0,z=0,n=40): return torno([(r*.96,0),(r,h*.05),(r,h*.95),(r*.96,h)],m,p,x,y,z,n=n)
def imagen(f,em=.0,ro=.55):
    m=D.materials.new('i'); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); im=n.nodes.new('ShaderNodeTexImage'); im.image=D.images.load(os.path.abspath(f)); im.extension='EXTEND'; uv=n.nodes.new('ShaderNodeUVMap'); uv.uv_map='U'; n.links.new(uv.outputs[0],im.inputs[0]); n.links.new(im.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=ro; b.inputs['Sheen Weight'].default_value=.15
    if em: n.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    return m
class Tela:
    """bandera de tela: ondea, y puede ser tragada por la batidora"""
    def __init__(s,c,w=4.2,h=3.1,n=(34,22),palo=False,dos=None):
        s.w,s.h,s.n=w,h,n; nx,ny=n; s.o=malla([(i,0,j) for j in range(ny) for i in range(nx)],[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],imagen(f'fc/{c}.png',.10),None,True)
        uv=s.o.data.uv_layers.new(name='U'); L=s.o.data.loops
        for k in range(len(L)): v=L[k].vertex_index; uv.data[k].uv=((v%nx)/(nx-1),(v//nx)/(ny-1))
        s.U,s.V=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny)); so=s.o.modifiers.new('s','SOLIDIFY'); so.thickness=.05
    def pon(s,t,x,y,z,k=1.,fase=0,traga=0,boca=(0,0,6),amp=.20,rz=0,rx=0,giro=0):
        """t en segundos; traga 0..1"""
        U,V=s.U,s.V; X=(U-.5)*s.w*k; Z=(V-.5)*s.h*k; a=amp*(.35+.65*U); ph=U*7-t*7+fase+V*1.1; Yy=np.sin(ph)*a*k+.35*a*np.sin(ph*1.9+1); X=X-.10*np.abs(np.sin(ph))*a; Z=Z+.10*np.sin(U*5-t*5+fase)*a*2
        if rx: Z,X=Z*math.cos(rx)-X*math.sin(rx),X*math.cos(rx)+Z*math.sin(rx)
        if rz: X,Yy=X*math.cos(rz)-Yy*math.sin(rz),X*math.sin(rz)+Yy*math.cos(rz)
        P=np.stack([X+x,Yy+y,Z+z],2)
        if traga>0:
            g=np.clip(traga*1.75-.75*(.75*V+.25*np.abs(U-.5)*2),0,1); e=g*g*(3-2*g); bx,by,bz=boca; r=(1-e)**1.3; an=e*6.5; dx=(P[...,0]-bx); dy=(P[...,1]-by); X2=bx+(dx*np.cos(an)-dy*np.sin(an))*r*(1-.55*np.sin(np.pi*e)); Y2=by+(dx*np.sin(an)+dy*np.cos(an))*r; Z2=P[...,2]*(1-e)+(bz+1.4*np.sin(np.pi*np.clip(e*1.1,0,1))*(1-e)-3.0*np.clip(e*1.6-.6,0,1))*e; P=np.stack([X2,Y2,Z2],2)
        s.o.data.vertices.foreach_set('co',P.astype(np.float32).ravel()); s.o.data.update()
# ---------------------------------------------------------------- personajes
QU=dict.fromkeys([A,B_,R_,*G]); 
if K=='ivory': QU['ie']=None
bolas([c.upper() for c in QU]); CR={c:CA.Cara(BO[c.upper()],c.upper()) for c in QU}; POS={}
def bola3(c,x,y,z,r,t,ex='feliz',mira=(0,0),h=0,sq=0,rot=(0,0,0),habla=0,fase=0):
    """z = suelo; h = altura del salto; sq = aplastamiento"""
    o=BO[c.upper()]; e=1+.018*math.sin(t*6+fase); sz=(1-sq)*e; sx=1/math.sqrt(max(.3,sz)); o.scale=(r*sx,r*sx,r*sz); o.location=(x,y,z+r*sz+h); o.rotation_euler=rot; CR[c].pon(CA.EX[ex] if isinstance(ex,str) else ex,mira,habla,CA.parpa(t,sum(map(ord,c)))); POS[c]=1; ve(o,True)
def aterriza(q,t0,k=.30): return k*reb(q-t0,5,1.7) if q>=t0 else 0
def chistera(p):
    g=vac(.0,.06,.86,p); g.rotation_euler=(-.06,-.12,0); m=mat('#17171f',.35,co=.5); torno([(.88,.05),(.92,.0),(.86,-.02),(.55,-.03),(.55,.02),(.50,.10),(.52,.70),(.56,.80),(.50,.83),(.01,.83)],m,g,n=56); torno([(.525,.08),(.53,.24)],mat('#c21f33',.6),g,n=56,tap=False); return g
def medalla(p):
    g=vac(0,0,0,p); tubo([(-.70,-.62,-.18),(-.35,-.93,-.42),(0,-.93,-.66)],.05,mat('#e0312f',.6),g); tubo([(.70,-.62,-.18),(.35,-.93,-.42),(0,-.93,-.66)],.05,mat('#e0312f',.6),g); z=cil(.24,.08,mat('#ffd23f',.22,me=.85),g,0,-.93,-.76); z.rotation_euler=(math.pi/2+.55,0,0); return g
# ---------------------------------------------------------------- batidora
def vidrio3(al=.16):
    m=D.materials.new('gl'); m.use_nodes=True; n=m.node_tree; N=n.nodes.new; o=next(x for x in n.nodes if x.type=='OUTPUT_MATERIAL'); tr=N('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.93,.98,1,1); gl=N('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.04; lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; mr=N('ShaderNodeMapRange'); mr.inputs[3].default_value=.05; mr.inputs[4].default_value=.75; mx=N('ShaderNodeMixShader'); L=n.links.new; L(lw.outputs['Facing'],mr.inputs[0]); L(mr.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(gl.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); return m
def bandas(cols):
    """líquido con vetas de colores de las dos banderas"""
    m=D.materials.new('liq'); m.use_nodes=True; n=m.node_tree; N=n.nodes.new; L=n.links.new; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); g=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Object'],sp.inputs[0]); at=N('ShaderNodeMath'); at.operation='ARCTAN2'; L(sp.outputs[1],at.inputs[0]); L(sp.outputs[0],at.inputs[1])
    nz=N('ShaderNodeTexNoise'); nz.noise_dimensions='4D'; nz.inputs['Scale'].default_value=.55; nz.inputs['Detail'].default_value=2; L(g.outputs['Object'],nz.inputs['Vector'])
    M=lambda op,a,b_:(lambda x:(setattr(x,'operation',op),[L(v,x.inputs[i]) if not isinstance(v,(int,float)) else setattr(x.inputs[i],'default_value',v) for i,v in enumerate((a,b_))],x.outputs[0])[-1])(N('ShaderNodeMath'))
    w=N('ShaderNodeValue'); w.name='giro'; s=M('ADD',M('MULTIPLY',at.outputs[0],1/6.28318),M('MULTIPLY',sp.outputs[2],.30)); s=M('ADD',s,M('MULTIPLY',nz.outputs[0],1.0)); s=M('ADD',s,w.outputs[0]); s=M('FRACT',s,0); r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='EASE'; e=r.color_ramp.elements; k=len(cols); e[0].color=(*lin(cols[0]),1); e[1].position=(k-1)/k+.06; e[1].color=(*lin(cols[-1]),1)
    for i in range(k-1):
        if i: z=e.new(i/k+.06); z.color=(*lin(cols[i]),1)
        z=e.new((i+1)/k-.005); z.color=(*lin(cols[i]),1)
    L(s,r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); L(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.12; b.inputs['Roughness'].default_value=.18; b.inputs['Coat Weight'].default_value=.6; m['w']=1; return m,w,nz
MB=mat(Y['maq'],.22,co=.8); MB2=mat(Y['maq2'],.28,co=.7); CRO=mat('#d5dbe6',.18,me=.95); NEG=mat('#1b1822',.5); BLA=mat('#ffffff',.4,co=.4); INK='#15101c'
JB,JT,RB,RT=2.25,6.35,1.62,2.28        # vaso: alturas y radios
rj=lambda z:RB+(RT-RB)*cl((z-JB)/(JT-JB))
class Batidora:
    def __init__(s,cols,nsh=230):
        s.g=vac(0,0,0); s.vz=vac(0,0,0,s.g)
        torno([(2.05,0),(2.12,.10),(2.10,.35),(1.95,.9),(1.72,1.55),(1.66,1.95),(1.60,2.05)],MB,s.g,n=64); torno([(2.14,.02),(2.18,.09),(2.14,.18)],CRO,s.g,n=64,tap=False); torno([(1.72,2.0),(1.80,2.06),(1.80,2.22),(1.70,2.27)],CRO,s.g,n=64)
        d=cil(.56,.10,CRO,s.g,0,-2.02,1.0,48); d.rotation_euler=(math.pi/2-.22,0,0); s.d=vac(0,-2.10,1.0,s.g); s.d.rotation_euler=(-.22,0,0); s.dd=vac(0,0,0,s.d); k=cil(.42,.20,BLA,s.dd,0,0,0,40); k.rotation_euler=(math.pi/2,0,0); caja(0,-.22,.20,.09,.06,.34,mat('#ff3b4e',.4,em=.3),s.dd,.02)
        for a in(-1.15,1.15): e=esf(a,-1.80,.72,.13,mat('#7dff8a' if a<0 else '#ffd23f',.3,em=.8),s.g,n=16)
        gl=vidrio3(); torno([(RB,JB),(RB+.05,JB+.25)]+[(rj(JB+(JT-JB)*i/8)+.02,JB+(JT-JB)*i/8) for i in range(1,9)],gl,s.vz,n=72,tap=False); t=torno([(RT+.02,JT-.05),(RT+.09,JT),(RT+.02,JT+.05),(RT-.04,JT)],mat('#eaf6ff',.08,co=1),s.vz,n=72,tap=False)
        for i in range(6): z=JB+.75+i*.55; a=-1.05; tubo([(rj(z)*math.cos(a+j*.03+0)*1.012,rj(z)*math.sin(a+j*.03)*1.012,z) for j in range(5 if i%2 else 9)],.018,mat('#ffffff',.5,em=.4),s.vz)
        tubo([(RT-.05,0,JT-.45),(RT+1.15,0,JT-.35),(RT+1.25,0,JT-1.6),(RT+.95,0,JB+1.2),(RB+.35,0,JB+.75)],.20,MB,s.vz)
        s.cu=vac(0,0,JB+.12,s.vz)
        for i in range(4): a=i*math.pi/2; o=malla([(.05,-.09,0),(1.05,-.05,.26),(1.12,.03,.30),(.05,.09,.03)],[(0,1,2,3)],CRO,s.cu); o.rotation_euler=(0,0,a); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.03
        esf(0,0,.06,.17,CRO,s.cu,n=16)
        s.tp=vac(0,0,JT,s.vz); torno([(RT+.12,-.02),(RT+.18,.08),(RT+.16,.32),(RT-.05,.40),(1.0,.44)],MB,s.tp,n=72); torno([(.95,.42),(.95,.72),(.86,.80),(.01,.80)],MB2,s.tp,n=48)
        s.lm,s.w,s.nz=bandas(cols); s.n=(60,14); nx,ny=s.n; s.l=malla([(0,0,0)]*(nx*ny+1),[(j*nx+i,j*nx+(i+1)%nx,(j+1)*nx+(i+1)%nx,(j+1)*nx+i) for j in range(ny-1) for i in range(nx)]+[((ny-1)*nx+i,(ny-1)*nx+(i+1)%nx,nx*ny) for i in range(nx)],s.lm,s.vz,True)
        cA=Y['col'][:3]; cB=Y['col'][3:6]; s.sh=[]
        for m_,cs in((0,cA),(1,cB)):
            for i,c in enumerate(cs): p=Part(nsh//6,mat(c,.45,em=.12)); p.o.parent=s.vz; s.sh.append((p,m_,i))
        s.ti=Part(60,mat(cA[0],.5,em=.15)); 
    def liquido(s,t,q,lv,vel,vor):
        nx,ny=s.n
        if lv<=.01: ve(s.l,False); return JB
        ve(s.l,True); top=JB+.12+(JT-JB-.5)*lv; a=np.arange(nx)/nx*6.28318; V_=[]
        for j in range(ny):
            if j<8: z=JB+.10+(top-JB-.10)*j/7; r=(rj(z)-.05)*(1 if j else .9); zz=np.full(nx,z)+(.10*np.sin(a*3+t*9)+.07*np.sin(a*5-t*13))*vor*(j==7)
            else: u=1-(j-7)/(ny-7); r=(rj(top)-.05)*u; zz=np.full(nx,top)-vor*1.7*(1-u)**1.5*lv+(.10*np.sin(a*3+t*9)+.07*np.sin(a*5-t*13))*vor*u
            V_.append(np.stack([np.cos(a)*r,np.sin(a)*r,zz],1))
        V_.append(np.array([[0,0,top-vor*1.7*lv]])); s.l.data.vertices.foreach_set('co',np.concatenate(V_).astype(np.float32).ravel()); s.l.data.update(); s.w.outputs[0].default_value=-t*vel*.55; s.nz.inputs['W'].default_value=t*vel*.35; return top
    def trozos(s,t,q,fA,fB,on,top):
        for p,m_,i in s.sh:
            f=fB if m_ else fA
            def fn(k,m_=m_,i=i,f=f):
                r=random.Random(k*31+m_*1000+i*77); a0,h,rr,sz=r.uniform(0,6.28),r.random(),math.sqrt(r.uniform(.02,1)),r.uniform(.10,.20); d=f-h*.55
                if d<=0: return None
                pos_=JB+.18+(.95 if not m_ else .75)*h*(.4+.6*rr)+(.65 if m_ else 0)
                fall=cl(d/.45); bou=.5*math.exp(-3*(d-.45))*abs(math.sin((d-.45)*9)) if d>.45 else 0
                z=JT+.4+(pos_-JT-.4)*fall**2+bou*(1-h); an=a0+(1-fall)*5
                if on>0: tz=JB+.25+(max(top,JB+1)-JB-.2)*((h+.10*math.sin(t*(3+4*rr)+a0))%1); z=z+(tz-z)*on; an=a0+t*(7+6*(1-rr))*on
                ra=(rj(z)-.12)*(.35+.65*rr if on>.5 else rr*.95); 
                if on>.5 and rr<.45 and z>top-.8: z=top+.1+.5*abs(math.sin(t*6+a0))
                return (ra*math.cos(an),ra*math.sin(an),z),sz,an*1.7+t*3*on,a0+t*(5+k%4)*max(on,1-fall)
            p.pon(fn)
    def tapa(s,q,t0):
        u=(q-t0)/.8
        if u<0: ve(s.tp,False); return
        ve(s.tp,True); f=cl(u); s.tp.location=(0,0,JT+7*(1-f*f)+.10*abs(reb(u-1,4,1.6))*(u>1)); s.tp.rotation_euler=(.35*(1-f)*math.sin(u*7),.35*(1-f),0)
    def cuadro(s,t,on): s.g.location=(.035*math.sin(t*88)*on,.02*math.sin(t*71)*on,.02*abs(math.sin(t*95))*on); s.g.rotation_euler=(0,.006*math.sin(t*63)*on,0); s.cu.rotation_euler=(0,0,t*41*on); s.dd.rotation_euler=(0,.9*(2*on-1),0)
def nubecita(c,sg_):
    g=vac(); k=vac(0,0,0,g); m=mat('#ffffff',.75,em=.35); caja(0,0,0,3.1,.42,2.35,m,k,.21); caja(0,.10,0,3.24,.30,2.49,mat(INK,.6),k,.15); o=malla([(-1.25,-.235,-.9375),(1.25,-.235,-.9375),(1.25,-.235,.9375),(-1.25,-.235,.9375)],[(0,1,2,3)],imagen(f'fc/{c}.png',.35),k); uv=o.data.uv_layers.new(name='U')
    for i,u in enumerate([(0,0),(1,0),(1,1),(0,1)]): uv.data[i].uv=u
    P=[esf(sg_*.55,0,-1.62,.24,m,g,n=20),esf(sg_*.30,0,-2.10,.15,m,g,n=16)]; return g,k,P
def cartel_q():
    g=vac(); caja(0,.05,0,2.6,.16,2.0,mat(INK,.6),g,.12); caja(0,0,0,2.42,.18,1.82,BLA,g,.10); texto3('?',0,-.12,-.02,1.75,mat('#f0142c',.35,co=.4),g,.06); return g
F_=[]   # objetos por escena para ocultar
def grupo(f):
    a=set(D.objects); r=f(); return r,[o for o in D.objects if o not in a]
# ================================================================ escena 1: cocina
def cocina():
    p=Y['pared']; cl_=lin(p); w=bpy.data.materials.new('az'); 
    pa=mat(p,.35,co=.35); pb=mat('#ffffff',.35,co=.35); q=random.Random(4); juntas=mat('#f4efe6',.9); YB=6.5
    [caja(a,YB+.35,b,c,.4,d,juntas,None,0) for a,b,c,d in((-11.2,4,12,26),(11.2,4,12,26),(0,-4.5,10.4,13),(0,15.4,10.4,6))]
    for j in range(-3,14):
        for i in range(-9,10):
            x=i*1.72+(j%2)*.86; z=j*.92+.4
            if abs(x)<4.9 and 2.4<z<12.4: continue
            caja(x,YB+.10,z,1.64,.16,.84,pb if q.random()<.22 else pa,None,.05)
    # ventana
    M=mat('#ffffff',.35,co=.5); 
    for a,b,c,d in((0,2.15,10.4,.5),(0,12.3,10.4,.5)): caja(a,YB,b,c,.75,d,M,None,.08)
    for x in(-4.95,4.95): caja(x,YB,7.2,.6,.66,10.7,M,None,.08)
    caja(0,YB+.05,7.2,.30,.5,10,M,None,.05); caja(0,YB+.05,6.0,9.6,.5,.26,M,None,.05); caja(0,YB-.75,1.95,11.2,1.5,.28,M,None,.07)
    ce=mat('#54b4ff',1,em=1.0); 
    g=D.materials.new('cielo'); g.use_nodes=True; n=g.node_tree; o=next(x for x in n.nodes if x.type=='OUTPUT_MATERIAL'); e=n.nodes.new('ShaderNodeEmission'); r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*lin('#d8f3ff'),1); r.color_ramp.elements[1].color=(*lin('#3d9df0'),1); tc=n.nodes.new('ShaderNodeTexCoord'); s_=n.nodes.new('ShaderNodeSeparateXYZ'); mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=2; mr.inputs[2].default_value=20; n.links.new(tc.outputs['Object'],s_.inputs[0]); n.links.new(s_.outputs[2],mr.inputs[0]); n.links.new(mr.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],e.inputs[0]); e.inputs[1].default_value=1.05; n.links.new(e.outputs[0],o.inputs[0])
    malla([(-60,60,-20),(60,60,-20),(60,60,50),(-60,60,50)],[(0,1,2,3)],g)
    for i,(x,y,r_,c) in enumerate(((-12,46,13,'#7fc79a'),(9,50,16,'#6dbb8a'),(-2,40,10,'#5fb35c'),(16,38,11,'#57a951'))): esf(x,y,-4.5,r_,mat(c,1,em=.25,bump=.3,esc=.6),None,(1.3,.5,.75),40)
    q=random.Random(2)
    for i in range(16): x=q.uniform(-13,13); y=q.uniform(27,34); arbol(x,y,q.uniform(3,5),q.choice(['#4fa23c','#3f8f3a','#6aa83a']),None,i,-.8)
    malla([(-40,20,-.8),(40,20,-.8),(40,60,1.5),(-40,60,1.5)],[(0,1,2,3)],mat('#6cc044',.95,em=.12,bump=.6,esc=3))
    s.NU=[nube(-7+i*7.5,44,14+2.4*(i%2),2.4,None,i+3) for i in range(3)] if 0 else [nube(-7+i*7.5,44,13+2.4*(i%2),2.2,None,i+3) for i in range(3)]
    # encimera de madera
    md=D.materials.new('mad'); md.use_nodes=True; n=md.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); N=n.nodes.new; tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.16,2.2,2.2); nz=N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.6; nz.inputs['Detail'].default_value=6; nz.inputs['Distortion'].default_value=1.4; r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[0].color=(*lin('#8f5226'),1); r.color_ramp.elements[1].position=.70; r.color_ramp.elements[1].color=(*lin('#d08c4c'),1); L=n.links.new; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],nz.inputs[0]); L(nz.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.32; b.inputs['Coat Weight'].default_value=.35; bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.15; L(nz.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    for i in range(13): caja(0,5.4-i*1.72,-.2,34,1.70,.4,md,None,.03)
    # cosas de cocina
    def tarro(x,y,c,h): g=vac(x,y,0); torno([(.55,0),(.6,.06),(.6,h),(.5,h+.1)],mat('#f7f1e6',.25,co=.7),g,n=36); torno([(.62,h*.35),(.625,h*.75)],mat(c,.4,co=.4),g,n=36,tap=False); torno([(.58,h+.06),(.6,h+.22),(.2,h+.26),(.16,h+.42),(.01,h+.46)],mat('#c98a4c',.5,co=.3),g,n=30)
    tarro(-5.6,4.9,'#ff7a6b',1.7); tarro(-4.1,5.2,'#4aa8ff',1.3); tarro(5.9,5.1,'#ffc83a',1.5)
    g=vac(4.3,4.9,0); torno([(.45,0),(.62,.95),(.66,1.0),(.6,1.02)],mat('#e0764a',.7),g,n=36); copa(0,0,1.6,.95,'#3fae55',g,4,12)
    for i in range(9): a=i*.7; esf(.8*math.cos(a),.8*math.sin(a)-.2,1.5+.5*math.sin(i*2.1),.12,mat('#ffffff' if i%2 else '#ff8fb0',.6),g,n=10)
    # frutas delante, por debajo del texto
    FR=vac(0,0,0); 
    for x,y,r,c in((-3.9,-8.1,.62,'#ff8a1f'),(-3.0,-9.0,.58,'#ff9a2a'),(-4.3,-9.4,.60,'#ff8a1f')): esf(x,y,r,r,mat(c,.42,co=.4,bump=.12,esc=40),FR,n=32); esf(x+.05,y-.1,r*2-.02,.07,mat('#3f8f3a',.7),FR,n=8)
    for i,(x,y) in enumerate(((2.9,-8.0),(3.8,-8.8),(3.2,-9.6))): o=torno([(.0,0),(.28,.05),(.50,.42),(.46,.80),(.22,.98),(.0,.96)],mat('#e8253a',.3,co=.7),FR,x,y,0,n=30); torno([(.0,1.02),(.34,.96),(.40,.90),(.10,.94)],mat('#3fae3f',.7),FR,x,y,0,n=10,on=lambda a,j:.35*math.sin(a*5))
    b=vac(.1,-9.0,.36,FR); b.rotation_euler=(0,0,.35); tubo([(-1.4,.25,.25),(-.8,-.12,.02),(0,-.25,-.05),(.8,-.12,.02),(1.35,.25,.22)],.30,mat('#ffd63a',.42,co=.3),b); esf(1.48,.30,.28,.12,mat('#5b3a22',.8),b,n=10); esf(-1.5,.30,.30,.12,mat('#5b3a22',.8),b,n=10)
    s.bt=Batidora(Y['col']); s.fA=Tela(A); s.fB=Tela(B_); s.q=cartel_q(); s.nb=[nubecita(Y['Q'][0],-1),nubecita(Y['Q'][1],1)]
    s.po=[Part(70,mat(c,.5,em=.2)) for c in Y['col'][:6]]
    s.lz=[sol(.80,-.62,3.4,(1,.93,.80),.06),area(-7,-11,11,0,0,3,900,7,(1,.95,.90)),area(8,-9,6,0,0,3,420,6,(.75,.86,1)),area(0,4.5,12,0,0,4,360,6,(.80,.92,1))]
class S1: pass
s=S1()
def pinta1(q,t):
    fA=sg(q,1.35,2.35); fB=sg(q,4.35,5.35); on=sg(q,6,6.35)*(1-sg(q,22.1,22.5)*0); lv=.86*eio(sg(q,6,7.6)); s.bt.cuadro(t,on); top=s.bt.liquido(t,q,lv,1.,on); s.bt.trozos(t,q,max(0,(q-1.9)/2.2),max(0,(q-4.9)/2.0),on,top); s.bt.tapa(q,5.2)
    boca=(0,0,JT-.1)
    for tl,f,x,fa in((s.fA,fA,-2.72,0),(s.fB,fB,2.72,2)):
        ve(tl.o,f<1); 
        if f<1: k=1+.10*reb(q-(0 if x<0 else 3),3,1.) ; tl.pon(t,x,-.4+(-.6 if x<0 else -.6),8.15+.12*math.sin(t*3+fa),k,fa,f,boca,rx=.05*math.sin(t*2.4+fa)-(1 if x<0 else -1)*.04)
    u=(q-7.)/.9; ve(s.q,u>0)
    if u>0: k=back(u)*(1-.26*eio(sg(q,8.8,10))); s.q.scale=(k,)*3; s.q.location=(0,-.9,8.35-.15*eio(sg(q,8.8,10))+.08*math.sin(t*5)); s.q.rotation_euler=(.05*math.sin(t*4),.08*math.sin(t*4.3)+.16*reb(q%1,4,1.)*(q>15),.10*math.sin(t*3))
    # los dos ingredientes
    w=eio(sg(q,8.7,9.7))
    for i,c,x in((0,A,-3.75),(1,B_,3.75)):
        if w>=1: ve(BO[c.upper()],False); continue
        t0=0 if i==0 else 3; ido=q>=(1.9 if i==0 else 4.9); hb=(3<=q<4.6) if i else (0<=q<1.3); h=hop(q,t0,1.25,1)+hop(q,t0+1,.5,.6)+(hop(q,1.9 if i==0 else 4.9,.7,.7)); sq=aterriza(q,t0+1,.20)
        ex='susto' if ido and q<(3.2 if i==0 else 6.2) else 'miedo' if ido else 'ilusion' if hb else 'feliz'; sh=.05*math.sin(t*70)*(q>6); bola3(c,x+(1 if i else -1)*w*5+sh,-1.2,0,1.42,t,ex,(.7*(-1 if i else 1),.55 if q<6 else .2),h,sq,(0,(1 if i else -1)*w*3.2+.05*math.sin(t*5+i),(-.22 if i else .22)),.5+.5*math.sin(t*22) if hb else 0,i)
    for i,c,x in((0,G[0],-3.75),(1,G[1],3.75)):
        e=eo(sg(q,9.0+i*.6,10+i*.6)); 
        if e<=0: ve(BO[c.upper()],False); continue
        tb=10+3*i; hb=tb<=q<tb+2.2; cd=q>=15; b=(q-15)/1.5; pt=math.floor(max(0,b)); d=(b-pt)*1.5 if cd else 9
        h=hop(q,tb,1.3,1)+hop(q,tb+1,.45,.5)+(hop(q-15-1.5*pt,0,.55,.7) if cd and pt%2==i else 0); sq=aterriza(q,tb+1,.20)+(.10*reb(d,4,1.4) if cd else 0)
        ex='euforia' if hb else 'orgullo' if q>tb and not cd else 'nada' if 0 else ('miedo' if cd and pt>=3 else 'duda' if cd else 'listo'); bola3(c,x+(1 if i else -1)*(1-e)*5,-1.3,0,1.50,t,ex,(-.6 if i else .6,.45),h,sq,(0,(1 if i else -1)*(1-e)*3.4+.10*math.sin(t*(4.2+i)),(-.2 if i else .2)),.5+.5*math.sin(t*23) if hb else 0,i+2)
    for i,(g,k,P) in enumerate(s.nb):
        tb=10.15+3*i; u=(q-tb)/.7; ve(g,u>-.4)
        x=(-3.0 if i==0 else 3.0); g.location=(x,-1.7,5.15+.10*math.sin(t*3+i)+(.12*reb((q-15)%1.5,3,1.) if q>15 else 0)); kk=max(.001,back(u)); k.scale=(kk,)*3; k.rotation_euler=(0,.05*math.sin(t*3.3+i*2),0)
        for j,o in enumerate(P): z=[.24,.15][j]*back((q-tb+.35-.18*(1-j))/.3); o.scale=(max(z,.001),)*3
    # confeti de trozos al tragar cada bandera y explosión final
    for j,p in enumerate(s.po):
        def f(i,j=j):
            r=random.Random(i*17+j*301); t0=2.0 if j<3 else 5.0; d=T(q-t0-r.uniform(0,.5))
            if q>21.6:
                d=T(q-21.7); 
                if d<0: return None
                a=r.uniform(0,6.28); v=r.uniform(2,9); return (math.cos(a)*v*d*2,math.sin(a)*v*d*2-7*d*r.random(),JT+.5+r.uniform(8,22)*d-10*d*d),r.uniform(.12,.30),r.uniform(0,6)+t*8,t*10+i
            if d<0 or d>.9 or i>26: return None
            a=r.uniform(0,6.28); v=r.uniform(.8,3.4); return (math.cos(a)*v*d*1.3,math.sin(a)*v*d*1.3,JT+.2+r.uniform(2.5,7)*d-9*d*d),r.uniform(.07,.14)*(1-d*.7),r.uniform(0,6)+t*7,t*9+i
        p.pon(f)
    if q>21.7: s.bt.tp.location.z=JT+16*T(q-21.7)*1.; s.bt.tp.rotation_euler=(3*T(q-21.7),5*T(q-21.7),0)
def cam1(q,t):
    ta=max(0,q-15); pul=.12*reb(ta%1.5,4,1.) if q>15 else 0; d=19.5-1.0*eio(sg(q,0,6))-1.0*sg(q,15,22.5)**1.5+pul*3+(-.7*reb(q-6,2.5,1.) if q>=6 else 0)-(.6*reb(q-1.95,3,1.2) if q>1.95 else 0)-(.6*reb(q-4.95,3,1.2) if q>4.95 else 0); a=.10*math.sin(t*.8)+.05*math.sin(t*2.1); tz=2.55+.55*sg(q,15,22); sh=.05*math.sin(t*61)*(q>6)*(1+2*sg(q,15,22.4)); return (d*math.sin(a)+sh,-d*math.cos(a),5.0+.3*math.sin(t*1.1)),(0,0,tz+sh*.6),66
# ================================================================ escena 2: prado con lienzo
LW,LH,LZ=7.7,5.775,4.05
class S2: pass
z=S2()
def dib(o,k): o.scale=(k,k,k)
def prado():
    jardin(False,5,'#58b040'); q=random.Random(9)
    for i in range(3): nube(-9+i*9,40,17+3*(i%2),3.0,None,i+2)
    flores(random.Random(3),(-7.5,7.5),(-6.5,3.5),110,None,lambda x,y:abs(x)<4.4 and y>-1.6 and y<1.5)
    z.L=vac(0,0,0); M=mat('#b9743a',.5,bump=.25,esc=5,co=.3,var=.1)
    for x in(-3.2,3.2): caja(x,.55,3.4,.34,.34,7.4,M,None,.06)
    z.g=vac(0,0,LZ,z.L); z.m=vac(0,0,0,z.g); caja(0,.12,0,LW+.55,.26,LH+.55,M,z.m,.09); caja(0,-.05,0,LW+.02,.16,LH+.02,mat('#fffdf6',.6),z.m,.02)
    z.P=[]          # (obj, destino local, tamaño, t aterriza, origen, clave)
    def pan(w,h,x,zz,c,t,o,cap=0,em=.06): ob=caja(0,0,0,w,.10,h,mat(c,.42,co=.35,em=em),z.m,.015); z.P.append([ob,(x,-.15-.012*cap,zz),t,o]); return ob
    x0=-LW/2; zt=LH/2; OA=(-2.75,0,6.0); OB=(2.75,0,6.0)
    if K=='liberia':
        h=LH/11
        for i in range(11): pan(LW,h,0,zt-h*(i+.5),'#ffffff' if i%2 else '#bf0a30',23.5+.25*i,(OA[0],0,OA[2]+1.2-.2*i))
        pan(LW*.341,h*5,x0+LW*.1705,zt-h*2.5,'#00205b',27.5,(OA[0]-1,0,OA[2]+.7),1)
        z.es=estrella(1.02,'#ffffff',z.m); z.P.append([z.es,(x0+LW*.1705,-.25,zt-h*2.5),29.5,OB])
    elif K=='palau':
        z.az=D.materials.new('az'); z.az.use_nodes=True; b=next(x for x in z.az.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value=.4; b.inputs['Coat Weight'].default_value=.35; z.bz=b
        o=caja(0,0,0,LW,.10,LH,z.az,z.m,.015); z.P.append([o,(0,-.15,0),24,OB]); z.bl=[esf(0,0,0,1,mat('#ffffff',.3,co=.6,em=.2),z.m,(1,.12,1),28) for _ in range(9)]
        z.di=vac(0,0,0,z.m); d=cil(LH*.30,.12,mat('#d30f1c',.35,co=.5,em=.06),z.di,0,0,0,72); d.rotation_euler=(math.pi/2,0,0); z.P.append([z.di,(0,-.20,0),29.5,OA]); z.am=cil(LH*.301,.13,mat('#ffde00',.35,co=.5,em=.12),z.di,0,-.01,0,72); z.am.rotation_euler=(math.pi/2,0,0); z.go=esf(0,0,0,.6,mat('#fecc02',.25,co=.8,em=.15),z.m,(1,1,1.15),28)
    else:
        w=LW/3; pan(w,LH,-w,0,'#0f9a50',24.5,OA); pan(w,LH,0,0,'#ffffff',27.5,(0,0,6.5)); pan(w,LH,w,0,'#ff8833',29.5,OB)
        for i,c in enumerate(('#0f9a50','#ffffff','#ff8833')): caja((i-1)*w,.29,0,w,.08,LH,mat(c,.42,co=.35,em=.06),z.m,.015)
    z.fA=Tela(A,3.6,2.65); z.fB=Tela(B_,3.6,2.65); z.cf=[Part(56,mat(c,.5,em=.2)) for c in CB[:5]]; z.po=Polvo('#ffffff',16)
    z.lz=[sol(.78,-.55,3.6,(1,.94,.82),.05),area(-4,-14,10,0,0,4,900,9,(.92,.95,1)),area(8,-8,5,0,0,3,300,6,(1,.9,.8))]
    cielo('#2f8fea','#cdefff',1.0)
def estrella(r,c,p,g=.09):
    P=[(math.cos(math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.40),math.sin(math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.40)) for i in range(10)]; n=10; return malla([(x,-g,y) for x,y in P]+[(x,g,y) for x,y in P],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],mat(c,.35,co=.5,em=.12),p,bis=.03)
def golpes2(): return sorted({p[2] for p in z.P if not(K=='liberia' and p[2]%1 in(.25,.75))}|({27,32,34.5} if K=='palau' else {31.7} if K=='ivory' else {33.5})|{36.6})
def pinta2(q,t):
    G2=golpes2(); im=sum(reb(q-g,4,1.5)*(1.7 if g==36.6 else 1) for g in G2 if g<=q<g+2); gana=q>=36; gi=0
    if K=='ivory': gi=math.pi*eio(sg(q,33.5,35))
    z.g.location=(0,0,LZ-.05*im+.02*math.sin(t*2)); z.g.rotation_euler=(.045*im,.012*math.sin(t*1.7)+.012*im,gi); k=1+.012*im; z.g.scale=(k,1,k)
    for o,d,ta,org in z.P:
        u=(q-(ta-.75))/.75; ve(o,u>0)
        if u<=0: continue
        e=eio(cl(u)); a=math.pi*cl(u); ox,oy,oz=org; o.location=(ox+(d[0]-ox)*e,d[1]-3.0*math.sin(a)*(1-.3*e),oz+(d[2]-oz)*e+.9*math.sin(a)); kk=.42+.58*e; ap=1+.10*reb(q-ta,4,1.6)*(q>=ta); o.scale=(kk*ap,kk,kk*ap); o.rotation_euler=(1.1*math.sin(a),.55*math.sin(a),(6.283 if hash(round(ta*4))%2 else -6.283)*(1-e)*(.5 if K!='liberia' or ta>26.3 else 0))
    if K=='liberia':
        if q>=33.5: d=q-33.5; o=z.es; k=1+.55*math.exp(-2.2*d)*abs(math.cos(d*3.14))+.06*math.sin(t*9); o.scale=(k,1,k); o.rotation_euler=(0,.5*reb(d,1.5,1.),0); o.location.y=-.25-.5*math.exp(-1.5*d)
    if K=='palau':
        p=eio(sg(q,27,28.3)); c0,c1=lin('#0a67a8'),lin('#4aadd6'); z.bz.inputs['Base Color'].default_value=(*[a+(b-a)*p for a,b in zip(c0,c1)],1)
        for i,o in enumerate(z.bl):
            r=random.Random(i*7); tx,tz=r.uniform(-3.1,3.1),r.uniform(-2.2,2.2); ta=26.5+i*.09; u=(q-ta)/.6; rr=r.uniform(.5,1.15)
            if u<=0 or p>=1: ve(o,False); continue
            ve(o,True); e=eo(cl(u)); pl=cl((q-ta-.6)/1.2); o.location=(-2.75+(tx+2.75)*e,-.30-2.4*math.sin(math.pi*cl(u)),6-LZ+3*(1-e)+(tz-(6-LZ)-0)*e if 0 else 4+(tz-4)*e); s_=rr*(.45+.75*pl)*(1-p**3); y=(.45 if u<1 else .10*(1-.6*pl)); o.scale=(max(.001,s_),max(.001,y*(1-p)),max(.001,s_))
        u=(q-31.25)/.75; ve(z.go,0<u<1.02); z.go.location=(3.0-3.0*cl(u),-.9-2.0*math.sin(math.pi*cl(u)),4.2-4.2*cl(u)**2) ; f=sg(q,32,32.9); ve(z.am,f>0); kk=max(.01,back(f,1.2)); z.am.scale=(kk,kk,1.05)
        if q>33.7: e=back(sg(q,33.75,34.5),1.6); z.di.location=(-LW*(.5-.4375)*e,-.20,0); z.di.rotation_euler=(0,-.9*(1-cl(e))*0+.25*reb(q-34.5,2,1.)*(q>34.5),0)
    sal=eio(sg(q,35.1,35.9)); ent=back(sg(q,22.5,23.6),1.2); up=9*(1-ent)+0*sal; zt=LZ+LH/2+.28
    act={'liberia':[(0,23,28),(1,28.6,31)],'palau':[(1,23.2,25),(0,26,30.5),(1,31,33)],'ivory':[(0,23.6,28.4),(1,26.6,31)]}[K]; hab=lambda i:any(a==i and b<=q<c for a,b,c in act)
    for i,c,x,tl in((0,A,-2.75,z.fA),(1,B_,2.75,z.fB)):
        sx=(1 if i else -1)*sal*9; vis=sal<1; ve(tl.o,vis); 
        if not vis: ve(BO[c.upper()],False); continue
        tl.pon(t,x+sx,.4,9.35+up+.10*math.sin(t*2.6+i),1+.06*im*hab(i),i*2,rx=.05*math.sin(t*2.2+i*2),amp=.17); b=math.floor(q); h=(hop(q-b,0,.42,.8) if hab(i) else 0)+(hop(q,35,1.4,1.) if q>35 else 0)+(up); sq=.12*reb(q-b-.8,5,1.5)*hab(i) if q-b>.8 else .05*im
        ex='euforia' if hab(i) else 'susto' if (K=='liberia' and i==0 and q>33.5) or (K=='ivory' and 33.5<q) else 'feliz'; bola3(c,x+sx,-.05,zt,.82,t,ex,(-.4 if i else .4,-.6),h,max(0,sq) if h==0 else 0,(0,(1 if i else -1)*sal*4+(.10*math.sin(t*6+i) if hab(i) else 0),(-.15 if i else .15)),.5+.5*math.sin(t*20) if hab(i) else 0,i)
    if K=='ivory' and q>30.6:
        u=sg(q,30.7,31.7); fl=sg(q,33.5,34.6); h=9*(1-u*u)+hop(q,31.7,.5,.7); an=gi; rx=1.6*math.sin(an); fuera=eio(fl); x=0+rx*.3+7*max(0,fl-.25)**1.3*2.2; bola3('ie',x,-.1-1.6*math.sin(math.pi*fl),zt+5.0*math.sin(math.pi*fl)*(fl>0)-9*max(0,fl-.5)**2*3,1.15,t,'euforia' if q<33.5 else 'susto',(0,-.5),h if fl<=0 else 0,aterriza(q,31.7,.22),(0,fl*9,.1),.6*(.5+.5*math.sin(t*21)) if q<33.4 else .6); ve(BO['IE'],fl<1)
    elif K=='ivory': ve(BO['IE'],False)
    if q>=35.6:
        u=sg(q,35.75,36.6); h=11*(1-u*u)+hop(q,37.2,1.3,.9); sq=aterriza(q,36.6,.34)+aterriza(q,38.1,.2); bola3(R_,0,-.25,zt,1.85,t,'euforia' if q>36.6 else 'ilusion',(0,-.1),h,sq,(0,.10*math.sin(t*7) if u>=1 else (1-u)*3,0),.6+.4*math.sin(t*19),0)
    else: ve(BO[R_.upper()],False)
    z.po.pon(0,-9,0) if 0 else [ve(o,False) for o,_,_ in z.po.o]
    for j,p in enumerate(z.cf):
        def f(i,j=j):
            r=random.Random(i*13+j*71); d=T(q-36.6)
            if d<0:
                for g in G2:
                    e=T(q-g)
                    if 0<=e<.55 and i<9: a=r.uniform(0,6.28); v=r.uniform(2,5.5); return (math.cos(a)*(3+v*e),-.6-1.5*e,LZ+math.sin(a)*(2.3+v*e)-3*e*e),r.uniform(.06,.12)*(1-e*1.6),t*7+i,t*9
                return None
            sg_=1 if i%2 else -1; a=r.uniform(.15,1.2); v=r.uniform(9,22); k=1-math.exp(-2.4*d); return (sg_*(5.2-math.cos(a)*v*k*.42)+.3*math.sin(t*4+i),-1.6+r.uniform(-1.5,1),1.5+math.sin(a)*v*k*.62-3.0*d*d),r.uniform(.12,.20),r.uniform(0,6)+t*6,t*8+i
        p.pon(f)
def cam2(q,t):
    im=sum(reb(q-g,4,1.2)*(1.6 if g==36.6 else 1) for g in golpes2() if g<=q<g+2); d=17.0-.9*sg(q,22.5,35)-.5*eio(sg(q,36,38.5))-.55*im+3.5*(1-eo(sg(q,22.5,23.5))); a=.16*math.sin((q-22.5)*.42)+.05*math.sin(t*1.9)
    if K=='ivory': a+=.35*math.sin(math.pi*sg(q,33.4,35.4))
    return (d*math.sin(a),-d*math.cos(a),4.4+.5*math.sin(t*.9)),(0,0,4.95+.55*eio(sg(q,35.6,36.6))),62
# ================================================================ escena 3 + final
class S3: pass
w3=S3()
def palmera(x,y,h,sd=1,inc=.3):
    g=vac(x,y,0); P=[(inc*h*.35*(i/8)**2,0,h*i/8) for i in range(9)]; tubo(P,.17,mat('#9a6a3c',.85,bump=.7,esc=7,var=.2),g); c=vac(P[-1][0],0,h,g); r=random.Random(sd); m=mat('#35a84e',.6,co=.2,var=.18,esc=2); m2=mat('#2b8f44',.6,co=.2,var=.18,esc=2)
    for i in range(9):
        a=i*.698+r.uniform(-.2,.2); L_=r.uniform(2.1,2.8); v=[];f=[]
        for j in range(9):
            u=j/8; rr=L_*u; zz=.75*math.sin(u*2.2)-1.35*u*u; w=.34*math.sin(math.pi*min(1,u*.9+.10))+.02; v+=[(rr,-w,zz-.12),(rr,0,zz),(rr,w,zz-.12)]
            if j: k=j*3; f+=[(k-3,k-2,k+1,k),(k-2,k-1,k+2,k+1)]
        o=malla(v,f,m if i%2 else m2,c,True); o.rotation_euler=(0,0,a)
    for i in range(3): esf(.22*math.cos(i*2.1),.22*math.sin(i*2.1),-.2,.2,mat('#6b4526',.7),c,n=14)
    return g,c
def playa(noche=False):
    ter(lambda x,y:-.02+.05*rui(x,y,.9,1)-(.9*ss((y-4)/9)),'#f5cf86' if not noche else '#d9b98a',x=(-22,22),y=(-15,16),n=(110,90),bump=.5,esc=14,var=.10); agua('#1bb5c9' if not noche else '#1a4fa8',-.55,(5,120),.10,.45,1.1); caja(0,6.2,-.50,60,.8,.06,mat('#ffffff',.7,em=.2),None,.02)
    q=random.Random(6)
    for i in range(14): x=q.uniform(-6,6); y=q.uniform(-7,-2.8); (esf(x,y,.04,q.uniform(.10,.2),mat(q.choice(['#ffd1dc','#fff4dc','#ffb27a']),.5,co=.3),None,(1,.8,.5),14))
def globoluna():
    g=vac(); m=mat('#ffe56a',.8,em=1.5,bump=.4,esc=1.4,var=.08); esf(0,0,0,2.9,m,g,n=56); q=random.Random(3)
    for i in range(11): a,b=q.uniform(-1.1,1.1),q.uniform(-1.1,1.1); r=q.uniform(.22,.6); d=Vector((math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b),math.sin(b))); o=torno([(r,.0),(r*.92,.05),(r*.8,.0),(.01,-.02)],mat('#e2b93a',.85,em=1.0),g,*(d*2.88),n=24); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    return g
def fin3():
    """el gran bote que cae y se lleva a todos"""
    w3.bt=Batidora(Y['col'],180); w3.gr=[Part(80,mat(c,.5,em=.2)) for c in Y['col'][:5]]
def escena3():
    global VAR
    if K=='liberia':
        cielo('#2391ee','#cdf3ff',1.0); w3.lz=[sol(.75,-.6,3.8,(1,.93,.80),.05),area(-3,-13,9,0,0,3,800,8,(1,.96,.92)),area(8,-6,5,0,0,2,260,6,(.8,.9,1))]; playa(); w3.pal=[palmera(-4.7,2.2,6.6,1,.5),palmera(5.3,3.0,7.4,2,-.5),palmera(-6.9,5.2,7.8,3,.4)]; w3.nu=[nube(-9+i*8,60,13+3*(i%2),3.2,None,i) for i in range(4)]
        g=vac(); M=mat('#9a5a2c',.6,bump=.3,esc=4,co=.2); hv=[];hf=[]; n=15
        for i in range(n):
            u=i/(n-1); x=-3.2+6.4*u; wd=1.05*math.sin(math.pi*(u*.86+.10))**.6; zt_=.9+.9*(2*u-1)**2; 
            for a in(-1,-.75,0,.75,1): hv.append((x,a*wd,zt_-1.6*(1-abs(a)**2.2)))
            if i: hf+=[((i-1)*5+j,(i-1)*5+j+1,i*5+j+1,i*5+j) for j in range(4)]
        malla(hv,hf,M,g,True,sub=1); caja(0,0,.75,5.4,1.6,.12,mat('#c98a4c',.6),g,.02); ma=mat('#6b4526',.7)
        for x,h in((-1.5,4.6),(.6,5.6),(2.3,4.0)):
            tubo([(x,0,.6),(x,0,h)],.10,ma,g)
            for zz,wd,al in((h*.40,1.15,1.35),(h*.72,.85,1.05)): 
                v=[(x+.55*math.sin(math.pi*j/6)*.9+.05,-wd*1.5+3*wd*i/8,zz-al/2+al*j/6) for j in range(7) for i in range(9)]; o=malla(v,[(j*9+i,j*9+i+1,(j+1)*9+i+1,(j+1)*9+i) for j in range(6) for i in range(8)],mat('#fff8ea',.8),g,True); o.rotation_euler=(0,0,.75)
        w3.ba=g; c=vac(); caja(-1.9,.3,2.4,.22,.22,4.8,M,c,.03); caja(1.9,.3,2.4,.22,.22,4.8,M,c,.03); caja(0,.12,5.0,6.3,.26,1.85,M,c,.10); caja(0,.02,5.0,5.95,.2,1.5,mat('#ffe2a0',.5,co=.3),c,.06); w3.m1=texto3('MONRO',-1.02,-.12,5.0,1.32,mat('#d3203a',.4,co=.4,em=.1),c,.05); w3.m2=texto3('VIA',2.02,-.12,5.0,1.32,mat('#1b1822',.4,co=.4),c,.05); w3.ca=c
        w3.ch=chistera(BO['US'])
    elif K=='palau':
        cielo('#07104a','#22409c',.8); w3.lz=[sol(.9,.5,1.1,(.62,.74,1),.1),area(-4,-12,8,0,0,2,620,7,(1,.86,.66)),area(0,18,9,0,0,1,1500,6,(1,.90,.55)),area(7,-6,4,0,0,2,200,5,(.6,.75,1))]; playa(True); w3.pal=[palmera(-5.2,2.4,6.8,1,.4),palmera(5.8,3.2,7.2,2,-.5)]
        for x,y,r in((-9,26,3.2),(-3.8,34,2.2),(9,28,3.8),(13,38,4.4)): torno([(r*.75,-1),(r*.55,.1),(r*.8,.9),(r,1.5)],mat('#b9a98a',.95,bump=1,esc=1.5),None,x,y,-.4,n=30); copa(x,y,1.6+r*.25,r*1.12,'#2f8f4a',None,int(r*9),14)
        w3.lu=globoluna(); w3.st=[esf(random.Random(i).uniform(-32,32),75,random.Random(i+99).uniform(8,46),random.Random(i+7).uniform(.10,.26),mat('#fff6d0',.5,em=5),None,n=8) for i in range(110)]
        c=vac(); M=mat('#9a5a2c',.6,bump=.3,esc=4,co=.2); caja(0,.3,1.0,.20,.20,2.0,M,c,.03); caja(0,.12,2.55,3.1,.26,1.7,M,c,.10); caja(0,.02,2.55,2.8,.2,1.4,mat('#ffffff',.5,co=.3),c,.06); w3.an=[texto3(str(1914+i),0,-.12,2.55,1.15,mat('#d3203a',.4,co=.4,em=.1),c,.05) for i in range(31)]; w3.ca=c; w3.est=Part(60,mat('#ffe98a',.5,em=4),'o')
    else:
        cielo('#101a5c','#4055c8',.9); w3.lz=[sol(.7,-.5,2.4,(1,.96,.9),.05),area(-5,-12,10,0,0,2,900,7,(1,.96,.90)),area(6,8,12,0,2,1,700,6,(.7,.8,1))]; ro=mat('#d9482e',.8,bump=.4,esc=30,var=.06); caja(0,10,-.1,60,60,.2,ro,None,0)
        for i in range(-7,8): caja(i*2.3,4,.012,.10,40,.02,mat('#ffffff',.7),None,0)
        caja(0,9.6,.55,40,.3,1.1,mat('#ffffff',.5,co=.3),None,.04); caja(0,9.4,.6,40,.1,.5,mat('#2440b0',.5,co=.3,em=.1),None,.02); w3.gr_=[]; q=random.Random(3); cs=[mat(c,.6,em=.05) for c in('#ff6b6b','#ffd23f','#4ecdc4','#ff9f43','#a78bfa','#f0f0f5','#3fae55')]
        for j in range(9):
            caja(0,11+j*1.15,.7+j*.72,44,1.2,.75,mat('#2b3a8c' if j%2 else '#33449c',.8),None,.02)
            for i in range(27): x=-13+i*1.0+(j%2)*.5; o=esf(x,11+j*1.15,1.55+j*.72,.40,q.choice(cs),None,n=16); w3.gr_.append((o,o.location.z,q.uniform(0,6.28),q.uniform(.6,1.4))); [esf(k*.36,-.92,.18,.17,mat('#ffffff',.4),o,(1,.4,1.15),8) for k in(-1,1)]; [esf(k*.36,-.99,.18,.09,mat('#15101c',.4),o,(1,.4,1.15),8) for k in(-1,1)]
        for x in(-8.5,0,8.5):
            caja(x,22,15,3.4,.4,1.9,mat('#2a2f52',.5),None,.1); [esf(x+(a-1.5)*.8,21.7,14.6+b*.8,.30,mat('#fffbe0',.4,em=9),None,n=12) for a in range(4) for b in range(2)]; caja(x,22.3,7,.3,.3,15,mat('#2a2f52',.5),None,.05)
        w3.te=Tela('ie',5.2,3.7); w3.tc=Tela('ci',5.2,3.7); w3.me=medalla(BO['CI']); w3.fz=Part(40,mat('#ffffff',.5,em=9),'o')
    w3.cf=[Part(80,mat(c,.5,em=.2)) for c in(CB[:5] if K!='ivory' else ['#ff8200','#ffffff','#009a44','#ffd23f','#ff8200'])]; fin3()
def pinta3(q,t):
    v=q-38.5; b=math.floor(q); fb=q-b; I=[(A if K!='liberia' else 'us'),R_]; CAE=48.; dn=sg(q,46.9,47.0)
    bt=w3.bt; ve(bt.g,q>47.1)
    atr=q>=CAE; spin=eio(sg(q,48.5,50))
    if K=='liberia': iz,de='us',None
    LR={'liberia':('us','us'),'palau':('jp','jp'),'ivory':('ie','ie')}[K]
    gir=lambda c,x,y,zz,r,i:None
    def baile(i,x):    # cada uno con su paso, siempre al pulso
        m=(b+i)%4
        if i==0: return dict(h=hop(fb,0,.75,.86),rot=(0,.16*(1 if b%2 else -1)*math.sin(math.pi*fb),0),dx=.35*(1 if b%2 else -1)*ss(fb)-.17*(1 if b%2 else -1),sq=.16*reb(fb-.86,6,1.5) if fb>.86 else 0)
        if i==1: return dict(h=hop(fb*2%1,0,.32,.9),rot=(0,.22*math.sin(math.pi*2*q/2),.30*math.sin(math.pi*q)),dx=.25*math.sin(math.pi*q),sq=.10*math.cos(2*math.pi*fb))
        return dict(h=hop(fb,.0,1.1,.9) if b%2 else 0,rot=(0,(6.283*ss(fb/.9) if b%4==3 else -.12*math.sin(math.pi*q)),0),dx=0,sq=.14*math.cos(2*math.pi*fb) if not b%2 else 0)
    # quién está y desde cuándo: (país, x, y, radio, entra)
    if K=='liberia': EL=[('lr',0,-.6,1.65,37.9),('us',-3.0 if q<42 else 3.0,-.4,1.28,40.0)]
    elif K=='palau': EL=[('pw',0,-.6,1.65,37.9),('jp',3.0,-.4,1.3,42.0)]
    else: EL=[('ci',0,-.6,1.65,37.9),('ie',3.0,-.4,1.3,42.0)]
    for i,(c,x,y,r,t0) in enumerate(EL):
        if q<t0-.8: ve(BO[c.upper()],False); continue
        u=sg(q,t0-.8,t0); h=8*(1-u*u) if u<1 else 0; d=baile(i,x) if (q>45.2 or (q>t0+1.4 and int(q)%2==i)) and u>=1 else dict(h=0,rot=(0,.06*math.sin(t*4+i),0),dx=0,sq=0); sq=aterriza(q,t0,.28)+d['sq']; ex='euforia'; mi=(0,.1); hb=0; rz=(-.18 if x>0 else .18 if x<0 else 0)
        if K=='liberia':
            if c=='us':
                ex='orgullo' if q>42 else 'feliz'; mi=(.5*(-1 if x>0 else 1),.2)
                if 41.2<q<42.3: # cruza saltando por delante con chistera
                    p=sg(q,41.2,42.2); x=-3.0+6.0*p; h=3.6*math.sin(math.pi*p); d=dict(h=0,rot=(0,6.283*p,0),dx=0,sq=0); y=-1.6; sq=aterriza(q,42.2,.25)
            else: ex='ilusion' if q<40 else 'euforia' if int(q/2)%2 else 'feliz'; mi=(-.7 if q<41.6 else .7,.1); hb=.5
        elif K=='palau':
            if c=='pw': ex='sorpresa' if 38.9<q<41 else 'ternura' if q<42 else 'euforia'; mi=(0,.9) if q<42 else (.7,.1)
            else: ex='feliz' if int(q)%2 else 'orgullo'; mi=(-.6,.2)
        else:
            if c=='ci': ex='pena' if 39.5<q<42.3 else 'sorpresa' if 42.3<=q<44 else 'euforia'; mi=(0,.2) if q<41 else (.5,.7); hb=.4
            else: ex='euforia'; mi=(-.5,.3)
        if q>47: ex='sorpresa' if q<48 else 'mareo' if q>48.6 else 'susto'; mi=(0,.95) if q<48.2 else (0,0); d=dict(h=0,rot=(0,0,0),dx=0,sq=.10*(q<48))
        X,Y_,Z_=x+d['dx'],y,0; rot=(d['rot'][0],d['rot'][1],d['rot'][2]+rz)
        if q>47.4: # se agrupan y se dejan batir
            p=eio(sg(q,47.4,48)); n=len(EL); a=i*2*math.pi/n+.6+spin*22; ra=.95+.35*spin; X=X+(ra*math.cos(a)-X)*p; Y_=Y_+(ra*math.sin(a)-Y_)*p; r=r+(.92-r)*p; Z_=2.62*p+(1.2+.9*math.sin(a*.7+i))*spin; h=0; rot=(spin*9*(1 if i else -1),spin*14,spin*8)
            if p<1: h=2.5*math.sin(math.pi*p)
        bola3(c,X,Y_,Z_,r,t,ex,mi,h+(d['h'] if u>=1 and q<47 else 0),max(-.1,sq) if h==0 else 0,rot,hb*(.5+.5*math.sin(t*21)) if q<47 else 0,i)
    if K=='liberia':
        ve2(w3.ch,q>41.7 and q>=39.2); e=eo(sg(q,38.5,41.6)); w3.ba.location=(-9+6.6*e,11,-.35+.14*math.sin(t*2.3)); w3.ba.rotation_euler=(.03*math.sin(t*2),.05*math.sin(t*2.1),-.12); u=sg(q,41.2,42); ve(w3.ca,u>0 and q<47.6); w3.ca.location=(0,1.7,10*(1-u*u)); im=reb(q-42,3,1.3) if q>42 else 0; w3.ca.rotation_euler=(.10*im,.04*im+.025*math.sin(t*3),0); k=1+.10*max(0,reb((q-44)%2,3,1.)) if q>44 else 1; w3.m1.scale=(k,k,k)
        for i,(g,c) in enumerate(w3.pal): c.rotation_euler=(.10*math.sin(t*1.8+i),.08*math.sin(t*2.3+i*2),.05*math.sin(t+i))
    elif K=='palau':
        e=back(sg(q,38.5,40.6),1.3); w3.lu.location=(0,30,2+9.3*e); w3.lu.rotation_euler=(0,.05*math.sin(t),.25*math.sin(t*.7)); k=1.45*(1+.05*reb(fb,4,1.)); w3.lu.scale=(k,k,k); u=sg(q,41.4,42.2); ve(w3.ca,u>0 and q<47.6); w3.ca.location=(-3.15,-.1,9*(1-u*u)); im=reb(q-42.2,3,1.3) if q>42.2 else 0; w3.ca.rotation_euler=(.10*im,.05*im+.04*math.sin(t*3),.16); n=round(30*eio(sg(q,42.6,46))); [ve(o,i==n and u>0 and q<47.6) for i,o in enumerate(w3.an)]; w3.an[n].scale=(1+.12*reb((q*4)%1,4,1.)*(42.6<q<46),)*3
        for i,(g,c) in enumerate(w3.pal): c.rotation_euler=(.10*math.sin(t*1.8+i),.08*math.sin(t*2.3+i*2),0)
        def es_(i): r=random.Random(i); u=((q*.22+r.random())%1); return (r.uniform(-9,9),r.uniform(6,18),r.uniform(0,.2)+0*u),.05+.09*abs(math.sin(t*4+i)),0,.5
        w3.est.pon(es_)
    else:
        for o,z0,f,v_ in w3.gr_: o.location.z=z0+.45*abs(math.sin(math.pi*(q*.5*(2 if q>45 else 1)+f/6.28)))*v_*(1.4 if q>45 else .7)
        fl=eio(sg(q,43.7,45)); ca=math.cos(fl*math.pi); u=back(sg(q,42.2,43.1),1.2); xx=3.3-3.3*u; zz=3.0+4.6*u; ve(w3.te.o,q>42.2 and ca>=0 and q<47.8); ve(w3.tc.o,q>42.2 and ca<0 and q<47.8)
        for tl in(w3.te,w3.tc): tl.pon(t,xx,.6,zz+.15*math.sin(t*3)+.35*max(0,reb(fb,4,1.))*(q>45),max(.05,.35+.75*u),0,rz=math.pi*fl if ca>=0 else math.pi*fl-math.pi,amp=.24)
        def fz(i): r=random.Random(i+int(q*3)*41); return (r.uniform(-11,11),10.5+r.uniform(0,9),r.uniform(2,8)),r.uniform(.08,.30)*(r.random()<.35),0,1.4
        w3.fz.pon(fz)
    f0={'liberia':45,'palau':46,'ivory':45}[K]
    for j,p in enumerate(w3.cf):
        def f(i,j=j):
            r=random.Random(i*13+j*71); d=T(q-f0)
            if d<0:
                d=T(v)+.9; 
                if K!='ivory' or i>30: return None
                return (r.uniform(-8,8)+.3*math.sin(t*2+i),r.uniform(-2,8),12-((d+r.uniform(0,6))*2.2)%12),.09,t*4+i,t*5
            sg_=1 if i%2 else -1; a=r.uniform(.3,1.35); v_=r.uniform(8,21); k=1-math.exp(-2.2*d); return (sg_*(5.4-math.cos(a)*v_*k*.36)+.3*math.sin(t*4+i),-1.2+r.uniform(-1.5,2),.8+math.sin(a)*v_*k*.60-2.4*d*d),r.uniform(.12,.20),r.uniform(0,6)+t*6,t*8+i
        p.pon(f)
    if q>47.1:
        u=sg(q,47.1,48); bt.cuadro(t,spin>0); bt.g.location=(bt.g.location.x,bt.g.location.y,16*(1-u*u)*0+ (13*(1-u*u))); bt.g.location.z+=.10*abs(reb(q-48,3,1.3)) if q>48 else 0; bt.tapa(q,47.75); bt.liquido(t,q,.72*eio(sg(q,48.6,49.9)),1.3,sg(q,48.6,49)); bt.trozos(t,q,max(0,(q-48.1)/1.0),max(0,(q-48.2)/1.0),sg(q,48.5,48.9),JB+2.8*sg(q,48.6,49.9)+.3)
    for j,p in enumerate(w3.gr):
        def f(i,j=j):
            r=random.Random(i*11+j*53); d=T(q-48)
            if d<0 or d>.8 or i>40: return None
            a=r.uniform(0,6.28); v_=r.uniform(4,10); return (math.cos(a)*(2+v_*d),math.sin(a)*(2+v_*d),.2+r.uniform(1,5)*d-7*d*d),r.uniform(.10,.22)*(1-d),r.uniform(0,6)+t*7,t*9
        p.pon(f)
def cam3(q,t):
    v=q-38.5; fb=q%1; pu=.30*max(0,reb(fb,5,1.))*(q>45.2); d=18.2-1.4*eo(sg(q,38.5,40))-pu+1.8*eio(sg(q,47,47.9)); a=.20*math.sin(v*.52)*(1-sg(q,47,48))+.04*math.sin(t*2.3); zt=2.65+(.5 if K=='palau' else .9 if K=='ivory' and q>42 else 0)*ss((q-42)/1.) ; zt=zt+(3.2-zt)*sg(q,47,47.9); im=reb(q-48,3,1.6) if q>48 else 0
    for g in(38.5,40,42): im+=.35*reb(q-g,4,1.4) if q>=g else 0
    p=eio(sg(q,48.7,50)); d=d-7.5*p; return (d*math.sin(a+p*.5),-d*math.cos(a+p*.5),3.4+.3*math.sin(t)+5.2*p),(0,0,zt+.22*im+.9*p),62
# ================================================================ montaje
if 1 in USA: cielo('#9fd4ff','#fff1dc',.75); cocina()
if 2 in USA: prado()
if 3 in USA: escena3()
if len(USA)>1: raise SystemExit('un trozo no puede mezclar escenas')
prep(W,H,SP); cd.sensor_fit='HORIZONTAL'; S.cycles.max_bounces=3; S.cycles.diffuse_bounces=1; S.cycles.glossy_bounces=1; S.cycles.transmission_bounces=1; S.cycles.transparent_max_bounces=8; out=sys.argv[2]; os.makedirs(out,exist_ok=True); PI_={1:(pinta1,cam1),2:(pinta2,cam2),3:(pinta3,cam3)}
for t in fr:
    z0=time.time(); q=t/BE; a,b=PI_[ESC(q)]; POS.clear(); a(q,t)
    for c in QU:
        if c not in POS: ve(BO[c.upper()],False)
    p,o,l=b(q,t); p,o=Vector(p),Vector(o); CAM.location=p; CAM.rotation_euler=(o-p).to_track_quat('-Z','Y').to_euler(); cd.lens=l; C.view_layer.update(); S.render.filepath=os.path.abspath(f'{out}/{K}_{round(t*30):05d}.jpg'); bpy.ops.render.render(write_still=True); print('CUADRO',round(q,2),round(time.time()-z0,1),flush=True)
