"""Small two-pass 6502 assembler for NOOM. Supports .py blocks for generated code."""
import re
_O={}
def _d(m,**k):
    for a,v in k.items(): _O[(m,a)]=v
def _grp(m,b,modes):
    off=dict(izx=1,zp=5,imm=9,abs=0xd,izy=0x11,zpx=0x15,aby=0x19,abx=0x1d)
    for a in modes.split(): _O[(m,a)]=b+off[a]
A8='izx zp imm abs izy zpx aby abx'
for m,b in dict(ora=0,**{'and':0x20},eor=0x40,adc=0x60,lda=0xa0,cmp=0xc0,sbc=0xe0).items(): _grp(m,b,A8)
_grp('sta',0x80,'izx zp abs izy zpx aby abx')
for m,b in dict(asl=0,rol=0x20,lsr=0x40,ror=0x60).items(): _d(m,acc=b+0xa,zp=b+6,abs=b+0xe,zpx=b+0x16,abx=b+0x1e)
for m,b in dict(dec=0xc0,inc=0xe0).items(): _d(m,zp=b+6,abs=b+0xe,zpx=b+0x16,abx=b+0x1e)
_d('bit',zp=0x24,abs=0x2c);_d('jmp',abs=0x4c,ind=0x6c);_d('jsr',abs=0x20)
_d('ldx',imm=0xa2,zp=0xa6,abs=0xae,zpy=0xb6,aby=0xbe);_d('ldy',imm=0xa0,zp=0xa4,abs=0xac,zpx=0xb4,abx=0xbc)
_d('stx',zp=0x86,abs=0x8e,zpy=0x96);_d('sty',zp=0x84,abs=0x8c,zpx=0x94)
_d('cpx',imm=0xe0,zp=0xe4,abs=0xec);_d('cpy',imm=0xc0,zp=0xc4,abs=0xcc)
for m,o in dict(brk=0,clc=0x18,cld=0xd8,cli=0x58,clv=0xb8,dex=0xca,dey=0x88,inx=0xe8,iny=0xc8,nop=0xea,pha=0x48,php=8,pla=0x68,plp=0x28,rti=0x40,rts=0x60,sec=0x38,sed=0xf8,sei=0x78,tax=0xaa,tay=0xa8,tsx=0xba,txa=0x8a,txs=0x9a,tya=0x98).items(): _d(m,imp=o)
BR=dict(bpl=0x10,bmi=0x30,bvc=0x50,bvs=0x70,bcc=0x90,bcs=0xb0,bne=0xd0,beq=0xf0)
MN={m for m,_ in _O}|set(BR)
class Asm:
    def __init__(s,env): s.env=env; s.zp=0; s.ram=0x580; s.wram=0x6000; s.sym={}; s.ns=dict(env); s.items=[]; s.long=set()
    def cx(s,e,scope):
        e=e.strip()
        e=re.sub(r'^\*','PC_',e)
        e=re.sub(r'@(\w+)',lambda m:'L_%s_%s'%(scope,m[1]),e)
        e=re.sub(r'\$([0-9A-Fa-f]+)',r'0x\1',e); e=re.sub(r'(?<![\w)])%([01]+)',r'0b\1',e)
        if e[:1]=='<': e='(%s)&255'%e[1:]
        elif e[:1]=='>': e='((%s)>>8)&255'%e[1:]
        return compile(e,e,'eval')
    def src(s,text):
        scope='top'; q=text.split('\n'); i=0; out=[]
        while i<len(q):
            l=q[i]; i+=1
            if l.strip()=='.py':
                b=[]
                while q[i].strip()!='.endpy': b.append(q[i]); i+=1
                i+=1; g=[]; ns=s.ns; ns['emit']=lambda t:g.extend(t.split('\n')); exec('\n'.join(b),ns); q[i:i]=g; continue
            if l.startswith('.incl'): q[i:i]=open('src/%s.s'%l.split()[1],encoding='utf8').read().split('\n'); continue
            l=re.sub(r";.*$",'',l).strip()
            if not l: continue
            for part in [l]:
                m=re.match(r'^(@?\w+):\s*(.*)$',part)
                if m:
                    n=m[1]
                    if n[0]=='@': n='L_%s_%s'%(scope,n[1:])
                    else: scope=n
                    s.items.append(('lab',n,i)); part=m[2]
                    if not part: continue
                m=re.match(r'^(\w+)\s*=\s*(.+)$',part)
                if m: s.items.append(('equ',m[1],s.cx(m[2],scope))); continue
                op,_,arg=part.partition(' '); op=op.lower(); arg=arg.strip()
                if op in('.zp','.ram','.wram'):
                    n,_,c=arg.partition(','); c=eval(c,dict(s.env)) if c else 1; k=op[1:]; s.sym[n]=getattr(s,k); setattr(s,k,getattr(s,k)+c); continue
                if op in('.byte','.word') and not all(x.strip() for x in arg.split(',')): raise SyntaxError('empty value: '+l[:80])
                if op in('.byte','.word'): s.items.append((op,[s.cx(a,scope) for a in arg.split(',')],i)); continue
                if op=='.bin': s.items.append(('bin',bytes(s.env[arg]),i)); continue
                if op in('.org','.align','.res'): s.items.append((op,s.cx(arg,scope),i)); continue
                if op not in MN: raise SyntaxError('line %d: %s'%(i,part))
                if op in BR: s.items.append(('br',op,s.cx(arg,scope),len(s.items),part)); continue
                if arg in('','A','a'): s.items.append(('raw',bytes([_O[(op,'imp' if (op,'imp') in _O else 'acc')]]),i)); continue
                if arg[0]=='#': s.items.append(('imm',_O[(op,'imm')],s.cx(arg[1:],scope),part)); continue
                for pat,md in((r'^\((.*)\),\s*y$','izy'),(r'^\((.*),\s*x\)$','izx'),(r'^\((.*)\)$','ind'),(r'^(.*),\s*x$','x'),(r'^(.*),\s*y$','y'),(r'^(.*)$','')):
                    m=re.match(pat,arg,re.I)
                    if m and not(md=='ind' and op!='jmp'): s.items.append(('mem',op,md,s.cx(m[1],scope),part)); break
    def run(s,base,end):
        for ps in range(12):
            pc=base; out=bytearray(b'\xff'*(end-base)); old=dict(s.sym); ch=False; last=ps>1; s.cyc=[]; starts=set(); hand=[]
            ev=lambda c:(eval(c,{},s.sym) if True else 0)
            def E(c):
                try: return ev(c)
                except NameError as e:
                    if ps: raise NameError('%s in %s'%(e,c.co_filename))
                    return 0xffff
            def put(b):
                nonlocal pc
                if pc+len(b)>end: raise OverflowError('ROM full at %x'%pc)
                out[pc-base:pc-base+len(b)]=b; pc+=len(b)
            for it in s.items:
                k=it[0]; s.sym['PC_']=pc
                if k in('raw','imm','br','mem','lab'): starts.add(pc)
                if k=='lab': 
                    if ps==0 and it[1] in s.sym: raise NameError('dup '+it[1])
                    s.sym[it[1]]=pc
                elif k=='equ': s.sym[it[1]]=E(it[2])
                elif k=='.byte': put(bytes(E(c)&255 for c in it[1]))
                elif k=='.word': put(b''.join((E(c)&65535).to_bytes(2,'little') for c in it[1]))
                elif k=='bin': put(it[1])
                elif k=='.org': pc=E(it[1])
                elif k=='.align': a=E(it[1]); pc=(pc+a-1)//a*a
                elif k=='.res': pc+=E(it[1])
                elif k=='raw': put(it[1])
                elif k=='imm':
                    v=E(it[2]); 
                    if ps>1 and not -128<=v<=255: raise ValueError(it[3]+' = %d'%v)
                    put(bytes([it[1],v&255]))
                elif k=='br':
                    t=E(it[2])
                    if '*' in it[4]: hand.append((t,it[4],pc))
                    if it[3] in s.long: put(bytes([BR[it[1]]^0x20,3,0x4c,t&255,t>>8&255]))
                    else:
                        d=t-pc-2
                        if ps and not -128<=d<=127: s.long.add(it[3]); ch=True; d=0
                        put(bytes([BR[it[1]],d&255]))
                else:
                    _,op,md,c,part=it; v=E(c)
                    if md in('izy','izx'): put(bytes([_O[(op,md)],v&255])); continue
                    if md=='ind': put(bytes([0x6c,v&255,v>>8])); continue
                    z,a=('zp'+md,'ab'+(md or 's'))
                    if 0<=v<256 and (op,z) in _O: put(bytes([_O[(op,z)],v]))
                    elif (op,a) not in _O: raise SyntaxError('bad mode: '+part)
                    else: put(bytes([_O[(op,a)],v&255,v>>8&255]))
            if ps>1 and not ch and old==s.sym:
                bad=['%s at %x'%(p,a) for t,p,a in hand if t not in starts]
                if bad: raise ValueError('jump into the middle of an instruction: '+', '.join(bad))
                s.end=pc; return out
        raise RuntimeError('no converge')
