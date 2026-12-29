"""Packs the soundtrack into 8 KB banks for $8000.  From the game's build:  import build_ost; B,TABLE,DPCM,info=build_ost.build(zp=..,ram=..,fxp=..,dfx=..,dpcm=..)
B = bank images, TABLE = {name: (bank, song)}, DPCM = shared samples (goes to `dpcm`, 64-byte aligned, $C000-$FFFF).
In the game: map B[bank] at $8000, A = song, jsr $8003 once; then jsr $8000 every TV frame; jsr $8006 after anything else wrote to the chip.
Alone:  python build_ost.py  -> rom/bank*.bin, rom/dpcm.bin, rom/ost.json"""
import os,sys,json,importlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import ost
LAYOUT=[['s01_shooter','s01_2d'],['s02_shooter','s02_2d'],['s03_shooter','s03_2d'],['s04_shooter','s04_2d'],['s05_shooter','s05_2d']]; REST=['b1_boss','c3_rage','c1_horror','m1_title','c2_grief','m2_death','m3_victory']
ALL=sum(LAYOUT,[])+REST
def build(**k):
    S={n:importlib.import_module(n).S for n in ALL}; G=[list(g) for g in LAYOUT]
    def fit(g):
        try: return ost.bank([S[n] for n in g],**k)
        except OverflowError: return None
    for n in REST:                                       # each remaining track goes to the first bank with room
        for g in G:
            if fit(g+[n]): g.append(n); break
        else: G.append([n])
    R=[fit(g) for g in G]; assert all(R)
    return [r[0] for r in R],{n:(i,j) for i,g in enumerate(G) for j,n in enumerate(g)},ost.blob,[r[1] for r in R]
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8'); B,T,D,I=build(); os.makedirs(HERE+'/rom',exist_ok=True)
    for i,b in enumerate(B): open(f'{HERE}/rom/bank{i}.bin','wb').write(b)
    open(HERE+'/rom/dpcm.bin','wb').write(D); sz={k:v for i in I for k,v in i['sizes'].items()}
    json.dump(dict(songs={n:dict(bank=b,song=s,bytes=sz[n],title=importlib.import_module(n).S.title) for n,(b,s) in T.items()},banks=I,dpcm=len(D)),open(HERE+'/rom/ost.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('банков',len(B),'DPCM',len(D),'сумма данных',sum(sz.values()))
    for i,x in enumerate(I): print(i,[n for n,(b,_) in T.items() if b==i],{k:v for k,v in x.items()})
