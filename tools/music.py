"""Music (original) and frame-by-frame sound effects. Delta samples are Freedoom sounds."""
import numpy as np, math, struct
PATS=[]; _P={}
def pat(vals):
    k=tuple(vals); assert len(k)==16,(len(k),k)
    if k not in _P: _P[k]=len(PATS); PATS.append(list(k))
    return _P[k]
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def n(t):                                  # 'E2', 'F#3', '.' rest, '-' hold
    if t=='.': return 0
    if t=='-': return 255
    m=12*(int(t[-1])+1)+N[t[0]]+(1 if '#' in t else 0)-32; assert 1<=m<72,t; return m
def p(s,tr=0): return pat([v if v in(0,255) else v+tr for v in map(n,s.split())])
def d(s): return pat(['.KSHO'.index(c) for c in s])           # Kick Snare Hat Open
R=p('. . . . . . . . . . . . . . . .'); H=pat([255]*16)
def chord(t): return pat([n(t)]+[255]*15)
def chord2(a,b): return pat([n(a)]+[255]*7+[n(b)]+[255]*7)
rock=d('K.HHS.H.KKHHS.HO'); fast=d('K.S.K.S.KKS.K.SS'); slow=d('K.....H.S...H.H.'); heavy=d('K..K..S.K.K...S.'); fill=d('K.HHS.SSKSKSSSSS'); tom=d('K.......K.......'); hat=d('H.H.H.H.H.H.H.HO')
# --- level 1: E minor chug
a1=p('E2 E2 E3 E2 E2 D3 E2 E2 C3 E2 E2 A#2 E2 B2 C3 B2'); a2=p('G2 G2 G3 G2 G2 F3 G2 G2 D#3 G2 G2 C#3 G2 D3 D#3 D3'); a3=p('C3 C3 C4 C3 C3 B2 C3 C3 A2 A2 A3 A2 B2 B2 B3 B2')
l1=p('E4 - - G4 - - B4 - A#4 - - A4 - - G4 -'); l2=p('F#4 - G4 - E4 - - - . . B3 - D4 - D#4 -'); l3=p('G4 - - A#4 - - D5 - C#5 - - C5 - - A#4 -'); l4=p('C5 - B4 - G4 - E4 - A4 - G4 - F#4 - D#4 -')
S1=[7,[[a1,R,R,rock],[a1,R,R,rock],[a1,l1,chord('E3'),rock],[a1,l2,H,rock],[a2,l3,chord('G3'),rock],[a1,l2,chord('E3'),rock],[a3,l4,chord2('C4','B3'),rock],[a1,l2,chord('E3'),fill]]]
# --- level 2: slow sewer pulse in D
b1=p('D2 - . D2 - . D2 - . . F2 - E2 - C#2 -'); b2=p('A#2 - . A#2 - . A#2 - . . D3 - C3 - A2 -')
m1=p('A4 - - - - - F4 - G#4 - - - - - - -'); m2=p('A4 - - - A#4 - A4 - F4 - E4 - D4 - - -'); m3=p('D5 - - - C5 - A#4 - A4 - - - G4 - F4 -')
S2=[9,[[b1,R,chord('D3'),slow],[b1,R,H,slow],[b1,m1,chord('D3'),slow],[b1,m2,H,slow],[b2,m3,chord('G3'),slow],[b1,m1,chord('D3'),slow],[b2,m3,chord('G3'),heavy],[b1,m2,chord('D3'),heavy]]]
# --- level 3: the quarry, double time in C# with the king's motif
c1=p('C#2 C#2 C#2 C#3 C#2 C#2 E2 C#2 C#2 G2 C#2 C#2 F#2 C#2 E2 D2'); c2=p('A2 A2 A2 A3 A2 A2 C3 A2 G#2 G#2 G#2 G#3 G#2 B2 G#2 D3')
k1=p('C#5 - - - - - B4 - G#4 - - - E4 - - -'); k2=p('F#4 - - - G4 - - - G#4 - E4 - C#4 - - -'); k3=p('A4 - C5 - E5 - D5 - B4 - G#4 - B4 - D5 -')
S3=[6,[[c1,R,R,heavy],[c1,R,R,fast],[c1,k1,chord('C#3'),fast],[c1,k2,H,fast],[c2,k3,chord2('A3','G#3'),fast],[c1,k1,chord('C#3'),fast],[c2,k3,chord2('A3','G#3'),fast],[c1,k2,chord('C#3'),fill]]]
# --- title: slow organ-like dread
t1=p('A2 - - - - - - - A2 - - - - - G2 -'); t2=p('F2 - - - - - - - F2 - - - - - G2 -'); t3=p('D2 - - - - - - - D2 - - - - - E2 -'); t4=p('E2 - - - - - - - E2 - - - G#2 - B2 -')
u1=p('A3 - C4 - E4 - A4 - G#4 - E4 - C4 - E4 -'); u2=p('A3 - C4 - F4 - A4 - C5 - A4 - F4 - C4 -'); u3=p('A3 - D4 - F4 - A4 - F4 - D4 - F4 - A4 -'); u4=p('G#3 - B3 - E4 - G#4 - B4 - G#4 - E4 - D4 -')
T=[8,[[t1,u1,chord('A3'),R],[t2,u2,chord('F3'),R],[t3,u3,chord('D3'),R],[t4,u4,chord('E3'),tom],[t1,u1,chord('A3'),slow],[t2,u2,chord('F3'),slow],[t3,u3,chord('D3'),slow],[t4,u4,chord('E3'),fill]]]
# --- cutscene tension, and the ending
q1=p('A2 - - - - - - - - - - - - - - -'); q2=p('G#2 - - - - - - - - - - - - - - -'); v1=p('. . . . E4 - - - - - - - D#4 - - -'); v2=p('. . . . B3 - - - - - - - C4 - - -')
Q=[9,[[q1,R,R,tom],[q1,v1,R,tom],[q2,v2,chord('F3'),tom],[q2,v1,H,tom]]]
e1=p('C3 - - - G2 - - - C3 - - - G2 - - -'); e2=p('F2 - - - C3 - - - G2 - - - D3 - - -'); w1=p('E4 - - G4 - - C5 - B4 - G4 - - - - -'); w2=p('A4 - - C5 - - F5 - D5 - B4 - G4 - - -')
END=[8,[[e1,w1,chord('C3'),slow],[e2,w2,chord2('F3','G3'),slow],[e1,w1,chord('C3'),slow],[e2,w2,chord2('F3','G3'),slow]]]
SONGS=[S1,S2,S3,T,Q,END]; TITLE,TENSE,ENDING=3,4,5
# ---- effects: (priority, sample, [frames of (duty|volume, period/8, noise volume, noise period)])
r=np.random.RandomState(3)
def sw(f0,f1,k,v0,v1,duty=0x80,nv0=0,nv1=0,np0=0,np1=0,wob=0):
    o=[]
    for i in range(k):
        t=i/max(1,k-1); f=f0*(f1/f0)**t*(1+wob*math.sin(i*2.1)); o.append((duty|max(1,round(v0+(v1-v0)*t)),max(2,min(255,round(1789773/16/f/8))),max(0,round(nv0+(nv1-nv0)*t)),round(np0+(np1-np0)*t)&15))
    return o
