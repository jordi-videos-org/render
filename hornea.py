from calc import *
import cv2,cairosvg,os
os.environ['X']='1'
MU=cv2.imread('mundo.jpg');AT=cv2.imread('atl.jpg')
J=json.load(open('capas.json'))
def ilaea(lo0,la0,x,y):
    R=6371.0072;p0=math.radians(la0);r=np.hypot(x,y)+1e-9;c=2*np.arcsin(np.clip(r/(2*R),0,1));la=np.arcsin(np.cos(c)*math.sin(p0)+y*np.sin(c)*math.cos(p0)/r);lo=math.radians(lo0)+np.arctan2(x*np.sin(c),r*math.cos(p0)*np.cos(c)-y*math.sin(p0)*np.sin(c));return np.degrees(lo),np.degrees(la)
def YA(la):return -np.degrees(np.log(np.tan(np.pi/4+np.radians(np.clip(la,-85,85))/2)))
def sat(lo,la,lado):
    y=YA(la);lo=(lo+180)%360-180
    k,im=(J['atl'],AT) if lo.min()>-129 and lo.max()<19 and la.min()>8 and la.max()<61 else (J['mundo'],MU)
    return cv2.remap(im,((lo-k['x0'])*k['ppd']-.5).astype(np.float32),((y-k['y0'])*k['ppd']-.5).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
def hornea(k,simp,solo=None,flag=.74):
    g,c=equi(k)
    if solo:g=unary_union(polis(g)[:solo])
    b=g.bounds;m=max(b[2]-b[0],b[3]-b[1])*.02;b=(b[0]-m,b[1]-m,b[2]+m,b[3]+m);w,h=b[2]-b[0],b[3]-b[1];e=1000/max(w,h);W,H=int(w*e),int(h*e)
    X,Yk=np.meshgrid(b[0]+(np.arange(W)+.5)/e,b[3]-(np.arange(H)+.5)/e);lo,la=ilaea(*c,X,Yk);s=sat(lo,la,m)
    svg=cairosvg.svg2png(url=f'banderas/{k.lower()}.svg',output_width=1400);f=cv2.imdecode(np.frombuffer(svg,np.uint8),1);bb=polis(g)[0].bounds if k not in('ID','GL') else g.bounds
    bw,bh=(bb[2]-bb[0])*e,(bb[3]-bb[1])*e;z=max(bw/f.shape[1],bh/f.shape[0]);fx,fy=(bb[0]+bb[2])/2,(bb[1]+bb[3])/2
    fx=fx if k!='LR' else bb[0]+f.shape[1]*z/2/e-(bb[2]-bb[0])*.0
    mx=((X-fx)*e/z+f.shape[1]/2).astype(np.float32);my=((fy-Yk)*e/z+f.shape[0]/2).astype(np.float32);F=cv2.remap(cv2.GaussianBlur(f,(0,0),max(.1,.45/z)),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
    l=s.mean(2);lb=cv2.GaussianBlur(l,(0,0),28)+.05;rel=np.clip((l+.05)/lb,.6,1.5)[...,None]
    o=np.clip((F*flag+s*(1-flag))*(.35+.65*rel),0,1)
    a=np.zeros((H,W),np.uint8);R=[]
    for q in polis(g):
        L=[]
        for r in[q.exterior,*q.interiors]:
            z_=np.array(r.coords)[:,:2];L.append(np.round(np.stack([(z_[:,0]-b[0])*e,(b[3]-z_[:,1])*e],1)*16).astype(np.int32))
        cv2.fillPoly(a,L[:1],255,cv2.LINE_AA,4)
        if len(L)>1:cv2.fillPoly(a,L[1:],0,cv2.LINE_AA,4)
    cv2.imwrite(f'piezas/{k}.png',(o*255).astype(np.uint8))
    mn=polis(g)[0].area*(.002 if k!='ID' else .001)
    for q in polis(g):
        if q.area<mn:continue
        q=q.simplify(simp)
        for r in[q.exterior,*[i for i in q.interiors if Polygon(i).area>mn]]:R.append(np.array(r.coords)[:,:2].astype(np.float32))
    p=polis(g)[0].simplify(simp*2);ct=p.centroid;ct=ct if p.contains(ct) else p.representative_point()
    # punto de la cara: el más interior del polígono mayor
    m_=np.zeros((H,W),np.uint8);z_=np.array(polis(g)[0].exterior.coords)[:,:2];cv2.fillPoly(m_,[np.round(np.stack([(z_[:,0]-b[0])*e,(b[3]-z_[:,1])*e],1)).astype(np.int32)],1);d=cv2.distanceTransform(np.pad(m_,1),cv2.DIST_L2,5)[1:-1,1:-1];i=np.unravel_index(d.argmax(),d.shape)
    pickle.dump(dict(c=c,b=b,R=R,cara=(b[0]+i[1]/e,b[3]-i[0]/e),rc=float(d.max()/e),ct=(ct.x,ct.y),area=g.area,n=P[k]['n']),open(f'piezas/{k}.pkl','wb'));print(k,W,H,len(R),sum(map(len,R)),round(d.max()/e))
if __name__=='__main__':
    for k in('ES','ID','GL','IN','AR','MX'):hornea(k,4)
    hornea('RU',12)
    for k in('PT','CH','IT','KR','HU','LR'):hornea(k,.6,1 if k in('PT',) else None)
    hornea('BR',5)
    T=json.load(open('pos.json'));MXg,cM=equi('MX');MXg=unary_union([q for q in polis(MXg) if q.area>150]);PTg,cP=equi('PT');PTg=polis(PTg)[0]
    Z={'cM':cM,'cP':cP}
    def ll(g,c):
        o=[]
        for q in polis(g):
            if q.is_empty or q.geom_type!='Polygon' or q.area<g.area*.0015:continue
            o.append([np.stack(ilaea(*c,*np.array(r.coords)[:,:2].T),1) for r in[q.exterior,*q.interiors]])
        return o
    for k in('ES','ID','GL','IN','AR'):
        q=pone(equi(k)[0],*T['mx'+k][1:]);Z['seco'+k]=ll(MXg.intersection(q).simplify(2),cM);Z['moj'+k]=ll(MXg.difference(q).simplify(2),cM)
    for k in('CH','IT','KR','HU','LR'):
        q=pone(equi(k)[0],*T['pt'+k][1:]);Z['hueco'+k]=ll(PTg.difference(q).simplify(.5),cP);Z['sobra'+k]=ll(q.difference(PTg).simplify(.5),cP);print(k,T['pt'+k])
    pickle.dump(Z,open('zonas.pkl','wb'));json.dump(T,open('pos.json','w'))
