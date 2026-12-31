// hablante | texto (con [tono]) | plano || plano ...
export const RAW=String.raw`
#1
us|[yawning] Good morning, Canada.|cam:usa; us@C:sleep; +zzz@1330,250,110; !dawn || cam:usa; us@C:flat
pt|[cheerful] Bom dia!|cam:pt; us@L:big; pt@R:happy in=pop
us|[confused] Canada... you sound different.|cam:usa; us@C:flat act=tilt
pt|[friendly] I am not Canada. I am Portugal.|cam:pt; pt@C:happy
us|[laughing nervously] Portugal? What are you doing in America?|cam:usa; us@L:happy; pt@R:big
pt|[offended] What are YOU doing on my beach?|cam:ptbeach; pt@C:angry; +beach_with_umbrella@420,330,230; +crab@1560,760,120 act=hop
us|Your... beach?|cam:usa; us@BC:dot
fr|[flat, bored] Non.|cam:fr; fr@R:flat in=r
us|Who is THAT?|cam:fr; us@L:big; fr@R:flat
pt|That is France. He just says that.|cam:pt; pt@C:smug; fr@1650,330,120:flat
us|[panicking] Why is France HERE?|cam:usa; us@BC:big act=shake; !lines
gb|[weary, sighing] Oh, you have got to be joking.|cam:gb; gb@C:flat in=up; +teacup_without_handle@1450,720,170
us|Is that... Britain?|cam:gb; us@L:dot; gb@R:flat
gb|[posh, bitter] Two hundred and fifty years. I had two hundred and fifty lovely, quiet years.|cam:gb; gb@C:smug; *cal:1776@1500,360 || cam:gb; gb@BC:sad; !sepia
us|[screaming] WHERE AM I?|cam:usa; us@BC:big act=shake; !burst || cam:atl; !zoomout; us@760,560,120:big act=shake; pt@1270,560,60:dot; es@1390,540,60:dot act=hop; fr@1430,400,60:flat
N|This morning, the United States was not where everybody left it.|cam:atlwide; *slide:0
N|Nobody knows how. Nobody knows why. It slid five thousand kilometers across the Atlantic, and parked against Europe.|cam:atlwide; *slide:in; +red_question_mark@700,300,130 in=pop || cam:atlwide; *slide:go; "5,000 KM"@960,250,110,y || cam:iber; !thud; pt@1010,640,120:squash act=shiver; es@1300,600,130:big act=hop; fr@1420,330,120:flat; us@430,520,200:sleep; +zzz@640,260,90
de|[strict] You parked crooked.|cam:iber; de@R:flat; +triangular_ruler@1080,420,200; us@L:big
us|[defensive] I was ASLEEP!|cam:usa; us@C:angry act=hop
#2
N|New York now stares at Portugal. Boston is poking Spain in the ribs. And Florida stopped right next to Africa.|cam:nyc; +statue_of_liberty@760,520,330 in=up; pt@1420,620,190:dot || cam:boston; es@1350,560,250:big act=poke; +backhand_index_pointing_left@860,570,230 act=poke flip || cam:florida; +crocodile@820,560,260 in=l; ma@1450,640,190:big
ma|[suspicious] What is that?|cam:florida; ma@C:flat
us|That's Florida.|cam:florida; us@L:happy; +crocodile@1000,770,190; ma@R:flat
ma|[firmly] Take it back.|cam:florida; ma@BC:flat
N|Only the forty-eight states that touch each other made the trip.|cam:usa; "48 STATES"@960,560,170,y; +check_mark_button@960,760,150 in=pop
ak|[small, distant voice] Hello? Guys?|cam:alaska; ak@960,620,170:dot; +snowflake@600,300,90; +snowflake@1350,260,70
N|Sorry, Alaska.|cam:alaskawide; ak@960,560,70:dot
N|Which leaves one big question. What's in the hole?|cam:hole; "?"@960,620,360,w || cam:hole; +dolphin@760,560,190 act=hop; +sailboat@1230,600,170; +spouting_whale@1000,720,120 in=up
ca|[cheerful] Morning, neighbor! Cold one tod... oh.|cam:ca; ca@C:happy in=r || cam:hole; ca@960,250,190:big
ca|[worried] Where's the downstairs guy?|cam:hole; ca@960,250,190:big act=peek
N|Water. Two thousand kilometers of it.|cam:hole; +water_wave@960,560,200; "2,000 KM"@960,800,100,y || cam:hole; +spouting_whale@1100,600,220 in=up
mx|[shouting from far away] Hola?|cam:mx; mx@960,680,240:big; +megaphone@1400,620,170 fr
ca|[shouting from far away] Hello!|cam:ca; ca@960,420,240:happy act=hop
mx|Who is that?|cam:hole; mx@960,790,130:flat; ca@960,200,130:happy act=hop
ca|It's Canada!|cam:ca; ca@C:happy
mx|[amazed] You're REAL?|cam:mx; mx@BC:big; !burst
ca|[realizing, thrilled] Wait. I have a beach. I HAVE A BEACH!|cam:cabeach; ca@C:dot || cam:cabeach; ca@BC:happy act=hop; +palm_tree@300,480,330; +sun@1620,230,240; !lines
N|Two thirds of Canadians live within a hundred kilometers of that border. This morning, all of them woke up with an ocean view.|cam:cabeach; ca@520,600,190:happy; ca@960,600,190:happy; ca@1400,600,190:happy; "2 OUT OF 3"@960,150,120,y || cam:cabeach; +house@420,560,220; +house@760,560,220; +house@1100,560,220; +house@1440,560,220; "OCEAN VIEW"@960,260,120,w
mx|[calling] Is the water warm?|cam:mx; mx@C:happy; +coconut@1450,700,150
ca|[teeth chattering] It's l-lovely, eh!|cam:ca; ca@C:squint act=shiver; !frost; +ice@1420,700,170
#3
N|Meanwhile, Europe did what every neighborhood does when somebody new moves in. It opened the group chat.|cam:eu; it@430,640,170:flat; de@800,640,170:flat; es@1170,640,170:flat; fr@1540,640,170:flat; +mobile_phone@960,320,180 in=pop || cam:eu; *chat:0
it|[annoyed] Who put America in the group?|cam:it; *chat:1; it@430,620,250:angry
pt|He is ON me! I had to!|cam:iber; pt@C:squash act=shiver; us@960,250,330:happy
es|[suspicious] Does he eat dinner at six?|cam:es; es@C:flat; +alarm_clock@1480,480,210
N|He does.|cam:usa; us@C:happy; +fork_and_knife_with_plate@1500,720,230 fr; "6:00 PM"@1540,420,90,y
es|[horrified whisper] Dios mío.|cam:es; es@BC:dot; !dark
de|[official] Welcome. Rule one. No noise on Sunday. Rule two. Five different bins.|cam:de; de@L:flat; *sign:NO NOISE ON SUNDAY@1330,480,560 || cam:de; de@430,560,220:flat; *bins@1200,640
us|Got it. Is there a rule three?|cam:de; us@L:happy; de@R:flat
de|There are ninety-four rules.|cam:de; de@C:flat; *scroll@1450,600
pt|[polite, worried] Small question. Has anybody seen my islands?|cam:pt; pt@C:sad act=look; +desert_island@1480,360,200 ghost
N|The Azores. Nine Portuguese islands in the middle of the Atlantic. Exactly where he parked.|cam:azores; *azores:out; "9 ISLANDS"@960,240,110,y || cam:azores; *azores:in; !thud
us|[embarrassed] Uh. Found them. They're in Illinois.|cam:illinois; us@L:flat; +desert_island@1330,560,300 act=hop; +ear_of_corn@1120,800,150; +ear_of_corn@1560,800,150
pt|[shocked] My grandmother lives there!|cam:pt; pt@BC:big act=shake; !lines
us|She lives in Illinois now.|cam:illinois; us@C:happy; +ear_of_corn@420,760,190; +ear_of_corn@1500,760,190; +old_woman@1560,350,170
N|And here's the thing about the new neighbor. He is big. Almost as big as all of Europe put together.|cam:usa; us@BC:happy || cam:sizecmp; *size
us|So, which one of you is the biggest? You know, in the EU?|cam:eu; us@960,420,280:happy; it@350,760,140:flat; de@700,800,140:flat; es@1220,800,140:flat; pt@1570,760,140:flat
fr|[proud] Moi.|cam:fr; fr@C:smug in=up; +sparkles@1400,300,170
us|[cheerful] Oh, cute! I have one STATE bigger than you.|cam:texas; us@L:happy; *state:TX@1350,560,330; fr@1350,850,110:flat
fr|[flat] Non.|cam:fr; fr@BC:flat
N|Texas. And yes, it is.|cam:sizecmp; *txfr
lu|[tiny, high, enthusiastic voice] Hello! I am Luxembourg!|cam:lu; lu@960,760,90:happy act=hop
us|[adoring] Aww. Is that a parking lot?|cam:lu; us@620,480,380:happy; lu@1400,820,80:big; +P_button@1400,560,150
lu|[offended] That is my whole country!|cam:lu; lu@C:angry act=hop
us|I have a RANCH bigger than you.|cam:texas; us@L:happy; +cow_face@1360,480,260; +cactus@1650,700,200
N|He really does. King Ranch, in Texas. Bigger than Luxembourg.|cam:texas; *ranch
lu|[smug] Yes. But all my trains are free.|cam:lu; lu@L:smug; +tram@1330,600,330 in=r; "FREE"@1330,340,120,y
us|Free? ... What's a train?|cam:usa; us@C:big || cam:usa; us@BC:flat act=tilt
#4
es|[cool, confident] Get in.|cam:es; es@C:smug hat=shades; +high_speed_train@1480,760,340 in=l fr
N|Three hundred kilometers an hour.|cam:iber; *train; "300 KM/H"@960,240,130,y
us|[screaming] AAAAAAH!|cam:iber; us@BC:big act=shake; !lines; !speed
us|[breathless, amazed] That was TWO HOURS? That's my drive to WORK!|cam:es; us@C:big; +high_speed_train@1500,820,280 || cam:usa; us@L:happy; +automobile@1330,640,300; +vertical_traffic_light@1660,480,240
N|In Texas, you can drive all day and still be in Texas.|cam:texas; +automobile@700,640,260 act=drive; +cactus@1500,560,220; +sun@1600,230,180 || cam:texas; +automobile@1000,640,260 act=drive; +cactus@400,560,220; +full_moon@1600,230,150; !night
N|In Europe, you can have breakfast in Belgium, a snack in Luxembourg, lunch in Germany, and dinner in France.|cam:be; *route; us@700,600,190:happy; +waffle@1250,560,260 in=pop || cam:lu; *route; us@700,600,190:happy; +cheese_wedge@1250,560,240 in=pop || cam:de; *route; us@700,600,190:happy; +pretzel@1250,560,260 in=pop || cam:fr; *route; us@700,600,190:happy; +croissant@1250,560,260 in=pop
us|[full, happy] I did all four. It was one lunch.|cam:eu; us@C:happy hat=napkin; +waffle@420,820,170; +cheese_wedge@640,870,150; +pretzel@1290,870,170; +croissant@1510,820,170
N|Until he met the roundabout.|cam:fr; *round:0; "DAY 1"@960,150,100,y
us|[driving, stressed] How do I get OUT?|cam:fr; *round:1; "DAY 2"@960,150,100,y
fr|[calm] You do not. You live there now.|cam:fr; *round:2; fr@1500,480,230:smug; "DAY 5"@620,150,100,y
us|[tired] Water, please. With ice.|cam:cafe; us@L:sad; fr@R:flat hat=waiter; *table
fr|[scandalized] With... what?|cam:cafe; fr@BC:big hat=waiter; !zoomin
it|[whispering] Is he sick?|cam:cafe; it@560,640,250:dot; es@1360,640,250:dot
us|And a free refill.|cam:cafe; us@C:happy; +cup_with_straw@1420,600,260
fr|[shouting] NON!|cam:cafe; fr@BC:angry act=shake hat=waiter; !burst
us|Okay. How much is the water?|cam:cafe; us@L:flat; +bottle_with_popping_cork@960,640,1; fr@R:flat hat=waiter; *table
fr|Four euros.|cam:cafe; fr@C:smug hat=waiter; "4 €"@1580,420,170,y
us|And the bathroom?|cam:cafe; us@C:squint act=shiver; +toilet@1450,640,230
fr|One euro.|cam:cafe; fr@C:smug hat=waiter; "1 €"@1580,420,170,y
us|So you charge me to put it in... AND to take it out?|cam:cafe; us@L:flat; "4 €"@1200,420,130,y; "+ 1 €"@1550,420,130,y || cam:cafe; us@BC:big
fr|[very satisfied] Oui.|cam:cafe; fr@BC:happy hat=waiter
N|Mark the calendar. That was the first yes.|cam:cafe; *cal:YES!@960,540; +party_popper@500,700,200; +party_popper@1420,700,200 flip
#5
us|Hey! How are you?|cam:de; us@L:happy; de@R:flat
de|[sincere, matter of fact] Since you ask. My back has hurt since Monday. My neighbor parks badly. And I have doubts about my carpet.|cam:de; de@C:flat; +bone@1470,380,170 || cam:iber; de@560,560,230:angry; us@1300,600,300:happy || cam:de; de@C:sad; *rug@960,900
us|[awkward] I was... just saying hi.|cam:de; us@C:dot
de|Then say hi.|cam:de; de@BC:flat
us|[loud, friendly] Hey, neighbor! How are ya!|cam:fi; us@L:happy act=hop; fi@1560,640,190:flat
fi|[whispering, terrified] Why is he looking at me?|cam:fi; fi@C:dot act=shiver
N|Finland. Voted the happiest country on Earth, nine years in a row. As long as nobody stands next to it.|cam:fi; fi@C:happy; +trophy@1430,480,230 in=pop; "9 IN A ROW"@420,250,90,y || cam:fi; fi@R:happy; us@200,640,270:happy in=l || cam:fi; fi@1900,640,190:dot in=r; us@700,640,270:flat
us|Anyway! Check out this building! It is a HUNDRED years old!|cam:usa; us@L:happy; +office_building@1330,500,420 in=up; "1926"@1330,820,90,y
it|[unimpressed] My oven is older than that.|cam:it; it@L:flat; *oven@1330,600
gb|My favorite pub is older than YOU.|cam:gb; gb@L:smug; +beer_mug@1330,560,300
gr|[old, proud] My cheese is older than all of you.|cam:gr; gr@L:flat; +classical_building@1370,430,330; +cheese_wedge@1370,760,190
us|[determined] Fine. I'll make dinner. Pizza!|cam:it; us@C:happy hat=chef; +pizza@1450,640,1
it|[moved] Finally. A man of culture.|cam:it; it@C:happy hat=chef; +sparkles@1450,320,150
N|He opened the box.|cam:it; *pizza; !zoomin
it|[gasping in horror] Is that... PINEAPPLE?|cam:it; it@BC:big; !dark; +pineapple@1650,240,200 || cam:it; it@C:big act=faint
us|[panicking] That wasn't me! Canada invented it!|cam:usa; us@C:big act=shake; +pineapple@1450,620,220
N|True, by the way. Ontario, 1962.|cam:ontario; +pizza@760,560,280; +pineapple@1150,560,260; "1962"@960,240,130,y
ca|[from far away] Sorry!|cam:atlwide2; ca@330,300,130:sad; +love_letter@760,430,120
us|Okay, truce. Who wants to watch FOOTBALL?|cam:eu; us@C:happy; +television@1500,560,300
es|[excited] YES!|cam:eu; es@C:happy act=hop; de@330,680,200:happy act=hop; it@1590,680,200:happy act=hop; !lines
gb|[confused] What... is that?|cam:eu; gb@L:dot; +american_football@1330,600,280 act=spin
us|Football!|cam:eu; us@C:happy; +american_football@1430,700,220
gb|[baffled] You are HOLDING it.|cam:gb; gb@C:angry; +american_football@1480,420,170; +raised_hand@1480,640,170
us|Right. The kicking one is soccer.|cam:eu; us@L:happy; +soccer_ball@1330,600,280 act=roll
gb|[furious, quiet] Don't you dare.|cam:gb; gb@BC:angry; !dark
N|Awkward fact. Soccer is a British word. Students in Oxford came up with it, back in the eighteen hundreds.|cam:gb; +soccer_ball@760,560,260; "SOCCER"@1240,600,130,w; *stamp:MADE IN BRITAIN@1240,740 || cam:gb; gb@700,640,220:happy hat=grad; +books@1250,640,280; "1800s"@1250,320,110,y
us|[outraged] YOU named it?|cam:gb; us@BC:big act=hop
gb|[embarrassed] We do not talk about that.|cam:gb; gb@C:smug act=look; +teacup_without_handle@1450,720,170
#6
us|Party at my place! Seven, four! Everybody come!|cam:usa; us@C:happy; +sparkles@420,300,260; +sparkles@1520,300,260; !night || cam:usa; *invite
N|Seven, slash, four. In America, that means the Fourth of July. In Europe, that means the seventh of April.|cam:usa; us@430,640,190:happy; *cal:JUL 4@1000,520 || cam:eu; *cal:APR 7@960,520; de@330,680,170:flat; es@1590,680,170:happy
es|[cheering] Happy birthday!|cam:usa; es@960,560,230:happy act=hop hat=party; it@430,640,210:happy hat=party; de@1490,640,210:flat hat=party; +wrapped_gift@700,860,170; +wrapped_gift@1230,860,170
us|[sleepy, shocked] It's APRIL!|cam:usa; us@BC:big hat=sleep
de|We are exactly on time.|cam:usa; de@C:smug hat=party; +alarm_clock@1470,440,190
N|And he did not come alone.|cam:usa; !dark; +tornado@960,480,1 || cam:usa; *kevin@960,480,420
pt|[scared] What is THAT?|cam:iber; pt@L:big act=shiver; *kevin@1350,520,380
us|[proud] Oh, that's Kevin.|cam:usa; us@L:happy; *kevin@1350,520,380
pt|What is a KEVIN?|cam:pt; pt@BC:big
us|He's a tornado. I get about twelve hundred of them a year.|cam:usa; us@960,720,215:happy; *kevin@350,600,300; *kevin@1570,600,300; "1,200 A YEAR"@960,170,110,y
es|[nervous] Does he bite?|cam:es; es@L:dot; *kevin@1350,520,330
us|Only barns.|cam:usa; us@L:smug; *kevin@1350,500,330; +hut@1350,820,190
gb|[shouting] My HAT!|cam:gb; gb@C:big hat=-; *kevin@1450,460,330; *flyhat@1450,280
de|[devastated] My BINS!|cam:de; de@BC:big act=shake; *binsfly
N|Then came summer. Nine out of ten American homes have air conditioning. In Europe, it's about two out of ten.|cam:eu; +sun@960,430,420 in=pop; !heat || cam:usa; *ac:9 || cam:eu; *ac:2
es|[melting, dying] I am... soup.|cam:es; es@C:melt; +sun@1620,220,220; !heat
us|[confused, whispering] Why is everybody in my living room?|cam:usa; us@960,480,190:dot; *room; it@300,690,170:sleep; fr@630,740,170:sleep; pt@1290,740,170:sleep; gr@1620,690,170:sleep
it|[shushing] Shhh. It is twenty degrees in here.|cam:usa; *room; it@C:happy; "20°"@1500,330,150,y
fr|[dreamy] I live here now.|cam:usa; *room; fr@C:sleep hat=blanket
N|He called it hosting. They called it moving in.|cam:usa; *room; us@960,500,230:happy; fr@320,690,170:sleep; it@630,750,170:sleep; pt@1290,750,170:sleep; es@1600,690,170:happy
#7
us|[inspired] You know what? I love it here. I'm joining the EU!|cam:eu; us@BC:happy; *eustars
N|There is a waiting room.|cam:tr; *wait; "WAITING ROOM"@960,200,90,w
us|[optimistic] Number two? That's not bad. Who's number one?|cam:tr; *wait; us@L:happy; *ticket:2@1330,560
tr|[ancient, tired] I applied in nineteen eighty-seven.|cam:tr; *wait; tr@C:flat; *web; *ticket:1@1500,620
us|[worried] ... How long does this take?|cam:tr; *wait; us@BC:dot
tr|Do you play cards?|cam:tr; *wait; tr@L:happy; *web; +joker@1330,600,240
us|Fine. Then I'm singing at Eurovision!|cam:eu; *stage; us@C:happy; +microphone@1330,560,220
de|You are not even European.|cam:de; de@C:flat
au|[cheerful] G'day!|cam:eu; *stage; au@C:happy in=up
us|[shouting] Why is AUSTRALIA here?|cam:eu; *stage; us@BC:big act=shake
N|Honestly, nobody remembers. He's been coming since 2015.|cam:eu; *stage; au@C:happy hat=shades; "SINCE 2015"@960,210,100,y
us|[singing badly, dramatic] FREEEEDOM!|cam:eu; *stage; us@C:happy hat=star; +eagle@430,330,260 in=l; +sparkles@1500,280,280; !lines
N|Zero points.|cam:eu; *stage; us@C:dot hat=star; "0"@1460,560,420,y
gb|[suddenly warm] Zero? Welcome to the club, son.|cam:eu; *stage; gb@R:happy; us@L:sad hat=star
N|In 2021, Britain scored exactly the same.|cam:eu; *stage; gb@L:sad; "2021"@1330,350,110,w; "0"@1330,720,300,y
N|And then... came August.|cam:usa; *cal:AUG 1@960,540; !zoomin
us|[cheerful] Morning, everybody!|cam:eu; us@C:happy
us|[uneasy] ... Everybody?|cam:euempty; us@960,620,120:big; +wind_face@350,350,150
us|Italy? Spain? ... Kevin?|cam:it; us@520,660,190:big act=look; *sign:CLOSED@1330,480,520 || cam:es; us@520,660,190:big act=look; *sign:CLOSED@1330,480,520 || cam:usa; us@520,660,190:sad; *kevin@1330,540,330; +sunglasses@1330,360,190
us|France! Where ARE you?|cam:usa; us@L:big; +telephone_receiver@900,560,190; *split
fr|[relaxed, on the phone] The beach.|cam:frbeach; fr@C:flat hat=shades; +beach_with_umbrella@1500,430,330; +tropical_drink@480,680,180
us|Until WHEN?|cam:usa; us@BC:big; +telephone_receiver@1560,640,190
fr|September.|cam:frbeach; fr@BC:smug hat=shades
us|You're ALLOWED to do that?|cam:usa; us@C:big act=hop; +telephone_receiver@1450,620,190
N|In the EU, the law says at least four weeks of paid vacation. In the US, the law says...|cam:eu; "4 WEEKS"@960,560,220,y; +beach_with_umbrella@960,780,200 || cam:usa; us@430,620,200:happy; "..."@1200,600,260,w
N|Zero.|cam:usa; "0"@960,740,520,y; !zoomin
de|[concerned] Zero... weeks?|cam:eu; de@C:big; fr@330,680,180:big; it@1590,680,180:big
us|[defensive] I mean, some of us get ten days!|cam:usa; us@C:flat
it|[whispering] Is he okay?|cam:eu; it@L:sad; es@R:sad
es|[gently] Blink twice if you need help.|cam:eu; es@C:sad
N|He blinked twice.|cam:usa; us@BC:big blink=2
#8
N|So they gave him his first real vacation.|cam:frbeach; us@C:flat hat=shades; *deck; +sun@1620,220,200; +beach_with_umbrella@330,480,330
us|[stiff, nervous] Okay. What do I do now?|cam:frbeach; us@C:squint act=shiver; *deck
es|Nothing.|cam:frbeach; es@C:sleep hat=shades; +tropical_drink@1450,680,190
us|For how long?|cam:frbeach; us@C:squint; *deck
es|[soothing] Shhhh.|cam:frbeach; es@BC:sleep hat=shades
us|[whispering, desperate] Can I check ONE email?|cam:frbeach; us@C:big; +e_mail@1450,560,220 act=shiver
es|[shouting] NO!|cam:frbeach; es@BC:angry; !burst
us|[slowly melting into bliss] Oh. ... OH. This is GOOD.|cam:frbeach; us@C:dot; *deck || cam:frbeach; us@BC:happy hat=shades; !lines
N|Back home, the old neighbors tried to move on.|cam:hole; ca@960,270,130:flat; mx@960,780,130:flat; +sailboat@480,560,170 || cam:holesea; *boat2; ca@620,560,190:flat; mx@1300,560,190:flat
ca|[awkward] So... you like hockey?|cam:holesea; *boat2; ca@620,560,190:happy; mx@1300,560,190:flat; +ice_hockey@960,190,170
mx|[awkward] You like forty degrees?|cam:holesea; *boat2; ca@620,560,190:squint; mx@1300,560,190:happy; +hot_pepper@960,190,170
ca|[sad] ... He was kind of the thing we had in common.|cam:holesea; *boat2; ca@620,560,190:sad; mx@1300,560,190:sad
N|It wasn't just feelings, either. Both of them sell most of their exports to one single customer.|cam:hole; *ships; "1 CUSTOMER"@960,150,110,y || cam:hole; *ships; us@960,560,240:flat ghost
mx|[overwhelmed] I have so. Many. Avocados.|cam:mx; *avos; mx@C:dot
ca|[shy, proud] So I made this.|cam:ca; ca@L:happy; *cartel@1330,620,270 in=pop
mx|Is that... cardboard?|cam:holesea; mx@C:flat
ca|I drew the eyes myself.|cam:holesea; ca@L:smug; *cartel@1330,620,270; +crayon@980,800,130
mx|[tearing up] It looks just like him.|cam:holesea; mx@BC:cry
ca|[screaming] NOOO!|cam:holesea; ca@L:big act=shake; *cartelfly || cam:holesea; ca@620,640,230:cry; mx@1300,640,230:cry; *cartelfly2
#9
N|But there was a much bigger problem. And nobody noticed it, because it was underwater.|cam:atlwide; !dark; !zoomin || cam:gulf; *flow:0; !dark
N|The Gulf Stream. A giant river of warm water that crosses the Atlantic, and helps keep western Europe mild.|cam:gulf; *flow:0; "GULF STREAM"@960,200,110,w || cam:gulf; *flow:1; gb@1330,330,110:happy; fr@1450,500,110:happy
N|London sits farther north than Calgary, in Canada. It just doesn't feel like it, because the ocean is the heater.|cam:lat; *lat || cam:gb; gb@C:happy; +hot_springs@1450,520,230; +umbrella_with_rain_drops@450,500,200
N|And now, there was a country parked on the heater.|cam:gulf; *flow:2; us@880,560,190:happy
pt|[uneasy] Is it... snowing? In Lisbon?|cam:pt; pt@C:big; !snow
gb|[grave] My tea. It is a solid.|cam:gb; gb@L:dot; *icetea@1330,600; !snow; !frost
es|[whimpering] There is ice on my siesta.|cam:es; es@C:squint act=shiver hat=snow; !snow; !frost
fr|[freezing] Non. Non. NON.|cam:fr; fr@C:flat hat=snow; !snow || cam:fr; fr@BC:angry hat=snow act=shake; !snow; !frost
de|[outraged] Forty centimeters of snow. On a SUNDAY!|cam:de; de@C:angry hat=snow; +snowman@1480,620,260; !snow; *cal:SUNDAY@420,420
us|[comfortable] Huh. Feels like Minnesota.|cam:usa; us@C:happy; !snow; +hot_beverage@1420,720,170
us|... What?|cam:eusnow; us@960,540,190:dot; pt@330,640,170:angry; fr@600,840,170:angry; de@1320,840,170:angry; gb@1590,640,170:angry; !snow
it|[shouting] It is YOU!|cam:it; it@BC:angry hat=snow act=shake; !burst
us|[helpful] I can scoot over!|cam:usa; us@C:happy; !snow
pt|[in pain] OW! OW! OW!|cam:iber; *scoot; pt@R:squash act=shake; us@600,560,340:happy
#10
N|So they held an emergency meeting.|cam:eusnow; *desk; de@960,470,190:flat; it@560,500,160:flat; fr@1360,500,160:flat; gb@250,560,150:flat; es@1670,560,150:flat; !snow
de|I have a plan. It has ninety-four steps.|cam:eusnow; *desk; de@C:smug; *scroll@1450,520
it|We cut a hole in him!|cam:eusnow; *desk; it@C:happy hat=chef; +carpentry_saw@1450,500,230
us|[alarmed] We do NOT cut a hole in him!|cam:usa; us@BC:big act=shake
us|Switzerland! Help me out!|cam:eusnow; us@L:big; ch@R:flat
ch|[perfectly calm] I have no opinion.|cam:ch; ch@C:flat; +mount_fuji@430,480,1; +snow_capped_mountain@420,470,300
fi|[quietly] He could... go home.|cam:eusnow; fi@960,640,170:dot; !snow || cam:eusnow; fi@C:sad; !snow
N|And for the first time all year, the group chat went quiet.|cam:eusnow; *chat:2; !snow
us|[softly, sad] Yeah. ... I could go home.|cam:usa; us@C:sad; !snow
gb|[pretending not to care] Well. Good riddance. ... Did you pack a sweater?|cam:gb; gb@C:smug; !snow || cam:gb; gb@BC:cry; +scarf@1560,680,230; !snow
fr|[quietly] Here. For the road.|cam:fr; fr@L:sad; +baguette_bread@1200,620,330 in=l; us@1640,620,200:big
us|How much?|cam:fr; us@C:flat; +baguette_bread@1450,720,260
fr|[struggling to say it] It is... free.|cam:fr; fr@BC:cry; !zoomin
it|[gasping] FREE?|cam:eu; it@C:big; es@350,680,190:big; gb@1580,680,190:big; !burst
de|[choking up] And the bins?|cam:de; de@C:sad; *bins@1450,760
us|Five. ... I know.|cam:de; us@C:happy; *bins@1500,760
de|[crying] He KNOWS!|cam:de; de@BC:cry act=shake
tr|I will hold your place in line.|cam:tr; *wait; tr@C:happy; *web; *ticket:2@1470,560
pt|And my islands?|cam:pt; pt@C:flat; +desert_island@1470,360,200 ghost
us|Right! Your islands. Here you go.|cam:illinois; us@L:happy; +desert_island@1330,600,300 in=l
pt|[counting] ... seven, eight. There are EIGHT.|cam:azores; pt@430,560,210:flat; *isl8 || cam:pt; pt@BC:big
us|Would you look at the time!|cam:usa; us@C:happy act=look; +alarm_clock@1460,480,200
#11
N|The plan was simple. Everybody pushes.|cam:iber; *push:0; es@1330,640,130:angry; fr@1500,420,130:angry; de@1720,480,130:angry; pt@1180,760,130:angry; it@1720,760,130:angry
es|[straining] PUSH!|cam:es; es@BC:angry act=shake; !lines
lu|[tiny voice, straining] I'm helping!|cam:lu; lu@960,700,130:angry act=shake
N|Eight million square kilometers. He did not move an inch.|cam:usa; *weight || cam:iber; *push:0; es@1330,640,130:sad; fr@1500,420,130:sad; de@1720,480,130:sad; pt@1180,760,130:sad; it@1720,760,130:sad
us|[shouting heroically] KEVIN!|cam:usa; us@BC:happy act=hop; !burst
N|Good boy, Kevin.|cam:iber; *push:1; !lines || cam:atlwide; *slide:back
us|[whooping] WOOOOO-HOOO!|cam:atlwide; *slide:back; us@700,500,220:happy act=spin; !speed
N|And just like that, the United States was back exactly where everybody left it.|cam:home; *slide:home; !thud || cam:home; *slide:home; +check_mark_button@960,560,260 in=pop
ca|[overjoyed] You're BACK!|cam:homez; us@1220,640,270:happy; ca@480,650,230:happy act=hop
mx|[overjoyed] Avocados! Take them! Take ALL of them!|cam:homez; *avos; mx@C:happy act=hop
us|I missed you guys.|cam:homez; us@960,660,200:happy; ca@430,660,200:happy; mx@1490,660,200:happy; +red_heart@960,190,120 in=pop
ca|Did you change?|cam:homez; ca@L:flat; us@R:happy
us|I take August off now.|cam:homez; us@C:happy hat=shades; +tropical_drink@1430,720,180
mx|You WHAT?|cam:homez; mx@BC:big
us|And that goes in the yellow bin.|cam:homez; us@L:smug; *bins@1300,700
ak|[small, distant voice] Guys? ... Did something happen?|cam:alaskawide; ak@960,560,70:dot || cam:alaska; ak@960,620,170:dot
N|Back in Europe, the snow melted. The heater was on. Everything was finally back to normal.|cam:eubye; +sun@1560,230,220; gb@330,620,180:happy; fr@740,680,180:flat; de@1160,680,180:happy; it@1560,680,180:happy
gb|Ahh. It is a liquid.|cam:gb; gb@C:happy; +hot_beverage@1430,720,200
de|It is very quiet.|cam:de; de@C:flat
it|TOO quiet.|cam:it; it@C:sad
fr|[sadly] ... Non.|cam:fr; fr@C:sad; +baguette_bread@1450,720,1
es|[confused] Wait. Why do I have a new beach?|cam:eshole; es@C:big; +beach_with_umbrella@420,420,260
it|What new beach?|cam:it; it@C:flat
es|On the left. Where Portugal goes.|cam:eshole; "PORTUGAL"@520,620,80,w; es@1300,560,200:big
de|[slowly] ... Where IS Portugal?|cam:eshole; de@BC:dot; !dark; !zoomin
us|[yawning] Good morning, Canada.|cam:usahome; us@C:sleep; +zzz@1330,250,110; !dawn
pt|[cheerful] Bom dia!|cam:usahome; us@L:big; pt@R:happy in=pop
us|[screaming] AAAAAH!|cam:usahome; us@BC:big act=shake; !burst
N|So... who should move next?|cam:final; *final
`;
export const LIN=[];let ac=0;for(const l of RAW.trim().split('\n')){if(l[0]=='#'){ac=+l.slice(1);continue}const i=l.indexOf('|'),j=l.indexOf('|',i+1);
 const sp=l.slice(0,i),tx=l.slice(i+1,j),sh=l.slice(j+1).split('||').map(s=>s.trim());LIN.push({id:LIN.length,ac,sp,tx,cap:tx.replace(/\[[^\]]*\]\s*/g,'').trim(),sh})}
