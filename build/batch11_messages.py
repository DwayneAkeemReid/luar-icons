"""Batch 11: messages, calls and network."""
from kit import *
W='#fff'
@I('at','blue')
def _(k): d='M21 11V18.500a3.500 3.500 0 0 0 7 0V16A12 12 0 1 0 22.500 26.200M21 16a5 5 0 1 1-10 0a5 5 0 1 1 10 0'; k.E(d,'b',2.700,1.700)
def bell(k,n):
    k.C(16,26.800,3,'o'); k.P('M16 2.500a1.900 1.900 0 0 1 1.900 2.100C22 5.500 24.500 9 24.500 13.500c0 6 1.500 8.500 4 10.500a1 1 0 0 1-.700 1.800H4.200a1 1 0 0 1-.7-1.800c2.500-2 4-4.500 4-10.500C7.500 9 10 5.500 14.100 4.600A1.900 1.900 0 0 1 16 2.500z','y',1.100); k.h('M9.700 18c.4-3 .2-4.500.2-5a7 7 0 0 1 4-6.200',1.200,.85)
    if 'slash' in n: cut(k)
many('bell bell-slash',lambda n:'red' if 'slash' in n else 'yellow',bell)
def bc(k,n):
    for a,r in(('b',5.500),('b',10)):
        x=r*.72; k.E(f'M{16-x-1.500:.2f} {14-x:.2f}A{r+1.800} {r+1.800} 0 0 0 {16-x-1.500:.2f} {14+x:.2f}M{16+x+1.500:.2f} {14-x:.2f}A{r+1.800} {r+1.800} 0 0 1 {16+x+1.500:.2f} {14+x:.2f}','b',2.300,1.400)
    if 'pin' in n: k.R(14.700,14,2.600,15,1.200,'k'); k.C(16,13.500,3.600,'r')
    else: k.C(16,14,3.600,'o')
many('broadcast broadcast-pin','blue',bc)
CR='M16 3.500c-7.700 0-13.500 5-13.500 11.300 0 3.400 1.600 6.300 4.200 8.300-.2 1.800-.9 3.600-2.100 5.200a.6.6 0 0 0 .5 1c3-.3 5.600-1.500 7.300-2.900 1.200.2 2.400.3 3.600.3 7.700 0 13.500-5.300 13.500-11.900S23.700 3.500 16 3.500z'
CLF='M5 3.500h22A2.500 2.500 0 0 1 29.500 6v14.500A2.500 2.500 0 0 1 27 23H10.500L4 28.800a.9.9 0 0 1-1.500-.700V6A2.500 2.500 0 0 1 5 3.500z'
CSQ='M5 3.500h22A2.500 2.500 0 0 1 29.500 6v14.500A2.500 2.500 0 0 1 27 23h-6l-4.200 5.500a1 1 0 0 1-1.600 0L11 23H5a2.500 2.500 0 0 1-2.500-2.500V6A2.500 2.500 0 0 1 5 3.500z'
def chat(k,n):
    q=n[5:]; sh=q.split('-')[0] if q.split('-')[0] in('left','right','square') else ''; q=q[len(sh):].strip('-'); p='b' if not sh else 'g' if sh=='square' else 'b'
    if q in('heart',): p='w'
    if sh=='right': k.g('translate(32 0) scale(-1 1)')
    k.p({'':CR,'left':CLF,'right':CLF,'square':CSQ}[sh],*P[p],1.100); k.h('M5 14C5.500 9 10 5.200 16 5.200S26 8.500 27 13' if not sh else 'M5.500 4.900h21',1,.7)
    if sh=='right': k.x()
    y=15 if not sh else 13.300; c=W if p!='w' else B
    if q=='dots': [k.c(x,y,2.200,W) for x in(9.500,16,22.500)]
    elif q=='heart': S(k,'heart',16,y+.3,5.800,'r')
    elif q=='quote': k.p(tx(SOLID['quote'],16,y,6,180),W)
    elif q=='text': k.l(f'M8.500 {y-4.300}h15M8.500 {y}h15M8.500 {y+4.300}h9',W,2)
many([f'chat{s}{q}' for s in('','-left','-right','-square') for q in('','-dots','-heart','-quote','-text')],lambda n:'red' if 'heart' in n else 'green' if 'square' in n else 'blue',chat)
def env(k,p='w',y=0): 
    k.r(2.500,6.500+y,27,19.500,2,*P[p]); k.l(f'M3.500 {25+y} 13 {16.500+y}M28.500 {25+y} 19 {16.500+y}','#7ba8ca',1.300); k.p(f'M3 {7.500+y}Q4 {6.500+y} 5 {6.500+y}h22Q28 {6.500+y} 29 {7.500+y}L17.500 {18+y}a2.200 2.200 0 0 1-3 0z',('#c4def1','#8fbcdd'),B); k.h(f'M5.500 {7.700+y}h21')
