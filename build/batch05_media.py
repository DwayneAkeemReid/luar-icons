"""Batch 5: playback and media, dice and card suits."""
from kit import *
W='#fff'
def tri(k,x,y,s,c,flip=False): d=tx('M-.55 -.9V.9L.95 0Z',x,y,s,180 if flip else 0); k.l(d,c,1.8); k.p(d,c)
def sym(k,q,c,x=16,y=16,s=8):
    if q=='play': tri(k,x-s*.05,y,s,c)
    elif q=='pause': [k.r(x+a*s-s*.24,y-s*.85,s*.48,s*1.7,.8,c) for a in(-.5,.5)]
    elif q=='stop': k.r(x-s*.75,y-s*.75,s*1.5,s*1.5,1.2,c)
    elif q=='record': k.c(x,y,s*.8,c)
    elif q in('fast-forward','rewind'):
        f=q=='rewind'; [tri(k,x+a*s*(-1 if f else 1),y,s*.72,c,f) for a in(-.62,.42)]
    else:
        f=q.endswith('start') or q.endswith('backward')
        g=-1 if f else 1
        if q.startswith('skip-e') or q.startswith('skip-s'): tri(k,x-g*s*.25,y,s*.85,c,f); k.r(x+g*s*.85-s*.17,y-s*.85,s*.34,s*1.7,.6,c)
        else: [tri(k,x+a*s*g,y,s*.62,c,f) for a in(-.72,.18)]; k.r(x+g*s*1.05-s*.15,y-s*.75,s*.3,s*1.5,.6,c)
PC={'play':'g','pause':'o','stop':'r','record':'r'}
def med(k,n):
    q,s=(n.rsplit('-',1)+[''])[:2] if n.endswith(('btn','circle')) else (n,'')
    if s=='btn': k.R(2.5,5.5,27,21,3,PC.get(q,'b')); sym(k,q,W,s=7 if 'fast' in q or 'rew' in q or 'skip' in q else 7.5)
    elif s: shape(k,'circle',PC.get(q,'b')); sym(k,q,W,s=7.4 if q!='play' else 8,x=17 if q=='play' else 16)
    else:
        g='rewind' in q or q.endswith('backward') or q.endswith('start')
        if g: k.g('translate(32 0) scale(-1 1)')
        t=lambda x,w,h: k.p(f'M{x} {16-h+1}V{16+h-1}a1.400 1.400 0 0 0 2.200 1.200L{x+w} 17.200a1.500 1.500 0 0 0 0-2.400L{x+2.2} {16-h-.2}A1.400 1.400 0 0 0 {x} {16-h+1}z',BL,B)
        if 'fast' in q or q=='rewind': t(3,12.500,9); t(16,12.500,9)
        elif q=='skip-start': t(5,17,11.500); k.R(22.5,4.5,5,23,1.3,'b')
        else: t(2,11,8.500); t(13.500,11,8.500); k.R(25.800,6.500,4,19,1.2,'b')
        if g: k.x()
many('fast-forward fast-forward-btn fast-forward-circle rewind rewind-btn rewind-circle skip-backward skip-backward-btn skip-backward-circle skip-end-btn skip-end-circle skip-forward skip-forward-btn skip-forward-circle skip-start skip-start-btn skip-start-circle pause-btn pause-circle play-btn play-circle record-btn stop-btn stop-circle',lambda n:NAME[PC.get(n.split('-')[0],'b')],med)
@I('record','red')
def _(k): k.C(16,16,10,'r')
@I('record2','red')
def _(k): k.C(16,16,11,'w'); k.C(16,16,6.500,'r')
@I('aspect-ratio','blue')
def _(k): k.R(2.5,5.5,27,21,2.4,'w'); k.E('M7 14v-4h4.500M25 18v4h-4.500','o',2.2,1.4)
@I('cassette','blue')
def _(k):
    k.R(2.5,6,27,20.5,2.4,'d'); k.R(6,9.500,20,9,1.2,'y',.8,False); [k.C(x,14,2.900,'w',.9) for x in(11.500,20.500)]; k.p('M8.500 26.300 10.500 21.500h11l2 4.800z',GY,ED,.8)
