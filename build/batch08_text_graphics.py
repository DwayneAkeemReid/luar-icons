"""Batch 8: text formatting, charts, drawing and arrangement."""
from kit import *
W='#fff'
LL='#4a7fa9'
@I('123','blue')
def _(k): T(k,'1',4.500,16,13,'b',3); T(k,'2',14.500,16,13,'o',3); T(k,'3',26,16,13,'g',3)
@I('alphabet','blue')
def _(k): lower(k,'a',5.500,'b'); lower(k,'b',16,'o'); lower(k,'c',26.500,'g')
def lower(k,q,x,p):
    d=dict(a='M4 -3.800V4M4 .1a4 4 0 1 0-8 0a4 4 0 1 0 8 0',b='M-4 -9V4M-4 .1a4 4 0 1 1 8 0a4 4 0 1 1-8 0',c='M3.200 -2.500a4 4 0 1 0 0 5.200')[q]
    k.g(f'translate({x} 18)'); c,e=P[p]; k.l(d,e,4); k.l(d,c[1],2.300); k.x()
@I('alphabet-uppercase','blue')
def _(k): T(k,'A',5.300,16,11.500,'b',2.500,); T(k,'B',16.300,16,11.500,'o',2.500); T(k,'C',26.500,16,11.500,'g',2.500)
@I('asterisk','orange')
def _(k): k.E('M16 4V28M5.600 10L26.400 22M26.400 10L5.600 22','o',4.200)
def bq(k,n):
    r=n.endswith('right')
    k.l('M4 5h24M4 27h24',LL,2.800); k.l('M16 12.300h12M16 19.700h12' if not r else 'M4 12.300h12M4 19.700h12',LL,2.800); x=8 if not r else 24
    k.p(tx('M-1 .75C-.4 .5 -.2 0 -.2 -.8H-1V.05H-.65C-.65 .3 -.8 .45 -1 .5ZM.15 .75C.75 .5 .95 0 .95 -.8H.15V.05H.5C.5 .3 .35 .45 .15 .5Z',x,16,5.800,0 if r else 180),OR,EO)
many('blockquote-left blockquote-right','blue',bq)
@I('body-text','blue')
def _(k): k.l('M4 5.500h9M18 5.500h10M4 12.500h24M4 19.500h5M14 19.500h14M4 26.500h15',LL,3)
@I('border-style','blue')
def _(k): k.E('M4 6H28','b',2.600); k.o+=f'<path d="M4 13H28" stroke="{EO}" stroke-width="3.400" stroke-dasharray="6.400 2.400" fill="none"/><path d="M4 19.700H28" stroke="{EG}" stroke-width="3.400" stroke-dasharray="3.400 1.750" fill="none"/>'; k.o+='<path d="M5 26.500H28" stroke="#2f5b80" stroke-width="3.400" stroke-linecap="round" stroke-dasharray="0 5.500" fill="none"/>'
@I('border-width','blue')
def _(k): k.R(3,4,26,8.500,1.200,'b'); k.R(3,16,26,5.500,1,'b'); k.R(3,25,26,2.600,.8,'b',1,False)
def br(k,n):
    k.E('M9.500 4.500c-3.500 0-4 1.300-4 4V12c0 2.500-1 4-3 4 2 0 3 1.500 3 4v3.500c0 2.700.5 4 4 4M22.500 4.500c3.500 0 4 1.300 4 4V12c0 2.500 1 4 3 4-2 0-3 1.500-3 4v3.500c0 2.700-.5 4-4 4','b',2.500); k.E('M16 11V21M11.700 13.500L20.300 18.500M20.300 13.500L11.700 18.500','o',2)
