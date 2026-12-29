import json,re
O='/mnt/user-data/outputs/184_3d_usa_best/'
T=json.load(open('tl3.json')); N=dict(US='USA',RU='RUSSIA',GB='UNITED KINGDOM',XX='UNITED KINGDOM (voice-over)',TV='TUVALU',CN='CHINA',IN='INDIA',ES='SPAIN',FI='FINLAND',FR='FRANCE',AU='AUSTRALIA',DE='GERMANY',JP='JAPAN',NO='NORWAY',LU='LUXEMBOURG',CA='CANADA',PG='PAPUA NEW GUINEA',IT='ITALY',BR='BRAZIL',CH='SWITZERLAND')
Z={'02':'SIZE','03':'THE MUSEUM','04':'POPULATION','05':'BEST VACATION','06':'HAPPIEST','07':'ICE','08':'"GET UP"','09':'NIGHT','10':'MILITARY BUDGET','12':'THE STANDS','13':'BIGGEST MOVIES','15':'BIGGEST ECONOMY','16':'OLYMPIC MEDALS','17':'THE STANDS','18':'MONEY FROM TOURISTS','18b':'THE CANNON','19':'WALKED ON THE MOON','20':'THE CAPSULE','21':'FOOD','22':'LONGEST LIFE','23':'MOST TIME ZONES','24':'THE MUG','25':'TUVALU','i0':'INTRO'}
ms=lambda t:f'{int(t)//60}:{int(t)%60:02d}'
g="USA SAID IT'S THE BEST COUNTRY IN THE WORLD... SO WE TESTED IT — guion final\nDuración: 18:32\n"
for s in T:
    g+=f"\n## {ms(s['t0'])} — {Z[s['k']]}\n"
    for l in s['L']: g+=f"{N.get(l[2],l[2])}: {l[5]}\n"
open(O+'guion.txt','w').write(g)
A={}
for n,a in re.findall(r'autor (.+?) \| TAG:artist=(.+)',open('mix3.log').read()): A.setdefault(a.strip(),set()).add('"'+n.replace('_',' ')+'"')
print(list(A)); A={k:', '.join(sorted(v)) for k,v in A.items()}
t=f'''TITLE (options)
1. USA Said It's the BEST Country in the World... So We Tested It
2. USA Said Nobody Could Beat Him... So the Whole World Tried
3. USA vs THE WORLD: 12 Tests, One Mug

DESCRIPTION
The USA says it's the best country in the world. It even has a mug to prove it. So the world sets twelve tests: size, population, vacation, happiness, military, movies, economy, medals, tourism, the Moon, food and life expectancy.
First to seven points wins. Lose, and the world keeps the mug.

Which country should take the tests next?

CHAPTERS
0:00 "I'm the BEST country in the world!"
0:24 Test 1: Size
1:20 Test 2: Population
2:20 Test 3: Best vacation
3:29 Test 4: Happiest country
4:43 "Get up. One more try."
6:36 Test 5: Military budget
7:37 Test 6: Biggest movies
8:19 Test 7: Biggest economy
9:23 Test 8: Olympic medals
10:25 Test 9: Money from tourists
11:14 Test 10: Walked on the Moon
12:50 Test 11: Food
13:48 Test 12: Longest life
14:52 The last test
17:02 The best world there is

Facts checked in December 2026 (Worldometer, SIPRI, The Numbers, IMF, UN Tourism, World Happiness Report 2026, World Population Review, timeanddate.com and others). Movies: worldwide box office, not adjusted for inflation. Food: number of Michelin-starred restaurants. Time zones count overseas territories for every country and standard time; Guinness gives France 13 with daylight saving time.

MUSIC
{A["Kevin MacLeod"]} by Kevin MacLeod (incompetech.com)
{A["Alexander Nakarada"]} by Alexander Nakarada (creatorchords.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/
{A["Bryan Teoh"]} by Bryan Teoh (FreePD.com, public domain)

#usa #countries #geography #animation

TAGS
usa, best country in the world, usa vs the world, countries compared, geography, countryballs 3d, country comparison, population, military budget, happiest country, biggest economy, highest grossing movies, olympic medals, tourism, michelin stars, moon landing, time zones, tuvalu, 3d animation, funny animation

PINNED COMMENT
"Get up. One more try." Which test would YOUR country win?
'''
open(O+'textos_en.txt','w').write(t)
d='''# Datos del vídeo (consultados el 29 de diciembre de 2026)

| Prueba | Marcador (EE. UU.–Mundo) | Dato | Fuente |
|---|---|---|---|
| 1. Tamaño | 0–1 | Rusia ~17,1 M km²; EE. UU. ~9,8 M km² | Cifras de referencia habituales |
| 2. Población | 0–2 | India 1.476 M; China 1.410 M; EE. UU. 349 M (tercero) | Worldometer |
| 3. Vacaciones | 0–3 | España, 30 días naturales pagados; EE. UU., cero por ley federal | Estatuto de los Trabajadores, art. 38; CEPR |
| 4. Felicidad | 0–4 | Finlandia primera; EE. UU. puesto 23 | World Happiness Report 2026 |
| 5. Presupuesto militar | 1–4 | EE. UU. 954.000 M$ (2025), más que los cinco siguientes juntos: China 336, Rusia 190, Alemania 114, India 92,1, Reino Unido 89 | SIPRI, abril de 2026 |
| 6. Películas | 2–4 | 9 de las 10 más taquilleras son de EE. UU.; la 8.ª, Ne Zha 2, es china. Sin ajustar por inflación | The Numbers, diciembre de 2026 |
| 7. Economía | 3–4 | EE. UU. 32,64 billones de $; Luxemburgo gana por persona (158.733 $ frente a 94.430 $) | FMI, 2026 |
| 8. Medallas | 4–4 | EE. UU. 3.103 en total; Noruega 404 de invierno (antes de los Juegos de 2026) | CBS News |
| 9. Dinero del turismo | 5–4 | EE. UU. 213.000 M$ (2025); España 113.800; Australia 55.400 | ONU Turismo, vía Wikipedia |
| 10. La Luna | 6–4 | Doce personas, todas de EE. UU.; Chandrayaan-3, agosto de 2023 | Livescience, CBS |
| 11. Comida | 6–5 | Restaurantes con estrella Michelin: Francia más de 640; EE. UU. más de 200 | World Population Review, noviembre de 2026 |
| 12. Vida | 6–6 | Japón 84,1 años; EE. UU. 79,0 | Estadísticas oficiales citadas en prensa |
| 13. Husos horarios | 6–7 | Francia 12, EE. UU. 11, Rusia 11. Con ultramar y hora estándar; Guinness da 13 a Francia | timeanddate.com; Guinness |
| Final | | Tuvalu: nueve islas, unos diez mil habitantes, 26 km² | HowStuffWorks |

Ojo: la guía Michelin no cubre todo Estados Unidos, así que la prueba 11 cuenta estrellas, no calidad.
'''
open(O+'datos.md','w').write(d)
