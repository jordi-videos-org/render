import json,urllib.request as u
d=json.loads(u.urlopen('https://github.com/wmgeolab/geoBoundaries/raw/main/releaseData/gbOpen/DEU/ADM3/geoBoundaries-DEU-ADM3.geojson',timeout=300).read())
s={};al=[]
for f in d['features']:
    n=f['properties']['shapeName'];al.append(n)
    if 'Kreisfreie' in n or 'Stadtkreis' in n or n in('Berlin','Hamburg') or 'adt' in n: s.setdefault(n,[]).append(f['geometry'])
json.dump(s,open('salida/de.json','w'),ensure_ascii=False);open('salida/log.txt','w').write(str(len(s))+'\n'+str(sorted(al)))