many('braces-asterisk','blue',br)
@I('code','blue')
def _(k): k.E('M10.500 7 2.800 16 10.500 25','b',3.200); k.E('M21.500 7 29.200 16 21.500 25','o',3.200)
@I('code-square','blue')
def _(k): k.R(3,3,26,26,3,'w',1.100); k.l('M12.500 10.500 7.500 16l5 5.500','#3f7fb5',2.900); k.l('M19.500 10.500 24.500 16l-5 5.500','#ee6c00',2.900)
IB='M10.500 4c3.500 0 5.500 1 5.500 3v18c0 2-2 3-5.500 3M21.500 4c-3.500 0-5.500 1-5.500 3v18c0 2 2 3 5.500 3'
@I('cursor-text','blue')
def _(k): k.E(IB,'b',2.800)
@I('hash','blue')
def _(k): k.E('M13 4.500 9.500 27.500M22.500 4.500 19 27.500','b',3); k.E('M5 11.500H28M4 20.500H27','o',3)
@I('hr','blue')
def _(k): k.l('M5 5.500h22M5 10.500h15M5 22h22M5 27h15',LN,2.200); k.E('M3 16.200H29','o',2.800)
@I('infinity','blue')
def _(k): k.E('M16 16C13 11.500 11 9.500 8.500 9.500a6.500 6.500 0 0 0 0 13C11 22.500 13 20.500 16 16S21 9.500 23.500 9.500a6.500 6.500 0 0 1 0 13C21 22.500 19 20.500 16 16z','b',3.600)
def rw(k,xs): rows(k,xs,LL)
@I('justify','blue')
def _(k): rw(k,[(4.500,27.500)]*4)
@I('list','blue')
def _(k): [k.E(f'M5 {y}H27','b',3.200) for y in(8,16,24)]
@I('text-paragraph','blue')
def _(k): rw(k,((4.500,27.500),(4.500,27.500),(4.500,27.500),(4.500,16)))
def just(k,n): k.l('M4.500 6.500H27.500M4.500 12.800H27.500M4.500 19.200H27.500',LL,3); k.l('M4.500 25.500H16' if 'left' in n else 'M16 25.500H27.500',"#ee7a00",3)
many('justify-left justify-right','blue',just)
@I('list-check','green')
def _(k):
    for y in(6.500,16,25.500): S(k,'check',6.500,y,3.300,'g',2.200); k.l(f'M14.500 {y}h13.500',LL,3)
def lcol(k,n):
    r='reverse' in n; k.R(3,3,26,26,2,'w'); a=5.800 if not r else 18.500; b=18.500 if not r else 5.800
    k.r(3.500 if r else 15.500,3.500,13 if not r else 13,25,1.600,YE); k.l('M16 3v26',B,1.100); k.l(''.join(f'M{x} {y}h7.700' for x in(5.800,18.500) for y in(8.500,13.500,18.500,23.500)),LL,1.700)
many('list-columns list-columns-reverse','blue',lcol)
@I('list-nested','blue')
def _(k): k.l('M4 5.500h16',LL,3); k.l('M8 12.300h16',"#ee7a00",3); k.l('M12 19.200h16','#5fae10',3); k.l('M4 26.500h16',LL,3)
@I('list-stars','orange')
def _(k):
    for y in(6.500,16,25.500): S(k,'star',6.500,y,4.200,'o'); k.l(f'M14.500 {y}h13.500',LL,3)
@I('list-task','green')
def _(k):
    for i,y in enumerate((6.500,16,25.500)): k.R(2.500,y-3.500,7,7,1.300,'w'); k.l(f'M14.500 {y}h13.500',LL,3); i<2 and k.l(tx(GL['check'],6.500,y-.3,2.900),'#4f9a00',2)
