"""WAV -> NES delta samples (DPCM). Viterbi search over the 64 output levels, so slope overload is spread as well as possible."""
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
RATE=[4182,4710,5264,5593,6258,7046,7919,8363,9420,11186,12604,13983,16885,21307,24858,33144]
def load(p,rate,maxs=None,pitch=1.0,trim=.02):
    x,sr=sf.read(p); x=x if x.ndim==1 else x.mean(1); e=np.abs(x); k=np.convolve(e,np.ones(400)/400,'same'); i=np.flatnonzero(k>trim*k.max()); x=x[i[0]:i[-1]+1]
    n=len(x)/sr; q=pitch
    if maxs and n/q>maxs: q=n/maxs
    m=int(n/q*rate); t=np.arange(m)*len(x)/m
    x=sosfilt(butter(4,min(.95,.42*rate/(sr/2)),output='sos',btype='low'),x) if .42*rate<sr/2 else x
    return np.interp(t,np.arange(len(x)),x)
def shape(x,rate,drive=2.2):
    x=sosfilt(butter(2,110/(rate/2),btype='high',output='sos'),x); x=x/np.abs(x).max(); x=np.tanh(x*drive); f=min(60,len(x)//4); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); return x/np.abs(x).max()
def crush(x,rate):
    """a hoarse voice of a 1989 cartridge: telephone band, hard clipping, 9 levels, two samples of three lost"""
    x=sosfilt(butter(2,[250/(rate/2),2600/(rate/2)],btype='band',output='sos'),x); x=np.clip(x/np.abs(x).max()*3,-1,1)
    x=np.round(x*4)/4; x=np.repeat(x[::3],3)[:len(x)]; f=60; x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); return x
def encode(x,start=32,amp=30):
    T=np.clip(31.5+x*amp,0,63); n=(len(T)+7)//8*8; n=((n//8-1+15)//16*16+1)*8; T=np.concatenate([T,np.full(n-len(T),31.5)])    # length must be 16k+1 bytes
    L=np.arange(64); C=np.full(64,1e9); C[start]=0; bk=np.zeros((n,64),np.int8)
    for i in range(n):
        up=np.concatenate([[1e9],C[:-1]]); dn=np.concatenate([C[1:],[1e9]])
        b=up<=dn; C=np.where(b,up,dn)+(L-T[i])**2; bk[i]=b
        C-=C.min()
    s=int(C.argmin()); bits=np.zeros(n,int); out=np.zeros(n)
    for i in range(n-1,-1,-1):
        out[i]=s; b=bk[i][s]; bits[i]=b
        s+=-1 if b else 1
    return bytes(int(sum(int(bits[i+k])<<k for k in range(8))) for i in range(0,n,8)),(out-31.5)/31.5
