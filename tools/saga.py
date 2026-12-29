"""The story in the ROM: 23 painted pictures with 1-3 phases each, Russian captions, cards. Everything a scene needs sits in one 8K bank."""
import os,sys,pickle,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'../story2')]
import gfx,string; _c=gfx.CH; gfx.CH=string.printable; import script as Q; gfx.CH=_c      # its own check is for the English text
from gfx import enc,rle2
from font import CH,CHX,FULL,glyph
POSS,SPOS,TROO,SARG,HEAD,FATT,CYBR=range(7); PAL=[0,1,2,3,2,0,1]; WALK,ATTACK,DIE,DEAD,IDLE,THREAT=range(6)
def act(k,anim,size,x,foot,speed=0,delay=0): return [k,anim,size,x&255,(x>>8)&255,speed&255,foot,delay,PAL[k]]
RU=dict(p1=['ТИТАН. ТЮРЬМА ОСТРОГ.','СЕМЬ ЛЕТ НАЗАД','Я ЗАКРЫЛ ЗДЕСЬ ДВЕРЬ.'],p2=['ЗА НЕЙ ОСТАЛОСЬ ДВАДЦАТЬ ТРИ.','МОЕ ОТДЕЛЕНИЕ. МОЙ БРАТ ДЕНИС.','МНЕ ОНА ОТРУБИЛА ДВА ПАЛЬЦА.'],
 p3=['СЕГОДНЯ ОСТРОГ СНОВА НА СВЯЗИ.','ДЕВУШКА. НАЗВАЛА ИМЯ: ВЕРА.','У ДЕНИСА ЕСТЬ ДОЧЬ.'],p4=['СТАРШИНА МАТВЕЙ КРЕЧЕТ.','ТРИ ПАЛЬЦА. СТРЕЛЯЮ МЕДЛЕННО.','НЕ ПРОМАХИВАЮСЬ.'],
 g1=['БЛОК КАМЕР ЗАПЕЧАТАН.','ИДИ ЧЕРЕЗ СТЕНУ.'],b1=['ЗДЕСЬ КОМАНДОВАЛ МАЙОР САБУРОВ','ПРИКАЗ ЗАКРЫТЬ ДВЕРЬ ОТДАЛ ОН.','ОН ДО СИХ ПОР ВЕДЕТ ПЕРЕКЛИЧКУ'],
 m1=['ЕГО КЛЮЧИ ОТКРЫВАЮТ ВСЕ ДВЕРИ,','КРОМЕ ОДНОЙ. ДЕВЯТОЙ.','ТОЙ, ЧТО ЗАКРЫЛ Я.'],m2=['ВЕРА: ДЯДЯ, ЭТО ТЫ?','НЕ ОТВЕЧАЙ ПО РАЦИИ.','ТАМ ПАПА.'],
 g2=['ЛЕНТЫ ЕЩЕ ХОДЯТ.','НЕ СПРАШИВАЙ, ЧТО НА НИХ.'],b2=['ЖИЛА. МОЙ ПУЛЕМЕТЧИК.','ОН НЕ ДАЛ ДРУГИМ ЗАМЕРЗНУТЬ.','ЖЕГ ТО, ЧТО БЫЛО.'],m3=['ОН ДЕРЖАЛ ЕЕ РУКАМИ.','ОДИННАДЦАТЬ СЕКУНД. РАДИ МЕНЯ.','Я ВЫШЕЛ.'],m4=['КАРЬЕР. ОНА ВНИЗУ.','У БУРА НЕТ БРИГАДЫ.','ЕГО ТЯНУТ СНИЗУ.'],
 g3=['СЛЕДИ ЗА БУРОМ.','ОН ЗА ТОБОЙ СЛЕДИТ.'],b3=['КАПИТАН РОГОВ: СТАРШИНА.','МЫ СТУЧАЛИ ДЕВЯТНАДЦАТЬ ДНЕЙ.','ПОТОМ ПОСТУЧАЛИ В ОТВЕТ.'],m5=['ВЕРА: ДЕВЯТНАДЦАТЬ ДНЕЙ!','ТЫ СИДЕЛ У ТОЙ ДВЕРИ.','ТЫ ИХ СЛЫШАЛ. И УШЕЛ.'],m6=['ОНА ЗАКРЫЛА НАДО МНОЙ ЛЮК.','Я НЕ КРИЧАЛ.','Я ЗНАЮ, ЧЕГО ЭТО СТОИТ.'],
 g4=['ЭТА ДВЕРЬ ТЕПЛАЯ.','ОНА ВДЫХАЕТ.'],b4=['МОЕ ОТДЕЛЕНИЕ. ОДНА ГЛОТКА.','ОНИ ЗОВУТ МЕНЯ ПО ИМЕНИ,','КАК Я КОГДА-ТО ЗВАЛ ИХ.'],m7=['ОНО ЕЕ ДЕРЖАЛО. Я ВЫРЕЗАЛ.','ДА, Я СЛЫШАЛ, КАК ОНИ СТУЧАТ.','Я БОЯЛСЯ. ВОТ И ВСЕ.'],m8=['ПОДО ЛЬДОМ НАШ ДВОР.','ДЕНИС ВСПОМНИЛ ЕГО ДЛЯ НИХ.','ПОСРЕДИ ДВОРА ДЕВЯТАЯ ДВЕРЬ.'],
 g5=['ТРИ УДАРА.','ЭТО БЫЛ НАШ ЗНАК.'],b5=['ДЕНИС: ПОСТАРЕЛ ТЫ, МАТВЕЙ.','НА ЭТОТ РАЗ ОТКРОЙ НАСТЕЖЬ.','МЫ ВСЕ ХОТИМ ДОМОЙ.'],
 e1=['НА СЕКУНДУ ЭТО БЫЛ ОН.','СКАЗАЛ: ДАВАЙ. ПРОШУ.','Я НЕ ПРОМАХИВАЮСЬ.'],e2=['ДЕВЯТАЯ ЗАКРЫВАЕТСЯ ИЗНУТРИ.','БЕГИ, ВЕРА.','ОДИННАДЦАТЬ СЕКУНД ПРОДЕРЖУ.'],e3=['ТИТАН ТРЕСНУЛ, КАК ТАРЕЛКА.','УШЕЛ ОДИН КОРАБЛЬ.','ОДНО МЕСТО БЫЛО ПУСТЫМ.'],e4=['ДЕВЯТЫЙ ДЕНЬ ПУТИ. ТИШИНА.','ТРИ УДАРА.','ВЕРА ПОСТУЧАЛА В ОТВЕТ.'],
 dead=['КРЕЧЕТ МОЛЧИТ.','КТО-ТО УЧИТ ЕГО ГОЛОС.','НАЖМИ СТАРТ.'])