@I('paragraph','blue')
def _(k): k.P('M13.500 4H27v3.800h-3V28h-3.800V7.800h-2.700V28h-3.800V18.500h-.7a7.200 7.200 0 0 1 .500-14.500z','b',1,'M13.500 5.300h12.300')
@I('percent','orange')
def _(k): k.E('M25 6 7 26','b',3.200); [k.c(x,y,3.900,W,EO,4.400) or k.c(x,y,3.900,'none','#ff9b1f',2.600) for x,y in((8.500,9),(23.500,23))]
@I('plus-slash-minus','green')
def _(k): S(k,'plus',9,9,5.500,'g',3.400); S(k,'dash',23.500,24,5,'r',3.400); k.E('M26 5 6 27','b',2.600)
@I('quote','blue')
def _(k): k.p(tx('M-1 .8C-.35 .55 -.12 0 -.12 -.75H-1V.12H-.62C-.62 .38 -.8 .5 -1 .55ZM.12 .8C.77 .55 1 0 1 -.75H.12V.12H.5C.5 .38 .32 .5 .12 .55Z',16,16,13,180),BL,B)
@I('regex','blue')
def _(k): k.l('M6.500 5C1.500 11 1.500 21 6.500 27M25.500 5C30.500 11 30.500 21 25.500 27',B,4); k.l('M6.500 5C1.500 11 1.500 21 6.500 27M25.500 5C30.500 11 30.500 21 25.500 27','#6fa8d2',2.300); k.E('M19 7.500V16.500M15.100 9.700L22.900 14.300M22.900 9.700L15.100 14.300','o',2.200); k.C(10.800,21.500,2.300,'g',.9)
@I('spellcheck','green')
def _(k): T(k,'ABC',13.500,8.500,8.500,'b',2.100); k.E(tx(GL['check'],19,21,8.500),'g',3.500)
def ss(k,n): k.E('M4 9.500 17 25.500M17 9.500 4 25.500' if 'sub' in n else 'M4 7.500 17 24.500M17 7.500 4 24.500','b',3.200); T(k,'2',25.500,24.500 if 'sub' in n else 7.500,8,'o',2.200)
many('subscript superscript','blue',ss)
def ti(k,n):
    k.l('M4 5.500H28M4 26.500H28M15 12.500H28M15 19.500H28',LL,3); arw(k,[('M3 16H8',10.500,16,90)] if 'left' in n else [('M12 16H7',4.800,16,270)],'g' if 'left' in n else 'o',2.800,4)
many('text-indent-left text-indent-right','blue',ti)
@I('text-wrap','blue')
def _(k): k.l('M4 6H28M4 26H12',LL,3); arw(k,[('M4 16H24a4.500 4.500 0 0 1 0 9.500H20.500',18,25.500,270)],'o',3,4.500)
def ty(k,n):
    q=n[5:]
    if q=='strikethrough': T(k,'S',16,16,22,'b',4.200); k.E('M3 16.500H29','r',2.600)
    elif q: T(k,'H',10.500,16,18,'b',4,); T(k,q[1],25.500,17.800,14.500,'o',3)
    else: T(k,'T',12,17.500,17,'b',3.800); T(k,'T',25.500,20.500,10.500,'o',2.500)
many('type '+' '.join(f'type-h{i}' for i in range(1,7))+' type-strikethrough','blue',ty)
@I('vr','blue')
def _(k): k.E('M16 3V29','o',2.800); k.l('M4 8h6M4 13h6M4 18h6M4 23h6M22 8h6M22 13h6M22 18h6M22 23h6',LN,2.200)
# charts
@I('activity','green')
def _(k): k.E('M2.500 17H9L12.500 5.500 19.500 26.500 23 17H29.500','g',3.200)
@I('bar-chart-line','orange')
def _(k): [k.R(x,y,6,27-y,1,p) for x,y,p in((4.500,18,'b'),(13,12,'o'),(21.500,4,'g'))]; k.l('M2.500 28.500h27',EK,2.200)
@I('bar-chart-steps','orange')
def _(k): k.l('M3.500 3v26',EK,2.200); [k.R(x,y,w,5,1.200,p) for x,y,w,p in((5.500,3.500,10,'r'),(9,10.200,12,'o'),(14,16.900,11,'g'),(19,23.600,10.500,'b'))]
def gr(k,n):
    k.R(2.500,2.500,27,27,2,'w'); k.l('M7 6v19.500h19.500',EK,1.700); up='up' in n; p='g' if up else 'r'
    d='M10 21.500 15 15 19 18.500 24.500 10' if up else 'M10 9.500 15 15.500 19 12.500 24.500 20.500'
    if 'arrow' in n: arw(k,[(d,24.900 if up else 24.900,9.300 if up else 21,38 if up else 142)],p,2.500,3.600)
    else: k.E(d,p,2.700)
