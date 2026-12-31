"""Shared parts for the later batches: colour pairs, glyphs, letters, badges and common bodies."""
import math,re,functools
from colour import *
import colour
from svgelements import Path,Matrix
PU,EP=('#cf9bf0','#8740b8'),'#5f2588'
DK,ED=('#5b6f80','#26343f'),'#1b2731'
SK=('#ffe2c4','#eab88a'); ESK='#9a6a3c'
P=dict(b=(BL,B),g=(GN,EG),r=(RD,ER),o=(OR,EO),y=(YE,EY),w=(WH,B),k=(GY,EK),t=(TN,ET),p=(PU,EP),d=(DK,ED),s=(SK,ESK))
NAME=dict(b='blue',g='green',r='red',o='orange',y='yellow',w='blue',k='blue',t='orange',p='blue',d='blue',s='yellow')
LN='#8fb1cb'      # grey-blue text lines
def _u(k,c):      # top-to-bottom gradient over the whole drawing, safe for straight lines
    if isinstance(c,str): return c
    k.n+=1; i=f'ID{k.n}'
    k.d+=f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="2" x2="0" y2="30"><stop offset="0" stop-color="{c[0]}"/><stop offset="1" stop-color="{c[1]}"/></linearGradient>'
    return f'url(#{i})'
def _R(k,x,y,w,h,rx,p,sw=1,hi=True):
    k.r(x,y,w,h,rx,*P[p],sw)
    if hi and w>7 and h>4: k.h(f'M{x+max(rx,1.2)+.3} {y+1.25}h{w-2*max(rx,1.2)-.6}',.9,.65)
def _C(k,x,y,r,p,sw=1,hi=True):
    k.c(x,y,r,*P[p],sw)
    if hi and r>4: a=(r-1.7)*.87; k.h(f'M{x-a:.2f} {y-(r-1.7)*.35:.2f}A{r-1.7} {r-1.7} 0 0 1 {x+a:.2f} {y-(r-1.7)*.35:.2f}',1,.65)
def _P(k,d,p,sw=1,hi=None,ev=False):
    k.p(d,*P[p],sw,'fill-rule="evenodd"' if ev else '')
    if hi: k.h(hi,.9,.65)
def _E(k,d,p,w=3.2,edge=1.8):      # a thick line with a darker edge
    c,e=P[p]; k.l(d,e,w+edge); k.l(d,_u(k,c),w)
def _clip(k,d,ev=False):
    k.n+=1; i=f'IDk{k.n}'; k.d+=f'<clipPath id="{i}"><path d="{d}"{" clip-rule=%sevenodd%s"%(chr(34),chr(34)) if ev else ""}/></clipPath>'; return i
def _bs(k,name,p,only=None,skip=(),z=2,x=0,y=0,sw=.55,hi=True):   # a Bootstrap outline, shaded in this style
    t=open(f'{colour.SRC}/{name}.svg').read(); ds=[]
    for m in re.finditer(r'<path\b([^>]*)>',t):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[1])); ds.append((a['d'],'evenodd' in a.get('fill-rule','')))
    k.g(f'translate({x} {y}) scale({z})')
    for i,(d,ev) in enumerate(ds):
        if (only is not None and i not in only) or i in skip: continue
        k.p(d,*P[p],sw,'fill-rule="evenodd"' if ev else '')
        if hi and not k.small: c=_clip(k,d,ev); k.o+=f'<g clip-path="url(#{c})"><path d="{d}" transform="translate(0 .5)" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width=".5"/><path d="{d}" fill="none" stroke="{P[p][1]}" stroke-width="{sw}"/></g>'
    k.x()
K.u,K.R,K.C,K.P,K.E,K.clip,K.bs=_u,_R,_C,_P,_E,_clip,_bs
# ---- glyphs, drawn from -1 to 1
GL=dict(check='M-.9 .1L-.25 .75L.95 -.7',x='M-.75 -.75L.75 .75M.75 -.75L-.75 .75',plus='M0 -.95V.95M-.95 0H.95',dash='M-.95 0H.95',
 up='M0 .95V-.9M-.8 -.15L0 -.95L.8 -.15',exclamation='M0 -.95V.15M0 .92V.93',info='M0 -.93V-.92M0 -.15V.95',slash='M-.8 .8L.8 -.8',
 question='M-.62 -.45C-.6 -1.25 .65 -1.25 .65 -.4C.65 .05 0 .05 0 .42M0 .97V.98',dots='M-.95 0H-.94M0 0H.01M.95 0H.96',
 text='M-.95 -.6H.95M-.95 0H.95M-.95 .6H.3',code='M-.45 -.7L-1.1 0L-.45 .7M.45 -.7L1.1 0L.45 .7',pulse='M-1.1 .1H-.6L-.25 -.8L.25 .8L.6 .1H1.1')
