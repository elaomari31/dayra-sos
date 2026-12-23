"""Make the installable web version in web/. Run sync_assets.py first."""
import shutil,pathlib,subprocess,sys
from PIL import Image,ImageDraw
r=pathlib.Path(__file__).parent.parent;a=r/'android/app/src/main/assets';w=r/'web';esb=sys.argv[1]
for f in a.iterdir(): shutil.copy(f,w)
for n in ('sw.js','manifest.webmanifest'): shutil.copy(r/'web-src'/n,w)
(w/'pwa.js').write_text(subprocess.run([esb,str(r/'web-src/pwa.js'),'--target=chrome80,safari14','--charset=utf8'],check=True,capture_output=True,text=True).stdout)
h=(w/'index.html').read_text()
h=h.replace('<style>','<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png"><meta name="theme-color" content="#075e68">\n<style>',1).replace('<script src="app.js">','<script src="pwa.js"></script>\n<script src="app.js">')
assert 'pwa.js' in h;(w/'index.html').write_text(h);(w/'.nojekyll').write_text('')
m=Image.new('RGB',(1024,1024),'#075e68');d=ImageDraw.Draw(m)
for q,c in ((330,'#f2b11d'),(236,'#d92c1c')): d.ellipse((512-q,512-q,512+q,512+q),fill=c)
d.rounded_rectangle((476,370,548,560),24,fill='white');d.ellipse((472,590,552,670),fill='white')
for s in (192,512): m.resize((s,s),Image.LANCZOS).save(w/f'icon-{s}.png')