many('graph-down graph-down-arrow graph-up graph-up-arrow',lambda n:'green' if 'up' in n else 'red',gr)
@I('pie-chart','orange')
def _(k): k.p('M15 17V4A12.800 12.800 0 1 0 24 26z',BL,B); k.p('M15 17 24 26A12.800 12.800 0 0 0 27.800 17z',GN,EG); k.p('M18 14V2.500A11.800 11.800 0 0 1 29.500 14z',OR,EO)
# drawing and arranging
def ali(k,n):
    q=n[6:]; L=dict(top=(0,'M3 4H29'),bottom=(0,'M3 28H29'),middle=(0,'M2.500 16H29.500'),start=(1,'M4 3V29'),end=(1,'M28 3V29'),center=(1,'M16 2.500V29.500'))
    v,d=L[q]
    if q in('middle','center'): k.E(d,'o',2.200,1.400)
    if q in('top','bottom'): y=lambda h:7 if q=='top' else 25-h; k.R(5.500,y(18),8.500,18,1.200,'b'); k.R(18,y(11),8.500,11,1.200,'g')
    elif q=='middle': k.R(5.500,6,8.500,20,1.200,'b'); k.R(18,10,8.500,12,1.200,'g')
    elif q=='center': k.R(6,5.500,20,8.500,1.200,'b'); k.R(10,18,12,8.500,1.200,'g')
    else: x=lambda w:7 if q=='start' else 25-w; k.R(x(18),5.500,18,8.500,1.200,'b'); k.R(x(11),18,11,8.500,1.200,'g')
    if q not in('middle','center'): k.E(d,'o',2.200,1.400)
many('align-bottom align-center align-end align-middle align-start align-top','blue',ali)
def dis(k,n):
    if 'vert' in n: k.g('rotate(90 16 16)')
    k.E('M4 4V28M28 4V28','o',2.200,1.400); k.R(11,7,10,18,1.600,'b')
    if 'vert' in n: k.x()
many('distribute-horizontal distribute-vertical','blue',dis)
SQ1='M4.500 3H18.500a1.500 1.500 0 0 1 1.500 1.500V18.500a1.500 1.500 0 0 1-1.500 1.500H4.500a1.500 1.500 0 0 1-1.500-1.500V4.500a1.500 1.500 0 0 1 1.500-1.500z'; SQ2='M13.500 12H27.500a1.500 1.500 0 0 1 1.500 1.500V27.500a1.500 1.500 0 0 1-1.500 1.500H13.500a1.500 1.500 0 0 1-1.500-1.500V13.500a1.500 1.500 0 0 1 1.500-1.500z'
MID='M12 12h8v8h-8z'
def boo(k,n):
    if n=='back': k.P(SQ2,'w'); k.P(SQ1,'w'); k.p(SQ1,'none',B); k.P('M8 8h16v16H8z','b'); return
    if n=='front': k.P('M4.500 3h9a1.500 1.500 0 0 1 1.500 1.500v9a1.500 1.500 0 0 1-1.500 1.500h-9a1.500 1.500 0 0 1-1.500-1.500v-9a1.500 1.500 0 0 1 1.500-1.500z','b'); k.P('M18.500 17h9a1.500 1.500 0 0 1 1.500 1.500v9a1.500 1.500 0 0 1-1.500 1.500h-9a1.500 1.500 0 0 1-1.500-1.500v-9a1.500 1.500 0 0 1 1.500-1.500z','b'); k.R(8.500,8.500,15,15,1.500,'w'); return
    if n=='union': k.p('M4.500 3H18.500a1.500 1.500 0 0 1 1.500 1.500V12h7.500a1.500 1.500 0 0 1 1.500 1.500V27.500a1.500 1.500 0 0 1-1.500 1.500H13.500a1.500 1.500 0 0 1-1.500-1.500V20H4.500a1.500 1.500 0 0 1-1.500-1.500V4.500a1.500 1.500 0 0 1 1.500-1.500z',BL,B); k.h('M4.500 4.300h14')
    elif n=='subtract': k.p(SQ2,WH,'#7ba8ca'); k.p('M4.500 3H18.500a1.500 1.500 0 0 1 1.500 1.500V12h-6.500a1.500 1.500 0 0 0-1.500 1.500V20H4.500a1.500 1.500 0 0 1-1.500-1.500V4.500a1.500 1.500 0 0 1 1.500-1.500z',BL,B); k.h('M4.500 4.300h14')
    elif n=='intersect': k.p(SQ1,WH,'#7ba8ca'); k.p(SQ2,WH,'#7ba8ca'); k.p(MID,OR,EO)
    elif n=='exclude': k.p(SQ1,BL,B); k.p(SQ2,BL,B); k.p(MID,WH,B)
