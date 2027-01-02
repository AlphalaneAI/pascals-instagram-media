// Meme-Reel (Standbild mit Pascal, 3 s, KEIN Zoom) im Stil «ZOOM IN». Aufruf: NODE_PATH=$(npm root -g) node tools/meme_reel.js <id>
const { chromium } = require('playwright'); const { execFileSync } = require('child_process'); const path = require('path'), fs = require('fs');
const FONTS = '/home/user/krafttagebuch/kunden/web/fonts/fonts.css';
const FARBE = { schwarz: ['#34373F', '#0B0D12'], tuerkis: ['#139FA3', '#064E52'], orange: ['#F0702A', '#A33A08'], violett: ['#7A35D9', '#35106E'], gelb: ['#FFC928', '#E09A00'], pink: ['#E8559B', '#9C1D5C'], blau: ['#1D4FD8', '#08206E'], gruen: ['#16894A', '#07401F'] };
const E = {
 f1: { farbe: 'schwarz', klein: 'Neues Jahr', gross: '2027', gag: 'Gleicher Kaffee. Neuer Plan.', bild: 50, text: 'left:110px', out: 'foto-reels/f1' },
 f2: { farbe: 'tuerkis', klein: 'Papa-Modus', gross: 'AN', gag: 'Kaffee. Noch einen. Los.', bild: -430, text: 'left:600px', out: 'foto-reels/f2' },
 f3: { farbe: 'orange', klein: 'Kurzer Blick aufs', gross: 'Budget', gag: 'Ich warte. Du schaffst das.', bild: 50, text: 'left:110px', out: 'foto-reels/f3' },
 f4: { farbe: 'violett', klein: 'Montag.', gross: 'Wieder', gag: 'Der Kaffee weiss Bescheid.', bild: -430, text: 'left:600px', out: 'foto-reels/f4' },
 f5: { farbe: 'gelb', klein: 'Heute ist', gross: 'Freitag', gag: 'Der Kopf ist schon im Wochenende.', bild: 50, text: 'left:110px', out: 'foto-reels/f5' },
 f6: { farbe: 'pink', klein: 'Noch fünf Minuten', gross: 'Später', gag: 'Sagt jeder Papa. Jeden Morgen.', bild: -220, text: 'left:775px', out: 'foto-reels/f6' },
 f7: { farbe: 'blau', klein: 'Dein Konto', gross: 'Spricht', gag: 'Hör ihm ab und zu zu.', bild: 50, text: 'left:110px', out: 'foto-reels/f7' },
 f8: { farbe: 'gruen', klein: 'Sonntags-Plan', gross: 'Sofa', gag: 'Mehr geht nicht. Mehr muss nicht.', bild: -430, text: 'left:600px', out: 'foto-reels/f8' } };
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
 for (const id of process.argv.slice(2)) { const e = E[id], [h, d] = FARBE[e.farbe];
  const html = `/tmp/${id}.html`;
  fs.writeFileSync(html, `<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="file://${FONTS}"><style>
  *{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,sans-serif;font-weight:800;color:${e.farbe==='gelb'?'#14110A':'#fff'};text-transform:uppercase;background:radial-gradient(75% 55% at 35% 45%,${h},${d})}
  .m{position:absolute;top:110px;width:100%;text-align:center;font-size:30px;letter-spacing:.08em;opacity:.85}
  .k,.g{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap;line-height:1}.k{top:262px;font-size:96px}.g{top:365px;letter-spacing:-.02em}
  .t{position:absolute;top:1090px;width:270px;font-size:19px;line-height:1.35;${e.text}}
  img{position:absolute;bottom:0;left:${e.bild}px;height:1100px;filter:drop-shadow(0 20px 40px rgba(0,0,0,.35))}</style>
  <div class="m">Pascal Schwab</div><div class="k">${e.klein}</div><div class="g">${e.gross}</div><img src="file://${path.resolve('assets/pascal-portrait-cutout.png')}"><div class="t">${e.gag}</div>`);
  await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => { const g = document.querySelector('.g'); let s = 260; do { g.style.fontSize = s + 'px'; s -= 4; } while (g.getBoundingClientRect().width > 960); });
  await p.screenshot({ path: e.out + '.png' });
  execFileSync('python3', ['tools/music.py', e.out + '.wav', '3', 'lift']);
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', '3', '-i', e.out + '.png', '-i', e.out + '.wav', '-filter_complex', '[1:a]volume=0.35,afade=t=out:st=2:d=1[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', e.out + '.mp4']);
  fs.unlinkSync(e.out + '.wav'); console.log(id); }
 await b.close(); })();
