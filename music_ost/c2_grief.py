"""Cutscene: grief. Slow three, D minor; one voice and its own echo, then the whole choir of five channels, then one voice again."""
from ost import Song
from nota import *
M=lambda s:m(s,12); D=lambda s:d(s,12); F=Form(); no=D('. '*12)
v1=M('A4 6 D5 6 | F5 8 E5 2 D5 2 | D5 6 ~A#4 6 | C5 4 A4 8 | G4 6 A#4 6 | D5 8 C5 2 A#4 2 | A4 12 | . 4 A4 4 C#5 4'); c1='Dm Dm A# F Gm Gm A A'
v2=M('D5 6 F5 6 | A5 8 G5 2 F5 2 | F5 6 ~D5 6 | F5 4 E5 4 C5 4 | A#4 6 D5 6 | G5 6 F5 3 E5 3 | D5 4 C#5 4 E5 4 | D5 12'); c2='Dm Dm A# F Gm Gm A Dm'
v3=M('A5 6 ~C6 6 | A#5 8 A5 2 G5 2 | A5 6 F5 6 | D5 8 F5 4 | G5 4 A#5 4 D6 4 | D#6 6 D6 3 A#5 3 | A5 8 G5 4 | F5 4 E5 4 C#5 4'); c3='F Gm Dm A# Gm D# A A'
h3=M('F5 6 ~A5 6 | G5 8 F5 2 D5 2 | F5 6 D5 6 | A#4 8 D5 4 | D5 4 G5 4 A#5 4 | G5 6 A#5 3 G5 3 | E5 8 E5 4 | D5 4 C#5 4 A4 4')
lb=lambda cs:bass(cs,'0 - - - - - - - - - . .','A1')
F.add('один',(v1,'cry'),(('ECHO',4),'soft'),R(4,12)+lb('Gm Gm A A'),[no]*8)
F.add('память',(v2,'flute'),(runs(c2,'A3','012321012321',3),'bell'),bass(c2,'0 - - - 7 - 12 - - - 7 -','A1'),[D('b . . . . . . . . . . .')]*7+[D('b . . . . . W . . . . .')])
F.add('плач',(v3,'cry'),(h3,'harm'),bass(c3,'0 - 12 - 7 - 0 - 12 - 7 -','A1'),[D('C . . . . . s . . . . .'),D('K . . . . . s . . . R .'),D('K . . . K . s . . . . .'),D('K . . . . . s . . T U V')]*2)
F.add('пустая комната',(M('A4 6 D5 6 | F5 8 E5 2 D5 2 | A#4 6 G4 6 | A4 6 ~C#5 6'),'flute'),(runs('Dm Dm Gm A','A3','0.1.2.3.2.1.',5),'bell'),[*H(0,12)]+M('D2 12 | D2 12 | G2 12 | A1 9 . 3'),[D('b . b . . . . . . . . .')]*4)
S=Song('c2_grief',F.b,groove=(9,8),title='Катсцена: горе'); S.parts=F.p