SOLID=dict(heart='M0 .95C-.6 .45 -1.05 .05 -1.05 -.4C-1.05 -.75 -.8 -.95 -.52 -.95C-.3 -.95 -.1 -.83 0 -.6C.1 -.83 .3 -.95 .52 -.95C.8 -.95 1.05 -.75 1.05 -.4C1.05 .05 .6 .45 0 .95Z',
 star='M0 -1L.31 -.34L1 -.24L.5 .26L.62 .97L0 .64L-.62 .97L-.5 .26L-1 -.24L-.31 -.34Z',play='M-.65 -.95V.95L.95 0Z',
 quote='M.95 -.6C.4 -.4 .2 0 .2 .6H.95V-.05H.6C.6 -.25 .75 -.35 .95 -.4ZM-.15 -.6C-.7 -.4 -.9 0 -.9 .6H-.15V-.05H-.5C-.5 -.25 -.35 -.35 -.15 -.4Z',
 bolt='M.25 -1L-.7 .2H-.05L-.25 1L.7 -.25H.05Z')
ROT=dict(up=0,right=90,down=180,left=270); ROT.update({'up-right':45,'down-right':135,'down-left':225,'up-left':315})
@functools.lru_cache(None)
def tx(d,x,y,s,r=0): return (Path(d)*Matrix(f'translate({x},{y}) scale({s}) rotate({r})')).d()
def gl(kind,x,y,s): return tx(GL['up'],x,y,s,ROT[kind]) if kind in ROT else tx(GL[kind],x,y,s)
def S(k,kind,x,y,s,c='#fff',w=2.6):      # a plain glyph; c is a colour, a pair or a letter
    e=None
    if c in P: c,e=P[c]
    if kind in SOLID: k.p(tx(SOLID[kind],x,y,s),c,e,.9); return
    d=gl(kind,x,y,s)
    if e: k.l(d,e,w+1.5); k.l(d,k.u(c),w)
    else: k.l(d,c,w)
# ---- letters on a 4 by 6 grid, drawn as strokes so no font is needed
_O='M0 2a2 2 0 0 1 4 0v2a2 2 0 0 1-4 0z'
FT=dict(A=('M0 6 2 0 4 6M.7 4h2.6',4),B=('M0 0V6H2.3a1.550 1.550 0 0 0 0-3.100H0M2.300 2.900a1.450 1.450 0 0 0 0-2.900H0',3.9),C=('M4 1.200A2.100 2.100 0 0 0 0 2v2a2.100 2.100 0 0 0 4 .8',4),
 D=('M0 0V6H1.500A2.500 2.500 0 0 0 4 3.500v-1A2.500 2.500 0 0 0 1.500 0z',4),E=('M3.600 0H0V6H3.600M0 3H3',3.6),F=('M3.600 0H0V6M0 3H3',3.6),G=('M4 1.200A2.100 2.100 0 0 0 0 2v2a2 2 0 0 0 4 0V3.300H2.300',4),
 H=('M0 0V6M4 0V6M0 3H4',4),I=('M0 0V6',0),J=('M3 0V4.300A1.600 1.600 0 0 1 0 4.600',3),K=('M0 0V6M3.800 0 0 3.700M1.400 2.600 4 6',4),L=('M0 0V6H3.400',3.4),M=('M0 6V0L2.400 3.600 4.800 0V6',4.8),
 N=('M0 6V0L4 6V0',4),O=(_O,4),P=('M0 6V0H2.300a1.800 1.800 0 0 1 0 3.600H0',4),Q=(_O+'M2.500 4.300 4.200 6.200',4),R=('M0 6V0H2.300a1.700 1.700 0 0 1 0 3.400H0M2 3.400 4 6',4),
 S=('M3.800 1.100C3.400.3 2.800 0 2 0 .9 0 .1.6.1 1.500.1 3.500 3.900 2.500 3.900 4.500 3.900 5.400 3.100 6 2 6 1 6 .3 5.600 0 4.800',4),T=('M0 0H4M2 0V6',4),U=('M0 0V4a2 2 0 0 0 4 0V0',4),V=('M0 0 2 6 4 0',4),
 W=('M0 0 1.300 6 2.600 1 3.900 6 5.200 0',5.2),X=('M0 0 4 6M4 0 0 6',4),Y=('M0 0 2 3 4 0M2 3V6',4),Z=('M0 0H4L0 6H4',4))
