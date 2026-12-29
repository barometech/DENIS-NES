"""Levels are Freedoom E1M1, E1M3 and E1M8 at 1 unit = 32 map units, flattened and cut into convex sectors. y grows north."""
import math
POSS,SPOS,TROO,SARG,BOSS,MED,CLIP,KEY,SHOT=range(9); SIGN=10
def R(x0,y0,x1,y1): return [(x0,y0),(x0,y1),(x1,y1),(x1,y0)]              # clockwise, y up
def C(x0,y0,x1,y1,k=3): return [(x0,y0+k),(x0,y1-k),(x0+k,y1),(x1-k,y1),(x1,y1-k),(x1,y0+k),(x1-k,y0),(x0+k,y0)]
def ring(x0,y0,x1,y1,a0,b0,a1,b1):                                        # pinwheel around a pillar
    return [R(x0,y0,a0,b1),R(x0,b1,a1,y1),R(a1,b0,x1,y1),R(a0,y0,x1,b0)]
L1=dict(name='E1M1 OUTER PRISON',start=(9,41,0),
 sec=[R(6,35,14,47),R(14,37,16,45),R(16,33,56,49),[(30,31),(28,33),(46,33),(44,31)],R(56,35,64,43),   # 0 cell, hall, annex
      R(50,27,54,33),[(42,7),(34,13),(34,21),(38,27),(46,27),(46,7)]]+ring(46,7,78,27,56,13,62,19)+    # 5 yard round the crate
     [R(78,15,101,25),R(89,25,101,39),R(90,39,95,42),                                                  # 11 stores
      [(90,42),(86,50),(100,50),(95,42)],[(86,50),(84,58),(84,70),(88,78),(104,78),(110,66),(108,56),(100,50)], # 14 canyon
      [(62,50),(60,56),(60,76),(66,84),(78,84),(84,70),(84,58),(78,50)],
      R(46,49,50,51),R(42,51,55,79),R(43,80,53,97),R(13,88,43,97),R(18,97,22,103),R(34,97,38,103),     # 17 cell block
      R(10,77,38,87),R(26,59,38,77),R(38,63,42,67),
      [(12,71),(12,76),(13,77),(17,77),(20,75),(20,73),(18,71)],[(10,73),(10,75),(12,76),(12,71)],R(46,79,50,80),R(16,87,20,88)],
 rock={14,15,16},
 doors=[((50,27,54,27),0),((90,39,95,39),0),((46,51,50,51),1),((46,80,50,80),0),((16,88,20,88),0),((42,63,42,67),0),((13,77,17,77),0),((18,97,22,97),0)],
 exit=[27],
 obj=[(POSS,45,43),(POSS,49,46),(POSS,30,36),(POSS,51,24),(POSS,33,74),(SPOS,50,12),(SPOS,66,10),(SPOS,95,33),(SPOS,52,66),(SPOS,30,93),(SPOS,16,93),(SPOS,33,83),
      (TROO,74,21),(TROO,98,22),(TROO,93,60),(TROO,68,76),(TROO,47,72),(TROO,48,58),(TROO,36,101),(SARG,20,81),(SARG,72,60),(SARG,102,72),(SARG,48,90),
      (MED,23,47),(SHOT,61,39),(CLIP,40,34),(CLIP,64,24),(MED,40,12),(CLIP,99,17),(MED,91,37),(CLIP,99,37),(KEY,90,54),(MED,74,67),(CLIP,64,56),(CLIP,44,66),(CLIP,52,83),(MED,20,101),(CLIP,36,99),(MED,35,71),(CLIP,34,61),(SIGN,11,74)])
