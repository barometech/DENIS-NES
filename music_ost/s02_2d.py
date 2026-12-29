"""Location 2, side-scroller: the off-beat hook on straight sixteenths, a call-and-response chorus, a half-tone lift."""
from ost import Song
from t2 import *
F=Form(); ch='Dm Dm Dm C G Dm A# A7'
f1=d('K . H K S . H K . K H K S . H O'); f2=d('K . H K S . H K . K S K S G H G'); fc=d('C . H K S . H K . K H K S . H O'); ff=d('K K S K K S K K S S T T U U V V'); df=d('K H S H K H S K K H S H K S S S')
hk=m('D4 1 . 1 D4 1 . 1 F4 1 . 1 D4 1 G4 1 . 1 ~G#4 1 A4 1 . 1 C5 1 . 1 A4 1 . 1 | D4 1 . 1 D4 1 . 1 F4 1 . 1 D4 1 C5 1 . 1 ~B4 1 A4 1 . 1 G4 1 . 1 F4 1 . 1')
F.add('вступление',(hk*2,'chug'),([tr(x,-12) for x in hk]*2,'pow'),[r('0 . 0 . 3 . 0 5 . ~6 7 . 10 . 7 .','D2'),r('0 . 0 . 3 . 0 10 . ~9 7 . 5 . 3 .','D2')]*2,[d('X . H . X . H X . X H . X . X .'),d('X . H . X . H X . X S . S . S S'),fc,ff])
F.add('тема',(A,'brass'),(runs(ch,'A3','0120120120120132'),'pluck'),bass(ch,WLK,'A1'),[fc,f1,f1,f2,fc,f1,f2,ff])
w=m('''F5 2 F5 1 G5 1 . 1 A5 3 D6 4 C6 2 A5 2 | . 8 G5 1 A5 1 G5 1 E5 1 C5 4 | G5 2 G5 1 A5 1 . 1 B5 3 D6 4 B5 2 G5 2 | . 8 A5 1 C6 1 A5 1 G5 1 E5 4
F5 2 F5 1 G5 1 . 1 A5 3 D6 4 E6 2 F6 2 | E6 6 C6 2 G5 4 C6 4 | D6 3 C6 3 A#5 2 A5 3 G5 3 F5 2 | E5 4 A5 4 C#6 4 E6 4''')
an=m('''. 16 | C4 1 E4 1 G4 1 C5 1 E5 1 . 11 | . 16 | A3 1 C4 1 E4 1 A4 1 C5 1 . 11 | . 16 | . 4 E4 1 G4 1 C5 1 E5 1 . 4 G4 1 C5 1 E5 1 G5 1 | A#3 1 D4 1 F4 1 A#4 1 D5 1 A#4 1 F4 1 D4 1 A#3 1 D4 1 F4 1 A#4 1 D5 1 F5 1 D5 1 A#4 1 | A4 1 C#5 1 E5 1 A4 1 C#5 1 E5 1 A4 1 C#5 1 E5 1 A4 1 C#5 1 E5 1 A4 1 C#5 1 E5 1 G5 1''')
ck='Dm C G Am Dm C A# A7'; cp=comp(ck,'A3','x..x..x.x..x..x.'); mix=[cp[0][i] if i in(0,2,4) else an[i] for i in range(8)]; mi=[cp[1][i] if i in(0,2,4) else 'bell' if i<6 else 'pluck' for i in range(8)]
F.add('перекличка',(w,'lead'),(mix,mi),bass(ck,[GAL,GAL,GAL,GAL,GAL,OCT,OCT,PMP],'A1'),[fc,df,f1,df,fc,df,df,ff])
F.add('срыв',(m('D5 1 F5 1 G5 1 ~G#5 1 . 4 D5 1 F5 1 G5 1 ~G#5 1 ~A5 4 | . 4 C6 1 A5 1 G5 1 F5 1 . 4 D5 1 C5 1 A4 1 C5 1 | D#5 1 F#5 1 G#5 1 ~A5 1 . 4 D#5 1 F#5 1 G#5 1 ~A5 1 ~A#5 4 | . 4 C#6 1 A#5 1 G#5 1 F#5 1 A#5 2 F5 2 D5 2 A#4 2'),'acid'),([tr(hk[0],-12),tr(hk[1],-12),tr(hk[0],-11),g('A#3 . A#3 . A#3 A#3 . A#3 A#3 . A#3 A#3 A#3 A#3 A#3 A#3')[0]],'pow'),[r('0 . 0 . 3 . 0 5 . ~6 7 . 10 . 7 .','D2'),r('0 . 0 . 3 . 0 10 . ~9 7 . 5 . 3 .','D2'),r('0 . 0 . 3 . 0 5 . ~6 7 . 10 . 7 .','D#2'),r(PMP,'A#1')],[d('A . Z . S . Z A . A Z . S . Z .')]*3+[d('A . A . S . S . A A S S S S S S')])
up='D#m D#m D#m C# G# D#m B A#7'
F.add('тема на полтона выше',([tr(x,1) for x in A],'lead'),([tr(x,1) for x in AH],'harm'),bass(up,[GAL,WLK]*4,'A1'),[fc,df,f1,df,fc,df,f2,ff])
wu=[tr(x,1) for x in w[:6]]+m('D6 3 C6 3 A5 2 F5 3 G5 3 A5 2 | A#5 4 A5 4 G5 4 E5 4'); cu='D#m C# G# A#m D#m C# F A7'
F.add('перекличка выше',(wu,'solo'),(runs(cu,'A3','0123210301232103'),'pluck'),bass(cu,OCT,'A1'),[fc,df,df,f2,fc,df,df,ff])
S=Song('s02_2d',lite(F.b),groove=(6,6),title='Локация 2, 2D'); S.parts=F.p
