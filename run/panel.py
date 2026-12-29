"""panel.py NAME AVI OUT [START SECONDS] : picture of the run with timer, splits and controls beside it -> lossless-ish mp4 for the final squeeze"""
import sys,subprocess as sp,numpy as np
sys.path.insert(0,'../tools'); import font
FPS=60.098811; N,AVI,OUT=sys.argv[1:4]; I=np.frombuffer(open(N+'.info','rb').read(),np.uint8).reshape(-1,12); n=len(I); off=2
S0=int(float(sys.argv[4])*FPS) if len(sys.argv)>4 else 0; CNT=int(float(sys.argv[5])*FPS) if len(sys.argv)>5 else 10**9
LOC=['ОСТРОГ','ПЕЧИ','КАРЬЕР','ГЛОТКА','ДОМ']; W,H=480,270; GX,GY=212,15; X0=8
RED,WHT,YEL,GRY,DRK,BG=[np.array(c,np.uint8) for c in((216,40,40),(236,238,236),(248,188,60),(120,124,132),(46,48,58),(9,9,14))]
G={c:font.glyph(c)>0 for c in font.FULL}
def gl(c): return font.glyph(c)>0
def text(a,x,y,s,col,k=1):
    for c in s:
        if c!=' ': m=gl(c); m=np.kron(m,np.ones((k,k),bool)) if k>1 else m; a[y:y+8*k,x:x+8*k][m]=col
        x+=8*k
def fmt(f): t=f/FPS; return f'{int(t//60)}:{t%60:04.1f}'
play=I[:,1]>0; part=I[:,0].astype(int); st,en={},{}
for p in range(15):
    w=np.nonzero(play&(part==p))[0]
    if len(w): st[p]=w[0]; en[p]=w[-1]
first=st[0]; last=en[max(en)]; done=max(en)==14
kc=I[:,4].astype(int); base=np.zeros(n,int); tot=0; prev=0
for i in range(n):
    if kc[i]<prev: tot+=prev
    prev=kc[i]; base[i]=tot+kc[i]
def static(cur,f):
    a=np.empty((H,W,3),np.uint8); a[:]=BG; a[GY-2:GY+242,GX-2:GX+258]=DRK; text(a,X0,12,'ДЕНИС',RED,3); text(a,X0,40,'СПИДРАН. ВСЕ ТАЙНИКИ',WHT)
    for l in range(5):
        y=58+l*23; on=cur//3==l; text(a,X0,y,f'{l+1} {LOC[l]}',YEL if on else (WHT if cur>=l*3+3 else GRY)); a[y+20:y+21,X0:X0+192]=DRK
        for k in range(3):
            p=l*3+k; x=X0+16+k*60
            if p in en and p<cur or(p==cur and p in en and f>en[p]): text(a,x,y+10,fmt(en[p]-st[p]+1),WHT)
            elif p==cur and p in st and f>=st[p]: a[y+10:y+18,x:x+4]=YEL
            else: a[y+14:y+15,x:x+24]=DRK
    text(a,X0,256,'ИГРАЕТ ПРОГРАММА. MESENCE'.replace('MESENCE','ТАС'),GRY); return a
def key(a,x,y,w,h,on,c=None): a[y:y+h,x:x+w]=(c if c is not None else YEL) if on else DRK
out=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss',str((S0+off)/FPS),'-i',AVI,'-map','0:v','-map','1:a','-ac','1','-c:v','libx264rgb','-preset','ultrafast','-qp','0','-threads','6','-c:a','pcm_s16le','-shortest',OUT],stdin=sp.PIPE)
src=sp.Popen(['ffmpeg','-v','error','-ss',str((S0+off)/FPS),'-i',AVI,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE); cache=None; key_=None; mxs=0.; i=S0
while i<S0+CNT:
    b=src.stdout.read(256*240*3)
    if len(b)<256*240*3: break
    f=min(i,n-1); r=I[f]; cur=int(r[0]) if f>=first else 0; k=(cur,f>=st.get(cur,1e9),f>en.get(cur,1e9))
    if k!=key_: cache=static(cur,f); key_=k
    a=cache.copy(); a[GY:GY+240,GX:GX+256]=np.frombuffer(b,np.uint8).reshape(240,256,3); t=0 if f<first else min(i,last)-first; end=i>=last
    text(a,X0,177,fmt(t),YEL if end and done else WHT,3); text(a,X0,206,f'ТАЙНИКИ {r[5]} ИЗ 10',WHT); text(a,X0+144,206,f'УБ {base[f]}',RED)
    pad,mx,mb=(int(r[6]),int(np.int8(r[7])),int(r[8])) if i<n else (0,0,0); y=222
    key(a,X0+10,y,8,8,pad&8); key(a,X0+10,y+18,8,8,pad&4); key(a,X0,y+9,8,8,pad&2); key(a,X0+20,y+9,8,8,pad&1); key(a,X0+44,y+9,10,10,pad&0x40,RED); key(a,X0+58,y+9,10,10,pad&0x80,WHT)
    mxs=mxs*.7+mx*.3; key(a,X0+86,y,9,10,mb&0x40,RED); key(a,X0+96,y,9,10,mb&0x80,WHT); key(a,X0+86,y+11,19,14,0); a[y+13:y+15,X0+120:X0+192]=DRK; c=int(X0+155+np.clip(mxs*2,-33,33)); a[y+9:y+19,c:c+3]=WHT if abs(mxs)>.6 else GRY
    out.stdin.write(a.tobytes()); i+=1
out.stdin.close(); out.wait(); src.kill(); print('frames',i-S0,'splits',{p:round((en[p]-st[p]+1)/FPS,1) for p in en},'total',round((last-first)/FPS,1))
