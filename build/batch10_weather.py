"""Batch 10: weather."""
from kit import *
W='#fff'
CL='M9 25.500a6.500 6.500 0 0 1-.700-12.960A8.500 8.500 0 0 1 24.600 11.400a7.100 7.100 0 0 1-.4 14.100z'
def cl(k,p='w',y=0,z=1,x=0): d=tx(tx(CL,-16,-16,1),16+x,16+y,z); k.p(d,*P[p],1.100); k.h(tx(tx('M9.800 13.600A7 7 0 0 1 16.500 7.800',-16,-16,1),16+x,16+y,z),1.100,.9)
CB=('#dcebf6','#8fb9d9')
def cloud(k,y=0,z=1,x=0,dark=False): d=tx(tx(CL,-16,-16,1),16+x,16+y,z); k.p(d,(('#b4c3cf','#6f8596') if dark else CB),EK if dark else B,1.100); k.h(tx(tx('M9.800 13.800A7 7 0 0 1 16.500 8',-16,-16,1),16+x,16+y,z),1.200,.95)
def sun(k,x,y,r,rays=8,r1=None):
    for i in range(rays): k.E(tx(f'M0 {-r-2.600}V{-(r1 or r+4.200)}',x,y,1,i*360/rays),'y',1.700,1.300)
    k.C(x,y,r,'y',1.100)
MO='M20.500 3.500A12.500 12.500 0 1 0 28.500 21.500 11.500 11.500 0 0 1 20.500 3.500z'
def drop(k,x,y,s=1): k.p(tx('M0 -3C1 -1.200 2 0 2 1.200A2 2 0 0 1 -2 1.200C-2 0 -1 -1.200 0 -3Z',x,y,s),BL,B,.8)
def flake(k,x,y,s,w=1.500): k.l(''.join(tx('M0 -1V1',x,y,s,a) for a in(0,60,120)),'#3f7fb5',w)
def cw(k,n):
    q=n[6:]
    if q in('arrow-down','download','arrow-up','upload'):
        dn='down' in q; sml='arrow' in q; cloud(k,-1 if sml else -3); blk(k,180 if dn else 0,'g' if dn else 'o',.62,0,3.500 if sml else 7); return
    if q in('check','minus','plus','slash'): cloud(k); return cut(k) if q=='slash' else bd(k,q)
    if q=='sun': sun(k,21.500,10.500,5.800); cloud(k,3.500,.86,-2.500); return
    if q=='moon': k.p(tx(MO,12.500,-1,.6),YE,EY); cloud(k,3.500,.86,-2.500); return
    if q in('haze','haze2','fog','fog2'):
        cloud(k,-5,.9,0,'haze' in q); L={'fog':'M5 23h22M9 28h14','fog2':'M3 23h15M22 23h7M6 28h8M18 28h9','haze':'M3 23h22M8 28h20','haze2':'M4 23h8M16 23h12M4 28h14M22 28h6'}[q]; k.E(L,'k',1.900,1.300); return
    dark=q in('lightning','lightning-rain','rain-heavy','hail'); 
    cloud(k,-5,.92,0,dark)
    if q=='drizzle': [drop(k,x,y,.8) for x,y in((10,23),(16,26.500),(22,23))]
    elif q=='rain': k.E('M10 23l-1.500 5M16 23l-1.500 5M22 23l-1.500 5','b',1.600,1.300)
    elif q=='rain-heavy': k.E('M8.500 22.500l-2.200 7.200M13.800 22.500l-2.200 7.200M19.100 22.500l-2.200 7.200M24.400 22.500l-2.200 7.200','b',1.600,1.300)
    elif q=='hail': [k.C(x,y,1.900,'w',.9) for x,y in((9,23.500),(16,23.500),(23,23.500),(12.500,28),(19.500,28))]
    elif q=='snow': [flake(k,x,y,3) for x,y in((9,24.500),(16,27.500),(23,24.500))]
    elif q=='sleet': flake(k,9,25,3.200); flake(k,23,25,3.200); k.E('M16.800 22.500l-1.600 6','b',1.600,1.300)
    elif 'lightning' in q: k.p(tx(SOLID['bolt'],16,24,7),YE,EY); 'rain' in q and k.E('M8 23l-1.700 5.500M25 23l-1.700 5.500','b',1.600,1.300)
