"""Builds the icon pack. Usage: python3 build.py <folder with Bootstrap's svg icons> <output folder>"""
import re,sys,os,io,struct,subprocess,shutil
from concurrent.futures import ThreadPoolExecutor
from svgelements import Path
from PIL import Image
import colour
SRC,OUT=sys.argv[1],sys.argv[2]
SIZES=(16,24,32,48,64,128,256)
STYLES=('glossy','tinted-light','tinted-dark','colour','black','white','black-white')
#  glossy light/mid/dark/edge, tinted top/bottom
PAL=dict(blue=('#93c6ea','#4f95cb','#3579b3','#2a6194','#4a90c6','#3579b3'),green=('#a5dd3c','#66b30d','#4f9a00','#3f7d00','#4c9d0c','#3f8a00'),
 red=('#ff8a5c','#ee4a22','#d23a16','#a62407','#ec4b24','#d23a16'),orange=('#ffc04d','#ff930f','#ee6c00','#c25200','#e27200','#cc5f00'),
 yellow=('#ffe684','#fdc62d','#eb9f0c','#b97a08','#c58600','#b07200'))
DARK=dict(blue=('#97cbf2','#62a8dc'),green=('#a8e052','#78c324'),red=('#ff9075','#f7684a'),orange=('#ffb95c','#f99626'),yellow=('#ffdc70','#efb92f'))
ZOOM={'play':1.4,'pause':1.4,'stop':1.4,'skip-end':1.4}   # small in Bootstrap, enlarged here
ORDER='''file-earmark:blue file-earmark-plus:blue file-earmark-code:blue file-earmark-text:blue folder:yellow folder2-open:yellow folder-plus:yellow floppy:blue files:blue clipboard:blue scissors:blue trash3:blue
arrow-counterclockwise:orange arrow-clockwise:green search:blue pencil:orange play:green pause:orange stop:red skip-end:blue bug:red record-circle:red terminal:blue lightbulb:yellow
gear:blue wrench:orange sliders:blue palette:orange box-seam:orange puzzle:green diagram-3:blue database:blue check-circle:green x-circle:red exclamation-triangle:orange info-circle:blue
question-circle:blue plus-lg:green dash-lg:red x-lg:red window:blue layout-sidebar:blue ui-checks:blue toggle-on:green input-cursor-text:blue table:blue image:blue cursor:blue
ui-radios:blue textarea-t:blue menu-button-wide:blue segmented-nav:blue card-text:blue card-list:blue card-image:blue calendar3:red clock:blue hourglass-split:orange layout-split:blue grid-3x3:blue toggles:green window-stack:blue
list-ul:blue list-ol:blue text-left:blue text-center:blue text-right:blue type-bold:blue type-italic:blue type-underline:blue fonts:blue link-45deg:blue arrow-left:blue arrow-right:blue arrow-up:blue arrow-down:blue arrows-move:blue arrows-fullscreen:blue
zoom-in:green zoom-out:red eye:blue eye-slash:red lock:yellow unlock:yellow key:yellow person:blue house:blue star:orange heart:red download:green upload:orange printer:blue code-slash:blue braces:blue file-earmark-image:blue file-earmark-zip:blue bookmark:red book:blue bar-chart:orange tag:blue'''.split()
ICONS=[x.split(':') for x in ORDER]
THICK={'arrow-counterclockwise':1,'arrow-clockwise':1,'plus-lg':1.3,'dash-lg':1.3,'x-lg':1.3,'sliders':.5,'ui-checks':.05,'input-cursor-text':.15,'scissors':.45,'ui-radios':.05,'textarea-t':.15,'toggles':.05,'list-ul':.5,'list-ol':.3,'text-left':.8,'text-center':.8,'text-right':.8,
 'type-bold':.3,'type-italic':.4,'type-underline':.3,'fonts':.1,'link-45deg':.45,'arrow-left':1,'arrow-right':1,'arrow-up':1,'arrow-down':1,'arrows-move':.5,'arrows-fullscreen':.5,'download':.6,'upload':.6,'code-slash':.6,'braces':.5}
