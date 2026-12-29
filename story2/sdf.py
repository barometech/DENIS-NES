"""Small sculpting kit: signed-distance solids traced on one CPU core, lit like a film still. Used by art.py."""
import numpy as np, math, os, hashlib, pickle, tempfile
from numba import njit
ELL,CAP,BOX,CYL,TOR,PLN=range(6)
@njit(cache=True,fastmath=True)
def h3(i,j,k):
    n=(i*374761393+j*668265263+k*1274126177)&0x7fffffff; n=((n^(n>>13))*1103515245+12345)&0x7fffffff; return ((n^(n>>16))&0xffff)/65535.
@njit(cache=True,fastmath=True)
def vn(x,y,z):
    i=math.floor(x);j=math.floor(y);k=math.floor(z);x-=i;y-=j;z-=k;i=int(i);j=int(j);k=int(k)
    x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);r=0.
    for a in range(2):
        for b in range(2):
            for c in range(2): r+=h3(i+a,j+b,k+c)*(x if a else 1-x)*(y if b else 1-y)*(z if c else 1-z)
    return r*2-1
@njit(cache=True,fastmath=True)
def prim(q,px,py,pz):
    t=int(q[0]); x=px-q[4];y=py-q[5];z=pz-q[6]
    a=q[7]*x+q[8]*y+q[9]*z;b=q[10]*x+q[11]*y+q[12]*z;c=q[13]*x+q[14]*y+q[15]*z
    if t==0:
        k0=math.sqrt((a/q[16])**2+(b/q[17])**2+(c/q[18])**2);k1=math.sqrt((a/q[16]**2)**2+(b/q[17]**2)**2+(c/q[18]**2)**2)
        d=k0*(k0-1)/k1 if k1>1e-9 else -min(q[16],q[17],q[18])
    elif t==1:                       # from origin to p0..2, radii p3,p4
        l=q[16]**2+q[17]**2+q[18]**2;h=min(1.,max(0.,(a*q[16]+b*q[17]+c*q[18])/l)) if l>0 else 0.
        d=math.sqrt((a-h*q[16])**2+(b-h*q[17])**2+(c-h*q[18])**2)-(q[19]+(q[20]-q[19])*h)
    elif t==2:
        r=q[19];a=abs(a)-q[16]+r;b=abs(b)-q[17]+r;c=abs(c)-q[18]+r
        d=math.sqrt(max(a,0.)**2+max(b,0.)**2+max(c,0.)**2)+min(max(a,max(b,c)),0.)-r
    elif t==3:
        r=q[18];e=math.sqrt(a*a+c*c)-q[16]+r;b=abs(b)-q[17]+r;d=math.sqrt(max(e,0.)**2+max(b,0.)**2)+min(max(e,b),0.)-r
    elif t==4: d=math.sqrt((math.sqrt(a*a+c*c)-q[16])**2+b*b)-q[17]
    else: d=b
    if q[21]!=0 and abs(d)<abs(q[21])*3: d+=q[21]*vn(px*q[22],py*q[22],pz*q[22])
    return d
@njit(cache=True,fastmath=True)
def field(P,x,y,z):
    best=1e9;mb=-1.;g=-1.;d=1e9;m=-1.
    for i in range(P.shape[0]):
        q=P[i]
        if q[23]!=g:
            if d<best: best=d;mb=m
            g=q[23];d=1e9;m=-1.
        # bounding ball: skip far additive solids
        if q[1]==0:
            far=math.sqrt((x-q[24])**2+(y-q[25])**2+(z-q[26])**2)-q[27]
            if far>q[2] and far>min(best,d) : continue
        e=prim(q,x,y,z);k=q[2]
        if q[1]==0:
            if e<d: m=q[3]
            if k>0 and d<1e8:
                h=max(k-abs(d-e),0.)/k;d=min(d,e)-h*h*k*.25
            else: d=min(d,e)
        else:
            if q[1]==1: e=-e
            if e>d and q[3]>=0: m=q[3]
            if k>0:
                h=max(k-abs(d-e),0.)/k;d=max(d,e)+h*h*k*.25
            else: d=max(d,e)
    if d<best: best=d;mb=m
    return best,mb
