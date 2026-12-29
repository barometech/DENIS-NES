"""Anatomy for the stills: heads, hands, the landing suit. Built from sdf solids; all shapes are our own."""
import numpy as np, math
from sdf import *
SKIN,EYE,HAIR,LIP,SUIT,PLATE,RUBBER,GLASS,STEEL,DARK,LAMP,BLOOD,CLOTH,BONE,FLESH,TOOTH=range(1,17)
def mir(f):
    for s in (1,-1): f(s)
def head(s,age=1.,jaw=1.,fem=0.,blink=0.,frown=0.,mouth=0.,hair='crew',gaunt=0.,sad=0.,look=(0,0),eyes=True,skin=SKIN,lidlow=0.,neck=True):
    """y up, z to the viewer; chin -1.15, crown 1.2. blink 0..1, mouth 0..1 open"""
    s.group(skin,k=.12)
    s.ell((0,.36,-.18),(.77-.03*fem,.84-.05*fem,.92-.04*fem));s.ell((0,-.15,.16),(.6-.03*fem,.82,.62));mj=mouth*.22
    def side(q):
        s.cap((q*.56*jaw,-.38,-.02),(q*.2*jaw,-.96-mj+.05*fem,.44),.19,.15);s.ell((q*.43,-.13,.46),(.22,.13+.02*fem,.2),k=.14)
        s.cap((q*.1,.2-frown*.09+sad*.05,.77),(q*.5,.24+.03*fem-sad*.07+frown*.03,.55),.1-.04*fem,.09-.03*fem,k=.12);s.ell((q*.8,.0,-.12),(.07,.24,.15),rot=(0,q*20,0),k=.05)
    mir(side)
    s.ell((0,-.99-mj+.07*fem,.52),(.2*jaw,.15,.16),k=.16);s.ell((0,-.6-mj*.3,.6),(.27,.2,.2),k=.16)
    if neck: s.cap((0,-.6,-.22),(0,-2.,-.35),.43-.08*fem,.5-.1*fem,k=.12)
    mir(lambda q:s.ell((q*.29,.03,.8),(.2,.125,.17),op=1,k=.12))                # sockets
    if gaunt: mir(lambda q:s.ell((q*.52,-.5,.5),(.12,.24,.14),op=1,k=.25*gaunt))
    s.cap((0,.14,.76),(0,-.2,.97),.065,.085-.015*fem,k=.08);s.ell((0,-.27,.98),(.105-.02*fem,.09,.11),k=.07);mir(lambda q:s.ell((q*.105,-.31,.87),(.07,.065,.09),k=.05))
    mir(lambda q:s.ell((q*.055,-.375,.95),(.035,.025,.05),op=1,k=.02))
    if age>.3: mir(lambda q:s.cap((q*.19,-.34,.88),(q*.35,-.66,.66),.018*age,.012,op=1,k=.09))
    if frown>0: mir(lambda q:s.cap((q*.045,.16,.88),(q*.07,.34,.85),.016*frown,.01,op=1,k=.05))
    if age>.6: s.cap((-.3,.52,.74),(.3,.52,.74),.012,.012,op=1,k=.05);s.cap((-.26,.66,.68),(.26,.66,.68),.012,.012,op=1,k=.05)
    # mouth
    w=.21-.03*fem;y=-.6
    if mouth>.05: s.ell((0,y-mj*.55,.82),(w*.8,.03+mj*.55,.2),op=1,k=.04,mat=DARK)
    else: s.path([(-w,y-.02-sad*.03,.74),(-w*.4,y+.005,.84),(0,y-.005,.86),(w*.4,y+.005,.84),(w,y-.02-sad*.03,.74)],.02,op=1,k=.025,mat=DARK)
    s.group(LIP,k=.05);s.path([(-w*.8,y+.015,.76),(-w*.3,y+.055,.825),(0,y+.045,.835),(w*.3,y+.055,.825),(w*.8,y+.015,.76)],.032+.012*fem);s.path([(-w*.65,y-.06-mj*1.1,.755),(0,y-.085-mj*1.1,.82),(w*.65,y-.06-mj*1.1,.755)],.04+.012*fem)
    if eyes:
        for q in (1,-1):
            c=(q*.29,.03,.585);s.group(EYE);s.ball(c,.155)
            s.group(skin);s.ball(c,.18);tilt=q*(3-15*sad+15*frown);up=.05-frown*.03+.012*fem-blink*.16;s.cut((c[0],c[1]+up,c[2]),(math.sin(math.radians(tilt)),-1,0))
            s.group(skin);s.ball(c,.175);s.cut((c[0],c[1]-.055+.018*frown+lidlow+blink*.02,c[2]),(0,1,0))
    if hair=='crew': s.group(HAIR,amp=.012,fr=16);s.ell((0,.4,-.2),(.785,.835,.925));s.cut((0,.74,.5),(0,-.8,.62))
    if hair=='bob':
        s.group(HAIR,k=.1,amp=.012,fr=7);s.ell((0,.44,-.26),(.88,.88,.98));s.ell((0,-.1,-.62),(.78,.8,.45))
        mir(lambda q:s.path([(q*.74,.5,.2),(q*.84,-.1,.22),(q*.74,-.72,.32)],.2,.11))
        s.ell((0,-.42,1.05),(.6,.98,.86),op=1,k=.04)
        for x0,x1,y1 in((-.05,-.6,.12),(-.02,-.36,.3),(.02,-.1,.36),(.1,.22,.38),(.16,.5,.26),(.2,.66,.05)): s.cap((x0,1.0,.5),(x1,y1+.14,.72-abs(x1)*.5),.15,.045,k=.05)
