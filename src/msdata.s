.py
def bs(n,l): emit(f'{n}: .byte '+','.join(str(v) for v in l))
bs('KPB',[MSBANK+w[0] for w in WHERE]); bs('KPL',[w[1]&255 for w in WHERE]); bs('KPH',[w[1]>>8 for w in WHERE])
.endpy
