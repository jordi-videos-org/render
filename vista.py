import math
W,H=1080,1920
Y=lambda la:-math.degrees(math.log(math.tan(math.pi/4+math.radians(max(-85,min(85,la)))/2)))
def vista(b):
    y0,y1=Y(b[3]),Y(b[1]);w,h=b[2]-b[0],y1-y0
    fr=.62+.24*max(0,min(1,(w-30)/70));vw=max(w/fr,h/.36*W/H,4.6);vw=min(vw,200);return (b[0]+b[2])/2,(y0+y1)/2-vw*H/W*.035,vw
