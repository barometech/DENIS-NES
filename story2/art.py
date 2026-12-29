"""NOOM story stills. Every picture is sculpted and painted here from nothing; run: python art.py [key ...]"""
import sys, os, pickle, math, numpy as np
from sdf import *; from body import *; from canvas import *; from nes import *
HERE=os.path.dirname(os.path.abspath(__file__));A={}
def pic(f): A[f.__name__]=f;return f
def M(skin=1.,suit=.5,plate=.8,hair=.09,blood=.5,flesh=.6,lip=.3):
    return {SKIN:((.6*skin,)*3,.1,12),EYE:((.6,)*3,.7,50),HAIR:((hair,)*3,.12,10),LIP:((lip*skin,)*3,.12,12),SUIT:((suit*.5,)*3,.05,8),PLATE:((plate*.75,)*3,.35,18),RUBBER:((.1,)*3,.25,14),GLASS:((.1,)*3,.9,60),STEEL:((.3,)*3,.6,24),
            DARK:((.012,)*3,),LAMP:((1.,)*3,.5,20,1.2),BLOOD:((blood*.4,)*3,.9,30),CLOTH:((.3,)*3,.02,4),BONE:((.7,)*3,.2,14),FLESH:((flesh*.6,)*3,.4,20),TOOTH:((.8,)*3,.5,30)}
W3=lambda v:(v,v,v)
@pic
def ostrog():
    """Saturn over the ice, prison tower, the drop ship going in"""
    c=Pic();c.stars(70,3);cx,cy=92,46
    def ring(front):
        d=np.hypot(XX+.5-cx,(YY+.5-cy-(XX-cx)*-.22)/.2);lv=np.where(d<66,0,np.where(d<78,1.6,np.where(d<82,.0,np.where(d<96,2.7-(d-82)*.05,np.where(d<100,0,np.where(d<108,1.2,0))))));f=(YY-cy-(XX-cx)*-.22)>0
        m=(d>=66)&(d<108)&(f==front)&(lv>0);c.fill(m,lv,0)
    ring(False);u,v=(XX+.5-cx)/46,(YY+.5-cy)/42;m=u*u+v*v<1;z=np.sqrt(np.clip(1-u*u-v*v,0,1));lit=np.clip(-.75*u-.35*v+.5*z,0,1);vv=v+u*.2;band=.35*np.sin(vv*15)+.22*np.sin(vv*31+1);c.fill(m,np.clip(lit*3.4+band*(lit>.08)-.15,0,3),0)
    sh=(np.abs(vv-.13)<.05)&m;c.L[sh]=np.minimum(c.L[sh],.4);ring(True)
    g=100+8*noise(40,5,3)[0]+3*np.sin(XX[0]/19);n=noise(14,8,3,ay=.35);land=YY>g;c.fill(land,np.clip(1.9-(YY-g)*.045+(n-.5)*3.2,0,2.6),1);c.fill((YY>g)&(YY<g+1.6),2.8,1)
    c.fill(poly((150,128),(168,92),(182,84),(236,80),(252,96),(256,128)),np.clip(.5+(n-.45)*3.5,0,2),1)
    # the tower: slabs, buttresses, slits of light
    def slab(x0,x1,top,bot,l=1.): c.fill(rect(x0,top,x1,bot),np.where(XX<x0+(x1-x0)*.22,l+1.25,np.where((YY-top)%9<1,0,l*.55)),1);c.fill(rect(x0,top,x1,top+1),2.2,1)
    slab(184,196,44,92);slab(196,216,18,92,1.1);slab(216,226,36,92,.9);slab(226,240,58,92,.8);c.fill(poly((172,92),(184,62),(184,92)),1.,1);c.fill(poly((240,92),(240,70),(250,92)),.4,1);c.fill(line([(206,18),(206,4)],1.4),2,1);c.fill(line([(200,18),(200,10)],1),1.4,1)
    for x in range(200,215,5):
        for y in range(27,88,9): c.fill(rect(x,y,x+2,y+4),3,2,True) if (x*7+y*3)%5 else None
    for y in range(50,88,9): c.fill(rect(188,y,190,y+3),3 if y%2 else 2,2,True)
    c.P[16:96,196:226]=2;c.P[c.P==2]=2
    # ship and its burn
    c.fill(line([(150,74),(116,96)],1.6),1.4,0);c.fill(line([(152,73),(136,83)],2.6),2.6,0,True);c.fill(poly((150,75),(156,66),(166,62),(168,65),(162,72),(153,77)),2.4,3);c.fill(poly((156,66),(152,62),(160,64)),1.4,3)
    a=c.copy();b=c.copy();a.fill(ell(206.5,4.5,2.6,2.6),3,2,True);b.fill(ell(206.5,4.5,1.3,1.3),1,2,True)
    return dict(f=[a,b],pal=[[0x07,0x17,0x37],[0x0C,0x00,0x31],[0x06,0x00,0x26]],dith=.55,weight=1+2*rect(180,0,245,96)+1.5*rect(145,58,172,80))
@pic
def hands():
    """the door closing on the squad: hands in the gap, a face behind, the edge already red"""
    s=Sculpt();s.push((.02,-.05,-1.5),(3,8,-7),1.);head(s,frown=.0,mouth=1.,sad=1.,hair='crew');fr=s.M[-1];s.pop()
    L=[((-.5,1.6,2.6),W3(1.25)),((0,.9,-5.),W3(9.),True,False,2.4),((-2.5,3.,3.),W3(.5))]
    for q in(1,-1):
        s.group(STEEL,k=.02);s.box((q*2.06,0,.25),(1.25,3,.42),.12);s.group(STEEL);s.box((q*1.75,0,.72),(.3,3,.1),.05);s.group(STEEL);s.box((q*2.75,0,.72),(.35,3,.14),.05)
        for y in(-1.15,-.1,.95): s.group(STEEL,k=.02);s.cyl((q*1.75,y,.86),.12,.07,.04,rot=(90,0,0))
    s.group(SKIN,k=.03)
    def grip(q,y,r=.085,up=1):
        for i in range(4):
            yy=y+(i-1.5)*.205*up;e=(.3,.36,.34,.24)[i]
            s.cap((q*.74,yy,.1),(q*.75,yy+.01,.72),r,r);s.cap((q*.75,yy+.01,.74),(q*(.75+e*.55),yy-.03,.82),r,r*.95);s.cap((q*(.75+e*.55),yy-.03,.82),(q*(.75+e),yy-.07,.77),r*.95,r*.8)
        s.cap((q*.68,y,.0),(q*.3,y-.35,-1.2),.2,.18,k=.1)
    grip(-1,1.0);grip(1,.55);grip(-1,-.85,.08,-1);grip(1,-1.05,.08)
    sh=Shot(s,(0,0,6.4),(0,0,0),fov=26,lights=L);s.M.append(fr);o=sh.shade(M(skin=1.15,flesh=.5),amb=W3(.02),alb=face_marks(s,sh,sad=1.,crew=True));F=[]
    for g in(1.,.8):
        c=Pic();c.fill(rect(80,0,176,128),np.clip(glow(127,56,52*g,3,sx=.8)*3.6,0,3),2);c.shot(sh,o,{SKIN:0,LIP:0,EYE:0,HAIR:0,DARK:0,STEEL:1},gain=1.3,lift=.6)
        st=(sh.M[1::2,1::2]==STEEL);n=noise(9,4);c.L[st]=np.clip(c.L[st]*1.15-.35*(np.abs(XX[st]-128)/128)-(n[st]>.66)*.7,0,3)
        for x,y,l in((66,26,30),(71,31,46),(60,30,18),(186,48,34),(192,44,20),(178,50,58),(64,97,24),(184,103,22)): c.drip(x,y,l+(6 if g<1 and l>30 else 0),0,2,2,3)
        F.append(c)
    return dict(f=F,pal=[[0x06,0x16,0x36],[0x0C,0x00,0x10],[0x17,0x27,0x38]],dith=.3,weight=1+2*rect(84,0,172,128))
@pic
def krechet():
    """the man himself, red alarm on one side"""
    s=Sculpt();s.push((.6,-.12,0),(6,-27,4),1.);head(s,gaunt=.4,frown=1.,jaw=1.08);s.group(CLOTH,k=.1);s.tor((0,-1.62,-.25),.72,.26,rot=(8,0,0));s.cap((-.4,-2.1,-.3),(-2.,-2.6,-.5),.6,.7);s.cap((.4,-2.1,-.3),(2.,-2.6,-.5),.6,.7)
    L=[((-1.3,1.05,.9),W3(1.5)),((1.8,.35,-.7),W3(1.3),False,False)];F=[]
    sh=Shot(s,(0,-.05,7),(0,-.05,0),fov=18.5,lights=L);alb=face_marks(s,sh,scar=True,stubble=.45,frown=1.,brow=1.3,crew=True)
    for red in(1.,.12):
        sh.lights=[L[0],(L[1][0],W3(1.3*red),False,False)];o=sh.shade(M(),amb=W3(.012),alb=alb);c=Pic()
        c.fill(rect(0,0,256,128),np.clip(glow(232,22,26,2.)*2.6*red,0,3),1);c.fill(rect(222,8,242,36),1,1,True);c.fill(rect(225,11,239,33),3 if red>.5 else 0,1,True)
        for x in (14,46,78): c.fill(rect(x,0,x+3,128),np.where(XX==x,1.6,.8),2)
        c.fill(rect(0,96,100,99),np.where(YY==96,2,1),2)
        c.shot(sh,o,{SKIN:0,LIP:0,EYE:0,HAIR:0,DARK:0,CLOTH:2});F.append(c)
    return dict(f=F,pal=[[0x07,0x17,0x37],[0x06,0x16,0x26],[0x0C,0x00,0x10]],weight=1+3*ell(140,60,50,55))
