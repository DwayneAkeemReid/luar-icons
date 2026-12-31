"""Batch 13: shopping, money, buildings, maps and dates."""
from kit import *
W='#fff'
def bag(k,n):
    k.l('M10.500 13V8.500a5.500 5.500 0 0 1 11 0V13',ED,3); k.p('M4.500 10h23l1 17a2 2 0 0 1-2 2.200h-21a2 2 0 0 1-2-2.200z',OR,EO,1.100); k.h('M5.800 11.400h20.500'); k.l('M10.500 13.500V8.500a5.500 5.500 0 0 1 11 0V13.500','#ffe2b8',1.400)
    q=n[4:]
    if q: S(k,q,16,20.800,4.900,W,2.800)
many('bag bag-check bag-dash bag-heart bag-plus bag-x','orange',bag)
def bank(k,n):
    k.p('M16 2.500 30 9.500V12H2V9.500z',BL,B); k.h('M4 10.300 16 4.200 28 10.300',.9,.7); k.r(4,12,24,13,0,'#dce8f1'); [k.R(x,12,3.600,12.500,.5,'w') for x in(4.500,11,17.500,24)]; k.R(2.500,24,27,2.800,.6,'k',.9,False); k.R(1.500,26.600,29,3,.6,'k',.9,False); k.c(16,8.400,1.500,W)
FT['$']=('M3.800 1.100C3.400.3 2.800 0 2 0 .9 0 .1.6.1 1.500.1 3.500 3.900 2.500 3.900 4.500 3.900 5.400 3.100 6 2 6 1 6 .3 5.600 0 4.800M2 -1.200V7.200',4)
CUR={'dollar':'$','euro':'€','pound':'£','yen':'¥','rupee':'₹','bitcoin':'₿'}
FT['€']=('M4.200.8A2.500 3 0 1 0 4.200 5.200M-1 2.300H2.600M-1 3.700H2.600',4.2); FT['£']=('M3.800 1.200C3.300-.4 1-.3 1 1.700 1 3.500 1.800 4.300.2 6H4M0 3.200H2.900',4); FT['¥']=('M0 0 2 2.900 4 0M2 2.900V6M.2 3.200H3.800M.2 4.700H3.800',4); FT['₹']=('M0 0H4M0 1.800H4M.8 0C3.700 0 3.700 3.300.6 3.300H0L3.300 6',4); FT['₿']=('M0 0V6H2.300a1.550 1.550 0 0 0 0-3.100H0M2.300 2.900a1.450 1.450 0 0 0 0-2.900H0M1-1.200V0M2.400-1.200V0M1 6V7.200M2.400 6V7.200',3.9)
many('bank bank2','blue',bank)
def bask(k,n):
    if n=='basket': k.l('M10 12.500 14 4M22 12.500 18 4',EK,3); k.l('M10 12.500 14 4M22 12.500 18 4','#dbe4eb',1.300)
    elif n=='basket2': k.l('M8.500 12.500 13 4.500M23.500 12.500 19 4.500',ED,2.400)
    else: k.l('M8 12.500a8 8.500 0 0 1 16 0',ET,3.400); k.l('M8 12.500a8 8.500 0 0 1 16 0','#e3b174',1.600)
    k.p('M4 14h24l-2.600 13a2 2 0 0 1-2 1.600H8.600a2 2 0 0 1-2-1.600z',*P['t' if n=='basket3' else 'o' if n=='basket' else 'g']); e=P['t' if n=='basket3' else 'o' if n=='basket' else 'g'][1]
    k.l('M11 17.500l.7 7.500M16 17.500V25M21 17.500l-.7 7.500',W,1.900); k.R(2,11,28,4,1.300,'t' if n=='basket3' else 'o' if n=='basket' else 'g')
