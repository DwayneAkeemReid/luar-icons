"""Batch 12: people, faces, hearts and security."""
from kit import *
W='#fff'
HAIR=('#8a5a34','#5e3a1c')
def man(k,z=1,x=0,y=0,p='b'):
    k.g(f'translate({16+x} {16+y}) scale({z}) translate(-16 -16)'); k.p('M3.500 28.500c0-6.500 5-10 12.500-10s12.500 3.500 12.500 10z',*P[p]); k.p('M12.800 18.500 16 22.500l3.200-4z','#fff',P[p][1],.7); k.c(16,10.800,7,SK,ESK); k.p('M8.700 10.500C8.500 5.500 11.500 2.800 16 2.800s7.500 2.700 7.300 7.700c-1.500-.3-2.600-1.400-3.200-3-2.600 2-7 2.700-11.400 3z',HAIR,'#47290f',.8); k.x()
KN='add check dash down exclamation gear heart lock plus slash up x'.split()
def pb(k,n):
    q=n.split('-')[-1]; man(k,1,-2 if q!='slash' else 0); bd(k,q)
many([f'person-{q}' for q in KN]+[f'person-fill-{q}' for q in 'add check dash down exclamation gear lock slash up x'.split()],lambda n:'red' if n.endswith('heart') else 'blue',pb)
@I('people','blue')
def _(k): man(k,.72,-7.500,-1,'g'); man(k,.72,7.500,-1,'o'); man(k,.86,0,2)
@I('person-hearts','red')
def _(k): man(k,.86,-4,2); S(k,'heart',25,8,4.800,'r'); S(k,'heart',27,17.500,3,'r')
def incl(k,sh,p='w'):
    d=SHAPE[sh]; k.p(d,*P[p],1.100); c=k.clip(d); k.o+=f'<g clip-path="url(#{c})">'; man(k,.98,0,3.500); k.x(); k.p(d,'none',P[p][1],1.200)
many('person-circle person-square','blue',lambda k,n: incl(k,n[7:]))
@I('person-badge','blue')
def _(k): k.R(5,3,22,26.500,2.200,'w'); k.R(12,1.500,8,4,1.200,'o',.9,False); man(k,.62,0,2.500); 
@I('person-bounding-box','blue')
def _(k): man(k,.7,0,.5); [k.g(f'rotate({a} 16 16)') or k.E('M3 9V4.500A1.500 1.500 0 0 1 4.500 3H9','o',2.400,1.300) or k.x() for a in(0,90,180,270)]
@I('person-lines-fill','blue')
def _(k): man(k,.8,-6,1); k.l('M23 9h6.500M24 14h5.500M25.500 19h4M26 24h3.500','#ee7a00',2.200)
@I('person-rolodex','blue')
def _(k): k.R(2.500,4.500,27,23,2,'y'); k.r(5.500,7.500,21,17,.8,*P['w'],.8); man(k,.6,0,1.500); k.l('M9 2.500v4.500M23 2.500v4.500',EK,2.600)
@I('person-vcard','blue')
def _(k): k.R(2,5,28,22,2.400,'w'); man(k,.52,-6.500,0); k.l('M18.500 11h8M18.500 15.500h8M18.500 20h5','#5b8fb8',2)
def pv(k,n):
    if n=='person-video': k.R(2,4.500,28,22,2.400,'d'); k.r(4.500,7,23,17,.8,('#cfe8f8','#8fcbf2')); c=k.clip('M4.500 7h23v17h-23z'); k.o+=f'<g clip-path="url(#{c})">'; man(k,.72,0,3); k.x()
    elif n=='person-video2': k.R(2,4,28,20,2,'d'); k.r(4,6,24,16,.8,('#cfe8f8','#8fcbf2')); man(k,.62,0,.8); k.l('M10 28h12',EK,2.600)
    elif n=='person-video3': k.R(8,3,22,16.500,2,'d'); k.r(10,5,18,12.500,.8,('#cfe8f8','#8fcbf2')); man(k,.72,-6.500,5.500)
    else: k.R(9,3,21,16,1.600,'d'); k.r(11,5,17,12,.6,('#cfe8f8','#8fcbf2')); k.l('M18 9h7M18 13h5',B,1.500); man(k,.68,-6.500,3.500,'g'); k.R(2,25.500,28,3.600,1,'t')
