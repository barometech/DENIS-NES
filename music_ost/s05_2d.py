from ost import Song
from t5 import *
F=Form(); q1=d('K h H K S h K h K h H K S h H K'); q2=d('K h S h K h S K K h S K S S S G'); qc=d('C h H K S h K h K h H K S h H K'); qf=d('K S S K S S K S S T T U U V V V'); db=d('K H S H K K S H K H S H K K S H'); dc=d('C H S H K K S H K H S H K K S H')
fr=m('''B5 1 A#5 1 B5 1 F#5 1 D5 1 F#5 1 B5 1 D6 1 C#6 1 B5 1 C#6 1 A#5 1 F#5 1 A#5 1 C#6 1 E6 1 | D6 1 C#6 1 D6 1 B5 1 F#5 1 B5 1 D6 1 F#6 1 E6 1 D6 1 E6 1 C#6 1 A#5 1 C#6 1 E6 1 C#6 1''')
F.add('вступление',(fr*2,'lead'),([tr(x,-12) for x in fr]*2,'chug'),[r('0 . 0 0 . 0 0 . -5 . -5 -5 . -5 -5 .','B2'),r('0 . 0 0 . 0 0 . -5 . -5 -5 . -3 -1 .','B2')]*2,[d('X . . X . . X . Y . . Y . . Y .')]*2+[qc,qf])
F.add('тема',(A,'brass'),(runs(AC,'A#3','0120123012301232'),'pluck'),bass(AC,GAL,'A1'),[qc,q1,q1,q2,qc,q1,q1,qf])
C=m('''B5 3 C#6 3 D6 2 F#6 4 D6 4 | C#6 3 B5 3 A5 2 E5 4 A5 4 | B5 3 D6 3 G6 2 F#6 4 D6 4 | C#6 3 D6 3 C#6 2 A#5 4 F#5 4
G5 3 A5 3 B5 2 D6 4 B5 4 | A5 3 B5 3 C#6 2 E6 4 C#6 4 | D6 3 E6 3 F#6 2 G6 4 E6 4 | F#6 6 E6 2 C#6 4 A#5 4''')
CH=m('''F#5 3 F#5 3 B5 2 D6 4 B5 4 | A5 3 E5 3 E5 2 C#5 4 E5 4 | G5 3 B5 3 D6 2 D6 4 B5 4 | A#5 3 A#5 3 A#5 2 F#5 4 C#5 4
D5 3 D5 3 G5 2 B5 4 G5 4 | E5 3 E5 3 A5 2 C#6 4 A5 4 | B5 3 B5 3 D6 2 B5 4 B5 4 | C#6 6 C#6 2 A#5 4 E5 4'''); CC='Bm A G F# G A Em F#'
F.add('полёт',(C,'solo'),(CH,'harm'),bass(CC,T33,'A1'),[dc,db,db,q2,dc,db,db,qf])
iv=[tr(x,0) for x in S1]
F.add('стретта',(iv+[tr(x,3) for x in S1]+m('F#6 2 E6 2 D6 2 C#6 2 D6 2 C#6 2 B5 2 A#5 2 | B5 1 C#6 1 D6 1 E6 1 F#6 1 E6 1 D6 1 C#6 1 A#5 2 C#6 2 E6 2 G6 2'),'acid'),(('ECHO',4),'echo'),[r(PMP,'B1'),r(PMP,'B1'),r(PMP,'D2'),r(PMP,'D2'),r(PMP,'E2'),r(T33,'F#2')],[d('A . H . Z . H . A . H . Z . H .')]*2+[d('A . H . Z . H . A K H K Z . H K')]*2+[q1,qf])
ua='C#m F#m G# C#m A B G# C#m'
F.add('тема тоном выше',([tr(x,2) for x in A],'lead'),([tr(x,2) for x in AH],'harm'),bass(ua,[OCT,T33]*4,'A1'),[dc,db,q1,q2,dc,db,q1,qf])
uc='C#m B A G# A B F#m G#'
F.add('полёт тоном выше',([tr(x,2) for x in C],'scream'),(runs(uc,'C4','0123212301232123'),'pluck'),bass(uc,OCT,'A1'),[dc,db,db,q2,dc,db,db,qf])
F.add('связка',(m('G#5 4 C6 4 D#6 4 F#6 4 | G5 4 B5 4 D6 4 F6 4 | F#5 4 A#5 4 C#6 4 E6 4 | F#6 2 E6 2 C#6 2 A#5 2 G5 2 E5 2 C#5 2 A#4 2'),'lead'),(runs('G# G F# F#','C4','0123012301230123'),'pluck'),bass('G# G F# F#',T33,'A1'),[db,db,db,qf])
S=Song('s05_2d',lite(F.b),groove=(5,4),title='Локация 5, 2D'); S.parts=F.p