many('back front union subtract intersect exclude','blue',boo)
def hn(k,x,y,p='w',s=5): k.R(x-s/2,y-s/2,s,s,.7,p,1,False)
@I('bezier','blue')
def _(k): k.l('M6 8.500H26',LN,1.500); k.l('M6 24.500C6 14 11 8.500 16 8.500S26 14 26 24.500','#ee7a00',2.400); hn(k,16,8.500,'b',6); hn(k,6,25,'b',6); hn(k,26,25,'b',6); k.C(4.500,8.500,2.500,'w'); k.C(27.500,8.500,2.500,'w')
@I('bezier2','blue')
def _(k): k.l('M7 25C22 25 10 7 25 7','#ee7a00',2.600); k.l('M7 25H20M25 7H12',LN,1.500); hn(k,5.500,25,'b',6); hn(k,26.500,7,'b',6); k.C(20.500,25,2.500,'w'); k.C(11.500,7,2.500,'w')
def bb(k,n): k.r(6,6,20,20,0,('#e3f0f9','#bcd8ea'),'#4a7fa9',1.500); [k.C(x,y,3.200,'o') if 'circ' in n else hn(k,x,y,'o',5.500) for x in(6,26) for y in(6,26)]
many('bounding-box bounding-box-circles','blue',bb)
@I('brilliance','yellow')
def _(k): k.p('M16 2.700a13.300 13.300 0 1 0 0 26.600a13.300 13.300 0 0 0 0-26.600z',DK,ED); k.p('M16 5.500a10.500 10.500 0 1 0 7 18.300A9.500 9.500 0 0 1 16 5.500z',YE,EY)
@I('circle-square','blue')
def _(k): k.R(11.500,11.500,17.500,17.500,1.800,'o'); k.C(12.500,12.500,9.700,'b')
@I('crop','blue')
def _(k): k.E('M8 2.500V24H29.500','b',3); k.E('M2.500 8H24V29.500','o',3)
@I('diagram-2','blue')
def _(k): k.l('M16 11v5M8.500 21v-3.200A1.800 1.800 0 0 1 10.300 16h11.400a1.800 1.800 0 0 1 1.800 1.800V21','#61717f',1.700); k.R(11.500,3,9,8,1.500,'b'); k.R(4,20.500,9,8,1.500,'o'); k.R(19,20.500,9,8,1.500,'g')
@I('droplet','blue')
def _(k): shape(k,'droplet','b'); k.h('M10.200 19.500a6 6 0 0 0 3.500 5.300',1.500,.8)
@I('droplet-half','blue')
def _(k): half(k,'droplet','b','M0 17H32V32H0z')
def ea(k,n):
    k.l('M16 3v3M9 24 6 29.500M23 24l3 5.500M16 24v4',ET,2.400)
    k.R(3,5,26,18.500,1.600,'w'); 
    if n=='easel': k.R(5.300,7.300,21.400,13.900,.8,'b',.8,False)
    elif n=='easel2': k.R(5.300,7.300,21.400,13.900,.8,'g',.8,False); k.R(2,21.500,28,3.200,1.200,'t')
    else: k.p('M5.500 20.500v-4l6-4.500 5 4 5-5 5 4.500v5z',GN,EG,.7); k.c(11,10,1.700,YE,EY,.5); k.R(3,22,26,2.600,1,'t',1,False)