FX=[(6,0,sw(900,120,4,12,8,0x40,15,12,3,6)+sw(120,70,6,6,1,0x40,10,1,7,10)),                                   # 0 pistol
    (7,1,sw(260,60,4,13,9,0x00,15,14,6,9)+sw(60,55,8,7,1,0,12,2,10,13)+[(1,200,0,0)]*4+sw(700,650,2,1,1,0x80,9,4,2,2)+[(1,200,0,0)]*3+sw(500,460,2,1,1,0x80,8,3,4,4)), # 1 shotgun + pump
    (4,0,sw(300,170,5,9,3,0x40,7,1,8,10)),                                                                     # 2 hit
    (5,2,sw(330,70,20,9,2,0x40,8,1,9,14,.12)),                                                                 # 3 monster dies
    (3,0,sw(70,130,16,8,5,0x40,5,3,12,10)+sw(60,55,3,10,3,0,12,3,13,14)),                                      # 4 door
    (3,0,sw(140,140,5,9,9,0x40)+[(1,200,0,0)]*3+sw(110,110,8,9,5,0x40)),                                      # 5 locked
    (6,0,sw(420,130,10,12,4,0x40,9,1,6,9,.1)),                                                                # 6 player hurt
    (5,0,sw(660,660,3,9,7)+sw(880,880,3,9,7)+sw(1320,1320,7,9,2)),                                            # 7 pickup
    (3,0,sw(90,210,8,8,8,0x40,3,5,12,9,.2)+sw(200,80,12,8,2,0x40,5,1,9,13,.2)),                               # 8 monster wakes
    (4,0,sw(180,620,6,8,6,0x00,8,6,11,6)+sw(600,300,6,5,1,0,5,1,7,9)),                                        # 9 fireball / enemy shot
    (1,0,[(3,60,0,0)]),                                                                                       # 10 letter
    (8,2,sw(60,150,14,12,12,0x40,8,10,14,10,.25)+sw(150,38,34,12,2,0x40,10,2,10,15,.25)),                     # 11 boss roar
    (7,0,sw(440,440,4,10,8)+sw(554,554,4,10,8)+sw(659,659,4,10,8)+sw(880,880,14,11,1))]                       # 12 key / weapon
SAMP=[('DSSHOTGN',14,41,1.0),('DSPODTH1',12,33,1.0)]         # lump, rate index, 1/16 blocks, speed
def samples(W):
    import dmc,soundfile as sf,io
    o=[]
    for n_,ri,blk,sp in SAMP:
        b=W.get(n_); _,sr,cnt=struct.unpack('<HHI',b[:8]); x=np.frombuffer(b[8+16:8+cnt-16],np.uint8)/127.5-1; rate=dmc.RATE[ri]; e=np.abs(x); s=np.flatnonzero(e>.08*e.max())[0]; m=(blk*16+1)*8; t=s+np.arange(m)*sr*sp/rate; y=np.interp(t,np.arange(len(x)),x,right=0)
        y=dmc.shape(y,rate,2.6); y*=np.minimum(1,np.linspace(6,0,m)); data,_=dmc.encode(y); assert len(data)==blk*16+1,(len(data),blk*16+1); o.append((ri,blk,data))
    return o
