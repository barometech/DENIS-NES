"""All NOOM art is generated here: wall/edge tiles, HUD, title, monsters, guns."""
import numpy as np, math
from PIL import Image, ImageDraw
def enc(t):  # 8x8 idx -> 16 bytes
    t=np.asarray(t); return bytes(int(''.join(str(int(v>>b&1)) for v in r),2) for b in(0,1) for r in t)
Q=[0,2,4,7,11,-2,-4,-7,-11]            # edge slopes, px per tile
YY,XX=np.mgrid[0:8,0:8]
CHK=(XX+YY)&1; SP=((XX&1)|(YY&1))==0; SP2=(((XX+2*(YY//2%2))&3)|(YY&1))==0
def flat(n,x=0,y=0,p=.3):                # darkest pixels of a half-size Freedoom flat -> 8x8 grain
    import fd
    f=fd.W.pal[np.frombuffer(fd.W.get(n),np.uint8).reshape(64,64)].astype(float).sum(2).reshape(32,2,32,2).mean((1,3))[y:y+8,x:x+8]
    return f<=np.quantile(f,p)
G=[flat('FLOOR0_1',4,4,.06),flat('RROCK09',8,8,.42)]
def wall(level,orient,mat=0):          # even shade only: a pattern in here would stick to the screen, not to the wall
    hi,lo=(3,2) if orient==0 else (2,0)
    return np.where([np.zeros((8,8),bool),SP2,SP][level],lo,hi)
def ceil(z,bot):
    a=np.zeros((8,8),int)
    if z==0: a[:]=1
    if z==1: a=np.where(YY%4==3,0,1) if bot else np.where(SP,0,1)
    if z==2: a=np.where(YY%2==1,0,1)if bot else np.where(CHK,1,0)
    if z==3: a=np.where(YY%4==1,1,0) if bot else np.where(SP,1,0)
    return a
def bgbanks():
    """returns list of 8 4K banks (zones top 0..3, bottom 0..3), and tables"""
    edges={}; order=[]
    T=[[0]*144 for _ in range(3)]; FI=[0]*144
    keys=[]
    for o in(0,1):
        for ci,q in enumerate(Q):
            for off in range(8):
                if abs(q)==11: off_=off&~1
                else: off_=off
                ys=off_+(-q*(np.arange(8)-3.5)/8+abs(q)/2)      # y of edge at each x
                ys=np.floor(ys+0.01).astype(int)
                fi=3
                for j in range(3):
                    rel=tuple(np.clip(ys-8*j,-2,8))
                    if all(v<=-2 for v in rel): t=0; fi=min(fi,j)
                    else:
                        k=(o,rel)
                        if k not in edges: edges[k]=len(keys); keys.append(k)
                        t=('e',edges[k])
                    T[j][o*72+ci*8+off]=t
                FI[o*72+ci*8+off]=fi
    n=len(keys); names={}
    idx=1
    def nm(s,c=1):
        nonlocal idx; names[s]=idx; idx+=c
    nm('CEIL'); nm('FILL',12); nm('SEAM',32); nm('DOOR',3); nm('EXIT',2); nm('LOCK',2); nm('EDGE',n)
    print('bg tiles',idx,'edges',n); assert idx<=256
    for j in range(3): T[j]=[0 if t==0 else names['EDGE']+t[1] for t in T[j]]
    banks=[]
    for bot in(0,1):
        for z in range(4):
            lv=min(z,2); ts=[np.zeros((8,8),int) for _ in range(256)]
            ts[1]=ceil(z,0)
            for L,mt in [(L,m) for L in range(3) for m in (0,1)]:
                for o in(0,1):
                    a=wall(L,o,mt)
                    if z==3 and L<2 and not mt: a=a.copy(); a[7]=0; a[5:7]=2 if o==0 else 3; a[4]=0
                    if z==3 and L==2 and not mt: a=a.copy(); a[7]=0; a[6]=2 if o==0 else 3; a[5]=0
                    ts[names['FILL']+mt*6+L*2+o]=a
                    if L<2:
                        for p in range(4):
                            b=a.copy(); b[:,p*2]=0; b[:,p*2+1]=2 if o==0 else 3
                            if L==0 and not mt: b[3:5,(p*2+3)%8 if p<3 else 4]=0      # rivets beside the joint
                            if mt: b=a.copy(); b[YY[:,0]%4<2,p*2]=0; b[YY[:,0]%4>1,(p*2+1)]=0
                            ts[names['SEAM']+mt*16+L*8+o*4+p]=b
                d=np.where(((XX+YY)//2+0)%4<2,3,0) if L==0 else np.where(((XX+YY)//2)%4<2,2,0) if L==1 else np.where(CHK,2,0)
                if L<2: ts[names['LOCK']+L]=d
                k=XX%8; d=np.choose(k,[0,3,2,2,2,2,2,0]) if L==0 else np.choose(k,[0,3,2,2,0,3,2,2]) if L==1 else np.where(CHK,2,0)      # ribbed sliding leaf
                if z==3 and L<2: d=d.copy(); d[5:7]=3; d[7]=0; d[4]=0
                ts[names['DOOR']+L]=d
                if L<2: ts[names['EXIT']+L]=np.where((abs(XX-3.5)+YY)%8<3,3,1)
            for i,(o,rel) in enumerate(keys):
                a=ceil(z,0); w=wall(lv,o); r=np.array(rel)[None,:]
                a=np.where(YY>=r,0,a); a=np.where(YY>=r+(2 if z<2 else 1),w,a)
                ts[names['EDGE']+i]=a
            if bot:
                out=[]
                for i,t in enumerate(ts):
                    out.append(t[::-1])
                # floor uses its own texture: re-render with floor pattern
                out[1]=ceil(z,1)
                for i,(o,rel) in enumerate(keys):
                    f=ceil(z,1)[::-1]; w=wall(lv,o); r=np.array(rel)[None,:]
                    a=np.where(YY>=r,0,f); a=np.where(YY>=r+(3 if z==0 else 2 if z==1 else 1),w,a); out[names['EDGE']+i]=a[::-1]
                ts=out
            banks.append(b''.join(enc(t) for t in ts))
    return banks,T,FI,names
# ---------------------------------------------------------------- font / hud
from font import CH,glyph
def hudbank():
    ts=[glyph(c) for c in CH]                      # 0..43
    ts+= [np.zeros((8,8),int)]*(48-len(ts))
    big=[]
    for d in '0123456789':                         # 8x16 digits: 48+2d, 49+2d
        g=glyph(d,3); t=np.zeros((16,8),int)
        for y in range(7): t[1+y*2:3+y*2]=g[y]
        t=np.where((t==0)&(np.roll(t,1,0)==3),1,t); big+=[t[:8],t[8:]]
    ts+=big                                        # 48..67
    bar=np.full((8,8),2); bar[0]=1; bar[7]=0; ts.append(bar)          #68 panel top edge
    ts.append(np.where(YY<2,0,np.where(YY<6,3,0))*(XX<7))             #69 full segment
    ts.append(np.where(YY<2,0,np.where(YY<6,1,0))*(XX<7))             #70 empty segment
    k=np.array([[int(c) for c in r] for r in('00000000','03300000','30030000','30033333','30030303','03300303','00000000','00000000')]); ts.append(k) #71 key
    r=np.zeros((8,8),int); r[3:5]=2; ts.append(r)                     #72 rule
    ts+=[np.zeros((8,8),int)]*(256-len(ts))
    return b''.join(enc(t) for t in ts)
def title():
    """the logo: five hammered letters with blood running off them, an eye inside the last one"""
    S=4; im=Image.new('L',(256*S,240*S),0); d=ImageDraw.Draw(im); top,bt=40,104
    def P(pts,c): d.polygon([(x*S,y*S) for x,y in pts],fill=c)
    def E(x,y,r,c): d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=c)
    def bar(x0,y0,x1,y1): P([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],2); P([(x0,y0),(x1,y0),(x1,y0+3),(x0,y0+3)],3); P([(x0,y1-3),(x1,y1-3),(x1,y1),(x0,y1)],1)
    x=8                                                   # D: a gallows on two feet
    P([(x+10,top),(x+38,top),(x+38,bt-14),(x+4,bt-14)],2); P([(x+20,top+13),(x+25,top+13),(x+25,bt-14),(x+17,bt-14)],0); bar(x,bt-14,x+46,bt-2); P([(x,bt-2),(x+12,bt-2),(x+8,bt+10),(x,bt+10)],2); P([(x+34,bt-2),(x+46,bt-2),(x+46,bt+10),(x+38,bt+10)],2); P([(x+10,top),(x+38,top),(x+38,top+3),(x+10,top+3)],3)
    x=60; bar(x,top,x+13,bt); bar(x,top,x+38,top+13); bar(x,top+26,x+32,top+38); bar(x,bt-13,x+38,bt)
    x=104; bar(x,top,x+13,bt); bar(x+29,top,x+42,bt); bar(x,top+26,x+42,top+38)
    x=152; bar(x,top,x+13,bt); bar(x+31,top,x+44,bt); P([(x+13,bt-6),(x+13,bt-26),(x+31,top+6),(x+31,top+26)],2); P([(x+13,bt-26),(x+31,top+6),(x+31,top+9),(x+13,bt-23)],3)
    cx,cy=226,72; E(cx,cy,32,2); E(cx,cy,30,3); E(cx+2,cy+3,29,2); E(cx,cy,19,0); P([(cx+8,cy-12),(cx+40,cy-20),(cx+40,cy+20),(cx+8,cy+12)],0); E(cx-1,cy,12,3); E(cx-1,cy,8,2); E(cx-1,cy,4,0); P([(248,30),(256,30),(256,112),(248,112)],0)
    a=np.array(im)[S//2::S,S//2::S].astype(int); rng=np.random.RandomState(7)
    for x in rng.choice(np.arange(12,246),15,replace=False):                  # drips
        col=np.flatnonzero(a[96:118,x]>0)
        if not len(col): continue
        y=96+col[-1]; n=rng.randint(4,26); a[y:y+n,x:x+2]=2; a[y+n:y+n+3,x-1:x+3]=2; a[y+n+1,x]=3
    for i in range(3): a[134+i*3,16+i*20:240-i*20]=(2,1,1)[i]
    for _ in range(8):
        y,x=rng.randint(6,34),rng.randint(6,250); a[y,x]=rng.choice([1,3])
    import font; tiles=[font.glyph(c) for c in font.FULL]; tiles+=[np.zeros((8,8),int)]*(64-len(tiles)); mp={enc(t):i for i,t in reversed(list(enumerate(tiles)))}
    nt=np.zeros((30,32),int)
    for r in range(30):
        for c in range(32):
            t=a[r*8:r*8+8,c*8:c*8+8]; e=enc(t)
            if e not in mp: mp[e]=len(tiles); tiles.append(t)
            nt[r,c]=mp[e]
    print('title tiles',len(tiles)); assert len(tiles)<=256
    tiles+=[np.zeros((8,8),int)]*(256-len(tiles))
    return b''.join(enc(t) for t in tiles),nt
def text(nt,r,s,c=None):
    import font; c=(32-len(s))//2 if c is None else c
    for i,ch in enumerate(s): nt[r,c+i]=font.CHX.index(ch)
def rle(b):
    o=bytearray(); i=0
    while i<len(b):
        n=1
        while i+n<len(b) and b[i+n]==b[i] and n<255: n+=1
        o+=bytes([n,b[i]]); i+=n
    return bytes(o)+b'\0'
def rle2(b):
    """n,byte = run of n (1..127); 128+n,bytes = literal; 0 = end"""
    o=bytearray(); i=0; lit=bytearray()
    def fl():
        nonlocal lit
        while lit: o.append(128+min(127,len(lit))); o.extend(lit[:127]); lit=lit[127:]
    while i<len(b):
        n=1
        while i+n<len(b) and b[i+n]==b[i] and n<127: n+=1
        if n>2: fl(); o+=bytes([n,b[i]])
        else: lit+=b[i:i+n]
        i+=n
    fl(); return bytes(o)+b'\0'
# ---------------------------------------------------------------- monsters
class Cv:
    """unit-space painter: x -.5..+.5, y 0(top)..1(foot); colour indices 1..3"""
    def __init__(s,w,h,H,K=8):
        s.K=K; s.w,s.h,s.H=w,h,H; s.im=Image.new('L',(w*K,h*K),0); s.d=ImageDraw.Draw(s.im)
    def p(s,x,y): return ((s.w/2+x*s.H)*s.K,(s.h-s.H+y*s.H)*s.K)
    def el(s,x,y,rx,ry,c): a=s.p(x-rx,y-ry); b=s.p(x+rx,y+ry); s.d.ellipse([a,b],fill=c)
    def po(s,pts,c): s.d.polygon([s.p(*q) for q in pts],fill=c)
    def ln(s,pts,w,c): s.d.line([s.p(*q) for q in pts],fill=c,width=max(1,int(w*s.H*s.K)),joint='curve')
    def out(s,outline=True):
        a=np.array(s.im).reshape(s.h,s.K,s.w,s.K).transpose(0,2,1,3).reshape(s.h,s.w,-1)
        cnt=np.stack([(a==i).sum(2) for i in range(4)],2).astype(float); cnt[...,3]*=1.5
        solid=cnt[...,1:].sum(2)>=s.K*s.K*.45
        r=np.where(solid,cnt[...,1:].argmax(2)+1,0)
        if outline and s.H>=18:
            n=np.zeros_like(r,bool); m=r>0
            n[1:]|=m[:-1]; n[:-1]|=m[1:]; n[:,1:]|=m[:,:-1]; n[:,:-1]|=m[:,1:]
            r=np.where(~m&n,1,r)
        return r
def husk(c,f):   # fungal walker: wide cap, lamp slit, root legs
    if f==3:
        c.el(0,.93,.34,.07,2); c.el(-.12,.88,.2,.06,3); c.el(.2,.95,.12,.04,1); c.ln([(-.3,.97),(-.4,.9)],.04,2); return
    s={0:.05,1:-.05,2:0}[f]
    c.ln([(-.07,.66),(-.15-s,.84),(-.13-s*1.6,.99)],.09,2); c.ln([(.07,.66),(.15-s,.84),(.13-s*1.6,.99)],.09,2)
    c.el(-.15-s*1.6,.97,.08,.03,1); c.el(.15-s*1.6,.97,.08,.03,1)
    c.po([(-.13,.3),(.13,.3),(.2,.6),(.12,.74),(-.12,.74),(-.2,.6)],2)
    c.ln([(-.08,.45),(-.1,.68)],.03,1); c.ln([(.08,.45),(.1,.68)],.03,1); c.ln([(0,.5),(0,.7)],.03,3)
    if f==2: c.ln([(-.15,.42),(-.33,.36),(-.36,.18)],.07,2); c.ln([(.15,.42),(.33,.36),(.36,.18)],.07,2); c.el(-.36,.15,.06,.06,3); c.el(.36,.15,.06,.06,3)
    else: c.ln([(-.15,.42),(-.29,.56),(-.27+s,.74)],.07,2); c.ln([(.15,.42),(.29,.56),(.27+s,.74)],.07,2)
    c.po([(-.36,.27),(-.3,.12),(-.14,.02),(.14,.02),(.3,.12),(.36,.27),(.2,.33),(-.2,.33)],2)
    c.el(-.17,.13,.06,.04,3); c.el(.06,.09,.07,.035,3); c.el(.22,.19,.05,.03,3)
    c.po([(-.16,.31),(.16,.31),(.13,.44),(-.13,.44)],1); c.el(-.065,.375,.045,.035 if f<2 else .055,3); c.el(.065,.375,.045,.035 if f<2 else .055,3)
def sentry(c,f): # hovering ring drone with fins
    if f==3:
        c.po([(-.3,.98),(-.2,.88),(.05,.9),(.25,.84),(.32,.98)],2); c.el(-.02,.93,.07,.04,1); c.ln([(.1,.9),(.2,.8)],.03,3); return
    b={0:0,1:.04,2:.02}[f]; y=.42+b
    c.po([(-.1,y-.1),(-.4,y-.26),(-.36,y+.02),(-.1,y+.1)],2); c.po([(.1,y-.1),(.4,y-.26),(.36,y+.02),(.1,y+.1)],2)
    c.ln([(-.38,y-.24),(-.35,y)],.035,3); c.ln([(.38,y-.24),(.35,y)],.035,3)
    c.po([(-.1,y+.15),(.1,y+.15),(.03,y+.46),(-.03,y+.46)],2); c.ln([(-.05,y+.22),(.05,y+.22)],.025,1); c.ln([(-.04,y+.31),(.04,y+.31)],.025,1)
    c.el(0,y,.23,.23,2); c.el(0,y,.17,.17,1); c.el(0,y,.09 if f<2 else .15,.09 if f<2 else .15,3)
    if f<2: c.el(0,y,.035,.035,1)
    c.ln([(0,y-.22),(0,y-.36)],.03,2); c.el(0,y-.37,.035,.035,3)
    if f==1: c.po([(-.05,y+.46),(.05,y+.46),(0,y+.56)],3)
def brood(c,f):  # boss: shell-backed crab mound, five eyes
    if f==3:
        c.el(0,.9,.38,.1,2); c.el(-.1,.84,.2,.06,1); c.ln([(-.3,.95),(-.36,.8)],.05,3); c.ln([(.3,.95),(.34,.82)],.05,3); return
    s={0:.03,1:-.03,2:0}[f]
    for k,(x,a) in enumerate(((-.2,-.34),(-.1,-.2),(.1,.2),(.2,.34))): c.ln([(x,.66),(a,.74+(s if k%2 else -s)),(a*1.02,.98)],.07,2); c.el(a*1.02,.97,.045,.03,3)
    c.po([(-.38,.62),(-.36,.3),(-.2,.08),(0,.02),(.2,.08),(.36,.3),(.38,.62),(.2,.74),(-.2,.74)],2)
    for x in(-.24,0,.24): c.po([(x-.05,.16+abs(x)*.5),(x,.0+abs(x)*.55),(x+.05,.16+abs(x)*.5)],3)
    c.ln([(-.34,.36),(0,.24),(.34,.36)],.03,1)
    for x,y,r in((-.22,.42,.04),(-.11,.37,.05),(0,.35,.06),(.11,.37,.05),(.22,.42,.04)): c.el(x,y,r+.015,r+.015,1); c.el(x,y,r,r,3)
    m=.05 if f<2 else .1; c.el(0,.58,.19,m,1)
    for x in(-.12,-.04,.04,.12): c.po([(x-.03,.58-m*.8),(x+.03,.58-m*.8),(x,.58)],3)
    u=.62 if f<2 else .3
    for g in(-1,1): c.ln([(g*.34,.5),(g*.42,.5*.5+u*.5),(g*.38,u+.1)],.07,2); c.po([(g*.33,u+.12),(g*.44,u+.12),(g*.4,u+.24 if f<2 else u-.1)],3)
SIZES=[64,48,36,28,20,14,10]
GRID=[(6,4),(5,3),(4,3),(3,2),(2,2),(2,1),(1,1)]
def grid(r):  # split into 8x16 sprites, column-major
    h,w=r.shape; return [[r[y:y+16,x:x+8] for y in range(0,h,16)] for x in range(0,w,8)]
class Bank:
    def __init__(s): s.t=[]; s.m={}
    def add(s,t):
        if not t.any(): return 255
        e=enc(t[:8])+enc(t[8:])
        if e not in s.m: s.m[e]=len(s.t); s.t.append(e)
        return s.m[e]*2+1
    def data(s): assert len(s.t)<=32,len(s.t); return b''.join(s.t).ljust(1024,b'\0')
def bake(fn,fr,si,bank,scale=1.0):
    gw,gh=GRID[si]; H=SIZES[si]*scale; c=Cv(gw*8,gh*16,min(H,gh*16-1)); fn(c,fr); g=grid(c.out())
    while len(g)>1 and False: pass
    return gw,gh,[bank.add(t) for col in g for t in col]
def pick(kind,big):
    n=16 if big else 8; im=np.zeros((16,n),int); s=2 if big else 1; H=8*s
    c=Cv(n,16,H)
    if kind==3: c.po([(-.42,.3),(.42,.3),(.42,.98),(-.42,.98)],3); c.po([(-.08,.4),(.08,.4),(.08,.9),(-.08,.9)],2); c.po([(-.28,.57),(.28,.57),(.28,.73),(-.28,.73)],2)
    if kind==4:
        for x in(-.28,0,.28): c.po([(x-.11,.35),(x+.11,.35),(x+.11,.98),(x-.11,.98)],2); c.po([(x-.11,.35),(x+.11,.35),(x+.11,.52),(x-.11,.52)],3)
    if kind==5: c.po([(-.4,.3),(.4,.3),(.4,.85),(-.4,.85)],3); c.po([(-.28,.42),(-.05,.42),(-.05,.62),(-.28,.62)],1); c.ln([(.05,.5),(.3,.5)],.09,2); c.ln([(-.3,.74),(.3,.74)],.08,1)
    if kind==6: c.po([(-.48,.6),(.48,.5),(.48,.68),(-.1,.78),(-.25,.98),(-.44,.95)],2); c.ln([(-.1,.58),(.45,.53)],.08,3)
    if kind==7: c.el(0,.5,.42,.42,2); c.el(0,.5,.24,.24,3)
    return c.out(False)
def gun(kind,fire):
    c=Cv(32,32,32); k=.08 if fire else 0
    if fire:
        r=.2 if kind==0 else .3
        for a in range(8): t=a*math.pi/4; c.po([(math.cos(t+.35)*.07,.16+math.sin(t+.35)*.07),(math.cos(t)*r,.16+math.sin(t)*r*.8),(math.cos(t-.35)*.07,.16+math.sin(t-.35)*.07)],3)
        c.el(0,.16,.08,.08,3)
    if kind==0:
        c.po([(-.13,.42+k),(.13,.42+k),(.2,1.1),(-.2,1.1)],1); c.po([(-.08,.3+k),(.08,.3+k),(.13,1.1),(-.13,1.1)],2)
        c.po([(-.035,.24+k),(.035,.24+k),(.05,.8),(-.05,.8)],1); c.ln([(-.09,.6+k),(-.11,.95)],.03,3); c.ln([(.09,.6+k),(.11,.95)],.03,3)
        c.po([(-.36,.98),(-.2,.74+k),(-.14,.8+k),(-.14,1.1),(-.36,1.1)],2); c.po([(.36,.98),(.2,.74+k),(.14,.8+k),(.14,1.1),(.36,1.1)],2)
    else:
        for g in(-1,0,1): c.po([(g*.14-.065,.32+k),(g*.14+.065,.32+k),(g*.17+.08,1.1),(g*.17-.08,1.1)],2); c.el(g*.14,.33+k,.05,.04,1)
        c.po([(-.27,.55+k),(.27,.55+k),(.3,.68+k),(-.3,.68+k)],1); c.ln([(-.24,.62+k),(.24,.62+k)],.03,3); c.po([(-.36,.82+k),(.36,.82+k),(.42,1.1),(-.42,1.1)],1); c.ln([(-.3,.9+k),(.3,.9+k)],.03,3)
    return c.out(fire==0 or True)
def sprites(first):
    """first: 1K bank number of first sprite bank"""
    banks=[]; ms={}
    guns=[]
    for k in(0,1):
        b=Bank(); fr=[]
        cross=np.zeros((16,8),int); cross[1,3]=cross[2,3]=cross[6,3]=cross[7,3]=3; cross[4,0]=cross[4,1]=cross[4,5]=cross[4,6]=3; b.add(cross)
        for kind in range(3,8):
            for big in(1,0): 
                g=grid(pick(kind,big)); ids=[b.add(t) for col in g for t in col]
                if k==0:
                    for si in((0,1,2,3) if big else (4,5,6)): ms[(kind,0,si)]=(0,len(g),1,None)
                ms[(kind,0,big,'ids',k)]=(len(g),ids)
        for f in(0,1): fr.append([b.add(t) for col in grid(gun(k,f)) for t in col])
        guns.append(fr); banks.append(b.data())
    # pickup tile ids must agree across both gun banks -> pad: use fixed layout check
    same=all(ms[(kd,0,bg,'ids',0)]==ms[(kd,0,bg,'ids',1)] for kd in range(3,8) for bg in(0,1))
    out={}
    for kd in range(3,8):
        for si in range(7):
            w,ids=ms[(kd,0,1 if si<4 else 0,'ids',0)]; out[(kd,0,si)]=(0,w,1,ids)
    for ty,fn in enumerate((husk,sentry,brood)):
        S=[Bank(),Bank()]
        for f in range(4):
            L=Bank(); r=bake(fn,f,0,L); out[(ty,f,0)]=(first+len(banks),)+r; banks.append(L.data())
            M=Bank()
            for si in(1,2): out[(ty,f,si)]=(first+len(banks),)+bake(fn,f,si,M)
            banks.append(M.data())
            for si in range(3,7): out[(ty,f,si)]=(('S',ty,f//2),)+bake(fn,f,si,S[f//2])
        for h in(0,1):
            n=first+len(banks); banks.append(S[h].data())
            for k,v in list(out.items()):
                if v[0]==('S',ty,h): out[k]=(n,)+v[1:]
    return banks,out,guns,same