def envo(k,inner=None):
    k.p('M2.500 13 16 3l13.500 10v14a2 2 0 0 1-2 2h-23a2 2 0 0 1-2-2z',('#7ba8ca','#4a7fa9'),B)
    if inner: inner()
    k.p('M2.500 13.500 13 21.300a5 5 0 0 0 6 0L29.500 13.500V27a2 2 0 0 1-2 2h-23a2 2 0 0 1-2-2z',WH,B); k.l('M4 28 12 21M28 28 20 21','#7ba8ca',1.300)
def envelope(k,n):
    q=n[9:]
    if q.startswith('open'): envo(k,(lambda:S(k,'heart',16,13.500,6.500,'r')) if 'heart' in q else (lambda:k.p('M4.500 13 16 4.500 27.500 13 16 21.500z',('#dcebf6','#a9cbe4')))); return
    if q.startswith('paper'):
        def f():
            k.R(6.500,3,19,18,1,'w'); S(k,'heart',16,12,5,'r') if 'heart' in q else k.l('M10 7.500h12M10 11.500h12M10 15.500h8',LN,1.600)
        envo(k,f); return
    env(k)
    if q=='at': k.c(24.200,24.200,6.900,*P['b']); k.l('M26.500 21.800V24.800c0 1.600 2.500 1.500 2.500-.6a4.800 4.800 0 1 0-2 3.900M26.500 24.200a2.300 2.300 0 1 1-4.600 0a2.300 2.300 0 1 1 4.600 0',W,1.200)
    elif q: bd(k,q.replace('arrow-',''))
many('envelope '+' '.join('envelope-'+q for q in 'arrow-down arrow-up at check dash exclamation heart open open-heart paper paper-heart plus slash x'.split()),lambda n:'red' if n.split('-')[-1] in('slash','x','heart') else 'blue',envelope)
@I('flag','red')
def _(k): k.R(4,2,3,28,1.500,'k'); k.P('M7 4.500c5-2.500 8 2 12.500 1.500 3-.3 5.500-1.500 8.500-2.500v15c-3 1-5.500 2.200-8.500 2.500C15 21.500 12 17 7 19.500z','r',1.100); k.h('M8.300 5.600c4.200-1.700 7 2.200 11.200 1.700 2.500-.3 4.700-1.100 7-1.900',1,.7)
FW='M17 7V2.800a.8.8 0 0 1 1.300-.600L30 11.500a1.500 1.500 0 0 1 0 2.400L18.300 23.200a.8.8 0 0 1-1.300-.600V18.500C10 18 5.500 20.500 2.500 27.500 1.800 16 8 7.500 17 7z'
@I('forward','blue')
def _(k): k.P(FW,'b',1.100); k.h('M4 22C5 13 10.500 8.500 18.300 8.300V4.500',1,.6)
@I('reply','blue')
def _(k): k.g('translate(32 0) scale(-1 1)'); k.P(FW,'o',1.100); k.h('M4 22C5 13 10.500 8.500 18.300 8.300V4.500',1,.6); k.x()
@I('reply-all','blue')
def _(k): k.g('translate(32 0) scale(-1 1)'); k.p('M20 2.800a.8.8 0 0 1 1.300-.6L31 11.500a1.500 1.500 0 0 1 0 2.400L21.300 23.200a.8.8 0 0 1-1.300-.6z',YE,EY); k.g('translate(-1.500 0) scale(.9 1)'); k.P(FW,'o',1.100); k.x(); k.x()
OC=('#a9dcff','#2f7ec0'); GL_=('#a5dd3c','#4f9a00')
def wire(k,p='b'):
    k.c(16,16,13.300,OC,B,1.200); k.l('M16 3V29M3 16H29M5.500 9H26.500M5.500 23H26.500M16 3C8.500 9 8.500 23 16 29M16 3C23.500 9 23.500 23 16 29',W,1.500); k.c(16,16,13.300,'none',B,1.200)