many('easel easel2 easel3','blue',ea)
@I('eraser','red')
def _(k): k.g('rotate(-45 16 16)'); k.p('M5 10h11v12H5a2.500 2.500 0 0 1-2.500-2.500v-7A2.500 2.500 0 0 1 5 10z',WH,EK); k.p('M12 10h15a2.500 2.500 0 0 1 2.500 2.500v7A2.500 2.500 0 0 1 27 22H12z',('#ff9c86','#d9452a'),ER); k.h('M13 11.300h14'); k.x(); k.l('M14 29h14',EK,1.600)
@I('exposure','blue')
def _(k): half(k,'square','d','M0 0H32L0 32z'); S(k,'plus',10.500,10.500,3.600,W,2.200); S(k,'dash',21.500,22,3.600,'#26343f',2.200)
def dropper(k): k.g('rotate(45 16 16)'); k.R(11.800,-2.500,8.400,12,3.800,'r'); k.R(9.300,9,13.400,3.600,1.600,'d'); k.p('M12.800 12.600h6.400V25L16 32l-3.200-7z',WH,B); k.p('M13.400 20h5.200v4.900L16 30.600l-2.600-5.700z',BL); k.x()
@I('eyedropper','blue')
def _(k): dropper(k)
@I('highlights','yellow')
def _(k): k.C(16,16,7,'y',1.100); k.p('M16 9a7 7 0 0 1 0 14z',OR); k.c(16,16,7,'none',EY,1.100); [k.E(tx('M0 -11V-13',16,16,1,a),'y',1.600,1.200) for a in range(0,360,45)]
@I('shadows','blue')
def _(k): k.C(16,16,7,'d',1.100); k.p('M16 9a7 7 0 0 0 0 14z',GY); k.c(16,16,7,'none',ED,1.100); [k.E(tx('M0 -11V-13',16,16,1,a),'k',1.600,1.200) for a in range(0,360,45)]
@I('input-cursor','blue')
def _(k): k.R(2,8.500,28,15,2,'w'); k.l('M21 4.500c2 0 3.200.6 3.200 2v19c0 1.400-1.200 2-3.200 2M27.400 4.500c-2 0-3.200.6-3.200 2M27.400 27.500c-2 0-3.200-.6-3.200-2','#fff',4); k.l('M21 4.500c2 0 3.200.6 3.200 2v19c0 1.400-1.200 2-3.200 2M27.400 4.500c-2 0-3.200.6-3.200 2M27.400 27.500c-2 0-3.200-.6-3.200-2','#ee6c00',2.200)
LYR='M16 0 30 7 16 14 2 7z'
def lyr(k,y,p): k.p(tx(LYR,0,y,1),*P[p]); 
@I('layers','blue')
def _(k): lyr(k,15.500,'b'); lyr(k,9.500,'o'); lyr(k,3.500,'g'); k.h('M5 10.300 16 4.900 27 10.300')
@I('layers-half','blue')
def _(k): lyr(k,14,'w'); lyr(k,4,'b'); k.h('M5 10.800 16 5.400 27 10.800')
@I('stack','blue')
def _(k): lyr(k,15.500,'b'); lyr(k,11.500,'b'); lyr(k,7.500,'b'); lyr(k,3.500,'o'); k.h('M5 10.300 16 4.900 27 10.300')
def lyf(k,n):
    f='forward' in n; k.p(tx(LYR,0,15,1),*P['b' if f else 'o']); k.p(tx(LYR,0,2,1),*P['w']); arw(k,[('M16 21V13' ,16,10.500,0)] if f else [('M16 9V19',16,22.500,180)],'g' if f else 'r',3.800,5)
many('layer-backward layer-forward','blue',lyf)
@I('mask','blue')
def _(k): k.r(2.500,2.500,27,27,3,DK,ED); k.C(16,16,8.500,'w')
def nd(k,n): k.l('M2.500 16H29.500',B,3.400); k.l('M2.500 16H29.500','#8fb1cb',1.600); p='g' if 'plus' in n else 'r'; k.C(16,16,9,p); S(k,'plus' if p=='g' else 'dash',16,16,4.600,W,3)
many('node-minus node-plus',lambda n:'green' if 'plus' in n else 'red',nd)
@I('noise-reduction','blue')
def _(k):
    half(k,'circle','b'); 
    for x,y in((9,9),(6.500,13.500),(11.500,13.500),(9,18),(13.500,18),(13.500,9),(6.500,20),(11.500,22.500),(13.500,5.500)): k.c(x,y,1.100,W)
