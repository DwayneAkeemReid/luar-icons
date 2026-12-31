"""Builds the icon pack. Usage: python3 build.py <folder with Bootstrap's svg icons> <output folder>"""
import math,re,sys,os,io,struct,subprocess,shutil
from concurrent.futures import ProcessPoolExecutor
from svgelements import Path
from PIL import Image
import colour
from icons import ICONS
SRC,OUT=sys.argv[1],sys.argv[2]
colour.SRC=SRC
QUICK='--svg' in sys.argv      # only the SVG files
SIZES=(16,24,32,48,64,128,256)
STYLES=('glossy','tinted-light','tinted-dark','colour','black','white','black-white')
#  glossy light/mid/dark/edge, tinted top/bottom
PAL=dict(blue=('#93c6ea','#4f95cb','#3579b3','#2a6194','#4a90c6','#3579b3'),green=('#a5dd3c','#66b30d','#4f9a00','#3f7d00','#4c9d0c','#3f8a00'),
 red=('#ff8a5c','#ee4a22','#d23a16','#a62407','#ec4b24','#d23a16'),orange=('#ffc04d','#ff930f','#ee6c00','#c25200','#e27200','#cc5f00'),
 yellow=('#ffe684','#fdc62d','#eb9f0c','#b97a08','#c58600','#b07200'))
DARK=dict(blue=('#97cbf2','#62a8dc'),green=('#a8e052','#78c324'),red=('#ff9075','#f7684a'),orange=('#ffb95c','#f99626'),yellow=('#ffdc70','#efb92f'))
ZOOM={'play':1.4,'pause':1.4,'stop':1.4,'skip-end':1.4}   # small in Bootstrap, enlarged here
THICK={'arrow-counterclockwise':1,'arrow-clockwise':1,'plus-lg':1.3,'dash-lg':1.3,'x-lg':1.3,'sliders':.5,'ui-checks':.05,'input-cursor-text':.15,'scissors':.45,'ui-radios':.05,'textarea-t':.15,'toggles':.05,'list-ul':.5,'list-ol':.3,'text-left':.8,'text-center':.8,'text-right':.8,
 'type-bold':.3,'type-italic':.4,'type-underline':.3,'fonts':.1,'link-45deg':.45,'arrow-left':1,'arrow-right':1,'arrow-up':1,'arrow-down':1,'arrows-move':.5,'arrows-fullscreen':.5,'download':.6,'upload':.6,'code-slash':.6,'braces':.5}
def lines(n):      # extra thickness for later icons made only of open lines, 0 when the icon encloses an area
    def ink(paths):
        t='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16">'+''.join(f'<path d="{d}"{r}/>' for d,r in paths)+'</svg>'
        im=Image.open(io.BytesIO(subprocess.run(['rsvg-convert','-w','64','-h','64'],input=t.encode(),capture_output=True,check=True).stdout)).convert('RGBA').getchannel('A'); return sum(i*v for i,v in enumerate(im.histogram()))/255/16
    ps=load(n); a=ink(ps); sil=ink([(d,'') for d in subs(ps)])
    if a<.86*sil: return 0
    per=sum(sum(math.dist(p.point((i+1)/12),p.point(i/12)) for i in range(12)) for d,_ in ps for p in Path(d).as_subpaths() for p in [Path(p)])
    return 0 if 2*a/per>1.9 else .9 if per<48 else .45 if per<95 else .2
THICK.update({q:.12 for q in ['border','body-text','list-columns','list-columns-reverse','blockquote-left','blockquote-right','grip-horizontal','grip-vertical']+['border-'+x for x in 'bottom center inner left middle right top'.split()]})
def load(n):
    t=open(f'{SRC}/{n}.svg').read(); o=[]
    for m in re.finditer(r'<(path|circle|rect)\b([^>]*)>',t):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[2]))
        if m[1]=='path': d=a['d']
        elif m[1]=='circle': x,y,r=(float(a[q]) for q in('cx','cy','r')); d=f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0z'
        else:
            x,y,w,h=(float(a.get(q,0)) for q in('x','y','width','height')); r=float(a.get('rx') or 0); d=f'M{x+r} {y}h{w-2*r}a{r} {r} 0 0 1 {r} {r}v{h-2*r}a{r} {r} 0 0 1 {-r} {r}h{2*r-w}a{r} {r} 0 0 1 {-r} {-r}v{2*r-h}a{r} {r} 0 0 1 {r} {-r}z'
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
BODY.update({n:'folder-fill' for n in('folder-check','folder-minus','folder-x')})
PAGE='M4 0h5.500L14 4.500V11H2V2a2 2 0 0 1 2-2z'; COVER='M3 .5h10a1.500 1.500 0 0 1 1.500 1.500v12a1.500 1.500 0 0 1-1.500 1.500H3A1.500 1.500 0 0 1 1.500 14V2A1.500 1.500 0 0 1 3 .5z'
def twin(n):       # Bootstrap's filled version, under either way of naming it
    if os.path.exists(f'{SRC}/{n}-fill.svg'): return n+'-fill'
    if '-fill-' in n: return n
    a,_,b=n.partition('-')
    return f'{a}-fill-{b}' if b and os.path.exists(f'{SRC}/{a}-fill-{b}.svg') else None
