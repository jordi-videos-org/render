"""banderas limpias y teñidas (3:2) + atlas de 195"""
import cv2,numpy as np,cairosvg,json,os
D='/home/claude/plantilla_mapa/datos/banderas/'
no='ac ai aq aw ax bl bm bq bv cc ck cp cw cx dg ea eu fk fo gf gg gi gl gp gs gu hk hm ic im io je ky mf mo mp mq ms nc nf nu pc pf pm pn pr re sh sj sx ta tc tf tk tw um un uk vg vi wf xk xx yt eh as'.split()
cs=sorted(f[:2] for f in os.listdir(D) if len(f)==6 and f[:2] not in no)
print(len(cs),' '.join(cs));json.dump(cs,open('paises.json','w'))
TI=np.array([32,24,214.]) # BGR del tinte
def lee(c,w=720,h=480):
    a=cv2.imdecode(np.frombuffer(cairosvg.svg2png(url=D+c+'.svg',output_width=960),np.uint8),1);return cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
def tine(a):
    x=a.astype(float);mn=x.min(2);mx=x.max(2);w=np.clip((mn-120)/110,0,1)[...,None]          # blanco -> toma el tinte entero
    r=((x[...,2]>180)&(x[...,1]<95)&(x[...,0]<110))[...,None]                                  # rojo -> rojo
    o=x*np.array([.72,.52,.55])+TI*np.array([.20,.30,.34]);o=np.where(r,TI,o);return np.clip(o*(1-w)+TI*w,0,255).astype(np.uint8)
def tela(a,s): # trama suave
    n=np.random.default_rng(s).normal(0,3,a.shape[:2]);return np.clip(a+n[...,None],0,255).astype(np.uint8)
if __name__=='__main__':
    G=[c for c in cs if c not in('af','sa','ir','iq','il','bn')]   # con texto o símbolo religioso: no se tiñen en el tambor
    for c in 'jp ru th at bh ca ch dk ge id mc pe pl sg tn to tr vn ma cn'.split():
        a=lee(c);cv2.imwrite(f'te/{c}.png',a);z=tine(a)
        if c in('ru','th'):z[np.abs(z.astype(int)-TI).max(2)>60]=(96,30,74)
        cv2.imwrite(f'te/{c}_t.png',z)
        b=cv2.imdecode(np.frombuffer(cairosvg.svg2png(url=D+c+'.svg',output_width=1000),np.uint8),1);cv2.imwrite(f'fl/{c}.png',b);zb=tine(b)
        if c in('ru','th'):zb[np.abs(zb.astype(int)-TI).max(2)>60]=(96,30,74)
        cv2.imwrite(f'fl/{c}_t.png',zb)
    W,H,n=192,128,14;R=(len(cs)+n-1)//n;A=np.full((R*H,n*W,3),255,np.uint8);B=A.copy()
    for i,c in enumerate(cs):
        a=lee(c,W,H);y,x=divmod(i,n);A[y*H:y*H+H,x*W:x*W+W]=a;B[y*H:y*H+H,x*W:x*W+W]=tine(a) if c in G else a
    cv2.imwrite('te/at.jpg',A,[1,92]);cv2.imwrite('te/at_t.jpg',B,[1,92])
    q=lambda c:cv2.resize(cv2.imread(f'te/{c}_t.png'),(180,120));L='jp ru th at bh ca ch dk ge id mc pe pl sg tn to tr vn ma cn'.split();cv2.imwrite('pr.jpg',np.vstack([np.hstack([q(c) for c in L[i:i+10]]) for i in(0,10)]))
