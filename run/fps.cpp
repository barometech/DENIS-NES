// beam search of the fastest way through one first-person part.  fps IN OUT WIDTH SECONDS [THREADS]
// IN.sav: raw machine state, IN.inp: controls since power-on (3 bytes a frame); writes OUT.sav / OUT.inp
#include "nes.h"
#include <thread>
#include <atomic>
#include <algorithm>
#include <cmath>
#include <queue>
#include <chrono>
#define NOMINMAX
#define NOGDI
#include <windows.h>
u8 PRG[0x80000]; Sym S;
struct A3{u8 pad;int8_t mx;u8 mb;};
static int a_pxh,a_pxl,a_pyh,a_pyl,a_pang,a_mdx,a_mlast,a_psec,a_vel,a_hp,a_ammo,a_kills,a_bosses,a_level,a_haskey,a_exitf,a_oTy,a_oXh,a_oXl,a_oYh,a_oYl,a_oSt,a_oVis,a_oHp,a_oKd,a_nO,a_tgt,a_weapon,a_hasscat,a_fireT,a_dOn,a_wTy,a_fpsn,a_endT,a_foes;
static inline u8 R(const Emu&e,int A){return A<0x800?e.ram[A]:e.wram[A-0x6000];}
static inline float PX(const Emu&e){return R(e,a_pxh)+R(e,a_pxl)/256.f;} static inline float PY(const Emu&e){return R(e,a_pyh)+R(e,a_pyl)/256.f;}
static inline float VEL(const Emu&e,int k){return (int16_t)(R(e,a_vel+k*2)|(R(e,a_vel+k*2+1)<<8))/2048.f;}
const int G=4,N=128*G; typedef std::vector<float> Fld;
struct Seg{float x0,y0,x1,y1;}; std::vector<u8> cellSec; std::vector<Seg> solid,locked; int secretSec=-1,keyO=-1,bossO=-1; bool bossPart; float K2S,S2K,K2E,S2E; Fld fK,fS,fE,fB;
float dseg(float x,float y,const Seg&s){float dx=s.x1-s.x0,dy=s.y1-s.y0,t=((x-s.x0)*dx+(y-s.y0)*dy)/(dx*dx+dy*dy);t=std::clamp(t,0.f,1.f);return hypotf(x-s.x0-t*dx,y-s.y0-t*dy);}
std::vector<float> wallCost(bool lk){ std::vector<float> c(N*N,-1); for(int j=0;j<N;j++)for(int i=0;i<N;i++){ if(cellSec[j*N+i]==255)continue; float x=(i+.5f)/G,y=(j+.5f)/G,d=9; for(auto&s:solid)d=std::min(d,dseg(x,y,s)); if(lk)for(auto&s:locked)d=std::min(d,dseg(x,y,s)); if(d<0.85f)continue; c[j*N+i]=d<1.05f?1.15f:1.f; } return c; }
template<class F> Fld field(const std::vector<float>&c,F goal){ Fld f(N*N,1e9f); typedef std::pair<float,int> P; std::priority_queue<P,std::vector<P>,std::greater<P>> q; for(int j=0;j<N;j++)for(int i=0;i<N;i++)if(c[j*N+i]>0&&goal((i+.5f)/G,(j+.5f)/G,j*N+i)){f[j*N+i]=0;q.push({0,j*N+i});}
  static const int D[16][2]={{1,0},{-1,0},{0,1},{0,-1},{1,1},{1,-1},{-1,1},{-1,-1},{2,1},{2,-1},{-2,1},{-2,-1},{1,2},{1,-2},{-1,2},{-1,-2}};
  while(!q.empty()){auto[d,u]=q.top();q.pop();if(d>f[u])continue;int x=u%N,y=u/N;for(auto&t:D){int X=x+t[0],Y=y+t[1];if(X<0||Y<0||X>=N||Y>=N)continue;int v=Y*N+X;if(c[v]<0)continue;if(abs(t[0])+abs(t[1])==3){ if(c[(y+t[1]/2)*N+x+t[0]/2]<0)continue; } float n=d+hypotf((float)t[0],(float)t[1])/G*(c[u]+c[v])/2;if(n<f[v]){f[v]=n;q.push({n,v});}}}
  // spread a little into the walls so every reachable place has a value
  for(int k=0;k<8;k++){Fld g=f;for(int j=1;j<N-1;j++)for(int i=1;i<N-1;i++)if(f[j*N+i]>1e8f&&cellSec[j*N+i]!=255){float m=1e9f;for(int b=-1;b<2;b++)for(int a=-1;a<2;a++)m=std::min(m,f[(j+b)*N+i+a]);if(m<1e8f)g[j*N+i]=m+.4f;}f=g;} return f; }