LOC=[('ОСТРОГ','НАЙДИ ЖЕЛТЫЙ КЛЮЧ',TROO),('ПЕЧИ','НЕ СТОЙ НА ЛЕНТЕ',SPOS),('КАРЬЕР','ВНИЗ. ТОЛЬКО ВНИЗ.',SARG),('ГЛОТКА','НЕ ОТЗЫВАЙСЯ НА ИМЯ',SPOS),('ДОМ','ПОСТУЧИ ТРИ РАЗА',POSS)]
VOICE=dict(b4=1,dead=2)
SONG=dict(dread='c1_horror',grief='c2_grief',rage='c3_rage',adrenaline='m1_title',hope='m1_title',cut=None)
PARTSONG=sum(([f's0{i}_shooter',f's0{i}_2d',{3:'c3_rage',4:'c1_horror',5:'c2_grief'}.get(i,f's0{i}_shooter')] for i in range(1,6)),[])       # theme of each of the 15 parts
MODE=dict(loop=0,once=1,rand=2)
def text(lines,cs=CH,row=20,step=2):
    o=[]
    for i,l in enumerate(lines):
        r=row+i*step if isinstance(l,str) else l[0]; l=l if isinstance(l,str) else l[1]; assert 0<len(l)<=30,(len(l),l); a=0x2000+r*32+(32-len(l))//2; o+=[a>>8,a&255]+[cs.index(c) for c in l]+[0xFE]
    return o[:-1]+[0xFF] if o else [0xFF]