L2=dict(name='E1M3 WASTE DISPOSAL',start=(65,7,64),
 sec=[R(60,4,70,12),R(63,12,67,13)]+ring(54,13,89,25,66,17,72,21)+                                     # 0 start, 2 yard round the crate
     [R(69,25,79,33),R(55,25,59,37),R(50,37,62,52),R(53,52,57,58),R(44,58,67,63),R(44,63,48,71),R(63,63,67,71),R(53,63,57,77),
      C(48,77,63,92,4),R(63,84,69,88),C(69,79,93,101,4),R(93,92,97,96)]+ring(97,86,118,103,104,92,111,97)+   # 14 north hall, 16 big hall, 18 key
     [R(40,14,54,18),R(26,13,40,24),R(28,24,32,30),C(20,30,38,50,4),R(20,50,36,59),R(20,59,34,71),R(34,60,42,72),   # 22 west
      R(36,72,40,74),R(28,74,42,90),R(23,79,28,83),R(16,76,23,86),                      # 29 locked end, 32 exit
      R(89,17,93,21),R(93,15,99,30),C(88,30,104,47,3),R(90,47,102,56)],                 # 33 east stores
 rock={33,34,35},
 doors=[((54,14,54,18),0),((97,92,97,96),0),((28,24,32,24),0),((36,74,40,74),1),((28,79,28,83),0),((89,17,89,21),0),((53,63,57,63),0)],
 exit=[32],
 obj=[(POSS,57,23),(POSS,80,22),(POSS,57,46),(POSS,24,41),(POSS,30,56),(POSS,39,63),(POSS,101,101),(SPOS,77,30),(SPOS,46,60),(SPOS,65,60),(SPOS,24,34),(SPOS,31,80),(SPOS,84,88),
      (TROO,54,84),(TROO,60,86),(TROO,80,97),(TROO,88,90),(TROO,115,94),(TROO,33,20),(TROO,24,68),(SARG,35,85),(TROO,99,42),(SARG,77,86),(SARG,38,69),(SARG,93,37),
      (CLIP,62,7),(MED,68,7),(CLIP,74,31),(CLIP,52,50),(MED,46,69),(CLIP,65,69),(MED,92,92),(KEY,100,94),(CLIP,102,89),(CLIP,30,33),(MED,35,46),(CLIP,22,57),(MED,31,64),(MED,93,53),(CLIP,99,53),(SIGN,19,81)])
L3=dict(name='E1M8 OUTPOST QUARRY',start=(95,104,192),
 sec=[R(72,94,118,112),R(90,90,100,94),R(84,74,106,90),R(69,74,84,81),R(69,81,76,89),R(106,74,121,81),R(114,81,121,89),
      R(102,66,112,74),R(103,53,111,66),C(100,34,124,53,6),R(92,56,103,62),[(80,48),(80,58),(84,64),(92,64),(92,48)],R(84,64,88,74),   # 11 east pit
      R(106,24,110,34),R(98,24,106,28)]+ring(82,12,98,28,88,17,93,22)+[R(70,14,82,18)]+ring(54,12,70,28,59,17,64,22)+                    # 13 tunnels
     [R(46,22,54,26),R(42,22,46,34),C(36,34,60,53,6),R(42,53,48,66),R(38,66,48,74)]+ring(16,74,50,90,29,80,34,85)+                      # 29 arena
     [R(20,66,24,74),[(16,50),(16,60),(20,66),(30,66),(38,58),(38,50)],R(38,53,42,57),R(30,90,34,94),R(6,94,60,112)],
 rock={0,1,11,12,33,34,37},
 doors=[((106,34,110,34),0),((42,34,46,34),0),((38,74,48,74),0),((30,90,34,90),0)],
 exit=[],
 obj=[(BOSS,30,104),(SARG,40,86),(TROO,88,80),(TROO,102,84),(TROO,72,86),(TROO,118,86),(TROO,107,60),(TROO,84,54),(TROO,61,25),(TROO,92,14),(TROO,30,56),(TROO,52,108),
      (SARG,112,42),(SARG,76,16),(SARG,50,44),(SARG,24,60),(SPOS,96,77),(SPOS,106,48),(SPOS,90,25),(SPOS,66,14),(SPOS,42,44),
      (SHOT,95,97),(CLIP,99,108),(MED,71,84),(MED,119,84),(CLIP,119,77),(MED,82,51),(MED,120,43),(CLIP,108,38),(CLIP,84,14),(MED,56,14),(CLIP,56,26),(CLIP,44,37),(CLIP,36,54),(MED,19,54),(CLIP,22,58),(MED,47,88),(CLIP,18,76),(MED,9,98),(CLIP,57,98)])