static inline float at(const Fld&f,float x,float y){ float u=x*G-.5f,v=y*G-.5f;int i=(int)floorf(u),j=(int)floorf(v);if(i<0||j<0||i>N-2||j>N-2)return 1e9f;float a=u-i,b=v-j,s=0,w=0;for(int q=0;q<2;q++)for(int p=0;p<2;p++){float g=f[(j+q)*N+i+p];if(g<1e8f){float k=(p?a:1-a)*(q?b:1-b)+1e-6f;s+=g*k;w+=k;}}return w>0?s/w:1e9f; }
void geometry(const Emu&e){ int vX=S["vX"],vY=S["vY"],w0=S["wV0"],w1=S["wV1"],wn=S["wNb"],st=S["sSt"],se=S["sEx"],nW=R(e,S["nW"]); int ns=0; while(R(e,st+ns)<nW)ns++; std::vector<std::vector<int>> W(ns);
  solid.clear();locked.clear(); auto seg=[&](int i){int a=R(e,w0+i),b=R(e,w1+i);return Seg{(float)R(e,vX+a),(float)R(e,vY+a),(float)R(e,vX+b),(float)R(e,vY+b)};};
  secretSec=-1; std::vector<u8> ex(ns); for(int s=0;s<ns;s++){ int only5=1,n5=0; ex[s]=R(e,se+s); for(int i=R(e,st+s);i<R(e,st+s+1);i++){ int t=R(e,a_wTy+i); Seg g=seg(i); if(g.x0==g.x1&&g.y0==g.y1){continue;} if(t==0||t==4)solid.push_back(g); else if(t==3)locked.push_back(g); if(t==5)n5++; else if(t!=0&&t!=4)only5=0; } if(n5&&only5)secretSec=s; }
  cellSec.assign(N*N,255); for(int s=0;s<ns;s++)for(int j=0;j<N;j++)for(int i=0;i<N;i++){ float x=(i+.5f)/G,y=(j+.5f)/G; bool in=true; for(int k=R(e,st+s);k<R(e,st+s+1)&&in;k++){Seg g=seg(k); if((g.x1-g.x0)*(y-g.y0)-(g.y1-g.y0)*(x-g.x0)>1e-4)in=false;} if(in)cellSec[j*N+i]=s; }
  keyO=bossO=-1; int nO=R(e,a_nO); for(int o=0;o<nO;o++){int t=R(e,a_oTy+o); if(t==7)keyO=o; if(t==4)bossO=o;}
  bossPart=R(e,a_fpsn)&1; auto cl=wallCost(true),cf=wallCost(false); auto pos=[&](int o){return std::pair<float,float>(R(e,a_oXh+o)+.5f,R(e,a_oYh+o)+.5f);};
  auto k=keyO>=0?pos(keyO):std::pair<float,float>(PX(e),PY(e)); auto b=bossO>=0?pos(bossO):k; fK=field(cl,[&](float x,float y,int){return fabsf(x-k.first)<1.45f&&fabsf(y-k.second)<1.45f;}); fS=field(cl,[&](float,float,int c){return cellSec[c]==secretSec;});
  fE=field(cf,[&](float x,float y,int c){return bossPart?hypotf(x-b.first,y-b.second)<3.f:(cellSec[c]!=255&&ex[cellSec[c]]);}); fB=fE;
  K2S=at(fS,k.first,k.second);K2E=at(fE,k.first,k.second); S2K=1e9;S2E=1e9; for(int c=0;c<N*N;c++)if(cellSec[c]==secretSec&&fK[c]<1e8f){S2K=std::min(S2K,fK[c]);S2E=std::min(S2E,fE[c]);} S2K+=1;S2E+=1;K2S+=1;
  printf("part %d fps %d sectors %d walls %d objects %d secret room %d key %d boss %d | to key %.0f to secret %.0f key>secret %.0f secret>key %.0f key>exit %.0f secret>exit %.0f\n",R(e,a_level),R(e,a_fpsn),ns,nW,nO,secretSec,keyO,bossO,at(fK,PX(e),PY(e)),at(fS,PX(e),PY(e)),K2S,S2K,K2E,S2E); }
