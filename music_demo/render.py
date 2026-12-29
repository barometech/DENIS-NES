"""Рендер демки одним запуском: python render.py  ->  demo.wav, demo.mp3, spectrogram.png, regs.bin, dpcm.bin, report.json
Модель 2A03 NTSC потактовая (1 789 773 Гц), регистры пишутся раз в кадр (29780,5 такта)."""
import os,sys,json,math,ctypes,subprocess,shutil,wave,time
if os.name=='nt':                                       # пониженный приоритет, один поток
    k=ctypes.WinDLL('kernel32'); k.GetCurrentProcess.restype=ctypes.c_void_p; k.SetPriorityClass.argtypes=[ctypes.c_void_p,ctypes.c_uint32]; assert k.SetPriorityClass(k.GetCurrentProcess(),0x4000)
for v in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[v]='1'
sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); t0=time.time()
import numpy as np
from numba import njit
from scipy.signal import resample_poly,butter,sosfilt,lfilter,spectrogram
import song
CPU=1789773; FRAME=29780.5; FPS=CPU/FRAME; SR=44100
RATE=[428,380,340,320,286,254,226,214,190,160,142,128,106,84,72,54]
NOTE={n:i for i,n in enumerate(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'])}
midi=lambda t:12*(int(t[-1])+1)+NOTE[t[:-1]]
PER=lambda m,tri=False:round(CPU/((32 if tri else 16)*440*2**((m-69)/12))-1)
# ================= DPCM: синтез и кодирование
@njit
def vit(T,start,end):
    n=len(T); C=np.full(64,1e12); C[start]=0; bk=np.zeros((n,64),np.int8)
    for i in range(n):
        D=np.empty(64)
        for l in range(64):
            u=C[l-1] if l>0 else 1e15; d=C[l+1] if l<63 else 1e15
            if u<=d: D[l]=u; bk[i,l]=1
            else: D[l]=d
            D[l]+=(l-T[i])**2
        C=D
    s=end if C[end]<1e11 else end+1; bits=np.zeros(n,np.uint8)
    for i in range(n-1,-1,-1): b=bk[i,s]; bits[i]=b; s+=-1 if b else 1
    return bits
LO=10                                                   # уровень покоя ЦАП (из 63): низкий, чтобы не глушить треугольник и шум
def enc(x,amp,fade):
    n=((math.ceil(len(x)/8)-1+15)//16*16+1)*8; x=np.concatenate([x,np.zeros(n-len(x))]); x=x/np.abs(x).max()
    off=np.ones(n); f=int(fade*n); off[-f:]=.5+.5*np.cos(np.linspace(0,np.pi,f)); off[:24]=np.linspace(0,1,24)
    b=vit(np.clip(LO+off*(31-LO)+x*amp*np.minimum(1,off*1.2),0,63),LO,LO); return bytes(np.packbits(b,bitorder='little'))
def samples():
    r=np.random.RandomState(1555); o={}
    def tt(ms,ri): sr=CPU/RATE[ri]; n=int(sr*ms/1000); return np.arange(n)/sr,sr
    t,sr=tt(116,15); ph=2*np.pi*np.cumsum(52+230*np.exp(-t*42)+500*np.exp(-t*400))/sr
    o['kick']=(15,enc(np.tanh(2.4*np.sin(ph)*np.exp(-t*17)+.5*r.randn(len(t))*np.exp(-t*420)),25,.35))
    t,sr=tt(150,15); nz=sosfilt(butter(2,[900/(sr/2),7000/(sr/2)],'band',output='sos'),r.randn(len(t))); nz/=np.abs(nz).max()
    ph=2*np.pi*np.cumsum(186+150*np.exp(-t*70))/sr
    o['snare']=(15,enc(np.tanh(1.5*np.sin(ph)*np.exp(-t*26)+2.6*nz*np.exp(-t*21)),26,.3))
    t,sr=tt(158,14); ph=2*np.pi*np.cumsum(118+95*np.exp(-t*26))/sr
    o['tom']=(14,enc(np.tanh(2*(np.sin(ph)+.3*np.sin(1.59*ph))*np.exp(-t*13)+.4*r.randn(len(t))*np.exp(-t*300)),25,.35))
    t,sr=tt(232,14); f=440*2**((54-69)/12); x=np.zeros(len(t))            # удар-аккорд: F#3+C#4+F#4 пилой, кварта получается сменой частоты 72->54 такта
    for m,a in((1,1),(1.4983,.8),(2,.8),(2.006,.5),(4,.3)):
        for h in range(1,9):
            if f*m*h<7000: x+=a/h*np.sin(2*np.pi*f*m*h*t+h*m)
    o['hit']=(14,enc(np.tanh(1.1*x*np.exp(-t*9)),23,.3)); return o
SMP=samples(); ORDER=['kick','snare','tom','hit']; blob=b''; ADR={}
for k_ in ORDER:
    blob+=bytes([0x55])*(-len(blob)%64); ADR[k_]=len(blob)//64; blob+=SMP[k_][1]; assert (len(SMP[k_][1])-1)%16==0
# ================= инструменты: громкость, скважность, полутоновый сдвиг по кадрам; последний элемент держится
ARPS={'min':(0,3,7),'maj':(0,4,7),'min5':(0,3,7),'dom':(0,4,10)}
stab=([12,12,10,8,6,5,4,3,1,0,0,3,3,2,1,0],[2,1,0])
INS={'lead':([11,13,12,12,11,11,10,10,9,9,9,8],[2,2,1],[-1,0]),'solo':([10,12,13,13,12,12,11,11,11,10],[2,2,2,2,2,2,2,2,1],[-2,-1,0]),
 'swell':([2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10],[0]*24+[1]*24+[2],[0]),'chug':([13,12,10,8,7,5,4,3,1,0,0,3,2,1,0],[2,1],[12,0]),
 'pluck':([12,11,9,7,6,4,3,2,1,0,0,3,3,2,1,0],[1,1,0],[0]),'harm':([8,9,9,8,8,7,7,7,6],[1],[-1,0]),'echo':([7,8,7,7,6,6,5,5,4],[1],[0])}
for q,a in ARPS.items(): INS[q]=(stab[0],stab[1],a)
OWNTAIL=('chug','pluck',*ARPS)                          # у коротких тембров эхо записано прямо в огибающую, пауза их не режет
OFFENV=[4,4,3,3,2,2,2,1,1,1,0]                             # эхо одним каналом: на паузе та же нота тихо
VIBD=[0,1,2,1,0,-1,-2,-1]
# барабан: (сэмпл, индекс частоты, шум[(громк,период,режим)], перехват треугольника [гц])
def nz(v,p,m=0): return [(a,p[min(i,len(p)-1)],m) for i,a in enumerate(v)]
KT=[210,120,72]; ST=[330,240]
DR={'K':('kick',15,nz([11,5,2],[9,12,13]),KT),'S':('snare',15,nz([15,14,12,10,8,7,5,4,3,2,1],[5,4,5,6]),ST),'G':(None,0,nz([8,6,4,2,1],[5,6]),[]),
 'H':(None,0,nz([10,7,4,2,1],[2,1]),[]),'h':(None,0,nz([6,4,2,1],[1]),[]),'O':(None,0,nz([11,10,9,8,7,6,5,4,4,3,2,1],[2]),[]),
 'C':('kick',15,nz([15,13,12,11,10,9,8,8,7,7,6,6,5,5,4,4,4,3,3,3,2,2,2,2,1,1,1,1],[4,3,3,4]),KT),
 'T':('tom',15,nz([9,5,3,1],[8,10]),[300,240,200,175]),'U':('tom',14,nz([9,5,3,1],[9,11]),[230,185,150,130]),'V':('tom',13,nz([10,6,3,1],[10,12]),[180,140,115,98]),
 'X':('hit',14,nz([13,10,7,5,3,2,1],[6,7,8]),KT),'Y':('hit',15,nz([13,10,7,5,3,2,1],[6,7,8]),KT),'M':(None,0,nz([9,7,5,3,2,1],[4],1),[])}
# ================= данные: упаковка дорожек в байты и обратная распаковка (проверка размера)
INAMES=list(INS); DNAMES=list(DR)
def pack(p,ins=None):
    b=[]; i=0; last=None
    while i<16:
        t=p[i]; n=1
        while i+n<16 and p[i+n]==('-' if t!='.' else '.'): n+=1
        if n!=last: b.append(0x80|n); last=n
        if t=='-': b.append(0x7e)
        elif t=='.': b.append(0x7f)
        else:
            if t[0]=='~': b.append(0x7d)
            b.append(midi(t.lstrip('~'))-24)
        i+=n
    return bytes(b)
def unpack(b):
    o=[]; n=1; sl=''
    for c in b:
        if c>=0x80: n=c&31
        elif c==0x7d: sl='~'
        else:
            nn=lambda m:sl+list(NOTE)[m%12]+str(m//12-1)
            o+=(['.']*n if c==0x7f else ['-']*n if c==0x7e else [nn(c+24)]+['-']*(n-1)); sl=''
    return tuple(o)
def packd(p):                                              # барабаны: 2 шага на байт (по 4 бита), 14 видов + пауза
    v=[0 if t=='.' else DNAMES.index(t)+1 for t in p]; assert max(v)<16; return bytes(v[i]<<4|v[i+1] for i in range(0,16,2))
pats={}; order=[]
def pid(b): return pats.setdefault(b,len(pats))
for l,li,h,hi,b,d in song.S:
    for p in([l,b]+([] if h=='ECHO' else [h])): assert unpack(pack(p))==p,(p,unpack(pack(p)))
    order+=[pid(pack(l)),INAMES.index(li)<<4|INAMES.index(hi),255 if h=='ECHO' else pid(pack(h)),pid(pack(b)),pid(packd(d))]
SIZE={'паттерны':sum(map(len,pats)),'указатели':2*len(pats),'порядок':len(order)+1,
 'инструменты':sum(len(a)+len(b)+len(c)+3 for a,b,c in INS.values())+len(OFFENV),'барабаны':sum(3+2*len(n)+2*len(t) for _,_,n,t in DR.values()),'частоты нот':2*72}
SIZE['всего']=sum(SIZE.values())
# ================= движок: кадр -> регистры
REG=[0x4000,0x4001,0x4002,0x4003,0x4004,0x4005,0x4006,0x4007,0x4008,0x400A,0x400B,0x400C,0x400E,0x400F,0x4010,0x4011,0x4012,0x4013,0x4015]
def engine(passes=2):
    W=[]; f=0; starts=[]; g=0
    def w(a,v): assert a in REG and 0<=v<=255,(hex(a),v); W.append((f,a,v))
    w(0x4015,0x0f); w(0x4001,8); w(0x4005,8); w(0x400F,8); w(0x4011,LO*2)
    class V: pass
    vs=[]
    for i in range(2): v=V(); v.m=None; v.t=0; v.ins='lead'; v.off=99; v.hi=-1; v.fr=0.; v.base=0x4000+4*i; v.det=i; vs.append(v)
    bm=None; bp=0; dn=[]; di=0; tk=[]; ti=0; thi=-1; tri_on=None; last={}
    hist=[]                                                # для эха соло: нота и слайд с задержкой 3 шага
    def once(a,v):
        if last.get(a)!=v: last[a]=v; w(a,v)
    for ps in range(passes):
        starts.append(f)
        for l,li,h,hi,b,d in song.S:
            for r in range(16):
                def trig(v,t,ins):
                    if t=='-': return
                    if t=='.':
                        if v.off==99 and v.m is not None and v.ins not in OWNTAIL: v.off=0
                        return
                    m=midi(t.lstrip('~')); sl=t[0]=='~' and v.m is not None
                    v.fr=(PER(v.m)-PER(m)) if sl else 0.; v.m=m; v.off=99; v.ins=ins
                    v.t=2 if sl else 0
                hist.append(l[r]); trig(vs[0],l[r],li); trig(vs[1],(hist[-4] if len(hist)>3 else '.') if h=='ECHO' else h[r],hi)
                t=b[r]
                if t=='.': bm=None
                elif t!='-':
                    m=midi(t.lstrip('~')); bp=(PER(bm,1)-PER(m,1)) if t[0]=='~' and bm else 0.; bm=m
                c=d[r]
                if c!='.':
                    sm,ri,dn,tk_=DR[c]; di=0
                    if tk_: tk=tk_; ti=0
                    if sm:
                        w(0x4015,0x0f); w(0x4010,ri); w(0x4011,LO*2); w(0x4012,ADR[sm]); w(0x4013,(len(SMP[sm][1])-1)//16); w(0x4015,0x1f)
                for _ in range(song.GROOVE[g&1]):
                    for v in vs:
                        if v.m is None: once(v.base,0x30); continue
                        vol,du,ar=INS[v.ins]; at=lambda s,i:s[min(i,len(s)-1)]
                        if v.off<99: vv=OFFENV[min(v.off,len(OFFENV)-1)] if at(vol,v.t)>2 or v.off else 0; v.off=min(98,v.off+1)
                        else: vv=at(vol,v.t)
                        s=ar[v.t%len(ar)] if v.ins in ARPS else at(ar,v.t)
                        p=PER(v.m+s)+v.det*(1 if v.ins in('echo','harm') else 0)+round(v.fr); v.fr*=.62
                        if v.t>16 and v.ins in('lead','solo','swell','harm','echo'): p+=round(VIBD[(v.t//2)%8]*p/(260 if v.ins=='solo' else 340))
                        assert 8<=p<=2047,p
                        once(v.base,at(du,v.t)<<6|0x30|vv); once(v.base+2,p&255)
                        if p>>8!=v.hi: v.hi=p>>8; w(v.base+3,8|p>>8)
                        if v.off==99: v.t+=1
                    if ti<len(tk): p=round(CPU/32/tk[ti]-1); ti+=1; on=1
                    elif bm: p=PER(bm,1)+round(bp); bp*=.72; on=1
                    else: on=0
                    if on:
                        assert 2<=p<=2047; once(0x400A,p&255)
                        if p>>8!=thi: thi=p>>8; w(0x400B,8|p>>8)
                    once(0x4008,0xff if on else 0x80)
                    if di<len(dn): v_,p_,m_=dn[di]; di+=1; once(0x400C,0x30|v_); once(0x400E,m_<<7|p_)
                    else: once(0x400C,0x30)
                    f+=1
                g+=1
    return W,starts,f
# ================= 2A03
MASKS=np.array([31,30,29,27,23,15,5])                   # полный микс; без каждого канала по очереди; только пульс 1 + треугольник
@njit
def apu(cyc,adr,val,total,mem,per_out,nout,masks):      # по событиям: время прыгает к ближайшему срабатыванию таймера, шаг точен до такта
    M=len(masks); out=np.zeros((nout,M)); DT=np.array([[0,1,0,0,0,0,0,0],[0,1,1,0,0,0,0,0],[0,1,1,1,1,0,0,0],[1,0,0,1,1,1,1,1]])
    NP=np.array([4,8,16,32,64,96,128,160,202,254,380,508,762,1016,2034,4068])
    R=np.array([428,380,340,320,286,254,226,214,190,160,142,128,106,84,72,54])
    per=np.zeros(3,np.int64); seq=np.zeros(3,np.int64); vol=np.zeros(3,np.int64); du=np.zeros(3,np.int64); neg=np.zeros(3,np.int64); nx=np.array([2,2,1,4,428],np.int64)
    lin=0; linr=0; nper=4; nm=0; nv=0; sh=1; dr=428; lev=0; sa=0; sl=0; rem=0; ptr=0; bits=0; nb=0; act=0; steal=0
    w=0; nw=len(cyc); q=0.0; qn=CPU/240.0; t=0; o=0; edge=per_out; acc=np.zeros(M); y=np.zeros(M)
    while t<total and o<nout:
        while w<nw and cyc[w]<=t:
            a=adr[w]-0x4000; v=val[w]; w+=1
            if a<8:
                i=a>>2; k=a&3
                if k==0: vol[i]=v&15; du[i]=v>>6
                elif k==1: neg[i]=v>>3&1
                elif k==2: per[i]=(per[i]&0x700)|v
                else: per[i]=(per[i]&255)|(v&7)<<8; seq[i]=0
            elif a==8: linr=v&127
            elif a==10: per[2]=(per[2]&0x700)|v
            elif a==11: per[2]=(per[2]&255)|(v&7)<<8
            elif a==12: nv=v&15
            elif a==14: nper=NP[v&15]; nm=v>>7
            elif a==16: dr=R[v&15]
            elif a==17: lev=v&127
            elif a==18: sa=v*64
            elif a==19: sl=v*16+1
            elif a==21:
                if v&16:
                    if rem==0: ptr=sa; rem=sl
                else: rem=0
        if t>=q: lin=linr; q+=qn
        for i in range(2):
            if nx[i]<=t: nx[i]=t+2*(per[i]+1); seq[i]=(seq[i]-1)&7
        if nx[2]<=t:
            nx[2]=t+per[2]+1
            if lin>0: seq[2]=(seq[2]+1)&31
        if nv==0 and nx[3]<=t: nx[3]=t+600                 # шум заглушён: регистр сдвига не считаем (не слышен)
        if nx[3]<=t: nx[3]=t+nper; fb=(sh^(sh>>(6 if nm else 1)))&1; sh=(sh>>1)|(fb<<14)
        if nx[4]<=t:
            nx[4]=t+dr
            if nb==0:
                if rem>0: bits=mem[ptr]; ptr+=1; rem-=1; nb=8; act=1; steal+=1
                else: act=0
            if act and nb>0:
                if bits&1:
                    if lev<=125: lev+=2
                elif lev>=2: lev-=2
                bits>>=1; nb-=1
        p1=vol[0]*DT[du[0],seq[0]] if per[0]>=8 and (neg[0] or per[0]<1024) else 0
        p2=vol[1]*DT[du[1],seq[1]] if per[1]>=8 and (neg[1] or per[1]<1024) else 0
        tr=15-seq[2] if seq[2]<16 else seq[2]-16
        n=0 if sh&1 else nv
        for j in range(M):
            m=masks[j]; s=(p1 if m&1 else 0)+(p2 if m&2 else 0); x=(tr/8227 if m&4 else 0.)+(n/12241 if m&8 else 0.)+(lev/22638 if m&16 else 0.)
            y[j]=(95.88/(8128/s+100) if s else 0.)+(159.79/(1/x+100) if x>0 else 0.)
        t2=min(nx.min(),int(q)+1,total)
        if w<nw: t2=min(t2,cyc[w])
        if t2<=t: t2=t+1
        a0=float(t)
        while o<nout and t2>=edge:
            for j in range(M): out[o,j]=(acc[j]+y[j]*(edge-a0))/per_out; acc[j]=0.
            a0=edge; o+=1; edge+=per_out
        for j in range(M): acc[j]+=y[j]*(t2-a0)
        t=t2
    return out,steal
def hp(x,fc,sr=SR): a=1/(1+2*np.pi*fc/sr); return lfilter([a,-a],[1,-a],x)
def lp(x,fc,sr=SR): b=1-math.exp(-2*np.pi*fc/sr); return lfilter([b],[1,b-1],x)
if __name__=='__main__':
    W,st,nf=engine(2); OS=6; mem=np.frombuffer(blob+bytes(64),np.uint8).astype(np.int64)
    cyc=np.array([int(f*FRAME) for f,_,_ in W]); adr=np.array([a for _,a,_ in W]); val=np.array([v for *_,v in W]); tot=int(nf*FRAME); per_out=CPU/(SR*OS); nout=int(tot/per_out)-1
    o,steal=apu(cyc,adr,val,tot,mem,per_out,nout,MASKS); post=lambda x:lp(hp(resample_poly(x,1,OS),90),14000)   # выход NES: ФВЧ 90 Гц, ФНЧ 14 кГц (nesdev APU Mixer)
    mix=[post(o[:,j]) for j in range(len(MASKS))]; full=mix[0]; s1=round(st[1]*FRAME/CPU*SR); L=round((nf-st[1])*FRAME/CPU*SR); L=min(L,len(full)-s1)
    x=full[s1:s1+L].copy(); n=int(.004*SR); u=np.linspace(0,1,n); x[-n:]=x[-n:]*(1-u)+full[s1-n:s1]*u   # последние 4 мс сводятся к тому, что звучало перед началом круга
    G=.89/np.abs(x).max(); y=x*G; pcm=np.round(y*32767).astype(np.int16)
    with wave.open(os.path.join(HERE,'demo.wav'),'wb') as wv: wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes(pcm.tobytes())
    ff=shutil.which('ffmpeg')
    if ff: subprocess.run([ff,'-y','-loglevel','error','-threads','1','-i',os.path.join(HERE,'demo.wav'),'-b:a','192k',os.path.join(HERE,'demo.mp3')],check=True)
    open(os.path.join(HERE,'dpcm.bin'),'wb').write(blob); json.dump({'frames':nf,'start2':st[1],'w':[[f,a,v] for f,a,v in W]},open(os.path.join(HERE,'regs.json'),'w'))
    db=lambda v:round(20*math.log10(max(1e-9,float(v))),1); rms=lambda v:np.sqrt(np.mean(v**2)); barS=16*5.5*FRAME/CPU*SR
    # вклад канала = полный микс минус микс без него (учитывает нелинейный микшер)
    names=['пульс1','пульс2','треугольник','шум','DPCM']; stem={}
    for i,nm in enumerate(names): stem[nm]=(full-mix[i+1])[s1:s1+L]*G
    surv=mix[6][s1:s1+L]*G
    parts=song.PARTS+[('конец',len(song.S))]; tab={}
    for (nm,a),(_,b) in zip(parts,parts[1:]): sl=slice(int(a*barS),int(b*barS)); tab[nm]={'такты':[a,b],'микс дБ':db(rms(y[sl])),**{k_:db(rms(v[sl])) for k_,v in stem.items()},'без пульса2/шума/DPCM':db(rms(surv[sl]))}
    dj=np.abs(np.diff(y)); rng={}
    for f,a,v in W: rng.setdefault(hex(a),[v,v]); q=rng[hex(a)]; q[0]=min(q[0],v); q[1]=max(q[1],v)
    P=np.abs(np.fft.rfft(y*np.hanning(len(y))))**2; fr=np.fft.rfftfreq(len(y),1/SR); bands={f'{a}-{b}':round(10*math.log10(P[(fr>=a)&(fr<b)].sum()/P.sum()),1) for a,b in((20,120),(120,300),(300,1000),(1000,3000),(3000,8000),(8000,20000))}
    trg=sum(1 for f,a,v in W if a==0x4015 and v==0x1f and f>=st[1]); wpf=np.bincount([f for f,_,_ in W],minlength=nf)
    rep={'длительность с':round(L/SR,3),'кадров':nf-st[1],'тактов':len(song.S),'BPM':round(FPS*60/22,1),'пик':round(float(np.abs(y).max()),4),'отсчётов на пределе':int((np.abs(pcm.astype(int))>=32767).sum()),
     'стык петли: скачок':round(float(abs(y[0]-y[-1])),5),'скачки внутри 50/99/100 %':[round(float(q),5) for q in np.percentile(dj,[50,99,100])],'RMS дБ':db(rms(y)),'части':tab,'спектр дБ':bands,'диапазоны регистров':rng,
     'DPCM байт':{**{k_:len(SMP[k_][1]) for k_ in ORDER},'с выравниванием':len(blob),'урезанный kick+snare':ADR['snare']*64+len(SMP['snare'][1])},'данные':SIZE,'паттернов':len(pats),
     'DPCM запусков за круг':trg,'DPCM байт считано за 2 круга':int(steal),'доля CPU на DMA % (по 4 такта)':round(steal*4/tot*100,3),'записей регистров в кадр ср/макс':[round(float(wpf.mean()),2),int(wpf.max())]}
    json.dump(rep,open(os.path.join(HERE,'report.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig,ax=plt.subplots(7,1,figsize=(15,17),sharex=True)
    for a_,(nm,v) in zip(ax,[('микс',y)]+list(stem.items())+[('пульс1+треугольник (эффект забрал остальное)',surv)]):
        F,Ti,Z=spectrogram(v,SR,nperseg=2048,noverlap=1024); a_.pcolormesh(Ti,F,10*np.log10(Z+1e-12),vmin=-95,vmax=-30,cmap='magma',rasterized=True); a_.set_ylim(40,16000); a_.set_yscale('log'); a_.set_title(nm,fontsize=9,loc='left')
        for n_,p in song.PARTS: a_.axvline(p*barS/SR,color='w',lw=.6)
    plt.tight_layout(); plt.savefig(os.path.join(HERE,'spectrogram.png'),dpi=65)
    sys.stdout.reconfigure(encoding='utf-8'); print(json.dumps(rep,ensure_ascii=False,indent=None)); print('сек',round(time.time()-t0,1))
