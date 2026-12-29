"""Minimal WAD reader for the BSD-licensed Freedoom data."""
import struct,numpy as np
class Wad:
    def __init__(s,p):
        s.b=open(p,'rb').read(); n,o=struct.unpack('<ii',s.b[4:12]); s.l=[]
        for i in range(n):
            a,z,nm=struct.unpack('<ii8s',s.b[o+i*16:o+i*16+16]); s.l.append((nm.rstrip(b'\0').decode('latin1'),a,z))
        s.i={x[0]:k for k,x in enumerate(s.l)}; s.pal=np.frombuffer(s.get('PLAYPAL')[:768],np.uint8).reshape(256,3)
    def get(s,n,off=0): _,a,z=s.l[(s.i[n] if isinstance(n,str) else n)+off]; return s.b[a:a+z]
    def pic(s,n):
        d=s.get(n); w,h,lx,ty=struct.unpack('<4h',d[:8]); im=np.full((h,w),-1,int)
        for x in range(w):
            p=struct.unpack('<i',d[8+x*4:12+x*4])[0]
            while d[p]!=255: y,c=d[p],d[p+1]; im[y:y+c,x]=np.frombuffer(d[p+3:p+3+c],np.uint8)[:h-y]; p+=c+4
        return im,lx,ty
    def rgba(s,n):
        im,lx,ty=s.pic(n); o=np.zeros(im.shape+(4,),np.uint8); m=im>=0; o[m,:3]=s.pal[im[m]]; o[m,3]=255; return o,lx,ty
    def map(s,m):
        k=s.i[m]; f=lambda o,fmt:[struct.unpack(fmt,s.get(k,o)[i:i+struct.calcsize(fmt)]) for i in range(0,len(s.get(k,o)),struct.calcsize(fmt))]
        return dict(things=f(1,'<5h'),lines=f(2,'<7H'),sides=f(3,'<hh8s8s8sH'),verts=f(4,'<hh'),sectors=f(8,'<hh8s8shhh'))
