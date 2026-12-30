from todo import *;import cap
a,S_=lienzo(W,H);c=S_.getCanvas();T=set()
for q in GL:T|={q[0]+.2,q[1]-.2}
for e in EV:T|={round(e['a']+.3,1)}
T=sorted(T);k=[];[k.append(t) for t in T if not k or t-k[-1]>1.4 or any(abs(t-q[i]+(-.2 if i==0 else .2))<.01 for q in GL for i in(0,1))]
print(len(k))
for t in k:dibuja(c,min(t,cap.TOTAL-.1))
print('fin errores',len(cap._ERR))
