"""Batch 14: transport, road signs, luggage, badges, tools and medical."""
from kit import *
W='#fff'
def plane(k,n):
    k.g('translate(0 0)')
    if 'eng' in n: [k.R(x,14,3.200,6,1.500,'o',.9) for x in(5,23.800)]
    k.p('M16 1.500c1.700 0 2.500 2.200 2.500 4.500v5.500L30 19v3.200L18.500 19v5.500l4 3V30L16 28.300 9.500 30v-2.500l4-3V19L2 22.200V19l11.500-7.500V6c0-2.300.8-4.500 2.500-4.500z',BL,B,1.100); k.h('M14.900 12V6c0-1.500.4-2.500 1.100-3',1,.8); k.x()
many('airplane airplane-engines','blue',plane)
def veh(k,n):
    q=n.split('-')[0]
    if n=='train-front': q='train'
    wheels=lambda y=24.500:[k.R(x,y,4.500,5,1,'d',.9,False) for x in(4.500,23)]
    lights=lambda y,p='y':[k.C(x,y,1.900,p,.8) for x in(8,24)]
    GLS=('#e4f2fb','#8fc4e6')
    if q in('car','taxi','ev'):
        p={'car':'r','taxi':'y','ev':'g'}[q]; wheels()
        if q=='taxi': k.R(11.500,3,9,4.500,1,'d'); 
        k.p('M9 6.500h14a2.500 2.500 0 0 1 2.400 1.700L27.500 14h-23l2.100-5.800A2.500 2.500 0 0 1 9 6.500z',*P[p]); k.p('M9.500 8.500h13l1.700 5.500H7.800z',GLS,P[p][1],.8); k.R(2.500,13.500,27,12,2.800,p); lights(18.500,'w'); k.l('M12.500 18h7M12.500 21.500h7',P[p][1],1.500)
        if q=='ev': k.p(tx(SOLID['bolt'],16,19.500,5),YE,EY,.8)
    elif q=='truck': wheels(25); k.R(5,3,22,23.500,2.200,'o'); k.r(7.500,8,17,8,1,GLS,EO,.8); lights(21.500,'w'); k.l('M12.500 20.500h7M12.500 23.500h7',EO,1.500); k.R(1.500,10,2.800,6,.8,'d',.8,False); k.R(27.700,10,2.800,6,.8,'d',.8,False)
    elif q=='bus': wheels(25); k.R(4,2.500,24,24,2.800,'y'); k.R(10,4.300,12,3,.6,'d',.7,False); k.r(6.500,9,19,9.500,1,GLS,EY,.8); k.l('M16 9v9.500',EY,1); lights(22.500,'w'); k.R(.8,10,2.600,6,.8,'d',.8,False); k.R(28.600,10,2.600,6,.8,'d',.8,False)
    else:
        p={'train-front':'b','train-freight-front':'o','train-lightrail-front':'g'}[n]; k.l('M9 26 5 30M23 26l4 4M7.500 28.500h17',EK,2.200)
        if 'light' in n: k.l('M11 4.500 16 1.500l5 3',EK,1.600)
        k.R(5,4 if 'light' in n else 2.500,22,23,4 if n=='train-front' else 2.500,p)
        if 'freight' in n: k.r(8,7,6.800,7,.8,GLS,EO,.8); k.r(17.200,7,6.800,7,.8,GLS,EO,.8); k.r(5.500,17,21,3.500,0,'#fff3c0')
        else: k.r(8,8,16,9,1.400,GLS,P[p][1],.8); k.l('M13 5.500h6',W,1.600)
        lights(22.500,'w')
many('bus-front car-front ev-front taxi-front truck-front train-front train-freight-front train-lightrail-front',lambda n:dict(bus='yellow',car='red',ev='green',taxi='yellow',truck='orange').get(n.split('-')[0],'orange' if 'freight' in n else 'green' if 'light' in n else 'blue'),veh)
def pump(k,n):
    ev='ev' in n; p='g' if ev or 'diesel' in n else 'r'; k.E('M20 15h2.500v8a2.300 2.300 0 0 0 4.600 0V12.500L23.500 8','d',1.500,1.500); k.R(4,3,16,25,2,p); k.R(2,27,20,2.600,1,'k',1,False); k.r(7,6,10,7,.8,*P['w'],.8)
    if ev: k.p(tx(SOLID['bolt'],12,20,5.500),YE,EY,.9)
    elif 'diesel' in n: T(k,'D',12,20.500,6.500,W,2)
    else: k.p(tx('M0 -3C1 -1.200 2 0 2 1.200A2 2 0 0 1 -2 1.200C-2 0 -1 -1.200 0 -3Z',12,20.800,1.500),W)