many('basket basket2 basket3','orange',bask)
def cart(k,n):
    q=n[5:]; d='M1.800 4.500H6L9.500 21.500H25.500'
    k.l(d,EK,3.600); k.p('M6.800 8H29.500l-2.500 11H9.200z',*P['b']); k.h('M8.200 9.300h19.500',.9,.7); k.l('M13 10.500l.8 6M18 10.500V16.500M23.500 10.500l-.8 6',W,1.500); k.l(d,'#c3d0da',1.700); [k.C(x,26.500,2.700,'d',.9) or k.c(x,26.500,.9,'#dbe4eb') for x in(11.500,23.500)]
    if q: k.g('translate(0 0)'); bd(k,q,23.700,8.500,6.300); k.x()
many('cart cart-check cart-dash cart-plus cart-x','blue',cart)
def cart2(k,n):
    v=n[-1]; d='M1.800 5.500H5.500L9.500 21.500H25.500' if v!='4' else 'M1.800 4.500H6L10 22H26'
    k.l(d,EK,3.600)
    if v=='2': k.p('M6.500 9H29l-3 10H9z',WH,B)
    elif v=='3': k.p('M6.500 8H30l-2 10.500-18.800 1z',GN,EG); k.h('M8.200 9.300h20')
    else: k.p('M7 7.500H30l-3.500 11.500H10z',OR,EO); k.l('M8.500 13H28M14 8l1.200 10.500M18.700 8v10.500M23.500 8l-1.200 10.500',W,1.200)
    k.l(d,'#c3d0da',1.700); [k.C(x,26.500,2.700,'d',.9) or k.c(x,26.500,.9,'#dbe4eb') for x in(11.500,23.500)]
many('cart2 cart3 cart4','blue',cart2)
def note(k,y=8,h=16,x=2,w=28): k.R(x,y,w,h,1.500,'g'); k.r(x+2,y+2,w-4,h-4,.8,'none','#e8f7cf',.9); k.c(x+w/2,y+h/2,h*.3,('#f2fbe2','#cdeba0'),EG,.7); T(k,'$',x+w/2,y+h/2,h*.29,EG,1.300)
def coin(k,x,y,r,s='$'): k.c(x,y,r,YE,EY,1.100); k.c(x,y,r*.76,('#f6b51c','#ffe07a'),EY,.6); T(k,s,x,y,r*.75,'#8a5a00',max(1.300,r*.17))
@I('cash','green')
def _(k): note(k)
@I('cash-coin','green')
def _(k): note(k,4,15.500); coin(k,22.500,22,7.300)
@I('cash-stack','green')
def _(k): k.R(2,23.500,28,4.500,1,'g'); k.R(2,19.500,28,4.500,1,'g'); note(k,5,15)
@I('coin','yellow')
def _(k): coin(k,16,16,13.300)
def curr(k,n): q=n[9:]; T(k,CUR[q],16,16,19 if q in('dollar','bitcoin') else 22,'g' if q!='bitcoin' else 'o',3.800)
many(['currency-'+q for q in CUR],lambda n:'orange' if 'bit' in n else 'green',curr)
@I('currency-exchange','green')
def _(k): arw(k,[('M4 12A12.800 12.800 0 0 1 26 8',27.500,9.700,140)],'b',2.700,4.400); arw(k,[('M28 20A12.800 12.800 0 0 1 6 24',4.500,22.300,320)],'o',2.700,4.400); coin(k,16,16,7.500)
@I('piggy-bank','red')
def _(k): k.bs('piggy-bank-fill','r',sw=.55); 
def rcp(k,n):
    d='M6 3l2.500 1.800L11 3l2.500 1.800L16 3l2.500 1.800L21 3l2.500 1.800L26 3v26l-2.500-1.800L21 29l-2.500-1.800L16 29l-2.500-1.800L11 29l-2.500-1.800L6 29z' if 'cut' not in n else 'M6 3l2.500 1.800L11 3l2.500 1.800L16 3l2.500 1.800L21 3l2.500 1.800L26 3v25H6z'
    if 'cut' in n: k.l('M2.500 28.500h27',EK,2.400)
    k.p(d,WH,B); k.l('M10 10h7M10 14h7M10 18h7',LN,1.700); k.l('M20.500 10h1.500M20.500 14h1.500M20.500 18h1.500','#ee6c00',1.900); k.l('M10 23h12','#4f9a00',2.300)
