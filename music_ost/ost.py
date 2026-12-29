"""NOOM soundtrack: notation -> register model (Python) and -> bank image for player.s.
Tokens: C#5 note, - hold, . rest, ~C#5 slide from the previous note; suffixes !3 = 3 quieter, ^name = bend, :name = instrument from here to the end of the bar."""
import os,sys,re,math
sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); sys.path[:0]=[HERE,os.path.join(ROOT,'music_demo'),os.path.join(ROOT,'tools')]
import render as R0, asm
from kit import INS,DR,BEND,SMP,ORDER
CPU,LO=R0.CPU,R0.LO
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def midi(t): return 12*(int(t[-1])+1)+NN[t[0]]+(1 if '#' in t else -1 if t[1]=='b' else 0)
PER=R0.PER; TOK=re.compile(r'^(~?)([A-G][#b]?\d)(?:!(\d+))?(?:\^(\w+))?(?::(\w+))?$')
blob=b''; ADR={}
for k in ORDER: blob+=bytes([0x55])*(-len(blob)%64); ADR[k]=len(blob)//64; blob+=SMP[k][1]; assert (len(SMP[k][1])-1)%16==0
assert len(blob)<=3072,len(blob)
def ev(t):                                               # token -> None hold, 0 rest, (slide,midi,att,bend,ins)
    if t=='-': return None
    if t=='.': return 0
    m=TOK.match(t); assert m,t; return (bool(m[1]),midi(m[2]),int(m[3] or 0),m[4],m[5])
class Song:
    """bars: (lead, ins, second, ins, bass, drums[, (groove,steps)]); lanes may be shorter or longer than 16 steps, all four alike"""
    def __init__(s,name,bars,groove=(6,5),loop=0,kit=None,title=''):
        s.name=name; s.title=title; s.loop=loop; s.bars=[]; s.groove=groove; s.parts=[]; h=[]
        for b in bars:
            l,li,q,qi,ba,d=b[:6]; g=b[6] if len(b)>6 else None; h+=list(l)
            if isinstance(q,tuple) and q and q[0]=='ECHO': n=q[1]; i0=len(h)-len(l); q=[h[i-n] if i>=n else '.' for i in range(i0,len(h))]
            n=len(l); assert n==len(q)==len(ba)==len(d),(name,len(s.bars),n,len(q),len(ba),len(d)); s.bars.append((tuple(l),li,tuple(q),qi,tuple(ba),tuple(d),g))
        s.kit=kit or sorted({c for b in s.bars for c in b[5]}-{'.'}); assert len(s.kit)<=15,(name,s.kit)
def cmds(s):                                             # bars that begin with a new tempo or metre -> {bar: (groove, steps)}
    G,N=s.groove,len(s.bars[0][0]); o={}; st=[]
    for i,b in enumerate(s.bars):
        if (b[6] and b[6]!=G) or len(b[0])!=N: G=b[6] or G; N=len(b[0]); o[i]=(G,N)
        st.append((G,N))
    if s.loop is not None and st[-1]!=st[s.loop]: o[s.loop]=st[s.loop]
    return o
def dec(fr,k):                                           # slide: the distance melts away frame by frame
    o=[]
    fr=max(-128,min(125,fr))                             # one signed byte
    while round(fr): o.append(round(fr)); fr*=k
    return tuple(o)
def vibs(p,depth): return min(15,round(p/depth)),min(15,round(2*p/depth))
def idx(t,n,l): return t if t<n else l+(t-l)%(n-l)
class Voice:
    def __init__(v,b,tri=False): v.m=None; v.t=0; v.ins=None; v.off=None; v.b=b; v.tri=tri; v.bend=(); v.bi=0; v.att=0; v.hi=None
    def trig(v,e,ins):
        if e is None: return
        if e==0:
            if v.tri: v.m=None
            elif v.m is not None and v.off is None and not INS[v.ins]['own']: v.off=0
            return
        sl,m,att,bend,_=e; sl=sl and v.m is not None
        v.bend=dec(PER(v.m,v.tri)-PER(m,v.tri),.72 if v.tri else .62) if sl else BEND[bend] if bend else (); v.bi=0
        v.m=m; v.att=att; v.off=None; v.ins=ins; v.t=2 if sl else 0
    def nb(v):                                            # next bend value
        if v.bi>=len(v.bend): return 0
        x=v.bend[v.bi]
        if isinstance(x,str): v.bi=int(x[1:]); x=v.bend[v.bi]
        v.bi+=1; return x
