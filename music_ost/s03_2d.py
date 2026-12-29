from ost import Song
from t3 import *
F=Form(); s1=D('K h K S h K K h K S h K'); s2=D('K K K S h K K K K S S G'); sc=D('C h K S h K K h K S h K'); sf=D('S S S T T T U U U V V V'); st=D('K . K S . S K . K S S S')
cas=M('E6 1 D6 1 C6 1 B5 1 C6 1 B5 1 A5 1 G#5 1 A5 1 G#5 1 F5 1 E5 1 | F5 1 G#5 1 A5 1 G#5 1 A5 1 B5 1 A5 1 B5 1 C6 1 B5 1 C6 1 D6 1')
F.add('вступление',(cas*2,'lead'),([tr(x,-12) for x in cas]*2,'chug'),[r('0 . . 0 . . 0 . . 0 . .','E2'),r('1 . . 1 . . 1 . . 4 . 7','E2')]*2,[D('X . . X . . X . . X . .'),D('X . . X . . X . X X X X'),sc,sf])
F.add('тема',(A,'brass'),(runs(AC,'E4','012012123123'),'pluck'),bass(AC,g2,'E2'),[sc,s1,s1,s2,sc,s1,s1,sf])
C=M('''A5 3 E5 1 A5 1 C6 1 E6 3 D6 1 C6 1 B5 1 | C6 3 A5 3 F5 3 A5 3 | B5 3 G5 1 B5 1 D6 1 F6 3 E6 1 D6 1 C6 1 | D6 3 B5 3 G#5 3 B5 3
C6 3 A5 1 C6 1 E6 1 A6 3 G6 1 F6 1 E6 1 | F6 3 D6 3 A5 3 D6 3 | E6 2 D6 1 C6 2 B5 1 A5 2 G#5 1 F5 2 E5 1 | G#5 3 B5 3 D6 3 ~E6 3'''); cc='Am F G E Am Dm F E'
F.add('вихрь',(C,'solo'),(comp(cc,'G#3','x . x x . x x . x x . x'.replace(' ','').replace(' ',''))),bass(cc,'0 12 0 12 0 12 0 12 0 12 7 12','E2'),[sc,s1,s2,s1,sc,s1,s2,sf])
pp=M('E3 2 E3 1 F3 2 E3 1 G#3 2 E3 1 F3 3 | E3 2 E3 1 F3 2 E3 1 A#3 2 ~A3 1 G#3 3')
F.add('топот',(M('. 6 E5 1 F5 1 G#5 1 B5 3^yelp | . 6 F5 1 G#5 1 B5 1 D6 3^yelp | . 6 E5 1 G#5 1 B5 1 E6 3^yelp | F6 3 E6 3 D6 3 B5 3'),'scream'),([*pp,pp[0],D('E3 E3 E3 F3 F3 F3 G#3 G#3 G#3 B3 B3 B3')],'pow'),[r('0 . . 1 . 0 4 . 0 1 . .','E2'),r('0 . . 1 . 0 6 . ~5 4 . .','E2'),r('0 . . 1 . 0 4 . 0 1 . .','E2'),r('0 . . 1 . . 4 . . 7 . .','E2')],[D('A . . Z . K A . K Z . .')]*3+[sf])
ua='F# G Bm F# Bm A G F#'
F.add('тема выше',([tr(x,2) for x in A],'lead'),([tr(x,2) for x in AH],'harm'),bass(ua,[g3,g2]*4,'E2'),[sc,st,s1,s2,sc,st,s1,sf])
ub='Bm A Bm F# G A Em F#'
F.add('пламя выше',([tr(x,2) for x in B],'solo'),(runs(ub,'F#3','021302130213'),'pluck'),bass(ub,'0 12 0 0 12 0 0 12 0 0 12 0','E2'),[sc,s1,s2,s1,sc,s1,s2,sf])
F.add('связка',([tr(x,2) for x in cas]+[tr(cas[0],1),cas[1]],'lead'),([tr(x,-10) for x in cas]+[tr(cas[0],-11),tr(cas[1],-12)],'chug'),[r('0 . 0 0 . 0 0 . 0 0 . 0',x) for x in('F#2','G2','F2','F2')],[s1,s2,s1,sf])
S=Song('s03_2d',lite(F.b,6),groove=(7,6),title='Локация 3, 2D'); S.parts=F.p
