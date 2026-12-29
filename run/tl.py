import sys; a,b,sec,per=sys.argv[1:5]; d=open(a+'.inp','rb').read(); o=bytearray(d)
for i in range(int(float(sec)*60)): o+=bytes([16 if i>=40 and (i-40)%int(per)<3 and (i-40)//int(per)<4 else 0,0,0])
open(b+'.inp','wb').write(o)