many('ev-station fuel-pump fuel-pump-diesel',lambda n:'red' if n=='fuel-pump' else 'green',pump)
@I('scooter','blue')
def _(k): k.l('M18.500 5H22.500L25.500 21M7 24.500H18C18.500 19.500 21 17 24.500 16.500',B,4.200); k.l('M18.500 5H22.500L25.500 21M7 24.500H18C18.500 19.500 21 17 24.500 16.500','#6fa8d2',2.400); k.l('M17.500 5h3',ED,2.800); [k.C(x,25,3.800,'d') or k.c(x,25,1.400,'#dbe4eb') for x in(7,26)]
@I('bicycle','blue')
def _(k): [k.c(x,21,6.300,'none',ED,2.700) or k.c(x,21,6.300,'none','#9db0bf',1) for x in(8,24)]; k.l('M8 21 13 12H21.500L15.500 21H8M13 12 15.500 21M24 21 20 8.500H23.500',ER,3); k.l('M8 21 13 12H21.500L15.500 21H8M13 12 15.500 21M24 21 20 8.500H23.500','#ff7a50',1.500); k.l('M10.500 9h4.500',ED,2.600); k.l('M12.700 9.500 13 12',ED,1.500)
# road signs
def ar1(d,x,y,a): return [(d,x,y,a)]
def sign(k,n):
    q=n[5:]; post=False
    if q=='stop': shape(k,'octagon','r'); T(k,'STOP',16,16,6.500,W,1.800,1); return
    if q=='yield': k.p('M4.300 4h23.400a2.300 2.300 0 0 1 2 3.400L18 28a2.300 2.300 0 0 1-4 0L2.300 7.400a2.300 2.300 0 0 1 2-3.400z',RD,ER,1.100); k.p('M8 8h16L16 22z',W,ER,.7); return
    if q=='railroad': k.c(16,16,13.300,YE,'#3a2c00',1.300); k.l('M7.500 7.500 24.500 24.500M24.500 7.500 7.500 24.500','#26343f',3.400); T(k,'R',7.800,16.200,5,'#26343f',1.500); T(k,'R',24.200,16.200,5,'#26343f',1.500); return
    if q=='do-not-enter': shape(k,'circle','r'); k.r(7,13,18,6,1,W); return
    if q.startswith('no-'):
        k.c(16,16,12,W,ER,5.200); k.c(16,16,12,'none','#ee4a22',3.200)
        if 'parking' in q: T(k,'P',16.500,16,12,'#26343f',2.800)
        else: s='left' in q; k.g('' if s else 'translate(32 0) scale(-1 1)'); arw(k,[('M19.500 23V14H14',11,14,270)],'d',2.200,3.400); k.x()
        k.l('M7.800 7.800 24.200 24.200',ER,4); k.l('M7.800 7.800 24.200 24.200','#ee4a22',2.400); return
    yellow=not q.startswith('turn')
    if q=='dead-end':
        k.g('translate(16 16) scale(1) translate(-16 -16)'); shape(k,'diamond','y'); T(k,'DEAD',16,13,5,'#26343f',1.500,1.100); T(k,'END',16,20.500,5,'#26343f',1.500,1.100); k.x(); return
    if yellow: shape(k,'diamond','y'); c='d'
    else: shape(k,'diamond','b'); c='w'
    dk='#26343f' if yellow else W
    L=lambda d,w=3.400:k.l(d,dk,w)
    def A(d,x,y,a,h=4.600): k.l(d,dk,3.200); k.p(tx(f'M0 {-h*.95}L{h} {h*.35}H{-h}Z',x,y,1,a),dk,dk,1)
    if q=='intersection': L('M16 8V24M8 16H24')
    elif q=='intersection-side': L('M13 8V24M13 16H22')
    elif q=='intersection-t': L('M9 12H23M16 12V24')
    elif q=='intersection-y': L('M16 24V17L10 10.500M16 17L22 10.500')
    elif q=='stop-lights': k.r(12,6.500,8,19,2.200,DK,ED,.9); [k.c(16,y,2.200,*P[p],.5) for y,p in((10.500,'r'),(16,'y'),(21.500,'g'))]
    elif q.startswith('merge'):
        s='right' in q; k.g('translate(32 0) scale(-1 1)' if s else 'translate(0 0)'); A('M18 24V12',18,9.500,0,4.200); L('M10.500 20.500 17.500 15',2.900); k.x()
    elif q.startswith('turn'):
        s='right' in q; k.g('translate(32 0) scale(-1 1)' if s else 'translate(0 0)')
        A('M19.500 23.500V18L15 13.500',13.300,11.800,315,4.600) if 'slight' in q else A('M20.500 23V14.500H14',11,14.500,270,4.600)
        k.x()