many('cloud-arrow-down cloud-arrow-up cloud-check cloud-download cloud-drizzle cloud-fog cloud-fog2 cloud-hail cloud-haze cloud-haze2 cloud-lightning cloud-lightning-rain cloud-minus cloud-moon cloud-plus cloud-rain cloud-rain-heavy cloud-slash cloud-sleet cloud-snow cloud-sun cloud-upload',lambda n:'red' if 'slash' in n else 'blue',cw)
@I('cloud','blue')
def _(k): cloud(k)
@I('clouds','blue')
def _(k): cloud(k,-5,.62,6,True); cloud(k,3,.9,-2)
@I('cloudy','blue')
def _(k): cloud(k,-5.500,.62,7); cloud(k,3,.9,-2,True)
@I('sun','yellow')
def _(k): sun(k,16,16,7.500,8,12.500)
@I('sunrise','orange')
def _(k): ss(k,1)
def ss(k,up):
    c=k.clip('M0 0H32V24H0z'); k.o+=f'<g clip-path="url(#{c})">'; [k.E(tx('M0 -9.500V-11.500',16,24,1,a),'y',1.700,1.300) for a in(-75,-42,42,75)]; k.C(16,24,7,'o' if not up else 'y',1.100); k.x(); k.R(2.500,24.500,27,3,1.500,'b'); arw(k,[('M16 12V8',16,5.500,0) if up else ('M16 4V9',16,11.500,180)],'g' if up else 'r',2.800,4.200)
@I('sunset','orange')
def _(k): ss(k,0)
@I('moon-stars','yellow')
def _(k): k.p(tx(MO,-2,1.500,.95),YE,EY,1.100); k.h('M8 11.500a10 10 0 0 0 1 12',1.300,.8); S(k,'star',22.500,12,4.500,'o'); S(k,'star',28,20,2.700,'o')
@I('stars','yellow')
def _(k):
    st='M0 -1C.12 -.3 .3 -.12 1 0C.3 .12 .12 .3 0 1C-.12 .3 -.3 .12 -1 0C-.3 -.12 -.12 -.3 0 -1Z'
    k.p(tx(st,13,18,12),YE,EY,1.100); k.p(tx(st,24.500,7.500,6),OR,EO); k.p(tx(st,26,26,4),OR,EO)
@I('lightning','yellow')
def _(k): k.P('M19 2 6.500 17.500h8L11.500 30 25.500 12.500h-8.500z','y',1.200); k.h('M16.800 6 9.300 16.200',1,.9)
@I('lightning-charge','yellow')
def _(k): k.P('M19.500 2.500H11L7 17h6.500L10.500 29.500 25 12.500h-8z','y',1.200); k.h('M12 4 8.700 15.700h6.300',1,.9)
@I('hurricane','blue')
def _(k): k.bs('hurricane','b',sw=.5)
@I('tropical-storm','blue')
def _(k): k.bs('tropical-storm','o',sw=.5)
@I('tornado','blue')
def _(k): k.E('M4 5H28M6 10.300H25M9.500 15.600H23M12 20.900H20M14 26.200H18','k',2.600)
@I('moisture','blue')
def _(k): k.p(tx('M0 -3C1 -1.200 2 0 2 1.200A2 2 0 0 1 -2 1.200C-2 0 -1 -1.200 0 -3Z',11,18,4.300),BL,B); k.h('M6.200 22.500a5 5 0 0 0 3.300 5',1.400,.8); k.l('M28 4V28M23.500 4H28M25 10H28M23.500 16H28M25 22H28M23.500 28H28',EK,2)
@I('rainbow','red')
def _(k):
    c=k.clip('M0 0H32V25H0z'); k.o+=f'<g clip-path="url(#{c})" fill="none"><circle cx="16" cy="24" r="8.700" stroke="#5a7386" stroke-width="12.600"/>'
    for r,q in((13.200,'#ee4a22'),(10.300,'#ffb52e'),(7.400,'#7cc51e'),(4.500,'#4f95cb')): k.o+=f'<circle cx="16" cy="24" r="{r}" stroke="{q}" stroke-width="2.900"/>'
    k.x(); cloud(k,10,.36,-10.500); cloud(k,10,.36,10.500)
