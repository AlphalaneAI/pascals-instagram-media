from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
FD='/usr/share/fonts/truetype/liberation/'
def F(b,s): return ImageFont.truetype(FD+('LiberationSerif-Bold.ttf' if b else 'LiberationSerif-Regular.ttf'),s)
img=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
blocks=[
 (False,46,"Ich wünsche Dir Frieden,\nLiebe und Gesundheit …",290),
 (False,46,"Bla bla bla",440),
 (True,54,"FUCK THAT SHIT",520),
 (False,46,"Ich wünsche Dir unanständig\nviel Geld, verdammt guten Sex,\nOrgasmen mit Nachhall, wilde Nächte,\nspontane Abenteuer, Lachanfälle bis\nzum Bauchmuskelkater, Menschen\nohne Drama, ein Nervensystem auf\nRuhemodus und Geschichten, die Du\nDeinen Enkeln besser nicht erzählst.",640),
 (False,46,"Mögen Deine Kaffeetassen niemals\nleer, Dein Konto niemals traurig und\nDeine Fuck-it-Momente niemals zu\nwenige sein.",1120),
 (False,46,"Mach Dein Leben verdammt nochmal\nzu einem ganz besonderen.",1380),
]
for b,s,t,y in blocks:
    f=F(b,s)
    for ln in t.split('\n'):
        d.text((W/2+2,y+2),ln,font=f,fill=(0,0,0,110),anchor='ma')
        d.text((W/2,y),ln,font=f,fill=(255,255,255,255),anchor='ma'); y+=int(s*1.18)
img.save('ov2.png')