@njit(cache=True,fastmath=True)
def trace(P,w,h,cam,L,far):
    """cam: eye3, right3, up3, fwd3, f(ocal in pixels), ortho flag, cx, cy -> depth, mat, pos, normal, ao, light visibility"""
    T=np.full((h,w),1e9);M=np.full((h,w),-1.);X=np.zeros((h,w,3));N=np.zeros((h,w,3));A=np.ones((h,w));S=np.zeros((h,w,L.shape[0]))
    for j in range(h):
        for i in range(w):
            u=(i+.5-cam[14])/cam[12];v=-(j+.5-cam[15])/cam[12]
            if cam[13]>0:
                ox=cam[0]+cam[3]*u+cam[6]*v;oy=cam[1]+cam[4]*u+cam[7]*v;oz=cam[2]+cam[5]*u+cam[8]*v;dx=cam[9];dy=cam[10];dz=cam[11]
            else:
                ox=cam[0];oy=cam[1];oz=cam[2];dx=cam[9]+cam[3]*u+cam[6]*v;dy=cam[10]+cam[4]*u+cam[7]*v;dz=cam[11]+cam[5]*u+cam[8]*v
                n=1/math.sqrt(dx*dx+dy*dy+dz*dz);dx*=n;dy*=n;dz*=n
            t=0.;hit=False
            for _ in range(130):
                d,m=field(P,ox+dx*t,oy+dy*t,oz+dz*t)
                if d<.0015*(1+t*.12): hit=True;break
                t+=d*.8
                if t>far: break
            if not hit: continue
            x=ox+dx*t;y=oy+dy*t;z=oz+dz*t;e=.004
            nx=field(P,x+e,y,z)[0]-field(P,x-e,y,z)[0];ny=field(P,x,y+e,z)[0]-field(P,x,y-e,z)[0];nz=field(P,x,y,z+e)[0]-field(P,x,y,z-e)[0]
            n=1/math.sqrt(nx*nx+ny*ny+nz*nz+1e-20);nx*=n;ny*=n;nz*=n
            T[j,i]=t;M[j,i]=m;X[j,i,0]=x;X[j,i,1]=y;X[j,i,2]=z;N[j,i,0]=nx;N[j,i,1]=ny;N[j,i,2]=nz
            o=0.;s=1.
            for k in range(1,5):
                r=.07*k;o+=(r-field(P,x+nx*r,y+ny*r,z+nz*r)[0])*s;s*=.7
            A[j,i]=max(0.,min(1.,1-1.9*o))
            for l in range(L.shape[0]):
                if L[l,3]==0: lx=L[l,0];ly=L[l,1];lz=L[l,2];ld=20.
                else: lx=L[l,0]-x;ly=L[l,1]-y;lz=L[l,2]-z;ld=math.sqrt(lx*lx+ly*ly+lz*lz)
                n=1/math.sqrt(lx*lx+ly*ly+lz*lz);lx*=n;ly*=n;lz*=n
                if nx*lx+ny*ly+nz*lz<=0: continue
                if L[l,4]==0: S[j,i,l]=1;continue
                r=.03;v=1.
                for _ in range(45):
                    d=field(P,x+nx*.012+lx*r,y+ny*.012+ly*r,z+nz*.012+lz*r)[0]
                    if d<.001: v=0.;break
                    v=min(v,14*d/r);r+=max(d*.9,.012)
                    if r>ld: break
                S[j,i,l]=v
    return T,M,X,N,A,S
def rot(x=0,y=0,z=0):
    x,y,z=np.radians([x,y,z]);c,s=np.cos,np.sin
    return np.array([[c(y),0,s(y)],[0,1,0],[-s(y),0,c(y)]])@np.array([[1,0,0],[0,c(x),-s(x)],[0,s(x),c(x)]])@np.array([[c(z),-s(z),0],[s(z),c(z),0],[0,0,1]])