def inside(p,s):
    return all((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])<=0 for a,b in zip(s,s[1:]+s[:1]))
def H(x0,y0,x1,y1,P):
    """a hall with free-standing blocks P: rows of rectangles around them"""
    ys=sorted({y0,y1}|{y for p in P for y in(p[1],p[3])}); o=[]
    for a,b in zip(ys,ys[1:]):
        x=x0
        for p in sorted(p for p in P if p[1]<=a and p[3]>=b):
            if p[0]>x: o.append(R(x,a,p[0],b))
            x=p[2]
        if x<x1: o.append(R(x,a,x1,b))
    return o
def at(sec,x,y): return next(i for i,s in enumerate(sec) if inside((x,y),s))
_h=H(26,6,62,28,[(34,11,38,15),(34,19,38,23),(50,11,54,15),(50,19,54,23)]); _a=H(50,42,100,80,[(62,52,68,58),(82,52,88,58),(62,66,68,72),(82,66,88,72)])
L12=dict(name='1C ROLL CALL',start=(12,17,0),sec=[R(8,12,18,22),R(18,15,26,19)]+_h+[R(28,28,34,34),R(41,28,47,34),R(54,28,60,34),R(62,15,70,19),R(70,12,80,36),R(72,36,78,42)]+_a+[R(40,56,50,66),R(100,56,110,66)],
 rock=set(),exit=[],doors=[((18,15,18,19),0),((28,28,34,28),0),((41,28,47,28),0),((54,28,60,28),0),((62,15,62,19),0),((72,36,78,36),1)],
 obj=[(SHOT,14,14),(MED,10,20),(POSS,31,16),(POSS,44,25),(POSS,58,9),(SPOS,46,9),(SPOS,58,25),(TROO,44,31),(TROO,31,31),(SARG,57,31),(KEY,58,33),(MED,43,33),(CLIP,30,33),(CLIP,28,8),(CLIP,60,17),(SPOS,75,14),(TROO,76,30),(MED,71,34),(CLIP,79,34),(CLIP,79,14),
      (BOSS,75,74),(POSS,54,46),(POSS,96,46),(SPOS,45,61),(SPOS,105,61),(SARG,56,76),(SARG,94,76),(MED,42,58),(MED,108,58),(CLIP,42,64),(CLIP,108,64),(CLIP,52,44),(CLIP,98,44)])
_h=H(30,36,72,74,[(38,44,44,50),(50,44,56,50),(62,44,68,50),(38,60,44,66),(50,60,56,66),(62,60,68,66)]); _a=H(80,34,116,76,[(92,48,104,62)])
L22=dict(name='2C BOILER HOUSE',start=(11,55,0),sec=[R(8,50,18,60),R(18,53,30,57)]+_h+[R(46,26,56,36),R(44,14,58,26),R(72,52,80,58)]+_a+[R(92,76,104,84),R(92,26,104,34)],
 rock=set(),exit=[],doors=[((18,53,18,57),0),((46,26,56,26),0),((72,52,72,58),1)],
 obj=[(MED,10,58),(CLIP,10,52),(POSS,34,40),(POSS,34,70),(MED,47,47),(TROO,47,63),(MED,59,55),(CLIP,70,40),(POSS,70,70),(CLIP,53,55),(POSS,51,32),(SPOS,47,18),(TROO,55,18),(KEY,51,16),(MED,46,24),(CLIP,56,24),(CLIP,32,38),(CLIP,70,72),(MED,32,72),(CLIP,70,38),
      (BOSS,108,55),(TROO,98,80),(TROO,98,30),(SPOS,84,38),(SPOS,84,72),(SARG,110,38),(SARG,110,72),(MED,94,82),(MED,94,28),(CLIP,102,82),(CLIP,102,28),(CLIP,82,36),(CLIP,82,74),(CLIP,114,55),(MED,82,45),(MED,82,65),(MED,55,28)])