def face_marks(s,shot,scar=False,stubble=0.,crew=False,brow=1.,iris=(.05,.05,.05),look=(0,0),greying=.5,fem=0,frown=0.,sad=0.,blink=0):
    """albedo pass: brows, iris, stubble, scar in the head frame -> callable for Shot.shade"""
    X=s.local(shot.X);x,y,z=X[...,0],X[...,1],X[...,2]
    def alb(sh,B):
        k=sh.M==SKIN;f=k&(z>.2)
        for q in(1,-1):
            # brow: tapered band above the socket
            t=(x*q-.1)/.42;yy=.235+.05*np.sin(np.clip(t,0,1)*2.6)+(t-.55)*(.13*frown-.14*sad);b=f&(t>0)&(t<1)&(np.abs(y-yy)<(.05-.025*np.clip(t,0,1))*brow);B[b]=B[b]*.12
            e=sh.M==EYE;dx,dy=x-(q*.29+look[0]*.07),y-(.03+look[1]*.05);r=np.hypot(dx,dy);B[e&(r<.078)&(z>.6)]=iris;B[e&(r<.036)&(z>.6)]=(.01,.01,.01)
            if blink: ex=x-q*.29;yl=-.055+ex*ex*2.2;so=(k|e)&(z>.45)&(np.abs(ex)<.17);B[so&(y>yl)&(y<yl+.16-ex*ex*3)]*=.38;B[so&(np.abs(y-yl)<.02)]=.004
        h=sh.M==HAIR
        if h.any(): g=np.sin(x*61+np.sin(y*23)*2)*np.sin(z*53+y*31);B[h]*=(.55+1.3*(g[h]>.1)+greying*2.2*((y[h]<.55)&(g[h]>-.2)))[:,None]
        if crew: d=(y-.74)*.8-(z-.5)*.62;gg=np.sin(x*70+y*31)*np.sin(z*57+x*17);m=k&(d>-.09)&(gg>-.2-d*8)&(z>-.2);B[m]*=.3
        if stubble: m=f&(y<-.42)&(z<.8);B[m]*=(1-stubble);m=f&(y>-.5)&(y<-.42)&(np.abs(x)<.26)&(z>.7);B[m]*=(1-stubble)
        if scar: d=np.abs(x-(-.36-(y-.1)*.28));m=f&(y<.42)&(y>-.5)&(d<.022)&(np.abs(y-.03)>.1);B[m]=(1.,.62,.5);m=f&(y<.42)&(y>-.5)&(d>=.022)&(d<.05)&(x>-.36-(y-.1)*.28);B[m]*=.45
        return B
    return alb

