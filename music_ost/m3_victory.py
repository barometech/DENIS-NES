from ost import Song
from nota import *
b=bars((m('C#5 1 C#5 1 . 1 C#5 1 F#5 4 A#5 2 B5 2 C#6 4 | D6 4 B5 2 D6 2 E6 4 C#6 2 E6 2 | F#6 2 . 1 C#6 1 F#6 2 . 1 C#6 1 A#5 1 C#6 1 F#5 1 A#5 1 C#6 1 F#6 1 A#5 1 C#6 1 | F#6 12 . 4 | . 16'),['lead','lead','lead','solo','lead']),
 (m('A#4 1 A#4 1 . 1 A#4 1 C#5 4 F#5 2 G#5 2 A#5 4 | B5 4 G5 2 B5 2 C#6 4 A5 2 C#6 2')+comp('F#','A#3','x.xx.xx.x.x.x.x.')[0]+m('A#4 12 . 4 | . 16'),['harm','harm',comp('F#','A#3','x')[1][0],'pma1','harm']),
 m('F#2 1 F#2 1 . 1 F#2 1 F#3 2 F#2 2 F#2 2 E2 2 C#2 4 | D2 2 D3 2 D2 2 D3 2 E2 2 E3 2 E2 2 G#2 2 | F#2 2 F#3 2 F#2 2 F#3 2 C#3 2 A#2 2 G#2 2 C#2 2 | F#2 12 . 4 | . 16'),
 [d('X X . X X . H . K . K . S . S .'),d('C . H . S . H . C . H . S S S S'),d('C . K K S . K K S . S S T U V V'),d('C . . . . . . . . . . . . . . .'),d('. '*16)])
S=Song('m3_victory',b,groove=(6,5),title='Победа',loop=None)