many('person-video person-video2 person-video3 person-workspace','blue',pv)
def fig(k,n):
    q=n[7:]
    if q in('standing','arms-up','raised-hand'):
        ar={'standing':'M11 13.500 9.500 20.500M21 13.500 22.500 20.500','arms-up':'M11.500 14 6.500 6M20.500 14 25.500 6','raised-hand':'M11.500 13.500 10 20.500M20.500 14 25 5.500'}[q]
        k.l('M13.500 20V28.500M18.500 20V28.500',ED,5.200); k.l('M13.500 20V28.500M18.500 20V28.500','#5b6f80',3.400); k.l(ar,B,4.800); k.l(ar,'#6fa8d2',3); k.R(10.500,11.500,11,11,3,'b'); k.c(16,6.300,4.300,SK,ESK); k.p('M11.600 6C11.500 3 13.300 1.600 16 1.600s4.500 1.400 4.400 4.400c-1-.2-1.600-.9-2-1.700-1.600 1.100-4.100 1.500-6.800 1.700z',HAIR,'#47290f',.7)
        if q!='standing': [k.c(x,y,1.900,SK,ESK,.8) for x,y in([(6.300,5.500),(25.700,5.500)] if q=='arms-up' else [(25.200,5)])]
    elif q=='standing-dress':
        k.l('M13.800 23V28.800M18.200 23V28.800',ESK,3.800); k.l('M13.800 23V28.800M18.200 23V28.800',SK[1],2.200); k.l('M11.800 13.500 9 20.500M20.200 13.500 23 20.500',ER,4.200); k.l('M11.800 13.500 9 20.500M20.200 13.500 23 20.500','#ff7a50',2.500); k.P('M12.500 11h7l1 5 3 8.500h-15l3-8.500z','r'); k.p('M11 9.500C10.500 4 12.500 1.500 16 1.500S21.500 4 21 9.500z',HAIR,'#47290f',.7); k.c(16,6.500,3.900,SK,ESK); k.p('M12.200 5.500C13 3.200 14 2.500 16 2.500s3 .7 3.800 3c-2.600.3-5.200.3-7.600 0z',HAIR)
    elif q=='walking':
        d='M15.500 19 11.500 28.500M16.500 19 20 23.500 21.500 28.800'; k.l(d,ED,5); k.l(d,'#5b6f80',3.200); a='M15 12.500 9.500 15 8.500 19.500M18 12.500 20.500 16.500 24.500 18'; k.l(a,B,4.200); k.l(a,'#6fa8d2',2.500); k.E('M16.700 13 15.500 19','b',5); k.c(18,5.800,4,SK,ESK); k.p('M14 5.500C14 3 15.500 1.500 18 1.500s4 1.300 4 3.500c-3 0-5.300.3-8 .5z',HAIR,'#47290f',.7)
    else:
        k.c(14.500,21,8,'none',ED,4); k.c(14.500,21,8,'none','#9db0bf',2); k.l('M12.500 11V18.500H20L23.500 26.500H27',B,5); k.l('M12.500 11V18.500H20L23.500 26.500H27','#6fa8d2',3.200); k.l('M13 13.500h6',B,3.600); k.l('M13 13.500h6','#6fa8d2',2); k.c(12.500,5.500,3.900,SK,ESK); k.p('M8.600 5.300C8.600 2.800 10 1.300 12.500 1.300s3.900 1.300 3.900 3.300c-2.500.2-5 .4-7.800.7z',HAIR,'#47290f',.7)
many('person-standing person-arms-up person-raised-hand person-standing-dress person-walking person-wheelchair',lambda n:'red' if 'dress' in n else 'blue',fig)
def gen(k,n):
    q=n[7:]; f='M16 17V29M11 24.500H21'
    if q=='female': k.E('M16 18V29M11 24.500H21','r',2.800); k.o+=''; ring(k,16,10.500,7,'r')
    elif q=='male': arw(k,[('M17.500 14.500 24.500 7.500',26,6,45)],'b',2.800,4.500); ring(k,12.500,19.500,7.500,'b')
    elif q=='neuter': k.E('M16 18V29','p',2.800); ring(k,16,10.500,7,'p')
    elif q=='ambiguous': k.E('M13.500 21V29.500M9 25.500H18','r',2.500); arw(k,[('M18 10 24 5',25.500,3.900,50)],'b',2.500,3.900); ring(k,13.500,14,6.200,'p')
    else: k.E('M16 20V29.500M11.500 26H20.500','p',2.300); arw(k,[('M20 11 25.500 5.500',26.500,4.500,45)],'b',2.300,3.600); arw(k,[('M12 11 6.500 5.500',5.500,4.500,315)],'r',2.300,3.600); ring(k,16,15,5.600,'p')
