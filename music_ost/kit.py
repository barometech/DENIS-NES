"""Timbres, drums, bends and samples. The battle track's own set comes from music_demo/render.py untouched; the rest is new."""
import render as R0
INS={}
def ins(n,vol,duty,pit=(0,),vib=0,det=0,own=0,el=None,pl=None):
    """vol/duty per frame, last value held (or loop from el); pit semitones per frame, loop from pl; vib = depth divisor, smaller is wider"""
    at=lambda s,i:s[min(i,len(s)-1)]; L=max(len(vol),len(duty)); INS[n]=dict(env=[at(duty,t)<<6|0x30|at(vol,t) for t in range(L)],pit=tuple(pit),vib=vib,det=det,own=int(own),el=L-1 if el is None else el,pl=len(pit)-1 if pl is None else pl)
for n,(v,d,a) in R0.INS.items():
    arp=n in R0.ARPS; ins(n,v,d,a,vib=260 if n=='solo' else 340 if n in('lead','swell','harm','echo') else 0,det=int(n in('echo','harm')),own=n in R0.OWNTAIL,pl=0 if arp else None)
DR=dict(R0.DR); SMP=dict(R0.SMP); ORDER=list(R0.ORDER); BEND={}
# ---------------------------------------------------------------- new timbres
A=lambda n,vol,duty,pit,own=1,**k: ins(n,vol,duty,pit,own=own,pl=0,**k)          # looping arpeggio
STAB,SD=R0.stab
A('dim',STAB,SD,(0,3,6)); A('sus',STAB,SD,(0,5,7)); A('mi1',STAB,SD,(0,4,9)); A('ma1',STAB,SD,(0,3,8)); A('mi2',STAB,SD,(0,5,8)); A('ma2',STAB,SD,(0,5,9)); A('m7',STAB,SD,(0,3,7,10)); A('mj7',STAB,SD,(0,4,7,11)); A('aug',STAB,SD,(0,4,8))
PADV=[3,4,5,6,7,7,7,7,6,6,6,6,5]
A('pmin',PADV,[1],(0,3,7),own=0); A('pmaj',PADV,[1],(0,4,7),own=0); A('pdim',PADV,[1],(0,3,6),own=0); A('psus',PADV,[1],(0,5,7),own=0); A('pmi1',PADV,[1],(0,4,9),own=0); A('pma1',PADV,[1],(0,3,8),own=0); A('pmi2',PADV,[1],(0,5,8),own=0); A('pma2',PADV,[1],(0,5,9),own=0)
A('pow',[13,13,12,11,10,9,8,8,7,7,6,6,5],[2,2,1],(0,0,7,7),own=1); A('powl',[12,12,11,11,10,10,10,9,9,9,8],[2,2,1],(0,0,7,7),own=0); A('clus',[4,5,6,7,8,9,9,8],[2,1],(0,1,6),own=0)
ins('brass',[7,10,12,13,12,11,11,10,10,10,9],[0,1,1,2,2,2,1],[-1,0],vib=300); ins('scream',[12,14,13,13,12,12,12,11],[2,2,1,1,0,0,1,1,2],[-3,-1,0],vib=110)
ins('wah',[12,12,11,10,9,8,6,5,4,2,0,0,3,2,1,0],[0,0,1,1,2,2,1,1,0],[12,0],own=1); ins('bell',[12,10,9,8,7,7,6,6,5,5,4,4,4,3,3,3,2,2,2,2,1],[0,0,0,1],[12,0,0],own=1)
ins('glass',[6,7,8,7,6,5,4,5],[0],[0],vib=200,el=0); ins('pwm',[9,10,11,11,10,10,10,10,9,9,9,9,9,9,9,9],[0,0,0,0,1,1,1,1,2,2,2,2,1,1,1,1],[0],vib=340,el=0)
ins('flute',[5,7,8,9,9,8,8],[2,2,2],[-2,-1,0],vib=200); ins('cry',[6,8,9,10,11,11,10,10,9,9,9,8,8,8,7],[2,2,1],[-2,-1,0],vib=150); ins('low',[11,12,11,10,9,8,7,6,5,4,3,2],[1,1,0],[12,0],own=1)
ins('oct',[12,11,10,9,8,7,6,6,5,5,4,4,3],[1],[0,0,12,12],pl=0,own=1); ins('soft',[5,6,7,7,6,6,6,5],[1],[0],vib=300); ins('drone',[2,3,4,5,6,7,8,8,8,7,6,6],[1,1,1,0,0,0,2,2,2],[0],vib=90,det=1)
ins('horn',[4,6,8,9,10,11,11,11,10],[2,2,1],[-1,0],vib=260); ins('acid',[12,12,11,11,10,9,8,7,6,5,4,3],[2,0,1,0,2,0,1,0,0],[0],own=1)
# ---------------------------------------------------------------- bends: signed period offsets, 'L<i>' loops
BEND.update(scoop=(24,20,15,10,6,3,1),dive=tuple([0]*6+[int(1.35*i*i/6)+1 for i in range(1,24)]+['L28']),fall=tuple([0]*3+[3*i for i in range(1,40)]+['L41']),
 siren=(0,3,6,9,12,14,15,14,12,9,6,3,0,-3,-6,-8,-9,-8,-6,-3,'L0'),tvib=tuple([0]*16+[0,1,3,4,3,1,0,-1,-3,-4,-3,-1,'L16']),rise=tuple(range(100,0,-4)),grow=(12,-10,8,-12,10,-8,'L0'),yelp=(-20,-12,-4,6,4,2))
