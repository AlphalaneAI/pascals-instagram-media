from PIL import Image, ImageDraw, ImageFont
import subprocess
FD='/usr/share/fonts/opentype/inter/'
def F(w,s): return ImageFont.truetype(FD+{'b':'InterDisplay-Bold.otf','sb':'InterDisplay-SemiBold.otf','m':'InterDisplay-Medium.otf'}[w],s)
W,H=1080,1920
img=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
# dunkler Verlauf hinter dem Textblock (Person bleibt sichtbar)
for y in range(H):
    a=0
    if 230<y<1330:
        t=min((y-230)/120,(1330-y)/120,1); a=int(120*t)
    d.line([(0,y),(W,y)],fill=(10,10,14,a))
def wrap(t,f,mw):
    out=[];cur=''
    for w in t.split():
        c=(cur+' '+w).strip()
        if d.textlength(c,font=f)<=mw: cur=c
        else: out.append(cur);cur=w
    out.append(cur);return out
blocks=[
 ('m',44,"Ich wünsche dir Glück, Erfolg\nund Gesundheit …",(255,255,255),40),
 ('m',44,"Bla bla bla",(255,255,255),40),
 ('b',62,"Das wünscht jeder.",(232,190,90),56),
 ('m',40,"Ich wünsche dir 2027 einen freien Samstag pro Monat, Kaffee, der noch warm ist, wenn du ihn trinkst, Meetings, die eine Mail gewesen wären, Lachen bis zum Muskelkater und eine Gewohnheit, die bleibt.",(255,255,255),44),
 ('m',40,"Mögen deine Akkus nie leer, dein Kalender nie voll und dein «Später» nie zu lang sein.",(255,255,255),44),
 ('m',40,"Mach dein Jahr richtig zu einem besonderen.",(255,255,255),0),
]
y=250
for w,s,t,c,gap in blocks:
    f=F(w,s)
    for para in t.split('\n'):
        for ln in wrap(para,f,880):
            d.text((W/2,y),ln,font=f,fill=c,anchor='ma'); y+=int(s*1.28)
    y+=gap
print('Textende',y)
f=F('sb',34); d.text((W/2,1500),'@pascals.solutions',font=f,fill=(255,255,255,200),anchor='ma')
img.save('ov.png')
