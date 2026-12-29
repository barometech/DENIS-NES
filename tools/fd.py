"""Freedoom (BSD) sprites -> 3-colour NES art. Palettes are the four NES sprite palettes."""
import numpy as np, sys, os
from PIL import Image
sys.path.insert(0,os.path.dirname(__file__)); from wad import Wad
W=Wad(os.path.join(os.path.dirname(__file__),'../assets/freedoom/freedoom1.wad'))
NES={0x0F:(0,0,0),0x00:(98,98,98),0x10:(171,171,171),0x20:(255,255,255),0x30:(255,255,255),0x07:(66,33,0),0x17:(140,78,18),0x27:(230,146,40),0x37:(249,216,170),0x06:(90,20,8),0x16:(178,49,32),0x26:(248,122,96),0x36:(250,206,196),
 0x18:(107,109,0),0x28:(204,176,35),0x08:(45,49,0),0x38:(236,226,157),0x05:(92,0,40),0x15:(179,30,90),0x25:(248,112,176),0x2D:(60,60,60),0x3D:(180,180,180),0x1A:(8,124,0),0x29:(130,211,32),0x2A:(75,220,80),0x11:(21,95,217),0x21:(100,176,255)}
SPAL=[[0x0F,0x27,0x10],[0x0F,0x16,0x10],[0x0F,0x17,0x28],[0x0F,0x16,0x36]]
def lab(c):
    c=np.asarray(c,float)/255; c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
    x=c@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]]); x=x/np.array([.9505,1,1.089]); f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
def load(n):
    a,lx,ty=W.rgba(n); return a.astype(float),lx,ty
def shrink(a,s,h,w,cx,foot):
    """area-resample RGBA so that source column cx -> w/2 and row foot -> h; s = out px per src px"""
    out=np.zeros((h,w,4)); K=4; H,V=a.shape[:2]
    ys=((np.arange(h*K)+.5)/K-h)/s+foot; xs=((np.arange(w*K)+.5)/K-w/2)/s+cx
    yi=np.floor(ys).astype(int); xi=np.floor(xs).astype(int); ok=((yi>=0)&(yi<H))[:,None]&((xi>=0)&(xi<V))[None,:]
    p=a[np.clip(yi,0,H-1)][:,np.clip(xi,0,V-1)]*ok[...,None]; al=p[...,3:]/255; q=(np.concatenate([p[...,:3]*al,al],2)).reshape(h,K,w,K,4).mean((1,3))
    out[...,3]=q[...,3]; out[...,:3]=q[...,:3]/np.maximum(q[...,3:],1e-6); return out
def quant(o,pal,gain=1.5,lift=10,cw=.45,outline=True,thr=.5,dark=34):
    m=o[...,3]>=thr; L=lab(np.clip(o[...,:3],0,255)); P=lab([NES[p] for p in SPAL[pal]])
    L=L.copy(); L[...,0]=L[...,0]*gain+lift
    d=((L[...,None,:]-P)**2*np.array([1,cw,cw])).sum(-1); r=d.argmin(-1)+1
    c=np.clip(o[...,:3],0,255); sat=(c.max(-1)-c.min(-1))/np.maximum(c.max(-1),1)
    if pal==0: r=np.where(L[...,0]<dark,1,np.where((sat>.3)&(c[...,2]<=c[...,1]+8),2,3))      # skin/wood vs metal/cloth
    if pal==1: r=np.where((c[...,1]>c[...,0]*1.3)&(sat>.3),2,r)                 # green cross -> red
    r=np.where(m,r,0)
    if outline:
        n=np.zeros_like(m); n[1:]|=m[:-1]; n[:-1]|=m[1:]; n[:,1:]|=m[:,:-1]; n[:,:-1]|=m[:,1:]; r=np.where(~m&n,1,r)
    return r
def show(r,pal,bg=(74,50,30),z=3):
    c=np.array([bg]+[NES[p] for p in SPAL[pal]],np.uint8); return Image.fromarray(c[r]).resize((r.shape[1]*z,r.shape[0]*z),0)