many('receipt receipt-cutoff','blue',rcp)
def shop(k,n):
    k.r(4.500,14,23,15,.8,*P['w']); 
    if n=='shop': k.R(7.500,18,6,11,.6,'o'); k.R(16.500,18,8.500,6.500,.6,'b')
    else: k.R(7.500,17.500,17,8,.6,'b')
    for i,(x,p) in enumerate(zip((1.500,7.300,13.100,18.900,24.700),'rwrwr')):
        x0=x; t=4.500+i*4.600; k.p(f'M{t} 3h4.600L{x0+5.800} 12v2.200a2.900 2.900 0 0 1-5.800 0V12z',*({'r':RD,'w':('#fff','#e3e9ee')}[p],ER,.9))
many('shop shop-window','red',shop)
def trk(k,n):
    if 'flat' in n: k.R(1.500,18.500,19,4.500,.8,'k')
    else: k.R(1.500,7,18.500,16,1.400,'o')
    k.P('M20 11.500h5.500a2 2 0 0 1 1.700.9l2.900 4.500a2 2 0 0 1 .4 1.200V23H20z','b',1,'M21 12.800h4.500'); k.p('M22.300 13.800h3l2.300 3.700h-5.300z','#e4f2fb',B,.7); [k.C(x,24.500,3.500,'d') or k.c(x,24.500,1.300,'#dbe4eb') for x in(7.500,24.500)]
many('truck truck-flatbed','orange',trk)
def upc(k,n):
    if 'scan' in n: [k.g(f'rotate({a} 16 16)') or k.E('M3 8.500V4.500A1.500 1.500 0 0 1 4.500 3H8.500','o',2.200,1.200) or k.x() for a in(0,90,180,270)]; k.r(5.500,7.500,21,17,1,*P['w'])
    else: k.R(2.500,5.500,27,21,1.500,'w')
    a,b,z=(5.500,9.500,1) if 'scan' not in n else (7.500,10,.8)
    for x,w in((0,2),(3,1),(5.200,1),(7.500,2.500),(11,1),(13.300,2),(16.500,1),(18.700,2.300)): k.r(round(a+x*z,2),b,round(w*z,2),13 if z==1 else 12,0,'#26343f')
    'scan' in n and k.l('M3 16H29','#e2431f',1.500)
