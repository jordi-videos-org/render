import cap
from g1 import *
for m in('g2','g3','g4','g5'):
    try:exec(f'from {m} import *')
    except ModuleNotFoundError as e:
        if m not in str(e):raise
cap.cierra();cap.SUB.clear()
from plan import *
cap.HIELO=[(viejo(34.6),viejo(t0(fr('The ice melts'))+3.4)),(viejo(t0(fr('So rewind it'))+3.),viejo(t0(fr('Which year changed'))+.2))]
cap.MED=pinta_fotos
def _subt(c,t):pies(c,t);subt(c,t)
cap.SUBT=_subt
# color final del mapa: algo más de contraste y viveza
_s=1.13;_k=1.07;_o=-.030;_r,_g,_b=.2126*(1-_s),.7152*(1-_s),.0722*(1-_s)
cap.ASEO=skia.Paint();cap.ASEO.setColorFilter(skia.ColorFilters.Matrix([_k*(_r+_s),_k*_g,_k*_b,0,_o, _k*_r,_k*(_g+_s),_k*_b,0,_o, _k*_r,_k*_g,_k*(_b+_s),0,_o, 0,0,0,1,0]))
class Solo:
    # sobre una foto solo se quedan los rótulos que hacen falta
    def __init__(s,*n):s.n=n
    def __contains__(s,x):return x not in s.n
def cuadro(c,t):
    q=()
    for e in FO:
        if e['a']<=t<e['b'] and e['tipo'] in('bolsa','pobl'):q=Solo('titulo','fla')
        elif e['a']+.15<=t<e['b']-.2 and e['tipo']=='llena':q=Solo('titulo','fla',*(() if e['n']=='capitolio' else ('cuen',)),*(('gor',) if e['n']=='autobus' else ()))
    if not q and con_marco(t):q={'ico','gente','gor','cuen','cale'}
    dibuja(c,viejo(t),tn=t,tapado=any(tapa(e,t) for e in FO),quita=q)
