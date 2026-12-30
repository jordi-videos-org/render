import json,os
O='/mnt/user-data/outputs/211_miniserie_3d/'
T={1:("8 countries. 1 button. DO NOT PRESS 🔴 (Part 1)","USA pressed the red button... and France vanished 😱 (Part 1)","Someone pressed it in the dark. WHO? 🔴 Part 1","One press = one country gone. Then the lights went out... Who pressed it?"),
2:("Who pressed the button?! 🔴 (Part 2)","Japan is GUILTY... or is it just his flag? 😭 (Part 2)","The red mark test 🔎 Part 2","The button has wet paint. Whoever pressed it has a red mark... and Japan is in trouble."),
3:("A croissant fell from the ceiling 🥐 (Part 3)","It's STILL WARM. France is alive?! (Part 3)","Never knock on that hatch 👁️ Part 3","If the croissant is warm, France is up there. So they climb."),
4:("OPEN ME 🎁 (Part 4)","USA got a hammer. Bad idea. 🔨 (Part 4)","Now there are TWO buttons 🔴🔵 Part 4","The eye left them a gift. USA had only one idea."),
5:("RED or BLUE? 🔴🔵 (Part 5)","Brazil saved everyone with ONE kick ⚽ (Part 5)","He scored... and lost a friend 😢 Part 5","Blue turned gravity upside down. The red button is on the floor. They are not."),
6:("CAUGHT 🚨 (Part 6)","He pressed it to SAVE them? 😳 (Part 6)","The door that never opened... just opened 🚪 Part 6","The black light found the one who pressed. But his reason changes everything."),
7:("France is back... or is he? 🇫🇷 (Part 7)","Look at his flag. LOOK. 👀 (Part 7)","The fake one 🔴 Part 7","Two berets. One flag the wrong way round. Did you notice it in part 6?"),
8:("Which USA is REAL? 🇺🇸🇺🇸 (Part 8)","The only test USA can't pass 😂 (Part 8)","Two USAs, one button 🔴 Part 8","There is one thing the real USA can never do: NOT press it."),
9:("One must stay 💔 (Part 9)","USA finally thought before pressing 🥹 (Part 9)","He gave him his glasses 🕶️ Part 9","The one who presses never leaves. So who presses for the last one?"),
10:("The last one 🔴 (FINAL)","He needed someone to press... so he used HIMSELF 🤯 (FINAL)","Never trust round grass 🟢 FINAL","The end of THE RED BUTTON. Or is it? Should we make season 2?")}
g="THE RED BUTTON — miniserie de 10 capítulos (sin voz)\nSubir en orden, uno o dos al día, y ponerlos todos en una lista de reproducción. En cada uno, enlazar el siguiente como «vídeo relacionado».\n"
for n in range(1,11):
    a,b,c,d=T[n]; us=json.load(open(f'uso{n}.json')) if os.path.exists(f'uso{n}.json') else []; A={}; [A.setdefault(x[1],set()).add('"'+x[0].replace('_',' ')+'"') for x in us]; pi=['; '.join(', '.join(sorted(v))+' by '+dict([('Kevin MacLeod','Kevin MacLeod (incompetech.com)'),('Alexander Nakarada','Alexander Nakarada (creatorchords.com)'),('Bryan Teoh','Bryan Teoh (FreePD.com, public domain)')])[k] for k,v in A.items())]
    g+=f"\n{'='*60}\nCAPÍTULO {n}\nTítulos:\n1. {a}\n2. {b}\n3. {c}\n\nDescripción:\n{d}\n{'Part '+str(n+1)+' is next. ' if n<10 else ''}THE RED BUTTON, a countryballs mini series in 10 parts.\n\nMusic: {pi[0]}. Kevin MacLeod and Alexander Nakarada tracks licensed under Creative Commons: By Attribution 4.0 https://creativecommons.org/licenses/by/4.0/\n\n#countryballs #animation #shorts #series #theredbutton\n"
open(O+'textos.txt','w').write(g)