many(['sign-'+q for q in 'dead-end do-not-enter intersection intersection-side intersection-t intersection-y merge-left merge-right no-left-turn no-parking no-right-turn railroad stop stop-lights turn-left turn-right turn-slight-left turn-slight-right yield'.split()],lambda n:'red' if n[5:] in('stop','yield','do-not-enter') or '-no-' in n else 'blue' if 'turn' in n else 'yellow',sign)
# luggage
def bp(k,n):
    v=n[8:]; p={'':'b','2':'g','3':'r','4':'o'}[v]; k.l('M12 6V4.500A2.500 2.500 0 0 1 14.500 2h3A2.500 2.500 0 0 1 20 4.500V6',P[p][1],2.400); k.R(2.500,16,5,10,1.800,p); k.R(24.500,16,5,10,1.800,p); k.P('M13 5h6a8 8 0 0 1 8 8v14a2.500 2.500 0 0 1-2.500 2.500h-17A2.500 2.500 0 0 1 5 27V13a8 8 0 0 1 8-8z',p,1.100,'M9 9a6.500 6.500 0 0 1 4-2.600h6')
    if v in('','3'): k.R(9,17,14,9,1.600,p); k.l('M9.500 20h13',P[p][1],1); k.R(17.500,19,2.500,4,.6,'y',.7,False); k.l('M12.500 12h7',W,2)
    elif v=='2': k.R(8.500,12,15,5.500,1.500,p); k.R(8.500,19.500,15,7,1.500,p); k.l('M13 14.700h6M13 22.500h6',W,1.600)
    else: k.R(9,15,14,11,1.600,p); k.l('M9.500 18.500h13',P[p][1],1); k.C(16,10.500,2.200,'w',.8)
many('backpack backpack2 backpack3 backpack4',lambda n:NAME[{'':'b','2':'g','3':'r','4':'o'}[n[8:]]],bp)
@I('duffle','blue')
def _(k): k.l('M10 13V9.500A2.500 2.500 0 0 1 12.500 7h7A2.500 2.500 0 0 1 22 9.500V13',ED,2.600); k.P('M6.500 11h19c3 0 5 4 5 8s-1.500 7.500-4 7.500h-21c-2.500 0-4-3.500-4-7.500s2-8 5-8z','b',1.100,'M7 12.300h18'); k.r(9,11.500,3.200,14.500,0,'#26425a'); k.r(19.800,11.500,3.200,14.500,0,'#26425a'); k.l('M13.500 14.500h5','#ffd65c',1.500)
def sc(k,n):
    if n=='luggage': k.l('M12 9V2.800h8V9',EK,2.600); k.R(7,8,18,19,2.400,'o'); k.l('M12 12v11M16 12v11M20 12v11',EO,1.600); [k.R(x,26.500,3.500,3,.8,'d',.8,False) for x in(9,19.500)]; return
    k.l('M11.500 9V6A2 2 0 0 1 13.500 4h5a2 2 0 0 1 2 2V9',ED,2.600)
    if n=='suitcase-lg': k.R(2,8,28,19,2.400,'t'); k.l('M7.500 8.500V26.500M24.500 8.500V26.500',ET,1.600)
    elif n=='suitcase2': k.R(4,8,24,20.500,2.400,'b'); k.r(4.500,15.500,23,3,0,'#dbeaf5'); k.R(14,14.500,4,5,.8,'y',.9,False)
    else: k.R(3,8,26,19.500,2.400,'t'); k.l('M10 12.500v10.500M16 12.500v10.500M22 12.500v10.500',ET,1.600)
