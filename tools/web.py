import sys,base64,io,numpy as np
sys.path.insert(0,'tools'); import fd
from PIL import Image
h=open('web/index.src.html',encoding='utf8').read()
for t in range(4):
    r=fd.frame(t,0,64); a=np.zeros(r.shape+(4,),np.uint8)
    for i in(1,2,3): a[r==i]=fd.NES[fd.SPAL[fd.MON[t][2]][i-1]]+(255,)
    b=io.BytesIO(); Image.fromarray(a).save(b,'PNG'); h=h.replace(f'@M{t}@','data:image/png;base64,'+base64.b64encode(b.getvalue()).decode())
h=h.replace('@FPS@',sys.argv[1])
open('web/index.html','w',encoding='utf8').write(h)
open('web/rom.js','w').write('const ROM="'+base64.b64encode(open('DENIS.nes','rb').read()).decode()+'";\n')