if(process.argv[2]=='info'){const w=LIN.map(l=>l.cap.split(/\s+/).length).reduce((a,b)=>a+b);console.log('lineas',LIN.length,'palabras',w,'planos',LIN.reduce((a,l)=>a+l.sh.length,0));const S={};for(const l of LIN)(S[l.ac]??=[]).push(l);for(const a in S)console.log(a,S[a].length,S[a].map(l=>l.cap.length).reduce((x,y)=>x+y));console.log([...new Set(LIN.map(l=>l.sp))].join(' '));
 const ic=new Set();for(const l of LIN)for(const s of l.sh)for(const m of s.matchAll(/\+(\w+)@/g))ic.add(m[1]);console.log([...ic].join(' '));const st=new Set();for(const l of LIN)for(const s of l.sh)for(const m of s.matchAll(/\*(\w+)/g))st.add(m[1]);console.log('ESP',[...st].join(' '));const c=new Set();for(const l of LIN)for(const s of l.sh)for(const m of s.matchAll(/cam:(\w+)/g))c.add(m[1]);console.log('CAM',[...c].join(' '));const h=new Set();for(const l of LIN)for(const s of l.sh)for(const m of s.matchAll(/hat=(\S+)/g))h.add(m[1]);console.log('HAT',[...h].join(' '))}