many('luggage suitcase suitcase-lg suitcase2',lambda n:'blue' if n.endswith('2') else 'orange',sc)
@I('passport','blue')
def _(k): k.R(5.500,2.500,21,27,2,'b'); k.c(16,13,5.800,'none','#ffe07a',1.500); k.l('M10.500 13h11M16 7.500c-3 3.500-3 7.500 0 11M16 7.500c3 3.500 3 7.500 0 11','#ffe07a',1.200); k.l('M11 24h10','#ffe07a',2)
# badges
def bdg(k,n):
    t=n.split('-')[1].upper(); p={'4K':'d','8K':'d','HD':'d','SD':'d','AD':'o','CC':'d','TM':'w','WC':'b','VO':'g','3D':'r','AR':'p','VR':'p'}[t]; k.R(1.800,6,28.400,20,2.800,p,1.100); T(k,t,16,16,9.500,W if p!='w' else B,2.900)
many(['badge-'+q for q in '3d 4k 8k ad ar cc hd sd tm vo vr wc'.split()],lambda n:{'ad':'orange','3d':'red','vo':'green'}.get(n[6:],'blue'),bdg)
@I('explicit','red')
def _(k): shape(k,'square','r'); T(k,'E',16,16,13,W,3.400)
@I('markdown','blue')
def _(k): k.R(1.500,6,29,20,2.600,'b'); T(k,'M',10.500,16,9,W,2.600); k.l('M22.500 11.500V19M19 17l3.500 3.700L26 17',W,2.600)
def patch(k,n):
    q=n[6:]; p={'check':'b','exclamation':'o','minus':'r','plus':'g','question':'p'}[q]; pts=[]
    d='M'; N=8
    import math as m
    for i in range(N):
        a0=m.radians(i*45-22.5); a1=m.radians(i*45+22.5); r=11.300; x0,y0,x1,y1=16+r*m.cos(a0),16+r*m.sin(a0),16+r*m.cos(a1),16+r*m.sin(a1); d+=(f'{x0:.2f} {y0:.2f}' if i==0 else '')+f'A4.900 4.900 0 0 1 {x1:.2f} {y1:.2f}'
    k.p(d+'z',*P[p],1.200); k.h('M7.500 11.500A9.500 9.500 0 0 1 24.500 11.500',1.100,.6); S(k,{'minus':'dash'}.get(q,q),16,16,6,W,3.300)