W2=Wad(os.path.join(os.path.dirname(__file__),'../assets/freedoom/freedoom2.wad'))
SIZES=[64,50,38,29,22,17,13,10,7]; NS=len(SIZES); SPECK=[0]; NEAR=6; SRCH=62.
# prefix, wad, palette, gain, lift, scale, float, 12 frames: walk x4, attack x2, pain, dying x4, dead
MON=[('POSS',W,0,1.5,6,1,0,'ABCDEFGHIJKL'),('SPOS',W,1,1.9,4,1,0,'ABCDEFGHIJKL'),('TROO',W,2,1.5,6,1,0,'ABCDFGHIJKLM'),('SARG',W,3,1.35,4,1,0,'ABCDEFHIJKLN'),
     ('HEAD',W,2,1.5,4,.8,10,'ABABCDFGHJKL'),('FATT',W2,3,1.3,2,.66,0,'ABDFGHJLMNOT'),('CYBR',W,1,1.9,2,.66,0,'ABCDEFGHJLNP'),('PAIN',W2,3,1.3,2,.72,10,'ABCBEFGHIJLM'),('VILE',W2,1,1.7,4,.78,0,'ABCBGPQRTVXZ')]
NM=len(MON); KIND=lambda t:t if t<7 else t+2
def mload(ty,f):
    pre,w=MON[ty][:2]
    for sfx in '10':
        n=[k for k in w.i if k[:5]==pre+MON[ty][7][f] and k[5]==sfx]
        if n: a,lx,oy=w.rgba(n[0]); return n[0],a.astype(float),lx,oy
    raise KeyError((pre,f))
def frame(ty,f,H):
    """-> index image; the monster's origin is column 48 and the bottom row"""
    _,_,pal,g,l,sc,fl,_=MON[ty]; _,a,lx,oy=mload(ty,f); s=H/SRCH*sc; low=max(0,a.shape[0]-oy)
    foot=oy+min(low,3)+(fl/sc if f<7 else 0)
    q=quant(shrink(a,s,96,96,lx,foot),pal,g,l,1.6 if pal==0 else .45,outline=False,thr=.5 if H>12 else .4); m=q>0       # drop specks: each costs a sprite
    lab_=np.zeros_like(q); n=0
    for y,x in zip(*np.where(m)):
        if lab_[y,x]: continue
        n+=1; st=[(y,x)]; lab_[y,x]=n; c=[(y,x)]
        while st:
            a0,b0=st.pop()
            for u,v in ((a0+1,b0),(a0-1,b0),(a0,b0+1),(a0,b0-1),(a0+1,b0+1),(a0-1,b0-1),(a0+1,b0-1),(a0-1,b0+1)):
                if 0<=u<96 and 0<=v<96 and m[u,v] and not lab_[u,v]: lab_[u,v]=n; st.append((u,v)); c.append((u,v))
        if len(c)<H*H/110+1:
            for u,v in c: q[u,v]=0
    if H>=18:
        m=q>0; n=np.zeros_like(m); n[1:]|=m[:-1]; n[:-1]|=m[1:]; n[:,1:]|=m[:,:-1]; n[:,:-1]|=m[:,1:]; q=np.where(~m&n,1,q)
    return q
