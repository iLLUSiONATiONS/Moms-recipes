"""Crop a card photo and save it for the app, with no location data.
python3 tools/add_photo.py PHOTO ID NUMBER X0 Y0 X1 Y1     (crop box in pixels of the photo)
Writes ID-NUMBER.jpg, a small t/ID-1.jpg for the first photo, and adds both to sw.js."""
import re,sys,json,io
from PIL import Image,ImageOps
src,i,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);box=[int(v) for v in sys.argv[4:8]]
assert re.fullmatch(r'[a-z0-9-]+',i) and 1<=n<=9
im=Image.open(src);icc=im.info.get('icc_profile');im=ImageOps.exif_transpose(im).convert('RGB').crop(box)
kw={'icc_profile':icc} if icc else {}
im.thumbnail((1200,1500));im.save(f'{i}-{n}.jpg',quality=80,**kw);names={'BIG':f'{i}-{n}.jpg'}
if n==1:
    im.thumbnail((360,360));im.save(f't/{i}-1.jpg',quality=78,**kw);names['F']=f't/{i}-1.jpg'
w=open('sw.js').read()
for k,f in names.items():
    m=re.search(r'\b'+k+r'=(\[.*?\])',w);l=json.loads(m[1])
    if f not in l:l.append(f)
    w=w[:m.start(1)]+json.dumps(l)+w[m.end(1):]
open('sw.js','w').write(w);print('saved',names)
