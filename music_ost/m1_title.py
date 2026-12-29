"""Title: G minor, bells in an empty sky, then the hero's theme."""
from ost import Song
from nota import *
F=Form(); no=d('. '*16); k1=d('K . . H S . . H K . K H S . . H'); k2=d('K . . H S . . K K . K H S . S G'); kc=d('C . . H S . . H K . K H S . . H'); kf=d('K . S . S . S S T T U U V V S S')
bl=m('G5 2 D5 2 A#5 2 D5 2 A5 2 D5 2 G5 2 D5 2 | F5 2 D5 2 A#5 2 D5 2 A5 2 D5 2 F5 2 D5 2 | D#5 2 G4 2 A#5 2 G4 2 G5 2 G4 2 D#5 2 G4 2 | D5 2 F#4 2 C6 2 F#4 2 A5 2 F#4 2 D5 2 F#4 2')
F.add('небо',(bl,'bell'),(('ECHO',3),'glass'),R(2)+m('D#2 16 | D2 12 D2 2 ~C2 2'),[no,no,d('T . . . . . . . . . . . . . . .'),d('W . . . . . . . S . . S . S S S')])
T=m('''G4 4 D5 4 D#5 2 D5 2 C5 2 A#4 2 | C5 6 D5 2 A#4 8 | G4 4 A#4 4 D5 4 G5 4 | F5 6 D#5 2 D5 8 | D#5 4 G5 4 A#5 4 G5 2 F5 2 | F5 6 D5 2 A#4 4 F5 4 | D#5 4 D5 2 C5 2 C5 4 D#5 4 | D5 8 F#5 4 A5 4'''); c='Gm F Gm A# D# A# Cm D'
F.add('тема',(T,'horn'),(runs(c,'A3','0123012301230123'),'pluck'),bass(c,'0 . . 0 . . 0 . 0 . 12 . 0 . 7 .','C2'),[kc,k1,k1,k2,kc,k1,k1,kf])
U=m('''A#5 6 A5 2 G5 4 D5 4 | C6 6 A#5 2 A5 4 F5 4 | D6 6 C6 2 A#5 4 G5 4 | D#6 4 D6 4 C6 4 A#5 4 | G5 4 A#5 4 D#6 6 D6 2 | D6 4 C6 4 A5 4 F5 4 | C6 4 D#6 4 G6 4 D#6 4 | D6 8 C6 4 A5 4''')
UH=m('''G5 6 F5 2 D5 4 A#4 4 | A5 6 G5 2 F5 4 C5 4 | A#5 6 A5 2 G5 4 D5 4 | C6 4 A#5 4 G5 4 G5 4 | D#5 4 G5 4 A#5 6 A#5 2 | A#5 4 A5 4 F5 4 C5 4 | G5 4 C6 4 D#6 4 C6 4 | A5 8 A5 4 F#5 4'''); cu='Gm F Gm Cm D# F Cm D'
F.add('герой',(U,'lead'),(UH,'harm'),bass(cu,WLK,'C2'),[d('C H S H K H S H K K S H K H S H')]+[d('K H S H K H S H K K S H K H S H')]*2+[k2]+[d('C H S H K H S H K K S H K H S H')]+[d('K H S H K H S H K K S H K H S H')]*2+[kf])
V=m('''D5 2 . 2 G4 2 A4 2 A#4 4 C5 4 | D#5 2 . 2 G4 2 C5 2 D5 4 C5 4 | D5 2 . 2 A4 2 A#4 2 C5 4 F5 4 | D5 8 ~F#5 4 A5 4
A#5 2 . 2 D5 2 G5 2 A5 4 A#5 4 | C6 2 . 2 G5 2 A#5 2 D#6 4 C6 4 | C6 4 A5 4 F5 4 C5 4 | A5 8 C6 4 ~F#6 4'''); cv='Gm Cm F D Gm Cm F D'
F.add('марш',(V,'brass'),comp(cv,'G3','x..x..x.x.xxx.x.'),bass(cv,'0 . 0 0 0 . 0 0 0 . 0 0 12 . 7 5','C2'),[d('K . S S S . S S K . S S K S S S'.replace('S','G').replace('K','K'))]*3+[d('K . G G S . G G K . G G S S S S')]+[k1,k1,k1,kf])
F.add('к петле',(m('G5 12 D5 4 | F5 12 ~C5 4 | D#5 12 A#4 4 | D5 8 ~F#5 8'),'horn'),(runs('Gm F D# D','G4','0212021202120212',4),'bell'),bass('Gm F D# D','0 . . 0 . . 0 . 0 . . . 0 . . .','C2'),[k1,k1,k1,d('K . . . S . . . W . . . . . . .')])
S=Song('m1_title',F.b,groove=(7,7),title='Титул',loop=0); S.parts=F.p