const float SPD=.365f; static float KB=16; static float ahead(const Emu&e){float a=((R(e,a_pang)+(int8_t)(R(e,a_mdx)-R(e,a_mlast))/2)&255)*3.14159265f/128,x=PX(e),y=PY(e),c=cosf(a)*.25f,s=sinf(a)*.25f;for(int k=0;k<24;k++){x+=c;y+=s;int i=(int)(x*G),j=(int)(y*G);if(i<0||j<0||i>=N||j>=N||cellSec[j*N+i]==255)return k*.25f;}return 6;}
struct Node{ Emu e; int hist; float cost; u8 sec; bool fin; int finF; float f; };
struct Rec{int par;A3 a[6];int n;};
static float dist(const Emu&e,bool sec,float x,float y){ bool key=R(e,a_haskey)||keyO<0; if(!key&&!sec)return std::min(at(fK,x,y)+K2S+S2E,at(fS,x,y)+S2K+K2E); if(!key)return at(fK,x,y)+K2E; if(!sec)return at(fS,x,y)+S2E; return at(fE,x,y); }
static float gradAng(const Emu&e,bool sec,float x,float y){ float best=1e9;float ba=0; for(int k=0;k<32;k++){float a=k*6.2831853f/32; float m=dist(e,sec,x+cosf(a)*1.2f,y+sinf(a)*1.2f); if(m<best){best=m;ba=a;}} return ba; }
static float value(const Emu&e,bool sec){ float x=PX(e),y=PY(e),vx=VEL(e,0),vy=VEL(e,1); float d0=dist(e,sec,x,y),d1=dist(e,sec,x+vx*4,y+vy*4); if(d1>1e8f)d1=d0+1; float v=d0>1e8f?1e6f:(d0+d1)*.5f/SPD-0.f;
  bool key=R(e,a_haskey)||keyO<0; if(bossPart){ int hpB=0; if(R(e,a_bosses)&&bossO>=0)hpB=R(e,a_oHp+bossO); v+=hpB*3.6f; if(key&&sec&&bossO>=0&&hpB){ float bx=R(e,a_oXh+bossO)+R(e,a_oXl+bossO)/256.f,by=R(e,a_oYh+bossO)+R(e,a_oYl+bossO)/256.f,d=hypotf(bx-x,by-y); if(d0<16)v=hpB*3.6f+std::max(0.f,d-7)/SPD+std::max(0.f,4-d)*4;
   if(d<20){ int va=(R(e,a_pang)+(int8_t)(R(e,a_mdx)-R(e,a_mlast))/2)&255; int da=abs((int)(int8_t)(((int)lroundf(atan2f(by-y,bx-x)*128/3.14159265f)&255)-va)); v+=da*.3f; int n=(int)(d*4); for(int k=1;k<n;k++){ int i=(int)((x+(bx-x)*k/n)*G),j=(int)((y+(by-y)*k/n)*G); if(cellSec[j*N+i]==255){v+=25;break;} } } } if(!R(e,a_bosses)&&key&&sec)v=(60-std::min(60,(int)R(e,a_endT)))*2.4f; }
  if(bossPart&&bossO>=0&&R(e,a_bosses)){ float df=R(e,a_oHp+bossO)-R(e,a_ammo)/3*10.f; if(df>5){ v+=df*4; float bx=R(e,a_oXh+bossO)-x,by=R(e,a_oYh+bossO)-y; if(hypotf(bx,by)<35){ float m=30; for(int o=0,nO=R(e,a_nO);o<nO;o++)if(R(e,a_oTy+o)==6&&R(e,a_oSt+o))m=std::min(m,hypotf(R(e,a_oXh+o)+.5f-x,R(e,a_oYh+o)+.5f-y)); v+=m/SPD*.8f; } } }
  if(bossPart&&R(e,a_bosses))v+=170; return v; }
