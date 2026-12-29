from ost import Song
from nota import *
b=bars((m('A5 2 G#5 2 ~D5 4 F5 2 E5 2 ~A#4 4 | A4 3 G#4 3 ~D4 10 | D4 8^dive . 8 | . 16'),'cry'),(m('D5 2 C#5 2 ~G#4 4 B4 2 A#4 2 ~E4 4 | D#4 6 ~C#4 10 | C#4 8^dive . 8 | . 16'),'harm'),m('D2 8 G#1 8 | A1 6 ~D2 10 | D2 8 ~A0 8 | A0 8 . 8'.replace('A0','A1')),[d('B . . . . . . . B . . . . . . .'),d('B . . . . . . . b . b . . . . .'),d('B . . . . . . . b . b . . . . .'),d('. . . . b . . . . . . . . . . .')])
S=Song('m2_death',b,groove=(6,6),title='Смерть',loop=None)