def model(song,passes=2):
    W=[]; f=0; starts=[]; last={}; A,B,T=Voice(0x4004),Voice(0x4000),Voice(0x4008,True); dn=[]; di=0; tk=[]; ti=0; act=[]
    w=lambda a,v:W.append((f,a,v))
    def once(a,v):
        if last.get(a)!=v: last[a]=v; w(a,v)
    for a,v in((0x4015,15),(0x4001,8),(0x4005,8),(0x400F,8),(0x4011,LO*2)): w(a,v)
    g=0; G=song.groove; CM=cmds(song)
    for ps in range(passes):
        starts.append(f)
        for bi,(l,li,h,hi,b,d,gc) in enumerate(song.bars):
            if ps and bi<song.loop: continue
            if ps and bi==song.loop: starts[-1]=f
            if bi in CM: G=CM[bi][0]; g=0
            ci,ch=li,hi
            for r in range(len(l)):
                e,q=ev(l[r]),ev(h[r])
                if e and e[4]: ci=e[4]
                if q and q[4]: ch=q[4]
                A.trig(e,ci); B.trig(q,ch); T.trig(ev(b[r]),None)
                if d[r]!='.':
                    sm,ri,dn,t2=DR[d[r]]; di=0
                    if t2: tk=t2; ti=0
                    if sm:
                        for a,v in((0x4015,15),(0x4010,ri),(0x4011,LO*2),(0x4012,ADR[sm]),(0x4013,(len(SMP[sm][1])-1)//16),(0x4015,31)): w(a,v)
                n=G[g%len(G)]; g+=1
                for _ in range(n):
                    row=[]
                    for v in(A,B):
                        if v.m is None: once(v.b,0x30); row.append(None); continue
                        I=INS[v.ins]; E=I['env']; c=E[idx(v.t,len(E),I['el'])]; vol=c&15
                        if v.off is not None: vol=R0.OFFENV[min(v.off,10)]; v.off+=1
                        vol=max(0,vol-v.att); s=I['pit'][idx(v.t,len(I['pit']),I['pl'])]; p0=PER(v.m+s)+I['det']; x=v.nb(); p=p0+x
                        assert -128<=x+I['det']<=127
                        if v.t>16 and I['vib']: z=R0.VIBD[(v.t//2)%8]; q_=vibs(p0,I['vib'])[abs(z)-1] if z else 0; p+=q_ if z>0 else -q_
                        assert 8<=p<=2047,(song.name,bi,r,v.m,s,p)
                        once(v.b,c&0xf0|vol); once(v.b+2,p&255); once(v.b+3,8|p>>8); row.append((v.m+s,vol))
                        if v.off is None: v.t+=1
                    if ti<len(tk): p=round(CPU/32/tk[ti]-1); ti+=1; on=1; row.append(None)
                    elif T.m is not None: p=PER(T.m,1)+T.nb(); on=1; row.append((T.m,15))
                    else: on=0; row.append(None)
                    if on: assert 2<=p<=2047,(song.name,bi,p); once(0x400A,p&255); once(0x400B,8|p>>8)
                    once(0x4008,0xff if on else 0x80)
                    if di<len(dn): v_,p_,m_=dn[di]; di+=1; once(0x400C,0x30|v_); once(0x400E,m_<<7|p_)
                    else: once(0x400C,0x30)
                    act.append((bi,r,*row)); f+=1
        if song.loop is None: break
    if song.loop is None:
        for a,v in((0x4008,0x80),(0x4004,0x30),(0x4000,0x30),(0x400C,0x30)): w(a,v)
        f+=30
    return W,starts,f,act
# ---------------------------------------------------------------- bank image
def bank(songs,zp=0x10,ram=0x300,fxp=0x200,dfx=0x201,dpcm=0xC000):
    """8 KB image for $8000 holding player + these songs. zp: 24 bytes, ram: under 128 bytes; fxp/dfx: addresses of the game's flags; dpcm: address of the shared samples."""
    inames=[]; dnames=[]; bends=[]; pats={}; vt=[]; GR=[]; groove={}
    def ii(n): 
        if n not in inames: inames.append(n)
        return inames.index(n)
    def gi(G):
        if G not in groove: groove[G]=len(GR); GR.extend(G)
        return groove[G],groove[G]+len(G)
    def pid(b): return pats.setdefault(bytes(b),len(pats))
    size={}; order=[]
    for s in songs:
        last={'A':None,'B':None,'T':None}; rows=[]; CM=cmds(s); steps0=len(s.bars[0][0]); before=sum(map(len,pats)); nb=sum(map(len,bends)); p0=len(pats)
        def lane(v,toks,ins):
            o=[]; i=0; dur=None; cur=ins; att=0
            while i<len(toks):
                t=toks[i]; n=1
                while i+n<len(toks) and toks[i+n]==('.' if t=='.' else '-') and n<31: n+=1
                if n!=dur: o.append(0x80|n); dur=n
                e=ev(t)
                if e is None: o.append(0x7e)
                elif e==0: o.append(0x7f); last[v]=None if v=='T' else last[v]
                else:
                    sl,m,a,bd,ci=e
                    if v!='T':
                        if ci and ci!=cur: o.append(0xa0|ii(ci)); cur=ci
                        if a!=att: o.append(0xc0|a); att=a
                    tri=v=='T'; k=dec(PER(last[v],tri)-PER(m,tri),.72 if tri else .62) if sl and last[v] is not None else BEND[bd] if bd else None
                    if sl and last[v] is not None: assert all(-128<=x<126 for x in k),(s.name,t,k)
                    if k is not None:
                        if k not in bends: bends.append(k)
                        o+=[0x7d if sl else 0x7c,bends.index(k)]
                    o.append(m-(21 if tri else 33)); assert 0<=o[-1]<0x7c; last[v]=m
                i+=n
            return pid(o)
        for bi,(l,li,h,hi,b,d,gc) in enumerate(s.bars):
            if bi in CM: a,z=gi(CM[bi][0]); rows.append((bi,[2,a,z,CM[bi][1]]))
            v=[s.kit.index(t)+1 if t!='.' else 0 for t in d]+[0]
            rows.append((bi,[lane('A',l,li),lane('B',h,hi),lane('T',b,None),pid([v[i]<<4|v[i+1] for i in range(0,len(d),2)]),ii(li),ii(hi)]))
        order.append((s,rows,steps0)); size[s.name]=sum(map(len,pats))-before+sum(map(len,bends))-nb+2*0+sum(4 if len(r)==4 else 10 for _,r in rows)+(1 if s.loop is None else 3)+len(s.kit)+6
    dnames=sorted({c for s in songs for c in s.kit})
    for n in inames:
        I=INS[n]; k=(I['vib'],I['det'])
        if I['vib'] and k not in vt: vt.append(k)
    D=[]; by=lambda n,l:D.append(f'{n}: .byte '+','.join(str(int(x)&255) if not isinstance(x,str) else x for x in l)) if l else D.append(f'{n}:')
    per=[PER(m) for m in range(33,109)]; by('MU_FL',[p&255 for p in per]); by('MU_FH',[8|p>>8 for p in per]); assert max(per)<2048
    by('MU_VL',[f'<VT{j}' for j in range(len(vt))] or [0]); by('MU_VH',[f'>VT{j}' for j in range(len(vt))] or [0]); [by(f'VT{j}',[x|y<<4 for p in per for x,y in[vibs(p+dt,dp)]]) for j,(dp,dt) in enumerate(vt)]
    I=[INS[n] for n in inames]; pit=[]; ps=[]
    for i in I:
        q=tuple(i['pit']); j=next((j for j in range(len(pit)-len(q)+1) if tuple(pit[j:j+len(q)])==q),None)
        if j is None: j=len(pit); pit+=q
        ps.append(j)
    assert len(pit)<256 and len(inames)<=32
    by('MU_IE',[f'<IE{j}' for j in range(len(I))]); by('MU_IF',[f'>IE{j}' for j in range(len(I))]); by('MU_IN',[len(i['env']) for i in I]); by('MU_IL',[i['el'] for i in I])
    by('MU_PS',ps); by('MU_PE',[a+len(i['pit']) for a,i in zip(ps,I)]); by('MU_PL',[a+i['pl'] for a,i in zip(ps,I)]); by('MU_PT',pit)
    by('MU_DT',[i['det'] for i in I]); by('MU_VB',[vt.index((i['vib'],i['det'])) if i['vib'] else 255 for i in I]); by('MU_OW',[i['own'] for i in I])
    for j,i in enumerate(I): assert len(i['env'])>=3; by(f'IE{j}',i['env'])
    X=[DR[n] for n in dnames]; tks=[]; KL=[0]; KH=[255]; dk=[]
    for x in X:
        t=tuple(x[3])
        if not t: dk.append(0); continue
        if t not in [a for a,_ in tks]: tks.append((t,len(KL))); q=[round(CPU/32/h-1) for h in t]; KL+=[p&255 for p in q]+[0]; KH+=[8|p>>8 for p in q]+[255]
        dk.append(dict(tks)[t])
    assert len(KL)<256
    by('MU_DK',dk); by('MU_KL',KL); by('MU_KH',KH); by('MU_DS',[ORDER.index(x[0]) if x[0] else 255 for x in X]); by('MU_DR',[x[1] for x in X]); by('MU_NM',[128 if x[2] and x[2][0][2] else 0 for x in X])
    for x in X: assert len({q[2] for q in x[2]})<=1 and all(q[0]<<4|q[1] for q in x[2])
    by('MU_NL',[f'<DN{j}' for j in range(len(X))]); by('MU_NH',[f'>DN{j}' for j in range(len(X))]); by('MU_Z',[0])
    for j,x in enumerate(X): by(f'DN{j}',[q[0]<<4|q[1] for q in x[2]]+[0])
    by('MU_SA',[ADR[k]+(dpcm-0xC000)//64 for k in ORDER]); by('MU_SN',[(len(SMP[k][1])-1)//16 for k in ORDER])
    by('MU_BL',[f'<BN{j}' for j in range(len(bends))] or [0]); by('MU_BH',[f'>BN{j}' for j in range(len(bends))] or [0])
    for j,k in enumerate(bends): by(f'BN{j}',sum(([0x7e,int(x[1:])] if isinstance(x,str) else [x] for x in k),[])+[0x7f])
    ko=[]; kt=[]
    for s in songs: ko.append(len(kt)-1); kt+=[dnames.index(c) for c in s.kit]
    if ko[0]<0: kt=[0]+kt; ko=[k+1 for k in ko]
    by('MU_KT',kt); by('MU_KO',ko); by('MU_SO',[f'<SO{j}' for j in range(len(songs))]); by('MU_SP',[f'>SO{j}' for j in range(len(songs))])
    g0=[gi(s.groove) for s in songs]; by('MU_GS',[a for a,_ in g0]); by('MU_GE',[b for _,b in g0]); by('MU_ST',[n for *_,n in order]); by('MU_GR',GR)
    for j,(s,rows,_) in enumerate(order):
        D.append(f'SO{j}:'); lp=False
        for bi,r in rows:
            if s.loop==bi and not lp: D.append(f'SL{j}:'); lp=True
            by_=[2,*r[1:]] if len(r)==4 else sum(([f'>PT{x}',f'<PT{x}'] for x in r[:4]),[])+r[4:]; D.append(' .byte '+','.join(map(str,by_)))
        D.append(' .byte 1' if s.loop is None else f' .byte 0,<SL{j},>SL{j}')
    for b,j in pats.items(): by(f'PT{j}',b)
    D.append('mu_end:')
    a=asm.Asm({}); a.zp,a.wram=zp,ram; a.sym.update(fxp=fxp,dfx=dfx,MU_LO=LO*2)
    a.src(open(os.path.join(HERE,'player.s'),encoding='utf8').read()+'\n'+'\n'.join(D)); im=bytes(a.run(0x8000,0xA000)); S=a.sym
    info=dict(code=S['mu_codeend']-0x8000,used=S['mu_end']-0x8000,zp=a.zp-zp,ram=a.wram-ram,patterns=len(pats),sizes=size); assert a.zp-zp<=24 and a.wram-ram<=128 and info['code']<=1536,info
    return im,info,S
