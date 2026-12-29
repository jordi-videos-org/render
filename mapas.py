# mapas.py CLAVE : geo_X.json + map_Xn/Xw.jpg (banderas + relieve real) + sn_Xn/Xw.webp (sombra)
import json,math,sys,os,subprocess,numpy as np,cv2,shapely
from shapely.geometry import shape,Polygon,MultiPolygon
from shapely.ops import transform
nm=sys.argv[1];CF=dict(IN=('IND',80,22,(-2700,-2000,5400,4000,.84)),DE=('DEU',10,50,(-1600,-1200,3200,2400,1.42)),US=('USA',-97,42,(-3500,-2700,7000,5200,.64)),ES=('ESP',-4,40,(-2400,-1600,4800,3500,.94)),BR=('BRA',-55,-13,(-3300,-2900,6600,5800,.72)),CO=('COL',-73.5,4,(-2100,-1900,4200,3800,1.12)))[nm]
H3,O,A,BN=CF;RT=6371.0088;F=json.load(open('ne.geojson'))['features'];f0=math.radians(A)
def f(lo,la,z=None):
    l=np.radians(np.asarray(lo)-O);p=np.radians(np.asarray(la));d=1+math.sin(f0)*np.sin(p)+math.cos(f0)*np.cos(p)*np.cos(l);k=np.sqrt(2/np.maximum(d,.02))*RT
    return k*np.cos(p)*np.sin(l),-k*(math.cos(f0)*np.sin(p)-math.sin(f0)*np.cos(p)*np.cos(l))
cosd=lambda lo,la:math.sin(f0)*np.sin(np.radians(la))+math.cos(f0)*np.cos(np.radians(la))*np.cos(np.radians(lo-O))
names=[];geoms=[];out={};chi=[]
G0={x['properties']['ADM0_A3']:shape(x['geometry']) for x in F}
if 'KAS' in G0: G0['IND']=G0['IND'].union(G0.pop('KAS').buffer(1e-4))
from shapely.geometry import box as bx
if nm=='US': g=G0['USA'];c=[p for p in g.geoms if bx(-125.5,24,-66,50).contains(p.representative_point())];G0['ALK']=MultiPolygon([p for p in g.geoms if p not in c]);G0['USA']=MultiPolygon(c)
CHI='BRB GRD LCA VCT ATG KNA DMA TTO MLT MCO SMR LIE AND VAT SGP MDV BHR MUS SYC'.split()
for k,g in G0.items():
    ps=[]
    for p in getattr(g,'geoms',[g]):
        p=p.segmentize(1.);c=np.array(p.exterior.coords)
        if cosd(c[:,0],c[:,1]).min()<math.cos(math.radians(125)): continue
        q=transform(f,p).buffer(0)
        if q.area>(0 if k==H3 else 30) or k in CHI: ps+=[r for r in getattr(q,'geoms',[q]) if r.geom_type=='Polygon'] if q.area>=30 or k!=H3 else [];chi+=[q.buffer(1.2)] if k==H3 and q.area<30 else []
    if ps: names.append(k);geoms.append(MultiPolygon(ps))
S=list(shapely.coverage_simplify(geoms,dict(BR=1.2).get(nm,.8)))
for i,k in enumerate(names):
    g=S[i];g=g if g.area>0 else geoms[i];r=[]
    for p in getattr(g,'geoms',[g]):
        if p.is_empty: continue
        r.append([[[round(a,1),round(b,1)] for a,b in h.coords] for h in [p.exterior]+[h for h in p.interiors if Polygon(h).area>40]])
    if k==H3: r+=[[[[round(a,1),round(b,1)] for a,b in q.exterior.coords]] for q in chi]
    r.sort(key=lambda h:-Polygon(h[0]).area);big=Polygon(r[0][0]);c=shapely.maximum_inscribed_circle(big,tolerance=5);cx,cy=c.coords[0]
    out[k]=dict(p=r,c=[round(cx,1),round(cy,1)],r=round(c.length,1),b=[round(v,1) for v in big.bounds])
json.dump(dict(O=O,A=A,c=out),open(f'data/geo_{nm}.json','w'),separators=(',',':'));print(nm,len(out),out[H3]['c'],out[H3]['r'],out[H3]['b'],flush=True)
ISO=json.load(open('data/iso.json'));ISO['FLK']=['xx'];ISO['SGS']=['xx'];FL={}
def flag(k):
    i=ISO.get(k,['xx'])[0]
    if i not in FL:
        fn=f'assets/flags/{i}.svg';FL[i]=None
        if os.path.exists(fn):
            s=open(fn).read().replace('<svg ','<svg width="1024" height="768" preserveAspectRatio="none" ',1);p=subprocess.run(['rsvg-convert','-w','1024','-h','768'],input=s.encode(),capture_output=True).stdout
            if p: im=cv2.imdecode(np.frombuffer(p,np.uint8),cv2.IMREAD_UNCHANGED);FL[i]=im[:,:,:3]
    return FL[i]
