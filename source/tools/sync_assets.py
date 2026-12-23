"""Copy the web app into the Android project, with its library and font inside. Also lowers the code to what an old WebView (Chrome 80) understands.
usage: sync_assets.py LEAFLET_DIST FONT_DIR ESBUILD_BIN"""
import sys, re, shutil, pathlib, subprocess
root=pathlib.Path(__file__).parent.parent; s=root/'site'; o=root/'android/app/src/main/assets'; lf,fd=map(pathlib.Path,sys.argv[1:3]); esb=sys.argv[3]
for f in s.glob('*.json'): shutil.copy(f,o)
js=subprocess.run([esb,str(s/'app.js'),'--target=chrome80','--charset=utf8'],check=True,capture_output=True,text=True).stdout
(o/'app.js').write_text("if(!Object.hasOwn)Object.hasOwn=(a,k)=>Object.prototype.hasOwnProperty.call(a,k);\n"+js)
shutil.copy(lf/'leaflet.js',o/'leaflet.js'); shutil.copy(lf/'leaflet.css',o/'leaflet.css')
css=''
for sub,rng in (('arabic','U+0600-06FF,U+0750-077F,U+200C-200F,U+FB50-FDFF,U+FE70-FEFF'),('latin','U+0000-00FF,U+2000-206F')):
    f=next(fd.glob(f'files/*{sub}-wght-normal.woff2')); shutil.copy(f,o/f'font-{sub}.woff2')
    css+=f"@font-face{{font-family:'Readex Pro';font-weight:160 700;src:url(font-{sub}.woff2) format('woff2');unicode-range:{rng}}}"
h=(s/'index.html').read_text()
h=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>',f'<style>{css}</style>',h)
h=re.sub(r'https://cdnjs[^"]*leaflet\.min\.(css|js)',r'leaflet.\1',h).replace('<claude-share></claude-share>','')
# light-dark() and inset need a recent WebView: turn them into variables with a dark media query, and four sides
pairs=[]
def ld(m):
    v=(m[1],m[2]); pairs.append(v) if v not in pairs else None; return f'var(--ld{pairs.index(v)})'
h=re.sub(r'light-dark\((#\w+),(#\w+)\)',ld,h).replace('inset:0','top:0;right:0;bottom:0;left:0')
v=lambda i:''.join(f'--ld{n}:{p[i]};' for n,p in enumerate(pairs))
h=h.replace('<style>\n:root{color-scheme',f'<style>\n:root{{{v(0)}}}@media(prefers-color-scheme:dark){{:root{{{v(1)}}}}}\n:root{{color-scheme',1)
assert '--ld0:' in h and 'light-dark' not in h
assert 'cdnjs' not in h and 'googleapis' not in h
(o/'index.html').write_text(h)