def load(n):
    t=open(f'{SRC}/{n}.svg').read(); o=[]
    for m in re.finditer(r'<(path|circle|rect)\b([^>]*)>',t):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[2]))
        if m[1]=='path': d=a['d']
        elif m[1]=='circle': x,y,r=(float(a[q]) for q in('cx','cy','r')); d=f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0z'
        else: raise SystemExit('rect in '+n)
        o.append((d,' fill-rule="evenodd"' if a.get('fill-rule') else ''))
    return o
def lin(i,*c):
    s=''.join(f'<stop offset="{k/(len(c)-1):g}" stop-color="{x}"/>' for k,x in enumerate(c))
    return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="16">{s}</linearGradient>'
def subs(ps): return [Path(s).d() for d,_ in ps for s in Path(d).as_subpaths()]
def svg(defs,body,vb,uid):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{vb}" height="{vb}" viewBox="0 0 {vb} {vb}"><defs>{defs}</defs>{body}</svg>'
    return s.replace('ID',uid+'-')
LINED={'calendar3','book'}   # the filled twin loses too much detail
BODY={'clipboard':'clipboard-fill','folder-plus':'folder-fill'}   # open outlines that borrow a solid body
def body(n,ps): return subs(load(BODY[n]) if n in BODY else ps)
def zoom(n,b):
    z=ZOOM.get(n.removesuffix('-fill')); return f'<g transform="translate({8-8*z:g} {8-8*z:g}) scale({z})">{b}</g>' if z else b
def glossy(n,c,px):
    L,M,D,E,_,_=PAL[c]; df=lin('IDg',L,M,D); small=px<=16
    if n.endswith('-plus') and not os.path.exists(f'{SRC}/{n}-fill.svg'):   # solid base with a green plus badge
        base=glossy(n[:-5],c,px).split('<defs>')[1].split('</svg>')[0]; dd,bb=base.split('</defs>'); G=PAL['green']
        return svg(dd+lin('IDp',G[0],G[1],G[2]),bb+f'<circle cx="12.2" cy="12" r="3.5" fill="url(#IDp)" stroke="{G[3]}" stroke-width="{0 if small else .4}"/><path d="M12.2 10.1v3.8M10.3 12h3.8" stroke="#fff" stroke-width="1.1" stroke-linecap="round"/>',16,f'g-{n}')
    has=os.path.exists(f'{SRC}/{n}-fill.svg') and n not in LINED
    if n in THICK:
        ps=load(n); w=THICK[n]; at='stroke-linejoin="round" stroke-linecap="round"'
        b='' if small else ''.join(f'<path d="{d}" fill="{E}" stroke="{E}" stroke-width="{w+.55}" {at}/>' for d,_ in ps)
        b+=''.join(f'<path d="{d}" fill="url(#IDg)" stroke="url(#IDg)" stroke-width="{w}" {at}/>' for d,_ in ps)
        k=16/(16+w+(0 if small else .55)); o=8-8*k
        return svg(df,f'<g transform="translate({o:.3f} {o:.3f}) scale({k:.4f})">{b}</g>',16,f'g-{n}')
    if not has and n!='toggle-on':
        ps=load(n); df+=lin('IDe',M if small else D,E)
        return svg(df,''.join(f'<path d="{d}" fill="url(#IDg)"/>' for d in subs(ps))+''.join(f'<path d="{d}"{r} fill="url(#IDe)"/>' for d,r in ps),16,f'g-{n}')
    ps=load(n+'-fill' if has else n); b=''.join(f'<path d="{d}"{r} fill="url(#IDg)"/>' for d,r in ps)
    if not small:
        for i,(d,r) in enumerate(ps):
            df+=f'<clipPath id="IDc{i}"><path d="{d}"{r.replace("fill","clip")}/></clipPath>'
            b+=f'<g clip-path="url(#IDc{i})" fill="none"><path d="{d}" transform="translate(0 .42)" stroke="#fff" stroke-opacity=".55" stroke-width=".5"/><path d="{d}" stroke="{E}" stroke-width=".6"/></g>'
    return svg(df,zoom(n,b),16,f'g-{n}')
