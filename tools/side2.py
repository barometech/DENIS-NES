"""Locations 2-5 of the side-scrolling parts: their creatures, blocks, distances and rooms. Used by side.py."""
import numpy as np, math
import side_art as A
cap=A.cap; canvas=A.canvas; down=A.down; end=A.end; sn=math.sin; cs=math.cos; TAU=2*math.pi
AN2=['jet','jetT','jetB','jetBT','blinkA','blinkB','beltR','beltL']      # 16 pictures each, 8 frames a picture; A works in pictures 0-8, B half a turn later
# ---------------------------------------------------------------- creatures: same habits as in the first location, other bodies
def _legs(cv,xs,t,y0,r,sh=.46):
    for k,x in enumerate(xs):
        for f in(1,0): q=sn(TAU*(t/4+k*.27+f*.5)); fx,fy=x+q*r,22-max(0,cs(TAU*(t/4+k*.27+f*.5)))*3; cap(cv,x,y0,x+(-2.4 if x<16 else 2.4),y0+3.4,1.6,1.2,.2 if f else sh); cap(cv,x+(-2.4 if x<16 else 2.4),y0+3.4,fx,fy,1.2,.7,.18 if f else sh-.04)
def stoker(t):
    """a burnt man on all fours, the fire still going in his back"""
    w,h=32,24; cv=canvas(w,h); _legs(cv,(10,24),t,13,4.4); b=(t%2)*.7
    cap(cv,10,11+b,24,12-b,4.2,4.8,.34)
    for k in range(5): x=12+k*3; cap(cv,x,8+b,x+1.4+sn(t*2+k)*1.4,3+abs(sn(t*1.7+k*2))*3,1.8,.4,1.4,9)
    cap(cv,6,12+b,8,12+b,3.6,3.4,.5); cap(cv,3.6,14+b,6.4,14.6+b,1.6,1.2,.02); cap(cv,4.4,11+b,5,11+b,.9,.9,1.5,9); return down(cv,w,h)
def borer(t):
    """a beetle of the quarry with a drill for a face"""
    w,h=32,24; cv=canvas(w,h); _legs(cv,(12,18,25),t,15,2.6)
    cap(cv,15,13,23,13,7.4,7.0,.44); cap(cv,17,6.4,18,20,.7,.7,.02); cap(cv,24,7.4,25,19,.6,.6,.04); cap(cv,14,9,21,8,1.6,1.4,.95)
    cap(cv,10,14.5,1.5,15.5,4,.5,.62)
    for k in range(3): x=9-k*2.6-(t%2)*1.2; cap(cv,x,11.6+k*.9,x-1.4,18.4-k*.9,.55,.55,.03)
    cap(cv,11.5,10.4,12,10.4,1,1,1.5,9); return down(cv,w,h)
def hand(t):
    """a hand that walks on its fingers and looks out of its own back"""
    w,h=32,24; cv=canvas(w,h)
    for k,x in enumerate((7,12,18,24)):
        q=sn(TAU*(t/4+k*.31)); u=max(0,cs(TAU*(t/4+k*.31)))*2.6; kx,ky=x-3+q*1.5,8.6-(k%2); cap(cv,14+k*1.4,12,kx,ky,2.2,1.7,.5+.05*k); cap(cv,kx,ky,x-5+q*3.2,21.6-u,1.7,.9,.42+.05*k); cap(cv,x-5+q*3.2,21-u,x-5.6+q*3.2,22-u,.8,.4,1.0)
    cap(cv,15,13,22,13,4.8,4.6,.5); cap(cv,24,13,30,10+sn(t*1.57)*2,3,1.6,.36); cap(cv,18,11,19,11,3.2,3.2,1.5,9); cap(cv,17+(t%2),11,17.4+(t%2),11,1.4,1.4,.02); return down(cv,w,h)
def kid(t):
    """one of the twenty-three from the table: long arms, no face"""
    w,h=32,24; cv=canvas(w,h); q=TAU*t/4
    for f in(1,0): s=.24 if f else .56; a=q+f*math.pi; kx,ky=22+cs(a)*1.5,17; cap(cv,23,12,kx,ky,2.0,1.5,s); cap(cv,kx,ky,24+sn(a)*4,22-max(0,cs(a))*3,1.4,.9,s); ex,ey=9+cs(a)*1.5,15; cap(cv,12,9.6,ex,ey,1.8,1.3,s); cap(cv,ex,ey,5+sn(a+1)*4.6,22-max(0,cs(a+1))*3.4,1.3,.8,s)
    cap(cv,12,9.4,23,11.6,3.3,3.0,.5); cap(cv,7.6,7.2+(t%2)*.8,8.4,7.6+(t%2)*.8,4.6,4.2,.78); cap(cv,5.4,8.4+(t%2)*.8,6,10+(t%2)*.8,1.0,.8,.3); return down(cv,w,h)
