"""Batch 7: interface, keyboard, windows and layout."""
from kit import *
W='#fff'
KEY=lambda k,p='w':(k.R(2.5,4,27,25,3.500,'k'),k.r(5,5.500,22,19.500,2.500,WH,LN,.8))
def key(k,n):      # a keyboard key with its symbol
    KEY(k); g=lambda d,w=2.200,c='#2f6a9c': k.l(d,c,w)
    if n=='alt': g('M9.500 11h4l5 9h4M18.500 11h4')
    elif n=='option': g('M9.500 11h4l5 9h4M18.500 11h4',2.200,'#ee6c00')
    elif n=='command': g('M13 12.300h6v6h-6zM13 12.300h-1.700a1.900 1.900 0 1 1 1.700-1.900zM19 12.300v-1.900a1.900 1.900 0 1 1 1.700 1.900zM19 18.300h1.700a1.900 1.900 0 1 1-1.700 1.900zM13 18.300v1.900a1.900 1.900 0 1 1-1.700-1.900z',1.700)
    elif n=='shift': k.p('M16 8 23 15.500h-3.500V21h-7v-5.500H9z',BL,B)
    elif n=='capslock': k.p('M16 7.500 22.500 14h-3.300v4h-6.400v-4H9.500z',BL,B); k.R(12.300,20,7.400,2.400,.5,'o',.8,False)
    elif n=='escape': g('M12 11.500a6 6 0 1 0 8 0',2.200); arw(k,[('M16 15.500V11',16,9.500,0)],'o',2,3)
    elif n=='eject': k.p('M16 8.500 23.500 16h-15z',BL,B); k.R(8.500,18.300,15,3.400,.8,'b',.9,False)
many('alt option command shift capslock escape eject','blue',key)
def bsp(k,n):
    r='reverse' in n
    if r: k.g('translate(32 0) scale(-1 1)')
    k.P('M11.500 6.500H27a2.500 2.500 0 0 1 2.500 2.500v14a2.500 2.500 0 0 1-2.500 2.500H11.500a2.500 2.500 0 0 1-1.900-.9L2.800 17a1.500 1.500 0 0 1 0-2l6.800-7.600a2.500 2.500 0 0 1 1.900-.9z','r',1,'M11.800 7.800h15'); S(k,'x',19,16,5,W,3)
    if r: k.x()
many('backspace backspace-reverse','red',bsp)
BS={'':'','-all':'tblrcm','-bottom':'b','-center':'c','-inner':'cm','-left':'l','-middle':'m','-outer':'tblr','-right':'r','-top':'t'}
def bor(k,n):
    on=BS[n[6:]]; L=dict(t='M5 5H27',b='M5 27H27',l='M5 5V27',r='M27 5V27',c='M5 16H27' if on!='cm' else 'M16 5V27',m='M16 5V27' if on!='cm' else 'M5 16H27')
    k.r(4,4,24,24,1,WH)
    for q,d in L.items():
        if q not in on: k.o+=f'<path d="{d}" fill="none" stroke="#8fa3b3" stroke-width="2" stroke-linecap="round" stroke-dasharray="0 3.667"/>'
    if on=='tblrcm': L['c'],L['m']='M16 5V27','M5 16H27'
    if on: d=' '.join(L[q] for q in on); v=len(on)>2; k.l(d,B if v else EO,3 if v else 4.200); k.l(d,k.u(BL if v else OR),1.500 if v else 2.500)
many(['border'+q for q in BS],'blue',bor)
def sunny(k,n):
    lo='low' in n; alt='alt' in n
    if alt:
        c=k.clip('M0 0H32V20.500H0z'); k.o+=f'<g clip-path="url(#{c})">'; k.c(16,20.500,7,YE,EY,1.100); k.x(); R=range(180,361,45)
        k.g('translate(0 0)'); 
        for a in R: ray(k,16,20.500,a,10.500,14.500 if not lo else 11.500,3 if not lo else 3)
        k.x(); k.R(3,23.500,26,3,1.500,'b')
    else:
        for a in range(0,360,45): ray(k,16,16,a,10.500 if not lo else 11.500,14 if not lo else 11.600,2.600 if not lo else 3)
        k.C(16,16,7,'y',1.100)
