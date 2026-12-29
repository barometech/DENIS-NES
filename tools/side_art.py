"""Side-scroller art for NOOM, all drawn here from skeletons: the marine, his gun flashes, the creatures of the waste.
A pose is joint angles; limbs are shaded capsules rendered 6x and reduced to three colours (1 dark, 2 mid, 3 light)."""
import numpy as np, math
from PIL import Image
S=6
def canvas(w,h): return np.zeros((h*S,w*S)),np.zeros((h*S,w*S),int)-1
def cap(cv,x0,y0,x1,y1,r0,r1,shade,mat=0,lx=-.5,ly=-.75):
    """capsule from (x0,y0) to (x1,y1); shade = base brightness; later ones cover earlier ones"""
    L,M=cv; h,w=L.shape; yy,xx=np.mgrid[0:h,0:w]; xx=(xx+.5)/S; yy=(yy+.5)/S
    dx,dy=x1-x0,y1-y0; q=dx*dx+dy*dy; t=np.clip(((xx-x0)*dx+(yy-y0)*dy)/q,0,1) if q>1e-9 else np.zeros_like(xx)
    ax,ay=xx-(x0+dx*t),yy-(y0+dy*t); r=r0+(r1-r0)*t; d=np.hypot(ax,ay)/r; m=d<1
    li=shade+.42*((ax*lx+ay*ly)/r)-.28*(d>.8); L[m]=li[m]; M[m]=mat
def poly(cv,pts,shade,mat=0):
    from PIL import ImageDraw
    L,M=cv; im=Image.new('1',(L.shape[1],L.shape[0])); ImageDraw.Draw(im).polygon([(x*S,y*S) for x,y in pts],fill=1); m=np.array(im); L[m]=shade; M[m]=mat
def down(cv,w,h,cut=(.30,.62)):
    """-> index image: 0 clear, 1 dark (also the outline), 2, 3"""
    L,M=cv; L=L.reshape(h,S,w,S); a=(M.reshape(h,S,w,S)>=0).mean((1,3)); lum=np.where(M.reshape(h,S,w,S)>=0,L,0).sum((1,3))/np.maximum(1,(M.reshape(h,S,w,S)>=0).sum((1,3)))
    o=np.where(a>.45,1+(lum>cut[0]).astype(int)+(lum>cut[1]),0); vis=((M.reshape(h,S,w,S)==9).mean((1,3))>.4); o[vis]=3
    p=np.pad(o,1); nb=((p[:-2,1:-1]>1)|(p[2:,1:-1]>1)|(p[1:-1,:-2]>1)|(p[1:-1,2:]>1)); o[(o==0)&nb]=1; return o