@pic
def oath():
    """three-fingered glove round the rifle, helmet on, one lamp in the dark"""
    s=Sculpt();s.push((.95,.12,0),(3,-22,0),.86);helmet(s);s.push((0,.02,.02),(0,0,0),.86);head(s,gaunt=.4,frown=.8,jaw=1.05,hair=None,neck=False);fr=s.M[-1];s.pop()
    s.group(PLATE,k=.06);s.ell((-1.75,-2.05,-.1),(.95,.8,.9));s.ell((1.75,-2.05,-.1),(.95,.8,.9));s.group(SUIT,k=.1);s.box((0,-2.5,0),(1.7,.8,.8),.3);s.pop()
    # rifle upright, hand on the grip
    s.push((-1.18,-.3,1.2),(0,24,-5),1.);s.group(STEEL,k=.02);s.cyl((0,1.,0),.13,1.3,.03);s.cyl((0,2.2,0),.18,.22,.03);s.box((0,-.35,-.02),(.24,.75,.3),.05);s.box((.0,-.2,.32),(.13,.42,.1),.03);s.cyl((0,.75,.24),.075,.75,.03);s.group(LAMP);s.ball((0,-.05,.45),.05);s.pop()
    s.push((-1.42,-.55,1.86),(0,192,66),.86);hand(s,RUBBER,curl=(30,34,80,80),thumb=-20,missing=(2,3),fat=1.18,flip=-1,stump=STEEL);s.pop()
    L=[((-1.2,1.1,1.1),W3(1.6)),((1.8,.6,-.6),W3(1.),False,False)]
    sh=Shot(s,(0,0,8),(0,0,0),fov=20,lights=L);s.M.append(fr);m=M(plate=.9);m[RUBBER]=(W3(.3),.12,8);m[STEEL]=(W3(.1),.6,24);F=[]
    for lamp in(1.3,0):
        m[LAMP]=(W3(1.),.5,20,lamp);o=sh.shade(m,amb=W3(.015),alb=face_marks(s,sh,scar=True,stubble=.4,frown=.8,brow=1.2));c=Pic()
        n=noise(40,9);c.fill(rect(0,0,256,128),np.clip(1.5-np.hypot(XX-150,YY-70)/70+(n-.5),0,1),1)
        for x in(8,22,232,246): c.fill(rect(x,0,x+4,128),np.where((YY-6)%26<17,2 if lamp else 1,0),2)
        c.shot(sh,o,{SKIN:0,LIP:0,EYE:0,DARK:0,PLATE:3,RUBBER:1,SUIT:1,STEEL:3,LAMP:3});F.append(c)
    return dict(f=F,pal=[[0x07,0x17,0x37],[0x0C,0x1C,0x31],[0x06,0x16,0x27]],weight=1+3*ell(170,58,34,40))
@pic
def gaoler():
    """boss 1: the commandant grown into one watching eye, keys on every hook; a man with a lamp below"""
    s=Sculpt();s.push((.35,.5,0),(8,-10,4),.92);s.group(BONE,k=.18);s.ell((0,.15,0),(1.32,1.02,1.));mir(lambda q:s.ell((q*.62,.62,.35),(.62,.46,.62)));mir(lambda q:s.ell((q*1.02,-.05,.45),(.42,.5,.5)))
    mir(lambda q:s.path([(q*.16,.95,.9),(q*.5,.55,1.05),(q*.95,.42,.85)],.13,.1,k=.1));s.ell((0,.22,1.02),(.46,.34,.4),op=1,k=.1);s.ell((0,-.58,.62),(.86,.38,.5),op=1,k=.08,mat=DARK)
    for i in range(5): s.tor((0,.2,-.1),1.18+.0*i,.05,rot=(70+i*0,0,-36+i*18),op=1,k=.08)
    s.group(TOOTH,k=.02)
    for i in range(9):
        t=(i-4)*.19;zz=.98-abs(t)*.45;s.cap((t,-.33+abs(t)*.02,zz),(t*.98,-.56,zz+.04),.085,.035);s.cap((t*.95,-.92+t*t*.12,zz-.04),(t*.95,-.68+t*t*.1,zz),.08,.03)
    s.group(EYE);s.ball((0,.22,.8),.36)
    s.group(FLESH,k=.06,amp=.02,fr=5);H=[]
    for q in(1,-1):
        for i,(x,l) in enumerate(((.5,.8),(.95,1.15),(1.3,.75))):
            p=[(q*x,-.5,.15),(q*(x+.32),-.85,.5),(q*(x+.25),-.85-l*.5,.75),(q*(x-.1),-.95-l*.62,.95)];s.path(p,.16,.05);H.append(p[-1])
    for h in H[1::3]+H[2:3]: s.group(STEEL);s.tor((h[0],h[1]-.2,h[2]),.2,.028,rot=(90,0,0));[(s.cap((h[0]+d*.05,h[1]-.4,h[2]),(h[0]+d*.17,h[1]-.82,h[2]+.05),.03),s.box((h[0]+d*.19,h[1]-.78,h[2]+.05),(.09,.04,.02),.01),s.tor((h[0]+d*.03,h[1]-.4,h[2]),.07,.025,rot=(90,0,0))) for d in(-1,.7)]
    fr=s.M[-1];s.pop()
    L=[((-.9,.2,1.3),W3(.8)),((-.3,1.9,3.2),W3(.5)),((1.4,.8,-.5),W3(1.),False,False)];sh=Shot(s,(0,-.3,7.4),(0,0,0),fov=27,lights=L);m=M();m[EYE]=(W3(1.),.6,40,.5);F=[]
    m2=Sculpt();m2.push((-1.62,-1.62,2.4),(0,166,0),.62);figure(m2,dict(hip=(0,.1,0),chest=(0,.8,0),sL=(-.62,1.,0),eL=(-.8,.45,.25),hL=(-.35,.25,.75),sR=(.62,1.,0),eR=(.8,.45,.3),hR=(.3,.3,.8),kL=(-.3,-.7,.1),fL=(-.35,-1.5,0),kR=(.3,-.7,.1),fR=(.4,-1.5,0)));m2.push((0,1.72,0),sc=.42);helmet(m2,crest=False);sm=Shot(m2,(0,-.3,7.4),(0,0,0),fov=27,lights=[((1.4,.9,-.25),W3(1.5)),((-1,.5,-.6),W3(.5),False,False)])
    for op in(1.,.45,.0):
        def alb(q,B):
            s.M.append(fr);X=s.local(q.X);s.pop();e=q.M==EYE;x,y=X[...,0]+.02,X[...,1]-.2;r=np.hypot(x,y);B[e&(r<.17)]=.3;B[e&(np.abs(x)<.075*(1-(y/.16)**2))&(np.abs(y)<.16)]=0.;ld=e&(np.abs(y)>.3*op-x*x*.6);B[ld]=.035;return B
        c=Pic()
        # cell block in one-point perspective
        hx,hy=140,70
        for k in range(1,9):
            f=1.55**k*6
            for q in(1,-1): x=hx+q*f*1.15;c.fill(rect(x-max(.8,f/36),hy-f*1.2,x+max(.8,f/36),hy+f*.8),min(2.,.5+k*.22),1)
        for t in(-1.2,-.55,.1,.8):
            for q in(1,-1): c.fill(line([(hx,hy),(hx+q*220,hy+t*220/1.15)],1.2),1.,1)
        c.fill(poly((60,128),(130,78),(152,78),(240,128)),np.clip((YY-84)/60,0,.7),1)
        c.L*=np.clip(np.hypot(XX-hx,(YY-hy)*1.3)/70,.0,1)
        o=sh.shade(m,amb=W3(.02),alb=alb);c.shot(sh,o,{BONE:0,TOOTH:0,EYE:0,DARK:0,FLESH:0,STEEL:3},gain=.8)
        ey=sh.M[1::2,1::2]==EYE;c.fill(ey,0,0,True);bk=rect(128,32,144,48);c.fill(bk&ey,0,2,True);d=ell(136,40,7.6,7.6*max(op,.13))&bk;c.fill(d,2,2,True);c.fill(ell(134.5,38.5,4.5,4.5*op)&d,3,2,True) if op>.1 else None;c.fill(ell(136,40,2.1,6.2)&d,0,2,True) if op>.1 else None
        c.shot(sm,sm.shade(M(suit=.35)),{SUIT:3,PLATE:3,RUBBER:3,LAMP:3},gain=.8);F.append(c)
    return dict(f=F,pal=[[0x07,0x17,0x37],[0x0C,0x1C,0x31],[0x08,0x28,0x38]],weight=1+2*ell(146,54,64,50),dith=.3,force={(2,8):2})
@pic
def keys():
    """a dead man's hand, still closed on the ring"""
    s=Sculpt();s.group(CLOTH);s.add(PLN,(0,0,-.33),(),(90,0,0))
    s.push((.1,-.05,0),(0,8,64),1.05);hand(s,SKIN,curl=(48,40,55,66),thumb=38,wrist=False);s.group(SKIN);s.cap((0,-.3,0),(0,-.75,-.02),.27,.28);s.group(SUIT,k=.03);s.cyl((0,-1.25,-.03),.42,.62,.06);s.cyl((0,-2.4,-.05),.47,1.2,.05);s.group(LAMP);[s.tor((0,-.88-.17*i,-.03),.425,.035) for i in range(2)];s.pop()
    s.group(STEEL);s.tor((-.62,.18,.3),.36,.035,rot=(78,0,0))
    for a,l in((150,.95),(182,.8),(214,.9),(118,.8)):
        ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a));p=np.array([-.62+.36*ca,.18+.36*sa,.1]);e=p+l*np.array([ca,sa,-.25]);e[2]=-.24;s.cap(p,e,.05);s.tor((p[0],p[1],.16),.12,.04,rot=(90,0,0));n=np.array([-sa,ca,0])
        for d in(.0,.18): s.cap(e-d*np.array([ca,sa,0]),e-d*np.array([ca,sa,0])+n*(.2-d*.4),.045)
    L=[((-1.1,1.3,1.5),W3(1.5)),((2.,-.4,.7),W3(.25),False,False)];sh=Shot(s,(.1,-2.6,6.6),(0,-.05,0),fov=21,lights=L);X=sh.X;n=noise(1,0)
    r=np.random.RandomState(5);G=lambda x,y:sum(np.sin(x*a+y*b+p)/(1+i*.4) for i,(a,b,p) in enumerate(((1.7,2.3,.4),(-2.9,3.1,2.),(5.1,-3.7,1.),(7.9,6.1,4.),(-13,11,2.))))
    x,y=X[...,0],X[...,1];d=((x-.75)/1.75)**2+((y+.55)/.85)**2+.16*G(x,y);d2=((x+1.7)/.5)**2+((y-.75)/.25)**2+.25*G(x+3,y);F=[]
    for gl in(1.,.45):
        def alb(q,B):
            f=q.M==CLOTH;seam=(np.abs((x+.25)%1.5)<.035)|(np.abs((y+.1)%1.1)<.03);B[f]=.006;B[f&seam]=.05;w=f&((d<1)|(d2<1));B[w]=.36;B[f&(((d>1)&(d<1.09))|((d2>1)&(d2<1.12)))]=.12;return B
        wet=(sh.M==CLOTH)&((d<.96)|(d2<.9));N=sh.N.copy();N[wet,0]+=.12*np.sin(x[wet]*5+y[wet]*9);N[wet,1]+=.1*np.sin(x[wet]*7-y[wet]*6)
        m=M(suit=.4);m[LAMP]=(W3(.6),.3,20);sh.lights=[(L[0][0],W3(1.5*gl+.0)),L[1]];o=sh.shade(m,amb=W3(.02),alb=alb,bump=N);Hh=np.array([-.62,.9,1.35]);o[wet]+=(np.clip((N[wet]*(Hh/np.linalg.norm(Hh))).sum(-1),0,1)**60*.9*gl)[:,None]
        c=Pic();c.shot(sh,o,{SKIN:0,SUIT:3,LAMP:2,STEEL:2,CLOTH:3});bl=((d<1.05)|(d2<1.1))[1::2,1::2]&(sh.M[1::2,1::2]==CLOTH);c.P[bl]=1;F.append(c)
    return dict(f=F,pal=[[0x07,0x17,0x36],[0x06,0x16,0x26],[0x08,0x28,0x38]],weight=1+2*ell(110,58,70,46))