def lamp(t):
    """a furnace lantern on a torn chain"""
    w,h=24,24; cv=canvas(w,h); s=sn(TAU*t/4); [cap(cv,12+s*k*.5,1.5+k*2,12.2+s*k*.5,2+k*2,.9,.9,.7-.1*k) for k in range(3)]
    cap(cv,8,8,16,8,2,2,.6); cap(cv,8,18.5,16,18.5,2.2,2.2,.42); cap(cv,12,13,12.1,13.4,4.6,4.6,.2); cap(cv,12,14.6,12+s,10.6,2.8,1,1.5,9)
    for x in(7.4,16.6): cap(cv,x,8,x,18,.9,.9,.5)
    for k in(-1,1): cap(cv,12+k*6,12,12+k*(9.6+s*.8),16+s*k*1.6,1.1,.5,.7)
    return down(cv,w,h)
def moth(t):
    """a white miner's moth"""
    w,h=24,24; cv=canvas(w,h); a=(-1,.1,1,.1)[t]
    for k in(-1,1): cap(cv,12+k*2,11,12+k*9,8-a*5,3.4,2.0,.62); cap(cv,12+k*2,14,12+k*7,16-a*3,2.6,1.4,.42); cap(cv,12+k*7.4,8.6-a*4,12+k*7.6,8.6-a*4,1.0,1.0,.02)
    cap(cv,12,8,12,18,2.4,1.3,.4); cap(cv,10.6,7,10.8,7,1,1,1.5,9); cap(cv,13.4,7,13.6,7,1,1,1.5,9); return down(cv,w,h)
def orb(t):
    """an eye torn out with everything behind it"""
    w,h=24,24; cv=canvas(w,h)
    for k in range(4): x=9+k*2.2; cap(cv,x,14,x+3+sn(t*1.57+k)*1.6,22.5-k*.7,1.5,.5,.34+.05*k)
    cap(cv,11,9.5,11.6,9.8,7.2,7.0,.66); cap(cv,7.4,9.6,8,9.8,3.4,3.4,.3); cap(cv,6.6,9.6,6.8,9.8,1.7,1.7,.01); cap(cv,6,8.4,6.2,8.4,.7,.7,1.5,9); cap(cv,14,5,17,9,.5,.4,.1); cap(cv,13,13,17,12,.5,.4,.1); return down(cv,w,h)
def pike(t):
    """a fish from under the ice, mostly jaw"""
    w,h=24,24; cv=canvas(w,h); s=sn(TAU*t/4)*2; o=1+(t%2)*1.6
    cap(cv,9,12,18,12+s*.4,4.4,2.2,.46); cap(cv,18,12+s*.4,22,9+s,1.6,.8,.5); cap(cv,18,12+s*.4,22,15+s,1.6,.8,.36); cap(cv,11,7.6,16,5.4,1.2,.5,.6); cap(cv,1.6,10.6-o*.5,8,10-o*.3,1.0,2.4,.6); cap(cv,2.4,14+o*.6,8,14,.9,2.0,.4)
    for k in range(3): cap(cv,2.8+k*2,11.6-o*.4,2.8+k*2,13-o*.3,.5,.3,1.5,9)
    cap(cv,8.6,9.6,8.8,9.6,1.1,1.1,1.5,9); return down(cv,w,h)
