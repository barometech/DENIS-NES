from ost import Song
from t2 import *
F=Form(); c='. . {0} . . . {0} . . {0} . . {0} . . .'; C=lambda n:d(c.format(n))
hk='0 . . 0 . . 0 0 . . 3 ~5 . . 0 .'
f1=d('K . H h S . H K . K H . S . O .'); f2=d('K . H h S . H K K . H K S G H G'); f3=d('K . H K S . H . G K H K S . S G'); fc=d('C . H h S . H K . K H . S . O .'); ff=d('K . S G S . T T U U V V S G S S')
clav=[g('. . D4 . F4 . . D4 . C4 . D4 . . G4 ~A4')[0],g('. . D4 . F4 . . D4 . C4 . A3 . . C4 ~D4')[0]]
F.add('вступление',(R(4),'lead'),(clav*2,'wah'),[r(b1,'D2'),r(b2,'D2')]*2,[d('X . H . M . H . X . H . M . H M'),d('X . H . M . H . X . Y . O . T V'),fc,ff])
F.add('тема',(A,'lead'),([C('D4'),C('D4'),C('D4'),C('E4'),C('D4'),C('D4'),C('D4'),C('E4')],['min','min','m7','ma1','ma2','min','ma1','mi1']),BA,[fc,f1,f2,f1,fc,f1,f2,ff])
arpq=lambda a,b,c_,e:tuple([a,c_,b,e,c_,b,a,'.',b,e,c_,b,a,c_,b,e])
F.add('полёт',(B,'solo'),([arpq(*x.split()) for x in('D4 F4 A#4 D5','E4 G4 C5 E5','F4 A4 D5 F5','E4 A4 C5 E5','D4 F4 A#4 D5','E4 G4 C5 E5','E4 G4 A#4 E5','C#4 E4 A4 G4')],'pluck'),BB,[fc,f3,f2,f3,fc,f3,f2,ff])
k=m('''D3 1 . 1 D3 1 F3 1 . 1 G3 1 . 1 ~G#3 1 A3 1 . 3 C4 1 . 1 A3 1 . 1 | D3 1 . 1 D3 1 F3 1 . 1 G3 1 . 1 ~G#3 1 G3 1 . 1 F3 1 . 1 D3 1 . 1 C3 1 . 1''')
kl=m('''. 8 D5 2 F5 1 ~G5 1 . 1 G#5 1 G5 1 F5 1 | . 16 | . 8 A5 2 C6 1 ~D6 1 . 1 C6 1 A5 1 G5 1 | . 12 F5 1 G5 1 A5 1 C6 1''')
ub=[r('0 . 0 3 . 5 . ~6 7 . . . 10 . 7 .','D2'),r('0 . 0 3 . 5 . ~6 5 . 3 . 0 . -2 .','D2')]
F.add('срыв',(kl,'acid'),(k*2,'pow'),ub*2,[d('X . H M . K . K X . H . S . O .'),d('X . H M . K . K S . S . K . K S')]*2)
hw=m('D5 6 ~D#5 2 D5 4 A4 4 | F5 6 ~F#5 2 F5 4 D5 4 | G#5 6 ~A5 2 G5 4 F5 4 | E5 8 ~A5 8')
F.add('тяжёлая половина',(hw,'horn'),([tr(x,12) for x in(k[0],k[1],k[0])]+[g('A3 . A3 A3 . A3 . A3 A3 . A3 A3 A3 A3 A3 A3')[0]],'chug'),[ub[0],ub[1],ub[0],g('A1 . A1 A1 . A1 . A1 A1 A2 A1 A2 A1 A2 C#3 E3')[0]],[d('K . . H S . . H K . K H S . O .')]*3+[d('S G S G S S G S S S S S T T U V')])
F.add('возврат',(A,'lead'),(AH,'harm'),BA,[d('C K H h S . H K K K H h S . O K')]+[f3,f2,f3]+[d('C K H h S . H K K K H h S . O K')]+[f3,f2,ff])
tn=m('''D5 1 . 1 D5 1 F5 1 . 1 G5 1 . 1 ~G#5 1 A5 2 G5 2 F5 2 D5 2 | C5 1 . 1 C5 1 E5 1 . 1 F5 1 . 1 ~F#5 1 G5 2 F5 2 E5 2 C5 2 | A#4 1 . 1 A#4 1 D5 1 . 1 F5 1 . 1 ~G5 1 A5 2 A#5 2 A5 2 F5 2 | A5 4 ~G5 4 E5 4 C#5 2 . 2''')
F.add('связка',(tn,'brass'),([tr(x,-12) for x in tn],'chug'),[ub[0],tr(ub[0],-2),r('0 . 0 4 . 7 . ~9 11 . 12 . 11 . 7 .','A#1'),BB[7]],[fc,f2,f3,ff])
S=Song('s02_shooter',F.b,groove=(8,6),title='Локация 2, шутер'); S.parts=F.p
