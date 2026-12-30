# Text-auf-Video-Reel (Vorbild: «Leute fragen: Was sind deine Hobbys?»). Aufruf: python3 tools/text_reel.py <id>
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont
A='/home/user/krafttagebuch/kunden/marketing/social/assets/'
N=A+'pascal-noah/'
L=A+'lifestyle/'
R={
 'v1':dict(src=N+'pascal-kurzhantel-bank.mp4',ss=8,t=8,y=430,size=56,music='lift',
  text='Leute fragen: „Was sind deine Hobbys?“\n\nBro, ich bin über 30.\n\nKaffee, Gym, meinen 2 Freunden Reels schicken und mich über abgesagte Treffen freuen.'),
 'v2':dict(src=N+'pascal-butterfly.mp4',ss=6,t=6.0,y=430,size=56,music='lift',
  text='Gym-Bro: „Wie viel drückst du?“\n\nIch: „Genug, um es morgen zu spüren.“'),
 'v3':dict(src=N+'pascal-brustpresse.mp4',ss=4,t=6.0,y=430,size=56,music='lift',
  text='Motivation um 6:00: „Ich zieh das durch.“\n\nMotivation um 6:05: Sofa.'),
 'v4':dict(src=N+'pascal-kurzhantel-bank.mp4',ss=24,t=6.0,y=430,size=56,music='lift',
  text='Mein Körper nach dem Training: bereit.\n\nMein Rücken am nächsten Morgen: „Wer bist du?“'),
 'v5':dict(src=N+'pascal-butterfly.mp4',ss=18,t=6.0,y=430,size=56,music='lift',
  text='Ich am 2. Januar: topmotiviert.\n\nIch am 20. Januar: mal sehen.'),
 'v6':dict(src=A+'pascal-meer.mp4',ss=0,t=4.6,y=1040,size=56,music='calm',
  text='Vorsatz 2027: entspannter sein.\n\nTag 1: läuft.'),
 'v7':dict(src=A+'pascal-boot.mp4',ss=0,t=4.7,y=1060,size=56,music='calm',
  text='Freunde: „Wann hast du Zeit?“\n\nIch: „Nach dem Training.“\n\nNach dem Training: „Morgen?“'),
 'w1':dict(src=N+'pascal-kurzhantel-bank.mp4',ss=0,t=8,y=430,size=56,music='lift',text='Leute fragen: „Was sind deine Ziele für dieses Jahr?“\n\nBro, ich will gut schlafen, meine Rechnungen bezahlen, Muskeln aufbauen und meine Ruhe haben.'),
 'w2':dict(src=N+'pascal-brustpresse.mp4',ss=0,t=8,y=430,size=56,music='lift',text='„Warum gehst du eigentlich so selten feiern?“\n\nBro, ich bin über 30. Ich brauche drei Tage Regeneration nach einem Abend, an dem ich um 23:00 Uhr zu Hause war.'),
 'w4':dict(src=L+'pascal-bahnhof-sonnenbrille.mov',ss=0,t=7.3,y=980,size=56,music='calm',text='„Warum meldest du dich so selten bei deinen Freunden?“\n\nBro, wir schicken uns seit 2019 dieselben drei Memes. Die Freundschaft ist stabil.'),
 'w5':dict(src=N+'pascal-kurzhantel-bank.mp4',ss=15,t=8,y=430,size=56,music='lift',text='„Warum trainierst du eigentlich so konsequent?“\n\nBro, meine Persönlichkeit ist noch im Aufbau. Wenigstens die Brust kann ich trainieren.'),
 'w6':dict(src=N+'pascal-brustpresse.mp4',ss=10,t=8,y=430,size=56,music='lift',text='„Was machst du am Samstagabend?“\n\nBro, Mealprep, Gym, Dusche und um 21:30 Uhr so tun, als hätte ich mein Leben im Griff.'),
 'w7':dict(src=L+'pascal-buero-laptop-erzaehlt.mov',ss=4,t=8,y=1000,size=56,music='calm',text='„Wann fühlst du dich endlich erwachsen?“\n\nBro, ich freue mich mittlerweile über einen abgesagten Termin und einen guten Rabatt auf Waschmittel.'),
 'w8':dict(src=N+'pascal-brustpresse.mp4',ss=18,t=8,y=430,size=56,music='lift',text='„Was machst du mit deinem Geld?“\n\nBro, ich investiere, spare und schaue anschliessend trotzdem jeden Tag auf mein Bankkonto.'),
 'w9':dict(src=N+'pascal-kurzhantel-bank.mp4',ss=31,t=8,y=430,size=56,music='lift',text='„Was motiviert dich, jeden Tag ins Gym zu gehen?“\n\nBro, ich habe keine Ahnung, was ich sonst mit meinem Leben anfangen soll. Also trainiere ich.'),
 'w10':dict(src=N+'pascal-butterfly.mp4',ss=20,t=8,y=430,size=56,music='lift',text='„Was bedeutet Luxus für dich?“\n\nBro, eine volle Tankfüllung, acht Stunden Schlaf, keine unbeantworteten Nachrichten und ein Kühlschrank voller Magerquark.'),
 'w11':dict(src='assets/clips/waschmaschine.mp4',ss=0,t=5.7,y=430,size=56,music='lift',text='„Wann hast du eigentlich dein Leben im Griff?“\n\nBro, ich habe gestern eine Waschmaschine gestartet, ohne vorher YouTube zu konsultieren.'),
 'w12':dict(src=A+'pascal-boot.mp4',ss=0,t=4.7,y=830,size=54,music='calm',text='„Warum antwortest du manchmal erst nach drei Tagen?“\n\nBro, ich habe die Nachricht gelesen, innerlich beantwortet und dachte, damit wäre die Sache erledigt.'),
 'w13':dict(src=A+'pascal-meer.mp4',ss=0,t=4.6,y=830,size=54,music='calm',text='„Warum freust du dich so auf die Ferien?“\n\nBro, ich möchte einfach mal an einem anderen Ort sitzen und mir dort keine Gedanken über meine Probleme machen.'),
}
W,H=1080,1920
f=lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',s)
def wrap(d,t,fo,mw):
    out=[]
    for p in t.split('\n'):
        cur=''
        for w in p.split(' '):
            x=(cur+' '+w).strip()
            if d.textlength(x,font=fo)<=mw or not cur: cur=x
            else: out.append(cur); cur=w
        out.append(cur)
    return out