def body(n,ps):
    if n.startswith('filetype-'): return [PAGE]
    if n.startswith('journal') and n!='journals': return [COVER]
    t=twin(n); return subs(load(BODY[n]) if n in BODY else load(t) if t and t not in(n,n+'-fill') else ps)
def zoom(n,b):
    z=ZOOM.get(n.removesuffix('-fill')); return f'<g transform="translate({8-8*z:g} {8-8*z:g}) scale({z})">{b}</g>' if z else b
def letters(n,fill):      # the lettering of a file type icon without the page outline
    o=''
    for d,r in load(n):
        P=[q for q in Path(d).as_subpaths()]; q=[Path(x) for x in P]; q=[x for x in q if x.bbox()[3]-x.bbox()[1]<9]; j=' '.join(x.d(relative=False) for x in q)
        if j: o+=f'<path d="{j}"{r} fill="{fill}" stroke="{fill}" stroke-width=".150"/>'
    return o
def glossy(n,c,px):
    L,M,D,E,_,_=PAL[c]; df=lin('IDg',L,M,D); small=px<=16
    if n.startswith('filetype-'):   # solid page above, plain letters below
        return svg(df,f'<path d="{PAGE}" fill="url(#IDg)"'+('' if small else f' stroke="{E}" stroke-width=".5"')+'/><path d="M9.500 0v3A1.500 1.500 0 0 0 11 4.500h3z" fill="#fff" fill-opacity=".6"/>'+letters(n,E),16,f'g-{n}')
    BG={'folder-plus':('green','M12.2 10.1v3.8M10.3 12h3.8'),'folder-check':('green','M10.500 12.100l1.200 1.300 2.200-2.500'),'folder-minus':('orange','M10.300 12h3.800'),'folder-x':('red','M10.900 10.700l2.600 2.600M13.500 10.700l-2.600 2.600')}
    if n in BG:   # solid base with a badge
        base=glossy('folder',c,px).split('<defs>')[1].split('</svg>')[0]; dd,bb=base.split('</defs>'); G=PAL[BG[n][0]]
        return svg(dd+lin('IDp',G[0],G[1],G[2]),bb+f'<circle cx="12.2" cy="12" r="3.5" fill="url(#IDp)" stroke="{G[3]}" stroke-width="{0 if small else .4}"/><path d="{BG[n][1]}" fill="none" stroke="#fff" stroke-width="1.1" stroke-linecap="round"/>',16,f'g-{n}')
    has=twin(n) if n not in LINED else None
    if n not in THICK and n in colour.COL and not has: THICK[n]=lines(n)
    if THICK.get(n):
        ps=load(n); w=THICK[n]; at='stroke-linejoin="round" stroke-linecap="round"'
        b='' if small else ''.join(f'<path d="{d}" fill="{E}" stroke="{E}" stroke-width="{w+.55}" {at}/>' for d,_ in ps)
        b+=''.join(f'<path d="{d}" fill="url(#IDg)" stroke="url(#IDg)" stroke-width="{w}" {at}/>' for d,_ in ps)
        k=16/(16+w+(0 if small else .55)); o=8-8*k
        return svg(df,f'<g transform="translate({o:.3f} {o:.3f}) scale({k:.4f})">{b}</g>',16,f'g-{n}')
    if not has and n!='toggle-on':
        ps=load(n); df+=lin('IDe',M if small else D,E)
        return svg(df,''.join(f'<path d="{d}" fill="url(#IDg)"/>' for d in subs(ps))+''.join(f'<path d="{d}"{r} fill="url(#IDe)"/>' for d,r in ps),16,f'g-{n}')
    ps=load(has or n); b=''.join(f'<path d="{d}"{r} fill="url(#IDg)"/>' for d,r in ps)
    if not small:
        for i,(d,r) in enumerate(ps):
            df+=f'<clipPath id="IDc{i}"><path d="{d}"{r.replace("fill","clip")}/></clipPath>'
            b+=f'<g clip-path="url(#IDc{i})" fill="none"><path d="{d}" transform="translate(0 .42)" stroke="#fff" stroke-opacity=".55" stroke-width=".5"/><path d="{d}" stroke="{E}" stroke-width=".6"/></g>'
    return svg(df,zoom(n,b),16,f'g-{n}')
