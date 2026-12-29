"""rec.py TAG ROM LUA AVI SECONDS : run MesenCE's core without a window, with every console glitch on, and let it record picture and sound itself"""
import ctypes as C,sys,json,time,os
tag,rom,lua,avi,sec=sys.argv[1:6]; H=os.path.dirname(os.path.abspath(__file__)); E=os.path.normpath(os.path.join(H,'../emu/mesence'))
u16,u32,b=C.c_uint16,C.c_uint32,C.c_bool
def st(n,f): return type(n,(C.Structure,),{'_fields_':f})
KM=st('KM',[('k',u16*23),('c',u16*100)]); KS=st('KS',[('m',KM*4),('t',u32)]); CC=st('CC',[('k',KS),('Type',C.c_int)]); OV=st('OV',[('v',u32*4)])
bl=lambda s:[(x,b) for x in s.split()]
NES=st('NES',[('P1',CC),('P2',CC),('Ex',CC),('S1',CC*4),('SE',CC*4),('Mi',CC),('Ldr',u32),('Auto',b),('Region',C.c_int)]+bl('EnableHdPacks DisableGameDatabase FdsA FdsB FdsC')+[('Vs1',C.c_int),('Vs2',C.c_int)]+bl('SpritesEnabled BackgroundEnabled ForceBg ForceSp RemoveSpriteLimit AdaptiveSpriteLimit EnablePalBorders UseCustomVs')+[('Ov1',OV),('Ov2',OV),('Console',C.c_int)]+bl('DisablePpuReset AllowInvalidInput DisGG DisFl OverW EnableOamDecay EnablePpuOamRowCorruption EnablePpuSpriteEvalBug DisableOamAddrBug DisablePaletteRead DisablePpu2004Reads EnablePpu2000ScrollGlitch EnablePpu2006ScrollGlitch RestrictPpuAccessOnFirstFrame EnableDmcSampleDuplicationGlitch EnableCpuTestMode RandomizeMapperPowerOnState RandomizeCpuPpuAlignment')+[('Ram',C.c_int),('X1',u32),('X2',u32)]+bl('N1 N2 N3 N4 N5 BreakOnCrash')+[('InputScanline',C.c_int32),('Full',b),('Pal',u32*512),('Vol',u32*11),('Epsm',u32),('Pan',u32*11),('Sf',C.c_int),('Sd',C.c_int32*4)])
DBG=st('DBG',[('a',b*46),('gba',C.c_uint8),('w',b),('io',b),('net',b),('to',u32)])
AVI=st('AVI',[('codec',C.c_int),('lvl',u32),('h1',b),('h2',b)])
os.chdir(E); d=C.CDLL(os.path.join(E,'MesenCore.dll')); d.IsRunning.restype=b; d.LoadRom.restype=b; d.AviIsRecording.restype=b
d.GetNesConfig.restype=NES; d.SetNesConfig.argtypes=[NES]; d.SetDebugConfig.argtypes=[DBG]; d.AviRecord.argtypes=[C.c_char_p,AVI]; d.SetEmulationFlag.argtypes=[C.c_int,b]
d.InitDll(); n=d.GetNesConfig(); assert n.InputScanline==241 and n.SpritesEnabled and n.Epsm==100,(n.InputScanline,n.Epsm)
J=json.load(open('settings.json',encoding='utf-8-sig'))['Nes']; n.Pal[:]=(list(J['UserPalette'])+[0]*512)[:512]; n.Vol[:]=[100]*11; n.Pan[:]=[100]*11
n.P1.Type=9; n.P2.Type=2 if os.environ.get("MOUSE") else 0
for k in 'EnableOamDecay EnablePpuOamRowCorruption EnablePpuSpriteEvalBug EnablePpu2000ScrollGlitch EnablePpu2006ScrollGlitch RestrictPpuAccessOnFirstFrame EnableDmcSampleDuplicationGlitch RandomizeMapperPowerOnState RandomizeCpuPpuAlignment'.split(): setattr(n,k,True)
d.SetNesConfig(n); g=DBG(); g.io=True; g.to=30; d.SetDebugConfig(g)
d.InitializeEmu.argtypes=[C.c_char_p,C.c_void_p,C.c_void_p,b,b,b,b]; d.InitializeEmu(os.path.join(E,'home_'+tag).encode(),None,None,True,True,True,True); d.Pause(); d.SetEmulationFlag(0x10,True)
assert d.LoadRom(rom.encode(),b''),'rom'
d.LoadScript.argtypes=[C.c_char_p,C.c_char_p,C.c_char_p,C.c_int32]; s=d.LoadScript(b'play',(os.path.dirname(lua)+'/').encode(),open(lua,'rb').read(),-1)
if avi!='-': d.AviRecord(avi.encode(),AVI(1,6,False,False))
d.SetEmulationFlag(4,True); d.Resume(); t=time.time()
while time.time()-t<float(sec) and d.IsRunning(): time.sleep(.1)
buf=C.create_string_buffer(20000); d.GetScriptLog(s,buf,20000); print(tag,'script',s,'code',d.GetStopCode(),'sec',round(time.time()-t),chr(10).join(l for l in buf.value.decode('utf8','replace').split(chr(10)) if 'Uninit' not in l)[-900:])
d.AviStop(); d.Stop(); d.Release()