def hand(s,mat=SKIN,curl=(20,20,20,20),thumb=30,spread=5,missing=(),wrist=True,fat=1.,flip=1,stump=None):
    """palm in xy, fingers +y, palm faces +z, length about 2; curl per finger; missing: finger numbers 0 index .. 3 little"""
    s.group(mat,k=.09);s.box((0,.0,0),(.4,.46,.15),.14);s.ell((-.24*flip,-.15,.1),(.2,.32,.16));s.ell((.25*flip,-.18,.08),(.15,.3,.13))
    if wrist: s.cap((0,-.3,0),(0,-1.6,-.05),.26*fat,.34*fat)
    for i,l in enumerate((.92,1.,.93,.74)):
        x=(-.31+i*.205)*flip;a=math.radians((i-1.4)*spread*flip);p=np.array([x,.42-abs(i-1.2)*.035,.0]);t=0.;r=(.105-.01*(i==3))*fat
        if i in missing: s.cap(p,p+np.array([0,.17,.02]),r,r*.95,k=.05);(s.ball(p+np.array([0,.2,.03]),r*.8,k=.02,mat=stump) if stump else None);continue
        for j,m in enumerate((.42,.29,.22)):
            t+=math.radians(curl[i])*(.8,1.1,.8)[j];q=p+l*m*np.array([math.sin(a)*math.cos(t),math.cos(a)*math.cos(t),math.sin(t)]);s.cap(p,q,r*(1-.07*j),r*(.94-.07*j),k=.035);p=q
    t=math.radians(thumb);p=np.array([-.32*flip,-.22,.08])
    for j,m in enumerate((.36,.3,.24)): a=math.radians(50-j*14);q=p+m*np.array([-math.sin(a)*flip*math.cos(t),math.cos(a),math.sin(t)]);s.cap(p,q,.125*fat-.01*j,.12*fat-.012*j,k=.05);p=q
def helmet(s,mat=PLATE,crest=True):
    """landing helmet: hard shell, wide oval window with the face behind it, two temple lamps, crest ridge"""
    s.group(mat,k=.04);s.ell((0,.22,-.1),(1.2,1.3,1.22));s.ell((0,.22,-.1),(1.08,1.18,1.1),op=1);s.ell((0,.02,1.15),(.86,.92,.95),op=1,k=.05);s.cut((0,-1.12,0),(0,-1,0),k=.05)
    s.group(mat,k=.03);s.box((0,1.45,-.15),(.13,.14,.75),.06) if crest else None;mir(lambda q:s.cyl((q*1.2,.15,-.05),.34,.12,.04,rot=(0,0,90)))
    s.group(LAMP);mir(lambda q:s.cap((q*1.12,.86,.42),(q*1.13,.87,.66),.13,.15))
    s.group(RUBBER,k=.03);s.tor((0,-1.15,-.08),.86,.2);s.tor((0,-1.42,-.08),1.0,.17)
def figure(s,j,w=1.,suit=SUIT,plate=PLATE,armor=True):
    """suited body from joints: hip chest sL eL hL sR eR hR kL fL kR fR (L = viewer left)"""
    s.group(suit,k=.18*w);J={k:np.array(v,float) for k,v in j.items()}
    s.cap(J['hip'],J['chest'],.42*w,.56*w);
    for a in 'LR':
        s.cap(J['chest'],J['s'+a],.42*w,.3*w);s.cap(J['s'+a],J['e'+a],.27*w,.21*w);s.cap(J['e'+a],J['h'+a],.21*w,.17*w);s.cap(J['hip'],J['k'+a],.36*w,.25*w);s.cap(J['k'+a],J['f'+a],.25*w,.2*w);f=J['f'+a];s.cap(f+[0,-.05,-.05],f+[0,-.1,.3*w],.2*w,.18*w,k=.08)
    if armor:
        s.group(plate,k=.05)
        for a in 'LR': s.ell(J['s'+a]+[0,.06,.02],(.36*w,.32*w,.36*w));s.ell(J['k'+a]+[0,0,.1*w],(.24*w,.28*w,.2*w));m=J['e'+a]*.45+J['h'+a]*.55;s.cap(m,m*.7+J['h'+a]*.3,.23*w,.22*w)
        c=J['chest'];s.box(c+[0,-.05,.38*w],(.42*w,.36*w,.16*w),.1);s.box(J['hip']+[0,.1,.05],(.46*w,.12*w,.42*w),.06)