class Sculpt:
    """builder with a transform stack; every solid goes to the current blend group"""
    def __init__(s): s.P=[];s.M=[(np.eye(3),np.zeros(3),1.)];s.g=0;s.mat=0;s.k=0.;s.amp=0.;s.fr=1.
    def push(s,p=(0,0,0),r=(0,0,0),sc=1.):
        R,T,S=s.M[-1];s.M.append((R@rot(*r),T+R@(np.array(p,float)*S),S*sc));return s
    def pop(s): s.M.pop()
    def group(s,mat=None,k=0.,amp=0.,fr=1.):
        s.g+=1;s.k=k;s.amp=amp;s.fr=fr
        if mat is not None: s.mat=mat
    def add(s,t,c,p,r=(0,0,0),op=0,k=None,mat=None,b=1.):
        R,T,S=s.M[-1];q=np.zeros(28);RR=R@rot(*r);c=T+R@(np.array(c,float)*S);k=s.k if k is None else k
        q[0]=t;q[1]=op;q[2]=k*S;q[3]=(s.mat if mat is None else mat) if op==0 or mat is not None else -1
        q[4:7]=c;q[7:16]=RR.T.flatten();q[16:16+len(p)]=np.array(p,float)*S;q[21]=s.amp*S if op==0 else 0;q[22]=s.fr/S;q[23]=s.g
        q[24:27]=c;q[27]=b*S+abs(q[21])*1.5
        if t==PLN: q[27]=1e6
        s.P.append(q)
    def ell(s,c,r,rot=(0,0,0),**k): s.add(ELL,c,r,rot,b=max(r),**k)
    def ball(s,c,r,**k): s.add(ELL,c,(r,r,r),b=r,**k)
    def cap(s,a,b,r,r2=None,**k):
        a,b=np.array(a,float),np.array(b,float);s.add(CAP,a,(*(b-a),r,r if r2 is None else r2),b=np.linalg.norm(b-a)+max(r,r2 or r),**k)
    def path(s,pts,r,r2=None,**k):
        n=len(pts)-1;r2=r if r2 is None else r2
        for i in range(n): s.cap(pts[i],pts[i+1],r+(r2-r)*i/n,r+(r2-r)*(i+1)/n,**k)
    def box(s,c,h,r=.02,rot=(0,0,0),**k): s.add(BOX,c,(*h,r),rot,b=math.sqrt(sum(v*v for v in h)),**k)
    def cyl(s,c,r,h,rd=.02,rot=(0,0,0),**k): s.add(CYL,c,(r,h,rd),rot,b=math.hypot(r,h),**k)
    def tor(s,c,R,r,rot=(0,0,0),**k): s.add(TOR,c,(R,r),rot,b=R+r,**k)
    def plane(s,c,rot=(0,0,0),**k): s.add(PLN,c,(),rot,**k)
    def cut(s,c,n,**k):
        """keep only the side of plane c that n points away from"""
        n=np.array(n,float);n/=np.linalg.norm(n);a=np.cross(n,[1,0,0] if abs(n[0])<.8 else [0,0,1]);a/=np.linalg.norm(a);R,T,S=s.M[-1];s.add(PLN,c,(),op=2,**k);s.P[-1][7:16]=(R@np.stack([a,n,np.cross(a,n)],1)).T.flatten()
    def local(s,X):
        """world positions -> the current local frame"""
        R,T,S=s.M[-1];return (X-T)@R/S
