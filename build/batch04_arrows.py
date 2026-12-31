"""Batch 4: arrows, chevrons and carets."""
from kit import *
DIR='up down left right up-left up-right down-left down-right'.split()
V={'up':(0,-1),'down':(0,1),'left':(-1,0),'right':(1,0)}
def vec(d): x=sum(V[q][0] for q in d.split('-')); y=sum(V[q][1] for q in d.split('-')); return x,y
def ln(x1,y1,x2,y2): return f'M{x1:g} {y1:g}L{x2:g} {y2:g}'
for d in DIR:
    if '-' in d: many([f'arrow-{d}'],'blue',lambda k,n,d=d: blk(k,ROT[d],'b',.98))
    else: many([f'arrow-{d}-short'],'blue',lambda k,n,d=d: blk(k,ROT[d],'b',.72))
    for s in('circle','square'):
        def f(k,n,d=d,s=s):
            shape(k,s,'b'); a=ROT[d]; k.l(tx('M0 1V-.85M-.8 -.1L0 -.95L.8 -.1',16,16,8,a),'#fff',3.4)
        many([f'arrow-{d}-{s}'],'blue',f)
def one(k,n):
    d=n.split('-')[-1]; x,y=V[d]; a=ROT[d]
    if n.startswith('arrow-bar'):
        k.g(f'rotate({a} 16 16)')
        if d in('up','down'): k.R(4,3,24,4,1.4,'o') if d=='up' else k.R(4,3,24,4,1.4,'o'); k.p('M16 9.500 25.500 19.500h-6V29h-7V19.500h-6z',BL,B)
        else: k.R(4,25,24,4,1.4,'o'); k.p('M16 2.500 25.500 12.500h-6V23h-7V12.500h-6z',BL,B)
        k.x()
many('arrow-bar-up arrow-bar-down arrow-bar-left arrow-bar-right','blue',one)
L90={'arrow-90deg-up':[('M27 26H13a2 2 0 0 1-2-2V10',11,7,0)],'arrow-90deg-down':[('M27 6H13a2 2 0 0 0-2 2V22',11,25,180)],
 'arrow-90deg-left':[('M26 27V13a2 2 0 0 0-2-2H10',7,11,270)],'arrow-90deg-right':[('M6 27V13a2 2 0 0 1 2-2H22',25,11,90)],
 'arrow-return-left':[('M26 4V18a3 3 0 0 1-3 3H10',7,21,270)],'arrow-return-right':[('M6 4V18a3 3 0 0 0 3 3H22',25,21,90)]}
many(L90,'blue',lambda k,n: arw(k,L90[n],'b',4.4,6.6))
@I('arrow-down-up','blue')
def _(k): arw(k,[('M9.500 5V23',9.5,25,180)],'b',4,5.6); arw(k,[('M22.500 27V9',22.5,7,0)],'g',4,5.6)
@I('arrow-left-right','blue')
def _(k): arw(k,[('M5 9.500H23',25,9.5,90)],'g',4,5.6); arw(k,[('M27 22.500H9',7,22.5,270)],'b',4,5.6)
@I('arrow-repeat','green')
def _(k): arw(k,[('M4.500 15A11.600 11.600 0 0 1 24 8.500',25.6,9.6,130)],'g',3.8,5.4); arw(k,[('M27.500 17A11.600 11.600 0 0 1 8 23.500',6.4,22.4,310)],'b',3.8,5.4)
@I('arrow-through-heart','red')
def _(k):
    shape(k,'heart','r'); k.l('M2.500 29.500 11 21M20.500 11.500 28 4',B,4); k.l('M2.500 29.500 11 21M20.500 11.500 28 4','#b9d8ec',2.2); k.p('M30.500 1.500 29 9.500 22.500 3z',BL,B); k.l('M2 25.500v4.500h4.500',B,2)
@I('arrows','blue')
def _(k): arw(k,[('M16 16H8',5.5,16,270),('M16 16H24',26.5,16,90)],'b',4.6,6.6)
@I('arrows-vertical','blue')
def _(k): arw(k,[('M16 16V8',16,5.5,0),('M16 16V24',16,26.5,180)],'b',4.6,6.6)
@I('arrows-angle-expand','green')
def _(k): arw(k,[('M18.500 13.500 24 8',25.2,6.8,45),('M13.500 18.500 8 24',6.8,25.2,225)],'g',4,6.2)
@I('arrows-angle-contract','orange')
def _(k): arw(k,[('M28 4 21 11',19.6,12.4,225),('M4 28 11 21',12.4,19.6,45)],'o',4,6)
def ec(k,n):
    v='vertical' in n; p='g' if 'expand' in n else 'o'
    if v: k.g('rotate(90 16 16)')
    k.R(3,14.300,26,3.400,1.5,'b')
    if p=='g': arw(k,[('M16 11V7',16,4.8,0),('M16 21V25',16,27.2,180)],p,3.4,4.8)
    else: arw(k,[('M16 3V7',16,9.2,180),('M16 29V25',16,22.8,0)],p,3.4,4.8)
    if v: k.x()
