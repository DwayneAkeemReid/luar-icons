"""Draws docs/preview.png from the finished PNG files. Usage: python3 preview.py <pack folder>"""
import sys,os
from playwright.sync_api import sync_playwright
import re
O=os.path.abspath(sys.argv[1]); src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'build.py')).read()
N=[x.split(':')[0] for x in re.search(r"ORDER='''(.*?)'''",src,re.S)[1].split()]
im=lambda s,n,p,w:f'<img src="{O}/{s}/png/{p}/{n}.png" width={w} height={w}>'
def grid(s,dk): return f'<div class="g {dk}">'+''.join(f'<div>{im(s,n,128,SZ(s))}</div>' for n in N)+'</div>'
SZ=lambda s:34 if s=='black-white' else 48
def key(): return '<div class=k>'+''.join(f'<div>{im("colour",n,32,32)}<span>{n}</span></div>' for n in N)+'</div>'
def lad(s,dk): return f'<div class="l {dk}">'+''.join('<p>'+''.join(im(s,N[i],p,p) for i in(2,5,7,14,16,20,24,33))+'</p>' for p in(16,24,32,48))+'</div>'
H=f'''<style>body{{margin:0;padding:40px;width:1560px;box-sizing:border-box;font:14px Inter,Helvetica,Arial,sans-serif;color:#22303b;background:#fff}}h1{{margin:0 0 4px;font-size:28px}}h2{{margin:30px 0 10px;font-size:19px}}h2 span{{font-weight:400;font-size:14px;color:#5a6b7a;margin-left:8px}}.g{{display:grid;grid-template-columns:repeat(10,1fr);gap:14px 0;padding:20px 12px;border-radius:10px;background:#f6f8fa;flex:1}}.g div{{text-align:center;height:52px}}.d{{background:#1e2429}}.m{{background:#8a949d}}.w{{display:flex;gap:20px}}.one{{grid-template-columns:repeat(20,1fr)}}.l{{flex:1;background:#f6f8fa;border-radius:10px;padding:8px 14px}}.l p{{margin:8px 0;display:flex;gap:8px;align-items:center}}.d.l,.d.g{{background:#1e2429}}.k{{display:grid;grid-template-columns:repeat(10,1fr);gap:14px 6px}}.k div{{text-align:center}}.k span{{display:block;font-size:12px;margin-top:4px}}</style>
<h1>Luar icons</h1>{len(N)} icons in three shaded styles, plus black and white
<h2>1. Glossy <span>for light and dark backgrounds</span></h2><div class=w>{grid('glossy','')}{grid('glossy','d')}</div>
<h2>2. Tinted <span>one version for light backgrounds, one for dark</span></h2><div class=w>{grid('tinted-light','')}{grid('tinted-dark','d')}</div>
<h2>3. Colour <span>for light backgrounds</span></h2>{grid('colour','one')}
<h2>4. Black and white <span>plain black for light backgrounds, plain white for dark</span></h2><div class=w>{grid('black','')}{grid('white','d')}</div>
<h2>5. Two-tone <span>the same files on light, mid grey and dark</span></h2><div class=w>{grid('black-white','')}{grid('black-white','m')}{grid('black-white','d')}</div>
<h2>Actual sizes <span>16, 24, 32 and 48 px</span></h2><div class=w>{lad('glossy','')}{lad('tinted-light','')}{lad('colour','')}</div><div class=w style='margin-top:20px'>{lad('glossy','d')}{lad('tinted-dark','d')}{lad('white','d')}</div><div class=w style='margin-top:20px'>{lad('black','')}{lad('black-white','')}{lad('black-white','d')}</div>
<h2>Names</h2>{key()}'''
open('/tmp/pv.html','w').write('<meta charset=utf8>'+H)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport=dict(width=1560,height=900)); g.goto('file:///tmp/pv.html'); g.wait_for_timeout(500); g.screenshot(path=O+'/docs/preview.png',full_page=True); b.close()
