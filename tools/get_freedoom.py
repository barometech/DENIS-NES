"""Downloads Freedoom 0.13.0 (BSD) from its official GitHub release, checks the hashes and puts the two WAD files where the build looks for them."""
import hashlib,io,os,urllib.request,zipfile
URL='https://github.com/freedoom/freedoom/releases/download/v0.13.0/freedoom-0.13.0.zip'
SHA={'freedoom1.wad':'7323bcc168c5a45ff10749b339960e98314740a734c30d4b9f3337001f9e703d','freedoom2.wad':'a8772e088847032510d97ba2312406a6998f21cbab44d4ff10696faa9c0ecd4b'}
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets/freedoom'); ok=lambda n,b:hashlib.sha256(b).hexdigest()==SHA[n]
if all(os.path.exists(f'{D}/{n}') and ok(n,open(f'{D}/{n}','rb').read()) for n in SHA): print('Freedoom is already here'); raise SystemExit
z=zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(URL).read()))
for p in z.namelist():
    n=os.path.basename(p)
    if n in SHA:
        b=z.read(p); assert ok(n,b),'wrong hash: '+n; open(f'{D}/{n}','wb').write(b); print(n,len(b))
