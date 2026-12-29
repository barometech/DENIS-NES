from ost import Song
from t3 import *
F=Form()
s1=D('K . H S . H K . K S . H'); s2=D('K . H S . K K . K S . G'); sc=D('C . H S . H K . K S . H'); sf=D('K S S T T T U U U V V V'); z=D('X . . M . H X . . M . H'); z2=D('X . . M . H X . X T U V')
hb=M('E3 2 E3 1 F3 1 . 1 E3 1 G#3 1 . 1 F3 1 E3 1 . 1 D3 1 | E3 2 E3 1 F3 1 . 1 E3 1 B3 1 . 1 A3 1 G#3 1 F3 1 D3 1')
F.add('вступление',(R(2,12)+M('E5 9^scoop F5 1 E5 1 D5 1 | E5 6 ~G#5 3 ~B5 3'),'horn'),(hb*2,'chug'),[r(g1,'E2'),r('0 . 0 0 . 0 7 . 5 4 1 -2','E2')]*2,[z,z2,sc,sf])
cp=comp(AC,'G#3','. . x x . . . . x x . .')
F.add('тема',(A,'lead'),cp,bass(AC,[g1,g3,g3,g1,g3,g3,g3,g1],'E2'),[sc,s1,s1,s2,sc,s1,s2,sf])
F.add('пламя',(B,'solo'),(runs(BC,'G#3','012321012321'),'pluck'),bass(BC,g2,'E2'),[sc,s2,s1,s2,sc,s2,s1,sf])
dr=M('E4 12 | F4 9 E4 1 D4 1 C4 1 | E4 6 G#4 3 ~A4 3 | B4 9 ~C5 3'); 
F.add('жар',(dr+M('D5 6 ~C5 3 B4 3 | A4 6 ~B4 3 C5 3 | B4 9 A4 1 G#4 1 F4 1 | E4 9 . 3'),'swell'),([D('. . E5 . . F5 . . E5 . . G#5'),D('. . E5 . . F5 . . A5 . . G#5')]*4,'bell'),[r('0 - - - - - 0 . . 0 . .',x) for x in('E2','F2','E2','E2','D2','F2','E2','E2')],[D('b . . M . . b . b M . .')]*3+[D('b . . M . . K . K S . S')]+[D('K . . M . H K . . M . H')]*3+[D('S . S S . S S S S T U V')])
F.add('возврат',(A,'brass'),(AH,'harm'),bass(AC,[g3,g2]*4,'E2'),[D('C K H S . K K . K S . K'),s2]*3+[s2,sf])
tn=M('E5 1 F5 1 E5 1 G#5 1 F5 1 E5 1 A5 1 G#5 1 F5 1 B5 1 A5 1 G#5 1 | C6 1 B5 1 A5 1 B5 1 A5 1 G#5 1 A5 1 G#5 1 F5 1 G#5 1 F5 1 E5 1 | D5 1 E5 1 F5 1 E5 1 F5 1 G#5 1 F5 1 G#5 1 A5 1 G#5 1 A5 1 B5 1 | ~E6 6 . 6')
F.add('связка',(tn,'lead'),([tr(x,-12) for x in tn],'chug'),[r(g1,'E2'),r(g1,'F2'),r(g1,'D2'),r('0 . 0 0 . 0 0 1 4 5 7 8','E2')],[s1,s1,s2,sf])
S=Song('s03_shooter',F.b,groove=(8,7),title='Локация 3, шутер'); S.parts=F.p
