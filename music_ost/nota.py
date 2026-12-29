"""Short notation. m('D5 3 F5 3 . 2') = token and length pairs; every phrase becomes bars of N steps."""
from ost import midi
NAMES=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
nm=lambda m:NAMES[m%12]+str(m//12-1)
import re
def m(s,N=16):
    o=[]; q=s.replace('|',' ').split(); assert len(q)%2==0,s
    for t,n in zip(q[::2],q[1::2]):
        if '^' in n: n,b=n.split('^'); t+='^'+b
        n=int(n); o+=['.']*n if t=='.' else [t]+['-']*(n-1)
    assert len(o)%N==0,(len(o),s); return [tuple(o[i:i+N]) for i in range(0,len(o),N)]
def g(s,N=16):                                           # one token per step
    o=s.replace('|',' ').split(); assert len(o)%N==0,(len(o),s); return [tuple(o[i:i+N]) for i in range(0,len(o),N)]
def d(s,N=16): return tuple(g(s,N)[0])
def r(p,root,att=0):                                     # degrees in semitones over a root: '0 . 0 12 ~7 -'
    b=midi(root); o=[]
    for t in(p.replace('|',' ').split() if isinstance(p,str) else p): o.append(t if t in'.-' else ('~' if t[0]=='~' else '')+nm(b+int(t.lstrip('~')))+(f'!{att}' if att else ''))
    return tuple(o)
def tr(bar,k):
    o=[]
    for t in bar:
        if t in'.-': o.append(t); continue
        x=re.match(r'^(~?)([A-G][#b]?\d)(.*)$',t); o.append(x[1]+nm(midi(x[2])+k)+x[3])
    return tuple(o)
def q(bar,att): return tuple(t if t in'.-' else t+f'!{att}' for t in bar)      # quieter
def bars(*lanes):                                        # (lead bars, ins), (second bars, ins), bass bars, drum bars
    (l,li),(h,hi),b,dr=lanes; n=len(l); w=lambda x:[x]*n if isinstance(x,tuple) and isinstance(x[0],str) else list(x)
    h=w(h); b=w(b); dr=w(dr); li=[li]*n if isinstance(li,str) else li; hi=[hi]*n if isinstance(hi,str) else hi
    assert len({n,len(h),len(b),len(dr),len(li),len(hi)})==1,(n,len(h),len(b),len(dr),len(li),len(hi)); return [(l[i],li[i],h[i],hi[i],b[i],dr[i]) for i in range(n)]
class Form:
    def __init__(s): s.b=[]; s.p=[]
    def add(s,name,*lanes): s.p.append((name,len(s.b))); s.b+=bars(*lanes); return s
def R(n=1,N=16): return [('.',)*N]*n
def H(n=1,N=16): return [('-',)*N]*n
# ---------------------------------------------------------------- chords
Q={'':(0,4,7),'m':(0,3,7),'dim':(0,3,6),'7':(0,4,10),'sus':(0,5,7),'aug':(0,4,8)}
def tones(c,base,n=4):                                   # chord name -> n tones going up from the first one at or above base
    x=re.match(r'^([A-G][#b]?)(.*)$',c); r0=midi(x[1]+'0')%12; s=sorted((r0+i)%12 for i in Q[x[2]]); b=midi(base); o=[]
    while len(o)<n:
        if b%12 in s: o.append(b)
        b+=1
    return o
def runs(cs,base,pat='0123212301232123',att=0):          # running arpeggios, digits pick a tone, '.' rest, '-' hold
    o=[]
    for c in cs.split(): t=tones(c,base,6); o.append(tuple(x if x in'.-' else nm(t[int(x)])+(f'!{att}' if att else '') for x in pat))
    return o
SH={(4,7):'maj',(3,8):'ma1',(5,9):'ma2',(3,7):'min',(4,9):'mi1',(5,8):'mi2',(3,6):'dim',(5,7):'sus',(4,8):'aug',(4,10):'dom'}
def comp(cs,base,rh,pad=''):                             # one-channel chords (fast arpeggio) in the nearest inversion -> (bars, instruments)
    o=[]; ii=[]; cs=cs.split(); rh=[x.replace(' ','') for x in([rh]*len(cs) if isinstance(rh,str) else rh)]
    for c,h in zip(cs,rh):
        x=re.match(r'^([A-G][#b]?)(.*)$',c); t=tones(c,base,3); k=(t[1]-t[0],t[2]-t[0])
        if x[2] in('dim','sus','aug','7') or k not in SH:
            b=midi(base); r0=midi(x[1]+'0')%12
            while b%12!=r0: b+=1
            t=[b]; k=Q[x[2]][1:]
        o.append(tuple(nm(t[0]) if x=='x' else x for x in h)); ii.append((pad+SH[k].replace('min','min')) if not pad else {'maj':'pmaj','min':'pmin','dim':'pdim','sus':'psus','ma1':'pma1','ma2':'pma2','mi1':'pmi1','mi2':'pmi2','dom':'pmaj','aug':'pmaj'}[SH[k]])
    return o,ii
def bass(cs,p,base='A1'):                                # root pattern moved along the chords, roots kept at or above base
    o=[]
    p=[p]*len(cs.split()) if isinstance(p,str) else p
    for c,x in zip(cs.split(),p):
        z=re.match(r'^([A-G][#b]?)',c)[1]; b=midi(base)
        while b%12!=midi(z+'0')%12: b+=1
        o.append(r(x,nm(b)))
    return o
GAL='0 . 0 0 12 . 0 0 0 . 0 0 12 . 0 0'; OCT='0 12 0 12 0 12 0 12 0 12 0 12 0 12 0 12'; T33='0 0 12 0 0 12 0 0 12 0 0 12 0 12 7 12'; PMP='0 . 0 . 0 . 0 . 0 . 0 . 0 . 12 .'; WLK='0 . 12 0 . 0 7 . 0 . 12 0 . 0 7 12'
def lite(bs,every=8):                                    # fast tracks: only the strong kicks dive through the triangle, so the bass line stays whole
    o=[]
    for b in bs:
        dr=tuple('k' if t=='K' and i%every else 'r' if t=='S' and i%every!=every//2 else t for i,t in enumerate(b[5])); o.append((*b[:5],dr,*b[6:]))
    return o
def tempo(bs,*g): return [(*b[:6],x) for b,x in zip(bs,g)]+bs[len(g):]
