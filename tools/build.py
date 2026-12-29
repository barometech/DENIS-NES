import sys,math,os; os.makedirs('build',exist_ok=True)
sys.path.insert(0,os.path.dirname(__file__)); import asm,gfx,levels,fd
import numpy as np
PACE=int(os.environ.get('PACE',3)); OUT=os.environ.get('OUT','build/noom.nes')
fl=math.floor
def tab(f,n=512): v=[fl(f(i))&0xffff for i in range(n)]; return bytes(x&255 for x in v),bytes(x>>8 for x in v)
env={}
env['S_L'],env['S_H']=tab(lambda i:(i-256)**2//4); env['D_L'],env['D_H']=tab(lambda i:(i-255)**2//4)
env['U_L'],env['U_H']=tab(lambda i:(i-128)**2//4); env['V_L'],env['V_H']=tab(lambda i:(i-127)**2//4)
raw=[max(.5,2*i+.5) for i in range(1024)]+[32*i+16 for i in range(1024)]
lg=[max(0,round(256*math.log2(r))) for r in raw]; env['LOGL']=bytes(v&255 for v in lg); env['LOGH']=bytes(v>>8 for v in lg)
rc=[min(65535,round(4194304/r)) for r in raw]; env['RECL']=bytes(v&255 for v in rc); env['RECH']=bytes(v>>8 for v in rc)
env['EXPT']=bytes(min(255,round(128*2**(-(i-256)/256))) for i in range(2304))
env['SINT']=bytes(round(127*math.sin(i*math.pi/128))&255 for i in range(320))
def cls(b):
    s=(b-256 if b>127 else b)/2; a=abs(s); k=0 if a<1 else 1 if a<3 else 2 if a<5.5 else 3 if a<9 else 4
    return (k if s>=0 or k==0 else k+4)*8
env['CLST']=bytes(cls(b) for b in range(256)); env['SHL3']=bytes(i*8&255 for i in range(256)); env['SHR5']=bytes(i>>5 for i in range(256))
bg,T,FI,nm=gfx.bgbanks(); env['T0'],env['T1'],env['T2']=map(bytes,T); env['FI']=bytes(FI)
th=[57.6,44.4,33.8,25.7,19.6,15,11.5,8.4]
env['SIZEOF']=bytes(sum(h<t for t in th) for h in range(128)); env['ATANT']=bytes(round(math.atan((i-128)/128)*128/math.pi)&255 for i in range(256))
SPRB=40
import hashlib,pickle                                 # converting the art takes most of a build: redo it only when fd.py or gfx.py change
_k=hashlib.md5(open('tools/fd.py','rb').read()+open('tools/gfx.py','rb').read()+b'%d'%SPRB).hexdigest(); _c=f'build/art_{_k}.pkl'
if os.path.exists(_c): env['WIDE'],(spr,blobs,where),fd.SPECK[0]=pickle.load(open(_c,'rb'))
else: env['WIDE']=fd.wide(); spr,blobs,where=fd.sprites(SPRB,gfx.Bank); pickle.dump((env['WIDE'],(spr,blobs,where),fd.SPECK[0]),open(_c,'wb'))
_big=np.array([[0,0,0,3,0,0,0,0],[0,0,2,3,2,0,0,0],[0,2,2,2,2,2,0,0],[0,2,3,2,2,2,0,0],[0,2,2,2,2,2,0,0],[0,0,2,2,2,0,0,0]]+[[0]*8]*2); _sm=np.array([[0]*8]*2+[[0,0,0,2,0,0,0,0],[0,0,2,3,2,0,0,0],[0,0,2,2,2,0,0,0]]+[[0]*8]*3)
for _i in(0,1):                                       # blood drops live in the last free tiles of both gun banks
    _b=bytearray(spr[_i]); assert not any(_b[60*16:]); _b[60*16:61*16]=gfx.enc(_sm); _b[62*16:63*16]=gfx.enc(_big); spr[_i]=bytes(_b)
tchr,tnt=gfx.title()
import saga,dmc,music
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'../music_ost')); import build_ost
import side; assert SPRB+len(spr)<=256; SLB,sidechr=side.build(256)
for r_,t_ in[(19,'НАЖМИ START'),(21,'А ОГОНЬ   В ШАГ ВБОК'),(23,'SELECT СМЕНА ОРУЖИЯ'),(27,'ГРАФИКА: FREEDOOM.GITHUB.IO')]: gfx.text(tnt,r_,t_)
at=bytearray([0x55]*64)
PALT=[0x0F,0x07,0x16,0x26, 0x0F,0x00,0x10,0x30]+[0x0F]*8
for r_ in range(3): 
    for c_ in range(8): at[r_*8+c_]=0