@I('cast','blue')
def _(k):
    k.p('M4.500 5h23A2.200 2.200 0 0 1 29.500 7.200v16.600a2.200 2.200 0 0 1-2.200 2.200H18C18 17 12 12 2.500 12V7.200A2.200 2.200 0 0 1 4.500 5z',BL,B); k.h('M5 6.300h22')
    k.l('M3 16a10.500 10.500 0 0 1 10.500 10.500M3 21a5.500 5.500 0 0 1 5.500 5.500','#ee6c00',2.4); k.C(4,26,1.800,'o',.8)
def coll(k,n):
    k.R(9,3.500,14,3,1,'o',.9,False); k.R(6,8,20,3,1,'g',.9,False); k.R(2.5,12.5,27,16,2.2,'b')
    if n.endswith('play'): tri(k,16,20.500,5,W)
many('collection collection-play','blue',coll)
@I('disc','blue')
def _(k): k.c(16,16,13.3,('#f4f8fb','#a9bccb'),EK,1.1); k.p('M16 16 5.500 8.500A12.500 12.500 0 0 1 12 4z','#8fcbf2',None,1,'opacity=".8"'); k.p('M16 16 26.500 23.500A12.500 12.500 0 0 1 20 28z','#cf9bf0',None,1,'opacity=".7"'); k.C(16,16,4.800,'b',.9); k.c(16,16,1.700,'#fff',B,.8)
@I('vinyl','red')
def _(k): k.c(16,16,13.3,DK,ED,1.1); k.o+='<g fill="none" stroke="#8a9cab" stroke-width=".8"><circle cx="16" cy="16" r="10.800"/><circle cx="16" cy="16" r="8.300"/></g>'; k.C(16,16,5.600,'r',.9); k.c(16,16,1.500,'#fff',ER,.7); k.h('M6.500 11a10.800 10.800 0 0 1 6-5.300',1.4,.6)
@I('film','blue')
def _(k):
    k.R(3,4,26,24,2,'d'); k.R(9,5.500,14,9.600,.6,'b',.7,False); k.R(9,17,14,9.600,.6,'y',.7,False)
    for y in(6.200,11.800,17.400,23): [k.r(x,y,2.800,2.800,.6,'#fff') for x in(4.700,24.500)]
def mic(k,n):
    k.l('M7 14.500a9 9 0 0 0 18 0M16 23.500V28M11 28.500h10',EK,3.2); k.l('M7 14.500a9 9 0 0 0 18 0M16 23.500V28M11 28.500h10','#c3d0da',1.5); k.R(11,2.500,10,17,5,'b'); k.l('M11.500 10.500h4M11.500 14h4',B,1.2)
    if 'mute' in n: cut(k)
many('mic mic-mute',lambda n:'red' if 'mute' in n else 'blue',mic)
def note(k,n):
    if n=='music-note': k.l('M19 23V5',B,4.4); k.l('M19 23V5','#6fa8d2',2.2); k.p('M17.200 3.500 27 6.500v6L17.200 9.500z',BL,B); k.p('M12.500 18.500c3.500-1.200 7.300.2 7.800 3s-2.300 6-5.800 7-7-.3-7.500-3 2-5.800 5.500-7z',BL,B)
    elif 'beamed' in n:
        k.l('M12 23V8M26 20V6',B,4); k.l('M12 23V8M26 20V6','#6fa8d2',2); k.p('M10.200 6.500 27.800 3v6L10.200 12.500z',BL,B)
        for x,y in((7.500,24),(21.500,21)): k.p(f'M{x-1} {y-4}c3-1 6.300 0 6.700 2.300s-2 5-5 5.800-6-.2-6.300-2.500 1.700-4.800 4.600-5.600z',BL,B)
    else:
        k.l('M3.500 7h12M3.500 13.500h12M3.500 20h7','#4a7fa9',2.800); k.l('M23 23V6',EO,4.2); k.l('M23 23V6','#ffa83a',2.2); k.p('M21.200 3.500 29.500 6v5.500L21.200 9z',OR,EO); k.p('M17.500 19c3-1 6.300 0 6.700 2.500s-2 5.400-5 6.200-6-.2-6.300-2.600 1.700-5.200 4.600-6.100z',OR,EO)