def screen_rows(c,m,k=.35): c.L[m&(YY.astype(int)%3==2)]*=k
@pic
def vera():
    """a girl on a dying monitor; he watches from the dark"""
    F=[]
    for bl in(0,1):
        s=Sculpt();s.push((-.62,-.02,0),(3,16,-3),1.);head(s,age=.1,jaw=.86,fem=1.,hair='bob',sad=.6,blink=bl);fr=s.M[-1]
        s.group(RUBBER,k=.03);s.cap((.86,-.05,.1),(.86,-.05,.32),.2,.17);s.path([(.84,-.25,.3),(.7,-.68,.72),(.36,-.78,.98)],.035);s.ell((.3,-.78,1.0),(.1,.06,.07));s.group(CLOTH,k=.1);s.cap((-.35,-1.95,-.3),(-1.4,-2.3,-.4),.5);s.cap((.35,-1.95,-.3),(1.4,-2.3,-.4),.5);s.pop()
        L=[((.9,.9,1.2),W3(1.25)),((-1.6,.2,-.2),W3(.6),False,False)];sh=Shot(s,(0,-.05,7),(0,-.05,0),fov=20.5,lights=L);s.M.append(fr);o=sh.shade(M(skin=1.1,hair=.09,lip=.4),amb=W3(.02),alb=face_marks(s,sh,sad=.7,brow=.7,greying=0,iris=(.02,)*3,blink=bl))
        c=Pic();scr=rect(22,8,166,120)&~(rect(22,8,26,12)|rect(162,8,166,12)|rect(22,116,26,120)|rect(162,116,166,120))
        n=noise(6,3,1,ax=8);c.fill(rect(0,0,256,128),0,3);c.fill(rect(10,0,180,128),1.,3);c.fill(rect(10,0,12,128),2,3);c.fill(rect(178,0,180,128),.0,3);c.fill(rect(16,3,172,125),0,3);c.fill(scr,np.where(YY%16==5,.8,0),0)
        q=Pic();q.shot(sh,o,{SKIN:0,LIP:0,EYE:0,HAIR:0,DARK:0,CLOTH:0,RUBBER:0},gain=1.15);k=q.last&scr;c.L[k]=q.L[k];c.P[k]=0
        screen_rows(c,scr,.62)
        for y,h,d in(((40,5,7),(92,3,-6)) if bl else ((78,4,5),)): c.L[y:y+h,28:160]=np.roll(c.L[y:y+h,28:160],d,1)
        for i,y in enumerate((20,34,48)): c.fill(ell(174.5,y,2,2),3 if (i==0)^bl else 1,1,True)
        F.append(c)
    s=Sculpt();s.push((2.2,-.75,1.6),(6,150,0),.98);helmet(s);s.group(PLATE,k=.08);s.ell((-1.5,-2.1,0),(1.,.8,.9));s.ell((1.5,-2.1,0),(1.,.8,.9));s.pop();sh=Shot(s,(0,-.05,7),(0,-.05,0),fov=20.5,lights=[((-1.3,.3,-1.05),W3(2.2))]);m=M();m[LAMP]=(W3(.6),.4,20)
    for c in F: c.shot(sh,sh.shade(m,amb=W3(.0)),{PLATE:0,RUBBER:0,LAMP:0},gain=1.)
    return dict(f=F,pal=[[0x0B,0x1B,0x3B],[0x06,0x16,0x26],[0x0B,0x00,0x10]],weight=1+3*ell(92,60,40,52),dith=.3)
@pic
def knock():
    """Vera alone in the cockpit; something on the radio knocks three times"""
    F=[]
    for bl,led in((0,1),(1,0)):
        s=Sculpt();s.push((.5,-.05,0),(5,-24,5),1.);head(s,age=.05,jaw=.84,fem=1.,hair='bob',sad=.8,blink=bl);fr=s.M[-1]
        s.group(RUBBER,k=.03);s.path([(-.84,-.3,.35),(-.66,-.7,.75),(-.34,-.76,1.02)],.03);s.ell((-.3,-.76,1.03),(.09,.055,.06));s.group(CLOTH,k=.1);s.tor((0,-1.65,-.2),.62,.2);s.cap((-.35,-2.05,-.3),(-1.5,-2.45,-.4),.5);s.cap((.35,-2.05,-.3),(1.5,-2.45,-.4),.5);s.pop()
        L=[((-1.3,.35,1.1),W3(1.35)),((1.7,.5,-.6),W3(1.1),False,False)];sh=Shot(s,(0,-.05,7),(0,-.05,0),fov=18.5,lights=L);s.M.append(fr);o=sh.shade(M(skin=1.05,hair=.07,lip=.22),amb=W3(.015),alb=face_marks(s,sh,sad=.8,brow=.7,greying=0,iris=(.03,)*3,blink=bl));tx,ty=sh.proj(s.M[-1][1]+s.M[-1][0]@np.array([-.3,-.12,.72]));s.pop()
        c=Pic();c.stars(26,8,rect(0,0,70,96))
        c.fill(poly((74,0),(80,0),(66,128),(56,128)),np.where(XX<72,2,1),2);c.fill(rect(0,98,72,101),2,2);c.fill(rect(0,101,64,128),.0,2)
        for x in range(6,60,9):
            for y in(107,115): c.fill(rect(x,y,x+5,y+3),1 if (x*3+y)%4 else 2,1,True)
        c.fill(ell(30,84,9,9),1.6,1);c.fill(ell(30,84,6,6),3 if led else 0,1,True)
        c.shot(sh,o,{SKIN:0,LIP:0,EYE:0,HAIR:0,DARK:0,CLOTH:2,RUBBER:2},gain=1.05)
        c.fill(line([(tx,ty),(tx-1,ty+7),(tx,ty+15)],1.1),3,0,True);c.fill(ell(tx,ty+17,1.6,2.2),3,0,True);F.append(c)
    return dict(f=F,pal=[[0x07,0x17,0x37],[0x06,0x16,0x27],[0x0C,0x1C,0x31]],weight=1+3*ell(142,60,48,54))
def bay(s,z0=-.6):
    """two slabs of the great door, seen square on, and the glare between them"""
    for q in(1,-1):
        s.group(STEEL,k=.02);s.box((q*3.35,0,.1),(1.35,3,.42),.1);s.group(STEEL);s.box((q*2.5,0,.6),(.22,3,.1),.05);s.group(STEEL);s.box((q*3.7,0,.6),(.6,3,.12),.05)
        for y in(-1.5,-.5,.5,1.5): s.group(STEEL,k=.02);s.cyl((q*2.5,y,.74),.11,.07,.04,rot=(90,0,0))
@pic
def eleven():
    """Zhila against the light, holding the door open with his arms"""
    s=Sculpt();s.push((0,-.35,0),(0,0,0),1.);s.push((0,1.06,.2),(16,6,8),.5);head(s,frown=1.,mouth=.9,jaw=1.18,gaunt=.2,hair='crew');fr=s.M[-1];s.pop()
    s.group(CLOTH,k=.2);s.cap((0,-1.8,0),(0,-.2,0),.56,.7);s.ell((-.36,-.02,.36),(.4,.3,.3));s.ell((.36,-.02,.36),(.4,.3,.3));[s.cap((x*1.3,-.9,.62),(x,-.1,.7),.03,.02,op=1,k=.08) for x in(-.3,0,.34)];s.ell((0,.05,.12),(.86,.55,.5));s.group(SKIN,k=.12)
    for q in(1,-1): s.cap((q*.25,.38,0),(q*.8,.28,0),.24,.3);s.cap((q*.85,.25,0),(q*1.42,.02,.12),.27,.23);s.ell((q*1.13,.2,.08),(.3,.24,.24));s.cap((q*1.42,.02,.12),(q*1.88,.42,.16),.21,.15)
    s.pop()
    for q in(1,-1): s.push((q*1.93,.32,.22),(0,q*70,q*-8),.4);hand(s,SKIN,curl=(12,8,8,12),thumb=10,flip=-q,wrist=False);s.pop()
    bay(s);L=[((0,1.2,-1.6),W3(2.4),False,False),((-1.5,.55,1.5),W3(1.5)),((1.5,.3,-.4),W3(.9),False,False)]
    sh=Shot(s,(0,.05,8),(0,.05,0),fov=21,lights=L);s.M.append(fr);m=M(skin=1.,flesh=.5);m[CLOTH]=(W3(.62),.05,5);al=face_marks(s,sh,frown=1.,brow=1.5,crew=True,stubble=.35);o=sh.shade(m,amb=W3(.012),alb=al);F=[]
    for g in(1.,.72):
        c=Pic();r=np.hypot((XX-128),(YY-52)*1.1);c.fill(rect(0,0,256,128),np.clip(4.1-r/(38*g),0,3),2)
        c.shot(sh,o,{SKIN:0,LIP:0,EYE:0,HAIR:0,DARK:0,STEEL:1,CLOTH:0},gain=1.0,g=.62,lift=.35);m1=sh.M[1::2,1::2];st=m1==STEEL;c.L[st]=np.clip(c.L[st]*1.05-np.abs(XX[st]-128)/128*.5+.1,0,3)
        for x,y,l in((36,46,40),(42,50,60),(48,46,26),(210,44,34),(216,50,62),(205,48,22)): c.drip(x,y,l+(5 if g<1 and l>30 else 0),0,1,2,2)
        for x,y,z in((118,74,4),(134,82,5),(125,92,4),(140,70,3)): c.fill(ell(x,y,z,z*.8)&(m1==CLOTH),1,0);c.fill(rect(x-1,y,x+1,y+z*4)&(m1==CLOTH),1,0)
        F.append(c)
    return dict(f=F,pal=[[0x06,0x16,0x36],[0x0C,0x00,0x10],[0x17,0x27,0x38]],weight=1+3*ell(128,42,34,34)+rect(30,20,226,90))