for c_ in range(8): at[24+c_]=0
at[32:40]=bytes([0x50]*8)
TITLE=dict(nts=[gfx.rle2(bytes(tnt.flatten().tolist())+bytes(at))],pal=[PALT[i+1:i+4] for i in range(0,16,4)],chr=36,f=0)
# spoken lines: 8K bank each = two chained delta samples
VO=[]; VLEN=[]
for k in('ru_title','ru_alone','ru_dead'):
    p='assets/voice/'+k+'.wav'; x_=dmc.crush(dmc.load(p,16885,1.9,.62),16885); d,_=dmc.encode(np.concatenate([x_,np.zeros(4081*8-len(x_))])); assert len(d)==4081; d2=b'\x55'*17; VLEN.append(1); VO.append((d[:4081].ljust(4096,b'\x55')+d2).ljust(8192,b'\x55'))
LV=[levels.comp(l) for l in levels.LEVELS]
LVA=[]; LVB=[]; banks=[None]
for l in LV:
    assert len(l)<=8192; LVA.append(0x8000); LVB.append(131+len(LVB)); banks.append(bytes(l).ljust(8192,b'\xff'))
ntg=np.zeros((30,32),int); ntg[2:22]=0; ntg[22]=68
at=bytearray(64)
for r in range(8):
    for c in range(8): at[r*8+c]=0x00 if r<3 else 0x55 if r<5 else 0xA5 if r==5 else 0xAA