def ray(k,x,y,a,r0,r1,w,p='o'):
    t=math.radians(a); k.l(f'M{x+r0*math.cos(t):.2f} {y+r0*math.sin(t):.2f}L{x+r1*math.cos(t):.2f} {y+r1*math.sin(t):.2f}',P[p][1] if p!='o' else '#d97800',w+1.200); k.l(f'M{x+r0*math.cos(t):.2f} {y+r0*math.sin(t):.2f}L{x+r1*math.cos(t):.2f} {y+r1*math.sin(t):.2f}','#ffc233',w-.4)
many('brightness-alt-high brightness-alt-low brightness-high brightness-low','yellow',sunny)
CK='M-.9 .1L-.25 .75L.95 -.7'
@I('check-all','green')
def _(k): k.E(tx(CK,20,16,9.500),'g',3.600); k.l(tx(CK,11.500,16,9.500),W,7.500); k.E(tx(CK,11.500,16,9.500),'g',3.600)
@I('check2','green')
def _(k): k.E(tx(CK,16,16,11.500),'g',3.200)
@I('check2-all','green')
def _(k): k.E(tx(CK,20.500,16,9),'g',2.600); k.l(tx(CK,11,16,9),W,6); k.E(tx(CK,11,16,9),'g',2.600)
@I('check2-circle','green')
def _(k): shape(k,'circle','w'); k.c(16,16,13.300,'none',EG,2.200); k.l(tx(CK,18.500,13.500,10),W,7); k.E(tx(CK,18.500,13.500,10),'g',3.600)
@I('check2-square','green')
def _(k): shape(k,'square','w'); k.l(tx(CK,18.500,13.500,10),W,7); k.E(tx(CK,18.500,13.500,10),'g',3.600)
@I('copy','blue')
def _(k): k.R(10.500,3,18.500,18.500,2.200,'w'); k.R(3,10.500,18.500,18.500,2.200,'b')
@I('dot','blue')
def _(k): k.C(16,16,5,'b')
FN='M3.500 4.500h25a1 1 0 0 1 .8 1.600L20 17.500v9.300a1 1 0 0 1-.5.9l-6 2.800a1 1 0 0 1-1.500-.9V17.500L2.700 6.100a1 1 0 0 1 .8-1.600z'
@I('funnel','orange')
def _(k): k.P(FN,'o',1.100,'M5.500 5.800h21'); k.h('M13.400 27.500V17L5.500 7.300',.8,.5)
def filt(k,n):
    q=n[7:]; L=((4,28,8),(8.500,23.500,16),(13,19,24))
    if q=='left': L=((4,28,8),(4,20,16),(4,12,24))
    if q=='right': L=((4,28,8),(12,28,16),(20,28,24))
    if q in('circle','square'): shape(k,q,'b'); [k.l(f'M{a} {y}H{b}',W,2.800) for a,b,y in((9,23,11),(11.500,20.500,16),(14,18,21))]; return
    for (a,b,y),p in zip(L,'bbb'): k.E(f'M{a} {y}H{b}',p,3.200)
many('filter filter-circle filter-left filter-right filter-square','blue',filt)
def fs(k,n):
    for a in(0,90,180,270):
        k.g(f'rotate({a} 16 16)'); k.E('M5 11.500V5h6.500' if 'exit' not in n else 'M5 12h7V5','o' if 'exit' in n else 'g',3.200); k.x()
many('fullscreen fullscreen-exit',lambda n:'orange' if 'exit' in n else 'green',fs)
@I('grip-horizontal','blue')
def _(k): [k.C(x,y,2.200,'k',.9) for x in(5,12.300,19.700,27) for y in(12,20)]
@I('grip-vertical','blue')
def _(k): [k.C(x,y,2.200,'k',.9) for y in(5,12.300,19.700,27) for x in(12,20)]
def ind(k,n):
    k.R(24.500 if n=='unindent' else 4,4,3.500,24,1.500,'b')
    if n=='indent': arw(k,[('M12 16H24',26,16,90)],'g',4,6)
    else: arw(k,[('M20 16H8',6,16,270)],'o',4,6)
