import sys
from vivo import *
A=[Pais('br',.8,gorra()),Pais('ar',.85),Pais('gb',.8,chistera),Pais('de',.8,gafas),Pais('fr',.8,boina)]
caja(0,2,-.1,30,30,.2,mat('#d9c7a8',.7),None,0); cielo('#7db7ee','#dfeaf5',.8); sol(.8,.5,3,(1,.95,.85)); area(-4,-6,5,0,0,1,250,4,(.9,.95,1))
def pinta(t):
    K=[dict(op=.0,sm=.8,mira=(.6,0)),dict(op=.7,sm=.3,cej=(1,.0),ojo=1.15),dict(op=.0,sm=-.7,cej=(.2,-.3),ojo=.8,mira=(-.7,.2)),dict(op=.35,sm=.0,cej=(-.6,.45),ojo=.85),dict(op=1,sm=.9,cej=(.8,-.2))]
    for i,(p,k) in enumerate(zip(A,K)): p.pon((-3.6+i*1.8,0),t,fase=i,gira=(.25-.12*i),**k)
    camara((0,-7.5,1.5),(0,0,.95),40,t)
if __name__=='__main__': corre(pinta)