@I('globe','blue')
def _(k): wire(k)
@I('globe2','blue')
def _(k): wire(k)
def tr(k,y=0,p='b'): k.p(f'M7.500 {8+y}h17L29.500 {17+y}v7.500a2 2 0 0 1-2 2h-23a2 2 0 0 1-2-2V{17+y}z',('#7ba8ca','#4a7fa9'),B); k.p(f'M2.500 {17+y}h8c.5 3 2.500 4.500 5.500 4.500s5-1.500 5.500-4.500h8v7.500a2 2 0 0 1-2 2h-23a2 2 0 0 1-2-2z',*P['w']); k.h(f'M8.500 {9.300+y}h15')
@I('inbox','blue')
def _(k): k.g('translate(0 -1)'); tr(k); k.x()
@I('inboxes','blue')
def _(k): k.g('translate(4 -3.500) scale(.75)'); tr(k); k.x(); k.g('translate(4 10.500) scale(.75)'); tr(k); k.x()
def qr(k,n):
    if 'scan' in n: [k.g(f'rotate({a} 16 16)') or k.E('M3 8.500V4.500A1.500 1.500 0 0 1 4.500 3H8.500','o',2.200,1.200) or k.x() for a in(0,90,180,270)]; k.g('translate(16 16) scale(.68) translate(-16 -16)')
    else: k.g('translate(0 0)')
    k.R(2.500,2.500,27,27,2,'w'); c='#26343f'
    for x,y in((5.500,5.500),(18.500,5.500),(5.500,18.500)): k.r(x,y,8,8,.6,c); k.r(x+1.600,y+1.600,4.800,4.800,.3,W); k.r(x+2.800,y+2.800,2.400,2.400,.2,'#3f7fb5')
    for x,y in((18.500,18.500),(21.200,21.200),(23.900,18.500),(18.500,23.900),(23.900,23.900)): k.r(x,y,2.700,2.700,.2,c)
    k.x()
many('qr-code qr-code-scan','blue',qr)
def rec(k,n):
    v=int(n[-1]); 
    for i in range(4): x=3+i*7; h=(6,12,18.500,25)[i]; k.R(x,28.500-h,5,h,1.100,'g' if i<v else 'k',1)
many([f'reception-{i}' for i in range(5)],'green',rec)
@I('rss','orange')
def _(k): k.C(7,25,3.800,'o'); k.E('M4 13.500A14.500 14.500 0 0 1 18.500 28','o',3.800); k.E('M4 5A23 23 0 0 1 27 28','o',3.800)
@I('search-heart','red')
def _(k): D['search'](k); S(k,'heart',12.800,13,5.300,'r')
def snd(k,n):
    D['cursor'](k)
    q=n[5:].replace('arrow-','')
    if q: bd(k,q)
many('send send-arrow-down send-arrow-up send-check send-dash send-exclamation send-plus send-slash send-x',lambda n:'red' if n.endswith(('slash','-x')) else 'blue',snd)
@I('share','blue')
def _(k): k.l('M9 16 24 7M9 16 24 25',EK,3.600); k.l('M9 16 24 7M9 16 24 25','#c3d0da',1.600); k.C(7,16,4.800,'b'); k.C(24.500,6.800,4.300,'g'); k.C(24.500,25.200,4.300,'o')
def tel(k,n):
    q=n[10:]; k.bs('telephone-fill','g',z=1.9 if q else 2,x=0,y=1.600 if q else 0,sw=.55)
    if q in('plus','minus','x'): bd(k,q,24.500,7.500,6)
    elif q=='forward': arw(k,[('M17.500 7H25',28,7,90)],'o',2.800,4.200)
    elif q=='inbound': arw(k,[('M29 3 21.500 10.500',19.500,12.500,225)],'b',2.800,4.200)
    elif q=='outbound': arw(k,[('M19 13 26.500 5.500',28,4,45)],'o',2.800,4.200)
many('telephone telephone-forward telephone-inbound telephone-minus telephone-outbound telephone-plus telephone-x',lambda n:'red' if n.endswith(('-x','minus')) else 'green',tel)
@I('translate','blue')
def _(k): k.R(12.500,10.500,17,18.500,2,'b'); k.R(2.500,3,17,18.500,2,'w'); T(k,'A',11,12.300,9.500,'#ee6c00',2.300); k.l('M22 16.500h6M25 15v1.500M27 16.700c-.6 3-2.600 5.500-5 7M23 18.500c.8 2 2.500 4 4.500 5',W,1.500)
@I('voicemail','blue')
def _(k): k.E('M8 22.500H24','b',2.800); [k.C(x,16.500,6,'w') or k.c(x,16.500,6,'none',B,4.400) or k.c(x,16.500,6,'none','#6fa8d2',2.600) for x in(8,24)]
def wf(k,n):
    v={'wifi':3,'wifi-1':1,'wifi-2':2,'wifi-off':3}[n]
    for i,(x,y,r) in enumerate(((5.800,18.700,8.500),(10.700,13.700,15.500),(14.200,9.500,20.500))): (i<v or 'off' in n) and k.E(f'M{16-x*.85 if i else 16-5} {y+.0}A{r} {r} 0 0 1 {16+x*.85 if i else 21} {y}','b',3,1.600)
    k.C(16,24.500,2.900,'b')
    if 'off' in n: cut(k)
many('wifi wifi-1 wifi-2 wifi-off',lambda n:'red' if 'off' in n else 'blue',wf)