@pic
def quarry():
    """the pit: seven rings down, the drill still turning, one man on the lip"""
    c=Pic();F=[];hz=46;n=noise(12,3,3,ax=2.4)
    sky=np.clip((YY-6)/18+(noise(16,5,2,ax=5)-.5)*1.1,0,2);c.fill(YY<hz,sky,1);c.fill(ell(222,14,15,15)&(YY<hz),3,1);c.fill(ell(226,11,15,15)&(YY<hz),0,1)
    r=noise(26,8,3)[0];ridge=hz-3-14*np.abs(XX[0]-128)/128*r-5*r;c.fill((YY>ridge)&(YY<hz+4),np.where(YY<ridge+1.4,2,.6),0);c.fill(YY>=hz,np.clip(1.4+(n-.5)*2.4,0,2.4),0)
    cx=150
    for i in range(8):
        t=i/7;rx=118*(1-t)**1.05+9;ry=rx*.36;cy=66+t*47;m=ell(cx,cy,rx,ry);w=11*(1-t*.55);a=(XX-cx)/rx
        wall=m&~ell(cx,cy+w,rx,ry);c.fill(m,np.clip(2.35-t*1.5+(n-.5)*.8,0,3),0);lit=np.clip(1.6+a*1.7-t*1.3+((XX*.8+np.sin(YY*.8)*2)%9<2)*-.8+(n-.5)*.5,0,2.7);c.fill(wall,lit,0);c.fill(m&~ell(cx,cy+1.2,rx,ry),np.clip(2.9-t*1.6,0,3),0)
    pit=ell(cx,113,10,5);c.fill(pit,0,0)
    for k,(dx,sh_) in enumerate(((0,0),(3,1))):
        d=c.copy();d.fill(poly((cx-1.5,0),(cx+1.5,0),(cx+5,113),(cx-5,113)),np.where((YY.astype(int)+k*4)%8<4,3,2),1,True);d.fill(ell(cx,113,13,5.5),2,1);d.fill(ell(cx,113,8,3.4),3,1,True)
        for q in(1,-1): d.fill(line([(cx+q*34,hz+13),(cx+q*4,-2)],2.4),1.,2);d.fill(line([(cx+q*34+1,hz+13),(cx+q*4+1,-2)],1),2,2)
        for y in range(4,56,9): w=4+(y+2)/61*30;d.fill(line([(cx-w,y),(cx+w,y+0)],1.1),1.3,2);d.fill(line([(cx-w,y),(cx+w+5,y+9)],.9),1.,2)
        ld=poly((0,128),(0,96),(20,92),(66,94),(78,104),(84,128));d.fill(ld,np.clip((n-.55)*3,0,1),0);d.outline(ld,2);F.append(d)
    m2=Sculpt();m2.push((-1.42,-.62,1.8),(0,172,0),.62);figure(m2,dict(hip=(0,.1,0),chest=(0,.8,0),sL=(-.62,1.,0),eL=(-.92,.45,.1),hL=(-.8,-.1,.35),sR=(.62,1.,0),eR=(.9,.45,.1),hR=(.75,-.1,.35),kL=(-.32,-.7,.12),fL=(-.42,-1.5,0),kR=(.32,-.7,.05),fR=(.45,-1.5,-.1)));m2.group(STEEL);m2.cap((-1.5,-.5,.6),(1.1,.35,.5),.07);m2.box((0,.75,-.5),(.4,.5,.25),.1,mat=PLATE);m2.push((0,1.72,0),sc=.42);helmet(m2,crest=False);sm=Shot(m2,(0,-.3,7.4),(0,0,0),fov=27,lights=[((1.5,.8,-.1),W3(1.5)),((.4,1.5,.2),W3(.2),False,False)])
    for d in F: d.shot(sm,sm.shade(M(suit=.4),amb=W3(.0)),{SUIT:3,PLATE:3,RUBBER:3,LAMP:3,STEEL:3},gain=1.1,g=.6,lift=.4);d.outline(d.last)
    return dict(f=F,pal=[[0x07,0x17,0x27],[0x06,0x16,0x37],[0x0C,0x00,0x10]],dith=.35,weight=1+2*rect(18,40,100,128)+rect(100,0,200,60))
@pic
def furnace():
    """boss 2: Zhila became what he fed; a grate for a belly, two stacks for arms"""
    s=Sculpt();s.push((.15,-.35,0),(4,-8,0),1.);s.group(SKIN,k=.35,amp=.03,fr=3)
    s.ell((0,-.55,0),(1.75,1.15,1.1));s.ell((0,.25,.05),(1.15,.75,.85));mir(lambda q:s.ell((q*1.25,.2,.1),(.55,.5,.5)));mir(lambda q:s.ell((q*.55,-.62,.75),(.62,.5,.4)));s.cap((-.5,-1.55,.7),(.5,-1.55,.7),.45)
    for y in(.02,-.25): s.path([(-.9,y+.1,.85),(0,y-.1,1.05),(.9,y+.1,.85)],.03,op=1,k=.12)
    s.ell((0,-.75,1.15),(.68,.5,.5),op=1,k=.06,mat=DARK)
    s.group(STEEL,k=.02);s.tor((0,-.75,1.0),.68,.07,rot=(80,0,0));[s.cap((x,-1.25+abs(x)*.35,1.05),(x,-.25-abs(x)*.35,1.05),.045) for x in(-.44,-.22,0,.22,.44)]
    s.group(LAMP);s.ell((0,-.85,.72),(.6,.4,.1))
    s.push((0,.92,.5),(20,8,0),.56);head(s,frown=1.,mouth=1.,jaw=1.25,hair=None,neck=False);fr=s.M[-1];s.pop()
    for q in(1,-1): s.group(STEEL,k=.02);s.cap((q*1.35,.25,.2),(q*1.75,1.05,.55),.27,.3);s.cyl((q*1.82,1.2,.62),.36,.16,.05,rot=(24,0,-q*24));s.cyl((q*1.88,1.32,.67),.25,.2,.03,rot=(24,0,-q*24),op=1,k=.02)
    s.push((-.33,-.95,1.05),(-62,-24,10),.46);hand(s,FLESH,curl=(35,20,28,50),thumb=20);s.pop();s.push((.36,-.6,1.05),(-50,26,-14),.42);hand(s,FLESH,curl=(60,45,30,25),thumb=20,flip=-1);s.pop()
    s.pop();L=[((.1,-1.0,1.9),W3(1.1),True,False,1.),((-1.8,1.5,.35),W3(1.7)),((2.,.6,-.6),W3(1.),False,False)]
    sh=Shot(s,(0,-.35,7.6),(0,-.05,0),fov=25,lights=L);m=M();m[LAMP]=(W3(1.),0,1,1.);m[EYE]=(W3(1.),0,1,.8);m[FLESH]=(W3(.35),.1,9);s.M.append(fr);al=face_marks(s,sh,frown=1.,brow=1.6,iris=(.9,.9,.9));F=[]
    for k in range(3):
        c=Pic();n=noise(18,20+k,3,ay=1.6)
        for x in range(0,256,32): c.fill(rect(x,0,x+13,128),np.where(XX-x<2,1.3,.55)*np.where((YY+x)%22<2,.5,1),2)
        c.fill(rect(0,104,256,128),np.clip(1.2+np.sin(XX/7+YY)*.5+(YY-104)*.05,0,2),2)
        for q in(1,-1):
            px,py=sh.proj((.15+q*1.95,1.05,.75));h=1.25-np.hypot((XX-px-q*(py-YY)*.22)/(15+(py-YY)*.12),(YY-py+10)/30)+(n-.5)*1.5;c.fill((h>.1)&(YY<py+4),np.clip(h*3.6,0,3),1)
        g=1.+.25*(k-1);sh.lights=[(L[0][0],W3(1.1*g),True,False,1.)]+L[1:];o=sh.shade(m,amb=W3(.012),alb=al);c.shot(sh,o,{SKIN:0,LIP:0,EYE:1,DARK:1,FLESH:1,LAMP:1,STEEL:3},gain=1.,g=.62,lift=.35)
        lm=sh.M[1::2,1::2]==LAMP;c.L[lm]=np.clip(1.6+(n[lm]-.45)*4,1,3);
        for x,y,l in((112,62,9),(117,64,16),(143,63,12),(97,112,10),(160,110,12)): c.drip(x,y,l+k*2,0,1,2)
        F.append(c)
    return dict(f=F,pal=[[0x06,0x17,0x36],[0x16,0x27,0x38],[0x08,0x09,0x19]],weight=1+2*ell(130,45,34,30)+ell(130,80,80,60))
@pic
def king():
    """boss 3: captain Rogov looking out of the shell he made his deal for"""
    s=Sculpt();s.push((0,-.15,0),(-6,14,0),1.);s.group(PLATE,k=.12,amp=.015,fr=5)
    s.cap((0,-.7,0),(0,.95,-.25),1.02,.5);s.cap((0,.95,-.25),(.0,1.75,-.5),.5,.06);s.ell((0,.02,.95),(.66,.88,.6),op=1,k=.08,mat=DARK)
    for i,y in enumerate((1.25,.85,.4)): s.tor((0,y,-.25+.1*i),.46+.23*i,.035,rot=(18,0,0),op=1,k=.08)
    mir(lambda q:s.path([(q*.75,.55,.35),(q*.82,0,.62),(q*.52,-.78,.86)],.17,.12,k=.08));mir(lambda q:s.path([(q*.35,1.2,.1),(q*.85,1.55,.15),(q*1.0,2.1,.35)],.15,.02))
    mir(lambda q:s.ell((q*1.25,-.55,.1),(.62,.55,.6)))
    for q in(1,-1):
        s.group(PLATE,k=.08,amp=.015,fr=5);s.path([(q*1.3,-.5,.1),(q*2.15,.35,.5)],.36,.3);s.ell((q*2.2,.42,.55),(.42,.42,.42));s.path([(q*2.25,.45,.6),(q*2.5,-.25,1.15),(q*2.2,-1.15,1.7),(q*1.55,-1.75,2.)],.36,.03);s.path([(q*2.2,.3,.8),(q*1.85,-.2,1.35),(q*1.5,-.45,1.75)],.17,.03)
    s.group(TOOTH,k=.02)
    for i in range(6): t=(i-2.5)*.19;s.cap((t,.86-abs(t)*.35,.6),(t*.9,.6-abs(t)*.2,.72),.06,.015)
    s.group(FLESH,k=.05);[s.path([(q*.62,-.5+1.05*i,.4),(q*.42,-.5+.95*i,.62),(q*.3,-.42+.8*i,.7)],.05,.03) for q in(1,-1) for i in range(2)]
    s.push((0,-.04,.26),(8,-10,0),.62);head(s,frown=1.,mouth=1.,jaw=1.05,hair=None,neck=False,gaunt=.5,sad=.4);fr=s.M[-1];s.pop();s.pop()
    L=[((-1.4,1.4,1.2),W3(1.25)),((2.,.3,-.7),W3(1.4),False,False),((0,-1.6,3.4),W3(.5),True,False,2.)];sh=Shot(s,(0,-1.25,7.6),(0,.12,0),fov=23,lights=L);s.M.append(fr);m=M(plate=.95);m[EYE]=(W3(.9),0,1,.4);m[SKIN]=(W3(.85),.1,12);m[DARK]=(W3(.004),);F=[]
    al=face_marks(s,sh,frown=1.,brow=1.1,iris=(.9,)*3,stubble=.4)
    for fl in(0,1):
        c=Pic();n=noise(20,31,3,ax=3);c.fill(rect(0,0,256,128),np.clip(2.9-YY/19.+(n-.5)*.8+fl*.6,0,3),2)
        for x0,x1,y in((0,36,70),(30,58,84),(196,226,80),(214,256,64)): c.fill(rect(x0,y,x1,128),0,2);c.fill(rect(x0,y,x1,y+1),1,2)
        if fl: 
            p=[(22,0),(34,16),(26,28),(42,44),(36,60)];c.fill(line(p,2.),3,2,True)
        sh.lights=[(L[0][0],W3(1.25+.8*fl)),L[1],L[2]];c.shot(sh,sh.shade(m,amb=W3(.012),alb=al),{SKIN:0,LIP:0,EYE:0,TOOTH:0,DARK:0,FLESH:0,PLATE:1},gain=1.,g=.55,lift=.35);F.append(c)
    return dict(f=F,pal=[[0x06,0x16,0x36],[0x0C,0x00,0x10],[0x07,0x17,0x27]],weight=1+3*ell(126,66,32,38),dith=.35,force={(r,q):0 for r in range(2,6) for q in(7,8,9)})