many('indent unindent',lambda n:'green' if n=='indent' else 'orange',ind)
@I('link','blue')
def _(k): k.g('rotate(45 16 16)'); D['link-45deg'](k); k.x()
def menu(k,n):
    if n=='menu-app': k.R(4,3,8,8,1.500,'b'); y=12.500; h=16.500; k.R(4,y,24,h,2,'w'); k.r(4.500,y+5,23,5.500,0,YE); k.l(f'M8 {y+3}h13M8 {y+7.800}h13M8 {y+12.800}h9','#4a7fa9',1.700); return
    if n=='menu-button': k.R(2.5,3.500,19,8,2,'b'); k.p('M14 6.300h5L16.500 9z','#fff'); k.l('M6 7.500h4.500',W,1.800); k.R(8,12.500,21.500,16.500,2,'w'); k.r(8.500,17.500,20.500,5,0,YE); k.l('M12 15.300h12M12 20h12M12 25h9','#4a7fa9',1.700); return
    if n=='menu-up': k.g('translate(0 32) scale(1 -1)')
    k.p('M4 8.500h5.500L12.500 4l3 4.500H28A1.500 1.500 0 0 1 29.500 10v17.500A1.500 1.500 0 0 1 28 29H4a1.500 1.500 0 0 1-1.500-1.500V10A1.500 1.500 0 0 1 4 8.500z',WH,B); k.r(3,14.800,26,6.200,0,YE); k.l('M7 11.800h12M7 18h15M7 25h10','#4a7fa9',1.800)
    if n=='menu-up': k.x()
many('menu-app menu-button menu-down menu-up','blue',menu)
@I('plugin','green')
def _(k): k.bs('plugin','g')
@I('power','green')
def _(k): k.E('M10 7.500A11 11 0 1 0 22 7.500','g',3.800); k.E('M16 3.500V15','g',3.800)
@I('save','blue')
def _(k): k.R(3.5,8.500,25,20.500,2.200,'b'); k.r(7.500,8.500,17,14,0,'#e9f3fa'); k.p('M13 2.500h6V14h5.500L16 22.500 7.500 14H13z',GN,EG); k.h('M6 25.700h20',1,.6)
@I('save2','blue')
def _(k): k.R(3.5,5.500,25,23.500,2.200,'b'); k.R(7.500,18,17,7,.8,'w',.8); k.p('M13.300 1.500h5.400V8.500h4.800L16 16 8.500 8.500h4.800z',GN,EG)
def srt(k,n):
    q=n.split('-'); alt=q[-1]=='alt'; up='up' in q; arw(k,[('M8.500 27V8',8.5,6,0)] if up else [('M8.500 5V24',8.5,26,180)],'o' if up else 'b',3.800,5.400)
    if q[1] in('alpha','numeric'):
        a,b=('A','Z') if q[1]=='alpha' else ('1','9')
        if alt: a,b=b,a
        T(k,a,23,8.500,9,'b',2.200); T(k,b,23,23.500,9,'o',2.200)
    else:
        W4=(12,9,6,3) if not alt else (3,6,9,12)
        for y,w in zip((6,12.700,19.300,26),W4): k.l(f'M17.500 {y}h{w-1}','#4a7fa9',3)
many([f'sort{t}-{d}{a}' for t in('','-alpha','-numeric') for d in('down','up') for a in('','-alt')],lambda n:'orange' if 'up' in n else 'blue',srt)
@I('three-dots','blue')
def _(k): [k.C(x,16,3.200,'b') for x in(5.500,16,26.500)]
@I('three-dots-vertical','blue')
def _(k): [k.C(16,y,3.200,'b') for y in(5.500,16,26.500)]
def tog(k,n):
    on=n.endswith('on')
    if '2' in n: 
        k.R(4,12.500,24,7,3.500,'g' if on else 'k'); k.C(22 if on else 10,16,7,'w',1.100)
    else: k.R(2,8,28,16,8,'k'); k.C(10,16,6.300,'w')
