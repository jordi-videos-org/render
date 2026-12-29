import json,sys,hashlib,importlib.util,os,re
_t=open('/home/claude/rec/buy3/hace3.py').read();_t=_t[_t.index("s=importlib"):_t.index("def sale")]
exec(_t);os.chdir('/home/claude/rec/buy4')
I=json.load(open('tl_antes.json'))['I']
# texto suave: id -> (tono, texto para la voz)
S=dict(
x90318a=('friendly, casual','Hey, Mexico. How much for you?'),d002=('pleased, casual','Deal.'),xb2fd54=('amused, casual','Get in the shopping cart.'),x3dace0=('worried, quiet','This cart has a broken wheel.'),x996590=('friendly, casual','You are next, my friend.'),
d010=('cheerful, gentle','And me. New Zealand. I am very cheap.'),d000=('friendly, casual','Canada. How much?'),d015=('surprised, low voice','Who?'),d018=('confused, casual','Is that even legal?'),d021=('annoyed, casual','Fine. Panama. To go.'),
d026=('offended, casual','They are real zeros.'),d027=('proud, relaxed','I buy everything. Brazil. Spain. The Moon.'),d028=('indignant, dry','Cheater. That money is still wet.'),d034=('hurt, low voice','I am sixteen times bigger than you.'),d039=('pleased, casual','I did the math.'),d040=('hurt, surprised','I was the free one?'),
d042=('warm, tender','Portugal. Come home.'),d043=('worried, casual','Dinner is at eleven there.'),d051=('surprised, casual','Four owners? And who gets the beach?'),d052=('casual','Me.'),d053=('casual','Me.'),d054=('casual','Me.'),d056=('worried, sighing','So now I eat dinner at five?'),
d058=('delighted, warm','Finally. Somebody older than me.'),d061=('annoyed, casual','He still has my statues.'),d063=('pleased, casual','Egypt. Wrapped as a gift.'),d065=('surprised, uneasy','Why is he inside the box?'),d086=('happy, casual','One beach, please. The Bahamas.'),
d093=('indignant, dry','First the painting, and now the whole house?'),d100=('confused, quiet','Who said that?'),d102=('proud, gentle','I am buying France.'),d103=('indignant, elegant','You are the size of my parking lot.'),d117=('sad, resigned','This makes it worse.'),d118=('hopeful, casual','Neighbor. I am right next to you.'),
d131=('determined, casual','Ghana. And the rice recipe.'),d136=('happy, casual','Peru. For the potatoes.'),d139=('happy, casual','Croatia. For the sun.'),d145=('elegant, calm','Iceland. One bag of ice.'),d153=('surprised, disappointed','During the barbecue?'),d154=('confused, resigned','Now I am Chinese?'),
d155=('annoyed, casual','Hey. That was my shopping cart.'),x27b9ad=('hurried, casual','Mexico. Push the cart. We are late.'),xa7c4e7=('tired, sighing','It still has a broken wheel.'),d159=('pleased, casual','Brazil. The whole party.'),d160=('tired, resigned','Again?'),d162=('hopeful, casual','And is Canada still...'),d165=('pleased, casual','Japan.'),x22a636=('friendly, casual','Switzerland. How much?'),
d172=('curious, casual','And Luxembourg. What is inside?'),d175=('tired, indignant','How many times are you going to sell me?'),d177=('tired, resigned','I am changing boxes again.'),d180=('friendly, casual','You four. With the beach.'),d188=('eager, casual','Me. I have six.'),d195=('stubborn, low voice','Then I buy everything that is left.'),
d200=('proud, relaxed','I won.'),d208=('nervous, quiet','Is that... our money?'),d214=('sad, low voice','I saw him first.'),d217=('hopeful, gentle','Say New Zealand. Please. ...Hello?'),d012=None)
S={k:v for k,v in S.items() if v}
Q=[dict(l,ton=S[l['id']][0],vtx=S[l['id']][1]) for l in I if l['id'] in S]
if __name__=='__main__':
    cs=list(dict.fromkeys(V[q['c']] for q in Q));R=[q for v in cs for q in Q if V[q['c']]==v];G=[[],[],[]];w=0;tot=sum(len(q['vtx'])+50 for q in R)
    for v in cs:
        g=[q for q in R if V[q['c']]==v];G[min(2,int(w/tot*3))]+=g;w+=sum(len(q['vtx'])+50 for q in g)
    for i,g in enumerate(G):
        k=list(dict.fromkeys(V[q['c']] for q in g));t=' [long pause]\n'.join(f"<|speaker:{k.index(V[q['c']])}|>[{q['ton']}, speaking at normal volume{'' if q['c']=='N' else ', '+AC[q['c']]+' accent'}] {q['vtx']}" for q in g)
        json.dump(g,open(f'/home/claude/tts/bg{i}.json','w'));open(f'/home/claude/tts/bg{i}.txt','w').write(t);print(json.dumps(k));print(t);print('=====',len(t))
