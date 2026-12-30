import sys,time;from todo import *
a,S_=lienzo(W,H);c=S_.getCanvas();cuadro(c,1)
for t in map(float,sys.argv[1:]):
    cuadro(c,t);S_.flushAndSubmit() if hasattr(S_,'flushAndSubmit') else 0;T=time.time();cuadro(c,t+.02);S_.flushAndSubmit() if hasattr(S_,'flushAndSubmit') else 0;print(t,round(time.time()-T,2),flush=True)