struct Act{int dir;int view;}; // dir: index of travel offset; view: 0/1 sides, 2 aim nearest, 3 aim second, 4 keep
static const float OFF[9]={0,.2f,-.2f,.5f,-.5f,.95f,-.95f,1.57f,-1.57f};
static int angOf(float a){return ((int)lroundf(a*128/3.14159265f))&255;}
static bool runAct(Emu&e,u8&sec,const Act&ac,int len,A3*out,int&n,float&turn,int lev){ // returns true when the part is over
  float x0=PX(e),y0=PY(e); float g=gradAng(e,sec,x0,y0); float th=g+OFF[ac.dir]; int o1=-1,o2=-1; float b1=1e9,b2=1e9; if(ac.view==2||ac.view==3){ int nO=R(e,a_nO); for(int o=0;o<nO;o++){int t=R(e,a_oTy+o); if(t>=7||R(e,a_oSt+o)==4||!R(e,a_oVis+o))continue; if(R(e,a_oHp+o)==0)continue; float d=hypotf(R(e,a_oXh+o)-x0,R(e,a_oYh+o)-y0); if(d<b1){b2=b1;o2=o1;b1=d;o1=o;}else if(d<b2){b2=d;o2=o;}} }
  int aim=ac.view==2?o1:ac.view==3?o2:-1; n=0; int tA=angOf(th),want=ac.view==0?tA+32:ac.view==1?tA-32:-1;
  for(int k=0;k<len;k++){ int va=(R(e,a_pang)+(int8_t)(R(e,a_mdx)-R(e,a_mlast))/2)&255; int tg=want>=0?want&255:va; if(aim>=0){ float ox=R(e,a_oXh+aim)+R(e,a_oXl+aim)/256.f,oy=R(e,a_oYh+aim)+R(e,a_oYl+aim)/256.f; tg=angOf(atan2f(oy-PY(e)-VEL(e,1)*2,ox-PX(e)-VEL(e,0)*2)); }
    int d=(int8_t)(tg-va); int lim=std::min(9,3+abs(d)/4); d=std::clamp(d,-lim,lim); turn+=abs(d); int mx=-d*2; va=(va+d)&255; // counts: minus turns left
    int best=0;float bs=-9; static const u8 PD[8]={8,8|2,2,2|4,4,4|1,1,1|8}; float am=va*3.14159265f/128; for(int q=0;q<8;q++){float m=(q&1)?1.41421f:1.f; float s=m*cosf(am+q*.78539816f-th); if(s>bs){bs=s;best=q;}}
    u8 mb=0; int t=R(e,a_tgt); if(t!=255&&R(e,a_oSt+t)!=4&&R(e,a_oTy+t)<7&&R(e,a_oHp+t))mb|=0x40; if(!R(e,a_weapon)&&R(e,a_hasscat)&&R(e,a_ammo)>=6&&(e.frame&3)==0)mb|=0x80;
    A3 c={PD[best],(int8_t)mx,mb}; out[n++]=c; e.run(c.pad,c.mx,c.mb); if(R(e,a_psec)==secretSec&&!sec)sec=1; if(R(e,a_hp)==0)return false; if(R(e,a_exitf)||R(e,a_level)!=lev)return true; }
  return false; }
