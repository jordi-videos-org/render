import sys,importlib,glob
from mot import *
import e1,e5
E=dict(e1.E);K=list(e1.KA)
for m in('e2','e3','e4'):
    if os.path.exists(R0+f'/{m}.py'):q=importlib.import_module(m);E.update(q.E);K+=q.KA
K.sort(key=lambda k:k[0])
import e4
SC=[]
for l in TL['L']:
    if l['sc'] not in[x[0] for x in SC]:SC.append((l['sc'],l['a']))
# el cambio de escena ocurre a mitad del vuelo
CO=[(k,0 if i==0 else t-.55) for i,(k,t) in enumerate(SC)]
def cam(t):
    k=camara(K,t);w=k[2];return [k[0]+w*.004*math.sin(t*.7),inv(Y(k[1])+w*.004*math.cos(t*.6)),w*(1+.006*math.sin(t*.45)),k[3]+.6*math.sin(t*.5),k[4]+.5*math.sin(t*.4)]
M=None
FU=dict(a='CZ SK',b='CZ SK',c='EG SY',d='NO SE',e='MY SG',f='CO VE EC PA',g='GT HN SV NI CR',h='DE',i='AT HU CZ SK SI HR BA',j='IN PK BD',k='SI HR BA RS ME MK XK',l='SD SS IN PK BD KP KR',m='EE LV LT BY MD GE AM AZ TM UZ TJ KG KZ RU UA',n='')
FU={k:set(x.split()) for k,x in FU.items()}
def fuera(k,t):
    """de estos se encarga la escena; en los planos del mundo entero se pinta todo"""
    if k=='a' and t>=T0['a7']+.8:return ()
    if k=='l':return {'SD','SS','IN','PK','BD','KP','KR'} if t<T0['l2'] else ({'IN','PK','BD'} if t<e4.TK-.2 else {'KP','KR'} if t<T0['l3']+.1 else {'SD','SS'})
    if k=='m' and t<T0['m1']+2.4:return ()
    return FU[k]
def cuadro(i,a,S_):
    global M
    if M is None:M=Mapa2(W,H,G);MM[0]=M
    c=S_.getCanvas();t=i/FPS;import mot;mot.CLK=t;c.resetMatrix();k=[x for x,t0 in CO if t>=t0-1e-6][-1];c.save()
    if (k,'propio') in E and E[k,'propio'](t):E[k](c,None,t)
    else:
        q=cam(t);v=Vista(W,H,*q);M.fondo(c,v,fuera(k,t),t)
        if k in E:E[k](c,v,t)
        if k in e5.E:e5.E[k](c,v,t)
    c.restore();vineta(c,W,H,.22)
    if hasattr(S_,'flushAndSubmit'):S_.flushAndSubmit()
    o=a
    if 0<t<DUR-.1:
        p,q=cam(t-.012),cam(t+.012);d=[(q[0]-p[0])/q[2]*W*.9,(Y(q[1])-Y(p[1]))/q[2]*W*.9]
        if math.hypot(*d)>26:o=barrido(a.copy(),*[max(-160,min(160,x)) for x in d])
    if t>DUR-.35:o=(o.astype(np.float32)*max(0,(DUR-t)/.35)).astype(np.uint8)
    return o
def render(f0,f1,out):
    a,S_=lienzo(W,H)
    with Video(out,W,H,FPS,24.8,'slow') as V:
        for i in range(f0,f1):V.pon(cuadro(i,a,S_))
def foto(ts,out,cols=5,esc=.33):
    a,S_=lienzo(W,H);L=[]
    for t in ts:
        q=cv2.resize(cuadro(round(t*FPS),a,S_)[...,:3],None,fx=esc,fy=esc,interpolation=cv2.INTER_AREA).copy();cv2.putText(q,f'{t:.1f}',(4,int(H*esc)-6),0,.5,(0,255,255),1);L.append(q)
    while len(L)%cols:L.append(L[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(L[i:i+cols]) for i in range(0,len(L),cols)]),[1,86])
if __name__=='__main__':
    if sys.argv[1]=='foto':x0,x1,n=map(float,sys.argv[3:6]);foto(np.linspace(x0,x1,int(n)),sys.argv[2])
    elif sys.argv[1]=='n':print(round(DUR*FPS))
    else:render(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