_s=[C(8,8,26,26,4),R(26,14,38,19),C(38,6,58,28,5),R(46,28,51,40),C(36,40,60,60,5),R(60,47,72,52),C(72,38,96,62,6),R(82,62,87,72),C(70,72,98,94,6),R(58,80,70,85),C(36,72,58,94,5),R(22,80,36,85),C(8,70,22,94,3),R(58,14,74,19),C(74,6,94,26,5)]
L31=dict(name='3A DRIFTS',start=(13,17,0),sec=_s,rock=set(range(15)),exit=[12],doors=[((26,14,26,19),0),((74,14,74,19),0),((22,80,22,85),1),((46,40,51,40),0),((70,80,70,85),0)],
 obj=[(MED,11,12),(CLIP,22,24),(TROO,48,17),(SARG,55,24),(TROO,48,35),(TROO,42,50),(SARG,54,56),(SPOS,54,44),(TROO,66,50),(SARG,84,42),(TROO,92,56),(TROO,76,56),(SPOS,84,67),(SARG,76,80),(TROO,84,90),(SPOS,92,82),(TROO,42,78),(SARG,42,88),(SPOS,52,83),(TROO,84,10),(SARG,90,16),(KEY,84,22),(MED,78,10),(CLIP,90,22),(CLIP,48,9),(CLIP,40,56),(MED,48,57),(CLIP,94,50),(CLIP,74,50),(MED,84,75),(CLIP,95,88),(CLIP,47,91),(MED,39,75),(CLIP,28,82),(SHOT,20,11),(SIGN,13,82)])
_s=[C(50,4,70,20,5),R(57,20,63,28),C(44,28,76,50,7),R(34,36,44,42),C(12,28,34,50,6),R(20,50,26,60),C(8,60,34,84,7),R(76,36,88,42),C(88,26,112,52,7),R(98,52,104,62),C(86,62,114,86,7),R(34,69,46,75),C(46,58,74,88,8),R(74,70,86,76),R(57,88,63,96),C(46,96,74,112,5)]
L41=dict(name='4A THROAT',start=(60,9,64),sec=_s,rock=set(range(16)),exit=[15],doors=[((57,28,63,28),0),((34,69,34,75),0),((74,70,74,76),0),((57,88,63,88),1)],
 obj=[(MED,54,8),(CLIP,66,8),(SARG,60,42),(SARG,50,38),(TROO,70,38),(TROO,39,39),(SPOS,20,34),(SPOS,28,44),(TROO,23,40),(MED,23,55),(TROO,14,72),(TROO,22,80),(SARG,28,72),(TROO,82,39),(SPOS,100,30),(TROO,108,40),(MED,96,46),(SARG,101,57),(TROO,92,74),(SPOS,104,82),(TROO,108,70),(KEY,100,80),(TROO,54,66),(TROO,66,66),(MED,52,76),(SARG,54,82),(SPOS,66,82),(MED,48,46),(CLIP,72,46),(CLIP,15,44),(MED,12,66),(CLIP,28,80),(CLIP,108,32),(MED,92,32),(CLIP,90,82),(CLIP,60,60),(MED,60,85),(MED,70,82),(SIGN,60,103)])
_h=H(40,30,80,50,[(48,37,54,43),(66,37,72,43)]); _a=H(30,58,90,104,[(42,70,48,76),(72,70,78,76),(42,88,48,94),(72,88,78,94),(56,79,64,85)])
L42=dict(name='4C CHOIR',start=(60,10,64),sec=[C(50,6,70,20,4),R(57,20,63,30)]+_h+[R(28,37,40,43),C(8,28,28,52,5),R(80,37,92,43),C(92,28,112,52,5),R(57,50,63,58)]+_a,
 rock=set(range(60)),exit=[],doors=[((57,20,63,20),0),((28,37,28,43),0),((92,37,92,43),0),((57,50,63,50),1)],
 obj=[(MED,54,10),(CLIP,66,10),(SARG,60,40),(TROO,44,33),(TROO,76,33),(SPOS,44,47),(SPOS,76,47),(MED,34,40),(TROO,14,34),(TROO,14,46),(SARG,20,40),(SARG,86,40),(TROO,106,34),(TROO,106,46),(SARG,100,40),(KEY,108,40),(MED,11,40),(CLIP,24,32),(CLIP,24,48),(MED,96,32),(CLIP,96,48),
      (BOSS,60,96),(SARG,36,64),(SARG,84,64),(TROO,36,98),(TROO,84,98),(TROO,52,72),(TROO,68,72),(MED,33,61),(MED,87,61),(CLIP,33,101),(CLIP,87,101),(CLIP,33,81),(CLIP,87,81),(MED,33,90),(MED,87,90),(MED,60,45)])