many('music-note music-note-beamed music-note-list',lambda n:'orange' if 'list' in n else 'blue',note)
@I('pip','blue')
def _(k): k.R(2.5,5,27,22,2.4,'w'); k.R(15,15,12,9.500,1.2,'b')
@I('repeat','green')
def _(k): arw(k,[('M5 15v-2.500a4.500 4.500 0 0 1 4.500-4.500H22',24.5,8,90)],'g',3.6,5); arw(k,[('M27 17v2.500a4.500 4.500 0 0 1-4.500 4.500H10',7.5,24,270)],'b',3.6,5)
@I('repeat-1','green')
def _(k): D['repeat'](k); k.c(16,16,5.600,'#fff'); T(k,'1',15.6,16,8.5,'o',2.6)
@I('soundwave','blue')
def _(k):
    for x,h,p in((4,3,'b'),(8.800,7,'b'),(13.600,12,'g'),(18.400,8.500,'g'),(23.200,11,'o'),(28,4,'o')): k.E(f'M{x} {16-h}V{16+h}',p,2.2,1.3)
def vol(k,n):
    x=3 if n!='volume-off' else 7; k.g(f'translate({x} 0)'); k.p('M1.500 11.500h5L14.500 5a1 1 0 0 1 1.600.8v20.400a1 1 0 0 1-1.600.8L6.500 20.500h-5a1 1 0 0 1-1-1v-7a1 1 0 0 1 1-1z',BL,B); k.h('M2 12.800h5.200L14.500 7',.9,.7); k.x()
    if n!='volume-off' and 'mute' not in n: k.E('M23 11.500a6.500 6.500 0 0 1 0 9','o',2.4,1.4)
    if n=='volume-up': k.E('M26.300 7.500a12 12 0 0 1 0 17','o',2.4,1.4)
    if 'mute' in n: k.E('M22.500 12.500l7 7M29.500 12.500l-7 7','r',2.6)
many('volume-down volume-mute volume-off volume-up',lambda n:'red' if 'mute' in n else 'blue',vol)
def dice(k,n):
    v=int(n[-1]); shape(k,'square','r'); pos=dict(a=(9.5,9.5),i=(22.5,22.5),g=(22.5,9.5),x=(9.5,22.5),c=(16,16),d=(9.5,16),f=(22.5,16))
    for q in {1:'c',2:'ai',3:'aci',4:'aigx',5:'aigxc',6:'aigxdf'}[v]: k.c(*pos[q],2.700,'#fff',ER,.6)
many([f'dice-{i}' for i in range(1,7)],'red',dice)
many('suit-heart suit-diamond suit-club suit-spade',lambda n:'red' if n[5] in 'hd' else 'blue',lambda k,n: shape(k,'heart','r') if 'heart' in n else k.bs(n+'-fill','r' if 'diam' in n else 'd'))
@I('dpad','blue')
def _(k): k.P('M12 3.500h8a1.500 1.500 0 0 1 1.500 1.500v5.500H27a1.500 1.500 0 0 1 1.500 1.500v8a1.500 1.500 0 0 1-1.500 1.500h-5.500V27a1.500 1.500 0 0 1-1.500 1.500h-8a1.500 1.500 0 0 1-1.500-1.500v-5.500H5A1.500 1.500 0 0 1 3.500 20v-8A1.500 1.500 0 0 1 5 10.500h5.500V5A1.500 1.500 0 0 1 12 3.500z','d',1,'M12.300 4.800h7.400'); [k.p(tx('M0 -.8 1 .6H-1Z',16+x*8.500,16+y*8.500,2.4,a),'#fff') for x,y,a in((0,-1,0),(1,0,90),(0,1,180),(-1,0,270))]; k.C(16,16,2.600,'o',.7)
@I('joystick','red')
def _(k): k.p('M3 23.500 16 18l13 5.500V27l-13 3L3 27z',DK,ED); k.p('M3 23.500 16 18l13 5.500-13 4z',('#7d92a4','#465868'),ED,.8); k.l('M16 22.500V11',EK,4); k.l('M16 22.500V11','#e3ebf1',2.2); k.C(16,8,5.800,'r'); k.C(23.500,23.200,1.700,'o',.7)
