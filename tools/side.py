"""Side-scrolling parts: rooms, blocks, sprite lists and picture banks for src/side.s."""
import numpy as np, math
import side_art as A, side2 as Q, fd, gfx
cap=A.cap; canvas=A.canvas; down=A.down
# ---------------------------------------------------------------- more creatures (own designs)
def warden(t):
    """a dead guard: helmet with no face, one arm grown into the gun"""
    w,h=32,40; cv=canvas(w,h); legs=[((26,12),(-24,20)),((6,10),(8,50)),((-24,20),(26,12)),((8,50),(6,10)),((14,10),(-16,10))][t]; dy=(0,1,0,1,1)[t]; hx,hy=15,25+dy
    def leg(th,kn,sh): kx,ky=A.end(hx,hy,th,6.6); fx,fy=A.end(kx,ky,th-kn,6.8); cap(cv,hx,hy,kx,ky,2.5,2,sh); cap(cv,kx,ky,fx,fy,2,1.5,sh); cap(cv,fx,fy+.4,fx+2.6,fy+.6,1.6,1.2,sh-.1)
    leg(*legs[1],.24); leg(*legs[0],.46); lean=2.6; nx,ny=hx+lean,hy-10
    cap(cv,hx,hy-1,nx,ny+2,3.2,4.4,.44)
    for k in range(3): cap(cv,hx+1.4+k*.5,hy-3.4-k*2.4,hx+4+k*.5,hy-3.8-k*2.4,.6,.5,.95)                 # ribs through the coat
    hd=(0,.6,0,.6,-.4)[t]; cap(cv,nx+1.8,ny-3+hd,nx+2.2,ny-3+hd,3.9,3.7,.5); cap(cv,nx+4,ny-2.4+hd,nx+5,ny-1.8+hd,2.0,1.5,.02); cap(cv,nx+4.7,ny-2.6+hd,nx+4.9,ny-2.6+hd,.7,.7,1.5,9); cap(cv,nx-1.4,ny-5.4+hd,nx+5.4,ny-5+hd,1.1,.9,.7)
    a=92 if t==4 else 58; sx,sy=nx+.4,ny+2.6; ex,ey=A.end(sx,sy,a-30,4.6); gx,gy=A.end(ex,ey,a+6,5); m=A.end(gx,gy,a,6); cap(cv,sx,sy,ex,ey,2.3,1.9,.52); cap(cv,ex,ey,gx,gy,2.2,2.4,.36); cap(cv,gx,gy,*m,2.2,1.1,.62)
    for k in(-1,1): q=A.end(gx,gy,a+k*50,3.4); cap(cv,gx,gy,*q,.9,.4,.8)
    return down(cv,w,h)
def brute(t):
    """what is left of a whole shift: a hunched heap of backs, one arm like a gate, many small lights"""
    w,h=64,56; cv=canvas(w,h); st=(0,1,0,-1,0)[t]; b=(0,.8,0,.8,2.4)[t]; r=np.random.RandomState(5)
    for x,o,sh in((20,-st*4,.22),(42,st*4,.24),(26,st*4,.42),(46,-st*4,.44)): cap(cv,x,38,x+o*.6-2,46,5.6,4.2,sh); cap(cv,x+o*.6-2,46,x+o,52.5,4.2,3.2,sh); cap(cv,x+o,53,x+o+4.4,53.6,2.6,1.6,sh-.06)
    cap(cv,20,26+b,40,24+b,14.5,15.5,.46)
    for k in range(9): x,y=16+k*3.6,15+b+math.sin(k*1.7)*3-(k>4)*1.5; cap(cv,x,y,x-1.2,y-5.4-(k%3)*1.6,2.3,.5,.62)                         # spines: arms of others
    for k in range(6): x=17+k*4.4; cap(cv,x,24+b,x+1.6,34+b,1.0,.8,.86-.04*k)                                                          # ribs
    hx,hy=50,20+b*1.2; op=5.5 if t==4 else 1.6+abs(st); cap(cv,42,20+b,hx,hy,8.2,7.6,.54); cap(cv,hx+1,hy+3,hx+6,hy+3+op*.55,3.4+op*.4,1.8+op*.35,.03)
    cap(cv,hx-2,hy+4+op,hx+6.4,hy+5.2+op,2.9,1.9,.5)
    for k in range(4): cap(cv,hx+k*2.1,hy+1.6,hx+k*2.1+.3,hy+4.2,.75,.3,1.5,9); cap(cv,hx-.6+k*2.0,hy+4+op,hx-.4+k*2.0,hy+1.8+op,.7,.3,1.5,9)
    for x,y in((hx+1,hy-3.4),(hx+4.4,hy-2.8),(hx-3,hy-2),(hx-1.4,hy-5)): cap(cv,x,y,x+.6,y,1.1,1,1.5,9)
    a=(38,24,38,52,96)[t]; ex,ey=A.end(33,28+b,a,11); fx,fy=A.end(ex,ey,a-26 if t<4 else 80,10); cap(cv,33,27+b,ex,ey,6.4,4.8,.58); cap(cv,ex,ey,fx,min(fy,50),4.8,6.2,.5)
    for k in(-1,0,1): q=A.end(fx,min(fy,50),a-20+k*34,8); cap(cv,fx,min(fy,50),q[0],min(q[1],54),2.2,.6,.8)
    return down(cv,w,h)