@pic
def truth():
    """she says it to his face, through the glass"""
    s=Sculpt();s.push((-1.42,-.02,0),(-4,72,3),.98);head(s,age=.1,jaw=.84,fem=1.,hair='bob',frown=1.,mouth=.75);f1=s.M[-1];s.group(CLOTH,k=.1);s.tor((0,-1.65,-.2),.6,.2);s.ell((0,-2.4,-.3),(1.3,.6,.7));s.pop()
    s.push((1.5,-.2,0),(20,-74,0),1.05);head(s,gaunt=.4,jaw=1.08,sad=.5,blink=.75,hair='crew');f2=s.M[-1];s.group(CLOTH,k=.1);s.tor((0,-1.6,-.25),.72,.26);s.ell((0,-2.4,-.4),(1.7,.6,.9));s.pop()
    L=[((.75,.7,1.),W3(1.35)),((-1.8,.5,-.6),W3(1.),False,False)];sh=Shot(s,(0,-.1,7.4),(0,-.1,0),fov=20.5,lights=L);X=sh.X[...,0]
    s.M.append(f1);a1=face_marks(s,sh,frown=1.,brow=.8,greying=0,iris=(.02,)*3);s.pop();s.M.append(f2);a2=face_marks(s,sh,brow=1.2,sad=.4,crew=True,stubble=.4)
    def alb(q,B): A=a1(q,B.copy());C=a2(q,B.copy());return np.where((X<0)[...,None],A,C)
    o=sh.shade(M(hair=.07,lip=.22),amb=W3(.012),alb=alb);sh.lights=[((-.9,.8,.9),W3(1.05)),((1.8,.6,-.5),W3(.9),False,False)];o2=sh.shade(M(),amb=W3(.012),alb=alb);o=np.where((X<0)[...,None],o,o2)
    c=Pic();c.fill(rect(0,0,256,128),0);[c.fill(rect(x,0,x+2,128),1,1) for x in(150,244)];c.shot(sh,o,{SKIN:0,LIP:0,EYE:0,HAIR:0,DARK:0,CLOTH:0});r=XX>=130;c.P[r&(c.P==0)]=1
    c.fill(rect(118,0,138,128),1.,3);c.fill(rect(118,0,120,128),3,3);c.fill(rect(127,0,129,128),0,3);c.fill(rect(136,0,138,128),2,3)
    for y in(12,40,68,96,120): c.fill(ell(123.5,y,2,2),0,3);c.fill(ell(133,y,2,2),2,3)
    b=c.copy();return dict(f=[c],pal=[[0x07,0x17,0x37],[0x0C,0x1C,0x31],[0x06,0x16,0x26]],weight=1+2*(ell(58,60,46,56)|ell(196,60,50,56)))
@pic
def shaft():
    """falling: her shape on the rim of the light, his hand still up"""
    s=Sculpt();s.push((.75,-.9,1.),(-10,8,-16),1.02);hand(s,RUBBER,curl=(8,20,80,80),thumb=22,spread=13,missing=(2,3),fat=1.12,stump=STEEL);s.group(PLATE,k=.04);s.cyl((0,-1.15,-.04),.48,.3,.08);s.pop()
    L=[((-.9,1.1,1.2),W3(1.5)),((1.5,.6,-.4),W3(.8),False,False)];sh=Shot(s,(0,0,7),(0,0,0),fov=26,lights=L);m=M(plate=1.1);m[RUBBER]=(W3(.5),.15,9);o=sh.shade(m,amb=W3(.012));F=[]
    v=Sculpt();v.push((-.78,.56,-1.),(24,6,0),.29);head(v,fem=1.,hair='bob',jaw=.85,eyes=False);v.group(CLOTH,k=.2);v.cap((-.5,-1.75,-.2),(-1.5,-3.2,.3),.5,.35);v.cap((.5,-1.75,-.2),(1.5,-3.2,.3),.5,.35);v.cap((0,-1.7,-.2),(0,-3.,-.2),.7);v.pop();sv=Shot(v,(0,0,7),(0,0,0),fov=26,lights=[((0,1.5,-.9),W3(2.5),False,False)])
    cx,cy=96,40
    for ph in range(2):
        c=Pic();r=np.hypot(XX-cx,(YY-cy)*1.12);d=np.log(np.maximum(r,1)/26)*4.6+ph*.5;an=np.arctan2(YY-cy,XX-cx);b=np.floor(d);fr_=d-b;l=np.where(fr_<.16,2.6,np.where(fr_<.55,1.25,.45))-(b*.24)+.45*np.cos(an-2.2);l=l-1.3*glow(200,100,50,3);l=np.where((np.abs((an*8/np.pi)%1-.5)>.44)&(fr_>.16),0,l);c.fill(r>=26,np.clip(l,0,2.3),0)
        c.fill(r<26,3,1);c.fill((r<30)&(r>=26),2,1)
        c.shot(sv,sv.shade(M(),amb=W3(.0)),{SKIN:1,HAIR:1,CLOTH:1},gain=.18)
        k=c.shot(sh,o,{RUBBER:2,PLATE:3,STEEL:3},g=.6,lift=.3);c.outline(k);r_=np.random.RandomState(4)
        for i in range(9): a_=r_.rand()*6.28;q=44+r_.rand()*70+ph*7;x,y=cx+math.cos(a_)*q,cy+math.sin(a_)*q;ln=5+q*.08;(c.fill(line([(x,y),(x+math.cos(a_)*ln,y+math.sin(a_)*ln)],1.),2.4,0) if 0<x<255 and 0<y<127 and not k[int(y),int(x)] else None)
        F.append(c)
    return dict(f=F,pal=[[0x0C,0x00,0x31],[0x07,0x27,0x38],[0x0C,0x1C,0x3C]],weight=1+3*ell(96,42,28,28)+1.5*k,dith=.35)
@pic
def choir():
    """boss 4: nineteen days of men, one wall, one breath"""
    s=Sculpt();s.group(FLESH,k=.3,amp=.05,fr=2.6);s.box((0,0,-1.1),(4.2,2.4,.5),.3);H=[];r=np.random.RandomState(3)
    for (x,y,z,rx,ry,rz,sc,mo) in((0,-.05,.1,4,0,4,.98,1.),(-1.55,.62,-.2,10,24,18,.66,1.),(1.5,.72,-.2,8,-26,-16,.68,.8),(-1.7,-.75,-.2,-8,22,-24,.62,.9),(1.62,-.72,-.2,-10,-24,20,.64,1.),(-2.75,.05,-.4,0,34,8,.6,.7),(2.75,.02,-.4,0,-34,-6,.6,1.),(-.72,1.45,-.35,24,8,-10,.5,.8),(.85,-1.5,-.35,-20,-8,14,.5,.8)):
        s.push((x,y,z),(rx,ry,rz),sc);g0=s.g;head(s,frown=.3,mouth=mo,sad=1.,hair=None,neck=False,gaunt=.8,eyes=False,jaw=.95);H.append(s.M[-1]);s.pop()
    s.group(FLESH,k=.16,amp=.02,fr=4)
    for p in([(-3.4,1.5,-.4),(-2.2,1.25,.0),(-1.1,1.05,.1),(-.6,.75,.45)],[(3.4,-1.5,-.3),(2.2,-1.4,.1),(1.05,-1.1,.2),(.55,-.72,.5)],[(3.3,1.6,-.4),(2.3,1.35,0),(1.1,1.2,.2),(.45,.85,.6)],[(-3.3,-1.6,-.3),(-2.4,-1.4,.05),(-1.05,-1.25,.2),(-.5,-.8,.45)],[(-2.4,1.6,-.3),(-2.25,.4,.1),(-2.2,-1.5,-.2)],[(2.25,1.6,-.3),(2.2,.1,.15),(2.4,-1.5,-.2)]): s.path(p,.17,.09)
    L=[((-.7,1.3,1.1),W3(1.25)),((1.6,-1.1,.6),W3(.45),False,False)];sh=Shot(s,(0,0,7.6),(0,0,0),fov=22,lights=L);F=[]
    m=M(flesh=.42);m[SKIN]=(W3(.5),.2,14);m[DARK]=(W3(.002),)
    for ph in(0,1):
        o=sh.shade(m,amb=W3(.008));c=Pic();c.shot(sh,o,{SKIN:0,LIP:0,DARK:0,FLESH:1},g=.62,lift=.35)
        for i,(R_,T_,S_) in enumerate(H):
            for q in(1,-1):
                x,y=sh.proj(T_+R_@(np.array([q*.29,.02,.62])*S_));on=(i+ph)%3!=0;z=1.9*S_+.5;c.fill(ell(x,y,z*1.5,z),2 if on else 0,2,True);c.fill(ell(x,y,z*.7,z*.6),3 if on else 1,2,True)
        for x,y,l in((112,60,26),(144,60,34),(74,34,14),(182,30,20),(66,88,16)): c.drip(x,y,l+ph*3,0,1,2)
        F.append(c)
    return dict(f=F,pal=[[0x05,0x15,0x35],[0x04,0x14,0x25],[0x0C,0x2C,0x3C]],weight=1+2.5*ell(128,62,38,56),dith=.35)