FT.update({'0':(_O,4),'1':('M0 1.200 1.600 0V6',1.8),'2':('M0 1.600C.2-.5 3.800-.6 3.800 1.700 3.800 3.200 1 4.300 0 6H4',4),'3':('M.1.9C.9-.4 3.700-.3 3.700 1.500 3.700 2.500 2.800 2.900 1.600 2.900 3 2.900 4 3.400 4 4.400 4 6.400.8 6.500 0 5',4),
 '4':('M3 6V0L0 4.200H4.100',4),'5':('M3.600 0H.6L.3 2.700C2 1.800 4 2.400 4 4.100 4 6.300.9 6.500 0 5.100',4),'6':('M3.500.4C1.500-.3 0 1.500 0 4a2 2 0 1 0 4 0A1.900 1.900 0 0 0 .1 3.600',4),'7':('M0 0H4L1.500 6',4),
 '8':('M2 2.800A1.400 1.400 0 1 1 2.010 2.800M2 2.800A1.600 1.600 0 1 0 2.010 2.800',4),'9':('M.5 5.600C2.500 6.300 4 4.500 4 2a2 2 0 1 0-4 0A1.900 1.900 0 0 0 3.900 2.400',4),' ':('M0 0',2)})
def T(k,s,cx,cy,h,c='#fff',w=1.8,gap=None):      # text centred on cx,cy with cap height h
    z=h/6; gap=(w*1.75/z if gap is None else gap); W=sum(FT[q][1] for q in s)+gap*(len(s)-1); x=-W/2
    e=None
    if c in P: c,e=P[c]; c=c[1] if c is not WH else '#fff'
    for col,ww in(((e,w+1.6),(c,w)) if e else ((c,w),)):
        x=-W/2
        for q in s: k.g(f'translate({cx+x*z:.2f} {cy-h/2:.2f}) scale({z:.4f})'); k.l(FT[q][0],col,round(ww/z,3)); k.x(); x+=FT[q][1]+gap
# ---- badges in the lower right corner
BC=dict(plus='g',add='g',check='g',dash='o',minus='o',x='r',up='b',down='g',exclamation='o',question='b',star='o',right='g',left='o')
def cog(k,x,y,r,p='k',hole=True,n=8,sw=1):
    pts=[]
    for i in range(n):
        a=i*360/n; q=180/n
        for da,rr in((-q*.68,.74),(-q*.42,1),(q*.42,1),(q*.68,.74)): t=math.radians(a+da); pts.append(f'{x+r*rr*math.cos(t):.2f} {y+r*rr*math.sin(t):.2f}')
    h=r*.33; k.p('M'+'L'.join(pts)+f'z'+(f'M{x} {y-h}a{h} {h} 0 1 0 0 {2*h}a{h} {h} 0 1 0 0 {-2*h}z' if hole else ''),*P[p],sw,'fill-rule="evenodd"')
def minilock(k,x,y,z=1):
    k.g(f'translate({x} {y}) scale({z})'); d='M-2.800 0v-2.200a2.800 2.800 0 0 1 5.600 0V0'; k.l(d,EK,3.4); k.l(d,'#dbe4eb',1.7); k.r(-5,-1,10,7.6,1.4,YE,EY); k.l('M0 1.800v2','#7a5206',1.8); k.x()