def build(first,firstbank,songs,title):
    """first: 1K CHR bank, a multiple of 4; -> CHR, 8K banks, {key: (bank, address)}, sequences"""
    D=pickle.load(open(os.path.join(H,'../story2/scenes.pkl'),'rb')); chr_=b''; pics={}
    F=[glyph(c) for c in CH]+[np.zeros((8,8),int)]*(48-len(CH))
    for k,v in D.items():
        t=list(v['tiles']); assert len(t)<=208; blank=CH.index(' ')+208; t+=[np.zeros((8,8),int)]*(208-len(t))+F; nts=[]
        for m in (v['phases'] or [v['map']]):
            n=np.full((30,32),blank,int); n[2:18]=m; at=np.full((16,16),3,int); at[1:9]=v['att']; nts.append(rle2(bytes(n.flatten().tolist())+bytes(int(at[y,x]|at[y,x+1]<<2|at[y+1,x]<<4|at[y+1,x+1]<<6) for y in range(0,16,2) for x in range(0,16,2))))
        pics[k]=dict(nts=nts,chr=first+len(chr_)//1024,f=208,pal=v['pal'],pals=v.get('pals')); chr_+=b''.join(enc(np.asarray(x)) for x in t)
    ft=[glyph(c) for c in FULL]; ft+=[np.zeros((8,8),int)]*(256-len(ft)); pics['B']=dict(nts=[rle2(bytes(960)+b'\xff'*64)],chr=first+len(chr_)//1024,f=0,pal=[[0x2D,0x10,0x30]]*4); chr_+=b''.join(enc(x) for x in ft); pics['T']=title
    S=[dict(key='title',pic='T',text=[255],flag=1,voice=0,act=[act(POSS,WALK,3,-30,146,60),act(SPOS,WALK,3,-70,146,60),act(SARG,WALK,3,-150,146,60)],song='m1_title')]
    for c in Q.SCENES:
        k=c['key']; fx=c['fx']; num=lambda n:sum(int(f.split(':')[1]) for f in fx if f.startswith(n+':'))
        S.append(dict(key=k,pic=c['pic'],p=c.get('pal'),text=text(RU[k]),voice=VOICE.get(k,255),flag=0,act=[],song=SONG[c['music']],anim=c['anim'],mode=MODE[c['mode']],flash=num('flash'),shake=num('shake'),fx=('zoom' in fx)|('red' in fx)<<1|('blood' in fx)<<2|('cut' in fx)<<3))
    for i,(n,h,k) in enumerate(LOC): S.append(dict(key=f'card{i+1}',pic='B',text=text([(4,f'ЛОКАЦИЯ {i+1}'),(6,n),(21,h)],CHX),act=[act(k,THREAT,0,128,144)],song=f's0{i+1}_shooter'))
    S.append(dict(key='cred',pic='B',flag=1,text=text([(3,'ДЕНИС'),(6,'МОНСТРЫ, КАРТЫ И ГРАФИКА:'),(8,'FREEDOOM PROJECT'),(10,'COPYRIGHT (C) 2001-2024'),(12,'BSD LICENSE'),(21,'СПАСИБО ЗА ИГРУ'),(24,'НАЖМИ START')],CHX),act=[act(k,a,4,x,y,0) for k,a,x,y in((POSS,WALK,40,156),(SPOS,IDLE,98,156),(TROO,IDLE,156,156),(SARG,WALK,214,156))],song='m3_victory'))
    # one theme for a whole sequence, and it is the theme of what comes next: nothing changes in the middle of a scene
    seqs=dict(Q.SEQS); theme={k:'m1_title' for k in seqs['intro']}; theme.update({k:'c2_grief' for k in seqs['end']})
    for i in range(1,6):
        theme.update({k:PARTSONG[i*3-2] for k in seqs[f'gate{i}']}); theme.update({k:PARTSONG[i*3-1] for k in seqs[f'boss{i}']})
        if i<5: theme.update({k:PARTSONG[i*3] for k in seqs[f'after{i}']})
    for s in S:
        if s['key'] in theme: s['song']=theme[s['key']]
        if s['key']=='card1': s['song']='m1_title'
    banks=[]; at={}; mem=[]
    def blobs(s):                                          # -> {name: bytes} needed next to the record
        p=pics[s['pic']]; pal=p['pals'][s['p']] if s.get('p') else p['pal']; o={f"NT{s['pic']}{i}":n for i,n in enumerate(p['nts'])}; o['TX'+s['key']]=bytes(s['text']); o['PL%s%s'%(s['pic'],s.get('p') or '')]=bytes(sum(([0x0F]+list(q) for q in pal),[])); return o
    for s in sorted(S,key=lambda s:str(s['pic'])):
        p=pics[s['pic']]; b=blobs(s); rec=26+9*len(s['act'])+1; assert rec<=64 and len(s['text'])<=256
        for i,(m,buf) in enumerate(zip(mem,banks)):
            if len(buf)+rec+sum(len(v) for k,v in b.items() if k not in m)<=8192: break
        else: mem.append({}); banks.append(bytearray()); i=len(banks)-1; m,buf=mem[i],banks[i]
        for k,v in b.items():
            if k not in m: m[k]=0x8000+len(buf); buf+=v
        w=lambda a:[a&255,a>>8]; n=[m[f"NT{s['pic']}{j}"] if j<len(p['nts']) else 0 for j in range(3)]; at[s['key']]=(firstbank+i,0x8000+len(buf))
        buf+=bytes([p['chr']>>8,p['chr']&255,p['f'],s.get('voice',255),s.get('flag',0),len(p['nts']),s.get('anim',0),s.get('mode',0),s.get('flash',0)*8,s.get('shake',0),s.get('fx',0),255 if s['song'] is None else songs[s['song']]]+w(m['PL%s%s'%(s['pic'],s.get('p') or '')])+w(m['TX'+s['key']])+w(n[0])+w(n[1])+w(n[2])+[0]*4+sum(s['act'],[])+[255])
    KEYS=[s['key'] for s in S]; print('scenes',len(S),'CHR',len(chr_)//1024,'K, banks',[len(b) for b in banks])
    seq=[]; sq={}
    def add(n,ks): sq[n]=len(seq); seq.extend([KEYS.index(k) for k in ks]+[255])
    add('none',[]); add('intro',Q.SEQS['intro']+['card1']); add('end',Q.SEQS['end']+['cred'])
    for i in range(1,6): add(f'gate{i}',Q.SEQS[f'gate{i}']); add(f'boss{i}',Q.SEQS[f'boss{i}'])
    for i in range(1,5): add(f'after{i}',Q.SEQS[f'after{i}']+[f'card{i+1}'])
    assert len(seq)<256
    return chr_,[bytes(b).ljust(8192,b'\xff') for b in banks],[at[k] for k in KEYS],KEYS,seq,sq