def end(x,y,a,l): r=math.radians(a); return x+math.sin(r)*l,y+math.cos(r)*l      # angle 0 = straight down, + = forward (right)
W,H=32,40
def marine(p):
    """p: hip offset, lean, legs [(thigh,knee) front, back], arm angle of the gun, gun kind, head tilt"""
    cv=canvas(W,H); hx,hy=14+p.get('dx',0),25+p.get('dy',0); lean=p.get('lean',6)
    nx,ny=hx+math.sin(math.radians(lean))*9.5,hy-math.cos(math.radians(lean))*9.5
    def leg(th,kn,sh):
        kx,ky=end(hx,hy,th,6.4); fx,fy=end(kx,ky,th-kn,6.6); cap(cv,hx,hy,kx,ky,3.1,2.5,sh); cap(cv,kx,ky,fx,fy,2.6,2.2,sh-.02); cap(cv,kx,ky,kx+.1,ky,2.2,2.2,sh+.16)
        tx,ty=end(fx,fy,th-kn+82 if not p.get('air') else th-kn+50,3.2); cap(cv,fx,fy+.4,tx,ty+.4,2.1,1.6,sh-.12)
    (a,b),(c,d)=p['legs']; leg(c,d,.26)
    g=p.get('arm',90); sx,sy=nx+.6,ny+2.6
    ex,ey=end(sx-1.5,sy,g-60,4.4); cap(cv,sx-1.5,sy,ex,ey,2.1,1.8,.24)                 # far arm
    cap(cv,hx-3.4-math.sin(math.radians(lean))*3,hy-4,nx-5.4,ny+1,3.0,3.2,.36); cap(cv,nx-5.4,ny-1.4,nx-5.0,ny-1.4,1.5,1.3,.8)               # air tank on the back
    leg(a,b,.5)
    cap(cv,hx,hy-1,nx,ny+2.6,3.9,4.9,.52); cap(cv,hx-.4,hy-.4,hx+.9,hy-.4,3.5,3.4,.3)      # trunk, belt
    cap(cv,nx+1.6,ny+3.2,nx+1.8,ny+4.6,1.5,1.4,.78)                                       # chest lamp
    q=p.get('head',0); mx,my=nx+1.3+q*.05,ny-4.0; cap(cv,mx-.2,my+3.4,mx+.8,my+3.4,3.6,3.6,.2); cap(cv,mx,my,mx+.2,my,4.9,4.9,.5); cap(cv,mx+2.6,my-1.3,mx+2.6,my+1.7,2.5,2.5,.08); cap(cv,mx+3.1,my-1.0,mx+3.1,my+1.4,1.6,1.6,1.5,9)      # helmet, lit visor
    cap(cv,mx-.6,my-4.6,mx+1.2,my-4.6,1.1,1.1,.75)                                          # head lamp housing: a flat round cap, nothing pointed
    ox,oy=end(sx,sy,g-38 if g>60 else g-20,4.0); gx,gy=end(ox,oy,g+12,3.6)
    ln=9.5 if p.get('gun')=='s' else 6.5; mz=end(gx,gy,g,ln); bk=end(gx,gy,g+180,2.6 if p.get('gun')!='s' else 5)
    cap(cv,*bk,*mz,1.35,1.25,.2,lx=0,ly=-1); u=end(gx,gy,g,ln*.55); n_=(math.cos(math.radians(g))*0,-.9 if 45<g<135 else 0); cap(cv,gx,gy-.7,u[0]+n_[0],u[1]-.7,.7,.7,.9)
    cap(cv,sx,sy,ox,oy,2.7,2.2,.6); cap(cv,sx-.3,sy-.6,sx+.2,sy-.4,3.0,2.8,.66); cap(cv,ox,oy,gx,gy,2.0,1.8,.56)
    return down(cv,W,H),mz
RUN=[dict(dy=0,legs=[(48,18),(-34,30)]),dict(dy=1,legs=[(26,16),(-8,62)]),dict(dy=0,legs=[(-4,8),(34,70)]),dict(dy=0,legs=[(-34,30),(48,18)]),dict(dy=1,legs=[(-8,62),(26,16)]),dict(dy=0,legs=[(34,70),(-4,8)])]
IDLE=[dict(dy=1,lean=4,legs=[(20,18),(-14,8)]),dict(dy=1.5,lean=5,legs=[(22,24),(-15,12)])]
POSE={}
for g in 'ps':
    for up,arm in(('',90),('u',178)):
        for i,p in enumerate(IDLE): POSE[f'idle{i}{up}{g}']=dict(p,arm=arm,gun=g)
        for i,p in enumerate(RUN): POSE[f'run{i}{up}{g}']=dict(p,lean=13,arm=arm,gun=g)
        POSE[f'jump{up}{g}']=dict(dy=-1,lean=8,legs=[(62,80),(-18,46)],air=1,arm=arm,gun=g); POSE[f'fall{up}{g}']=dict(dy=-1,lean=3,legs=[(34,34),(-26,20)],air=1,arm=arm,gun=g)
    POSE[f'dash{g}']=dict(dy=5,dx=-2,lean=38,legs=[(74,30),(-62,18)],air=1,arm=90,gun=g); POSE[f'wall{g}']=dict(dy=0,lean=-8,dx=2,legs=[(58,96),(20,52)],air=1,arm=96,gun=g); POSE[f'crouch{g}']=dict(dy=5,lean=10,legs=[(78,96),(-6,84)],arm=90,gun=g)
