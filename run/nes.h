// Headless NES for this one cartridge (MMC5): processor, banks, scanline interrupt, blanking, sprite DMA, delta samples, pad and SNES mouse.
#pragma once
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <map>
#include <vector>
typedef uint8_t u8; typedef uint16_t u16; typedef int64_t i64; typedef uint32_t u32; typedef uint64_t u64;
extern u8 PRG[0x80000];
static const int DMCP[16]={428,380,340,320,286,254,226,214,190,160,142,128,106,84,72,54};
struct Nes{
  u8 ram[0x800],wram[0x2000],ex[0x400];
  u8 a,x,y,sp,p; u16 pc; u8 bank[4]; u8 nmiOn,mask,vbl,irqEn,irqPend,irqLine,inFrame,cnt,odd;
  u8 pad,mbtn; int8_t mx; u8 strobe,ps; u32 ms;
  i64 cyc;      // processor clock
  i64 dot0;     // ppu dot number (3 per clock) at which the current scanline started
  int line; i64 nextEv; // dot of the next ppu event
  u8 evk;
  i64 dmcNext,lastC; int dmcBytes,dmcPer,dmcLen,km; u16 dmcAddr,dmcSA,lastA; u8 dmcFull,bits,startD,disD,delays,dmcRun,oam,needHalt,needDummy,abrt,needNmi,prevNmi,nmiLine,runIrq,prevIrq,lastV,lf;
  int frame;    // counts scanline 241
};
static int KM=0,CP=0,DO=0,ND=1,ID=3; // calibration: master clocks between cpu and ppu, parity
struct Emu:Nes{
  bool newframe; u16 brk; bool hit;
  // ---- one processor cycle = t1() + bus access + t2()
  inline void t1(){ cyc++; if(delays)dly(); if(cyc>=dmcNext)dmcClock(); }
  inline void t2(){ if(cyc*12+km>=nextEv*4)evs(cyc*12+km); prevNmi=needNmi; u8 l=nmiOn&vbl; if(l&&!nmiLine)needNmi=1; nmiLine=l; prevIrq=runIrq; runIrq=irqPend&irqEn&!(p&4); }
  void evs(i64 m){ while(m>=nextEv*4)ev(); }
  void dly(){ if(disD&&--disD==0){ dmcBytes=0; if(dmcRun){ if(needHalt&&!oam){dmcRun=0;needDummy=0;needHalt=0;} else if(needHalt){dmcRun=0;needDummy=0;} else abrt=1; } } if(startD&&--startD==0)startDmc(); delays=disD|startD; }
  void startDmc(){ if(!dmcFull&&dmcBytes>0){ dmcRun=1; needDummy=1; needHalt=1; } }
  void dmcClock(){ dmcNext+=dmcPer; if(--bits==0){ bits=8; if(dmcFull){ dmcFull=0; if(!startD)startDmc(); } } }
  void dmcByte(){ if(dmcBytes>0){ dmcFull=1; dmcBytes--; } if(bits==8&&dmcNext-cyc==dmcPer){ dmcFull=0; if(dmcLen==1)dmcBytes=dmcLen; startDmc(); } }
  u8 raw(u16 A){ if(A>=0x8000) return PRG[((bank[(A>>13)&3]&0x3f)<<13)|(A&0x1fff)]; if(A<0x2000) return ram[A&0x7ff]; if(A>=0x6000) return wram[A&0x1fff]; return io(A); }
  void dma(u16 A){ needHalt=0; bool in=(A&0xffe0)==0x4000; bool slow=(A>=0x2000&&A<0x6000); u16 prev=A; bool joyp=A==0x4016||A==0x4017;
    bool skip1=in&&dmcRun&&joyp&&(dmcAddr&0x1f)==(A&0x1f);
    #define DR() if(slow&&!joyp)raw(A)
    #define PCY() { if(abrt){dmcRun=0;abrt=0;needDummy=0;needHalt=0;} else if(needHalt)needHalt=0; else if(needDummy)needDummy=0; t1(); }
    t1(); if(abrt&&joyp){} else if(!skip1&&slow)raw(A); t2(); if(abrt){ dmcRun=0; abrt=0; if(!oam){needDummy=0;return;} }
    int n=0; while(dmcRun||oam){ if(!(cyc&1)){
        if(dmcRun&&!needHalt&&!needDummy){ PCY(); u16 ia=0x4000|(dmcAddr&0x1f); if(in){ if((ia==0x4016||ia==0x4017)&&prev!=ia)raw(ia); prev=ia; } t2(); dmcRun=0; abrt=0; dmcAddr++; dmcByte(); if(needHalt)dma(A); }
        else if(oam){ PCY(); t2(); n++; } else { PCY(); DR(); t2(); } }
      else if(oam&&(n&1)){ PCY(); t2(); if(++n==0x200)oam=0; } else { PCY(); DR(); t2(); } } }
  inline u8 rd(u16 A){ if(needHalt)dma(A); t1(); u8 v; if(A>=0x8000) v=PRG[((bank[(A>>13)&3]&0x3f)<<13)|(A&0x1fff)]; else if(A<0x2000) v=ram[A&0x7ff]; else if(A>=0x6000) v=wram[A&0x1fff]; else v=io(A); t2(); return v; }
  inline void wr(u16 A,u8 v){ t1(); if(A<0x2000)ram[A&0x7ff]=v; else if(A>=0x6000){ if(A<0x8000)wram[A&0x1fff]=v; } else iow(A,v); t2(); }
  inline void du(){ rd(pc); }
  u8 io(u16 A){
    if(cyc*12+km-6>=nextEv*4)evs(cyc*12+km-6);
    if(A<0x4000){ if((A&7)==2){u8 v=vbl?0x80:0; vbl=0; return v;} return 0; }
    if(A==0x4016){ if(strobe)return 0x40|(pad>>7); u8 v=ps>>7; ps=(ps<<1)|1; lastV=v; return 0x40|v; }
    if(A==0x4017){ if(strobe)return 0x40; u8 v=ms>>31; ms=(ms<<1)|1; lastV=v; return 0x40|v; }
    if(A==0x5204){ u8 v=(irqPend?0x80:0)|(inFrame?0x40:0); irqPend=0; return v; }
    if(A>=0x5c00&&A<0x6000)return ex[A&0x3ff];
    return 0;
  }
  void iow(u16 A,u8 v){
    if(cyc*12+km-6>=nextEv*4)evs(cyc*12+km-6);
    if(A<0x4000){ if((A&7)==0)nmiOn=v>>7; else if((A&7)==1){ mask=v; if(!(v&0x18))inFrame=0; } return; }
    switch(A){
      case 0x4014: oam=1; needHalt=1; break;
      case 0x4016: { u8 s=v&1; if(strobe&&!s){ ps=pad; int m=mx; u8 b=(m<0?0x80:0)|(u8)(m<0?-m:m); if(!m)b=lf; else lf=b&0x80; ms=((u32)(mbtn|1)<<16)|b; mx=0; } strobe=s; break; }
      case 0x4010: dmcPer=DMCP[v&15]; break;
      case 0x4012: dmcSA=0xc000|(v<<6); break;
      case 0x4013: dmcLen=v*16+1; break;
      case 0x4015: if(v&16){ if(dmcBytes==0){ dmcBytes=dmcLen; dmcAddr=dmcSA; startD=(cyc&1)?3:2; delays=1; } } else if(!disD){ disD=(cyc&1)?3:2; delays=1; } break;
      case 0x5113: if(v&7){printf("ram bank %d\n",v);} break;
      case 0x5114: case 0x5115: case 0x5116: case 0x5117: bank[A-0x5114]=v; break;
      case 0x5203: irqLine=v; break;
      case 0x5204: irqEn=v>>7; break;
      default: if(A>=0x5c00)ex[A&0x3ff]=v;
    }
  }
  void sched(){ int d=-1;
    if(line<=240&&evk==0){d=line<240?ID:9;} else if(line==241&&evk==0){d=ND;} else if(line==261&&evk==0){d=1;}
    if(d>=0){nextEv=dot0+d;} else {evk=1; nextEv=dot0+(line==261?339:341);}
  }
  void ev(){
    if(evk==0){
      if(line<240){ if(mask&0x18){ if(!inFrame){inFrame=1;cnt=0;} else {cnt++; if(cnt==irqLine)irqPend=1;} } }
      else if(line==240)inFrame=0;
      else if(line==241){ vbl=1; frame++; newframe=true; }
      else vbl=0;
      evk=1; nextEv=dot0+(line==261?339:341);
    } else if(line==261&&evk==1){ evk=2; nextEv=dot0+(((odd&1)&&(mask&0x18))?340:341); } else { dot0=nextEv; if(++line==262){line=0; odd++;} evk=0; sched(); }
  }
  inline void push(u8 v){wr(0x100+sp--,v);} inline u8 pop(){return rd(0x100+ ++sp);}
  inline void nz(u8 v){p=(p&0x7d)|(v&0x80)|(v?0:2);}
  void intr(){ du();du(); push(pc>>8);push(pc&255); u16 vec; if(needNmi){needNmi=0;vec=0xfffa;}else vec=0xfffe; push((p&0xef)|0x20); p|=4; pc=rd(vec); pc|=rd(vec+1)<<8; if(vec==0xfffa)inFrame=0; }
  inline void adc(u8 v){ int r=a+v+(p&1); p=(p&0xbe)|((~(a^v)&(a^r)&0x80)>>1)|(r>>8); a=(u8)r; nz(a);}
  inline void cmp(u8 r,u8 v){ p=(p&0xfe)|(r>=v); nz(u8(r-v)); }
  inline u16 aZ(){return rd(pc++);} inline u16 aZX(){u8 z=rd(pc++);rd(z);return (u8)(z+x);} inline u16 aZY(){u8 z=rd(pc++);rd(z);return (u8)(z+y);}
  inline u16 aA(){u16 l=rd(pc++);return l|(rd(pc++)<<8);}
  inline u16 aI(u8 i,bool w){u16 B=aA(),A=B+i; if(w||((A^B)&0xff00))rd((B&0xff00)|(A&0xff)); return A;}
  inline u16 aIX(){u8 z=rd(pc++);rd(z);z+=x;u16 l=rd(z);return l|(rd((u8)(z+1))<<8);}
  inline u16 aIY(bool w){u8 z=rd(pc++);u16 B=rd(z);B|=rd((u8)(z+1))<<8;u16 A=B+y; if(w||((A^B)&0xff00))rd((B&0xff00)|(A&0xff)); return A;}
  inline void br(bool c){ int8_t o=(int8_t)rd(pc++); if(c){ runIrq=prevIrq; du(); u16 n=pc+o; if((n^pc)&0xff00){runIrq|=prevIrq;du();} pc=n; } }
  inline void step(){
    u8 op=rd(pc++),v; u16 A;
    #define RD8(N,X) case N+0x09:v=rd(pc++);X;break;case N+0x05:v=rd(aZ());X;break;case N+0x15:v=rd(aZX());X;break;case N+0x0d:v=rd(aA());X;break;\
      case N+0x1d:v=rd(aI(x,0));X;break;case N+0x19:v=rd(aI(y,0));X;break;case N+0x01:v=rd(aIX());X;break;case N+0x11:v=rd(aIY(0));X;break;
    #define RMW(N,X) case N+0x06:A=aZ();goto r##N;case N+0x16:A=aZX();goto r##N;case N+0x0e:A=aA();goto r##N;case N+0x1e:A=aI(x,1);r##N:v=rd(A);wr(A,v);X;wr(A,v);break;
    #define ASL {p=(p&0xfe)|(v>>7);v<<=1;nz(v);}
    #define LSR {p=(p&0xfe)|(v&1);v>>=1;nz(v);}
    #define ROL {u8 c=p&1;p=(p&0xfe)|(v>>7);v=(v<<1)|c;nz(v);}
    #define ROR {u8 c=p<<7;p=(p&0xfe)|(v&1);v=(v>>1)|c;nz(v);}
    #define IM(X) {du();X;break;}
    switch(op){
      RD8(0x00,{a|=v;nz(a);}) RD8(0x20,{a&=v;nz(a);}) RD8(0x40,{a^=v;nz(a);}) RD8(0x60,adc(v)) RD8(0xa0,{a=v;nz(a);}) RD8(0xc0,cmp(a,v)) RD8(0xe0,adc(v^0xff))
      RMW(0x00,ASL) RMW(0x20,ROL) RMW(0x40,LSR) RMW(0x60,ROR) RMW(0xc0,{v--;nz(v);}) RMW(0xe0,{v++;nz(v);})
      case 0x0a:IM(v=a;ASL;a=v) case 0x2a:IM(v=a;ROL;a=v) case 0x4a:IM(v=a;LSR;a=v) case 0x6a:IM(v=a;ROR;a=v)
      case 0x85:wr(aZ(),a);break;case 0x95:wr(aZX(),a);break;case 0x8d:wr(aA(),a);break;case 0x9d:wr(aI(x,1),a);break;case 0x99:wr(aI(y,1),a);break;case 0x81:wr(aIX(),a);break;case 0x91:wr(aIY(1),a);break;
      case 0x86:wr(aZ(),x);break;case 0x96:wr(aZY(),x);break;case 0x8e:wr(aA(),x);break;
      case 0x84:wr(aZ(),y);break;case 0x94:wr(aZX(),y);break;case 0x8c:wr(aA(),y);break;
      case 0xa2:x=rd(pc++);nz(x);break;case 0xa6:x=rd(aZ());nz(x);break;case 0xb6:x=rd(aZY());nz(x);break;case 0xae:x=rd(aA());nz(x);break;case 0xbe:x=rd(aI(y,0));nz(x);break;
      case 0xa0:y=rd(pc++);nz(y);break;case 0xa4:y=rd(aZ());nz(y);break;case 0xb4:y=rd(aZX());nz(y);break;case 0xac:y=rd(aA());nz(y);break;case 0xbc:y=rd(aI(x,0));nz(y);break;
      case 0xe0:cmp(x,rd(pc++));break;case 0xe4:cmp(x,rd(aZ()));break;case 0xec:cmp(x,rd(aA()));break;
      case 0xc0:cmp(y,rd(pc++));break;case 0xc4:cmp(y,rd(aZ()));break;case 0xcc:cmp(y,rd(aA()));break;
      case 0x24:v=rd(aZ());p=(p&0x3d)|(v&0xc0)|((v&a)?0:2);break;case 0x2c:v=rd(aA());p=(p&0x3d)|(v&0xc0)|((v&a)?0:2);break;
      case 0xaa:IM(x=a;nz(x)) case 0xa8:IM(y=a;nz(y)) case 0x8a:IM(a=x;nz(a)) case 0x98:IM(a=y;nz(a)) case 0xba:IM(x=sp;nz(x)) case 0x9a:IM(sp=x)
      case 0xe8:IM(x++;nz(x)) case 0xc8:IM(y++;nz(y)) case 0xca:IM(x--;nz(x)) case 0x88:IM(y--;nz(y))
      case 0x18:IM(p&=~1) case 0x38:IM(p|=1) case 0x58:IM(p&=~4) case 0x78:IM(p|=4) case 0xb8:IM(p&=~0x40) case 0xd8:IM(p&=~8) case 0xf8:IM(p|=8) case 0xea:IM(;)
      case 0x48:IM(push(a)) case 0x68:du();rd(0x100+sp);a=pop();nz(a);break;case 0x08:IM(push(p|0x30)) case 0x28:du();rd(0x100+sp);p=pop()&0xcf;break;
      case 0x4c:pc=aA();break;case 0x6c:{A=aA();u8 l=rd(A);pc=l|(rd((A&0xff00)|((A+1)&0xff))<<8);break;}
      case 0x20:{u16 l=rd(pc++);rd(0x100+sp);push(pc>>8);push(pc&255);pc=l|(rd(pc)<<8);break;}
      case 0x60:du();rd(0x100+sp);pc=pop();pc|=pop()<<8;du();pc++;break;case 0x40:du();rd(0x100+sp);p=pop()&0xcf;pc=pop();pc|=pop()<<8;break;
      case 0x10:br(!(p&0x80));break;case 0x30:br(p&0x80);break;case 0x50:br(!(p&0x40));break;case 0x70:br(p&0x40);break;case 0x90:br(!(p&1));break;case 0xb0:br(p&1);break;case 0xd0:br(!(p&2));break;case 0xf0:br(p&2);break;
      default: printf("bad opcode %02x at %04x bank %d\n",op,pc-1,bank[(pc>>13)&3]); exit(9);
    }
    if(prevIrq||prevNmi)intr();
  }
  // run one TV frame with the given controls (they are read just after scanline 241)
  void run(u8 pd,int m,u8 mb){ pad=pd; mx=m; mbtn=mb; newframe=false; while(!newframe)step(); }
  bool load(const char*f){ // a dump written by dump.lua
    FILE*h=fopen((std::string(f)+".bin").c_str(),"rb"); if(!h)return false; memset((Nes*)this,0,sizeof(Nes)); fread(ram,1,0x800,h);fread(ex,1,0x400,h);fread(wram,1,0x2000,h);fclose(h);
    h=fopen((std::string(f)+".st").c_str(),"r"); char k[200],w[200]; std::map<std::string,std::string> m; char ln[500]; while(fgets(ln,500,h)) if(sscanf(ln,"%199[^=]=%199s",k,w)==2)m[k]=w; fclose(h);
    auto I=[&](const char*n){ if(!m.count(n)){printf("no %s\n",n);exit(8);} auto&s=m[n]; return s=="true"?1:s=="false"?0:(int)atoll(s.c_str()); };
    a=I("cpu.a");x=I("cpu.x");y=I("cpu.y");sp=I("cpu.sp");p=I("cpu.ps");pc=I("cpu.pc"); for(int i=0;i<4;i++){char t[40];sprintf(t,"mapper.prgBanks%d",i+1);bank[i]=I(t);}
    cyc=(I("cpu.cycleCount")+CP)&1; cyc+=1000000; km=KM; line=I("ppu.scanline"); if(line<0)line=261; int d=I("ppu.cycle"); dot0=cyc*3-d; odd=(I("ppu.frameCount")+(line<240?1:0))&1; nmiOn=I("ppu.control.nmiOnVerticalBlank"); vbl=I("ppu.statusFlags.verticalBlank");
    mask=(I("ppu.mask.backgroundEnabled")?8:0)|(I("ppu.mask.spritesEnabled")?16:0); irqLine=I("mapper.irqCounterTarget"); irqEn=I("mapper.irqEnabled"); irqPend=I("mapper.irqPending"); inFrame=I("mapper.ppuInFrame"); cnt=I("mapper.scanlineCounter");
    int ed=line<240?4:line==240?9:(line==241||line==261)?1:999; evk=d>=ed?1:0; sched();
    dmcPer=I("apu.dmc.timer.period")+1; dmcBytes=I("apu.dmc.bytesRemaining"); dmcLen=I("apu.dmc.sampleLength"); dmcFull=!I("apu.dmc.bufferEmpty"); bits=I("apu.dmc.bitsRemaining"); dmcSA=I("apu.dmc.sampleAddr"); dmcAddr=I("apu.dmc.currentAddr"); dmcNext=cyc+I("apu.dmc.timer.timer")+1+DO; nmiLine=nmiOn&vbl; return true;
  }
};
struct Sym{ std::map<std::string,int> m; void load(const char*f){FILE*h=fopen(f,"r");char k[200];int v;while(fscanf(h,"%199s %d",k,&v)==2)m[k]=v;fclose(h);} int operator[](const char*n){ if(!m.count(n)){printf("no symbol %s\n",n);exit(7);} return m[n]; } };
