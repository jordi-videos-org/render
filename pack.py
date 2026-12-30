import sys,os
os.environ['OMP_NUM_THREADS']='1'
from geo import *
import cv2
from scipy.fft import rfft2,irfft2,next_fast_len
cv2.setNumThreads(1)
AST=dict(moon=37.93,pluto=17.65,mercury=74.8,mars=144.37,venus=460.2,ceres=2.77)
RHO=1.9
D=[x for x in json.load(open('countries.json')) if x.get('unMember') or x['cca2'] in('VA','PS')]
AR={x['cca2']:x['area'] for x in D}; NOM={x['cca2']:x['name']['common'] for x in D}
def piezas():
    f='piezas.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    O={}
    for k in AR:
        if k not in P:print('falta',k);continue
        try:g,c=equi(k)
        except Exception as e:print('x',k,e);continue
        O[k]=(g,c,1.)
    q=[z for z in polis(P['US']['g']) if z.centroid.y>50 and z.centroid.x<-128 and z.centroid.x>-170];u=unary_union(q);c=polis(u)[0].centroid;O['US2']=(transform(laea(c.x,c.y),u).buffer(0),(c.x,c.y),1.)
    u=P['GL']['g'];c=polis(u)[0].centroid;O['GL']=(transform(laea(c.x,c.y),u).buffer(0),(c.x,c.y),1.)
    AR2=dict(AR);AR2['US']=AR['US']-1723337;AR2['US2']=1723337;AR2['GL']=2166086
    R={}
    for k,(g,c,_) in O.items():
        e=math.sqrt(AR2[k]/g.area);
        if abs(e-1)>.04:print(k,'escala',round(e,3),round(g.area),AR2[k])
        g=af.scale(g,e,e,origin=(0,0));b=g.bounds;ox,oy=(b[0]+b[2])/2,(b[1]+b[3])/2;R[k]=dict(g=af.translate(g,-ox,-oy),c=c,e=e,o=(ox,oy),a=AR2[k])
    pickle.dump(R,open(f,'wb'));return R
def ras(g,res,ang):
    b=af.rotate(g,ang,origin=(0,0)).bounds;w=int(math.ceil((b[2]-b[0])/res))+2;h=int(math.ceil((b[3]-b[1])/res))+2;m=np.zeros((h,w),np.uint8);a=math.radians(ang);C,S=math.cos(a),math.sin(a)
    for q in polis(g):
        L=[]
        for r in[q.exterior,*q.interiors]:
            z=np.array(r.coords)[:,:2];x=z[:,0]*C-z[:,1]*S;y=z[:,0]*S+z[:,1]*C;L.append(np.round(np.stack([(x-b[0])/res+.5,(b[3]-y)/res+.5],1)*16).astype(np.int32))
        cv2.fillPoly(m,L[:1],1,shift=4)
        if len(L)>1:cv2.fillPoly(m,L[1:],0,shift=4)
    # origen de la pieza dentro de la máscara (en celdas)
    return m,(-b[0]/res+.5,b[3]/res+.5)
class Caja:
    def __init__(s,ast,res,seed=0):
        A=AST[ast]*1e6;s.w,s.h=math.sqrt(A*RHO),math.sqrt(A/RHO);s.res=res;s.nw,s.nh=int(s.w/res),int(s.h/res);s.occ=np.zeros((s.nh,s.nw),np.float32);s.A=A;s.pos={};s.rng=np.random.default_rng(seed)
        s.fs=(next_fast_len(s.nh+2),next_fast_len(s.nw+2));s.R={}
    def mete(s,k,Z,ang=None,tol=0.,modo='contacto'):
        """coloca k donde toque más (bordes y vecinos). devuelve False si no cabe"""
        fs=(next_fast_len(s.nh+s.nh//2),next_fast_len(s.nw+s.nw//2)) if False else (next_fast_len(s.nh),next_fast_len(s.nw))
        O=np.ones((s.nh+0,s.nw+0),np.float32)*0+s.occ
        bd=np.pad(s.occ,3,constant_values=1);db=cv2.dilate(bd,np.ones((5,5),np.uint8))[3:-3,3:-3]-s.occ
        F1=rfft2(O,fs);F2=rfft2(db,fs);best=None;g=Z[k]['g'];a=Z[k]['a']
        an=ang or (range(0,360,10) if a>2e5 else range(0,360,30) if a>4*s.res**2 else [0])
        for q in an:
            if (k,q) not in s.R:s.R[k,q]=ras(g,s.res,q)
            m,o=s.R[k,q];h,w=m.shape
            if h>s.nh or w>s.nw:continue
            m=m.astype(np.float32);M=np.conj(rfft2(m,fs));I=irfft2(F1*M,fs)[:s.nh-h+1,:s.nw-w+1];n=m.sum()
            ok=I<=.5+tol*n
            if not ok.any():continue
            edge=m-cv2.erode(np.pad(m,1),np.ones((3,3),np.uint8))[1:-1,1:-1]
            T=irfft2(F2*np.conj(rfft2(edge,fs)),fs)[:s.nh-h+1,:s.nw-w+1]/max(1,edge.sum())
            T=np.where(ok,T+s.rng.random(T.shape)*.02,-9);i=np.unravel_index(T.argmax(),T.shape);v=T[i]
            if best is None or v>best[0]:best=(v,q,i,o,m)
        if best is None:return False
        v,q,(y,x),o,m=best;h,w=m.shape;s.occ[y:y+h,x:x+w]=np.maximum(s.occ[y:y+h,x:x+w],m);s.pos[k]=(q,(x+o[0])*s.res-s.w/2,s.h/2-(y+o[1])*s.res);return True
def llena(ast,L,Z,res,seed=0,**k):
    c=Caja(ast,res,seed);no=[]
    for q in L:
        if not c.mete(q,Z,**k):no.append(q)
    return c,no
def pinta(c,Z,f,w=900):
    e=w/c.w;im=np.full((int(c.h*e),w,3),40,np.uint8);r=np.random.default_rng(1)
    for k,(q,x,y) in c.pos.items():
        g=af.translate(af.rotate(Z[k]['g'],q,origin=(0,0)),x,y);co=tuple(int(v) for v in r.integers(80,255,3))
        for p in polis(g):cv2.fillPoly(im,[np.round(np.stack([(np.array(p.exterior.coords)[:,0]+c.w/2)*e,(c.h/2-np.array(p.exterior.coords)[:,1])*e],1)).astype(np.int32)],co)
    cv2.imwrite(f,im)
def orden(Z,ks=None):return sorted(ks or Z,key=lambda k:-Z[k]['a'])