POSE['hurt']=dict(dy=0,lean=-22,legs=[(36,12),(-6,34)],arm=130,gun='p',head=-20,air=1); POSE['die0']=dict(dy=5,lean=-40,legs=[(66,40),(30,50)],arm=150,gun='p',air=1)

# ---------------------------------------------------------------- creatures (own designs): name -> list of index images
def crawler(t):
    """a low many-legged thing carrying a split lantern skull"""
    w,h=32,24; cv=canvas(w,h); r=lambda k:math.sin(2*math.pi*(t/4+k))
    for k,x in enumerate((8,13,18,23)):
        for far in(1,0): q=r(k*.27+far*.5); fx,fy=x+q*3.4+(-1 if far else 1),22-max(0,math.cos(2*math.pi*(t/4+k*.27+far*.5)))*3; kx,ky=x+(-3 if x<15 else 3)*.8+q*1.2,12.5; cap(cv,x,14,kx,ky,1.3,1.0,.2 if far else .5); cap(cv,kx,ky,fx,fy,1.0,.6,.18 if far else .46)
    for j in range(5): cap(cv,24-j*4.2,13+math.sin(j+t*1.5)*.7,24-j*4.2-.2,13+math.sin(j+t*1.5)*.7,4.6-j*.5,4.6-j*.5,.5-j*.03)
    o=1.6+1.2*(t%2); cap(cv,5.5,10-o*.4,9,9.5-o*.5,2.4,3.4,.62); cap(cv,5,14+o*.5,9,13.5,1.4,2.2,.5); cap(cv,7.4,9.3-o*.4,8.2,9.3-o*.4,1.0,1.0,1.5,9)
    return down(cv,w,h)
def bloom(t):
    """a rooted maw that spits: closed, swelling, open"""
    w,h=24,32; cv=canvas(w,h); op=(0,.45,1,.3)[t]
    for k in(-1,0,1): cap(cv,12+k*3,24,12+k*8,31,2.4,1.2,.28)
    cap(cv,12,30,12+math.sin(t)*.8,18,3.6,2.8,.42)
    for k in(-1,1): x,y=end(12,17,180+k*(16+44*op),9+op*2); cap(cv,12+k*1.8,17,x,y,4.2,1.3,.55 if k>0 else .4)
    if op>.2: cap(cv,12,14,12,11,2.6*op+.6,1.8*op+.4,1.4,9)
    x,y=end(12,18,180,8+op); cap(cv,12,18,x,y,3.0,1.0,.3 if op>.6 else .5); return down(cv,w,h)
def drone(t):
    """a severed warden helmet flown by the thing inside it"""
    w,h=24,24; cv=canvas(w,h); a=(-.9,.2,.9,.2)[t]
    for k in(-1,1): cap(cv,12+k*4,9,12+k*10.5,6-a*4.5,1.7,.7,.32); cap(cv,12+k*4,10,12+k*9.5,10-a*3,1.3,.5,.22)
    for k in range(4): cap(cv,9+k*2,14,8.4+k*2.4+math.sin(t*1.6+k)*1.2,21-abs(k-1.5),1.0,.5,.34)
    cap(cv,12,10,12.2,10.5,5.2,5.0,.5); cap(cv,8.6,11,11.5,11.2,2.2,2.0,.02); cap(cv,8.8,11,10.6,11.1,1.2,1.0,1.5,9); return down(cv,w,h)
def gib(k):
    w,h=8,16; cv=canvas(w,h); r=np.random.RandomState(k)
    for _ in range(3): x,y=r.uniform(2.5,5.5),r.uniform(2.5,5.5); cap(cv,x,y,x+r.uniform(-1.5,1.5),y+r.uniform(-1.5,1.5),1.5,1.0,r.uniform(.3,.8))
    return down(cv,w,h)
