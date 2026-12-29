"""Location 4 material: 7/8 machine (4+4+6 sixteenths), C minor with a flat fifth in the gears."""
from nota import *
M=lambda s:m(s,14); D=lambda s:d(s,14)
A=M('''G4 2 C5 2 D5 1 D#5 3 D5 2 C5 2 A#4 2 | C5 4 G4 4 F#4 2 F4 2 D#4 2 | G4 2 C5 2 D5 1 D#5 3 F5 2 G5 2 A#5 2 | G#5 4 G5 4 F5 2 D#5 2 D5 2
C6 4 A#5 2 G#5 2 D#5 2 G#5 2 C6 2 | D6 4 C6 2 A#5 2 F5 2 A#5 2 D6 2 | G#5 3 G5 3 F5 2 C5 2 F5 2 G#5 2 | G5 4 F5 2 D5 2 B4 2 D5 2 F5 2'''); AC='Cm Cm Cm Fm G# A# Fm G'
AH=M('''D#4 2 G4 2 G4 1 C5 3 A#4 2 G4 2 G4 2 | G4 4 D#4 4 D#4 2 D4 2 C4 2 | D#4 2 G4 2 A#4 1 C5 3 D5 2 D#5 2 G5 2 | F5 4 C5 4 C5 2 C5 2 G#4 2
G#5 4 G5 2 D#5 2 C5 2 D#5 2 G#5 2 | A#5 4 G#5 2 F5 2 D5 2 F5 2 A#5 2 | F5 3 C5 3 C5 2 G#4 2 C5 2 F5 2 | D5 4 D5 2 B4 2 G4 2 B4 2 D5 2''')
B=M('''G5 6 F5 2 D#5 4 A#4 2 | F5 6 D5 2 A#4 4 D5 2 | D#5 4 G5 4 C6 6 | C6 4 A#5 4 G#5 4 G5 2
G5 4 A#5 4 D#6 6 | D6 4 C6 4 A#5 4 F5 2 | F5 4 G#5 4 C#6 4 C6 2 | B5 8 D6 4 ~G5 2'''); BC='D# A# Cm G# D# A# C# G'
m1='0 . 0 12 . 0 0 . 3 . 5 . 6 7'; m2='0 . 0 12 . 0 0 . 12 . 7 . 12 .'; m3='0 . 12 . 0 . 12 . 0 . 12 . 7 12'