_h=H(10,30,110,90,[(24,44,44,60),(60,40,84,56),(30,70,50,82),(72,68,96,82)])
L51=dict(name='5A THE YARD',start=(60,18,64),sec=[R(56,14,64,30)]+_h+[R(26,46,42,58),R(32,58,36,60),R(62,42,82,54),R(70,40,74,42),R(32,72,48,80),R(38,70,42,72),R(74,70,94,80),R(82,68,86,70),R(56,90,64,96),R(48,96,72,110)],
 rock=set(),exit=[],doors=[((32,60,36,60),0),((70,40,74,40),0),((38,70,42,70),0),((82,68,86,68),0),((56,90,64,90),1)],
 obj=[(MED,58,16),(CLIP,62,16),(SPOS,40,36),(SPOS,80,34),(TROO,18,52),(TROO,52,50),(SPOS,52,62),(TROO,96,48),(SARG,104,60),(SARG,14,80),(TROO,60,64),(SPOS,60,78),(MED,104,80),(SARG,34,52),(POSS,40,48),(MED,28,48),(CLIP,40,56),(SARG,72,48),(POSS,80,52),(CLIP,64,44),(MED,80,44),(POSS,40,76),(TROO,46,78),(CLIP,34,74),(MED,34,78),(SARG,84,75),(TROO,90,78),(KEY,92,72),(CLIP,76,78),(TROO,60,93),(CLIP,12,32),(CLIP,108,32),(MED,108,88),(CLIP,12,88),(MED,12,60),(MED,62,33),(SIGN,60,104)])
L51['exit']=[len(L51['sec'])-1]
_h=H(46,22,78,70,[(52,28,56,32),(68,28,72,32),(52,40,56,44),(68,40,72,44),(52,52,56,56),(68,52,72,56)]); _a=H(36,76,88,112,[(58,90,66,98)])
L52=dict(name='5C DOOR NINE',start=(62,9,64),sec=[R(56,6,68,16),R(59,16,65,22)]+_h+[R(34,33,46,39),R(20,26,34,46),R(78,33,90,39),R(90,26,104,46),R(58,70,66,76)]+_a,
 rock=set(),exit=[],doors=[((59,16,65,16),0),((34,33,34,39),0),((90,33,90,39),0),((58,70,66,70),1)],
 obj=[(MED,58,8),(CLIP,66,8),(SHOT,62,14),(SARG,62,36),(TROO,49,26),(TROO,75,26),(SPOS,49,48),(CLIP,75,48),(TROO,62,48),(SARG,62,60),(CLIP,49,66),(TROO,75,66),(SARG,40,36),(TROO,24,30),(TROO,24,42),(SARG,30,36),(SPOS,84,36),(TROO,100,30),(TROO,100,42),(KEY,22,36),(MED,102,36),(CLIP,102,28),(CLIP,102,44),(MED,32,28),(CLIP,32,44),(MED,62,66),
      (BOSS,62,106),(SARG,42,82),(SARG,82,82),(TROO,42,106),(TROO,82,106),(MED,38,78),(MED,86,78),(CLIP,38,110),(CLIP,86,110),(CLIP,38,94),(CLIP,86,94),(MED,38,102),(MED,86,102),(MED,52,59)])
LEVELS=[L1,L12,L2,L22,L31,L3,L41,L42,L51,L52]     # two first-person parts for each of the five locations
def clash(r,s):                                                            # do a rectangle and a convex room share any floor?
    q=R(*r)
    for p in(q,s):
        for a,b in zip(p,p[1:]+p[:1]):
            n=(b[1]-a[1],a[0]-b[0]); d=lambda v:n[0]*v[0]+n[1]*v[1]
            if max(map(d,q))<=min(map(d,s)) or max(map(d,s))<=min(map(d,q)): return False
    return True