def bd(k,kind,x=24.2,y=24.2,r=6.4):
    if kind=='heart': d=tx(SOLID['heart'],x,y,r*.92); k.l(d,'#fff',2.6); k.p(d,RD,ER); return
    if kind=='gear': k.c(x,y,r+.9,'#fff'); cog(k,x,y,r+.5,'d'); return
    if kind=='lock': k.r(x-6,y-6,12,13.5,3,'#fff'); minilock(k,x,y-.5); return
    if kind=='slash': return cut(k)
    if kind=='star': k.p(tx(SOLID['star'],x,y,r*1.12),OR,EO); return
    k.c(x,y,r,*P[BC[kind]]); kd={'add':'plus','minus':'dash'}.get(kind,kind)
    S(k,kd,x,y,r*(.56 if kd!='check' else .5),'#fff',2.2)
def cut(k,d='M5 27 27 5'): k.l(d,'#fff',6); k.E(d,'r',2.6)
# ---- arrows
def arw(k,items,p,w=3.4,h=5.2):       # items: line, head x, y, angle (0 = up)
    c,e=P[p]; H=[tx(f'M0 {-h*.95}L{h} {h*.35}H{-h}Z',x,y,1,a) for _,x,y,a in items]
    for d,*_ in items: k.l(d,e,w+1.8)
    for q in H: k.p(q,e,e,1.8)
    f=k.u(c)
    for d,*_ in items: k.l(d,f,w)
    for q in H: k.p(q,f)
BLK='M16 2.500 27.500 15h-7v14h-9V15h-7z'
def blk(k,ang,p,z=1,x=0,y=0): k.p(tx(tx(BLK,-16,-16,1),16+x,16+y,z,ang),*P[p]);
def poly(n,r=13.6,rot=-90,cy=16): return 'M'+'L'.join(f'{16+r*math.cos(math.radians(rot+i*360/n)):.2f} {cy+r*math.sin(math.radians(rot+i*360/n)):.2f}' for i in range(n))+'z'
SHAPE=dict(circle='M16 2.700a13.300 13.300 0 1 0 0 26.600a13.300 13.300 0 0 0 0-26.600z',square='M6.500 3.500h19a3 3 0 0 1 3 3v19a3 3 0 0 1-3 3h-19a3 3 0 0 1-3-3v-19a3 3 0 0 1 3-3z',
 diamond='M14.200 2.500a2.500 2.500 0 0 1 3.600 0L29.500 14.200a2.500 2.500 0 0 1 0 3.600L17.800 29.500a2.500 2.500 0 0 1-3.600 0L2.500 17.800a2.500 2.500 0 0 1 0-3.600z',octagon=poly(8,14.2,-112.5),
 hexagon=poly(6,14),heptagon=poly(7,14,-90,16.3),pentagon=poly(5,14.3,-90,17),triangle='M14 4.300a2.300 2.300 0 0 1 4 0l11.700 20.400a2.300 2.300 0 0 1-2 3.400H4.300a2.300 2.300 0 0 1-2-3.400z',
 star='M16 2.500l4.100 8.600 9.400 1.200-6.900 6.500 1.700 9.300L16 23.600l-8.300 4.500 1.700-9.300-6.900-6.500 9.400-1.200z',heart='M16 28.500C9 23.500 2.500 18 2.500 11.300 2.500 7 5.600 4 9.300 4c2.800 0 5.300 1.500 6.700 4.200C17.400 5.500 19.900 4 22.700 4c3.700 0 6.800 3 6.800 7.300 0 6.700-6.500 12.200-13.500 17.200z',
 droplet='M16 2.500c4 5.200 9.300 10.300 9.300 16.700a9.300 9.300 0 0 1-18.600 0C6.700 12.800 12 7.700 16 2.500z')
def shape(k,s,p):
    d=SHAPE[s]; k.p(d,*P[p],1.1)
    if not k.small: c=k.clip(d); k.o+=f'<g clip-path="url(#{c})"><path d="{d}" fill="none" stroke="#fff" stroke-width="1" stroke-opacity=".6" transform="translate(0 1.300)"/><path d="{d}" fill="none" stroke="{P[p][1]}" stroke-width="1.100"/></g>'
def half(k,s,p,rect='M0 0H16V32H0z'):
    d=SHAPE[s]; k.p(d,WH); c=k.clip(rect); k.o+=f'<g clip-path="url(#{c})">'; k.p(d,P[p][0]); k.x(); k.p(d,'none',P[p][1],1.4)
def many(names,col,fn):       # register a family: fn(k,name)
    for n in names.split() if isinstance(names,str) else names:
        def f(k,n=n): fn(k,n)
        D[n]=f; COL[n]=col(n) if callable(col) else col