@I('paint-bucket','blue')
def _(k): k.l('M10 13.500C6 5.500 9 2 12 2.500S16.500 7 16.500 12',EK,2); k.p('M14.500 5.500 27 18 15.500 28.300a2.500 2.500 0 0 1-3.400-.1L3.700 19.600a2.500 2.500 0 0 1 0-3.500z',GY,EK); k.p('M4.200 18h22.600L15.500 28.300a2.500 2.500 0 0 1-3.400-.1L3.700 19.600z',OR,EO); k.p('M28 19.500c1.200 2 2.300 3.500 2.300 5a2.400 2.400 0 0 1-4.800 0c0-1.500 1.300-3 2.500-5z',OR,EO)
@I('palette2','orange')
def _(k):
    k.g('translate(8.500 24) rotate(45) translate(-8.500 -24)'); k.R(4.500,3,8,25,1.500,'r'); k.x(); k.R(4,3,9,26,1.800,'b'); k.R(4,3,9,9,1.800,'g',1); k.R(4,12,9,8,0,'y',1,False); k.c(8.500,25,1.700,W,B,.8); k.R(15,20,14.500,9,1.600,'p')
@I('rulers','yellow')
def _(k): k.p('M3 3h9v17h17v9H4.500A1.500 1.500 0 0 1 3 27.500z',YE,EY,1.100); k.l('M12 7.500H8.500M12 12H7.500M12 16.500H8.500M15.500 20v3.500M20 20v4.500M24.500 20v3.500','#8a5a00',1.500); k.h('M4.300 26V4.400h6.500')
def sl(k,n):
    if 'vert' in n: k.g('rotate(90 16 16)')
    for y,x,p in((9.500,21,'b'),(22.500,11,'o')): k.R(3,y-1.500,26,3,1.500,'k',.9,False); k.C(x,y,4.600,p)
    if 'vert' in n: k.x()
many('sliders2 sliders2-vertical','blue',sl)
def sy(k,n):
    if 'vert' in n: k.g('rotate(-90 16 16)')
    k.o+='<path d="M3 16H29" stroke="#61717f" stroke-width="2" stroke-dasharray="3 2.750" fill="none"/>'; k.P('M4.500 12.500h23L16 3z','b'); k.P('M4.500 19.500h23L16 29z','w')
    if 'vert' in n: k.x()
many('symmetry-horizontal symmetry-vertical','blue',sy)
@I('textarea','blue')
def _(k): k.R(3,5,26,22,2,'w'); k.l('M8 11v10',"#ee6c00",2.200); k.l('M12.500 12h11M12.500 16h11M12.500 20h7',LN,1.600)
@I('textarea-resize','blue')
def _(k): k.R(3,5,26,22,2,'w'); k.l('M7.500 10.500h15M7.500 14.500h11',LN,1.700); k.l('M17.500 24l8.500-8.500M22 24l4-4','#ee6c00',2)
@I('transparency','blue')
def _(k):
    k.p(SQ1,WH,B)
    for i in range(4):
        for j in range(4):
            if (i+j)%2==0: k.r(4+i*3.800,4+j*3.800,3.800,3.800,0,'#a9bccb')
    k.p(SQ1,'none',B); k.C(20,20,9.300,'b')
@I('vector-pen','blue')
def _(k): k.g('rotate(45 16 16)'); k.p('M10.500 -1.500h11v7h-11z',OR,EO); k.p('M11 5.500h10l3.500 12L16 33 7.500 17.500z',BL,B); k.l('M16 32V19',W,1.700); k.c(16,17,2.300,W,B,.8); k.h('M12 6.800h8'); k.x()
@I('vignette','blue')
def _(k): k.R(2.500,2.500,27,27,3,'d'); k.o+='<circle cx="16" cy="16" r="10.500" fill="#7d92a4"/>'; k.c(16,16,8,('#fff','#cfe0ec'))
