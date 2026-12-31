"""Draws the banners and style strips for the README. Usage: python3 page_images.py <pack folder>"""
import sys,os
from playwright.sync_api import sync_playwright
O=os.path.abspath(sys.argv[1]); os.makedirs(O+'/docs',exist_ok=True)
im=lambda s,n,w:f'<img src="{O}/{s}/png/128/{n}.png" width={w} height={w}>'
A='folder2-open floppy search pencil play bug terminal palette puzzle box-seam database calendar3 clock person key book lightbulb heart'.split()
S='folder floppy search play bug terminal gear check-circle house star'.split()
F='font-family:Inter,Helvetica,Arial,sans-serif'
def banner(dark):
    bg,fg,sub=('#1e2429','#ffffff','#aab6c0') if dark else('#f3f7fa','#1f2d38','#566573')
    st='glossy' if dark else 'colour'
    g=''.join(im(st,n,56) for n in A)
    return 1280,320,f'<div style="width:1280px;height:320px;box-sizing:border-box;padding:0 64px;background:{bg};border-radius:16px;display:flex;align-items:center;justify-content:space-between;{F}"><div><div style="font-size:60px;font-weight:700;letter-spacing:-1.5px;color:{fg}">Luar Icons</div><div style="font-size:22px;color:{sub};margin-top:8px">Icons for the Luar IDE</div></div><div style="display:grid;grid-template-columns:repeat(6,56px);gap:24px 34px">{g}</div></div>'
def strip(st,bg): return 520,64,f'<div style="width:520px;height:64px;background:{bg};border-radius:10px;display:flex;align-items:center;justify-content:space-around;padding:0 8px;box-sizing:border-box">'+''.join(im(st,n,32) for n in S)+'</div>'
L,K='#f3f7fa','#1e2429'
J={'banner-light':banner(0),'banner-dark':banner(1),'style-glossy':strip('glossy',L),'style-tinted-light':strip('tinted-light',L),'style-tinted-dark':strip('tinted-dark',K),'style-colour':strip('colour',L),'style-black':strip('black',L),'style-white':strip('white',K),'style-black-white':strip('black-white','#8a949d')}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(device_scale_factor=2)
    for n,(w,h,x) in J.items():
        open('/tmp/pi.html','w').write('<meta charset=utf8><body style="margin:0;background:transparent">'+x); g.set_viewport_size(dict(width=w,height=h)); g.goto('file:///tmp/pi.html'); g.wait_for_timeout(150); g.screenshot(path=f'{O}/docs/{n}.png',omit_background=True)
    b.close()