many('upc upc-scan','blue',upc)
@I('wallet','orange')
def _(k): k.R(6,3.500,20,8,1,'g'); k.R(2.500,8,27,20.500,2.500,'t'); k.p('M2.500 13.500h9a4.500 4.500 0 0 0 9 0h9V26a2.500 2.500 0 0 1-2.500 2.500H5A2.500 2.500 0 0 1 2.500 26z',('#e0a866','#a8692c'),ET); k.h('M4 15h6.500')
@I('wallet2','orange')
def _(k): k.p('M6 9 24 3.500a1.500 1.500 0 0 1 2 1.400V9z',GN,EG); k.R(2.500,8,27,20.500,2.500,'t'); k.R(20,14.500,10.500,7.500,1.800,('t')); k.C(23.800,18.200,1.600,'y',.7)
# buildings
def bld(k,x=6,y=2.500,w=20,h=27,p='b',cols=3):
    k.R(x,y,w,h,1.300,p); g=(w-3)/cols
    for j in range(int((h-8)//4.700)):
        for i in range(cols): k.r(round(x+2+i*g,2),y+3.300+j*4.700,round(g-1,2),3.200,.4,('#fff8d0','#ffe07a') if (i+j)%3 else '#e6f3fb',P[p][1],.6)
    k.r(x+w/2-2.500,y+h-6,5,6,.3,'#26425a',P[p][1],.6)
BQ='add check dash down exclamation gear lock slash up x'.split()
def blg(k,n): bld(k,4 if n!='building' and 'slash' not in n else 6); q=n.split('-')[-1]; n!='building' and bd(k,q)
many(['building']+[f'building-{f}{q}' for f in('','fill-') for q in BQ],lambda n:'red' if n.endswith('slash') else 'blue',blg)
@I('buildings','blue')
def _(k): bld(k,2.500,11,13,18.500,'o',2); k.r(15,2.500,14.500,27,1.300,*P['b']); [k.r(x,y,3.200,3.200,.4,('#fff8d0','#ffe07a'),B,.6) for x in(17.500,23.500) for y in(6,11,16,21)]; k.o+=''
@I('hospital','red')
def _(k): k.R(2,13,28,16,1.200,'w'); k.R(8.500,3,15,26,1.200,'w'); k.r(12.500,5.500,7,7,.8,*P['r'],.8); S(k,'plus',16,9,2.500,W,1.900); k.r(13.500,22,5,7,.3,*P['b'],.8); [k.r(x,y,3,3,.3,*P['b'],.6) for x in(4,25) for y in(16.500,22.500)]; [k.r(x,16,3,3,.3,*P['b'],.6) for x in(11,18)]
# places
@I('bullseye','red')
def _(k): k.C(16,16,13.300,'r'); k.c(16,16,9.700,W); k.c(16,16,6.500,*P['r'],.6); k.c(16,16,2.800,W)
@I('compass','blue')
def _(k): k.R(13.500,1,5,3.500,1,'k',.9,False); k.C(16,17,12.800,'b'); k.c(16,17,9.500,*P['w'],.8); k.p('M21.500 11.500 17.800 18.800 14.200 15.200z',RD,ER,.7); k.p('M10.500 22.500 17.800 18.800 14.200 15.200z',GY,EK,.7); k.c(16,17,1.200,W,EK,.6)
def crs(k,n): k.c(16,16,9.500,'none',B,4.200); k.c(16,16,9.500,'none','#6fa8d2',2.400); k.E('M16 2.500V10M16 22V29.500M2.500 16H10M22 16H29.500','r' if n[-1]!='2' else 'o',2.300,1.400); n[-1]=='2' and k.C(16,16,2.200,'r',.8)
many('crosshair crosshair2','red',crs)
PINP='M16 2a9.500 9.500 0 0 1 9.500 9.500C25.500 18 19 23.500 16 29.500 13 23.500 6.500 18 6.500 11.500A9.500 9.500 0 0 1 16 2z'
def gp(k,z=1,x=0,y=0,p='r'): k.g(f'translate({16+x} {16+y}) scale({z}) translate(-16 -16)'); k.p(PINP,*P[p],1.100); k.h('M9.300 9.500a7 7 0 0 1 9-5.500',1.200,.7); k.c(16,11.500,3.700,W,P[p][1],.9); k.x()
@I('geo-alt','red')
def _(k): gp(k)
@I('geo','red')
def _(k): k.p('M16 21.500c7 0 13 1.500 13 4s-6 4-13 4-13-1.500-13-4 6-4 13-4z',('#dce8f1','#a9c1d2'),B); k.R(14.800,10,2.400,16,1,'k'); k.C(16,8,5.700,'r')
def mapp(k): k.p('M2.500 7 11.500 4v21l-9 3.500zM11.500 4l9 3.500v21l-9-3.500zM20.500 7.500l9-3.500v21l-9 3.500z',('#e7f4d2','#b2dc7c'),EG); k.p('M11.500 4l9 3.500v21l-9-3.500z',('#d3ebb0','#93c654'),EG); k.l('M4.500 20.500q4-6 7-5t9 4 7-8.500','#ee6c00',1.900)
@I('map','green')
def _(k): mapp(k); k.l('M6 9.500q2 3 4 2',"#4f93c6",1.700)
@I('pin-map','red')
def _(k): k.g('translate(0 6) scale(1 .82)'); mapp(k); k.x(); gp(k,.72,0,-5)
@I('radar','green')
def _(k): k.c(16,16,13.300,('#3f6b2a','#17300d'),'#122408',1.200); k.o+='<g fill="none" stroke="#a5dd3c" stroke-width="1.100" stroke-opacity=".8"><circle cx="16" cy="16" r="8.700"/><circle cx="16" cy="16" r="4.400"/><path d="M16 3.500V28.500M3.500 16H28.500"/></g>'; k.p('M16 16 24.500 6.500A12.700 12.700 0 0 1 28.700 16z','#a5dd3c',None,1,'opacity=".6"'); k.l('M16 16 24.500 6.500','#d9ff9a',1.800); k.c(10.500,11,1.800,'#ff6a3c')
def ge(k,n): k.c(16,16,14,GN); k.bs(n,'b',sw=.35,hi=False); k.h('M5.500 11.500A11.500 11.500 0 0 1 26.500 11.500',1.300,.55)
many('globe-americas globe-asia-australia globe-central-south-asia globe-europe-africa','blue',ge)
# dates
def cal(k,p='r',v=1,top=5.500):
    k.r(3.500,5.500,25,23,2,WH,B); k.p('M3.500 12V7.500a2 2 0 0 1 2-2h21a2 2 0 0 1 2 2V12z',*P[p]); k.h('M5.200 6.700h21.600',.8,.6); [k.R(x-1.200,2.800,2.400,6,1.200,'k',.8,False) for x in(9.500,22.500)]
def grid(k,cells,hi=(),y0=14.300):
    for j in range(3):
        for i in range(5):
            if cells=='all' or (j,i) in cells: k.r(6.300+i*4.100,y0+j*4.600,3,2.900,.6,*P['o' if (j,i) in hi else 'b'],.8)
def cald(k,n):
    f,_,q=n.partition('-'); v=f[8:]; cal(k,{'':'r','2':'b','3':'g','4':'o'}[v])
    if q in('check','minus','plus','x','heart'): S(k,{'minus':'dash'}.get(q,q),16,20.300,5,{'check':'g','plus':'g','minus':'o','x':'r','heart':'r'}[q],3)
    elif q=='date': T(k,'31',16,20.300,10,'#2f5b80',2.500)
    elif q=='day': k.l('M8 16h16M8 25h16',LN,1.500); k.R(8,18.300,16,4.400,1,'o',.9,False)
    elif q=='event': k.l('M7 16h18M7 20h9M7 24h9',LN,1.500); k.R(18.500,18.500,7,7,1,'o')
    elif q=='month': T(k,'M',16,20.300,9,'#2f5b80',2.500)
    elif q=='range': k.R(14,14.800,14.500,4,.8,'b',.9,False); k.R(3.500,21.500,14.500,4,.8,'o',.9,False)
    elif q=='week': grid(k,'all',[(1,i) for i in range(5)])
    elif v=='4': k.l('M4 12.500h24',EO,1)
    else: grid(k,[(j,i) for j in range(3) for i in range(5) if (j,i) not in((0,0),(2,4))],[(1,2)] if v=='2' else [(1,3)])
    
many(['calendar','calendar2','calendar4']+[f'calendar{v}-{q}' for v in('','2') for q in 'check date day event heart minus month plus range week x'.split()]+[f'calendar{v}-{q}' for v in '34' for q in('event','range','week')],lambda n:{'2':'blue','3':'green','4':'orange'}.get(n[8:9],'red'),cald)
@I('clock-history','blue')
def _(k): arw(k,[('M6 9A12.300 12.300 0 1 1 5 21.500',5,7.500,215)],'o',2.800,4.600); k.c(16.500,16,9,*P['w'],1); k.l('M16.500 10.500V16l4 2.500','#2f4658',2.200); k.c(16.500,16,1.300,*P['o'],.6)