def tinted(n,c,px,dark=False):
    L,M,D,E,a,z=PAL[c]; a,z=DARK[c] if dark else (a,z); ps=load(n); df=lin('IDl',a,z)+lin('IDb',L,M)
    return svg(df,zoom(n,f'<g opacity="{.38 if dark else .34}" fill="url(#IDb)">'+''.join(f'<path d="{d}"/>' for d in body(n,ps))+'</g>'+''.join(f'<path d="{d}"{r} fill="url(#IDl)"/>' for d,r in ps)),16,f't-{n}')
FIT={}
def fit(n):        # later drawings that run past the edge are scaled down to fit
    if n not in colour.COL: return None
    if n not in FIT:
        k=colour.draw(n,999); t=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -8 48 48"><defs>{k.d}</defs>{k.o}</svg>'
        im=Image.open(io.BytesIO(subprocess.run(['rsvg-convert','-w','192','-h','192'],input=t.encode(),capture_output=True,check=True).stdout)).convert('RGBA').getchannel('A').point(lambda v:255*(v>40))
        x0,y0,x1,y1=(v/4-8 for v in im.getbbox()); z=min(1,31.4/max(x1-x0,y1-y0)); a,b=x0*z,x1*z; e,f=y0*z,y1*z
        dx=.3-a if a<.3 else min(0,31.7-b); dy=.3-e if e<.3 else min(0,31.7-f); dx,dy=((32-a-b)/2 if z<1 and x1-x0>y1-y0 else dx),((32-e-f)/2 if z<1 and y1-y0>=x1-x0 else dy)
        FIT[n]=None if z==1 and abs(dx)<.05 and abs(dy)<.05 else f'translate({dx:.2f} {dy:.2f}) scale({z:.3f})'
    return FIT[n]
def full(n,c,px):
    k=colour.draw(n,px); t=fit(n); return svg(k.d,f'<g transform="{t}">{k.o}</g>' if t else k.o,32,f'c-{n}')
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
    big=MAKE[st](n,c,999); small=big if QUICK else MAKE[st](n,c,16); open(f'{OUT}/{st}/svg/{n}.svg','w').write(big)      # 16 px gets a simpler drawing
    for px in () if QUICK else SIZES:
        p=f'{OUT}/{st}/png/{px}/{n}.png'; subprocess.run(['rsvg-convert','-w',str(px),'-h',str(px),'-o',p],input=(small if px<=16 else big).encode(),check=True); ps.append((px,p))
    if ps: ico(ps,f'{OUT}/{st}/ico/{n}.ico')
    if os.path.exists(f'{SRC}/{n}-fill.svg'):       # Bootstrap's filled twin
        if st in('black','white','black-white'): one((st,(n+'-fill',c)))
        else:                                        # same picture once shaded, saved under both names
            for p in ['svg/{}.svg']+([] if QUICK else ['ico/{}.ico']+[f'png/{x}/{{}}.png' for x in SIZES]): shutil.copy(f'{OUT}/{st}/'+p.format(n),f'{OUT}/{st}/'+p.format(n+'-fill'))
if __name__=='__main__':
    for st in STYLES:
        shutil.rmtree(f'{OUT}/{st}',ignore_errors=True)
        for s in ['svg','ico']+[f'png/{x}' for x in SIZES]: os.makedirs(f'{OUT}/{st}/{s}')
    with ProcessPoolExecutor() as ex: list(ex.map(one,[(s,i) for s in STYLES for i in ICONS],chunksize=8))
    print(len(ICONS),'icons x',len(STYLES))