def pack(r):
    """cover the opaque pixels with as few 8x16 sprites as possible -> [(dx,up,tile)]"""
    h,w=r.shape; best=None; m=r>0
    for ph in range(16):
        o=[]; worst=0
        for y in range(h-ph,-16,-16):                  # band rows y..y+15
            b=np.zeros((16,w+8),int); a,z=max(y,0),min(y+16,h)
            if a>=z: continue
            b[a-y:z-y,:w]=r[a:z]; c=b.any(0); x=0; n=0
            while True:
                t=np.flatnonzero(c[x:])
                if not len(t): break
                x+=t[0]; x=min(x,w); o.append((x-w//2,h-y,b[:,x:x+8])); x+=8; n+=1
            worst=max(worst,n)
        if best is None or (len(o)+worst*.7)<best[0]: best=(len(o)+worst*.7,o)
    return best[1]
ITEMS=[('MEDIA0',1),('CLIPA0',2),('YKEYA0',2),('SHOTA0',0),('BAL1A0',2)]      # object types 4..8
def ball(d):
    """a ragged fireball, d pixels across: brown-orange rim, yellow heart, tail licking upward"""
    w=16 if d>8 else 8; o=np.zeros((16,w),int); c=w/2-.5; cy=7.5; R=d/2
    for y in range(16):
        for x in range(w):
            a=np.arctan2(y-cy,x-c); q=np.hypot(x-c,(y-cy)*(.8 if y<cy else 1.05)); e=R*(1+.16*np.sin(a*5+1)+.1*np.sin(a*3)) if d>4 else R
            if q<=e: o[y,x]=3 if q<e*.58 else 2
    return o
def sign(si):
    """the way into the flat world: a neon 2D in a frame"""
    G=[' 3333   33333 ','33  33  33  33','    33  33  33','   33   33  33','  33    33  33',' 33     33  33','333333  33333 ']; w,h,k=[(56,48,3),(56,48,3),(56,48,3),(40,32,2),(40,32,2),(24,16,1),(24,16,1),(16,16,1),(16,16,1)][si]; o=np.zeros((h,w),int)
    if k==0: g=['22 22 ',' 2 2 2','2  2 2','22 22 ']; k=1
    else: g=G
    if w==16: g=['333 333 ','  3 3  3',' 3  3  3','3   3  3','333 333 ']
    y0=(h-len(g)*k)//2; x0=(w-len(g[0])*k)//2
    for y,r in enumerate(g):
        for x,c in enumerate(r):
            if c!=' ': o[y0+y*k:y0+y*k+k,x0+x*k:x0+x*k+k]=int(c)
    if w>=40: o[(1,h-2),2:w-2]=3; o[2:h-2,(1,w-2)]=3
    if w>=24: o[(0,h-1),2:w-2]=2; o[2:h-2,(0,w-1)]=2; o[1,1]=o[1,w-2]=o[h-2,1]=o[h-2,w-2]=2
    return o
def item(i,big):
    n,pal=ITEMS[i]; a,_,_=load(n); w=16 if big else 8; h,v=a.shape[:2]; s=min((w-1)/v,(12 if big else 7)/h,1.4)
    return quant(shrink(a,s,16,w,v/2,h if i<4 else h+(16-h*s)/2/s),pal,1.4,8,outline=False,thr=.4)
GUNS=[('PISGA0',None),('PISGB0','PISFA0'),('PISGC0',None),('SHTGA0',None),('SHTGA0','SHTFB0'),('SHTGB0',None),('SHTGC0',None),('SHTGD0',None)]
def gun(i):
    n,fl=GUNS[i]; k=i>2; s=(.62,.5)[k]; a,lx,oy=load(n); base=load(GUNS[k*3][0])
    x0,y0=-lx,-oy; bx,by=-base[1],-base[2]; xs=np.where(base[0][:12,:,3].any(0))[0]; cx=bx+(xs[0]+xs[-1]+1)/2      # Doom screen coordinates
    top=31 if k else 36
    if i<5: o=shrink(a,s,64,64,cx-x0,by-y0+top/s-(3 if fl else 0))
    else: xs=np.where(a[:60,:,3].any(0))[0]; top=(44,48,44)[i-5]; o=shrink(a,.46,64,64,(xs[0]+xs[-1])/2,top/.46)
    r=quant(o,0,1.15 if i>4 else 1,0,dark=33 if i>4 else 36)
    if fl:
        f,_,_=load(fl); fs=(.7,.6)[k]; q=quant(shrink(f,fs,64,64,f.shape[1]/2,f.shape[0]/2+(top+3)/fs),0,1.3,40,outline=False,dark=1); r=np.where((q>0)&(np.arange(64)[:,None]<64-top+(8,4)[k]),q,r)
    return r
def sprites(first,Bank):
    """-> CHR 1K banks, PRG blobs for $A000, per kind (blob, address). kinds: 0-3 monsters, 4-6 bosses, 7 items, 8 guns"""
    banks=[]; ms={}
    def put(kind,f,si,b,n,r): ms[kind,f,si]=(n,[(dx,up,b.add(t)) for dx,up,t in pack(r)])
    cross=np.zeros((16,8),int); cross[1,3]=cross[2,3]=cross[6,3]=cross[7,3]=3; cross[4,0]=cross[4,1]=cross[4,5]=cross[4,6]=3
    for i in range(len(GUNS)):
        b=Bank(); b.add(cross)
        def add(it,g,sizes):
            w=g.shape[1]; ids=[(x-w//2,16,b.add(g[:,x:x+8])) for x in range(0,w,8)]
            for si in sizes: assert ms.setdefault((7,it,si),(0,ids))==(0,ids)
        for it in range(4): add(it,item(it,1),range(5)); add(it,item(it,0),range(5,9))
        add(4,ball(14),(0,1)); add(4,ball(8),(2,3,4)); add(4,ball(4.4),(5,6,7,8))
        put(8,i,0,b,first+len(banks),gun(i)); banks.append(b.data())
    todo=[]; alias=[]; seen={}
    for ty in range(NM):
        for f in range(12):
            n=mload(ty,f)[0]
            if n in seen: alias.append((ty,f,seen[n])); continue
            seen[n]=f; todo+=[(KIND(ty),f,si,pack(frame(ty,f,SIZES[si]))) for si in range(NEAR)]
    bins=[]                                            # first fit, biggest first: any picture may sit in any bank
    todo.sort(key=lambda q:(0,q[0],(0,1,2,3,4,6,5,7,8,9,10,11).index(q[1]),q[2]) if q[2]>1 else (1,-len(q[3])))
    for ty,f,si,p in todo:                             # middle distances: neighbours in time share a bank
        for b in (bins if si<2 else bins[-1:]):
            new={t.tobytes() for _,_,t in p}-b.keys
            if len(b.keys)+len(new)<=32: break
        else: b=Bank(); b.keys=set(); b.no=first+len(banks)+len(bins); bins.append(b); new={t.tobytes() for _,_,t in p}
        b.keys|=new; ms[ty,f,si]=(b.no,[(dx,up,b.add(t)) for dx,up,t in p])
    banks+=[b.data() for b in bins]
    for ty,f,g in alias:
        for si in range(NEAR): ms[KIND(ty),f,si]=ms[KIND(ty),g,si]
    b=Bank(); SPECK[0]=first+len(banks)                  # the horizon: every ordinary monster in one bank, always loadable
    for ty in range(4):
        for f in (0,2,11): put(ty,f,NS-1,b,SPECK[0],frame(ty,f,SIZES[-1]))
        for f in range(12): ms[ty,f,NS-1]=ms[ty,[0,0,2,2,0,2,2,2,2,11,11,11][f],NS-1]
    assert len(b.t)<=32,len(b.t); banks.append(b.data())
    b=Bank()
    for si in range(NS): put(7,5,si,b,first+len(banks),sign(si))
    banks.append(b.data())
    b=Bank()                                           # far away every frame of a type shares one bank
    for ty in range(NM):
        gs=[(f,si,frame(ty,f,SIZES[si])) for f in (0,2,5,8,11) for si in range(NEAR,NS-(ty<4))]; need=sum(len(pack(g)) for _,_,g in gs)
        if len(b.t)+need>32: banks.append(b.data()); b=Bank()
        ty=KIND(ty)
        for f,si,g in gs: put(ty,f,si,b,first+len(banks),g)
        for f in range(12):
            for si in range(NEAR,NS-(ty<4)): ms[ty,f,si]=ms[ty,[0,0,2,2,5,5,0,8,8,8,8,11][f],si]
    banks.append(b.data())
    print('sprite banks',len(banks),'widest near rows',[max(sum(1 for q in ms[t,0,0][1] if q[1]==u) for u in {q[1] for q in ms[t,0,0][1]}) for t in range(7)])
    blobs=[bytearray() for _ in range(4)]; where=[]
    for kind in range(11):
        k=(0,0,1,1,2,2,2,3,3,3,3)[kind]; o=blobs[k]; base=len(o); where.append((k,0xA000+base)); nf=12 if kind<7 or kind>8 else 6 if kind==7 else len(GUNS); o+=bytes(nf*NS*2); done={}
        for f in range(nf):
            for si in range(NS):
                v=ms.get((kind,f,si))
                if v is None: v=ms[kind,f,0]
                key=(v[0],tuple(v[1]))
                if key not in done:
                    done[key]=0xA000+len(o); o+=bytes([v[0],len(v[1])]); assert len(v[1])<80
                    for dx,up,t in v[1]: o+=bytes([dx+64,(256-up)&255,t])
                a=done[key]; o[base+f*NS*2+si*2]=a&255; o[base+f*NS*2+si*2+1]=a>>8
    print('metasprite bytes',[len(b) for b in blobs]); assert max(map(len,blobs))<=8192
    return banks,blobs,where
def wide():
    """sprites a line per size x (zombie, sergeant, spider, worm/boss), living poses"""
    def ml(p):
        l={}
        for dx,up,t in p:
            for y in range(-up,-up+16): l[y]=l.get(y,0)+1
        return max(l.values())
    return bytes(max(ml(pack(frame(t,f,h))) for f in (0,1,2,3)) for h in SIZES for t in range(4))
def draw(ms_r,pal): return show(ms_r,pal)
if __name__=='__main__':
    im=Image.new('RGB',(2300,1500),(74,50,30))
    for t in range(7):
        for f in range(12):
            r=frame(t,f,64); im.paste(show(r,MON[t][2],z=2).crop((0,20,192,192)),(f*190,t*175))
    for i in range(len(GUNS)): im.paste(show(gun(i),0),(i*200,1240))
    im.save('build/fd_mon.png')
    for i in range(7): print(MON[i][0],[len(pack(frame(i,f,64))) for f in range(12)],[sum(len(pack(frame(i,f,h))) for h in SIZES[1:5]) for f in range(12)])
    print('guns',[len(pack(gun(i))) for i in range(len(GUNS))])
