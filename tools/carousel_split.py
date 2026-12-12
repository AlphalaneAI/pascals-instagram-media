# Split-Screen-Karussell (oben Foto + Satzanfang, unten Foto + «ohne …»): python3 tools/carousel_split.py spec.json outdir prefix
# spec: {"imgdir":"...","slides":[{"top":{"img":"a.jpg","cy":0.3,"t":"Text","al":"l|r|c","ty":0.75},"bottom":{...}}, {"single":{"img":"x.jpg","cy":0.4,"t":"Text"}}]}
# Format 1080x1350 (4:5), jede Hälfte 1080x675. NO_SWIPE bleibt ohne Wirkung (kein Hinweis auf dem Bild).
import sys, os, json
from PIL import Image, ImageDraw, ImageFont, ImageOps
W,H=1080,1350; HH=H//2
F=lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',s)
def wrap(d,t,f,mw):
    out=[]
    for p in t.split('\n'):
        c=''
        for w in p.split(' '):
            x=(c+' '+w).strip()
            if d.textlength(x,font=f)<=mw: c=x
            else: out.append(c); c=w
        out.append(c)
    return out
def crop(path,w,h,cy,cx=0.5):
    im=ImageOps.exif_transpose(Image.open(path)).convert('RGB'); r=max(w/im.width,h/im.height)
    im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    y=int(min(max(im.height*cy-h/2,0),im.height-h)); x=int(min(max(im.width*cx-w/2,0),im.width-w))
    return im.crop((x,y,x+w,y+h))
def panel(spec,imgdir,w,h):
    im=crop(os.path.join(imgdir,spec['img']),w,h,spec.get('cy',0.35),spec.get('cx',0.5)); t=spec.get('t')
    if t:
        d=ImageDraw.Draw(im,'RGBA'); fs=spec.get('fs',56); f=F(fs); lines=wrap(d,t,f,w-150); lh=int(fs*1.18); tot=len(lines)*lh
        ty=int(h*spec.get('ty',0.7)); al=spec.get('al','l')
        ov=Image.new('RGBA',(w,h),(0,0,0,0)); od=ImageDraw.Draw(ov)
        top=max(0,ty-90)
        for i in range(top,h): od.line([(0,i),(w,i)],fill=(0,0,0,int(120*min(1,(i-top)/160))))
        im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); d=ImageDraw.Draw(im)
        y=ty
        for ln in lines:
            x={'l':70,'r':w-70,'c':w//2}[al]; a={'l':'la','r':'ra','c':'ma'}[al]
            d.text((x+2,y+3),ln,font=f,fill=(0,0,0),anchor=a); d.text((x,y),ln,font=f,fill=(255,255,255),anchor=a); y+=lh
    return im
spec=json.load(open(sys.argv[1])); out=sys.argv[2]; pre=sys.argv[3]; os.makedirs(out,exist_ok=True); imgdir=spec['imgdir']
for i,s in enumerate(spec['slides']):
    if 'single' in s: im=panel(s['single'],imgdir,W,H)
    else:
        im=Image.new('RGB',(W,H)); im.paste(panel(s['top'],imgdir,W,HH),(0,0)); im.paste(panel(s['bottom'],imgdir,W,H-HH),(0,HH))
    im.save(f'{out}/{pre}-{i+1}.jpg',quality=93)
print(len(spec['slides']),'Bilder')