BODY={1:(stoker,lamp),2:(borer,moth),3:(hand,orb),4:(kid,pike)}
OPAL={0:[1,1,1,3,1],1:[2,1,2,3,1],2:[3,1,3,3,1],3:[1,1,1,1,1],4:[3,1,3,3,1]}       # sprite palettes of the five creatures
# ---------------------------------------------------------------- blocks
def art(style,S,V):
    """changes the common set for styles 3..10"""
    d=A.dith; n=A.noise(50+style); n2=A.noise(70+style); Y,X=np.mgrid[0:16,0:16]; f=lambda g:np.stack([g(k) for k in range(16)]); W=TAU/16
    def top(a,edge=1.,dark=.05): a=a.copy(); a[0]=edge; a[1]=edge*.9; a[2]=dark; return a
    def haz(a): a=a.copy(); a[3:6]=np.where((X[3:6]+Y[3:6])%8<4,1,.05); return a
    if style in(3,4):                                  # furnaces: riveted boiler plate / firebrick with hot joints
        q=.44+.2*(n[:16,:16]-.5); q[:,0]=.8; q[:,15]=.04; q[0]=.7; q[15]=.02; q[2:14:4,3]=1; q[3:15:4,3]=.02; q[2:14:4,12]=1; q[3:15:4,12]=.02; q[(abs(X-2*Y+8)<1.1)&(n[:16,:16]>.5)]=.05
        b=.42+.3*(n2[:16,:16]-.5); b[[0,4,8,12]]=.98; b[1:4,7]=.98; b[5:8,[2,12]]=.98; b[9:12,6]=.98; b[13:16,[1,11]]=.98
        S['wall'],S['wall2']=(d(q),d(b)) if style==3 else (d(b),d(q)); t=top(q if style==3 else b); S['floor']=d(t); S['hazard']=d(haz(t))
        g=np.full((16,16),.03); g[:,1:15:4]=.5; g[:,2:16:4]=.2; g[[0,8]]=.75; S['grate']=d(g); S['flesh']=d(b); S['ftop']=d(top(b))
    elif style in(5,6):                                # rock in slabs, timber
        r=np.random.RandomState(style); px,py=r.rand(7)*16,r.rand(7)*16; D=[np.hypot((X-px[k]+8)%16-8,((Y-py[k]+8)%16-8)*1.6) for k in range(7)]; D=np.sort(D,0); q=.55+.35*(n[:16,:16]-.5)-.035*D[0]; q[(D[1]-D[0])<1.1]=.03; q[(D[1]-D[0]>1.1)&(D[1]-D[0]<2)&(Y<8)]+=.25
        S['wall']=d(q); s=.5+.5*(n2[:16,:16]-.5)+.16*np.sin(Y*W*3+3*n2[:16,:16]); S['wall2']=d(s); t=top(q,.95); t[3]=np.where(n[16,:16]>.5,.7,.1); S['floor']=d(t); S['hazard']=d(haz(t)); S['flesh']=d(s); S['ftop']=d(top(s))
        p=np.zeros((16,16)); p[:,3:13]=.5+.3*np.sin(X[:,3:13]*2.2+n[:16,3:13]*4); p[:,3]=.95; p[:,12]=.05; S['beam']=d(p); p=np.zeros((16,16)); p[0:5]=.55+.3*np.sin(Y[0:5]*2.4+n[:5,:16]*4); p[0]=1; p[5]=.05; S['ledge']=d(p)
    elif style in(7,8):                                # gullet / ribs
        q=.5+.42*np.sin((X+Y)*W+4*n[:16,:16])*np.cos((X-Y)*W); q[(n2[:16,:16]>.78)]=1; S['wall']=S['flesh']=d(q)
        if style==8: q=.3+.55*n[16:32,:16]; q[(X%8<2)]*=.3; S['flesh']=d(q)
        t=top(q,1.); t[2]=.75; t[3]=np.where(X[3]%5<2,.1,.6); S['ftop']=S['floor']=d(t); S['wall2']=d(.12+.4*n[:16,:16])
        p=np.zeros((16,16)); c=5+2*np.sin(X*TAU/16); p=np.where(abs(Y-c)<4,.95-abs(Y-c+1.5)*.16,0); S['ledge']=d(p); q=np.zeros((16,16)); m=abs(X-8)<4.5-abs(Y-8)*.18; q[m]=.9-abs(X[m]-6.5)*.13; S['rib']=d(q)
    else:                                              # ice; snow over black boards
        q=.62+.3*(n[:16,:16]-.5)+.14*np.sin((X-Y)*W*2); q[abs(X-Y*.6-2-2*np.sin(Y))<.9]=1; q[abs(X+Y*.8-20)<.8]=1; q[:,15]=.3; q[15]=.25
        b=.30+.2*np.sin(Y*W*4)+.2*(n2[:16,:16]-.5); b[Y%4==3]=.02
        if style==9: S['wall']=d(q); S['wall2']=d(q*.6); t=top(q,1.,.5); S['floor']=S['hazard']=d(t); S['flesh']=d(q*.7); S['ftop']=d(top(q*.7))
        else:
            S['wall']=d(b); S['wall2']=d(b); t=b.copy(); e=3+np.round(1.6*np.sin(X[0]*W*2)+n[5,:16]*2).astype(int)
            for x in range(16): t[:e[x],x]=1.1; t[e[x],x]=.55
            S['floor']=S['hazard']=d(t); S['flesh']=d(q); S['ftop']=d(top(q,1.,.8)); z=np.zeros((16,16)); m=(X>3)&(X<12); z[m]=.95; z[m&(n[:16,:16]>.62)]=.02; z[(Y%6==1)&(X>5)&(X<9)]=0; z[:,11]=.4; S['beam']=d(z); z=b*0+.25; z[2:14,2:14]=1.; z[2:14,7:9]=.02; z[7:9,2:14]=.02; S['window']=d(z)
        c=q.copy(); c[abs(X-8-3*np.sin(Y*1.3))<1]=0; c[abs(Y-9-2*np.sin(X))<.9]=0; c[0]=1; S['crack']=d(c); p=np.zeros((16,16))
        for x0,l_ in((3,14),(8,10),(13,15)): m=(abs(X-x0)<(l_-Y)*.22)&(Y<l_); p[m]=1.-abs(X[m]-x0+1)*.2
        S['tooth']=d(p)
    if style in(5,6): c=S['wall'].copy(); c[(abs(X-7-3*np.sin(Y*1.1))<1.1)]=0; c[(abs(Y-6-2*np.sin(X*1.2))<1)]=0; S['crack']=c
    z=np.zeros((16,16)); z[(n[40:56,40:56]>.7)&(Y>9)]=.45; S['rubble']=np.minimum(d(z),1)
    dr=[3,5,2,1,6,7,4,2,2,5,8,4,1,3,6,2]
    def bloody(a):
        o=np.where(a==2,1,a)
        for x in range(16): o[0:dr[x],x]=2; o[dr[x]-1,x]=2 if dr[x]>2 else 3
        o[0,[2,3,9,10]]=3; return o
    S['floorB']=bloody(S['floor']); S['hazardB']=bloody(S['hazard']); S['fleshB']=bloody(S['ftop']); S['ledgeB']=np.where((Y<7)&(Y<np.array(dr)[None]+2)&(S['ledge']>0),2,S['ledge'])
    # lively ones, 16 pictures
    old={k:V[k] for k in V}
    for k in old: V[k]=np.concatenate([old[k]]*4)
    if style in(3,4,6):                                # fire: it licks upwards; under the lift: the teeth of the drill
        def fire(k):
            m=A.noise(9); a=m[(Y*2+k*8)%64,(X*4)%64]*1.25-.1+(Y/15)*.45; e=2+np.round(1.7*np.sin(X[0]*W*2+k*TAU/4)+1.2*np.sin(X[0]*W*3-k*TAU/4)).astype(int)
            for x in range(16): a[:max(0,e[x]),x]=0
            return d(a)
        def drill(k):
            u=(X+k*4)%8; a=np.where(u*1.0+0<Y*.5+1,.9-u*.16,0); a[Y>13]=.4; return d(a)
        V['acid']=f(drill if style==6 else fire); V['acidb']=f(lambda k:d(np.clip(.45+.5*A.noise(9)[(Y*2+32+k*8)%64,(X*4)%64],0,1)))
    if style in(9,10): V['acid']=f(lambda k:d(np.where(Y<2+np.round(np.sin(X*W+k*TAU/4)),0,np.where(Y<4,1,.2+.25*np.sin(X*W*2+Y+k*TAU/4))))); V['acidb']=f(lambda k:d(.14+.2*np.sin(X*W+Y*W*2+k*TAU/4)))
    def flame(k,up,o):
        p=(k-o)%16; a=np.zeros((16,16)); r=np.random.RandomState(k+up*31)
        if not up: a[13:16,2:14]=.6; a[13,3:13]=1; a[15]=.05
        if p<=8 or(p in(14,15) and not up):
            g=1 if p<=8 else .35; w=6.4 if not up else 5.2; c=7.5+1.3*np.sin(Y*.8+k*1.9+up*2); lim=0 if g==1 and not up else (0 if up else 8)
            m=(abs(X-c)<w*(.55+.45*(Y/15 if up else 1)))&(Y>=lim)&(Y<(13 if not up else 16)); a[m]=np.clip(1.15-abs(X-c)[m]/w*.75,.35,1.1)
            if up: a[(Y<4)&(abs(X-c)>Y*1.2+.6)]=0
        elif not up: a[11:13,6:10]=.6 if p%2 else 0
        return d(a)
    V['jet']=f(lambda k:flame(k,0,0)); V['jetT']=f(lambda k:flame(k,1,0)); V['jetB']=f(lambda k:flame(k,0,8)); V['jetBT']=f(lambda k:flame(k,1,8))
    def blink(k,o):
        p=(k-o)%16; z=np.zeros((16,16),int); fr=((X%4<2)&((Y==0)|(Y==9)))|((Y%4<2)&(Y<10)&((X==0)|(X==15))); z[fr]=1
        if p<=8 and not(p==8): z=S['floor'].copy(); z[10:]=np.where(X[10:]%8==3,1,0); z[9]=1; z[0]=3
        if p in(7,): z[(X+Y)%2==0]=0; z[0]=3
        if p==8: z[(X+Y)%2==0]=1; z[0]=np.where(X[0]%2,3,0)
        if p==15: z[fr]=2
        return z
    V['blinkA']=f(lambda k:blink(k,0)); V['blinkB']=f(lambda k:blink(k,8))
    def belt(k,s):
        a=np.zeros((16,16)); u=(X-s*k*4)%16; a[0]=1; a[1:4]=np.where(((u[1:4]+s*abs(Y[1:4]-2))%8)<3,1,.35); a[4]=.05; a[5:12]=.3; c=np.hypot((X%8)-3.5,Y-8); a[c<3.4]=.7; a[(c<3.4)&(np.cos(np.arctan2(Y-8,(X%8)-3.5)*2-s*k*TAU/4)>.3)]=.12; a[12]=.6; a[13:]=.12; return d(a)
    V['beltR']=f(lambda k:belt(k,1)); V['beltL']=f(lambda k:belt(k,-1)); return S,V
