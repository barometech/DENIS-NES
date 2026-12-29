"""Paint in PPU terms: a tone map (0 black .. 3 brightest) plus a palette wish per pixel."""
import numpy as np, math
from PIL import Image, ImageDraw
from scipy.ndimage import zoom, gaussian_filter
H,W=128,256;YY,XX=np.mgrid[0:H,0:W].astype(float)
def noise(cell,seed=0,oct=3,h=H,w=W,ax=1.,ay=1.):
    """smooth value noise 0..1"""
    r=np.random.RandomState(seed);o=np.zeros((h,w));a=1;t=0
    for k in range(oct):
        cy,cx=cell*ay/2**k,cell*ax/2**k;g=r.rand(int(h/cy)+4,int(w/cx)+4);y=np.arange(h)/cy;x=np.arange(w)/cx;yi=y.astype(int);xi=x.astype(int);fy=y-yi;fx=x-xi;fy=(fy*fy*(3-2*fy))[:,None];fx=(fx*fx*(3-2*fx))[None]
        A=lambda b,c:g[yi+b][:,xi+c];o+=a*((A(0,0)*(1-fx)+A(0,1)*fx)*(1-fy)+(A(1,0)*(1-fx)+A(1,1)*fx)*fy);t+=a;a*=.5
    return o/t
def poly(*pts,K=4):
    im=Image.new('L',(W*K,H*K));ImageDraw.Draw(im).polygon([((x+.0)*K,(y+.0)*K) for x,y in pts],fill=1);return np.array(im).reshape(H,K,W,K).mean((1,3))>=.5
def line(pts,w,K=4):
    im=Image.new('L',(W*K,H*K));d=ImageDraw.Draw(im);q=[(x*K,y*K) for x,y in pts];d.line(q,fill=1,width=max(1,int(w*K)),joint='curve')
    for x,y in q: d.ellipse([x-w*K/2,y-w*K/2,x+w*K/2,y+w*K/2],fill=1)
    return np.array(im).reshape(H,K,W,K).mean((1,3))>=.5
def ell(cx,cy,rx,ry): return ((XX+.5-cx)/rx)**2+((YY+.5-cy)/ry)**2<1
def rect(x0,y0,x1,y1): return (XX>=x0)&(XX<x1)&(YY>=y0)&(YY<y1)
def glow(cx,cy,r,p=2.,sx=1.,sy=1.): return 1/(1+(np.hypot((XX-cx)/sx,(YY-cy)/sy)/r)**p)
class Pic:
    def __init__(s): s.L=np.zeros((H,W));s.P=np.full((H,W),-1);s.x=np.zeros((H,W),bool);s.w=np.ones((H,W))
    def copy(s): o=Pic();o.L,o.P,o.x,o.w=s.L.copy(),s.P.copy(),s.x.copy(),s.w.copy();return o
    def fill(s,m,l,p=None,exact=False):
        l=np.broadcast_to(np.asarray(l,float),(H,W));s.L[m]=l[m];s.x[m]=exact
        if p is not None: s.P[m]=p
        return s
    def add(s,l,p=None,m=True): s.L=np.clip(s.L+l*m,0,3);(s.P.__setitem__((l*m>.4),p) if p is not None else None);return s
    def shot(s,sh,o,pids,gain=1.,g=.45,lift=.3,cov=.5):
        """drop a rendered solid in; pids {material: palette}"""
        v,a,m=sh.level(o,gain,g,lift);k=a>=cov;s.L[k]=v[k];s.x[k]=False;q=np.full((H,W),-1)
        for i,p in pids.items(): q[m==i]=p
        s.P[k]=np.where(q[k]>=0,q[k],s.P[k]);s.last=k;return k
    def outline(s,m,l=0.):
        e=np.zeros_like(m);e[1:]|=m[:-1];e[:-1]|=m[1:];e[:,1:]|=m[:,:-1];e[:,:-1]|=m[:,1:];s.L[e&~m]=l
    def stars(s,n,seed,m=None,p=3):
        r=np.random.RandomState(seed)
        for _ in range(n):
            x,y=r.randint(1,W-1),r.randint(1,H-1)
            if m is None or m[y,x]: s.L[y,x]=[3,2,2,1][r.randint(4)];s.x[y,x]=True;s.P[y,x]=p if s.P[y,x]<0 else s.P[y,x]
    def drip(s,x,y,ln,p,l=2.,w=2,hi=None):
        """a run of blood with a heavy drop at the end"""
        m=rect(x,y,x+w,y+ln)|ell(x+w/2,y+ln,w*.5+.9,w*.6+1.4);s.fill(m,l,p,True)
        if hi is not None: s.fill(rect(x,y+ln-1,x+1,y+ln+1),hi,p,True)
    def splat(s,cx,cy,r,seed,p,l=2.,n=26,ang=None,mask=None):
        q=np.random.RandomState(seed);m=ell(cx,cy,r,r*.8)
        for _ in range(n):
            a=q.rand()*6.28 if ang is None else math.radians(ang)+q.normal()*.5;d=r*(.7+q.rand()**2*2.6);z=max(.7,r*.32*q.rand()**1.5*(1.7-d/r/2.6));m|=line([(cx+math.cos(a)*d*.8,cy+math.sin(a)*d*.7),(cx+math.cos(a)*d,cy+math.sin(a)*d)],z)
        if mask is not None: m&=mask
        s.fill(m,l,p);return m
def grille(s): pass