@pic
def carry():
    """out of the throat, with her in his arms"""
    s=Sculpt();s.push((-.05,-.1,0),(0,6,0),1.);figure(s,dict(hip=(0,-.55,0),chest=(0,.25,0),sL=(-.72,.45,0),eL=(-.98,-.2,.3),hL=(-.4,-.38,.85),sR=(.72,.45,0),eR=(.98,-.2,.3),hR=(.45,-.38,.85),kL=(-.34,-1.35,.3),fL=(-.36,-2.2,.1),kR=(.34,-1.3,-.05),fR=(.42,-2.15,-.35)),w=1.05)
    s.push((0,1.2,.05),(16,-6,0),.44);helmet(s);s.push((0,.02,.02),(0,0,0),.86);head(s,gaunt=.4,frown=.3,sad=.5,jaw=1.05,hair=None,neck=False);fr=s.M[-1];s.pop();s.pop()
    # Vera across his arms: head hanging to the left, arm loose
    s.group(CLOTH,k=.14);s.path([(-.62,-.02,.82),(0,-.2,.95),(.55,-.18,.88)],.27,.25);s.path([(.55,-.18,.88),(1.25,.0,.9),(1.42,-.75,.8)],.2,.13);s.path([(.5,-.3,1.),(1.12,-.18,1.12),(1.24,-.95,1.05)],.2,.13);s.path([(-.55,-.12,1.0),(-.72,-.65,1.12),(-.66,-1.05,1.15)],.13,.09)
    s.group(SKIN);s.cap((-.66,-1.05,1.15),(-.64,-1.32,1.17),.085,.05);s.group(RUBBER,k=.05);s.cap((1.42,-.75,.8),(1.5,-1.,.95),.15,.12);s.cap((1.24,-.95,1.05),(1.32,-1.2,1.2),.15,.12)
    s.push((-1.02,.05,.92),(-46,-12,62),.31);head(s,age=0,fem=1.,hair='bob',jaw=.85,blink=1.,sad=.5,mouth=.2);f2=s.M[-1];s.pop();s.pop()
    L=[((-1.2,1.2,1.3),W3(1.35)),((1.5,.8,-1.),W3(1.6),False,False),((-1.6,.4,-.9),W3(1.3),False,False)];sh=Shot(s,(0,-.1,8),(0,.0,0),fov=22,lights=L);s.M.append(fr);al=face_marks(s,sh,sad=.6,brow=1.1,scar=True,stubble=.4);F=[]
    for ph in(0,1):
        c=Pic();q=np.hypot((XX-128)*.8,(YY-60)*1.);an=np.arctan2(YY-60,XX-128);rr=q+5*np.sin(an*5+1)+3*np.sin(an*9);d=np.log(np.maximum(rr,8)/8)*3.1;f=d-np.floor(d);l=np.where(f<.32,3.6-np.floor(d)*.32-f*2.2,1.3-np.floor(d)*.12);l=np.where(rr<62,4.3-ph*.3-rr*.046,l);c.fill(rect(0,0,256,128),np.clip(l,0,3),0)
        c.fill(YY>116+2*np.sin(XX/9),np.clip(1.6-np.abs(XX-128)/70,0,2),0)
        o=sh.shade(M(suit=.6,plate=1.),amb=W3(.01),alb=al);k=c.shot(sh,o,{SKIN:1,LIP:1,EYE:1,DARK:1,HAIR:1,CLOTH:1,SUIT:3,PLATE:3,RUBBER:3,LAMP:3},g=.55,lift=.35);c.outline(k)
        for x,y,ln in((97,72,14),(101,74,22)): c.drip(x,y,ln+ph*5,1,2,2)
        F.append(c)
    return dict(f=F,pal=[[0x0B,0x1C,0x3C],[0x06,0x16,0x36],[0x05,0x15,0x25]],weight=1+2.5*(ell(124,40,28,34)|ell(84,58,26,24)),dith=.35)
def birch(d,x,w,y1,lean,seed):
    r=np.random.RandomState(seed);X0=x+lean*(y1-YY)/y1;m=(np.abs(XX-X0)<w/2)&(YY<y1);d.fill(m,np.where(XX-X0<-w*.1,3,1.6),3)
    for y in range(3,y1-3,7): yy=y+r.randint(4);q=m&(YY>=yy)&(YY<yy+1+r.randint(2))&((XX-X0)*(1 if r.rand()>.5 else -1)>-w*.1);d.fill(q,0,3)
    for y in(8,24,40): 
        q=1 if r.rand()>.5 else -1;xx=x+lean*(y1-y)/y1;d.fill(line([(xx,y+8),(xx+q*12,y-3),(xx+q*20,y-5)],1.),1.4,3)
@pic
def yard():
    """their own yard under the ice of another world; the door stands in it alone"""
    F=[]
    for ph in(0,1):
        c=Pic();hz=78;c.fill(rect(0,0,256,hz+6),np.clip((YY-18)/60,0,.95),0)
        for i in range(7): r=46+i*24;q=np.abs(np.hypot((XX-128)*.86,(YY-108)*1.)-r)<(2.2+i*.3);c.fill(q&(YY<hz),np.where(YY<30,1.,1.6),0)     # ribs of the thing for a sky
        c.fill(line([(128,0),(128,20)],7),1.4,0)
        fl=((XX.astype(int)*5+YY.astype(int)*11+ph*37)%64<1)&(YY<hz);c.fill(fl,3,0,True)
        g=hz+5*np.sin(XX/38+.6)+3*np.sin(XX/13);n=noise(18,6,2,ax=3);snow=YY>g;c.fill(snow,np.clip(2.15-(YY-g)/34+(n-.5)*1.1+1.4*glow(128,96,24,2.4,sx=1.5),1,3),0);c.fill(snow&(YY<g+1.3),3,0)
        # log house
        hx=196;c.fill(poly((hx-34,60),(hx,34),(hx+38,60)),3,0);c.fill(poly((hx-28,60),(hx,41),(hx+31,60)),1,1);c.fill(rect(hx-28,60,hx+32,96),np.where((YY-60)%5<1,0,np.where((YY-60)%5<3,1.6,1)),1)
        for x in(hx-16,hx+10): c.fill(rect(x,66,x+13,80),3,1,True);c.fill(rect(x+6,66,x+7,80)|rect(x,72,x+13,73),0,1,True);c.fill(rect(x-1,65,x+14,66)|rect(x-1,80,x+14,81),2,1)
        c.fill(rect(hx+14,30,hx+20,46),1.5,1);c.fill(rect(hx+13,28,hx+21,31),3,0)
        for x,h in((hx-15,8),(hx+11,8)): c.fill(poly((x-3,93),(x+13,93),(x+18,106),(x-10,106)),2,1)
        c.fill(poly((hx-34,60),(hx,34),(hx+38,60),(hx+38,62),(hx,38),(hx-34,62)),3,0)
        birch(c,24,7,98,0,1);birch(c,56,5,90,0,2);birch(c,76,4,86,0,3);birch(c,248,5,92,0,4)
        # the door: exactly two blocks wide, so its greys stay its own
        c.fill(rect(112,30,144,100),1,3);c.fill(rect(112,30,144,32)|rect(112,30,114,100)|rect(142,30,144,100),3,3);c.fill(rect(116,35,140,100),0,3);c.fill(rect(117,36,139,99),np.where((XX==117)|(XX==129),3,np.where((YY-36)%16<1,0,2)),3);c.fill(rect(127,36,129,99),3 if ph==0 else 1,3,True)
        c.fill(ell(122.5,67,3,3)|ell(133.5,67,3,3),0,3);c.fill(rect(121,23,135,29),3 if ph==0 else 1,3,True)
        # him, small, and his tracks
        c.fill(ell(92,84,3.4,3.6),0,3);c.fill(rect(88,87,97,101)|rect(88,100,91,109)|rect(94,100,97,109),0,3);c.fill(line([(97,90),(100,99)],2)|line([(88,90),(85,98)],2),0,3);c.fill(line([(95,83),(96,86)],1)|rect(96,88,97,108),3,3);c.fill(rect(84,97,102,99),0,3)
        for i in range(7): c.fill(ell(86-i*6,111+i*2.6+(i%2)*2,1.8+i*.2,1.),0,0)
        F.append(c)
    return dict(f=F,pal=[[0x01,0x21,0x30],[0x07,0x17,0x38],[0x06,0x16,0x27]],dith=.4,weight=1+2*rect(80,20,152,112)+rect(156,26,238,96))
@pic
def ilya():
    """boss 5: the brother, the half that was kept"""
    F=[]
    for bl in(0,1):
        s=Sculpt();s.push((-.35,-.08,0),(5,20,-4),1.);head(s,gaunt=.35,age=.45,jaw=1.02,frown=.2,hair='crew',blink=.95*bl,mouth=.12);fr=s.M[-1]
        s.group(FLESH,k=.05,amp=.03,fr=5)
        for p in([(.2,.95,.55),(.42,.55,.78),(.62,.12,.62),(.6,-.4,.5)],[(.5,.85,.35),(.75,.4,.35),(.78,-.2,.25),(.5,-.85,.35)],[(.12,.55,.88),(.3,.35,.86),(.5,.32,.72)],[(.26,-.35,.92),(.42,-.5,.72),(.38,-.8,.66)],[(.75,.3,.3),(1.3,.7,.3),(1.7,.55,.6),(2.1,1.,.6)],[(.78,-.1,.25),(1.4,-.05,.4),(1.9,-.45,.7),(2.4,-.2,.7)],[(.6,-.8,.2),(1.2,-1.1,.4),(1.9,-1.0,.8),(2.3,-1.5,.6)],[(.4,1.0,.2),(.9,1.35,.2),(1.6,1.25,.4)]): s.path(p,.085,.045)
        s.group(SUIT,k=.12);s.tor((0,-1.62,-.25),.7,.24,rot=(8,0,0));s.cap((-.4,-2.1,-.3),(-2.,-2.6,-.5),.6,.7);s.cap((.4,-2.1,-.3),(2.,-2.6,-.5),.6,.7);s.pop()
        L=[((-1.2,1.,1.),W3(1.45)),((1.7,.2,-.4),W3(1.2),False,False)];sh=Shot(s,(0,-.05,7),(0,-.05,0),fov=19.5,lights=L);s.M.append(fr);X=s.local(sh.X);base=face_marks(s,sh,brow=1.1,crew=True,greying=0,iris=(.05,)*3,blink=bl)
        crack=.13+.07*np.sin(X[...,1]*9)+.05*np.sin(X[...,1]*23+1);dead=(X[...,0]>crack)&(X[...,2]>-.3)
        def alb(q,B):
            B=base(q,B);k=dead&((q.M==SKIN)|(q.M==LIP)|(q.M==HAIR));B[k]=.025;B[(np.abs(X[...,0]-crack)<.02)&(X[...,2]>0)&(q.M==SKIN)]=1.;e=(q.M==EYE)&dead;B[e]=1.;return B
        o=sh.shade(M(skin=1.25),amb=W3(.012),alb=alb);c=Pic();fl=(XX.astype(int)*3+YY.astype(int)*13+bl*21)%64<1;c.fill(fl,2,0,True)
        c.shot(sh,o,{SKIN:0,LIP:0,EYE:0,HAIR:0,DARK:0,SUIT:3,FLESH:1},g=.52);m=sh.M[1::2,1::2];dd=dead[1::2,1::2]&((m==SKIN)|(m==LIP)|(m==HAIR)|(m==EYE));c.P[dd]=1
        ex,ey=sh.proj(fr[1]+fr[0]@np.array([.29,.03,.74]));c.fill(ell(ex,ey,5.5,1.2 if bl else 4),3,2,True);c.fill(ell(ex,ey,8,1. if bl else 6)&~ell(ex,ey,5.5,1.2 if bl else 4),2,2,True);F.append(c)
    return dict(f=F,pal=[[0x0C,0x21,0x30],[0x04,0x15,0x25],[0x07,0x27,0x38]],weight=1+3*ell(112,60,48,56),dith=.3)