def ring(k,x,y,r,p): k.c(x,y,r,W,P[p][1],4.600); k.c(x,y,r,'none',k.u(P[p][0]),2.800)
many('gender-ambiguous gender-female gender-male gender-neuter gender-trans',lambda n:'red' if n.endswith('female') else 'blue',gen)
def hand(k,n): k.bs(n+'-fill','s',sw=.6)
many('hand-index hand-index-thumb hand-thumbs-down hand-thumbs-up','yellow',hand)
@I('peace','green')
def _(k): d='M16 3V29M16 16 7.400 24.600M16 16 24.600 24.600'; k.c(16,16,12.200,W); k.l(d,EG,4.600); k.c(16,16,12.200,'none',EG,4.600); k.l(d,k.u(GN),2.800); k.c(16,16,12.200,'none',k.u(GN),2.800)
# faces
def face(k,p='y',e=EY): k.c(16,16,13.300,YE if p=='y' else P[p][0],e,1.200); k.h('M6.300 11.500A11.300 11.300 0 0 1 25.700 11.500',1.200,.7)
DB='#5b3a06'
def emo(k,n):
    q=n[6:]; ud='upside' in q
    if q=='angry': k.c(16,16,13.300,('#ffb27a','#ee5a22'),ER,1.200); k.h('M6.300 11.500A11.300 11.300 0 0 1 25.700 11.500',1.200,.6)
    else: face(k)
    def eyes(y=13,rx=1.700,ry=2.200): 
        for x in(11.200,20.800): k.o+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{DB}"/>'
    if ud: k.g('rotate(180 16 16)')
    M=lambda d,w=2: k.l(d,DB,w)
    OPEN='M8.500 18h15a7.500 7.500 0 0 1-15 0z'
    if q in('smile','smile-upside-down'): eyes(); M('M9.500 19a7.500 7.500 0 0 0 13 0')
    elif q=='angry': eyes(14.500); M('M8 9.500l5 2.200M24 9.500l-5 2.200'); M('M10.500 23.500a6.500 6.500 0 0 1 11 0')
    elif q=='astonished': eyes(13.500); M('M9 8.800q2-1.500 4 0M19 8.800q2-1.500 4 0',1.500); k.p('M10.500 19h11a5.500 5.500 0 0 1-11 0z',DB); k.p('M12 19h8v1.500h-8z',W)
    elif q=='dizzy': M('M9 11l4 4M13 11l-4 4M19 11l4 4M23 11l-4 4',1.900); k.c(16,21.700,3.200,DB)
    elif q=='expressionless': M('M8.500 13h5M18.500 13h5M10.500 21h11')
    elif q=='frown': eyes(); M('M10 23.500a7 7 0 0 1 12 0')
    elif q=='grimace': eyes(12); k.r(8.500,17.500,15,7,3,W,DB,1.500); M('M8.500 21h15M12.300 17.500v7M16 17.500v7M19.700 17.500v7',1.100)
    elif q=='grin': eyes(12); k.p('M7.500 17h17a8.500 8.500 0 0 1-17 0z',W,DB,1.500); M('M8.500 20.500h15M12 17v7.500M16 17v8.500M20 17v7.500',1)
    elif q=='heart-eyes': S(k,'heart',10.800,12.500,4,'r'); S(k,'heart',21.200,12.500,4,'r'); k.p('M9.500 19h13a6.500 6.500 0 0 1-13 0z',DB)
    elif q=='kiss': eyes(12); M('M15 17.500c3.500 0 3.500 3 .5 3.200 3.500.2 3.500 3.300 0 3.300',1.700); S(k,'heart',23.500,22.500,4,'r')
    elif q=='laughing': M('M8.500 10.500l4 2.500-4 2M23.500 10.500l-4 2.500 4 2',1.800); k.p(OPEN,DB); k.p('M11 23.300a7 7 0 0 1 10 0 7.500 7.500 0 0 1-10 0z','#ff6a4a'); k.p('M10 18.300h12v1.500H10z',W)
    elif q=='neutral': eyes(); M('M10.500 21h11')
    elif q=='sunglasses': k.p('M5 10h22v2l-1 .5c-.3 3.500-1.800 5-4.500 5s-4-1.500-4.500-4.500h-2c-.5 3-1.800 4.500-4.500 4.500s-4.200-1.500-4.500-5L5 12z',DK,ED,.8); M('M10 21a7 7 0 0 0 12 0')
    elif q=='surprise': eyes(12); k.o+=f'<ellipse cx="16" cy="21.500" rx="3.200" ry="4" fill="{DB}"/>'
    elif q=='tear': eyes(12.500); M('M10.500 23a6.500 6.500 0 0 1 11 0'); k.p(tx('M0 -3C1 -1.200 2 0 2 1.200A2 2 0 0 1 -2 1.200C-2 0 -1 -1.200 0 -3Z',23,20,1.400),BL,B,.8)
    elif q=='wink':
        k.o+=f'<ellipse cx="11.200" cy="13" rx="1.700" ry="2.200" fill="{DB}"/>'; M('M18.500 13.500q2.300-2 4.600 0'); M('M9.500 19a7.500 7.500 0 0 0 13 0')
    if ud: k.x()
