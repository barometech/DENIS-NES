#!/bin/bash
# mkplay.sh TAG NAME : lua that replays NAME.inp from power-on state s1 and dumps the memory at the end
ROOT="$(cd .. && (pwd -W 2>/dev/null || pwd))/"
cat > _$1.lua <<L
TAG="$1"
dofile_=nil
D="$ROOT"
local h=io.open(D.."run/s1.mss","rb"); local st=h:read("a"); h:close()
h=io.open(D.."run/$2.inp","rb"); local inp=h:read("a"); h:close(); local N=#inp//3
local P={"right","left","down","up","start","select","b","a"}
local n,loaded=-1,false; local nd=emu.memType.nesDebug
emu.addMemoryCallback(function() if not loaded then loaded=true; emu.loadSavestate(st); n=0 end end,emu.callbackType.exec,0x8000,0xffff)
emu.addEventCallback(function() if n<0 then return end
 if n==N then local t={}; for i=0,0x7ff do t[#t+1]=string.char(emu.read(i,nd)) end; for i=0x6000,0x7fff do t[#t+1]=string.char(emu.read(i,nd)) end; local o=io.open(D.."run/_$1.end","wb"); o:write(table.concat(t)); o:close() end
 if n>=N+${3:-0} then emu.stop(0); return end
 local p,m,b=0,0,0; if n<N then p,m,b=string.byte(inp,n*3+1,n*3+3) end; if m>127 then m=m-256 end
 local t={}; for i=1,8 do t[P[i]]=(p>>(i-1))&1==1 end; emu.setInput(t,0)
 emu.setInput({xOffset=m,yOffset=0,left=b&0x40~=0,right=b&0x80~=0},0,1); n=n+1
end,emu.eventType.inputPolled)
L