many('patch-check patch-exclamation patch-minus patch-plus patch-question',lambda n:{'check':'blue','exclamation':'orange','minus':'red','plus':'green'}.get(n[6:],'blue'),patch)
# tools
@I('brush','orange')
def _(k): k.g('rotate(45 16 16)'); k.R(13.300,-3.500,5.400,17,2.600,'o'); k.R(12.300,13,7.400,5,.6,'k'); k.P('M12.300 18h7.400c2 4 .8 9-3.700 14.500C11.500 27 10.300 22 12.300 18z','b'); k.x()
@I('bucket','blue')
def _(k): k.l('M5 11C5 3.500 27 3.500 27 11',EK,2.400); k.P('M4 11h24l-2.500 16a2.500 2.500 0 0 1-2.500 2H9a2.500 2.500 0 0 1-2.500-2z','b',1.100); k.p('M3 9.500h26v3.500H3z',BL,B); k.l('M8.500 15.500 10 26',W,1.500)
def gw(k,n): cog(k,16,16,14.200,'k',False,12); k.c(16,16,8.600,W,EK,1); k.l('M16 16 24 16M16 16 12 9M16 16 12 23' if 'conn' in n else 'M16 16',EK,3) if 'conn' in n else None; k.C(16,16,3.600,'b' if 'conn' not in n else 'o',1)
many('gear-wide gear-wide-connected','blue',gw)
@I('hammer','orange')
def _(k): k.g('rotate(45 16 16)'); k.R(13.500,9,5,23,2,'t'); k.p('M7 1.500h15l4 3.500v3l-4-1.500v3.500H7a1.500 1.500 0 0 1-1.500-1.500V3A1.500 1.500 0 0 1 7 1.500z',GY,EK,1.100); k.h('M7.500 2.800h14'); k.x()
@I('highlighter','yellow')
def _(k): k.l('M3 29.500h13','#ffd02e',4); k.g('rotate(45 16 16)'); k.R(11,-4,10,17,2,'y'); k.R(11.500,12.500,9,3,.5,'d',.9,False); k.p('M12 15.500h8l-1.500 6h-5z',YE,EY); k.p('M13.700 21.500h4.600V25l-4.600 2.500z','#ffd02e',EY); k.x()
@I('marker-tip','orange')
def _(k): shape(k,'circle','w'); c=k.clip(SHAPE['circle']); k.o+=f'<g clip-path="url(#{c})">'; k.p('M9 30 13 12h6l4 18z',DK,ED); k.p('M13 12l3-8 3 8z',OR,EO); k.x(); k.c(16,16,13.300,'none',B,1.200)
@I('nut','blue')
def _(k): k.p(poly(6,14,0)+'M16 10.500a5.500 5.500 0 1 0 0 11a5.500 5.500 0 0 0 0-11z',*P['k'],1.200,'fill-rule="evenodd"'); k.h('M10 5.200h12M10.500 13A6.700 6.700 0 0 1 21.500 13',1,.8)
@I('pen','blue')
def _(k): k.g('rotate(45 16 16)'); k.R(12.500,-4,7,9,2.500,'b'); k.r(12.500,3.500,7,2.500,.3,*P['y'],.8); k.R(12.500,6,7,16.500,.4,'b'); k.p('M12.500 22.500h7L16 32z',GY,EK); k.p('M14.900 29h2.200L16 32z','#26343f'); k.x()
@I('pencil-square','orange')
def _(k): k.R(3,6,23,23,2.400,'w'); k.g('translate(5.500 -4.500) scale(.9)'); D['pencil'](k); k.x()
def sdr(k): k.R(12,-3,8,14.500,3.200,'r'); k.l('M14.500 .5v8M17.500 .5v8',ER,1.200); k.R(14.400,11.500,3.200,14,.5,'k',1,False); k.p('M13.800 25.500h4.400L17.700 31.500h-3.400z',GY,EK)
@I('screwdriver','red')
def _(k): k.g('rotate(45 16 16)'); sdr(k); k.x()
@I('tools','orange')
def _(k): k.g('rotate(-45 16 16)'); sdr(k); k.x(); k.g('translate(.5 .5)'); D['wrench'](k); k.x()
def wa(k,n):
    c='circle' in n
    if c: shape(k,'circle','o'); k.g('translate(6.200 6.200) scale(.62)')
    else: k.g('translate(0 0)')
    k.bs('wrench-adjustable','k',sw=.6); k.x()
many('wrench-adjustable wrench-adjustable-circle','orange',wa)
# medical
@I('capsule','red')
def _(k): cap(k)
def cap(k): k.g('rotate(45 16 16)'); k.p('M9.500 16V8.500a6.500 6.500 0 0 1 13 0V16z',RD,ER); k.p('M9.500 16V23.500a6.500 6.500 0 0 0 13 0V16z',WH,EK); k.h('M12 14.500V8.500a4 4 0 0 1 2-3.300',1.400,.8); k.x()
@I('capsule-pill','red')
def _(k): k.g('translate(-3.500 -3) scale(.95)'); cap(k); k.x(); k.c(23.500,23,6.500,WH,B); k.l('M19.500 23h8',B,1.300)
@I('lungs','red')
def _(k): k.bs('lungs-fill','r',sw=.55)
def rx(k,n): k.R(8,2.500,16,5.500,1.200,'w'); k.R(6,8,20,21.500,2.600,'o'); k.r(6.500,13,19,12,0,('#fff','#eef4f8'),EO,.7); (T(k,'RX',16,19,6.500,B,1.800) if n[-1]!='2' else S(k,'plus',16,19,3.600,'r',3))
many('prescription prescription2','orange',rx)
def vir(k,n):
    N=8
    for i in range(N): a=i*360/N; k.l(tx('M0 -8V-12',16,16,1,a),EG,2.600); x,y=16+13*math.sin(math.radians(a)),16-13*math.cos(math.radians(a)); k.C(round(x,2),round(y,2),1.900,'g' if n=='virus' else 'p',.8)
    k.C(16,16,9,'g' if n=='virus' else 'p',1.100); e=EG if n=='virus' else EP; [k.c(x,y,r,e) for x,y,r in((13,13,1.900),(19.500,14.500,1.500),(15,19.500,1.600),(20,19.700,1))]
many('virus virus2','green',vir)
