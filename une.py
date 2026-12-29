import json,os,glob,re,subprocess,sys
P=json.load(open('piezas.json'));S=json.load(open('seg_v.json'))
def nf(f):
    r=subprocess.run(['ffprobe','-v','0','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',');return int(r or 0)
idx={}
for d in('hy','hz','hv','hi','hn'):
    for f in glob.glob(d+'/*.mp4'):
        b=os.path.basename(f)[:-4]
        if re.fullmatch(r'\d+',b):k=('v',int(b))
        elif b[0]=='i':k=('i',int(b[1:]))
        else:
            m=re.fullmatch(r'(n\d\d)_(\d+)',b)
            if not m: print('raro',f);continue
            k=(m[1],int(m[2]))
        idx[k]=(f,nf(f))
L=[];mal=[]
for t,a,b,n in P:
    c=a
    while c<b:
        x=idx.get((t,c))
        if not x or x[1]==0:
            sig=min([k[1] for k in idx if k[0]==t and k[1]>c]+[b]);mal.append((t,c,min(sig,b)));c=min(sig,b);continue
        L.append((x[0],x[1],t,c));c+=x[1]
    if c!=b: mal.append(('SOBRA',t,a,b,c))
print('piezas',len(L),'cuadros',sum(x[1] for x in L),'faltan',len(mal));print(mal)
json.dump(L,open('une.json','w'))
open('une.txt','w').write(''.join(f"file '{os.path.abspath(x[0])}'\n" for x in L))