def far(style,p):
    Y,X=np.mgrid[0:64,0:64]; n=A.noise(90+style); n2=A.noise(110+style); w=TAU/64; l=np.zeros((64,64)); mx=2
    if style==3:                                       # cog wheels and a gantry
        for cx,cy,R,T in((18,22,17,12),(48,46,13,9)): r=np.hypot(X-cx,Y-cy); a=np.arctan2(Y-cy,X-cx); m=(r<R+1.8*np.sign(np.sin(a*T)))&(r>R*.45); l[m]=.36; l[(r<R*.45)&(r>R*.3)]=.6; l[m&(np.cos(a*5)>.55)&(r<R*.85)&(r>R*.5)]=.03
        l[56:59]=.5; l[59:62]=np.where((X[59:62]+Y[59:62])%6<2,.35,0)
    elif style==4:                                     # rows of furnace mouths, glowing
        for cx,cy in((16,20),(48,52)):
            r=np.hypot(X-cx,(Y-cy)*1.1); m=(r<14)&(Y<cy+9); l[m]=.42; m=(r<10)&(Y<cy+7); l[m]=np.clip(.35+(Y[m]-cy+8)*.045+.5*(n[m]-.5),.1,.99); l[m&(X%5==0)]=0
        l[(l==0)&((Y%16==0)|((X+(Y//16%2)*8)%16==0))]=.16; mx=3
    elif style==5:                                     # a gallery with timber frames and a lamp
        l=.12+.22*(n-.35); l[(abs(X-10)<3)|(abs(X-54)<3)]=.5; l[(Y>6)&(Y<12)]=.46; m=(abs(X-32)<20-abs(Y-36)*.0)&(Y>12); l[m]*=.35; m=(abs(X-32-(Y-12)*.0)<9)&(Y>22); l[m]=0; r=np.hypot(X-32,Y-18); l[r<7]=np.maximum(l[r<7],.6-r[r<7]*.06); l[r<2.4]=.99; mx=3
    elif style==6:                                     # rock flying up past the cage
        l=.14+.5*np.clip(A.noise(77)[(Y//2)%64,X]-.45,0,1)*1.6; l=np.tile(l[:32].repeat(2,0)[:64],(1,1)); l[(X%16==3)]=.45; l[(Y%32<3)]=np.maximum(l[(Y%32<3)],.55); r=np.hypot((X-40),(Y-20)*.5); l[r<3]=.99; mx=3; g=np.minimum(A.dith(np.clip(l,0,.99)),mx); return np.roll(g,-p,0)
    elif style==7:                                     # rings of the gullet
        a=np.hypot(X-32,(Y-32)); l=.16+.36*np.cos(a*TAU/16+n*2.5); l[a<7]=0; l=np.clip(l,0,.6)
    elif style==8:                                     # spine and ribs
        l=np.where(abs(Y-18-14*np.sin(X*w*2)**2)<2.6,.5,0.); l=np.maximum(l,np.where((abs((X%16)-8-4*np.sin(Y*w))<1.7),.45-.004*Y,0)); m=(Y%16<11)&(abs(X-32-3*np.sin(Y*w))<5); l[m]=.6; l=l+.1*(n-.5)*(l>0)
    elif style==9:                                     # shafts of light from the holes, bubbles
        u=(X+Y*.5)%32; l=np.where(u<9,.34-.03*abs(u-4)-.002*Y,0.)+.1*(n-.5)
        for x,y,r_ in((14,50,2.6),(40,20,2),(44,30,1.4),(22,12,1.6),(56,56,2.2)): r=np.hypot(X-x,Y-y); l[(r<r_+.6)&(r>r_-.7)]=.62
    else:                                              # night, birches, the house with one window lit
        l[(n>.72)&(Y<20)]=.12; r=np.random.RandomState(4)
        for x in(4,13,57): l[:,x:x+3]=.5; l[(X>=x)&(X<x+3)&(n2>.62)]=0
        for x,wd,v in((24,2,.36),(33,4,.42),(43,2,.32),(49,3,.4)): m=(X>=x)&(X<x+wd); l[m]=v; l[m&(n2>.66)]=0
        for x,y,q in((8,40,1),(36,22,-1),(50,50,1),(26,8,-1)): m=(abs((Y-y)+q*(X-x)*.8)<1)&((X-x)*q>0)&((X-x)*q<9); l[m]=.34
        for x,y in((20,6),(30,30),(40,14),(47,44),(10,20)): l[y,x]=.99
        mx=3
    g=np.minimum(A.dith(np.clip(l,0,.99)),mx); return np.roll(g,p,1)
# ---------------------------------------------------------------- rooms
CR,BL,DR,WA,BR,MED,SH,SG=range(1,9)
def jet(r,x,up=2,b=0,y=9):
    r.g[y][x]='jetB' if b else 'jet'
    for k in range(up): r.g[y-1-k][x]='jetBT' if b else 'jetT'
def tick(r,xs,y0,y1,n):
    for x in xs:
        for y in range(y0,y1+1):
            if r.g[y][x] is None: r.g[y][x]=n
def ovens(Room):
    a=Room(6,style=3,pal=[0x0F,0x07,0x17,0x37,0x0F,0x08,0x18,0x28,0x0F,0x16,0x27,0x38,0x0F,0x07,0x16,0x37])            # belts over the fire
    a.box(0,10,95,12,'wall').box(0,0,95,0,'wall2').box(0,1,1,9,'wall2').box(12,10,24,10,'beltL').box(25,10,29,10,'acid').box(25,11,29,12,'acidb').box(27,7,28,7,'ledge')
    jet(a,17); jet(a,22,b=1); a.box(34,10,46,10,'beltR').box(38,1,42,8,'wall2').box(40,1,40,8,'grate').box(47,10,53,10,'acid').box(47,11,53,12,'acidb').box(49,8,51,8,'blinkA').box(58,7,60,9,'wall')
    a.box(61,10,75,10,'acid').box(61,11,75,12,'acidb').box(62,7,68,7,'beltR').box(71,7,73,7,'beltL').box(76,8,77,9,'wall'); jet(a,81); jet(a,84,b=1); jet(a,87); a.box(94,1,95,6,'wall2').box(94,7,95,9,'exit').box(93,7,93,9,'frame').box(66,3,67,3,'hook')
    tick(a,(5,15,31,45,55,79,90),1,9,'pipe'); [a.g[y].__setitem__(x,'joint') for x,y in((5,4),(31,6),(55,4),(90,4))]; [a.g[1].__setitem__(x,'fan') for x in(10,33,70,85)]
    a.e_(CR,(14,9),(32,9),(45,9),(56,9),(79,9)).e_(DR,(20,3),(48,4),(65,3),(72,3),(86,3)).e_(BL,(59,6),(77,7)).e_(WA,(36,9),(90,9)).e_(MED,(43,9)).e_(SH,(28,5),(60,4),(91,9))
    b=Room(6,style=4,pal=[0x0F,0x06,0x16,0x27,0x0F,0x07,0x17,0x27,0x0F,0x16,0x27,0x38,0x0F,0x06,0x16,0x37])            # hatches and fire in the boiler wall
    b.box(0,10,95,12,'wall').box(0,0,95,0,'wall').box(0,1,1,9,'wall').box(8,10,20,10,'acid').box(8,11,20,12,'acidb').box(10,8,12,8,'blinkA').box(15,7,17,7,'blinkB').box(13,3,13,3,'hook').box(19,5,19,5,'hook')
    jet(b,24); jet(b,27,b=1); b.box(30,1,34,5,'wall').box(30,6,34,9,'crack').box(38,7,40,9,'wall').box(42,5,44,5,'ledge').box(46,3,49,9,'wall').box(47,3,48,9,'wall2').box(50,10,58,10,'acid').box(50,11,58,12,'acidb').box(52,7,54,7,'blinkB').box(56,8,57,8,'ledge')
    b.box(62,1,67,8,'wall2'); jet(b,70); jet(b,73,b=1); b.box(94,1,95,6,'wall').box(94,7,95,9,'exit').box(93,7,93,9,'frame'); tick(b,(5,36,60,78,91),1,9,'pipe'); [b.g[1].__setitem__(x,'fan') for x in(25,56,76,86)]
    b.e_(CR,(23,9),(36,9),(60,9),(68,9)).e_(DR,(12,3),(18,3),(43,3),(55,3)).e_(BL,(39,6),(48,2)).e_(WA,(28,9),(61,9)).e_(MED,(41,9),(76,9)).e_(SH,(37,9),(59,9),(77,9),(79,9)).e_(BR,(88,9)); return [a,b]
def quarry(Room):
    a=Room(6,style=5,pal=[0x0F,0x07,0x17,0x27,0x0F,0x08,0x18,0x38,0x0F,0x06,0x16,0x38,0x0F,0x07,0x16,0x37])            # the drill gallery: rotten floors
    a.box(0,10,95,12,'wall').box(0,0,95,0,'wall').box(0,1,1,9,'wall2').box(9,10,17,12,None).box(9,9,10,9,'crack').box(12,9,14,9,'crack').box(16,8,17,8,'crack').box(20,8,23,9,'wall').box(26,1,28,7,'wall2')
    a.box(32,10,46,12,None).box(32,9,34,9,'crack').box(36,8,38,8,'crack').box(43,8,45,8,'crack').box(49,6,52,9,'wall').box(49,1,52,2,'wall2').box(58,10,63,12,None).box(60,8,61,8,'blinkA').box(67,1,72,8,'wall2').box(76,7,77,9,'crack').box(76,1,77,6,'wall2')
    for x,y in((13,4),(41,3),(61,4)): a.g[y][x]='hook'
    a.box(82,9,83,9,'spike').box(86,8,88,9,'wall').box(94,1,95,6,'wall').box(94,7,95,9,'exit').box(93,7,93,9,'frame'); tick(a,(5,19,31,47,56,65,79,91),1,9,'beam')
    a.e_(CR,(8,9),(24,9),(48,9),(57,9),(74,9),(85,9)).e_(DR,(14,3),(35,3),(43,3),(62,3)).e_(BL,(22,7),(51,5),(87,7)).e_(WA,(65,9),(91,9)).e_(MED,(54,9)).e_(SH,(21,4),(50,3),(80,9))
    b=Room(1,style=6,pal=[0x0F,0x06,0x16,0x30,0x0F,0x07,0x17,0x27,0x0F,0x00,0x10,0x30,0x0F,0x06,0x16,0x37]); b.lift=1; b.start=(7,9)       # the falling cage: what comes, comes from above
    b.box(0,12,15,12,'acid').box(2,10,13,10,'floor').box(5,10,6,10,'hazard').box(9,10,10,10,'hazard').box(2,7,4,7,'blinkA').box(11,7,13,7,'blinkB').box(2,11,2,11,'cage').box(7,11,8,11,'cage').box(13,11,13,11,'cage').box(2,0,13,0,'grate'); tick(b,(4,11),1,9,'cable')
    b.order=[(4,1,DR),(11,1,CR),(4,1,CR),(12,2,DR),(3,2,DR),(12,6,SH),(12,1,WA),(3,1,CR),(11,2,DR),(3,6,MED),(3,1,WA),(12,1,CR),(4,2,DR),(3,6,SH),(12,6,SH),(7,1,BR)]; return [a,b]
def throat(Room):
    a=Room(6,wind=0x92,fric=0x0c,style=7,pal=[0x0F,0x0C,0x1C,0x3C,0x0F,0x0C,0x2C,0x3C,0x0F,0x05,0x15,0x35,0x0F,0x0C,0x15,0x3C])           # it breathes: forth and back
    a.box(0,10,95,12,'flesh').box(0,0,95,0,'flesh').box(0,1,1,9,'flesh').box(8,1,11,3,'flesh').box(12,10,19,10,'acid').box(12,11,19,12,'acidb').box(15,8,16,8,'ledge').box(24,8,27,9,'flesh').box(31,1,36,8,'flesh').box(40,9,41,9,'tooth')
    a.box(45,10,54,10,'acid').box(45,11,54,12,'acidb').box(47,8,48,8,'ledge').box(51,7,52,7,'blinkA').box(58,7,61,9,'flesh').box(58,1,61,2,'flesh').box(66,10,74,10,'acid').box(66,11,74,12,'acidb').box(69,8,70,8,'ledge').box(78,1,80,5,'flesh').box(84,8,86,9,'flesh').box(94,1,95,6,'flesh').box(94,7,95,9,'exit')
    for x,y in((18,4),(50,3),(72,4)): a.g[y][x]='hook'
    for x,y in((9,2),(25,9),(33,5),(35,3),(43,11),(59,9),(60,1),(63,11),(79,4),(85,9),(90,11)): a.g[y][x]='eye'
    tick(a,(4,22,38,57,64,76,89),1,9,'vein'); a.e_(CR,(10,9),(29,9),(42,9),(63,9),(77,9),(91,9)).e_(DR,(17,3),(46,3),(53,3),(71,3)).e_(BL,(26,7),(60,6),(85,7)).e_(WA,(39,9),(88,9)).e_(MED,(56,9)).e_(SH,(16,5),(61,5),(83,9))
    b=Room(6,style=8,fric=0x14,pal=[0x0F,0x0C,0x1C,0x3C,0x0F,0x04,0x15,0x35,0x0F,0x05,0x15,0x35,0x0F,0x0C,0x15,0x3C])            # up the ribs
    b.box(0,10,95,12,'flesh').box(0,0,95,0,'flesh').box(0,1,1,9,'flesh').box(6,8,9,8,'ledge').box(11,6,14,6,'ledge').box(16,4,20,9,'flesh').box(21,10,31,10,'acid').box(21,11,31,12,'acidb').box(22,6,24,6,'blinkA').box(27,7,29,7,'blinkB')
    b.box(34,7,36,9,'flesh').box(39,6,43,6,'ledge').box(44,5,47,9,'flesh').box(48,9,49,9,'tooth').box(52,1,55,6,'flesh').box(52,9,55,9,None).box(59,10,66,10,'acid').box(59,11,66,12,'acidb').box(61,7,62,7,'ledge').box(69,7,70,9,'crack').box(69,1,70,6,'flesh').box(94,1,95,6,'flesh').box(94,7,95,9,'exit')
    for x,y in((26,3),(50,4),(65,4)): b.g[y][x]='hook'
    for x,y in((18,7),(19,5),(35,8),(45,6),(46,7),(53,3),(54,5),(78,11),(84,11),(90,11)): b.g[y][x]='eye'
    tick(b,(4,33,43,57,73,82,91),1,9,'rib'); b.e_(CR,(9,9),(33,9),(57,9),(68,9)).e_(DR,(12,3),(25,3),(42,2),(63,3)).e_(BL,(19,3),(35,6),(46,3)).e_(WA,(38,9),(58,9)).e_(MED,(40,3),(76,9)).e_(SH,(43,9),(67,9),(74,9),(78,9)).e_(BR,(88,9)); return [a,b]
def home(Room):
    a=Room(6,style=9,fric=0x10,pal=[0x0F,0x01,0x21,0x30,0x0F,0x02,0x12,0x31,0x0F,0x11,0x21,0x30,0x0F,0x01,0x15,0x31]); a.water=1                    # under the ice: slow, long strokes
    a.box(0,10,95,12,'flesh').box(0,0,95,1,'wall').box(0,2,1,9,'flesh').box(8,7,10,9,'flesh').box(14,2,16,6,'wall').box(20,5,22,9,'flesh').box(26,2,28,5,'wall').box(27,8,29,9,'flesh').box(33,9,40,9,'spike').box(35,2,38,3,'wall').box(35,4,38,4,'tooth')
    a.box(44,4,46,9,'flesh').box(50,2,52,6,'wall').box(50,7,52,7,'tooth').box(56,6,58,9,'flesh').box(56,2,58,2,'wall').box(59,9,66,9,'spike').box(62,2,64,5,'wall').box(62,6,64,6,'tooth').box(70,5,72,9,'flesh').box(76,2,78,7,'wall').box(82,8,84,9,'flesh').box(94,2,95,6,'wall').box(94,7,95,9,'exit')
    a.box(5,2,6,2,'tooth').box(31,2,32,2,'tooth').box(74,2,75,2,'tooth').box(86,2,89,2,'tooth'); a.e_(CR,(12,9),(24,9),(48,9),(74,9),(80,9),(90,9)).e_(DR,(18,4),(32,6),(41,5),(54,4),(60,5),(68,4),(87,5)).e_(BL,(21,4),(45,3),(71,4)).e_(WA,(42,9)).e_(MED,(57,5)).e_(SH,(28,7),(53,9),(83,7))
    b=Room(6,style=10,fric=0x07,pal=[0x0F,0x01,0x21,0x30,0x0F,0x11,0x21,0x30,0x0F,0x01,0x11,0x31,0x0F,0x01,0x16,0x30])                    # over the thin ice to the house
    b.box(0,10,95,12,'wall').box(0,0,1,9,'beam').box(10,10,22,10,'acid').box(10,11,22,12,'acidb').box(10,9,13,9,'crack').box(15,8,17,8,'crack').box(19,9,21,9,'crack').box(27,8,30,9,'wall').box(34,10,47,10,'acid').box(34,11,47,12,'acidb').box(34,9,37,9,'crack').box(39,8,42,8,'crack').box(44,8,46,8,'crack')
    b.box(52,7,54,9,'wall').box(55,5,58,9,'wall').box(62,10,70,10,'acid').box(62,11,70,12,'acidb').box(64,7,65,7,'blinkA').box(68,8,69,8,'crack').box(74,9,75,9,'spike').box(94,0,95,6,'wall').box(94,7,95,9,'exit').box(91,0,93,1,'wall')
    b.box(79,3,81,4,'window').box(84,3,86,4,'window').box(82,2,83,5,'wall').box(78,2,78,5,'wall').box(87,2,87,5,'wall').box(78,1,87,1,'wall')
    for x,y in((39,3),(67,4)): b.g[y][x]='hook'
    tick(b,(6,25,32,50,60,72,80,90),0,9,'beam'); b.e_(CR,(9,9),(24,9),(32,9),(50,9),(61,9)).e_(DR,(16,3),(38,3),(45,3),(66,3)).e_(BL,(29,7),(57,4)).e_(WA,(26,9),(60,9),(73,9)).e_(MED,(49,9),(77,9)).e_(SH,(28,4),(48,9),(71,9),(79,9)).e_(BR,(87,9)); return [a,b]