many('toggle-off toggle2-off toggle2-on',lambda n:'green' if n.endswith('on') else 'blue',tog)
@I('toggles2','green')
def _(k): k.R(4,6,24,5,2.500,'g'); k.C(22,8.500,5.200,'w'); k.R(4,21,24,5,2.500,'k'); k.C(10,23.500,5.200,'w')
@I('trash','blue')
def _(k): D['trash3'](k)
@I('trash2','blue')
def _(k): k.p('M4.500 7h23l-2.700 20c-.3 1.700-4.300 2.800-8.800 2.800S7.500 28.700 7.200 27z',('#c4dbea','#5b8fb8'),B); k.p('M4 7a12 3.800 0 1 0 24 0a12 3.800 0 1 0-24 0z',('#e3eff7','#a9c9e0'),B); k.p('M7.500 7.500a8.500 2 0 0 1 17 0a8.500 2 0 0 1-17 0z','#3a6a92'); k.l('M11 14.500l1 11M16 15v11M21 14.500l-1 11','#3a6a92',1.400)
def ug(k,n):
    for i,(x,y) in enumerate(((3,3),(17.500,3),(3,17.500),(17.500,17.500))):
        if 'ui-c' in n: k.R(x,y,11.500,11.500,2,'w' if i else 'g'); S(k,'check',x+5.700,y+5.900,3.500,W if not i else 'g',2.300) if i in(0,3) else None
        else: k.C(x+5.700,y+5.700,5.700,'w'); k.C(x+5.700,y+5.700,2.700,'o',.7) if i in(0,3) else None
many('ui-checks-grid ui-radios-grid',lambda n:'green' if 'checks' in n else 'blue',ug)
def ua(k,n):
    c='circle' in n
    if c: shape(k,'circle','b')
    k.g('translate(16 16) scale(.74) translate(-16 -16.500)' if c else 'translate(0 0)')
    d='M5 11.500c4 1.500 7.500 2 11 2s7-.5 11-2M13.800 14v7l-2.300 8M18.200 14v7l2.300 8M16 14v6'
    if c: k.l(d,W,3.600); k.c(16,6,3.700,W)
    else: k.l(d,B,5.200); k.l(d,k.u(BL),3.400); k.C(16,5.500,3.900,'b')
    k.x()
many('universal-access universal-access-circle','blue',ua)
@I('view-list','blue')
def _(k): k.l('M3.500 5h25M3.500 27h25','#8fa3b3',2.600); k.R(3,9.500,26,13,2,'b')
@I('view-stacked','blue')
def _(k): k.R(3,4,26,10.500,2,'b'); k.R(3,17.500,26,10.500,2,'o')
@I('app','blue')
def _(k): k.R(3.500,3.500,25,25,6,'b',1.100)
@I('app-indicator','blue')
def _(k): k.R(3,6,23,23,5.500,'b',1.100); k.C(25,7,5,'r')
def term(k,n):
    D['terminal'](k); q=n.split('-')[1]
    if q=='split': k.l('M17.500 10v17',GY[0],1.500); k.r(16,9.800,13,17.200,0,'#3a4c5b'); k.l('M16 9.800V27.300','#b9c8d3',1.200); k.l('M19.500 14l3.500 3.500-3.500 3.500','#ffc04d',2.200)
    else: bd(k,q)
many('terminal-dash terminal-plus terminal-split terminal-x','blue',term)
def wn(k,n):
    q=n.split('-',1)[1]; win(k); [k.c(x,7.600,1.200,c) for x,c in((18.500,'#ffe684'),(22.300,'#a5dd3c'),(26.100,'#ff6a3c'))]
    if q=='desktop': k.r(3,11,26,16,1,('#8fcbf2','#e6f6ff')); k.R(6,13.500,5,4.500,.8,'o',.8,False); k.R(6,20,5,4.500,.8,'g',.8,False)
    elif q=='dock': [k.R(x,20.500,4.800,4.800,1,p,.8,False) for x,p in((7,'b'),(13.600,'o'),(20.200,'g'))]
    elif q=='fullscreen': [k.g(f'rotate({a} 16 19)') or k.E('M11 17.500v-3h3' if 1 else '','g',1.900,1.200) or k.x() for a in(0,90,180,270)]
    elif q=='sidebar': k.r(3,11,8,16,1,YE); k.l('M11.500 10.500v17',B,1); k.l('M15 15h11M15 19h11M15 23h7',LN,1.400)
    elif q=='split': k.l('M16 10.500v17',B,1.200); k.r(16.500,11,12.500,16,1,('#d3e8f6','#a9cde6'))
    else: k.l('M6 15h14M6 19h9',LN,1.500); bd(k,q)