# horizon is row 12 = attribute row 3
NTG=list(gfx.rle2(bytes(ntg.flatten().tolist())+bytes(at)))
BGP=os.environ.get('BGP','2D,0C,00,31/08,07,17,28/0B,08,09,29/2D,07,06,16/07,08,07,27/06,07,2D,10/04,0C,05,15/05,04,05,35/01,10,11,31/00,2D,10,30').split('/')
PALG=[]
for g in BGP: CE,FL,WD,WL=(int(v,16) for v in g.split(',')); PALG+=[0x0F,CE,WD,WL, 0x0F,FL,WD,WL, 0x0F,0x00,0x10,0x30, 0x0F,0x0F,0x0F,0x0F]+sum(([0x0F]+p for p in fd.SPAL),[])
STG=sum(([2*i_,0x80|min(i_,len(SLB)-1),2*i_+1] for i_ in range(5)),[])      # the order of the parts: number of a first-person level, $80+ a side-scrolling location
MSBANK=131+len(LV)               # $80 marks ROM for MMC5
OSTN=[f's0{i}_{k}' for i in range(1,6) for k in('shooter','2d')]+['b1_boss','c1_horror','c2_grief','c3_rage','m1_title','m2_death','m3_victory']; SONGID={n:i for i,n in enumerate(OSTN)}
SNDBANK=MSBANK+len(blobs)+len(VO); SIDEBK=SNDBANK+1+5; SIDEDAT=SIDEBK+1; SCBK=SIDEDAT+len(SLB)
schr,scban,SCN,KEYS,SEQ,SQ=saga.build(832,SCBK,SONGID,TITLE)
SGL=[SONGID[n] for n in saga.PARTSONG]; SQL=sum(([SQ['none' if i_==1 else f'after{i_-1}'],SQ[f'gate{i_}'],SQ[f'boss{i_}']] for i_ in range(1,6)),[]); BOSSK=[0,0,0,1,0,2,0,5,0,6]
env.update(WHERE=where,MSBANK=MSBANK,CH=gfx.CH,PALG=PALG,NTG=NTG,LVB=LVB,LVA=LVA,SCN=SCN,SEQ=SEQ,STG=STG,SQL=SQL,SGL=SGL,BOSSK=BOSSK,VLEN=VLEN,SPALT=sum(([0x0F]+p for p in fd.SPAL),[]))
DP=build_ost.ost.blob; DP+=b'\x55'*(-len(DP)%64)          # the soundtrack's samples, then the shotgun; a dying monster borrows the tom
ri,blk,dt=music.samples(fd.W)[0]; blk-=4; dt=dt[:-64]; DS=[[ri,len(DP)//64,blk],[10,18,31]]; DP+=dt
_,OT,_,_=build_ost.build(); SGB=[SNDBANK+1+OT[n][0] for n in OSTN]+[SNDBANK+1]; SGN=[OT[n][1] for n in OSTN]+[128]
env.update(FX=music.FX,DPCM=DP,SGB=SGB,SGN=SGN)
a=asm.Asm(env); a.sym.update(T_CEIL=nm['CEIL'],T_FILL=nm['FILL'],T_SEAM=nm['SEAM'],T_DOOR=nm['DOOR'],T_EXIT=nm['EXIT'],T_LOCK=nm['LOCK'],PACE=PACE,PACE2=int(os.environ.get('PACE2',4)),SPRBANK=SPRB,SPECK=fd.SPECK[0],DLY=int(os.environ.get('DLY',3)),VOBANK=MSBANK+len(blobs),SNDBANK=SNDBANK,SGSIL=len(OSTN),SGBOSS=SONGID['b1_boss'],NLEVEL=len(STG),SIDEBK=SIDEBK,SIDEDAT=SIDEDAT,SDLY=int(os.environ.get('SDLY',3)),SC_TITLE=KEYS.index('title'),SC_DEAD=KEYS.index('dead'),SQ_INTRO=SQ['intro'],SQ_END=SQ['end'])
a.src(open('src/noom.s',encoding='utf8').read())
UNITS=[('bankb',0xA000),('snd',0x8000),('side',0x8000)]               # code that lives in other banks but shares every symbol with the fixed bank
def unit(f,base):
    b=asm.Asm(env); b.ns=dict(env); b.ns['DS']=DS; b.sym=dict(a.sym); b.zp,b.ram,b.wram=a.zp,a.ram,a.wram; b.src(open(f'src/{f}.s',encoding='utf8').read()); a.sym.update({k:v for k,v in b.sym.items() if k not in a.sym}); a.zp,a.ram,a.wram=b.zp,b.ram,b.wram; return b
U=[(unit(f,b),b) for f,b in UNITS]; b=None
try:
    code=a.run(0x8000,0x10000); BIN=[]
    for d_ in DS: d_[1]=d_[1]
    base=(a.sym['DPCM']-0xC000)//64
    for u,o in U:
        u.sym.update(a.sym); own=[it[1] for it in u.items if it[0]=='lab']
        for k in own: u.sym.pop(k,None)
        BIN.append(u.run(o,o+0x2000)); b=u
    b0,snd,sidec=BIN
finally: print('bank0 end',[hex(u.sym.get(k,0)) for (u,_),k in zip(U,('bankbend','sndend','sideend'))],hex(a.sym.get('dpcmend',0)),'zp',hex(a.zp),'ram',hex(a.ram),'wram',hex(a.wram),'code end',hex(a.sym.get('codeend',0)),'bank2 end',hex(a.sym.get('bank2end',0)))
assert a.sym['bank2end']<=0xA000
assert a.zp<=256 and a.ram<=0x700 and a.wram<=0x7A00
MB,_,_,_=build_ost.build(zp=a.sym['muz'],ram=a.sym['mur'],fxp=a.sym['fxp'],dfx=a.sym['dfx'],dpcm=a.sym['DPCM']); assert len(MB)==5
c=code # $A000,$C000,$E000 -> 8K banks 1,6,7
mid=[*banks[1:],*[bytes(b).ljust(8192,b'\xff') for b in blobs],*VO,bytes(snd),*[bytes(m).ljust(8192,b'\xff') for m in MB]]; assert 131+len(mid)==a.sym['SIDEBK'],(len(mid),a.sym['SIDEBK']); mid+=[bytes(sidec),*SLB,*scban]; assert len(mid)<=59; print('PRG banks used',len(mid)+5,'of 64'); mid+=[b'\xff'*8192]*(59-len(mid))
# PRG: 0 screens, 1 tables ($A000), 2 gameplay ($8000), 3.. levels / sprite lists / speech, last 16K fixed
prg=b''.join([bytes(b0).ljust(8192,b'\xff'),bytes(c[8192:16384]),bytes(c[:8192]),*mid,bytes(c[16384:])]); assert len(prg)==524288,len(prg)
chr_=b''.join(bg)+gfx.hudbank()+tchr+b''.join(spr); assert len(chr_)<=262144; chr_=chr_.ljust(262144,b'\0')+sidechr; assert len(chr_)<=832*1024; chr_=chr_.ljust(832*1024,b'\0')+schr; print('CHR banks',len(chr_)/1024); assert len(chr_)<=1<<20; chr_=chr_.ljust(1<<20,b'\0')
hd=bytes([0x4E,0x45,0x53,0x1A,32,128,0x51,0x08,0x00,0x00,0x07,0x00,0x00,0x00,0x00,0x00])   # NES 2.0, MMC5, 8K of cartridge RAM
open(OUT,'wb').write(hd+prg+chr_); print('ROM',OUT,16+len(prg)+len(chr_))
open(OUT+'.sym','w').write('\n'.join(f'{k} {v}' for k,v in {**U[0][0].sym,**U[1][0].sym,**a.sym}.items() if isinstance(v,int))); open(OUT+'.side.sym','w').write('\n'.join(f'{k} {v}' for k,v in U[2][0].sym.items() if isinstance(v,int)))