AL=[cv2.imread(f'alt{q}.png',-1).astype(np.float32) for q in 'WE']
def capa(n,X0,Y0,WK,HK,K):
    W=int(WK*K)//8*8;H=int(HK*K)//8*8;K=W/WK
    xx,yy=np.meshgrid((X0+(np.arange(W,dtype=np.float32)+.5)/K).astype(np.float32),(-(Y0+(np.arange(H,dtype=np.float32)+.5)/K)).astype(np.float32));r=np.maximum(np.hypot(xx,yy),1e-3);c=2*np.arcsin(np.clip(r/(2*RT),0,1));fuera=r>2*RT*.995
    LA=np.degrees(np.arcsin(np.clip(np.cos(c)*math.sin(f0)+yy*np.sin(c)*math.cos(f0)/r,-1,1)));LO=(O+np.degrees(np.arctan2(xx*np.sin(c),r*math.cos(f0)*np.cos(c)-yy*math.sin(f0)*np.sin(c)))+180)%360-180
    my=((90-LA)/180*6144-.5).astype(np.float32);mx=((LO+180)/360*12288-.5).astype(np.float32);e=np.where(mx<6143.5,cv2.remap(AL[0],mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),cv2.remap(AL[1],mx-6144,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE))
    del xx,yy,r,c,LA,LO,mx,my
    s=4;M=np.zeros((H,W),np.uint8);B=np.zeros((H,W),np.uint8);C=np.zeros((H,W,3),np.uint8);C[:]=(150,92,30)
    for k,g in out.items():
        fl=flag(k);P=[[np.round((np.array(h)-[X0,Y0])*K*16).astype(np.int32) for h in p] for p in g['p']];x0,y0,x1,y1=[int(v) for v in((g['b'][0]-X0)*K-2,(g['b'][1]-Y0)*K-2,(g['b'][2]-X0)*K+3,(g['b'][3]-Y0)*K+3)]
        al=np.vstack([p[0] for p in P])//16;a0,b0=np.maximum(al.min(0)-2,0);a1,b1=np.minimum(al.max(0)+3,[W,H])
        if a1<=a0 or b1<=b0: continue
        m=np.zeros((b1-b0,a1-a0),np.uint8);off=np.array([a0,b0])*16
        for p in P: cv2.fillPoly(m,[h.reshape(-1,2)-off for h in p],255,cv2.LINE_AA,4)
        if fl is None: col=np.full((*m.shape,3),(120,165,150),np.uint8)
        else:
            w,h=max(2,x1-x0),max(2,y1-y0);T=np.array([[1024/w,0,(a0-x0)*1024/w],[0,768/h,(b0-y0)*768/h]],np.float32);f2=cv2.GaussianBlur(fl,(0,0),max(.01,min(1024/w,8)*.45)) if w<1024 else fl
            col=cv2.warpAffine(f2,T,(a1-a0,b1-b0),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        q=C[b0:b1,a0:a1];mm=cv2.merge([m]*3).astype(np.float32)/255;q[:]=(q*(1-mm)+col*mm).astype(np.uint8);M[b0:b1,a0:a1]=np.maximum(M[b0:b1,a0:a1],m)
        for p in P:
            for h in p: cv2.polylines(B,[h.reshape(-1,1,2)],True,255,max(1,round(1.1*K/.84)) if n.endswith('n') else 1,cv2.LINE_AA,4)
    tierra=M.astype(np.float32)/255
    cost=lambda km:cv2.resize(cv2.GaussianBlur(cv2.resize(tierra,(W//s,H//s),interpolation=cv2.INTER_AREA),(0,0),max(.6,km*K/s)),(W,H),interpolation=cv2.INTER_CUBIC)
    cd=cost(26 if n[-1]=='n' else 70);cd2=cost(110 if n[-1]=='n' else 240)
    esc=1/K*1000;e=cv2.GaussianBlur(e,(0,0),.9);gx=cv2.Sobel(e,cv2.CV_32F,1,0,ksize=3)/8/esc;gy=cv2.Sobel(e,cv2.CV_32F,0,1,ksize=3)/8/esc
    kz=9 if n[-1]=='n' else 22;sh=np.clip(1-(gx+gy)*kz*.8,.50,1.42);sh=1+(sh-1)*.80
    L=C.astype(np.float32)
    for i in range(3):
        g=L[...,i]*.93+13*[.75,.95,1.][i]; g=g*sh; g*=1-.62*B.astype(np.float32)/255
        base=(150,92,28)[i];clar=(214,172,96)[i];sea=base+(clar-base)*np.clip(cd*1.25+cd2*.35,0,1);sea*=1+np.clip(sh-1,-.12,.12)
        L[...,i]=g*tierra+sea*(1-tierra)
    im=np.clip(L,0,255).astype(np.uint8);im[fuera]=(150,92,28);cv2.imwrite(f'assets/map_{n}.jpg',im,[1,91])
    # sombra: alfa = lo que oscurece el relieve + borde
    a=np.clip(np.maximum(0,(1-sh)*1.15)*tierra+.55*B/255*1.+(1-tierra)*np.clip(cost(16 if n[-1]=='n' else 40)*.42,0,.3),0,.8);a=cv2.resize((a*255).astype(np.uint8),(W//2,H//2),interpolation=cv2.INTER_AREA);z=np.zeros((H//2,W//2,4),np.uint8);z[...,3]=a;cv2.imwrite(f'assets/sn_{n}.webp',z,[cv2.IMWRITE_WEBP_QUALITY,88])
    json.dump([X0,Y0,WK,HK],open(f'data/rel_{n}.json','w'));print(n,W,H,flush=True)
capa(nm+'n',*BN);capa(nm+'w',-12500,-7600,25000,15200,.19)