many('window-dash window-desktop window-dock window-fullscreen window-plus window-sidebar window-split window-x','blue',wn)
def boxes(k,B_): [k.R(x,y,w,h,1.600,p) for x,y,w,h,p in B_]
LAY={'columns':[(3,4,12,24,'b'),(17,4,12,24,'b')],'columns-gap':[(3,3,11.500,8,'o'),(3,13.500,11.500,15.500,'b'),(17.500,3,11.500,15.500,'b'),(17.500,21,11.500,8,'g')],
 'grid':[(3,3,11.500,11.500,'b'),(17.500,3,11.500,11.500,'g'),(3,17.500,11.500,11.500,'g'),(17.500,17.500,11.500,11.500,'b')],'grid-1x2':[(3,3,11.500,26,'b'),(17.500,3,11.500,11.500,'o'),(17.500,17.500,11.500,11.500,'g')],
 'grid-3x2':[(2.500+i*9.300,6.500+j*10,8.300,9,p) for j,r in enumerate(('bgo','gob')) for i,p in enumerate(r)],'grid-3x2-gap':[(3+i*9.500,8+j*9.500,7,6.500,p) for j,r in enumerate(('bgo','gob')) for i,p in enumerate(r)],
 'grid-3x3-gap':[(4+i*9,4+j*9,6,6,p) for j,r in enumerate(('bgo','gob','obg')) for i,p in enumerate(r)],'layout-wtf':[(3,3,9,9.500,'o'),(14.500,3,14.500,9.500,'b'),(3,15,14.500,14,'b'),(20,15,9,14,'g')]}
many(LAY,'blue',lambda k,n: boxes(k,LAY[n]))
@I('kanban','blue')
def _(k): k.R(3,3,26,26,2.200,'w'); boxes(k,[(6,6,5.700,19,'b'),(13.200,6,5.700,9,'o'),(20.400,6,5.700,13.500,'g')])
def lay(k,n):
    rev='reverse' in n; txt='text' in n
    if 'window' in n: win(k); y0,h=10.500,17
    else: k.R(2.5,4.500,27,23,2.200,'w'); y0,h=5,22
    if n=='layout-three-columns': k.r(3,5,6.500,22,1.700,YE); k.r(22.500,5,6.500,22,1.700,YE); k.l('M9.500 5v22M22.500 5v22',B,1); k.l('M12.500 11h7M12.500 15h7M12.500 19h5',LN,1.500); return
    if 'inset' in n: k.R(20 if rev else 5,7,7,18,1,'y',.9,False); return
    w=9; x=29-w if rev else 3
    if 'text' in n: k.r(x,y0+.0,w,h,1.500,YE)
    else: k.r(x,y0,w,h,1.500,YE)
    k.l(f'M{29-w if rev else 3+w} {y0-.5 if "window" not in n else y0}v{h+.500}',B,1)
    a=(15 if not rev else 6) 
    k.l(f'M{a} {y0+5}h11M{a} {y0+9}h11M{a} {y0+13}h7',LN,1.500)
    if txt: k.l(f'M{x+2.500} {y0+5}h4M{x+2.500} {y0+9}h4M{x+2.500} {y0+13}h4','#8a5a00',1.300)
many('layout-sidebar-inset layout-sidebar-inset-reverse layout-sidebar-reverse layout-text-sidebar layout-text-sidebar-reverse layout-text-window layout-text-window-reverse layout-three-columns','blue',lay)
