# Angepinnte Firmen-Karussells: python3 tools/pinned.py spec.json outdir
import sys, os, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1350; FD='/usr/share/fonts/opentype/inter/'
def F(w,s): return ImageFont.truetype(FD+{'b':'InterDisplay-Bold.otf','m':'InterDisplay-Medium.otf','sb':'InterDisplay-SemiBold.otf','x':'InterDisplay-ExtraBold.otf'}[w],s)
def hexc(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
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
def cover(img,w,h,yb=0.2):
    r=max(w/img.width,h/img.height); img=img.resize((int(img.width*r)+1,int(img.height*r)+1),Image.LANCZOS)
    x=(img.width-w)//2; y=int((img.height-h)*yb); return img.crop((x,y,x+w,y+h))
spec=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
base=os.path.dirname(os.path.abspath(sys.argv[1]))
def asset(n): return Image.open(os.path.join(base,'assets',n))
T=spec['theme']; BG=hexc(T['bg']); AC=hexc(T['accent']); AC2=hexc(T.get('accent2',T['accent'])); TX=hexc(T.get('text','#F7F5F0')); MU=hexc(T.get('muted','#A9A7B3'))
N=len(spec['slides'])+1
def logo_badge(im,y=70):
    L=spec['logo']; lg=asset(L['file']).convert('RGBA'); lh=L.get('h',90); lg=lg.resize((int(lg.width*lh/lg.height),lh),Image.LANCZOS)
    d=ImageDraw.Draw(im,'RGBA'); tw=0; f=F('b',40)
    if L.get('text'): tw=d.textlength(L['text'],font=f)+24
    bw=lg.width+tw+48; d.rounded_rectangle([60,y,60+bw,y+lh+36],radius=28,fill=(10,10,14,215))
    im.paste(lg,(84,y+18),lg)
    if L.get('text'): d.text((84+lg.width+24,y+18+lh/2),L['text'],font=f,fill=(255,255,255),anchor='lm')
# Cover
c=spec['cover']; im=cover(asset(c['photo']).convert('RGB'),W,H,c.get('yb',0.2))
ov=Image.new('L',(W,H),0); od=ImageDraw.Draw(ov)
for i in range(H): od.line([(0,i),(W,i)],fill=int(240*min(1,max(0,(i-560)/520))))
im=Image.composite(Image.new('RGB',(W,H),BG),im,ov); logo_badge(im)
d=ImageDraw.Draw(im); y=c.get('y',860)
d.text((70,y),c['kicker'].upper(),font=F('sb',30),fill=AC); y+=56
for ln in wrap(d,c['title'],F('x',78),950):
    col=AC2 if any(h in ln for h in c.get('hl',[])) else TX
    d.text((70,y),ln,font=F('x',78),fill=col); y+=88
if not os.environ.get('NO_SWIPE'): d.text((W-70,1300),'Swipe →',font=F('m',30),fill=MU,anchor='rs')
im.save(f'{out}/01.jpg',quality=93)
for i,s in enumerate(spec['slides']):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im,'RGBA')
    # subtle glow
    g=Image.new('RGB',(W,H),BG); gd=ImageDraw.Draw(g); gd.ellipse([600,-300,1400,500],fill=tuple(int(BG[k]*0.5+AC[k]*0.5) for k in range(3))); g=g.filter(ImageFilter.GaussianBlur(160)); im=Image.blend(im,g,0.55); d=ImageDraw.Draw(im,'RGBA')
    if T.get('mark') and not s.get('img') and not s.get('cta'):
        mk=asset(T['mark']).convert('RGBA'); ms=T.get('mark_size',640); mk=mk.resize((ms,int(mk.height*ms/mk.width)),Image.LANCZOS)
        a=mk.split()[3].point(lambda v:int(v*T.get('mark_alpha',0.13))); mk.putalpha(a); im.paste(mk,(W-ms+120,H-mk.height+60),mk); d=ImageDraw.Draw(im,'RGBA')
    d.text((70,80),s.get('tag','').upper(),font=F('sb',28),fill=AC); d.text((W-70,80),f'{i+2}/{N}',font=F('m',28),fill=MU,anchor='ra')
    y=s.get('y',230); mw=s.get('mw',940)
    for ln in wrap(d,s['t'],F('x',s.get('size',74)),mw):
        col=AC2 if any(h in ln for h in s.get('hl',[])) else TX
        d.text((70,y),ln,font=F('x',s.get('size',74)),fill=col); y+=int(s.get('size',74)*1.16)
    y+=30
    if s.get('body'):
        d.line([(70,y),(170,y)],fill=AC,width=6); y+=50
        for ln in wrap(d,s['body'],F('m',46),mw): d.text((70,y),ln,font=F('m',46),fill=(225,223,230)); y+=64
    if s.get('list'):
        y+=10
        for it in s['list']:
            d.ellipse([72,y+17,92,y+37],fill=AC)
            ls=wrap(d,it,F('m',43),880)
            for ln in ls: d.text((112,y),ln,font=F('m',43),fill=(235,233,240)); y+=58
            y+=18
    if s.get('img'):
        sc=asset(s['img']).convert('RGBA'); ih=s.get('ih',560); sc=sc.resize((int(sc.width*ih/sc.height),ih),Image.LANCZOS)
        x=s.get('ix',(W-sc.width)//2); im.paste(sc,(x,H-ih-s.get('ib',90)),sc)
    if s.get('quote'):
        q=s['quote']; y+=20; d.rounded_rectangle([60,y,W-60,y+q.get('h',330)],radius=30,fill=(255,255,255,18),outline=AC,width=2)
        yy=y+40
        for ln in wrap(d,'«'+q['text']+'»',F('m',38),860): d.text((100,yy),ln,font=F('m',38),fill=TX); yy+=54
        d.text((100,yy+14),q['src'],font=F('sb',30),fill=AC)
    if s.get('note'):
        ny=1235
        for ln in reversed(wrap(d,s['note'],F('m',24),940)): d.text((70,ny),ln,font=F('m',24),fill=MU); ny-=32
    if s.get('cta'):
        p=cover(asset(s['cta']['photo']).convert('RGB'),300,300,0.1); m=Image.new('L',(300,300),0); ImageDraw.Draw(m).ellipse([0,0,299,299],fill=255)
        im.paste(p,(70,H-460),m); d.ellipse([66,H-464,374,H-156],outline=AC,width=5)
        yy=H-430
        for ln in wrap(d,s['cta']['text'],F('b',40),600): d.text((410,yy),ln,font=F('b',40),fill=TX); yy+=52
        d.text((410,yy+10),s['cta']['sub'],font=F('m',32),fill=AC)
    d.text((70,1290),'@pascals.solutions',font=F('m',26),fill=MU)
    im.save(f'{out}/{i+2:02d}.jpg',quality=93)
print(out,N)