def tinted(n,c,px,dark=False):
    L,M,D,E,a,z=PAL[c]; a,z=DARK[c] if dark else (a,z); ps=load(n); df=lin('IDl',a,z)+lin('IDb',L,M)
    return svg(df,zoom(n,f'<g opacity="{.38 if dark else .34}" fill="url(#IDb)">'+''.join(f'<path d="{d}"/>' for d in body(n,ps))+'</g>'+''.join(f'<path d="{d}"{r} fill="url(#IDl)"/>' for d,r in ps)),16,f't-{n}')
def full(n,c,px):
    k=colour.draw(n,px); return svg(k.d,k.o,32,f'c-{n}')
def flat(col):
    return lambda n,c,px: svg('',zoom(n,''.join(f'<path d="{d}"{r} fill="{col}"/>' for d,r in load(n))),16,'m-'+n)
def twotone(n,c,px):   # black lines on a white body, with a white rim so it also shows on dark
    ps=load(n); rim=1.7; z=ZOOM.get(n.removesuffix('-fill'),1); k=16/(16+rim)
    b=f'<g fill="#fff" stroke="#fff" stroke-width="{rim/z:g}" stroke-linejoin="round" stroke-linecap="round">'+''.join(f'<path d="{d}"/>' for d in body(n,ps))+'</g>'+''.join(f'<path d="{d}"{r} fill="#000"/>' for d,r in ps)
    return svg('',f'<g transform="translate({8-8*k:.3f} {8-8*k:.3f}) scale({k:.4f})">{zoom(n,b)}</g>',16,'b-'+n)
MAKE={'glossy':glossy,'tinted-light':tinted,'tinted-dark':lambda n,c,px:tinted(n,c,px,True),'colour':full,'black':flat('#000'),'white':flat('#fff'),'black-white':twotone}
def ico(pngs,path):
    blobs=[]
    for px,p in pngs:
        if px==256: blobs.append((px,open(p,'rb').read())); continue
        im=Image.open(p).convert('RGBA'); a=im.getchannel('A'); fl=im.transpose(Image.FLIP_TOP_BOTTOM); row=((px+31)//32)*4; mask=bytearray()
        for y in range(px-1,-1,-1):
            r=bytearray(row)
            for x in range(px):
                if a.getpixel((x,y))==0: r[x//8]|=128>>(x%8)
            mask+=r
        blobs.append((px,struct.pack('<IiiHHIIiiII',40,px,px*2,1,32,0,0,0,0,0,0)+fl.tobytes('raw','BGRA')+bytes(mask)))
    off=6+16*len(blobs); h=struct.pack('<HHH',0,1,len(blobs)); b=b''
    for px,d in blobs: h+=struct.pack('<BBBBHHII',px%256,px%256,0,0,1,32,len(d),off+len(b)); b+=d
    open(path,'wb').write(h+b)
def one(a):
    st,(n,c)=a; ps=[]
    open(f'{OUT}/{st}/svg/{n}.svg','w').write(MAKE[st](n,c,999))
    for px in SIZES:
        p=f'{OUT}/{st}/png/{px}/{n}.png'; subprocess.run(['rsvg-convert','-w',str(px),'-h',str(px),'-o',p],input=MAKE[st](n,c,px).encode(),check=True); ps.append((px,p))
    ico(ps,f'{OUT}/{st}/ico/{n}.ico')
    if os.path.exists(f'{SRC}/{n}-fill.svg'):       # Bootstrap's filled twin
        if st in('black','white','black-white'): one((st,(n+'-fill',c)))
        else:                                        # same picture once shaded, saved under both names
            for p in ['svg/{}.svg','ico/{}.ico']+[f'png/{x}/{{}}.png' for x in SIZES]: shutil.copy(f'{OUT}/{st}/'+p.format(n),f'{OUT}/{st}/'+p.format(n+'-fill'))
if __name__=='__main__':
    for st in STYLES:
        shutil.rmtree(f'{OUT}/{st}',ignore_errors=True)
        for s in ['svg','ico']+[f'png/{x}' for x in SIZES]: os.makedirs(f'{OUT}/{st}/{s}')
    with ThreadPoolExecutor(8) as ex: list(ex.map(one,[(s,i) for s in STYLES for i in ICONS]))
    print(len(ICONS),'icons x',len(STYLES))