P8=lambda a,b=None:np.array([[int(c) for c in l] for l in a])
def dot(r,c=(3,2)):
    o=np.zeros((16,8),int); y,x=np.mgrid[0:16,0:8]; d=np.hypot(x-3.5,y-7.5); o[d<r]=c[1]; o[d<r*.62]=c[0]; return o
def fxcells():
    o=[]; L=lambda *R:np.array([[int(c) for c in l.ljust(8,'0')] for l in ['0'*8]*((16-len(R))//2)+list(R)+['0'*8]*(16-len(R)-(16-len(R))//2)])
    o+=[L('02222220','23333332','02222220'),L('00222200','02333320','00222200')]                         # his shot, pellet
    o+=[L('00022000','00233200','02333320','23333332','02333320','00222200'),L('00222200','02333320','23333332','23333332','02333320','00022000')]   # spit
    o+=[L('00110000','01221000','01221000','00110000'),L('00010000','00121000','00121000','01222100','01221000','00110000'),L('00000000','00120000','00010000')]
    o+=[np.pad(A.gib(k)[:12],((2,2),(0,0))) for k in range(4)]
    o+=[dot(3.6),dot(2.2,(2,1))]; return o
def item_art(k,b):
    if k==0:
        o=np.zeros((16,16),int); o[4:15,1:15]=1; o[5:14,2:14]=3; o[13]=np.where(o[13]==3,2,o[13]); o[2:4,5:11]=1; o[7:12,7:9]=2; o[8:11,6:10]=2; o[9,5:11]=2
        if b: o[5,3:13]=2
        return o
    if k==1:
        o=np.zeros((16,16),int)
        for i in range(3): o[5:15,1+i*5:5+i*5]=1; o[6:13,2+i*5:4+i*5]=2 if not b else 3; o[12:14,1+i*5:5+i*5]=3
        return o
    o=np.zeros((16,24),int); o[7:9,1:22]=3; o[9,1:22]=1; o[10:12,8:15]=2; o[8:13,17:24]=2; o[13,18:24]=1; o[6,2:20]=1
    if b: o[7,4:9]=2
    return o
class Bank:
    def __init__(s,n=32): s.t=[]; s.k={}; s.n=n
    def add(s,t):
        k=t.astype(np.uint8).tobytes()
        if k not in s.k: s.k[k]=len(s.t); s.t.append(t); assert len(s.t)<=s.n,len(s.t)
        return s.k[k]
    def new(s,ts): return len({t.astype(np.uint8).tobytes() for t in ts}-set(s.k))
    def data(s): return b''.join(gfx.enc(t[:8])+gfx.enc(t[8:]) for t in s.t).ljust(s.n*32,b'\0')
def pk(a,cx):
    w=a.shape[1]; return [(dx+w//2-cx,up,t) for dx,up,t in fd.pack(a)]
def lst(bank,q,add): return bytes([bank,len(q)])+bytes(v for dx,up,t in q for v in(dx+64,(-up-1)&255,add(t)*2))
# ---------------------------------------------------------------- blocks
FAR=16; ST=['void','wall','wall2','grate','broke','floor','hazard','floorB','hazardB','flesh','ftop','fleshB','ledge','ledgeB','pipe','joint','spike','crack','rubble','window','beam','cage','frame','frameT','dark','tooth','vein','rib','sign2','drip','plate','bars']; AN=['acid','acidb','hook','eye','fan','exit','cable','steam']
ID={n:16+i for i,n in enumerate(ST)}; ID.update({n:48+i for i,n in enumerate(AN+Q.AN2)})
SOLID=set('wall wall2 grate floor hazard floorB hazardB flesh ftop fleshB crack eye plate'.split()); FLAG={**{n:1 for n in SOLID},'ledge':2,'ledgeB':2,'spike':4,'tooth':4,'acid':4,'acidb':4,'crack':9,'hook':16,'exit':32,'jet':132,'jetT':132,'jetB':196,'jetBT':196,'blinkA':129,'blinkB':193,'beltR':65,'beltL':97}     # 128 = works by the clock (64 = half a turn later), 64 alone = belt (32 = to the left)
BLOOD=dict(floor='floorB',hazard='hazardB',ftop='fleshB',ledge='ledgeB',crack='rubble')
COL={**{n:1 for n in('flesh','ftop','eye','tooth','vein','rib')},**{n:2 for n in('acid','acidb','hook','exit','steam','jet','jetT','jetB','jetBT','blinkA','blinkB')},**{n:3 for n in('floorB','hazardB','fleshB','ledgeB')}}
def art(style):
    """-> static {name: 16x16}, lively {name: 4 x 16x16}; style: 0 the outer wall, 1 the sluices, 2 the flesh"""
    if style>2: return Q.art(style,*art(2 if style in(7,8) else 1))
    B=A.blocks(); n=A.noise(11+style); Y,X=np.mgrid[0:16,0:16]; d=A.dith; S={}
    metal=B['wall']; S['void']=np.zeros((16,16),int); S['wall']=metal; S['grate']=B['grate']; S['broke']=np.minimum(B['broke'],2); S['floor']=B['floor']; S['hazard']=B['hazard']
    q=.42+.12*(n[16:32,:16]-.5); q[7]=.05; q[8]=.8; q[0]=.8; q[15]=0; q[1:7,7]=.05; q[1:7,8]=.75; q[9:15,2]=.05; q[9:15,3]=.7; q[9:15,13]=.05; S['wall2']=d(q)
    if style==0:                                      # big weathered plates, brick below
        q=.40+.3*(n[:16,:16]-.5); q[[0,5,10,15]]=.04; q[1:5,10]=.04; q[6:10,3]=.04; q[11:15,12]=.04; q[1]+=.22; q[6]+=.22; q[11]+=.22; S['wall']=d(q)
    if style==2: q=.22+.5*n[32:48,:16]; q[0]=.7; S['wall']=d(q)
    b=S['floor'].copy(); h=S['hazard'].copy(); dr=[3,5,2,1,6,7,4,2,2,5,8,4,1,3,6,2]                   # blood: colour 2 of palette 3, light edge stays steel
    def bloody(a):
        o=np.where(a==2,1,a)
        for x in range(16): o[0:dr[x],x]=2; o[dr[x]-1,x]=2 if dr[x]>2 else 3
        o[0,[2,3,9,10]]=3; return o
    S['floorB']=bloody(b); S['hazardB']=bloody(h); S['flesh']=B['flesh'].copy(); m=.2+.7*n[8:24,40:56]; S['flesh']=d(m); t=m.copy(); t[0]=1; t[1]=.95; t[2]=.7; t[3]=np.where(X[3]%5<2,.1,.6); S['ftop']=d(t); S['fleshB']=bloody(d(t))
    S['ledge']=B['ledge']; S['ledgeB']=np.where((Y<7)&(Y<np.array(dr)[None]+2)&(B['ledge']>0),2,B['ledge']); S['ledgeB'][0,::3]=3; S['pipe']=B['pipe']
    j=B['pipe'].copy(); j[6:10,2:14]=np.array([1,2,3,3,2,2,2,2,1,1,1,1]); S['joint']=j; S['spike']=B['spike']
    q=.5+.2*(n[40:56,:16]-.5); q[0]=.9; q[:,0]=.8; q[15]=0; q[:,15]=.05
    for k in range(16): q[k,int(7+3*math.sin(k*.9))]=0; q[k,min(15,int(7+3*math.sin(k*.9))+1)]=1
    q[8,2:8]=0; q[5,9:14]=0; S['crack']=d(q); q=np.zeros((16,16)); q[n[40:56,40:56]>.62]=.4; S['rubble']=np.minimum(d(q),1)
    q=np.full((16,16),.3); q[2:14,2:14]=0; q[3:13,3:13]=.05; q[3:13,7:9]=.35; q[1]=.6; S['window']=d(q)
    q=np.zeros((16,16)); q[:,5]=.7; q[:,6:10]=.42; q[:,10]=.15; q[[3,11],5:11]=.05; q[[4,12],5:11]=.8; S['beam']=d(q)
    q=np.zeros((16,16)); q[abs(X-Y)<1.1]=.55; q[abs(X+Y-15)<1.1]=.4; q[[0,1]]=.6; q[:,0]=.5; S['cage']=np.minimum(d(q),2)
    q=np.zeros((16,16)); q[:,2:6]=.95; q[:,6:14]=.55; q[:,14]=.1; q[(Y%8<2)&(X>6)&(X<13)]=.05; S['frame']=d(q); q[0:4]=1; q[4]=.05; S['frameT']=d(q)
    S['dark']=np.minimum(d(.12+.18*n[:16,20:36]),1); S['tooth']=np.where((X%8)<(Y//2+1),np.where((X%8)<(Y//4+1),3,2),0); S['tooth'][0]=0
    v=np.zeros((16,16))
    for k in range(16): c=7+4*math.sin(k*math.pi/8); v[k,int(c)-1:int(c)+3]=(.4,.9,.6,.3)
    S['vein']=d(v); q=np.zeros((16,16)); q[abs(Y-8-3*np.sin(X*math.pi/16))<3]=.8; q[abs(Y-10-3*np.sin(X*math.pi/16))<1.2]=.4; S['rib']=d(q)
    S['sign2']=np.where((Y%4<3)&(X>1)&(X<14)&(Y>2)&(Y<13),2,1); S['drip']=np.where((X%7==3)&(Y<(X*5)%13),2,0); q=.62+.1*(n[:16,:16]-.5); q[0]=1; q[:,0]=.95; q[15]=.05; q[:,15]=.1; q[4:12,4:12]-=.22; q[4,4:12]=.05; S['plate']=d(q)
    S['bars']=np.where(X%5==2,2,np.where(X%5==3,1,0)); S['bars'][[0,1]]=2
    V={}; f=lambda g:np.stack([g(k) for k in range(4)]); w=2*math.pi/16
    def acid(k):
        a=.40+.34*np.sin(X*w*2+k*math.pi/2+np.sin(Y*w)*1.5)*np.cos(Y*w-k*math.pi/2); a[0]=0; e=2+np.round(1.2*np.sin(X[0]*w+k*math.pi/2)).astype(int)
        for x in range(16): a[:e[x],x]=0; a[e[x],x]=1.1
        return d(a)
    V['acid']=f(acid); V['acidb']=f(lambda k:d(.30+.3*np.sin(X*w*2+k*math.pi/2+np.sin(Y*w)*2)*np.cos(Y*w+k*math.pi/2)))
    def hook(k):
        a=np.zeros((16,16)); r=np.hypot(X-7.5,Y-9.5); a[(r<5.6)&(r>3)]=.7; a[(r<5.6)&(r>3)&(Y<9)]=1.1; a[0:4,7:9]=.7; g=(r<2.2)&(k%2==0); a[g]=1.1; return d(a)
    V['hook']=f(hook)
    def eye(k):
        a=.2+.7*n[8:24,40:56]; r=np.hypot(X-7.5,(Y-7.5)*(1.0,1.15,2.6,1.15)[k]); a[r<6]=.95; a[r<5]=1.1; a[(np.hypot((X-7.5-(k==1)*2+(k==3)*2)*1.7,Y-7.5)<3.2)&(r<5)]=0; a[(r<6.8)&(r>=6)]=.05; return d(a)
    V['eye']=f(eye); V['fan']=f(lambda k:np.where(np.hypot(X-7.5,Y-7.5)<7,np.where(np.cos(3*np.arctan2(Y-7.5,X-7.5)+k*math.pi/2)>.25,2,0),1)*(np.hypot(X-7.5,Y-7.5)<7.9))
    V['exit']=f(lambda k:np.where((abs(((X+k*4)%16)-Y%16+0)<3)|(abs(((X+k*4)%16)+Y%16-15)<0),3,np.where(Y%4==0,2,1))); V['cable']=f(lambda k:np.where(abs(X-7.5-1.4*np.sin(Y*w+k*math.pi/2))<1.3,2,0)); V['steam']=f(lambda k:np.where(A.noise(5)[(Y+k*4)%64,X]>.5+Y*.02,2,0))
    return S,V
def far(style,p):
    """64x64 picture of the distance, drawn dark"""
    if style>2: return Q.far(style,p)
    Y,X=np.mgrid[0:64,0:64]; n=A.noise(30+style); n2=np.tile(A.noise(31+style),(1,1)); w=2*math.pi/64
    if style==0:                                      # storm: slanting bands of cloud, black towers with a lit window
        l=.20+.24*np.sin((Y*2+X)*w+3*n)+.16*(n2-.5); l=np.clip(l,0,.42); tw=((X>9)&(X<19)&(Y>10))|((X>41)&(X<56)&(Y>26))|((X>46)&(X<49)&(Y>14)); l=np.where(tw,0,l); l=np.where(((X==13)|(X==14))&(Y%12==5)&(Y>14)&(Y<50),.99,l); l=np.where((X==9)&(Y>10)|((X==41)&(Y>26)),.34,l)
    elif style==1:
        l=np.zeros((64,64)); 
        for cx,r,a in((10,6,.5),(44,9,.42)): u=(X-cx)/r; l=np.where(abs(u)<1,a*np.sqrt(np.clip(1-u*u,0,1))+.1*(u<-.3),l)
        l=np.where((Y%32<3)&(l>0),.6,l); l=np.where((Y%32==3)&(l>0),0,l); l=np.where((l==0)&(Y>38)&(Y<46),.3-.03*(Y-38),l); l=np.where((X>24)&(X<30)&(Y%8<6)&(l==0),.2,l)
    else:
        a=X-32+10*np.sin(Y*w); l=np.where(abs(a)<9,.55-abs(a)*.035,0); a=X-6-6*np.sin(Y*w+2); l=np.maximum(l,np.where(abs(a)<4,.4-abs(a)*.05,0)); r=np.hypot(X-50,(Y-34)*1.2); l=np.maximum(l,np.where((r<11)&(r>6),.5,0)); l=l+.12*(n-.5)*(l>0)
    g=np.minimum(A.dith(np.clip(l,0,.99)),2 if style else 3); g=np.where((style==0)&(g==2),1,g); return np.roll(g,p,1)
# ---------------------------------------------------------------- rooms
H=13
class Room:
    def __init__(s,screens,wind=0,fric=0x20,style=0,pal=None): s.w=screens*16; s.g=[[None]*s.w for _ in range(H)]; s.e=[]; s.wind,s.fric,s.style,s.pal=wind,fric,style,pal; s.start=(2,9); s.lift=s.water=0; s.order=None
    def box(s,x0,y0,x1,y1,n):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): s.g[y][x]=n
        return s
    def e_(s,t,*pts): s.e+=[(x,y,t) for x,y in pts]; return s
    def finish(s,top):
        for y in range(H):
            for x in range(s.w):
                if s.g[y][x] in('wall','flesh') and y and not(s.g[y-1][x] in SOLID and s.g[y-1][x]!='crack'): s.g[y][x]={'wall':'hazard' if x%9==4 else 'floor','flesh':'ftop'}[s.g[y][x]]
        o=[]
        for x in range(s.w):
            for y in range(16): c=s.g[y][x] if y<H else None; o.append((y%4)*4+x%4 if c is None else ID[c])
        return o
CR,BL,DR,WA,BR,MED,SH,SG=range(1,9)
def ostrog():
    S1=[0x0F,0x03,0x13,0x10, 0x0F,0x07,0x16,0x36, 0x0F,0x08,0x28,0x38, 0x0F,0x03,0x06,0x10]
    a=Room(6,wind=0x1c,style=0,pal=S1)              # the outer wall in a methane storm: towers and gaps
    a.box(0,10,18,12,'wall').box(6,9,8,9,'wall').box(12,8,14,9,'wall').box(22,9,30,12,'wall').box(25,6,28,6,'ledge').box(34,8,37,12,'wall').box(41,10,47,12,'wall').box(44,7,47,7,'ledge')
    a.box(51,9,54,12,'wall').box(58,7,60,12,'wall').box(64,10,76,12,'wall').box(68,3,69,7,'wall2').box(73,5,74,9,'wall2').box(80,10,95,12,'wall').box(92,0,95,6,'wall').box(88,0,91,3,'wall')
    for x,y in((20,5),(32,5),(39,5),(49,6),(56,4),(62,4),(78,6)): a.g[y][x]='hook'
    for x in(4,16,24,36,46,66,82): a.box(x,(7 if x!=36 else 5),x,(9 if x not in(24,36) else (8 if x==24 else 7)),'beam')
    a.box(9,9,10,9,'spike').box(43,9,43,9,'spike').box(70,9,71,9,'spike').box(26,9,27,9,'hazard'); a.box(0,0,3,2,'wall2').box(94,7,95,9,'exit').box(93,7,93,9,'frame')
    a.e_(CR,(15,9),(28,8),(45,9),(67,9),(84,9),(87,9)).e_(DR,(19,4),(33,4),(50,4),(61,3),(79,4)).e_(BL,(36,7),(75,9)).e_(WA,(53,8),(89,9)).e_(MED,(46,6)).e_(SH,(26,5),(59,6),(83,9)).e_(SG,(7,8)); a.start=(2,9)
    S2=[0x0F,0x0C,0x1C,0x20, 0x0F,0x06,0x16,0x26, 0x0F,0x09,0x2A,0x39, 0x0F,0x0C,0x06,0x20]
    b=Room(6,style=1,pal=S2)                        # the sluices: slides under pipes, wells to climb by the walls, acid
    b.box(0,10,95,12,'wall').box(0,0,95,1,'wall').box(0,2,1,9,'wall2')
    b.box(8,2,12,8,'wall2').box(13,2,13,8,'grate').box(18,10,23,10,'acid').box(18,11,23,11,'acidb').box(20,8,21,8,'ledge')
    b.box(28,5,30,9,'wall2').box(34,2,36,6,'wall2').box(31,9,31,9,'spike').box(40,7,42,7,'ledge').box(44,5,46,5,'ledge').box(48,6,52,9,'wall').box(48,2,52,3,'wall2').box(48,4,52,5,'crack')
    b.box(56,10,65,10,'acid').box(56,11,65,11,'acidb').box(58,8,59,8,'ledge').box(62,6,63,6,'ledge').box(70,2,78,8,'wall2').box(74,2,74,8,'grate').box(82,7,84,9,'crack').box(82,2,84,6,'wall2').box(94,2,95,6,'wall2').box(94,7,95,9,'exit').box(93,7,93,9,'frame')
    for x in(4,16,26,38,54,68,80,90): b.box(x,2,x,9,'pipe'); b.g[5][x]='joint'
    for x,y in((60,4),(24,5)): b.g[y][x]='hook'
    for x in(6,47,88): b.g[2][x]='fan'
    b.g[9][54]=None; b.box(48,6,52,9,'wall')
    b.e_(CR,(15,9),(25,9),(39,9),(67,9),(79,9)).e_(BL,(33,9),(45,4),(81,9)).e_(DR,(20,5),(43,4),(57,5),(64,4)).e_(WA,(17,9),(66,9),(90,9)).e_(MED,(41,6),(80,9)).e_(SH,(31,4),(68,9),(86,9))
    S3=[0x0F,0x05,0x15,0x36, 0x0F,0x06,0x16,0x37, 0x0F,0x08,0x28,0x38, 0x0F,0x07,0x16,0x36]
    c=Room(6,style=2,pal=S3)                        # behind the last sluice it is alive
    c.box(0,10,95,12,'flesh').box(0,0,95,0,'flesh').box(5,1,9,2,'flesh').box(16,1,20,4,'flesh').box(14,9,15,9,'tooth').box(22,8,25,9,'flesh').box(28,6,31,9,'flesh').box(34,10,41,10,'acid').box(34,11,41,11,'acidb').box(36,7,38,7,'ledge')
    c.box(44,8,46,9,'flesh').box(50,1,54,8,'flesh').box(58,9,59,9,'tooth').box(62,7,64,9,'flesh').box(68,1,69,5,'flesh').box(74,1,75,3,'flesh')
    for x,y in((23,11),(30,8),(45,11),(52,4),(52,7),(63,9),(8,1),(18,2),(90,11),(80,11),(76,11)): c.g[y][x]='eye'
    for x in(3,12,27,43,56,66,72,86): c.box(x,1,x,9,'vein')
    c.box(26,3,27,3,'rib').box(40,4,42,4,'rib').box(33,3,33,3,'hook'); c.box(94,1,95,6,'flesh').box(94,7,95,9,'exit')
    c.e_(CR,(11,9),(20,9),(32,9),(47,9),(56,9),(60,9)).e_(BL,(24,7),(30,5),(45,7),(63,6)).e_(DR,(17,6),(37,4),(48,5),(66,5)).e_(WA,(42,9),(67,9)).e_(BR,(88,9)).e_(MED,(29,5),(70,9)).e_(SH,(13,9),(53,9),(71,9),(73,9))
    return [a,b,c]
LOCS=[ostrog()]+[f(Room) for f in(Q.ovens,Q.quarry,Q.throat,Q.home)]
def rle(m):
    m=[0 if v<16 else v for v in m]; o=[]; i=0      # the distance is told by its place
    while i<len(m):
        k=i
        while k<len(m) and m[k]==m[i] and k-i<255: k+=1
        o+=[k-i,m[i]]; i=k
    return bytes(o+[0])
SPAL=[0x0F,0x01,0x21,0x30, 0x0F,0x06,0x16,0x36, 0x0F,0x06,0x27,0x38, 0x0F,0x08,0x10,0x30]
def build(first):
    """first = number of the first free 1K picture bank -> (location banks, picture bytes)"""
    chr_=[]; no=lambda:first+len(chr_)
    # sprites, shared by every location
    while no()&255 and (no()&255)>200: chr_.append(bytes(1024))
    base=no(); up=base>>8; hero=[]; bins=[]
    for n,p in A.POSE.items():
        a,_=A.marine(p); q=pk(a,14); ts=[t for _,_,t in q]
        for b in bins:
            if len(b.t)+b.new(ts)<=32: break
        else: b=Bank(); b.no=no()&255; bins.append(b); chr_.append(None)
        hero.append(lst(b.no,q,b.add))
    for b in bins: chr_[(up<<8)+b.no-first]=b.data()
    bk={}; common=[]
    def kind(name,frames,cx,cells=32,bank=0):
        b=Bank(cells); out=[lst(bank,pk(a,cx),b.add) for a in frames]; bk[name]=no()&255; d=b.data(); [chr_.append(d[i:i+1024]) for i in range(0,len(d),1024)]; return out
    kinds=[(kind('crawler',[a[:,::-1] for a in A.FOES['crawler']],16),kind('drone',[a[:,::-1] for a in A.FOES['drone']],12))]; blo=kind('bloom',A.FOES['bloom'],12); wa=kind('warden',[warden(t) for t in range(5)],15,64)
    for k in range(1,5): kinds.append(tuple(kind(f'{nm}{k}',[f(t)[:,::-1] for t in range(4)],cx) for nm,f,cx in(('crawler',Q.BODY[k][0],16),('drone',Q.BODY[k][1],12))))
    big=[]
    for t in range(5): b=Bank(); a=pk(brute(t),30); big.append(lst(no()&255,a,b.add)); chr_.append(b.data())
    f=Bank(); f.t=list(fxcells()); f.k={('fx',i):i for i in range(len(f.t))}; its=[]
    for k in range(3):
        for q in(0,1): a=item_art(k,q); its.append(lst(0,pk(a,a.shape[1]//2),f.add))
    bk['fx']=no()&255; chr_.append(f.data()); assert no()-1>>8==up; print('side: hero banks',len(bins),'cells',[len(b.t) for b in bins],'most cells',max(p[1] for p in hero))
    LB=[]; cache={}
    def pictures(style):
        if style not in cache:
            while (no()&255)+(50 if style>2 else 38)>256: chr_.append(bytes(1024))
            S,V=art(style); s=no(); d=b''.join(gfx.enc(S[n][y:y+8,x:x+8]) for n in ST for y in(0,8) for x in(0,8)); chr_.extend([d[:1024],d[1024:]]); l=no()
            for k in range(len(V['acid'])): d=b''.join(gfx.enc(V[n][k][y:y+8,x:x+8]) for n in(AN+Q.AN2 if style>2 else AN) for y in(0,8) for x in(0,8)); chr_.append(d.ljust(1024,b'\0'))
            r=no()
            for p in range(32): g=far(style,p*2); chr_.append(b''.join(gfx.enc(g[y*8:y*8+8,x*8:x*8+8]) for my in range(4) for mx in range(4) for y in(my*2,my*2+1) for x in(mx*2,mx*2+1)))
            cache[style]=(s>>8,s&255,l&255,r&255)
        return cache[style]
    for li,rooms in enumerate(LOCS):
        d=bytearray(0x2E0); d[0x2D1:0x2D9]=bytes(Q.OPAL[li]+[3,3,3]); c_,d_=kinds[li]; pics=c_+blo+d_+wa+big+its; x='' if li==0 else str(li); sb=[0,bk['fx'],bk['crawler'+x],bk['bloom'],bk['drone'+x],bk['warden'],bk['warden']+1,0]
        def put(b): o=0xA000+len(d); d.extend(b); return o
        for i,h in enumerate(hero): a=put(h); d[0x10+i]=a&255; d[0x50+i]=a>>8
        for i,h in enumerate(pics): a=put(h); d[0x90+i]=a&255; d[0xD0+i]=a>>8
        for i in range(64):
            t=[192+i*4+k for k in range(4)] if i<16 else [(i-16)*4+k for k in range(4)]; n=None if i<16 else (ST+AN+Q.AN2)[i-16]
            for k in range(4): d[0x190+k*64+i]=t[k]
            d[0x290+i]=COL.get(n,0); d[0x110+i]=FLAG.get(n,0); d[0x150+i]=ID[BLOOD[n]] if n in BLOOD else 0
        for i,r in enumerate(rooms):
            assert r.w<=112; m=put(rle(r.finish(0))); e=put(bytes(v for x,y,t in(r.order or sorted(r.e)) for v in(x,y,t))+b'\xff'); u,s,l,f=pictures(r.style)
            h=put(bytes([r.w//16,r.start[0]*16+8,r.start[1]*16+16,r.wind,r.fric,len(rooms),u,s,l,f,0,*r.pal,*SPAL,e&255,e>>8,m&255,m>>8,up,*sb,15 if r.style>2 else 3,0x16 if r.water else 0x38,2 if r.water else 5,r.water,r.lift])); d[i*2]=h&255; d[i*2+1]=h>>8
        print('side: location bank',len(d)); assert len(d)<=8192; LB.append(bytes(d).ljust(8192,b'\xff'))
    return LB,b''.join(chr_)
def show(room,path):
    """whole room as one picture, first phase"""
    from PIL import Image
    S,V=art(room.style); F=far(room.style,0); m=room.finish(0); o=np.zeros((208,room.w*16),int); c=np.zeros_like(o); inv={v:k for k,v in ID.items()}
    for x in range(room.w):
        for y in range(H):
            i=m[x*16+y]; o[y*16:y*16+16,x*16:x*16+16]=F[(i//4)*16:(i//4)*16+16,(i%4)*16:(i%4)*16+16] if i<16 else S[inv[i]] if i<48 else V[inv[i]][0]; c[y*16:y*16+16,x*16:x*16+16]=0 if i<16 else COL.get(inv[i],0)
    im=PPU[np.array(room.pal).reshape(4,4)[c,o]]; li=(room.style-1)//2 if room.style>2 else 0; E={CR:Q.BODY[li][0](1) if li else A.FOES['crawler'][1],BL:A.FOES['bloom'][2],DR:Q.BODY[li][1](0) if li else A.FOES['drone'][0],WA:warden(0),BR:brute(0),MED:item_art(0,0),SH:item_art(1,0),SG:item_art(2,0)}; sp=np.array(SPAL).reshape(4,4)
    for x,y,t in room.e+(room.order or []):
        a=E[t]; h,w=a.shape; y0=y*16+16-h; x0=x*16+8-w//2; p=PPU[sp[(Q.OPAL[li]+[3]*3)[t-1]]]; q=im[max(0,y0):y0+h,x0:x0+w]; a=a[max(0,-y0):,:q.shape[1]]; q[a>0]=p[a[a>0]]
    return Image.fromarray(im.astype(np.uint8))
PPU=np.array([int(v,16) for v in '666666 002A88 1412A7 3B00A4 5C007E 6E0040 6C0600 561D00 333500 0B4800 005200 004F08 00404D 000000 000000 000000 ADADAD 155FD9 4240FF 7527FE A01ACC B71E7B B53120 994E00 6B6D00 388700 0C9300 008F32 007C8D 000000 000000 000000 FFFEFF 64B0FF 9290FF C676FF F36AFF FE6ECC FE8170 EA9E22 BCBE00 88D800 5CE430 45E082 48CDDE 4F4F4F 000000 000000 FFFEFF C0DFFF D3D2FF E8C8FF FBC2FF FEC4EA FECCC5 F7D8A5 E4E594 CFEF96 BDF4AB B3F3CC B5EBF2 B8B8B8 000000 000000'.split()]); PPU=np.stack([PPU>>16,PPU>>8&255,PPU&255],1)
if __name__=='__main__':
    from PIL import Image
    L=[show(r,0) for k in range(1,5) for r in LOCS[k]]; w=max(i.width for i in L); o=Image.new('RGB',(w,len(L)*212))
    for i,m in enumerate(L): o.paste(m,(0,i*212))
    o.save('build/rooms.png'); b=[brute(t) for t in range(5)]+[np.pad(warden(t),((16,0),(0,0))) for t in range(5)]; g=np.concatenate(b,1); Image.fromarray(PPU[np.array([0x0F,0x06,0x16,0x36])[g]].astype(np.uint8)).resize((g.shape[1]*3,g.shape[0]*3),0).save('build/big.png')
