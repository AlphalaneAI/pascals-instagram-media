# Lifestyle-Reel aus echten Clips: python3 tools/reel_clips.py spec.json out.mp4
# spec: {"music":"lofi|calm|lift|tech|none","segments":[{"clip":"pfad","ss":0,"d":2.5,"t":"Text","hl":["Wort"],"pos":"b|m","cx":0.5,"fs":88}],"handle_last":true}
# Querformat-Clips werden auf 9:16 zugeschnitten (cx = horizontaler Mittelpunkt 0..1). Text liegt im Raster-Ausschnitt (y 240-1680).
import json, sys, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; IVORY=(250,248,243); GOLD=(224,190,100)
FD='/usr/share/fonts/opentype/inter/'
def font(s,w='InterDisplay-Bold.otf'): return ImageFont.truetype(FD+w,s)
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
def overlay(seg,path,handle):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    pos=seg.get('pos','b'); fs=seg.get('fs',92); f=font(fs); lines=wrap(d,seg['t'],f,940) if seg.get('t') else []
    lh=int(fs*1.15); tot=len(lines)*lh
    y=(1500-tot) if pos=='b' else (H-tot)//2
    if lines:  # weicher Verlauf hinter dem Text
        g=Image.new('L',(1,H),0); gd=ImageDraw.Draw(g); top=max(0,y-260)
        for i in range(top,min(H,y+tot+200)): gd.point((0,i),fill=int(150*min(1,(i-top)/260)))
        im.paste(Image.new('RGBA',(W,H),(0,0,0,255)),(0,0),g.resize((W,H)))
    hl=seg.get('hl',[])
    for ln in lines:
        col=GOLD if any(h in ln for h in hl) else IVORY
        d.text((W/2+3,y+4),ln,font=f,fill=(0,0,0,200),anchor='ma'); d.text((W/2,y),ln,font=f,fill=col,anchor='ma'); y+=lh
    if handle: d.text((W/2,1600),'@pascals.solutions',font=font(34,'InterDisplay-Medium.otf'),fill=(235,232,224,255),anchor='ma')
    im.save(path)
spec=json.load(open(sys.argv[1])); out=sys.argv[2]; tmp=tempfile.mkdtemp(); parts=[]; total=0
segs=spec['segments']
for i,s in enumerate(segs):
    ov=f'{tmp}/o{i}.png'; overlay(s,ov,spec.get('handle_last',True) and i==len(segs)-1)
    cx=s.get('cx',0.5); p=f'{tmp}/s{i}.mp4'; d=s['d']; total+=d
    vf=(f"scale=-2:{H}:force_original_aspect_ratio=increase,scale='if(gte(iw,{W}),iw,{W})':'if(gte(ih,{H}),ih,{H})',"
        f"crop={W}:{H}:'min(max(iw*{cx}-{W}/2,0),iw-{W})':0,fps=30,setsar=1,format=yuv420p")
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(s.get('ss',0)),'-t',str(d),'-i',os.path.join(os.environ.get('CLIPS_DIR','clips'),s['clip']),'-i',ov,
        '-filter_complex',f"[0:v]{vf}[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]",'-map','[o]','-an',
        '-c:v','libx264','-preset','veryfast','-crf','18',p],check=True); parts.append(p)
lst=f'{tmp}/l.txt'; open(lst,'w').write(''.join(f"file '{p}'\n" for p in parts))
base=f'{tmp}/base.mp4'; subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy',base],check=True)
if spec.get('music','lofi')=='none':
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',base,'-c:v','copy','-an','-movflags','+faststart',out],check=True)
else:
    wav=f'{tmp}/m.wav'; subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'music.py'),wav,str(total+0.4),spec.get('music','lofi')],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',base,'-i',wav,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],check=True)
print(out,round(total,1),'s')