class Shot:
    """render + shade. lights: (vector or point, colour, point?, shadow?)"""
    def __init__(s,sc,eye,at,fov=30,w=256,h=128,ss=2,lights=(),far=60.,ortho=False,roll=0,shift=(0,0)):
        eye,at=np.array(eye,float),np.array(at,float);f=at-eye;f/=np.linalg.norm(f);r=np.cross(f,[math.sin(math.radians(roll)),math.cos(math.radians(roll)),0]);r/=np.linalg.norm(r);u=np.cross(r,f)
        s.w,s.h,s.ss=w,h,ss;foc=h*ss/2/math.tan(math.radians(fov)/2);s.f=foc/ss;s.eye,s.r,s.u,s.fw=eye,r,u,f;s.shift=shift
        cam=np.array([*eye,*r,*u,*f,foc,0,(w/2+shift[0])*ss,(h/2+shift[1])*ss]);s.lights=lights
        L=np.array([[*l[0],1. if len(l)>2 and l[2] else 0.,0. if len(l)>3 and not l[3] else 1.] for l in lights],float).reshape(-1,5)
        P=np.array(sc.P);key=os.path.join(tempfile.gettempdir(),'noom_'+hashlib.md5(b''.join(np.ascontiguousarray(a).tobytes() for a in (P,cam,L,np.array([w,h,ss,far,3.])))).hexdigest()+'.pkl')
        if os.path.exists(key): s.T,s.M,s.X,s.N,s.A,s.S=pickle.load(open(key,'rb'))
        else: r=trace(P,w*ss,h*ss,cam,L,far);s.T,s.M,s.X,s.N,s.A,s.S=r;pickle.dump(r,open(key,'wb'))
        s.hit=s.T<1e8
        V=s.X-eye;s.V=V/np.maximum(np.linalg.norm(V,axis=-1,keepdims=True),1e-9)
    def proj(s,p):
        d=np.array(p,float)-s.eye;z=d@s.fw;return (d@s.r/z*s.f+s.w/2+s.shift[0],-(d@s.u)/z*s.f+s.h/2+s.shift[1])
    def shade(s,mats,amb=(.03,.03,.05),bump=None,fog=None,rim=None,alb=None):
        """mats: {id:(rgb, spec, gloss, emit)} colours 0..1 -> linear RGB"""
        n=s.N if bump is None else bump/np.maximum(np.linalg.norm(bump,axis=-1,keepdims=True),1e-9)
        H,W=s.T.shape;B=np.zeros((H,W,3));sp=np.zeros((H,W));gl=np.ones((H,W));em=np.zeros((H,W,3))
        for m,v in mats.items():
            k=s.M==m;B[k]=v[0]
            if len(v)>1: sp[k]=v[1]
            if len(v)>2: gl[k]=v[2]
            if len(v)>3: em[k]=np.array(v[0])*v[3]
        if alb is not None: B=alb(s,B)
        o=B*np.array(amb)*(.35+.65*s.A[...,None])+em
        for i,l in enumerate(s.lights):
            p=np.array(l[0],float);L=(p-s.X) if len(l)>2 and l[2] else np.broadcast_to(p,s.X.shape);dl=np.linalg.norm(L,axis=-1,keepdims=True);L=L/np.maximum(dl,1e-6)
            df=np.clip((n*L).sum(-1),0,1)*s.S[...,i];Hh=L-s.V;Hh/=np.maximum(np.linalg.norm(Hh,axis=-1,keepdims=True),1e-6)
            sq=sp*np.clip((n*Hh).sum(-1),0,1)**gl*(df>0);at=1/(1+(dl[...,0]/l[4])**2) if len(l)>4 else 1.
            o+=(B*df[...,None]*(.5+.5*s.A[...,None])+sq[...,None])*np.array(l[1])*(at if np.isscalar(at) else at[...,None])
        if rim is not None:
            fr=np.clip(1+(n*s.V).sum(-1),0,1)**rim[1];o+=np.array(rim[0])*fr[...,None]*s.A[...,None]*np.clip((n*np.array(rim[2])).sum(-1),0,1)[...,None]
        if fog is not None: a=np.clip((s.T-fog[1])/(fog[2]-fog[1]),0,1)[...,None];o=o*(1-a)+np.array(fog[0])*a
        o[~s.hit]=np.nan;return o
    def level(s,o,gain=1.,g=.45,lift=.3):
        """linear RGB -> (tone 0..3 at picture size, coverage, main material)"""
        k=s.ss;m=s.hit.astype(float);v=np.nan_to_num(o)@np.array([.3,.55,.15]);v=np.clip((3+lift)*np.clip(v*gain,0,4)**g-lift,0,3)
        q=(v*m).reshape(s.h,k,s.w,k).sum((1,3));a=m.reshape(s.h,k,s.w,k).sum((1,3));return q/np.maximum(a,1e-6),a/(k*k),s.M[k//2::k,k//2::k].astype(int)
