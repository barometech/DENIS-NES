"""Cutscene: rage. E minor at two hundred, blast beats, a riff that leans on the flat fifth."""
from ost import Song
from nota import *
F=Form(); r1=g('E3 E3 . E3 G3 . E3 E3 A#3 . A3 . G3 . F3 .')[0]; r2=g('E3 E3 . E3 G3 . E3 E3 D4 . C4 . B3 . A#3 .')[0]
bl=d('K r K r K r K r K r K r K r K r'); bc=d('C r K r K r K r K r K r K r K r'); tb=d('K H S H K K S H K H S H K K S H'); tc=d('C H S H K K S H K H S H K K S H'); fl=d('S S S S T T T T U U U U V V V V'); a1=d('A . . . S . . A A . A . S . . .')
F.add('взвод',(m('E4 16^grow | ~A#4 16^grow'),'scream'),([r1,r2],'pow'),[tr(r1,-12),tr(r2,-12)],[d('B . . . . . . . Z . . . Z . Z .'),d('W . . . . . . . S S S S S S S S')])
F.add('рифф',(m('. 8 B4 2 C5 2 D#5 2 F#5 2 | ~G5 12^yelp . 4'.replace('~','')) + m('. 8 B4 2 D#5 2 F#5 2 A5 2 | A#5 8^yelp B5 8^yelp'),'scream'),([r1,r2]*2,'pow'),[tr(r1,-12),tr(r2,-12)]*2,[tc,a1,tc,fl])
T=m('''B5 6 C6 2 B5 4 G5 4 | F#5 6 G5 2 E5 8 | E6 6 D6 2 C6 4 B5 4 | A5 4 B5 4 C6 4 D#6 4 | E6 6 ~F6 2 E6 4 B5 4 | D6 6 C6 2 A5 8 | C6 4 B5 4 A5 4 G5 4 | F#5 4 A5 4 B5 4 D#6 4''')
TH=m('''G5 6 G5 2 G5 4 E5 4 | D#5 6 E5 2 B4 8 | C6 6 B5 2 G5 4 G5 4 | F#5 4 F#5 4 A5 4 B5 4 | B5 6 ~C6 2 B5 4 G5 4 | A5 6 A5 2 E5 8 | A5 4 G5 4 E5 4 E5 4 | D#5 4 F#5 4 F#5 4 B5 4'''); c='Em Em C B Em Am Am B'
F.add('крик',(T,'lead'),(TH,'harm'),bass(c,[OCT,T33]*4,'E2'),[tc,tb,tb,tb,tc,tb,tb,fl])
ax=lambda k:tr(m('E5 1 F5 1 G5 1 E5 1 F5 1 G5 1 A#5 1 F5 1 G5 1 A#5 1 B5 1 G5 1 A#5 1 B5 1 D6 1 B5 1')[0],k)
F.add('бласт',([ax(0),ax(1),ax(3),ax(2),ax(0),ax(3),ax(5),ax(6)],'acid'),(m('E4 16 | F4 16 | G4 16 | F#4 16 | E4 16 | G4 16 | A4 16 | A#4 8 B4 8'),'powl'),[r('0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0',x) for x in('E2','F2','G2','F#2','E2','G2','A2','A#2')],[bc,bl,bl,bl,bc,bl,bl,fl])
st=m('E3 6 E3 2 F3 6 E3 2 | A#3 8 ~A3 4 G3 4 | E3 6 E3 2 G3 6 F#3 2 | B3 6 B3 2 C4 4 D#4 4')
F.add('кулак',(m('. 8 E5 4^scoop F5 4^scoop | A#5 16^siren | . 8 G5 4^scoop A5 4^scoop | D#6 16^siren'),'scream'),(st,'powl'),[tr(x,-12) for x in st],[d('A . . . Z . . . A . . A Z . . .')]*3+[d('A . . . Z . . . S . S . S S S S')])
F.add('крик выше',([tr(x,3) for x in T[:7]]+m('F#5 4 A5 4 B5 4 D#6 4'),'solo'),(runs('Gm Gm D# D Gm Cm Cm B','A3','0123210301232103'),'pluck'),bass('Gm Gm D# D Gm Cm Cm B',OCT,'E2'),[tc,tb,tb,tb,tc,tb,bl,fl])
F.add('рифф к петле',(m('E6 4 D#6 4 B5 4 A#5 4 | A5 4 G#5 4 E5 4 D#5 4 | E6 4 D#6 4 C6 4 A5 4 | F#5 4 A5 4 C6 4 D#6 4'),'lead'),([r1,r2]*2,'pow'),[tr(r1,-12),tr(r2,-12)]*2,[tc,a1,tb,fl])
S=Song('c3_rage',lite(F.b),groove=(5,4),title='Катсцена: ярость',loop=2); S.parts=F.p
