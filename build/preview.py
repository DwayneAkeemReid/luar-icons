"""Draws docs/preview.png (every icon, by category), docs/preview-<set>.png and the searchable preview.html. Usage: python3 preview.py <pack folder>"""
import sys,os,csv,json
from playwright.sync_api import sync_playwright
from icons import NAMES
O=os.path.abspath(sys.argv[1]); G={}; have=set(NAMES)
for r in csv.DictReader(open(O+'/PROGRESS.csv')):
    if r['icon'] in have: G.setdefault(r['category'],[]).append(r['icon'])
SETS=['colour','glossy','tinted-light','tinted-dark','black','white','black-white']; BG={'tinted-dark':'#1e2429','white':'#1e2429','black-white':'#8a949d'}
A='body{margin:0;font:14px Inter,Helvetica,Arial,sans-serif;color:#22303b;background:#fff}'
im=lambda s,n,w:f'<img src="{O}/{s}/svg/{n}.svg" width={w} height={w}>'
J={}
b=''.join(f'<h2>{c} <span>{len(l)}</span></h2><div class=g>'+''.join(f'<div>{im("colour",n,40)}<b>{n}</b></div>' for n in l)+'</div>' for c,l in G.items())
J['preview']=(1800,f'<style>{A}body{{padding:36px;width:1800px;box-sizing:border-box}}h1{{margin:0 0 4px;font-size:30px}}h2{{margin:28px 0 10px;font-size:19px}}h2 span{{font-weight:400;color:#5a6b7a;font-size:14px}}.g{{display:grid;grid-template-columns:repeat(16,1fr);gap:14px 4px}}.g div{{text-align:center;min-width:0}}b{{display:block;font-weight:400;font-size:10px;line-height:12px;margin-top:4px;overflow-wrap:break-word}}</style><h1>Luar icons</h1>{len(NAMES):,} icons, shown in the colour set{b}')
for s in SETS[1:]: J['preview-'+s]=(1600,f'<style>{A}body{{padding:24px;width:1600px;box-sizing:border-box;background:{BG.get(s,"#f6f8fa")}}}.g{{display:grid;grid-template-columns:repeat(30,1fr);gap:12px 0;justify-items:center}}</style><div class=g>'+''.join(im(s,n,34) for l in G.values() for n in l)+'</div>')
with sync_playwright() as p:
    w=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    for n,(x,h) in J.items():
        open('/tmp/pv.html','w').write('<meta charset=utf8>'+h); g=w.new_page(viewport=dict(width=x,height=900)); g.goto('file:///tmp/pv.html',wait_until='load'); g.screenshot(path=f'{O}/docs/{n}.png',full_page=True); g.close()
    w.close()
open(O+'/preview.html','w').write("""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width"><title>Luar Icons</title><style>
body{margin:0;font:14px Inter,Helvetica,Arial,sans-serif;color:#22303b;background:#fff}header{position:sticky;top:0;display:flex;flex-wrap:wrap;gap:12px;align-items:center;padding:14px 20px;background:#fff;border-bottom:1px solid #d5dee5}h1{font-size:20px;margin:0 12px 0 0}input,select{font:inherit;padding:7px 10px;border:1px solid #a9bccb;border-radius:6px}input[type=search]{width:240px}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:6px;padding:16px}main.dark{background:#1e2429;color:#dbe4eb}main.mid{background:#8a949d;color:#111}figure{margin:0;padding:12px 4px;text-align:center}img{width:48px;height:48px}figcaption{font-size:11px;margin-top:6px;overflow-wrap:anywhere;user-select:all}</style>
<header><h1>Luar Icons</h1><input type=search id=q placeholder="Search icons" aria-label="Search icons"><select id=s aria-label="Set"></select><select id=c aria-label="Category"></select><span id=n></span></header><main id=m></main>
<script>const G="""+json.dumps(G)+""",S="""+json.dumps(SETS)+""",$=i=>document.getElementById(i);
S.forEach(x=>$('s').add(new Option(x)));$('c').add(new Option('All categories',''));Object.keys(G).forEach(x=>$('c').add(new Option(x)));
function draw(){const q=$('q').value.trim().toLowerCase(),s=$('s').value,c=$('c').value;let l=[];for(const k in G)if(!c||c==k)l=l.concat(G[k]);l=l.filter(n=>n.includes(q));$('n').textContent=l.length+' icons';$('m').className=/dark|^white/.test(s)?'dark':s=='black-white'?'mid':'';$('m').innerHTML=l.map(n=>`<figure><img loading=lazy alt="" src="${s}/svg/${n}.svg"><figcaption>${n}</figcaption></figure>`).join('')}
['q','s','c'].forEach(i=>$(i).addEventListener('input',draw));draw()</script></html>""")
