from ost import Song
from t5 import *
F=Form(); q1=d('K h H h S h H h K K H h S h H h'); q2=d('K h H K S h H K K h H K S h S G'); qc=d('C h H h S h H h K K H h S h H h'); qf=d('S . S S T . T T U . U U V V S S'); db=d('K H S H K H S H K K S H K H S H'); dc=d('C H S H K H S H K K S H K H S H')
org=m('B4 1 F#4 1 D5 1 F#4 1 B4 1 F#4 1 D5 1 F#4 1 B4 1 F#4 1 D5 1 F#4 1 B4 1 F#4 1 D5 1 F#4 1 | A#4 1 F#4 1 E5 1 F#4 1 A#4 1 F#4 1 E5 1 F#4 1 A#4 1 F#4 1 C#5 1 F#4 1 A#4 1 F#4 1 C#5 1 F#4 1 | B4 1 G4 1 D5 1 G4 1 B4 1 G4 1 D5 1 G4 1 B4 1 G4 1 E5 1 G4 1 B4 1 G4 1 E5 1 G4 1 | A#4 1 F#4 1 C#5 1 F#4 1 E5 1 F#4 1 C#5 1 F#4 1 G5 1 F#4 1 E5 1 F#4 1 C#5 1 F#4 1 A#4 1 F#4 1')
F.add('орган',(org,'pwm'),(m('B3 16 | C#4 16 | D4 8 E4 8 | F#4 16'),'soft'),m('B2 16 | B2 16 | G2 8 E2 8 | F#2 8 F#2 2 E3 2 C#3 2 A#2 2'),[d('B . . . . . . . . . . . . . . .'),d('. '*16),d('T . . . . . . . T . . . . . . .'),d('W . . . . . . . S . S . S S S S')])
F.add('тема',(A,'lead'),comp(AC,'A#3','. . x . . x . . x . . x . x . .'),bass(AC,T33,'A1'),[qc,q1,q1,q2,qc,q1,q1,qf])
F.add('квинтовый круг',(B,'solo'),(runs(BC,'A#3','0123432101234321'),'pluck'),bass(BC,WLK,'A1'),[dc,db,db,q2,dc,db,db,qf])
F.add('инвенция',(IL,'pwm'),(IH,'pwm'),IB,[d('. '*16)]*2+[d('K . . . . . . . K . . . . . . .'),d('K . . . . . . . S . . . S . S .'),d('K . H . K . H . K . H . K . H .'),d('K . H . S . H . K . H . S . H .'),d('K K H K S K H K K K H K S K H K'),d('S . S S . S S . S S . S S S S S')])
F.add('возврат',(A,'brass'),(AH,'harm'),bass(AC,[OCT,T33]*4,'A1'),[dc,db,q1,q2,dc,db,q2,qf])
F.add('вершина',([B[0],B[1],B[2],B[3],B[4],B[5],m('F#6 4 E6 4 C#6 4 A#5 4')[0],m('B5 2 C#6 2 D6 2 E6 2 F#6 8')[0]],'scream'),([tr(x,0) for x in runs(BC,'F#4','0213021302132130')],'pluck'),bass(BC,OCT,'A1'),[dc,db,db,db,dc,db,db,qf])
S=Song('s05_shooter',lite(F.b),groove=(5,5),title='Локация 5, шутер',loop=0); S.parts=F.p