@pic
def brothers():
    """forehead to forehead; the barrel is between them"""
    s=Sculpt();s.push((-1.16,.16,0),(9,80,2),1.);head(s,gaunt=.4,jaw=1.08,sad=.9,blink=.9,hair='crew');f1=s.M[-1];s.group(CLOTH,k=.1);s.tor((0,-1.62,-.25),.72,.26);s.ell((0,-2.4,-.4),(1.6,.6,.9));s.pop()
    s.push((1.16,.16,0),(9,-80,-2),1.);head(s,gaunt=.35,jaw=1.02,sad=.6,blink=.9,hair='crew');f2=s.M[-1];s.group(FLESH,k=.05,amp=.03,fr=5);[s.path(p,.09,.04) for p in([(.6,.8,.35),(.78,.3,.2),(.75,-.3,.2),(.45,-.9,.3)],[(.45,1.,.1),(.8,.6,-.3),(.8,-.1,-.5),(.5,-.9,-.5)],[(.7,.4,-.6),(.9,1.,-1.1),(.7,1.3,-1.7)],[(.7,-.2,-.7),(.9,-.1,-1.4),(.7,.3,-1.9)])]
    s.group(SUIT,k=.1);s.tor((0,-1.62,-.25),.72,.26);s.ell((0,-2.4,-.4),(1.6,.6,.9));s.pop()
    s.push((.75,-1.12,1.0),(0,0,62),.62);hand(s,SKIN,curl=(26,30,60,60),thumb=20,missing=(2,3),flip=-1) if 0 else None;s.pop()
    L=[((0,.75,1.15),W3(1.35)),((0,.5,-1.2),W3(.9),False,False)];sh=Shot(s,(0,-.05,7.4),(0,-.05,0),fov=20,lights=L);X=sh.X[...,0];s.M.append(f1);a1=face_marks(s,sh,brow=1.2,sad=.8,scar=True,crew=True,stubble=.4);s.pop();s.M.append(f2);a2=face_marks(s,sh,brow=1.1,sad=.6,crew=True,greying=0);s.pop()
    alb=lambda q,B:np.where((X<0)[...,None],a1(q,B.copy()),a2(q,B.copy()));F=[]
    for fl in(0,1):
        sh.lights=[(L[0][0],W3(1.35 if not fl else .1)),(L[1][0],W3(1.),False,False)];o=sh.shade(M(),amb=W3(.012 if not fl else .0),alb=alb);c=Pic();c.fill(rect(0,0,256,128),np.clip(3.6-np.hypot(XX-128,(YY-112)*1.1)/26,0,3) if fl else 0,2)
        k=c.shot(sh,o,{SKIN:0,LIP:0,EYE:0,HAIR:0,DARK:0,CLOTH:0,SUIT:1,FLESH:1});r=k&(XX>=128)&(c.P==0);c.P[r]=1
        b=rect(121,100,135,128);c.fill(rect(119,97,137,128),0,3);c.fill(b,np.choose(np.clip((XX-121)//3,0,4).astype(int),[1,3,2,1,.6]) if not fl else .8,3);c.fill(rect(119,98,137,103),2 if not fl else 1,3);c.fill(rect(121,98,124,103),3,3)
        if fl: c.fill(poly((124,97),(110,76),(121,82),(126,50),(131,82),(146,74),(132,97)),3,2,True)
        else: [c.drip(x,y,l,0,1,2) for x,y,l in((96,66,14),(90,84,9))]
        F.append(c)
    return dict(f=F,pal=[[0x07,0x17,0x37],[0x0C,0x1C,0x31],[0x06,0x27,0x38]],weight=1+2.5*ell(128,52,92,54),dith=.3,force={**{(r,7):0 for r in range(6)},**{(r,8):1 for r in range(6)},(6,7):3,(6,8):3,(7,7):3,(7,8):3})
@pic
def lastdoor():
    """the same gap, from the same side; this time he is the one inside, and he is calm"""
    s=Sculpt();s.push((0,.02,-1.15),(3,-5,2),.98);head(s,gaunt=.4,age=.9,frown=.0,sad=.35,jaw=1.06,hair='crew');fr=s.M[-1];s.group(RUBBER,k=.03);s.tor((0,-1.35,-.08),.9,.2);s.group(PLATE,k=.05);s.ell((0,-2.2,-.2),(1.6,.8,.9));s.pop()
    for q in(1,-1):
        s.group(STEEL,k=.02);s.box((q*1.96,0,.25),(1.25,3,.42),.12);s.group(STEEL);s.box((q*1.62,0,.72),(.3,3,.1),.05);s.group(STEEL);s.box((q*2.66,0,.72),(.4,3,.14),.05)
        for y in(-1.15,-.1,.95): s.group(STEEL,k=.02);s.cyl((q*1.62,y,.86),.12,.07,.04,rot=(90,0,0))
    # his glove on the edge: two fingers and two steel stumps
    s.group(RUBBER,k=.03);y0=-.42
    for i in range(4):
        yy=y0-(i-1.5)*.25;e=(.4,.46)[i%2]
        if i<2: s.cap((-.66,yy,.1),(-.66,yy,.76),.12,.12);s.cap((-.66,yy,.78),(-.66-e*.6,yy-.02,.86),.12,.115);s.cap((-.66-e*.6,yy-.02,.86),(-.66-e*1.15,yy-.05,.78),.115,.09)
        else: s.cap((-.66,yy,.1),(-.66,yy,.7),.12,.12);s.ball((-.66,yy,.8),.1,mat=PLATE,k=.01)
    s.cap((-.6,y0,.05),(-.2,y0-.5,-.9),.26,.24,k=.1)
    L=[((-.55,1.2,2.6),W3(1.35)),((.4,.9,-3.5),W3(7.),True,False,2.4),((-2.5,3.,3.),W3(.4))];sh=Shot(s,(0,0,6.4),(0,0,0),fov=24,lights=L);s.M.append(fr);m=M(skin=1.1);m[RUBBER]=(W3(.35),.2,10);al=face_marks(s,sh,scar=True,stubble=.42,crew=True,sad=.3,brow=1.2);F=[]
    for t in(0,1):
        o=sh.shade(m,amb=W3(.02),alb=al);c=Pic();c.fill(rect(80,0,176,128),np.clip(3.9-np.hypot((XX-128)*.9,YY-50)/22,0,3),2);r=np.random.RandomState(9)
        for i in range(9): x=90+i*9;yb=6+r.randint(26)+t*(2 if i%2 else -2);c.fill(line([(x,0),(x+r.randint(-4,5),yb*.5),(x+r.randint(-3,4),yb)],1.6),0,2)
        c.shot(sh,o,{SKIN:0,LIP:0,EYE:0,HAIR:0,DARK:0,STEEL:1,RUBBER:3,PLATE:3},gain=1.2,lift=.6);m1=sh.M[1::2,1::2];n=noise(9,4);st=m1==STEEL;c.L[st]=np.clip(c.L[st]*1.1-.35*np.abs(XX[st]-128)/128-(n[st]>.66)*.7,0,3)
        F.append(c)
    return dict(f=F,pal=[[0x07,0x17,0x37],[0x0C,0x00,0x10],[0x01,0x21,0x30]],weight=1+2.5*rect(76,0,176,128),dith=.3)
@pic
def ascent():
    """one ship up, one moon breaking"""
    F=[]
    for ph in(0,1):
        c=Pic();c.stars(60,12);sx,sy=214,26
        for q0 in(False,True):
            d=np.hypot(XX-sx,((YY-sy)+(XX-sx)*.3)/.24);f=((YY-sy)+(XX-sx)*.3)>0;l=np.where(d<34,0,np.where(d<44,1.7,np.where(d<47,0,np.where(d<58,2.4,0))));c.fill((l>0)&(f==q0),l,0)
            if not q0: u,v=(XX-sx)/21,(YY-sy)/20;m=u*u+v*v<1;c.fill(m,np.clip(2.6*np.clip(-.8*u+.3*v+.35,0,1)+.35*np.sin(v*9+u*3)*(u<.4),0,3),0)
        cx,cy,R=104,214,150;r=np.hypot(XX-cx,YY-cy);m=r<R;n=noise(22,41,4);dp=(R-r);c.fill(m,np.clip(2.5-dp/26+(n-.5)*2.6,0,2.4),1);c.fill(m&(dp<2),3,1);c.fill((r>=R)&(r<R+3.5),1,1)
        # cracks full of fire, running from the wound
        ox,oy=112,82;rg=np.random.RandomState(6);cr=np.zeros((H,W),bool);hot=np.zeros((H,W),bool)
        for a0 in(18,48,80,112,146,170,200):
            x,y=ox,oy;a_=math.radians(a0);pts=[(x,y)]
            for k in range(8): a_+=rg.normal()*.45;x+=math.cos(a_)*13;y+=math.sin(a_)*6.5+1;pts.append((x,y))
            cr|=line(pts,4.2);hot|=line(pts[:6+ph],1.8)
        c.fill(cr&m,1.5,2);c.fill(hot&m,3,2,True)
        g=np.clip(3.9-np.hypot((XX-ox)*.62,(YY-oy)*1.15)/9+(n-.5)*2.2+ph*.4,0,3);c.fill((g>.6)&(YY<oy+16),g,2)
        # plume column and debris
        for x,y,z in((86,52,2.4),(140,46,3),(100,34,1.8),(150,64,2),(70,64,2),(126,30,1.5)): y-=ph*3;x+=ph*(1 if x>112 else -1);c.fill(poly((x-z,y),(x,y-z),(x+z*1.3,y-z*.3),(x+z*.4,y+z)),2,1);c.fill(rect(int(x),int(y)-1,int(x)+1,int(y)),3,1)
        # the ship, going up and left
        P=lambda *q:[(44+u*1.5+v*.7,40+v*1.5-u*1.05) for u,v in q]
        c.fill(line([(50,46),(84,72)],5+ph),1,2);c.fill(line([(50,46),(72,62)],3.2),2,2);c.fill(line([(50,46),(62,54)],2),3,2,True)
        for q,l in(([(26,24),(33,25),(54,40),(56,49),(47,48),(29,33)],1.7),([(26,24),(33,25),(54,40),(50,42),(30,29)],3),([(40,30),(58,26),(62,30),(50,38)],1.2),([(35,38),(36,54),(41,55),(47,48)],1)): c.fill(poly(*q),l,3)
        c.fill(poly((29,27),(33,27),(37,31),(33,31)),0,3);F.append(c)
    return dict(f=F,pal=[[0x07,0x17,0x37],[0x0C,0x00,0x31],[0x06,0x16,0x38]],dith=.35,weight=1+2.5*rect(20,18,80,66))
@pic
def dead():
    """helmet on the grating, the window broken, the eye still open"""
    s=Sculpt();s.group(CLOTH);s.add(PLN,(0,-1.12,0),());s.push((.2,-.02,0),(-12,26,74),1.);helmet(s);s.push((0,.02,.02),(-4,6,4),.86);head(s,gaunt=.6,frown=0,sad=.3,mouth=.35,jaw=1.05,hair=None,neck=False);fr=s.M[-1];s.pop();HM=s.M[-1];s.pop()
    s.group(PLATE,k=.08);s.ell((-2.6,-.9,-1.),(.9,.8,.9));s.group(SUIT,k=.1);s.cap((-2.4,-.9,-.6),(-3.4,-1.,.6),.36,.28);s.push((2.55,-.98,.75),(-82,40,20),.6);hand(s,RUBBER,curl=(25,40,80,80),thumb=20,missing=(2,3),stump=STEEL,fat=1.15);s.pop()
    L=[((-.7,1.7,.9),W3(1.4)),((1.8,.6,-.8),W3(1.),False,False)];sh=Shot(s,(0,.35,7.),(0,-.18,0),fov=24,lights=L);s.M.append(fr);x,z=sh.X[...,0],sh.X[...,2];al=face_marks(s,sh,scar=True,stubble=.4,brow=1.2);F=[]
    G=sum(np.sin(x*a_+z*b_+p)/(1+i*.4) for i,(a_,b_,p) in enumerate(((1.7,2.3,.4),(-2.9,3.1,2.),(5.1,-3.7,1.),(7.9,6.1,4.))));pool=((x-.5)/2.3)**2+((z-.75)/1.35)**2+.14*G
    m=M(suit=.5);m[RUBBER]=(W3(.4),.2,10)
    for g in(1.,.3):
        def alb(q,B):
            B=al(q,B);f=q.M==CLOTH;B[f]=.004;B[f&((np.abs((x*1.4+20)%1-.5)<.07)|(np.abs((z*1.4+20)%1-.5)<.07))]=.09;B[f&(pool<1)]=.3;return B
        sh.lights=[(L[0][0],W3(1.4*g)),L[1]];N=sh.N.copy();wt=(sh.M==CLOTH)&(pool<.93);N[wt,0]+=.1*np.sin(x[wt]*6+z[wt]*9);o=sh.shade(m,amb=W3(.012),alb=alb,bump=N);Hh=np.array([-.45,1.3,1.6]);o[wt]+=(np.clip((N[wt]*(Hh/np.linalg.norm(Hh))).sum(-1),0,1)**70*g)[:,None]
        c=Pic();c.shot(sh,o,{SKIN:0,LIP:0,EYE:0,DARK:0,PLATE:3,RUBBER:2,SUIT:2,STEEL:3,LAMP:3,CLOTH:2});c.P[(pool<1.02)[1::2,1::2]&(sh.M[1::2,1::2]==CLOTH)]=1
        R_,T_,S_=HM;w=lambda u,v:sh.proj(T_+R_@(np.array([u,v,.92])*S_));o0=(.28,.2)
        for u,v in((.75,.42),(.52,.82),(-.05,.86),(-.55,.55),(.1,-.75),(.72,-.35)): p=[w(*o0),w((o0[0]+u)/2+.06,(o0[1]+v)/2-.05),w(u,v)];c.fill(line(p,1.),3,3)
        F.append(c)
    return dict(f=F,pal=[[0x07,0x17,0x37],[0x06,0x16,0x26],[0x0C,0x1C,0x31]],weight=1+2.5*ell(134,58,56,48),dith=.3)
GATES=[('01',[[0x0C,0x00,0x31],[0x07,0x27,0x38],[0x2D,0x0C,0x00]]),('02',[[0x08,0x18,0x39],[0x06,0x16,0x27],[0x09,0x19,0x29]]),('03',[[0x07,0x17,0x37],[0x06,0x16,0x38],[0x06,0x07,0x17]]),('04',[[0x04,0x15,0x35],[0x0C,0x2C,0x3C],[0x05,0x14,0x25]]),('05',[[0x01,0x21,0x30],[0x05,0x25,0x35],[0x0C,0x1C,0x31]])]
@pic
def gate():
    """the way down; one drawing, five palettes (GATES)"""
    F=[]
    for ph in(0,1):
        c=Pic();n=noise(10,51,3);cx=128
        for i in range(5):
            f=(i/5)**1.0;w,h_=128-i*9,64-i*5;c.fill(rect(cx-w,64-h_-2,cx+w,64+h_+2),(1.9,.5,1.4,.4,1.)[i]+(n-.5)*1.1,2);c.fill(rect(cx-w,64-h_-2,cx+w,64-h_-1)|rect(cx-w,64-h_-2,cx-w+1,64+h_+2),2.4,2)
        c.fill(rect(72,18,184,128),0,2);c.fill(rect(76,22,180,128),1.7+(n-.5)*1.4-(YY-60)/90,0)
        for q,x0,x1 in((1,76,127),(-1,129,180)):
            c.fill(rect(x0,22,x1,24)|rect(x0,22,x0+2,128),3,0)
            for y in(30,62,94): c.fill(rect(x0+7,y,x1-7,y+26),.7+(n-.5)*.9,0);c.fill(rect(x0+7,y+25,x1-7,y+26)|rect(x1-8,y,x1-7,y+26),2.6,0);c.fill(rect(x0+7,y,x1-7,y+1)|rect(x0+7,y,x0+8,y+26),0,0)
            for y in(27,59,91,123): c.fill(ell(x0+4,y,1.6,1.6)|ell(x1-4,y,1.6,1.6),3,0)
        c.fill(rect(127,22,129,128),0,0)
        r=np.hypot(XX+.5-128,YY+.5-72);an=np.arctan2(YY+.5-72,XX+.5-128);c.fill((r<25),0,0);c.fill((r<24)&(r>17),2.-(YY-72)/18,0);c.fill((r<18)&(np.abs(((an/(2*np.pi)*3+.25)%1)-.5)<.07*18/np.maximum(r,3)),2.2,0);c.fill(r<6.5,2.5,0);c.fill(r<3.2,3 if ph==0 else 1,1,True)
        for i in range(8): a_=i*math.pi/4+.39;c.fill(ell(128+math.cos(a_)*20.5,72+math.sin(a_)*20.5,1.3,1.3),0,0)
        for q in(1,-1): x=128+q*66;c.fill(rect(x-7,30,x+7,56),0,1);c.fill(rect(x-5,32,x+5,54),3 if ph==0 else 1,1,True);[c.fill(rect(x-7,y,x+7,y+1),0,1,True) for y in(38,43,48)]
        c.fill(rect(88,3,168,16),0,1);c.fill(rect(88,3,168,4)|rect(88,15,168,16)|rect(88,3,89,16)|rect(167,3,168,16),2 if ph==0 else 1,1,True)
        for x in range(76,180,8): c.fill(poly((x,120),(x+4,120),(x+1,128),(x-3,128))&(XX>=76)&(np.abs(XX-128)>1),3,1,True)
        F.append(c)
    return dict(f=F,pal=GATES[0][1],dith=.3,weight=1+rect(76,20,180,100))
def build(keys):
    R={};os.makedirs(os.path.join(HERE,'out'),exist_ok=True)
    for k in keys:
        d=A[k]();f=d['f'];r=convert([p.L for p in f],d['pal'],f[0].P,d.get('dith',.3),d.get('weight'),d.get('force'),f[0].x|f[-1].x);check(r);R[k]=r
        if k=='gate':                  # one set of tiles, a palette set per location
            r['pals']={n:[sorted(q,key=lambda c:LAB[c][0]) for q in p]+[r['pal'][3]] for n,p in GATES}
            for q in r['pals'].values(): check({**r,'pal':q})
        print(f"{k:10} tiles {r['before']:4} -> {len(r['tiles'])}, phases {len(r['prev'])}",flush=True)
    return R
def render(r,m,pal):
    i=np.stack(r['tiles'])[m].transpose(0,2,1,3).reshape(128,256);return Image.fromarray(P2C[np.array([[0x0F]+p for p in pal])[np.kron(r['att'],np.ones((16,16),int)),i]].astype(np.uint8))
def publish(R):
    """out/*.png = the whole NES screen with its caption, out/sheet.png, scenes.pkl"""
    from script import SCENES
    for f in os.listdir(os.path.join(HERE,'out')): os.remove(os.path.join(HERE,'out',f))
    names=list(R);shots=[]
    for s in SCENES:
        r=R[s['pic']];pal=r['pals'][s['pal']] if 'pal' in s else r['pal'];ms=r['phases'] or [r['map']]
        for i,m in enumerate(ms):
            q=screen(render(r,m,pal),s['text']);q.save(os.path.join(HERE,'out',f"{s['n']:02}_{s['key']}"+(f'_{i}' if i else '')+'.png'))
            if i==0: shots.append(q)
    n=len(shots);C=5;o=Image.new('RGB',(C*260+4,((n+C-1)//C)*216+4),(46,46,60))
    for i,q in enumerate(shots): o.paste(q.crop((0,16,256,228)),(4+i%C*260,4+i//C*216))
    o.save(os.path.join(HERE,'out','sheet.png'))
    P={}
    for k,r in R.items():
        d=dict(tiles=r['tiles'],map=r['map'].astype(np.uint8),att=r['att'].astype(np.uint8),pal=[[int(c) for c in p] for p in r['pal']],phases=[m.astype(np.uint8) for m in r['phases']])
        d['diff']=[[(int(y),int(x),int(m[y,x])) for y,x in zip(*np.where(m!=r['map']))] for m in r['phases']]
        if 'pals' in r: d['pals']=r['pals']
        P[k]=d
    pickle.dump(P,open(os.path.join(HERE,'scenes.pkl'),'wb'));print('pictures',len(P),'tiles',sum(len(p['tiles']) for p in P.values()))
if __name__=='__main__':
    K=sys.argv[1:] or list(A);R=build(K)
    if len(sys.argv)==1: publish(R)
    else:                               # preview only: every phase, no files in the project
        T=[(k,i) for k in K for i in range(len(R[k]['prev']))];n=len(T);z=4 if n==1 else 2;o=Image.new('RGB',(256*z*min(n,2),128*z*((n+1)//2)))
        for j,(k,i) in enumerate(T): o.paste(R[k]['prev'][i].resize((256*z,128*z),0),(j%2*256*z,j//2*128*z))
        import tempfile;o.save(os.path.join(tempfile.gettempdir(),'noom_view.png'))