# ---------------------------------------------------------------- new drums
nz=R0.nz; KT=R0.KT; import numpy as np
def growl():                                             # one more shared sample: a metal beast, usable from a snarl (fast) down to a rumble (slow)
    n=4900; r=np.random.RandomState(666); t=np.arange(n)/9420.; f=62*np.exp(-t*1.1)+9*np.sin(2*np.pi*23*t); ph=2*np.pi*np.cumsum(f)/9420.
    x=np.sin(ph+1.8*np.sin(2.76*ph)*np.exp(-t*4))+.45*np.sin(5.4*ph+.7)*np.exp(-t*7)+.25*np.cumsum(r.randn(n))/60*np.exp(-t*5); return R0.enc(np.tanh(1.8*x*np.exp(-t*3.2)),24,.35)
g=growl(); SMP['growl']=(8,g); ORDER.append('growl')
CR=[15,13,12,11,10,9,8,8,7,7,6,6,5,5,4,4,4,3,3,3,2,2,2,2,1,1,1,1]
DR.update({'R':(None,0,nz([7,5,4,3,2,2,1,1],[2],1),[]),'c':(None,0,nz([12,11,10,9,8,8,7,7,6,6,5,5,4,4,3,3,2,2,1,1],[3,2,2,3]),[]),'b':(None,0,nz([5,3,1],[13,14]),[95,72,55,42]),
 'B':('growl',8,nz([14,12,11,10,9,8,7,6,6,5,5,4,4,3,3,2,2,1,1],[11,12,13]),[160,90,60]),'Z':('growl',12,nz([14,12,10,8,7,6,5,4,3,2,1],[3,4],1),[]),'A':('growl',15,nz([13,9,6,4,2,1],[6,7]),KT),
 'W':(None,0,nz([1,1,1,2,2,2,3,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11],[9,8,8,7,7,6,6,5,5,5,4,4,4,3,3,3,2]),[]),'w':(None,0,nz([1,1,2,2,3,3,4,4,4,4,3,3,2,2,1,1],[8,8,7,7,6,6,7,8]),[]),
 's':('snare',14,nz([12,10,8,6,5,4,3,2,1],[7,8]),[260,190]),'D':('kick',13,nz([10,6,3,1],[11,13]),[170,95,58]),'x':(None,0,nz([9,6,3,1],[0],1),[]),'P':('hit',13,nz([13,10,7,5,3,2,1],[8,9]),KT),'E':('hit',12,nz([13,11,9,7,5,4,3,2,1],[9,10]),KT)})
DR.update({'k':('kick',15,nz([9,4,1],[9,12,13]),[]),'r':('snare',15,nz([15,14,12,10,8,7,5,4,3,2,1],[5,4,5,6]),[])})      # same hits, but the bass keeps the triangle
