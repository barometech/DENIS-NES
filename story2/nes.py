"""256x128 stills for the PPU: 4 palettes of 3 colours + black, one palette per 16x16, at most 208 tiles with all phases."""
import numpy as np, sys, os
from PIL import Image
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tools'))
from gfx import CH,glyph
def lab(c):
    c=np.asarray(c,float)/255;c=np.where(c<=.04045,c/12.92,((np.maximum(c,0)+.055)/1.055)**2.4)
    x=c@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]]);x=x/np.array([.9505,1,1.089]);f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
P2C=np.array([(98,98,98),(0,31,178),(36,4,200),(82,0,178),(115,0,118),(128,0,36),(115,11,0),(82,40,0),(36,68,0),(0,87,0),(0,92,0),(0,83,36),(0,60,118),(0,0,0),(0,0,0),(0,0,0),
 (171,171,171),(13,87,255),(75,48,255),(138,19,255),(188,8,214),(210,18,105),(199,46,0),(157,84,0),(96,123,0),(32,152,0),(0,163,0),(0,153,66),(0,125,180),(0,0,0),(0,0,0),(0,0,0),
 (255,255,255),(83,174,255),(144,133,255),(211,101,255),(255,87,255),(255,93,207),(255,119,87),(250,158,0),(189,199,0),(122,231,0),(67,246,17),(38,239,126),(44,213,246),(78,78,78),(0,0,0),(0,0,0),
 (255,255,255),(182,225,255),(206,209,255),(233,195,255),(255,188,255),(255,189,244),(255,198,195),(255,213,154),(233,230,129),(206,244,129),(182,251,154),(169,250,195),(169,240,244),(184,184,184),(0,0,0),(0,0,0)])
USE=[i for i in range(64) if (i&15)<13]+[0x2D]; CAPTION=[0x2D,0x10,0x30]; MAXT=208
LAB=lab(P2C); BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
def rgb(i): return tuple(int(v) for v in P2C[i])
def convert(frames,pal,pid,dith=.3,weight=None,force=None,exact=None,clean=True):
    """frames: tone maps 128x256, 0 black .. 3 brightest; pid: palette wish per pixel (-1 none); weight: where detail matters"""
    pal=[list(p) for p in pal]+[CAPTION];assert len(pal)==4
    tot=np.maximum.reduce([np.asarray(f,float) for f in frames]);sc=np.stack([(tot*(pid==p)*(1 if weight is None else np.sqrt(weight))).reshape(8,16,16,16).sum((1,3)) for p in range(4)]);att=np.where(sc.max(0)>1e-6,sc.argmax(0),3)
    for q,v in (force or {}).items(): att[q]=v
    pc=np.array([[0x0F]+p for p in pal]);ap=np.kron(att,np.ones((16,16),int));I=[];x=np.zeros((128,256),bool) if exact is None else exact
    for f in frames:
        i=np.clip(np.floor(np.asarray(f,float)+.5+np.tile(BAY,(32,64))*dith*(~x)),0,3).astype(int)
        if clean:                         # lonely specks cost tiles and read as noise
            pd=np.pad(i,1,mode='edge');nb=np.stack([pd[:-2,1:-1],pd[2:,1:-1],pd[1:-1,:-2],pd[1:-1,2:]]);i=np.where((nb==nb[0]).all(0)&(nb[0]!=i)&~x,nb[0],i)
        I.append(i)
    W=np.ones((128,256)) if weight is None else np.asarray(weight,float);wt=W.reshape(16,8,32,8).mean((1,3)).flatten()
    cut=lambda i:i.reshape(16,8,32,8).transpose(0,2,1,3).reshape(512,8,8)
    base=cut(I[0]);T=[base];pos=[np.arange(512)];sl=[np.arange(512)];n=512
    for i in I[1:]:
        c=cut(i);ch=np.where((c!=base).any((1,2)))[0];s=np.arange(512);s[ch]=n+np.arange(len(ch));n+=len(ch);T.append(c[ch]);pos.append(ch);sl.append(s)
    T=np.concatenate(T);pos=np.concatenate(pos);pl=att[pos//32//2,pos%32//2];u,inv=np.unique(T.reshape(len(T),64),axis=0,return_inverse=True);inv=inv.flatten();before=len(u)
    def feat(t,p):
        c=LAB[pc[p]][t].reshape(len(t),8,8,3);a=c.reshape(-1,4,2,4,2,3).mean((2,4)).reshape(len(t),-1);b=c.reshape(-1,2,4,2,4,3).mean((2,4)).reshape(len(t),-1);return np.concatenate([a,b*1.2,c.reshape(len(t),-1)*.18],1)
    if len(u)>MAXT:
        Q=[feat(u,p) for p in range(4)];C=np.zeros((len(T),len(u)))
        for p in range(4):
            k=np.where(pl==p)[0]
            if len(k): G=Q[p][inv[k]];C[k]=np.maximum((G**2).sum(1)[:,None]+(Q[p]**2).sum(1)[None]-2*G@Q[p].T,0)*wt[pos[k]][:,None]
        A=np.zeros((len(u),len(u)));np.add.at(A,inv,C);np.fill_diagonal(A,np.inf);alive=np.ones(len(u),bool)
        for _ in range(len(u)-MAXT):
            k,j=divmod(int(A.argmin()),len(u));A[j]+=A[k];A[j,j]=np.inf;A[k]=np.inf;A[:,k]=np.inf;alive[k]=False
        al=np.where(alive)[0];inv=C[:,al].argmin(1);u=u[al]
    # drop what nobody uses any more
    us=np.unique(inv);re=np.zeros(len(u),int);re[us]=np.arange(len(us));inv=re[inv];tiles=[t.reshape(8,8).astype(np.uint8) for t in u[us]]
    maps=[inv[s].reshape(16,32) for s in sl]
    def show(m): i=np.stack(tiles)[m].transpose(0,2,1,3).reshape(128,256);return Image.fromarray(P2C[pc[ap,i]].astype(np.uint8))
    r=dict(tiles=tiles,map=maps[0],att=att,pal=pal,phases=maps if len(maps)>1 else [],before=before);r['prev']=[show(m) for m in maps];return r
def check(r):
    assert 0<len(r['tiles'])<=MAXT;assert all(t.shape==(8,8) and t.max()<4 for t in r['tiles']);assert r['map'].shape==(16,32) and r['att'].shape==(8,16) and r['att'].max()<4
    assert sorted(r['pal'][3])==sorted(CAPTION) and len(r['pal'])==4 and all(len(p)==3 and all((c in USE) for c in p) for p in r['pal']);assert all(m.shape==(16,32) and m.max()<len(r['tiles']) for m in [r['map']]+list(r['phases']))
def screen(pic,lines):
    """whole NES screen 256x240: picture at rows 3..18, caption from row 21"""
    o=np.zeros((240,256,3),np.uint8);o[24:152]=np.array(pic)
    for i,l in enumerate(lines):
        x0=(32-len(l))//2
        for k,c in enumerate(l): g=glyph(c);y,x=(21+2*i)*8,(x0+k)*8;o[y:y+8,x:x+8]=P2C[[0x0F]+CAPTION][g]
    return Image.fromarray(o)