many('arrows-collapse arrows-collapse-vertical arrows-expand arrows-expand-vertical',lambda n:'green' if 'expand' in n else 'orange',ec)
def boxarrow(k,n):
    q=n[10:]; inn=q.startswith('in-'); d=q[3:] if inn else q; x,y=vec(d); a=ROT[d]
    k.R(5,5,22,22,2.6,'w'); k.p('M6 8.500V7.600A1.600 1.600 0 0 1 7.600 6h16.800A1.600 1.600 0 0 1 26 7.600v.9z','#a9cbe4')
    r=.72 if x and y else 1; s=(-13,2.5) if inn else (0,12.5)
    if inn: x0,y0,x1,y1=16-x*r*14,16-y*r*14,16+x*r*2,16+y*r*2
    else: x0,y0,x1,y1=16-x*r*1.5,16-y*r*1.5,16+x*r*10.5,16+y*r*10.5
    g=k.o; k.l(ln(x0,y0,x1,y1),'#ffffff',9); arw(k,[(ln(x0,y0,x1,y1),x1+x*r*1,y1+y*r*1,a)],'g' if inn else 'o',4,5.8)
many([f'box-arrow-{i}{d}' for i in('','in-') for d in DIR],lambda n:'green' if '-in-' in n else 'orange',boxarrow)
CA={'up':0,'right':90,'down':180,'left':270}
def caret(k,n):
    sq=n.endswith('square'); d=n.split('-')[1]; T0='M0 -.62 .95 .5H-.95Z'
    if sq: shape(k,'square','b'); k.l(tx(T0,16,16,8,CA[d]),'#fff',2); k.p(tx(T0,16,16,8,CA[d]),'#fff')
    else: q=tx('M0 -.7 1 .55H-1Z',16,16,11,CA[d]); k.l(q,B,4.4); k.l(q,k.u(BL),2.4); k.p(q,k.u(BL))
many([f'caret-{d}{s}' for d in CA for s in('','-square')],'blue',caret)
CH='M-1 .5L0 -.5L1 .5'
def chev(k,n):
    q=n.split('-')[1:]; p='b'; w=5
    if q==['contract']: k.E(tx(CH,16,8,7,180),'o',4.2); k.E(tx(CH,16,24,7),'o',4.2)
    elif q==['expand']: k.E(tx(CH,16,8.500,7),'g',4.2); k.E(tx(CH,16,23.500,7,180),'g',4.2)
    elif q[0]=='bar' and q[1]=='contract': k.E('M4 16H28','b',3); k.E(tx(CH,16,6.500,6,180),'o',3.6); k.E(tx(CH,16,25.500,6),'o',3.6)
    elif q[0]=='bar' and q[1]=='expand': k.E('M4 16H28','b',3); k.E(tx(CH,16,7,6),'g',3.6); k.E(tx(CH,16,25,6,180),'g',3.6)
    else:
        a=CA[q[-1]]; k.g(f'rotate({a} 16 16)') if 0 else None
        if len(q)==1: k.E(tx(CH,16,16,11,a),p,w)
        elif q[0]=='compact': k.E(tx('M-1 .22L0 -.22L1 .22',16,16,11.5,a),p,4.6)
        else:
            x,y=V[q[-1]]
            if q[0]=='double':
                for t,c in((5,'b'),(-5,'b')): k.E(tx(CH,16+x*t,16+y*t,9,a),c,4)
            else:
                k.E(tx(CH,16-x*3,16-y*3,9.5,a),'b',4.4); k.E(ln(16+x*11-y*9,16+y*11-x*9,16+x*11+y*9,16+y*11+x*9),'o',3.4)
many('chevron-bar-contract chevron-bar-expand chevron-contract chevron-expand '+' '.join(f'chevron-{s}{d}' for s in('','bar-','compact-','double-') for d in CA),lambda n:'orange' if 'contract' in n else 'green' if 'expand' in n else 'blue',chev)
@I('recycle','green')
def _(k): k.g('translate(16 16.500) scale(1.030) translate(-16 -16)'); k.bs('recycle','g',sw=.9); k.bs('recycle','g',sw=.35,hi=False); k.x()
@I('shuffle','orange')
def _(k): arw(k,[('M3 9.500H7C13 9.500 17 22.500 23 22.500',26,22.5,90)],'b',3.6,5.2); arw(k,[('M3 22.500H7C13 22.500 17 9.500 23 9.500',26,9.5,90)],'o',3.6,5.2)
