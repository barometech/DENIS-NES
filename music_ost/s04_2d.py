from ost import Song
from t4 import *
F=Form(); q1=D('K h K h S h K K K h S h K h'); q2=D('K h S h K h S h K K S K S S'); qc=D('C h K h S h K K K h S h K h'); qf=D('K S K S K S K S S S T U V V'); qz=D('A . K . Z . K . A . Z . K K')
rf=M('C4 1 . 1 C4 1 D#4 1 . 1 C4 1 F4 1 . 1 F#4 1 F4 1 D#4 1 . 1 A#3 1 . 1 | C4 1 . 1 C4 1 D#4 1 . 1 C4 1 A#4 1 . 1 A4 1 G#4 1 G4 1 . 1 F#4 1 . 1')
F.add('вступление',(rf*2,'lead'),([tr(x,-12) for x in rf]*2,'pow'),[r('0 . 0 3 . 0 5 . 6 5 3 . -2 .','C2'),r('0 . 0 3 . 0 10 . 9 8 7 . 6 .','C2')]*2,[qz,qz,qc,qf])
F.add('тема',(A,'lead'),(runs(AC,'G3','01230123012301'),'pluck'),bass(AC,m3,'C2'),[qc,q1,q1,q2,qc,q1,q1,qf])
C=M('''C6 2 C6 1 A#5 1 G5 4 D#5 2 G5 2 A#5 2 | G#5 2 G#5 1 G5 1 F5 4 C5 2 F5 2 G#5 2 | A#5 2 A#5 1 G#5 1 F5 4 D5 2 F5 2 A#5 2 | G5 4 A#5 4 D#6 4 D6 2
C6 2 C6 1 D6 1 D#6 4 C6 2 G#5 2 D#5 2 | F6 2 F6 1 D#6 1 C6 4 G#5 2 C6 2 F6 2 | D6 4 B5 4 G5 2 B5 2 D6 2 | F6 4 ~G6 4 D6 2 B5 2 G5 2'''); cc='Cm Fm A# D# G# Fm G G'
F.add('скачка',(C,'brass'),comp(cc,'C4',['x.xx..x.x.x.xx']*8),bass(cc,'0 0 12 0 0 12 0 0 12 0 12 0 7 12','C2'),[qc,q1,q1,q2,qc,q1,q2,qf])
F.add('шестерни',(M('. 8 C5 1 D#5 1 F5 1 F#5 1 A5 1 C6 1 | D#6 4^yelp C6 4 A5 2 F#5 2 D#5 2 | . 8 C#5 1 E5 1 F#5 1 G5 1 A#5 1 C#6 1 | F6 4^yelp D6 4 B5 2 G#5 2 F5 2'),'scream'),([*[tr(x,-12) for x in rf],tr(rf[0],-11),D('G3 . G3 . G3 . G3 . G3 G3 G3 G3 G3 G3')],'pow'),[r('0 . 0 3 . 0 5 . 6 5 3 . -2 .','C2'),r('0 . 0 3 . 0 10 . 9 8 7 . 6 .','C2'),r('0 . 0 3 . 0 5 . 6 5 3 . -2 .','C#2'),r('0 . 12 . 0 . 12 . 0 0 0 0 4 7','G2')],[qz,qz,qz,qf])
F.add('над цехом',(B,'solo'),(runs(BC,'D#4','02130213021302'),'pluck'),bass(BC,'0 12 0 12 0 12 0 12 0 12 7 12 7 12','C2'),[qc,q1,q1,q2,qc,q1,q2,qf])
ua='D#m D#m D#m G#m B C# G#m A#'
F.add('тема выше',([tr(x,3) for x in A],'lead'),([tr(x,3) for x in AH],'harm'),bass(ua,[m2,m3]*4,'C2'),[qc,q1,q2,q1,qc,q1,q2,qf])
F.add('скачка выше',([tr(x,3) for x in C[:4]]+M('B5 2 B5 1 C#6 1 D#6 4 B5 2 G#5 2 D#5 2 | A5 2 A5 1 B5 1 C6 4 A5 2 F5 2 D5 2 | B5 4 G5 4 D5 2 G5 2 B5 2 | D6 4 ~F6 4 D6 2 B5 2 G5 2'),'solo'),(runs('D#m G#m C# F# B Dm G G','C4','01210121012101'),'pluck'),bass('D#m G#m C# F# B Dm G G','0 0 12 0 0 12 0 0 12 0 12 0 7 12','C2'),[qc,q1,q1,q2,qc,q1,q2,qf])
S=Song('s04_2d',lite(F.b,20),groove=(5,5),title='Локация 4, 2D'); S.parts=F.p