def secret(L):
    """a hidden cell 6x6 behind a plain wall, as far from the start as the map allows; the wall is a door of type 5"""
    S=L['sec']; c=[]; lock=[(d[:2],d[2:]) for d,k in L['doors'] if k==1]
    def touch(s,o):                                                        # a common piece of wall that is not the locked door
        for a,b in zip(s,s[1:]+s[:1]):
            for p,q in zip(o,o[1:]+o[:1]):
                cr=lambda v:(b[0]-a[0])*(v[1]-a[1])-(b[1]-a[1])*(v[0]-a[0])
                if cr(p) or cr(q): continue
                k=0 if a[0]!=b[0] else 1; lo=max(min(a[k],b[k]),min(p[k],q[k])); hi=min(max(a[k],b[k]),max(p[k],q[k]))
                if hi>lo and not any(cr(u)==0 and cr(w)==0 for u,w in lock): return True
        return False
    free=[i for i,s in enumerate(S) if inside(L['start'][:2],s)][:1]                                  # rooms one can enter before the key is used
    for i in free: free+=[j for j in range(len(S)) if j not in free and touch(S[i],S[j])]
    for i,s in enumerate(S):
        if i in L['exit'] or i not in free: continue
        for a,b in zip(s,s[1:]+s[:1]):
            v=a[0]==b[0]; k=1 if v else 0
            if not v and a[1]!=b[1]: continue
            lo,hi=sorted((a[k],b[k]))
            for t in range(lo+1,hi-6):
                for sg in(1,-1):
                    r=((a[0],t,a[0]+6,t+6) if sg>0 else (a[0]-6,t,a[0],t+6)) if v else ((t,a[1],t+6,a[1]+6) if sg>0 else (t,a[1]-6,t+6,a[1]))
                    if min(r)<3 or max(r)>124 or any(clash(r,o) for o in S): continue
                    g=(r[0]-1,r[1]-1,r[2]+1,r[3]+1)
                    if sum(clash(g,o) for o in S)>1: continue          # nothing else may touch the cell
                    if any(o[0]==SIGN and abs(o[1]-(r[0]+3))+abs(o[2]-(r[1]+3))<14 for o in L['obj']): continue
                    mid=abs(t+3-(lo+hi)/2); c.append((abs(r[0]+3-L['start'][0])+abs(r[1]+3-L['start'][1])-mid*2,r,i,(a[0],t,a[0],t+6) if v else (t,a[1],t+6,a[1])))
    assert c,('no place for a secret',L['name']); _,r,i,d=max(c); x,y=r[0]+3,r[1]+3
    L['sec']=S+[R(*r)]; L['doors']=L['doors']+[(d,3)]; L['rock']=set(L['rock'])|({len(S)} if i in L['rock'] else set()); L['obj']=[(CLIP,x-1,y),(MED,x+1,y),(CLIP,x,y+1)][:42-len(L['obj'])]+L['obj']; L['secret']=len(S); print('secret',L['name'],r,'from room',i)
