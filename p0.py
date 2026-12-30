from mot import *
a,S=lienzo(1920,1080);c=S.getCanvas();c.clear(col('#334455'))
for i,k in enumerate(['UR','YU','DD','SU','CA','AH','GC','SEU','NOU','sy']):ban(c,k,200+i%5*370,160+i//5*230,320)
for i,e in enumerate(['normal','feliz','triste','enfado','guau','picaro','serio','dormido']):cara(c,130+i*230,700,70,1.5,e,0);cara(c,130+i*230,930,70,1.5,e,.7)
S.flushAndSubmit() if hasattr(S,'flushAndSubmit') else 0
cv2.imwrite('p.jpg',a[...,:3])