FOES=dict(crawler=[crawler(t) for t in range(4)],bloom=[bloom(t) for t in range(4)],drone=[drone(t) for t in range(4)],gib=[gib(k) for k in range(6)])
# ---------------------------------------------------------------- the world: 16x16 blocks of the sluices under the prison
def noise(seed,n=64):
    r=np.random.RandomState(seed); o=np.zeros((n,n))
    for k,a in((4,1),(8,.55),(16,.3)):
        g=r.rand(k,k); y=np.arange(n)*k/n; i=y.astype(int); f=y-i; f=f*f*(3-2*f); g=np.pad(g,(0,1),'wrap'); A=g[i][:,i]*(1-f)[None]+g[i][:,i+1]*f[None]; B=g[i+1][:,i]*(1-f)[None]+g[i+1][:,i+1]*f[None]; o+=a*(A*(1-f)[:,None]+B*f[:,None])
    return (o-o.min())/(o.max()-o.min())
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+1/32
def dith(l): h,w=l.shape; return np.clip(np.floor(l*3+np.tile(BAY,(h//4+1,w//4+1))[:h,:w]),0,3).astype(int)
def blocks():
    n=noise(3); B={}; Y,X=np.mgrid[0:16,0:16]
    def plate(var=0):
        l=.5+.1*(n[:16,var*16:var*16+16]-.5); l[0]=.95; l[1]=.75; l[:,0]=np.maximum(l[:,0],.7); l[15]=0; l[:,15]=.05; l[14]=.25
        for y,x in((3,3),(3,12),(12,3),(12,12)): l[y,x]=1; l[y+1,x]=.05
        return l
    B['void']=np.zeros((16,16),int); B['wall']=dith(plate()); q=plate(1); q[6:10,4:12]=.05; q[6:10,5:11:2]=.5; B['grate']=dith(q)
    q=plate(2)*.7; q[Y+X*1.3<14+6*n[:16,:16]]*=.25; B['broke']=dith(q)
    t=plate(); t[0:2]=1; t[2]=.05; t[3:6]=.62; t[6]=.05; B['floor']=dith(t); h=t.copy(); h[3:6]=np.where((X[3:6]+Y[3:6])%8<4,1,.05); B['hazard']=dith(h)
    m=.25+.85*n[16:32,:16]; m[0:3]=np.where(n[20:23,20:36]>.45,1,.1); B['flesh']=dith(m); m=.15+.8*n[32:48,16:32]; e=((X-8)**2+(Y-8)**2)**.5; m=np.where(e<5,1.05-e*.13,m); m=np.where((abs(X-8)<1.2)&(abs(Y-8)<3.6),0,m); B['eye']=dith(m)
    p=np.zeros((16,16)); p[:,5:11]=np.array([.2,.6,1,.75,.45,.1]); p[2:5,4:12]=np.array([.3,.6,.9,1,.8,.6,.4,.1]); B['pipe']=dith(p)
    p=np.zeros((16,16)); p[0:2]=1; p[2:4]=.45; p[4]=.1; p[5:7]=np.where((X[5:7]//2+Y[5:7])%4==0,.7,0); B['ledge']=dith(p)
    a=np.zeros((16,16)); a[0]=.9; a[1]=np.where(X[0]%5<3,1,.4); a[2:]=.42+.35*np.sin(X[2:]*.8+Y[2:]*1.1+n[2:16,:16]*7)*.6; B['acid']=dith(a)
    p=np.zeros((16,16))
    for x0 in(0,8):
        for y in range(16): k=int((15-y)*0+y*.25); p[y,x0+3-min(3,k):x0+4+min(3,k)]=np.linspace(1,.3,min(3,k)*2+1) if k else .9
    B['spike']=dith(p); l=np.zeros((16,16)); l[0:3,3:13]=.6; l[3:6,4:12]=1.1; l[6]=np.where((X[6]>3)&(X[6]<12),.3,0); B['lamp']=dith(l)
    return B
def parallax():
    """32x32 cell of the far layer: ribs and hanging cables, drawn dark"""
    l=np.zeros((32,32)); Y,X=np.mgrid[0:32,0:32]; c=(X-16)/16; rib=abs(c)-.55-.25*np.sin(Y/32*2*np.pi)*.3; l=np.where(abs(rib)<.16,.62-abs(rib)*2.2,0.); l[:,14:18]=np.maximum(l[:,14:18],np.where(Y[:,14:18]%8<6,.34,.05)); l=np.where((Y%16<2)&(abs(c)<.6),np.maximum(l,.3),l); return np.minimum(dith(l),2)
if __name__=='__main__':
    P2=[(0,0,0),(20,40,60),(70,120,130),(250,170,60)]; n=len(POSE); c=12; o=np.zeros(((n+c-1)//c*(H+4),c*(W+6),3),np.uint8)+np.array([58,58,74],np.uint8)
    for i,(k,p) in enumerate(POSE.items()):
        a,m=marine(p); y,x=i//c*(H+4),i%c*(W+6); z=np.array([(0,0,0),(16,20,4),(104,116,36),(250,214,150)],np.uint8)[a]; t=o[y:y+H,x:x+W]; t[a>0]=z[a>0]
    Image.fromarray(o).resize((o.shape[1]*3,o.shape[0]*3),0).save('build/marine.png'); print(n,'poses')
    Z=np.array([(0,0,0),(40,8,16),(150,36,40),(250,190,150)],np.uint8); o=np.full((36,34*24,3),58,np.uint8); x=0
    for k,L in FOES.items():
        for a in L: t=o[2:2+a.shape[0],x:x+a.shape[1]]; t[a>0]=Z[a[a>0]]; x+=a.shape[1]+4
    Image.fromarray(o[:,:x]).resize((x*3,108),0).save('build/foes.png')
    B=blocks(); g=np.zeros((13*16,16*16),int); PX=parallax(); g[:]=np.tile(PX,(7,8))[:208]; pal=np.zeros((13,16),int)
    def put(k,x,y,p=0): g[y*16:y*16+16,x*16:x*16+16]=B[k]; pal[y,x]=p
    for x in range(16):
        put('floor' if x%7 else 'hazard',x,10); put('wall',x,11); put('grate' if x%3==0 else 'broke' if x%5==2 else 'wall',x,12); put('wall' if x%4 else 'grate',x,0)
    for x in(5,6,7): put('ledge',x,7)
    for x in(11,12): put('acid',x,10,2); put('acid',x,11,2); put('flesh',x,12,1)
    for y in range(4): put('wall' if y else 'floor',14,6+y); put('flesh',15,6+y,1)
    put('eye',15,7,1); put('flesh',13,1,1); put('flesh',14,1,1); put('lamp',3,1,2); put('lamp',9,1,2); put('spike',9,9); 
    for y in range(1,10): put('pipe',2,y)
    PL=np.array([[(0,0,0),(20,30,60),(84,100,120),(190,200,210)],[(0,0,0),(80,0,10),(160,40,40),(240,150,130)],[(0,0,0),(0,60,10),(80,150,0),(210,240,90)]],np.uint8); im=PL[pal.repeat(16,0).repeat(16,1),g]
    a,_=marine(POSE['run0p']); t=im[121:161,90:122]; t[a>0]=np.array([(0,0,0),(16,20,4),(104,116,36),(250,214,150)],np.uint8)[a[a>0]]
    for a,x,y in((FOES['crawler'][1],150,136),(FOES['bloom'][2],200,64),(FOES['drone'][0],176,40)): t=im[y:y+a.shape[0],x:x+a.shape[1]]; t[a>0]=Z[a[a>0]]
    Image.fromarray(im).resize((768,624),0).save('build/world.png')
