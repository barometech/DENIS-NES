"""Location 5 material: B harmonic minor, organ and steel; circle of fifths, and a three-voice invention for the breakdown."""
from nota import *
A=m('''F#5 2 B5 2 A#5 2 B5 2 C#6 2 D6 4 C#6 2 | B5 2 G5 2 F#5 2 G5 2 E5 4 . 2 F#5 2 | G5 2 C#6 2 B5 2 C#6 2 A#5 4 F#5 4 | B5 6 F#5 2 D5 4 F#5 4
D6 2 B5 2 A5 2 B5 2 G5 2 D6 4 B5 2 | C#6 2 A5 2 G5 2 A5 2 E5 2 C#6 4 A5 2 | F#6 4 E6 2 D6 2 C#6 2 B5 2 A#5 2 C#6 2 | B5 4 . 2 F#5 2 G5 2 F#5 2 E5 2 C#5 2'''); AC='Bm Em F# Bm G A F# Bm'
AH=m('''D5 2 F#5 2 F#5 2 F#5 2 A#5 2 B5 4 A#5 2 | G5 2 E5 2 D5 2 E5 2 B4 4 . 2 D5 2 | E5 2 A#5 2 G5 2 A#5 2 F#5 4 C#5 4 | F#5 6 D5 2 B4 4 D5 4
B5 2 G5 2 F#5 2 G5 2 D5 2 B5 4 G5 2 | A5 2 E5 2 E5 2 E5 2 C#5 2 A5 4 E5 2 | C#6 4 C#6 2 B5 2 A#5 2 F#5 2 F#5 2 A#5 2 | F#5 4 . 2 D5 2 E5 2 D5 2 C#5 2 A#4 2''')
B=m('''F#5 4 ~B5 6 C#6 2 D6 4 | E6 6 D6 2 B5 4 G5 4 | A5 4 ~C#6 6 D6 2 E6 4 | F#6 6 E6 2 D6 4 A5 4 | B5 2 D6 2 G6 4 F#6 4 D6 4 | E6 6 C#6 2 G5 4 B5 4 | A#5 4 C#6 4 E6 4 ~F#6 4 | F#6 4 D6 4 B5 4 A#5 4'''); BC='Bm Em A D G C#dim F# Bm'
S1=m('B4 4 F#5 4 D5 2 C#5 2 B4 2 A#4 2 | B4 2 C#5 2 D5 2 E5 2 F#5 2 G5 2 E5 2 C#5 2')
IL=S1+m('C#5 4 A5 4 F#5 4 G#5 4 | A5 4 F#5 4 E5 4 D5 4 | D5 2 E5 2 F#5 4 B5 4 F#5 4 | F#5 4 B5 4 A#5 4 G5 4 | A#5 2 C#6 2 E6 2 C#6 2 G5 2 F#5 2 E5 2 C#5 2 | A#5 8 F#5 2 G5 2 A#5 2 C#6 2')
IH=R(2)+[tr(x,-5) for x in S1]+m('B4 4 D5 4 F#4 4 D5 2 C#5 2 | D5 4 F#5 4 C#5 4 B4 4 | C#5 2 E5 2 G5 2 E5 2 E5 2 C#5 2 A#4 2 G4 2 | E5 8 C#5 2 E5 2 F#5 2 A#5 2')
IB=R(2)+m('F#2 8 . 8 | . 16')+[tr(x,-24) for x in S1]+m('F#2 2 F#3 2 F#2 2 F#3 2 F#2 2 F#3 2 F#2 2 F#3 2 | F#2 1 F#2 1 F#3 1 F#2 1 F#2 1 F#3 1 F#2 1 F#2 1 F#3 1 F#2 1 F#2 1 F#3 1 E3 1 D3 1 C#3 1 A#2 1')
