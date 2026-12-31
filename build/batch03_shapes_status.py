"""Batch 3: shapes, numbers in shapes, alerts and status."""
from kit import *
def num(k,n):
    t,s=n.split('-'); p='b' if t.isdigit() or t=='p' else 'o' if t=='h' else 'k'
    if p=='k': shape(k,s,'w'); T(k,t.upper(),16,16,10 if len(t)>1 else 12.5,B,2.6 if len(t)>1 else 3)
    else: shape(k,s,p); T(k,t.upper(),16,16,13.5,'#fff',3.3)
many([f'{t}-{s}' for t in '0123456789' for s in('circle','square')],'blue',num)
many('c-circle c-square cc-circle cc-square r-circle r-square p-circle p-square','blue',num)
many('h-circle h-square','orange',num)
SC=dict(circle='b',square='b',diamond='o',triangle='o',hexagon='g',heptagon='p',octagon='r',pentagon='g',star='o',heart='r')
many('circle square diamond triangle hexagon heptagon octagon pentagon',lambda n:NAME[SC[n]],lambda k,n:shape(k,n,SC[n]))
many('circle-half square-half diamond-half triangle-half hexagon-half heptagon-half octagon-half pentagon-half star-half heart-half',lambda n:NAME[SC[n[:-5]]],lambda k,n:half(k,n[:-5],SC[n[:-5]]))
@I('gem','blue')
def _(k):
    k.P('M8.500 4.500h15L30 12 16 28.500 2 12z','b'); k.p('M8.500 4.500 11 12H2z','#c7e2f5'); k.p('M23.500 4.500 21 12h9z','#7db4dc'); k.p('M11 12h10L16 28z','#a9d2ee'); k.p('M11 12 16 4.500 21 12z','#eaf5fc')
    k.l('M2 12h28M11 12l5 16.300L21 12M8.500 4.500 11 12l5-7.500L21 12l2.500-7.500',B,.8); k.p('M8.500 4.500h15L30 12 16 28.500 2 12z','none',B,1.2)
AC=dict(check='g',dash='r',exclamation='o',info='b',plus='g',question='b',slash='r',x='r')
def al(k,n):
    kd,*r=n.split('-'); p=AC[kd]; r='-'.join(r)
    if r in('','lg'):
        s=11.5 if r else 7.5; w=5.4 if r else 4.2
        if kd in('dash',): k.E(gl(kd,16,16,s),p,w)
        else: k.E(gl(kd,16,16 if kd!='check' else 16.5,s),p,w,2)
    elif 'dotted' in r:
        q=r.split('-')[0]; d=SHAPE[q]; k.p(d,WH); k.o+=f'<path d="{d}" fill="none" stroke="{P[p][1]}" stroke-width="2.600" stroke-dasharray="{"3.480 3.480" if q=="circle" else "4 3.900"}"/>'; k.E(gl(kd,16,16,6),p,3.2)
    else: shape(k,r,p); S(k,kd,16,16 if r!='diamond' else 16,7 if r!='diamond' else 6.2,'#fff',3.5)
many([n for n in '''check check-lg check-square dash dash-circle dash-circle-dotted dash-square dash-square-dotted exclamation exclamation-circle exclamation-diamond exclamation-lg exclamation-octagon exclamation-square info info-lg info-square plus plus-circle plus-circle-dotted plus-square plus-square-dotted question question-diamond question-lg question-octagon question-square slash slash-circle slash-lg slash-square x x-diamond x-octagon x-square'''.split()],lambda n:NAME[AC[n.split('-')[0]]],al)
