"""Cutscene: horror. A five-note glass figure walks across the bar line, two drones a semitone apart, a heart, then the march of the thing itself."""
from ost import Song
from nota import *
F=Form()
gl='C6 G5 F#5 B5 C#6'.split(); gs=[gl[i%5] if i%5!=3 else gl[3] for i in range(16*12)]; GL=[tuple(gs[i:i+16]) for i in range(0,len(gs),16)]
hb=d('b . b . . . . . b . b . . . . .'); hB=d('B . . . . . b . b . . . . . . .'); hw=d('b . b . . . . . W . . . . . . .')
F.add('пустота',(m('C3 32 | C3 16 | ~C#3 16'),'drone'),(m('. 16 | C#3 32 | ~D3 16'),'drone'),[d('. '*16)]*2+[H()[0]]*0+m('C2 32'),[hB,hb,hB,hw])
F.add('стекло',(m('. 8 F#4 8 | ~G4 8 C#4 8 | . 8 B4 8 | ~C5 6 ~B4 2 ~F#4 8'),'cry'),(GL[:4],'glass'),m('C2 16 | C#2 16 | C2 16 | F#2 8 ~F2 8'),[hB,hb,hB,hw])
F.add('голос',(m('C5 6 ~C#5 2 G4 6 F#4 2 | F4 6 ~F#4 2 B4 8 | C5 6 D#5 2 D5 4 G#4 4 | G4 8 ~C#5 8^siren'.replace('~C#5 8^siren','C#5^siren 8')),'cry'),(GL[4:8],'glass'),m('C2 16 | D2 16 | G#1 16 | G1 8 ~C#2 8'),[hB,d('b . b . H . . . b . b . H . H .'),hB,d('b . b . s . . . W . . . . . . .')])
r1=m('C2 2 C2 1 . 1 C#2 2 C2 2 . 2 F#2 2 ~G2 2 C#2 2')[0]; r2=m('C2 2 C2 1 . 1 D#2 2 C2 2 . 2 B2 2 ~A#2 2 F#2 2')[0]
v=m('''C4 6 D#4 2 D4 4 G#3 4 | B3 8 . 4 G3 2 B3 2 | C4 6 D#4 2 F#4 4 ~G4 4 | G#4 6 G4 2 F#4 4 D#4 4
C5 3 B4 3 C5 2 D#5 3 D5 3 D#5 2 | F#5 8 ~F5 4 ~D5 4 | G#5 3 G5 3 F#5 2 F5 3 D#5 3 D5 2 | B4 4 D5 4 F5 4 ~G#5 4''')
st=lambda *a:tuple(x for x in a); cl=d('C4 . . . . . C4 . . . C4 . . . . .'); cl2=d('C4 . . . . . C4 . . . F#4 . F4 . . .')
mr=d('A . H . Z . H . A . K . Z . H K'); mr2=d('A . H . Z . H . A . K . Z . S S'); mB=d('B . H . Z . H . A . K . Z . H K')
F.add('марш',(v[:4],'brass'),([cl,cl2,cl,cl2],'clus'),[r1,r2,r1,r2],[mB,mr,mr,mr2])
oc=[tr(x,-12) for x in v[4:]]
F.add('марш в полный рост',(v[4:],'scream'),(oc,'pow'),[r1,r2,tr(r1,-4),m('G1 2 G1 1 . 1 G2 2 G1 2 F2 2 D2 2 B1 2 G1 2')[0]],[d('C . H K Z . H K A . K K Z . K K')]*3+[d('A . A . Z . A A A A A A S S S S')])
x=m('''C6 1 B5 1 F#5 1 C5 1 C6 1 B5 1 F#5 1 C5 1 C#6 1 C6 1 G5 1 C#5 1 C#6 1 C6 1 G5 1 C#5 1 | D#6 1 D6 1 A5 1 D#5 1 D#6 1 D6 1 A5 1 D#5 1 E6 1 D#6 1 A#5 1 E5 1 E6 1 D#6 1 A#5 1 E5 1''')
F.add('разрыв',(x+[tr(y,1) for y in x],'acid'),(m('C4 16 | D#4 16 | C#4 16 | E4 8 F4 4 F#4 4'),'powl'),[r1,tr(r1,3),tr(r1,1),m('E2 2 E2 2 E3 2 E2 2 F2 2 F2 2 F#2 2 F#3 2')[0]],[mr,mr,mr,d('A . A . A . A . A A A A A A A A')])
F.add('обвал',(m('G5^dive 16 | . 16'),'scream'),(m('C#4 16 | . 16'),'clus'),m('G1 24 . 8'),[d('B . . . . . . . b . b . . . . .'),d('b . b . . . . . W . . . . . . .')])
S=Song('c1_horror',F.b,groove=(9,9),title='Катсцена: ужас',loop=4); S.parts=F.p