def sf(k,n):
    d='M0 -13V13'; b='M-3.200 -11L0 -7.500L3.200 -11'; 
    if n=='snow2': b+='M-3 -5.500L0 -2.500L3 -5.500'
    if n=='snow3': b='M-3.500 -9.500L0 -6L3.500 -9.500'
    D_=''.join(tx('M0 0V-13'+b,16,16,1,a) for a in range(0,360,60)); k.l(D_,B,3.600); k.l(D_,'#8cc4ea',1.800)
    if n=='snow3': [k.C(16+13*math.sin(math.radians(a)),16-13*math.cos(math.radians(a)),1.900,'b',.9) for a in range(0,360,60)]
many('snow snow2 snow3','blue',sf)
def th(k,x,lvl,p='r'):
    k.l(f'M{x} 6.500V23',EK,9.400); k.c(x,24,6.400,WH,EK); k.l(f'M{x} 6.500V23','#f4f8fb',7.400); k.c(x,24,4.200,*P[p],.7); k.l(f'M{x} {lvl}V24',P[p][0][1],3)
def the(k,n):
    q=n[12:]; m={'':(13,'r'),'half':(14,'o'),'high':(7,'r'),'low':(19,'b'),'snow':(18,'b'),'sun':(8,'r')}[q]
    x=16 if q not in('snow','sun') else 10; th(k,x,*m)
    if q=='snow': flake(k,23.500,10,6,2)
    elif q=='sun': sun(k,23.500,10,3.600,8,6.500)
    else: k.l(f'M{x+7} 7h3.500M{x+7} 12h3.500M{x+7} 17h3.500','#61717f',1.600)
many('thermometer thermometer-half thermometer-high thermometer-low thermometer-snow thermometer-sun',lambda n:'blue' if n[12:] in('low','snow') else 'orange' if 'half' in n else 'red',the)
@I('tsunami','blue')
def _(k): k.P('M2 19C2 9 9 4 17 4.500c6 .400 9 4 9 7.500 0 2.500-2 4-4 3.500-2.500-.6-2-3.300-4.300-3.500C14 11.700 13 15.500 15 18c2.500 3 8 3 14.500 1.500V25H2z','b',1.100,'M4 16C5 10 10 6 16.500 6'); k.E('M3 28.500q2.200-2.500 4.300 0t4.300 0 4.300 0 4.300 0 4.300 0 4 0','b',1.600,1.200)
@I('umbrella','red')
def _(k): k.l('M16 15V25.500a3 3 0 0 0 6 0',ET,3.400); k.l('M16 15V25.500a3 3 0 0 0 6 0','#e3b174',1.600); k.p('M2.500 17A13.500 13.500 0 0 1 29.500 17c-1.800-2-5.200-2-7 0-1.500-2-5-2.500-6.500-.5-1.500-2-5-1.500-6.500.5-1.800-2-5.200-2-7 0z',RD,ER); k.p('M16 3.500c-3.500 3-6 8-6.500 13.500 1.500-2 5-2.500 6.500-.5 1.500-2 5-1.500 6.500.5C22 11.500 19.500 6.500 16 3.500z',('#ffd9a0','#ffad33'),ER,.8); k.l('M16 3.500V1.500',ET,1.800)
@I('water','blue')
def _(k): [k.E(f'M2.500 {y}q3.400-4 6.750 0t6.750 0 6.750 0 6.750 0','b',2.800,1.600) for y in(8.500,16.500,24.500)]
@I('wind','blue')
def _(k): k.E('M2.500 11.500H19a4 4 0 1 0-3.800-5.200','b',2.500,1.500); k.E('M2.500 16.700H25.500a3.700 3.700 0 1 0-3.500-5','b',2.500,1.500); k.E('M2.500 22H18a3.600 3.600 0 1 1-3.400 4.800','b',2.500,1.500)
