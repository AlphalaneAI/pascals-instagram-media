# Karussell-Bilder (4:5) als 9:16-Slideshow-Reel für Facebook: python3 tools/carousel_to_reel.py out.mp4 bild1.jpg bild2.jpg ...
import sys, subprocess, os, tempfile
out=sys.argv[1]; imgs=sys.argv[2:]; d=3.2; xf=0.4; fps=30
tmp=tempfile.mkdtemp(); parts=[]
for i,im in enumerate(imgs):
    p=f'{tmp}/{i}.mp4'; fr=int((d+xf)*fps)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',im,'-vf',
      f"scale=1080:1350,pad=1080:1920:0:285:color=0x12141A,zoompan=z='1+0.02*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps={fps},format=yuv420p",
      '-frames:v',str(fr),'-c:v','libx264','-preset','veryfast','-crf','20',p],check=True); parts.append(p)
inp=[]; [inp.extend(['-i',p]) for p in parts]
fc=''; prev='[0:v]'; off=0
for i in range(1,len(parts)):
    off+=d; fc+=f"{prev}[{i}:v]xfade=transition=fade:duration={xf}:offset={off:.2f}[v{i}];"; prev=f'[v{i}]'
total=d*len(parts)+xf
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'music.py'),tmp+'/m.wav',str(total+0.5),'calm'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-i',tmp+'/m.wav','-filter_complex',fc.rstrip(';'),'-map',prev,'-map',f'{len(parts)}:a','-c:v','libx264','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',out],check=True)
print(out,round(total,1))
