"""Location 2 material: D dorian, swung sixteenths, slap bass and a hook that starts off the beat."""
from nota import *
A=m('''. 2 A4 2 C5 1 D5 3 . 2 F5 2 E5 1 D5 1 C5 2 | D5 3 A4 3 . 2 G4 2 A4 2 C5 2 ~D5 2
. 2 A4 2 C5 1 D5 3 . 2 G5 2 F5 1 E5 1 D5 2 | E5 6 . 2 C5 2 E5 2 G5 2 ~A5 2
B5 3 A5 3 G5 2 . 2 D5 2 F5 2 G5 2 | A5 3 G5 3 F5 2 E5 2 D5 2 C5 2 A4 2
A#4 3 D5 3 F5 2 A5 4 G5 2 F5 2 | E5 4 G5 2 ~A5 2 C#5 2 E5 2 G4 2 A4 2''')
AH=m('''. 2 F4 2 A4 1 A4 3 . 2 D5 2 C5 1 A4 1 A4 2 | A4 3 F4 3 . 2 E4 2 F4 2 A4 2 ~A4 2
. 2 F4 2 A4 1 A4 3 . 2 D5 2 D5 1 C5 1 A4 2 | C5 6 . 2 G4 2 C5 2 E5 2 ~E5 2
G5 3 F5 3 D5 2 . 2 B4 2 D5 2 D5 2 | F5 3 D5 3 D5 2 A4 2 A4 2 A4 2 F4 2
F4 3 A#4 3 D5 2 F5 4 D5 2 D5 2 | C5 4 E5 2 ~E5 2 A4 2 C#5 2 E4 2 E4 2''')
B=m('''F5 6 ~A5 4 G5 2 F5 2 D5 2 | E5 6 G5 4 E5 2 C5 2 . 2 | D5 3 E5 3 F5 4 A5 3 ~C6 3 | C6 4 B5 2 A5 2 G5 4 E5 4
D6 6 C6 2 A#5 4 A5 2 F5 2 | G5 3 A5 3 C6 2 E6 4 D6 2 C6 2 | A#5 4 G5 2 E5 2 A#5 2 A5 2 G5 2 E5 2 | C#6 6 . 2 A5 2 G5 2 E5 2 C#5 2''')
b1='0 . 12 . . 10 12 . 0 . 3 ~5 . 7 10 .'; b2='0 . 12 . . 10 12 . 0 . 7 . 5 ~3 . -2'; bM='0 . 12 . . 7 12 . 0 . 4 ~5 . 7 12 .'
BA=[r(b1,'D2'),r(b2,'D2'),r(b1,'D2'),r(bM,'C2'),r(bM,'G2'),r(b1,'D2'),r(bM,'A#1'),r('0 . 12 . 7 . 12 . -3 . 9 . 4 . 7 .','C2')]
BB=[r(bM,'A#1'),r(bM,'C2'),r(b1,'D2'),r('0 . 12 . . 10 12 . 0 . 7 . 10 . 12 .','A1'),r(bM,'A#1'),r(bM,'C2'),r('0 . 12 . 6 . 12 . 0 . 3 . 6 . 10 .','E2'),r('0 . 12 . 4 . 7 . 0 0 12 . 10 7 4 0','A1')]
