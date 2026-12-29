#include "nes.h"
u8 PRG[0x80000];
int main(int c,char**v){ static Emu e; FILE*h=fopen(v[1],"rb"); fread((Nes*)&e,1,sizeof(Nes),h); fclose(h); h=fopen(v[2],"wb"); fwrite(e.ram,1,0x800,h); fwrite(e.wram,1,0x2000,h); fclose(h); }
