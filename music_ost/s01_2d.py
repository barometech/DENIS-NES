"""Location 1, side-scroller: the battle track's theme over a gallop, with a new flying chorus and a lift of a whole tone."""
import song as A0
from ost import Song
from nota import *
F=Form(); A=[A0.a1,A0.a2,A0.a3,A0.a4,A0.a5,A0.a6,A0.a7,A0.a8]; AH=[A0.h1,A0.h2,A0.h3,A0.h4,A0.h5,A0.h6,A0.h7,A0.h8]; ch='F#m F#m D E F#m F#m Bm C#'
g1=d('K h K K S h K K K h K K S h K K'); g2=d('K h K K S h K K K K S K S h S G'); gc=d('C h K K S h K K K h K K S h K K'); gf=d('K S K S K S S S T T U U V V S S'); db=d('K H S H K K S H K H S H K K S O'); dc=d('C H S H K K S H K H S H K K S O')
ri=[g('F#3 . F#3 F#3 A3 . F#3 F#3 B3 . C4 ~B3 A3 . E3 .')[0],g('F#3 . F#3 F#3 A3 . F#3 F#3 E4 . C4 ~B3 A3 . C#4 .')[0]]
F.add('вступление',(R(2)+m('. 12 C#5 1 E5 1 F#5 1 A5 1 | ~B5 6 ~C6 2 ~B5 2 A5 2 F#5 2 E5 2'),'lead'),(ri*2,'chug'),[r('0 . 0 0 3 . 0 0 5 . 6 ~5 3 . -2 .','F#2'),r('0 . 0 0 3 . 0 0 10 . 6 ~5 3 . -5 .','F#2')]*2,[d('X . H . X . H . X . H . X . X X'),d('X . H . X . H . S S T T U U V V'),gc,gf])
F.add('тема',(A,'lead'),(runs(ch,'C#4','0123012301230321'),'pluck'),bass(ch,GAL,'C#2'),[gc,g1,g1,g2,gc,g1,g1,gf])
c2=m('''F#5 3 E5 3 C#5 2 F#5 3 A5 3 G#5 2 | B5 6 G#5 2 E5 4 B5 4 | C#6 3 B5 3 A5 2 B5 3 A5 3 F#5 2 | G#5 6 ~F5 2 C#5 4 G#5 4
A5 3 G#5 3 F#5 2 A5 3 D6 3 C#6 2 | E6 6 B5 2 G#5 4 B5 4 | C#6 4 C#6 1 . 1 B5 2 A5 4 F#5 4 | F5 4 G#5 4 C#6 4 F5 4'''); cc='D E F#m C# D E F#m C#'
c2h=m('''D5 3 C#5 3 A4 2 D5 3 F#5 3 E5 2 | G#5 6 E5 2 B4 4 G#5 4 | A5 3 F#5 3 F#5 2 F#5 3 F#5 3 C#5 2 | F5 6 ~C#5 2 G#4 4 F5 4
F#5 3 E5 3 D5 2 F#5 3 A5 3 A5 2 | B5 6 G#5 2 E5 4 G#5 4 | A5 4 A5 1 . 1 F#5 2 F#5 4 C#5 4 | C#5 4 F5 4 G#5 4 C#5 4''')
F.add('полёт',(c2,'solo'),(c2h,'harm'),bass(cc,T33,'C#2'),[dc,db,db,d('K H S H K K S H S S S S T U V V')]*2)
F.add('яма',(m('. 8 F#5 1 . 1 F#5 1 . 1 C6 1 ~B5 1 A5 1 F#5 1 | . 16 | . 8 A5 1 . 1 A5 1 . 1 D#6 1 ~D6 1 C6 1 A5 1 | G#4 1 B4 1 C#5 1 F5 1 G#5 1 F5 1 C#5 1 F5 1 B5 1 G#5 1 F5 1 G#5 1 C#6 1 B5 1 G#5 1 F5 1'),'acid'),([ri[0],ri[1],tr(ri[0],3),g('C#4 . C#4 C#4 . C#4 C#4 . C#4 C#4 C#4 C#4 C#4 C#4 C#4 C#4')[0]],'pow'),[r('0 . . . . . . . 5 . 6 ~5 3 . -2 .','F#2'),r('0 . . . . . . . 10 . 6 ~5 3 . -5 .','F#2'),r('0 . . . . . . . 5 . 6 ~5 3 . -2 .','A2'),r(PMP,'C#2')],[d('X . . . M . . . X . . . M . M .')]*3+[d('K . K . S . S . K K K K S S S S')])
up='G#m G#m E F# G#m G#m C#m D#'
F.add('тема тоном выше',([tr(x,2) for x in A],'brass'),([tr(x,2) for x in AH],'harm'),bass(up,[GAL,WLK]*4,'C#2'),[dc,db,g1,g2,dc,db,g1,gf])
cu='E F# G#m D# E F# G#m C#'
F.add('полёт тоном выше',([tr(x,2) for x in c2[:7]]+[c2[7]],'solo'),(runs(cu,'D#4','0213021302132130'),'pluck'),bass(cu,OCT,'C#2'),[dc,db,db,g2,dc,db,db,gf])
F.add('связка',([A0.t1,A0.t2,A0.t3,A0.t4],'lead'),([tr(x,-12) for x in(A0.t1,A0.t2,A0.t3,A0.t4)],'chug'),[A0.b_t1,A0.b_t2,A0.b_t3,A0.b_t4],[gc,g1,g1,gf])
S=Song('s01_2d',lite(F.b),groove=(5,5),title='Локация 1, 2D'); S.parts=F.p
