from ost import Song
from t4 import *
F=Form(); q1=D('K . x . S . x K K . S . x .'); q2=D('K . x K S . x K K . S . S G'); qc=D('C . x . S . x K K . S . x .'); qf=D('K . S . K . S . S S T U V V'); qz=D('A . x . Z . x . A . Z . x .')
gr=M('C3 1 . 1 C3 1 C4 1 . 1 C3 1 C3 1 . 1 D#3 1 . 1 F3 1 . 1 F#3 1 G3 1 | C3 1 . 1 C3 1 C4 1 . 1 C3 1 C3 1 . 1 A#3 1 . 1 ~G3 1 . 1 F#3 1 D#3 1')
bc=D('G5 . . C6 . . G5 . . D#6 . . F#5 .'); bd=D('G5 . . C6 . . G5 . . F6 . . D#6 .')
F.add('вступление',([bc,bd,bc,bd],'bell'),(gr*2,'low'),[r(m1,'C2'),r('0 . 0 12 . 0 0 . 10 . 7 . 6 3','C2')]*2,[qz,qz,qc,qf])
F.add('тема',(A,'lead'),comp(AC,'C4','x..x..x...x.x.'),bass(AC,[m1,m1,m1,m2,m2,m2,m2,m2],'C2'),[qc,q1,q1,q2,qc,q1,q1,qf])
F.add('над цехом',(B,'horn'),(runs(BC,'D#4','01230123012321'),'pluck'),bass(BC,m3,'C2'),[qc,q1,q2,q1,qc,q1,q2,qf])
pr=M('C4 2 . 2 C4 2 . 2 C4 1 . 1 C#4 2 C4 2 | C4 2 . 2 C4 2 . 2 F#4 1 . 1 F4 2 C#4 2')
F.add('пресс',(M('F#5 4^rise F5 4 C5 6 | . 8 C5 2 C#5 2 D#5 2 | F#5 4^rise G5 4 A#5 6 | A5 4 G#5 4 F#5 2 F5 2 D#5 2 | F#5 4^rise F5 4 C6 6 | . 8 C6 2 A#5 2 G#5 2 | G5 4^rise G#5 4 B5 6 | ~D6 8 B5 2 G5 2 F5 2'),'scream'),(pr*4,'clus'),[r('0 . . . 0 . . . 0 . 1 . 0 .','C2'),r('0 . . . 0 . . . 6 . 5 . 1 .','C2')]*3+[r('0 . 0 . 0 . 0 . 0 . 1 . 4 .','G2'),r('0 0 0 0 0 0 0 0 0 0 4 4 7 7','G2')],[D('A . . . Z . . . A . Z . A .')]*3+[D('A . . . Z . . . S . S . S S')]+[D('A . x . Z . x . A . Z . A K')]*3+[qf])
F.add('возврат',(A,'brass'),(AH,'harm'),bass(AC,[m3,m2]*4,'C2'),[D('C K x K S . K K K . S . K .'),q2]*3+[q2,qf])
tn=M('C6 1 G5 1 D#5 1 C5 1 C6 1 G5 1 D#5 1 C5 1 B5 1 G5 1 D5 1 B5 1 G5 1 D5 1 | A#5 1 F#5 1 D#5 1 C5 1 A#5 1 F#5 1 D#5 1 C5 1 A5 1 F#5 1 C5 1 A5 1 F#5 1 C5 1 | G#5 1 F5 1 C5 1 G#4 1 G#5 1 F5 1 C5 1 G#4 1 G5 1 D#5 1 C5 1 G5 1 D#5 1 C5 1 | F5 1 D5 1 B4 1 G4 1 F5 1 D5 1 B4 1 G4 1 G5 1 F5 1 D5 1 B4 1 D5 1 F5 1')
F.add('цепи',(tn,'lead'),(('ECHO',3),'echo'),[r('0 . 0 12 . 0 0 . -1 . -1 . 11 .','C3'),r('0 . 0 12 . 0 0 . -1 . -1 . 11 .','A#2'),r('0 . 0 12 . 0 0 . -1 . -1 . 11 .','G#2'),r('0 . 0 12 . 0 0 . 0 . 4 . 7 .','G2')],[q1,q1,q2,qf])
S=Song('s04_shooter',F.b,groove=(6,6),title='Локация 4, шутер'); S.parts=F.p