int main(int c,char**v){ setvbuf(stdout,0,_IONBF,0); SetPriorityClass(GetCurrentProcess(),BELOW_NORMAL_PRIORITY_CLASS);
  FILE*h=fopen("../build/noom.nes","rb"); fseek(h,16,0); fread(PRG,1,0x80000,h); fclose(h); S.load("../build/noom.nes.sym");
  #define Q(n) a_##n=S[#n];
  Q(pxh)Q(pxl)Q(pyh)Q(pyl)Q(pang)Q(mdx)Q(mlast)Q(psec)Q(vel)Q(hp)Q(ammo)Q(kills)Q(bosses)Q(level)Q(haskey)Q(exitf)Q(oTy)Q(oXh)Q(oXl)Q(oYh)Q(oYl)Q(oSt)Q(oVis)Q(oHp)Q(oKd)Q(nO)Q(tgt)Q(weapon)Q(hasscat)Q(fireT)Q(dOn)Q(wTy)Q(fpsn)Q(endT)Q(foes)
  std::string in=v[1],out=v[2]; int width=atoi(v[3]); double lim=atof(v[4]); int T=c>5?atoi(v[5]):10; if(c>6)KB=atof(v[6]); static Emu e0; std::vector<A3> inp; h=fopen((in+".sav").c_str(),"rb"); fread((Nes*)&e0,1,sizeof(Nes),h); fclose(h); h=fopen((in+".inp").c_str(),"rb"); A3 q; while(h&&fread(&q,3,1,h)==1)inp.push_back(q); if(h)fclose(h);
  geometry(e0); int lev=R(e0,a_level); size_t base=inp.size(); std::vector<Rec> H; std::vector<Node> B(1); B[0].e=e0;B[0].hist=-1;B[0].cost=0;B[0].sec=0;B[0].fin=0; auto t0=std::chrono::steady_clock::now(); Node bestFin; bestFin.f=1e9; bool have=false; int kills0=R(e0,a_kills),hp0=R(e0,a_hp);
  std::vector<Node> C; std::vector<Rec> CR; const int ND_=9,NV=4; int step=0; const int LEN=6;
  for(;;step++){ double el=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count(); if(el>lim){printf("time is up\n");break;}
    size_t M=B.size()*ND_*NV; if(C.size()<M){C.resize(M);CR.resize(M);} std::atomic<size_t> ix{0}; std::vector<std::thread> th; for(int t=0;t<T;t++)th.emplace_back([&]{ size_t i; while((i=ix++)<M){ size_t b=i/(ND_*NV); Act ac{(int)((i/NV)%ND_),(int)(i%NV)}; Node&n=C[i]; const Node&p=B[b]; n.f=2e9; if(ac.view>=2&&ac.dir>=7)continue; if(ac.view<2&&ac.dir>=7&&(step+b)%3)continue; n.e=p.e; n.sec=p.sec; n.cost=p.cost; n.hist=p.hist; float turn=0; Rec&r=CR[i]; r.par=p.hist; int hpb=R(p.e,a_hp),kb=R(p.e,a_kills); n.fin=runAct(n.e,n.sec,ac,LEN,r.a,r.n,turn,lev); if(R(n.e,a_hp)==0){continue;} n.cost+=turn*.035f+(6-ahead(n.e))*.13f+(hpb>R(n.e,a_hp)?(hpb-R(n.e,a_hp))*.12f:0)-(R(n.e,a_kills)-kb)*KB; float t=(step*LEN+r.n); n.finF=(int)t; n.f=t+n.cost+(n.fin?0:value(n.e,n.sec)); if(n.fin&&!n.sec)n.f+=2000; }}); for(auto&t:th)t.join();
    std::vector<int> id; for(size_t i=0;i<M;i++)if(C[i].f<1e6f)id.push_back((int)i); if(id.empty()){printf("nobody is left\n");break;} std::sort(id.begin(),id.end(),[&](int a,int b){return C[a].f<C[b].f;});
    std::map<u64,int> seen; std::vector<Node> NB; NB.reserve(width); for(int i:id){ Node&n=C[i]; if(n.fin){ if(n.f<bestFin.f){H.push_back(CR[i]);bestFin=n;bestFin.hist=(int)H.size()-1;have=true;} continue; } if(have&&n.f>=bestFin.f)break; const Emu&e=n.e; int dn=0; for(int d=0;d<10;d++)dn+=R(e,a_dOn+d); u64 k=(u64)(PX(e)*2)|((u64)(PY(e)*2)<<8)|((u64)((int)(VEL(e,0)*12)&15)<<16)|((u64)((int)(VEL(e,1)*12)&15)<<20)|((u64)(R(e,a_pang)>>4)<<24)|((u64)dn<<28)|((u64)n.sec<<36)|((u64)R(e,a_haskey)<<37)|((u64)R(e,a_kills)<<40)|((u64)(bossO>=0?R(e,a_oHp+bossO)/2:0)<<48); int&s=seen[k]; if(s>=2)continue; s++; H.push_back(CR[i]); NB.push_back(n); NB.back().hist=(int)H.size()-1; if((int)NB.size()>=width)break; }
    B.swap(NB); if(B.empty())break; if(step%10==0){const Emu&e=B[0].e; printf("t %.2fs best %.0f left %.0f at %.1f %.1f key %d secret %d kills %d hp %d ammo %d boss %d  (%d kept, %.0fs)\n",(step+1)*LEN/60.1,B[0].f,value(e,B[0].sec),PX(e),PY(e),R(e,a_haskey),B[0].sec,R(e,a_kills)-kills0,R(e,a_hp),R(e,a_ammo),bossO>=0?R(e,a_oHp+bossO):0,(int)B.size(),el);} }
  if(!have){printf("no way found\n");return 1;} std::vector<A3> r; for(int i=bestFin.hist;i>=0;i=H[i].par){for(int k=H[i].n-1;k>=0;k--)r.push_back(H[i].a[k]);} std::reverse(r.begin(),r.end()); for(auto&a:r)inp.push_back(a);
  static Emu e; e=e0; for(auto&a:r)e.run(a.pad,a.mx,a.mb); printf("DONE part %d in %.2f s, frames %d, score %.0f, kills %d of %d, hp %d ammo %d, secret %d, same end %d\n",lev,r.size()/60.0988,(int)r.size(),bestFin.f,R(e,a_kills)-kills0,R(e0,a_foes),R(e,a_hp),R(e,a_ammo),bestFin.sec,memcmp(e.ram,bestFin.e.ram,0x800)==0);
  h=fopen((out+".sav").c_str(),"wb");fwrite((Nes*)&e,1,sizeof(Nes),h);fclose(h);h=fopen((out+".inp").c_str(),"wb");fwrite(inp.data(),3,inp.size(),h);fclose(h); }