for _l in LEVELS: secret(_l)
def comp(L):
    S=[list(s) for s in L['sec']]; allv={v for s in S for v in s}
    for d,_ in L['doors']: allv|={d[:2],d[2:]}
    P=[]
    for s in S:
        o=[]
        for a,b in zip(s,s[1:]+s[:1]):
            on=[v for v in allv if v not in(a,b) and (b[0]-a[0])*(v[1]-a[1])==(b[1]-a[1])*(v[0]-a[0]) and min(a[0],b[0])<=v[0]<=max(a[0],b[0]) and min(a[1],b[1])<=v[1]<=max(a[1],b[1])]
            o+=[a]+sorted(on,key=lambda v:abs(v[0]-a[0])+abs(v[1]-a[1]))
        P.append(o)
    edge={(a,b):i for i,s in enumerate(P) for a,b in zip(s,s[1:]+s[:1])}
    for (a,b) in [(d[:2],d[2:]) for d,_ in L['doors']]:   # a door must be the only opening between its two rooms
        i,j=edge[(a,b)],edge[(b,a)]; n=[e for e in edge if edge[e]==i and edge.get(e[::-1])==j]; assert len(n)==1,('gap beside door',a,b,n)
    # drop vertices that split a solid wall for no reason
    for i,s in enumerate(P):
        k=0
        while k<len(s):
            a,b,c=s[k-1],s[k],s[(k+1)%len(s)]
            if (b[0]-a[0])*(c[1]-b[1])==(b[1]-a[1])*(c[0]-b[0]) and (b,a) not in edge and (c,b) not in edge: s.pop(k)
            else: k+=1
    V=[]; vi=lambda v:(V.index(v) if v in V else (V.append(v) or len(V)-1)); XY={}
    W=[]; ST=[]; doors={}; DT=[(0,0,0)]*10
    for d,l in L['doors']: a,b=d[:2],d[2:]; assert (a,b) in edge and (b,a) in edge,('door',d,L['name']); k=len(doors)//2+1; assert k<10 and (a[0]==b[0] or a[1]==b[1]); XY[('m',k)]=b; DT[k]=(vi(('m',k)),)+a; doors[(a,b)]=(k,l,0); doors[(b,a)]=(k,l,1)
    for i,s in enumerate(P):
        ST.append(len(W))
        for a,b in zip(s,s[1:]+s[:1]):
            ang=round(math.atan2(b[0]-a[0],-(b[1]-a[1]))*128/math.pi)&255   # outward normal of clockwise edge
            n=edge.get((b,a),255); ty=0
            if n!=255: ty=1
            o=0 if abs(math.cos(ang*math.pi/128))>.5 else 1; mt=i in L['rock']
            if n==255 and i in L['exit']: ty=4
            t=(n,ang,o)
            def add(p,q,ty,k): W.append((vi(p),vi(q),ty,n,ang,o,k,o+6*mt,o*4+16*mt))
            if (a,b) in doors:                       # the leaf a-m slides back into jamb a; m-b is the gap
                k,l,r=doors[(a,b)]; m=('m',k)
                if r: add(a,m,1,k); add(m,b,2+l,k)
                else: add(a,m,2+l,k); add(m,b,1,k)
            else: add(a,b,ty,0)
    ST.append(len(W))
    fs=lambda p:[i for i,s in enumerate(L['sec']) if inside(p,s)][0]
    for px in range(4,508,3):                         # no two rooms may overlap
        for py in range(4,508,3):
            q=(px/4+.01,py/4+.013); n=[i for i,s in enumerate(L['sec']) if inside(q,s)]; assert len(n)<2,('overlap',L['name'],q,n)
    # reachability
    seen={fs(L['start'][:2])}; q=list(seen)
    while q:
        i=q.pop()
        for w in W[ST[i]:ST[i+1]]:
            if w[3]!=255 and w[3] not in seen: seen.add(w[3]); q.append(w[3])
    assert len(seen)==len(S),(L['name'],'unreachable',set(range(len(S)))-seen)
    for t,x,y in L["obj"]: assert any(inside((x,y),s) for s in L["sec"]),("object outside",L["name"],t,x,y)
    ob=[(t,x,y,fs((x,y))) for t,x,y in L['obj']]
    print(L['name'],'sectors',len(S),'walls',len(W),'verts',len(V),'objects',len(ob)); assert len(W)<256 and len(V)<256 and len(ob)<=42
    st=L['start']; d=bytes([len(V),len(W),len(S)+1,len(ob),st[0],st[1],st[2],fs(st[:2])])
    for k in range(3): d+=bytes(t[k] for t in DT)
    for k in(0,1): d+=bytes(XY.get(v,v)[k] for v in V)
    for k in range(9): d+=bytes(w[k] for w in W)
    d+=bytes(ST)+bytes(1 if i in L['exit'] else 0 for i in range(len(S)+1))
    for k in range(4): d+=bytes(o[k] for o in ob)
    return d
if __name__=='__main__':
    for l in LEVELS: print(len(comp(l)))