for i in sys.argv[1:]:
    c=R[i]; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); fo=f(c['size']); y=c['y']
    for l in wrap(d,c['text'],fo,860):
        if l: d.text((W/2,y),l,font=fo,fill=(255,250,228),stroke_width=8,stroke_fill=(0,0,0),anchor='ma')
        y+=int(c['size']*1.22)
    im.save(f'text-reels/{i}.png')
    subprocess.run(['python3','tools/music.py',f'text-reels/{i}.wav',str(c['t']),c['music']],check=True,stdout=subprocess.DEVNULL)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(c['ss']),'-t',str(c['t']/2 if c.get('pp') else c['t']),'-i',c['src'],'-i',f'text-reels/{i}.png','-i',f'text-reels/{i}.wav',
      '-filter_complex',('[0:v]split[f][r];[r]reverse[rv];[f][rv]concat=n=2:v=1[l];[l]' if c.get('pp') else '[0:v]')+'scale=%d:%d:force_original_aspect_ratio=increase,crop=1080:1920,fps=30[b]'%(int(1080*c.get('zoom',1)),int(1920*c.get('zoom',1)))+';[b][1:v]overlay=0:0,format=yuv420p[v];[2:a]volume=0.35,afade=t=out:st=%s:d=0.8[a]'%(c['t']-0.8),
      '-map','[v]','-map','[a]','-c:v','libx264','-crf','19','-c:a','aac','-shortest',f'text-reels/{i}.mp4'],check=True)
    import os; os.remove(f'text-reels/{i}.wav'); print(i)
