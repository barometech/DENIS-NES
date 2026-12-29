"""Location 3 material: 12/8, E phrygian dominant (E F G# A B C D), whirling triplets."""
from nota import *
N=12; M=lambda s:m(s,12); D=lambda s:d(s,12)
A=M('''E5 2 F5 1 G#5 3 A5 1 G#5 1 F5 1 E5 3 | D5 2 E5 1 F5 3 E5 1 D5 1 C5 1 B4 3 | C5 2 D5 1 E5 3 F5 1 E5 1 D5 1 C5 1 D5 1 B4 1 | E5 6 . 3 B4 1 D5 1 F5 1
A5 2 B5 1 C6 3 B5 1 A5 1 G#5 1 A5 3 | G5 2 A5 1 B5 3 A5 1 G5 1 F5 1 G5 3 | F5 2 G5 1 A5 3 G#5 1 A5 1 B5 1 C6 1 B5 1 A5 1 | G#5 3 B5 3 E6 3 . 3''')
AH=M('''B4 2 D5 1 E5 3 F5 1 E5 1 D5 1 B4 3 | A4 2 C5 1 D5 3 C5 1 B4 1 A4 1 G#4 3 | A4 2 B4 1 C5 3 D5 1 C5 1 B4 1 A4 1 B4 1 G#4 1 | B4 6 . 3 G#4 1 B4 1 D5 1
E5 2 G#5 1 A5 3 G#5 1 E5 1 E5 1 E5 3 | D5 2 F5 1 G5 3 F5 1 D5 1 D5 1 D5 3 | C5 2 E5 1 F5 3 F5 1 F5 1 G#5 1 A5 1 G#5 1 F5 1 | E5 3 G#5 3 B5 3 . 3''')
AC='E F Am E Am G F E'
B=M('''C6 5 B5 1 A5 3 E5 3 | D6 5 C6 1 B5 3 G5 3 | E6 6 ~F6 3 E6 3 | D6 3 C6 3 B5 3 G#5 3
A5 5 C6 1 F6 3 E6 3 | D6 5 B5 1 G5 3 B5 3 | C6 3 B5 1 A5 1 G#5 1 A5 3 F5 3 | G#5 2 F5 1 E5 2 D5 1 E5 3 . 3'''); BC='Am G Am E F G Dm E'
BH=M('''A5 5 G5 1 E5 3 C5 3 | B5 5 A5 1 G5 3 D5 3 | C6 6 ~D6 3 C6 3 | B5 3 A5 3 G#5 3 E5 3
F5 5 A5 1 C6 3 C6 3 | B5 5 G5 1 D5 3 G5 3 | A5 3 G5 1 F5 1 E5 1 F5 3 D5 3 | E5 2 D5 1 B4 2 B4 1 B4 3 . 3''')
g1='0 . 0 0 . 0 0 . 0 1 . 4'; g2='0 . 0 12 . 0 0 . 12 7 . 12'; g3='0 . 0 12 . 12 0 . 0 12 . 7'
