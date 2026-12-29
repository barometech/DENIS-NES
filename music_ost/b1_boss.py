"""Boss: C# with a flat second; three bars of four and one of three, then the beast stops to breathe and the tempo winds itself up again."""
from ost import Song
from nota import *
F=Form(); r1=g('C#2 . C#2 C#2 D2 . C#2 . G2 . F#2 . D2 . C#2 .')[0]; r2=g('C#2 . C#2 C#2 D2 . C#2 . G#2 . G2 . F2 . D2 .')[0]; r3=d('C#2 C#2 . D2 D2 . E2 E2 . G2 . G#2',12); RF=[r1,r2,r1,r3]; up=lambda k:[tr(x,k) for x in RF]
z1=d('A . H K S . H . A . K . S . H K'); z2=d('A . H K S . H . A . K . S . S G'); z3=d('K K . S K . K S . S S S',12); zc=d('C . H K S . H . A . K . S . H K')
F.add('рык',(m('G#4 16^grow | ~A4 16^grow | G4 16^grow')+m('G#4 12',12),'drone'),(up(12),'pow'),RF,[d('B . . . . . . . Z . . . Z . . .')]*2+[z1,z3])
l=m('G#5 6 ~A5 2 G#5 4 E5 4 | G5 6 ~G#5 2 D5 8 | C#6 4 B5 2 A5 2 G#5 4 F5 2 E5 2')+m('D5 2 E5 2 G5 2 ~G#5 2 A#5 2 B5 2',12)
l2=m('C#6 6 ~D6 2 C#6 4 G#5 4 | B5 6 ~C6 2 G5 8 | E6 4 D6 2 C#6 2 B5 4 G#5 2 F5 2')+m('G#5 1 A5 1 B5 1 C#6 1 D6 1 E6 1 F6 1 ~G6 5',12)
F.add('бой',(l+l2,'scream'),(up(12)*2,'pow'),RF*2,[zc,z1,z1,z3,zc,z1,z2,z3])
M=m('''C#6 6 G#5 2 E5 4 G#5 4 | A5 6 F#5 2 D5 4 A5 4 | B5 6 F#5 2 D5 4 F#5 4 | C6 8 G#5 4 D#6 4
E6 6 C#6 2 G#5 4 C#6 4 | D6 6 A5 2 F#5 4 D6 4 | G5 4 B5 4 D6 4 G6 4 | G#5 4 C6 4 D#6 4 F#6 4'''); c='C#m D Bm G# C#m D G G#'
db=d('K H S H K K S H K H S H K K S H'); dc=d('C H S H K K S H K H S H K K S H'); df=d('K S K S K S K S T T U U V V S S')
F.add('отпор',(M,'brass'),(runs(c,'G#3','0123012301230123'),'pluck'),bass(c,[WLK,GAL]*4,'A1'),[dc,db,db,df,dc,db,db,df])
sl=m('C#3 4 C#3 4 D3 4 C#3 4 | G3 4 F#3 4 ~C#3 8 | C#3 4 C#3 4 D3 4 E3 4 | G3 4 ~G#3 4 A#3 4 B3 4')
F.b+=tempo(bars((m('G6 16^dive | . 8 C#5 2 D5 2 G5 4 | G#6 16^dive | . 8 C#5 2 D5 2 A#5 4'),'scream'),(sl,'powl'),[tr(x,-12) for x in sl],[d('B . . . Z . . . B . . . Z . . .')]*3+[d('B . . . Z . . . Z . Z . S S S S')]),(9,9)); F.p.append(('дыхание зверя',len(F.b)-4))
w=m('C#5 2 D5 2 C#5 2 G5 2 F#5 2 D5 2 C#5 2 A#4 2')[0]
F.b+=tempo(bars(([w,tr(w,1),tr(w,3),tr(w,6)],'acid'),([tr(w,-12),tr(w,-11),tr(w,-9),tr(w,-6)],'chug'),[r('0 . 0 . 1 . 0 . 0 . 0 . 1 . 0 .',x) for x in('C#2','D2','E2','G2')],[d('K . H . K . H . K . H . K . H .'),d('K . S . K . S . K . S . K . S .'),d('K S . K S . K S . K S . K S K S'),d('S S S S S S S S S S S S T U V V')]),(8,8),(7,7),(6,6),(5,5)); F.p.append(('разгон',len(F.b)-4))
F.b+=tempo(bars((l2+m('G#6 4 ~F6 4 ~C#6 4 ~G#5 4 | G6 4 ~D6 4 ~B5 4 ~G5 4 | F#6 4 ~D6 4 ~A5 4 ~F#5 4')+m('F5 2 G#5 2 B5 2 D6 2 F6 2 ~G#6 2',12),'scream'),(up(12)*2,'pow'),RF*2,[zc,z1,z1,z3,dc,db,db,z3]),(5,5)); F.p.append(('добивание',len(F.b)-8))
S=Song('b1_boss',lite(F.b),groove=(6,5),title='Босс'); S.parts=F.p
