import numpy as np,cv2,json,pickle,math
from mundo import W,H
a=cv2.imread('src/tierra.jpg').astype(np.float32);h=cv2.imread('src/alt.png',-1).astype(np.float32)-12000;h=cv2.GaussianBlur(h,(0,0),.8)
la=(.5-(np.arange(H)+.5)/H)*math.pi;c=np.maximum(np.cos(la),.05)[:,None].astype(np.float32);mts=2*math.pi/H*6371000;gx=(np.roll(h,-1,1)-np.roll(h,1,1))/mts/c;gy=np.zeros_like(h);gy[1:-1]=(h[:-2]-h[2:])/mts;rl=(gx*.72-gy*.72)*8.6;ag=(a[...,0]>a[...,1]*1.06)&(a[...,0]>a[...,2]*1.5);R=np.where(ag,np.clip(rl*1.25,-.42,.5),np.clip(rl,-.45,.45));o=a*(1+R[...,None]);cv2.imwrite('s/earth.jpg',np.clip(o,0,255).astype(np.uint8),[1,93])
G=pickle.load(open('geo2.pkl','rb'));F=o.copy();ID=np.zeros((H,W),np.uint8);K=[k for k in sorted(G,key=lambda k:-G[k]['r']) if len(k)==2 and k!='AQ'][:250];rad=np.radians
import os
lu=.114*a[...,0]+.587*a[...,1]+.299*a[...,2]
for j,k in enumerate(K):
    g=G[k];f=cv2.imread(f'fl/{k.lower()}.png')
    if f is None:continue
    m=np.zeros((H,W),np.uint8)
    for P in g['L'][0]:
        for X in P[0]:
            lo=np.unwrap(np.arctan2(X[:,1],X[:,0]));l_=np.arcsin(np.clip(X[:,2],-1,1))
            for d in(-W,0,W):
                x=(lo/(2*math.pi)+.5)*W+d
                if x.max()<0 or x.min()>W:continue
                cv2.fillPoly(m,[np.round(np.stack([x,(.5-l_/math.pi)*H],1)*16).astype(np.int32)],255,cv2.LINE_AA,4)
    ys=np.nonzero(m.any(1))[0]
    if not len(ys):continue
    y=slice(ys[0],ys[-1]+1);mm=m[y].astype(np.float32)/255;b=g['b'];ko=math.cos(rad(g['c'][1]));bw,bh=(b[2]-b[0])*ko,b[3]-b[1];fh,fw=f.shape[:2];q=max(bw/fw,bh/fh);mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2;lo=(np.arange(W)+.5)/W*360-180;dl=(lo-mx+180)%360-180;U=(fw/2+dl*ko/q).astype(np.float32)[None].repeat(len(mm),0);V=(fh/2-((90-(np.arange(ys[0],ys[-1]+1)+.5)/H*180)-my)/q).astype(np.float32)[:,None].repeat(W,1);C=cv2.remap(f,U,V,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    xs=np.nonzero(mm.any(0))[0];sg=max(2.2,(ys[-1]-ys[0])*.0075);bi=cv2.GaussianBlur(mm,(0,0),sg);B=.70+.30*np.clip((bi-.48)/.45,0,1);bv=1+np.clip((np.roll(bi,-2,0)-np.roll(bi,2,0)+np.roll(bi,-2,1)-np.roll(bi,2,1))*.9,-.25,.45);kk=((.83+.40*np.clip(lu[y]/255,0,.62))*(1+np.clip(rl[y]*1.15,-.42,.42))*B*bv)[...,None];C=C*np.array([.93,.965,1.],np.float32)+np.array([4,4,0],np.float32);e=cv2.erode(m[y],np.ones((3,3),np.uint8)).astype(np.float32)[...,None]/255;C=C*kk*e+np.array([24,14,12],np.float32)*(1-e);u=mm[...,None];F[y]=F[y]*(1-u)+C*u;ID[y][mm>.5]=j+1
cv2.imwrite('s/earth_f.jpg',np.clip(F,0,255).astype(np.uint8),[1,93]);cv2.imwrite('s/earth_f_id.png',ID);json.dump(K,open('s/earth_f.json','w'));print('tierra',len(K))