many(['emoji-'+q for q in 'angry astonished dizzy expressionless frown grimace grin heart-eyes kiss laughing neutral smile smile-upside-down sunglasses surprise tear wink'.split()],lambda n:'red' if 'angry' in n else 'yellow',emo)
@I('heart-arrow','red')
def _(k): shape(k,'heart','r'); k.l('M1.500 16H12M22 16H27',B,4); k.l('M1.500 16H12M22 16H27','#b9d8ec',2.200); k.p('M31 16 24.500 11.500v9z',BL,B)
@I('heartbreak','red')
def _(k): shape(k,'heart','r'); k.p('M16 8.200 12.500 14l5.500 3-4 5 2 6.500L18.500 22l3.500-5.500-5.500-3z',W,ER,.9)
@I('hearts','red')
def _(k): S(k,'heart',12,19,10,'r'); S(k,'heart',24,8.500,5.500,'r'); S(k,'heart',26.500,22,3.600,'r')
@I('heart-pulse','red')
def _(k): shape(k,'heart','r'); k.l('M2 16H10L13 10.500 17.500 21 20.500 16H30',ER,4.200); k.l('M2 16H10L13 10.500 17.500 21 20.500 16H30',W,2.300)
def val(k,n):
    if n=='valentine2': k.R(4,3,24,26,2,'r'); k.r(6.500,5.500,19,21,1,('#fff3f0','#ffd3c8'),ER,.7); S(k,'heart',16,16,7.500,'r')
    else: k.R(2.500,6,27,20,2,'r'); k.r(5,8.500,22,15,1,('#fff3f0','#ffd3c8'),ER,.7); S(k,'heart',16,16,6,'r')
many('valentine valentine2','red',val)
# security
@I('fingerprint','blue')
def _(k): k.bs('fingerprint','b',sw=.55,hi=False)
@I('incognito','blue')
def _(k): k.P('M9.500 4.500C10 2.800 11.500 2.500 13 3l3 .9L19 3c1.500-.5 3-.2 3.500 1.500l2.500 9H7z','d',1); k.r(8,10.500,16,3,.4,'#ee4a22'); k.R(1.500,13,29,3.600,1.800,'d'); k.l('M13.500 22.500q2.500-1.500 5 0',ED,2); [k.C(x,23.500,4.700,'b') for x in(8.700,23.300)]
SH='M16 2.500c3.500 2.300 7.300 3.500 11.500 3.900.4 10.600-2.300 18.600-11.500 23.100C6.800 25 4.100 17 4.500 6.400 8.700 6 12.500 4.800 16 2.500z'
def shd(k,n):
    q=n.replace('shield-fill-','').replace('shield-',''); p={'check':'g','plus':'g','exclamation':'o','minus':'o','x':'r','lock':'b'}.get(q,'b')
    k.p(SH,*P[p],1.100); k.o+=f'<path d="{tx(tx(SH,-16,-16,1),16,16,.9)}" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="1"/>'
    if q=='shaded': k.p(SH,WH); c=k.clip('M0 0H16V32H0z'); k.o+=f'<g clip-path="url(#{c})">'; k.p(SH,BL); k.x(); k.p(SH,'none',B,1.300)
    elif q in('check','plus','exclamation','minus','x'): S(k,{'minus':'dash'}.get(q,q),16,15.500,6.200,W,3.600)
    elif q=='lock': minilock(k,16,14.500,1.300)
    elif q=='slash': cut(k)
many('shield shield-check shield-exclamation shield-fill-check shield-fill-exclamation shield-fill-minus shield-fill-plus shield-fill-x shield-lock shield-minus shield-plus shield-shaded shield-slash shield-x',lambda n:{'check':'green','plus':'green','exclamation':'orange','minus':'orange','x':'red','slash':'red'}.get(n.split('-')[-1],'blue'),shd)
@I('unlock2','yellow')
def _(k): D['unlock'](k)
