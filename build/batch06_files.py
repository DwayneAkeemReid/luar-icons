"""Batch 6: files, file types, folders, journals and bookmarks."""
from kit import *
def page(k):      # a page without the folded corner
    k.r(5.5,2.5,21,27,2,WH,B); k.h('M6.900 4.500v23',.8,1)
def fac(k,q,e):   # what is on the page
    if q in('arrow-down','arrow-up'): blk(k,180 if 'down' in q else 0,'g' if 'down' in q else 'o',.52,0,3.5)
    elif q=='bar-graph': [k.R(x,y,3.6,25-y,.6,p,.8,False) for x,y,p in((9,18.500,'b'),(14.200,15,'o'),(19.400,12,'g'))]
    elif q=='binary': T(k,'10',16,15,5.500,'#3f7fb5',1.7); T(k,'01',16,23.500,5.500,'#ee6c00',1.7)
    elif q=='break': k.r(3,15.500,26,4,0,'#fff'); k.o+='<path d="M2.500 17.500h27" fill="none" stroke="#ee6c00" stroke-width="2.400" stroke-dasharray="4 2.750"/>'
    elif q=='check': S(k,'check',16,18.500,6,'g',3)
    elif q=='x': S(k,'x',16,18.500,5.600,'r',3)
    elif q=='plus': S(k,'plus',16,18.500,5.200,'g',3)
    elif q=='minus': S(k,'dash',16,18.500,5.200,'r',3)
    elif q=='code': k.l('M12.600 14.500 8.800 18.500l3.800 4','#3f7fb5',2.1); k.l('M19.400 14.500l3.800 4-3.800 4','#ee6c00',2.1)
    elif q=='diff': S(k,'plus',16,14.500,3.800,'g',2.4); S(k,'dash',16,23.500,3.800,'r',2.4)
    elif q=='easel': k.l('M16 12v-1.500M12 21l-2 5M20 21l2 5M16 21v3.500',ET,1.500); k.R(8.500,12,15,9,.8,'y')
    elif q in('excel','word','ppt'): k.R(8.500,12.500,15,13,1.6,dict(excel='g',word='b',ppt='o')[q]); T(k,dict(excel='X',word='W',ppt='P')[q],16,19,7,'#fff',2)
    elif q=='font': T(k,'F',16.5,18.700,11,'b',2.6)
    elif q in('lock','lock2'): minilock(k,16,18.800,1.050)
    elif q=='medical': S(k,'plus',16,18.500,5,'r',4.200)
    elif q=='music': k.l('M13.500 23V13.500l7-1.800V21','#2f5b80',1.700); k.C(11.800,23.300,2.200,'b',.8); k.C(18.800,21.500,2.200,'b',.8)
    elif q=='pdf': k.l('M10 25c4-3 6-7.500 6-11.500 0-2-2-2-2 0 0 4.500 4.500 8 8 8 2 0 2-2 0-2-4.500 0-9 2-12 5.500z','#d23a16',1.700)
    elif q=='person': k.p('M9 26.500c0-4 3-5.600 7-5.600s7 1.600 7 5.600z',BL,B,.9); k.c(16,15.800,3.900,SK,ESK,.9)
    elif q=='play': k.p(tx(SOLID['play'],16.500,18.500,6),GN,EG)
    elif q=='post': k.R(9,8 if not e else 11,8,2.600,.6,'o',.7,False); k.R(9,13.500 if not e else 15.500,14,11 if not e else 9.500,.8,'b')
    elif q=='richtext': k.r(9,7.500 if not e else 11,14,8,.6,('#8fcbf2','#e6f6ff'),'#5b8fb8',.8); y=7.500 if not e else 11; k.p(f'M9.400 {y+7.700}v-1.500l3-2.600 2.600 2 3.700-3.500 3.900 3.200v2.400z',GN,EG,.6); k.l(f'M9.500 {y+11}h13M9.500 {y+14.200}h8',LN,1.600)
    elif q=='ruled': y=11.500; k.r(8.500,y,15,3.600,.4,YE); k.r(8.500,y,15,14,.8,'none',B,1.1); k.l(f'M8.500 {y+3.600}h15M8.500 {y+8.800}h15M13.300 {y}v14',B,1)
    elif q=='slides': k.R(8.500,12,15,10,1,'o'); k.l('M11.500 25.500h9',LN,1.700); T(k,'P',16,17.200,5,'#fff',1.500)
    elif q=='spreadsheet': y=11.500; k.r(8.500,y,15,3.800,.4,GN); k.r(8.500,y,15,14,.8,'none',EG,1.1); k.l(f'M8.500 {y+3.800}h15M8.500 {y+8.900}h15M13.500 {y}v14M18.500 {y}v14',EG,1)
    elif q=='text': k.l('M9.500 '+('9h12M9.500 13h12M9.500 17h12M9.500 21h12M9.500 25h7' if not e else '13h12'),'#5b8fb8',1.500)
    elif q=='zip': k.l('M13 3.500v13',EK,3.400); k.o+='<path d="M13 3.500v13" fill="none" stroke="#ffd54a" stroke-width="2.600" stroke-dasharray="1.500 1.500"/>'; k.r(10.200,16.500,5.600,8,1.400,YE,EY); k.r(11.900,20.500,2.200,2.400,.5,'#7a5206')
    elif q=='image': k.r(8.500,11.500,15,13,.8,('#8fcbf2','#e6f6ff'),'#5b8fb8',.8); k.c(12.500,15.200,1.800,YE,EY,.5); k.p('M8.900 24.100v-2.300l3-2.600 2.600 2.200 4.200-4.500 4.400 4.400v2.800z',GN,EG,.6)
FC=dict(excel='green',spreadsheet='green',pdf='red',ppt='orange',slides='orange',easel='orange',medical='red',zip='blue',lock='yellow',lock2='yellow',check='green',plus='green',x='red',minus='red')
def fl(k,n):
    e='earmark' in n; q=n.replace('file-earmark-','').replace('file-',''); doc(k) if e else page(k)
    if q!='file': fac(k,q,e)
_q='arrow-down arrow-up bar-graph binary break check diff easel excel font lock lock2 medical minus music pdf person play post ppt richtext ruled slides spreadsheet word x'.split()
many(['file']+[f'file-{q}' for q in _q+['code','image','plus','text','zip']]+[f'file-earmark-{q}' for q in _q],lambda n:FC.get(n.split('-')[-1],'blue'),fl)
@I('files-alt','blue')
def _(k): k.g('translate(8.500 -.8) scale(.8)'); page(k); k.x(); k.g('translate(-1.800 7) scale(.8)'); page(k); k.l('M10 9h11M10 13.500h11M10 18h11M10 22.500h7','#5b8fb8',1.700); k.x()
FTC=dict(b='aac cs css doc docx html tsx jsx ts sql xml json py',g='csv xls xlsx sh md mdx heic png jpg gif bmp tiff raw',r='pdf java rb mov mp4 exe',o='ai js svg ppt pptx php key',p='mp3 wav m4p psd sass scss',k='txt otf ttf woff yml')
def ftc(e): return next((c for c,v in FTC.items() if e in v.split()),'b')
def ft(k,n):
    e=n.split('-')[1]; p=ftc(e); p='d' if p=='k' else p; k.g('translate(0 -1)'); doc(k); k.l('M9.500 9.500h6M9.500 13h12',LN,1.500); k.x()
    w=sum(FT[q][1] for q in e.upper()); k.R(1.500,15.500,29,12,2,p,1.1); z=6.600; g=None
    tw=w*z/6+1.750*1.900*(len(e)-1)
    if tw>25: z*=.88
    T(k,e.upper(),16,21.700,z,'#fff',1.900 if len(e)<4 else 1.650)
many(['filetype-'+e for e in 'aac ai bmp cs css csv doc docx exe gif heic html java jpg js json jsx key m4p md mdx mov mp3 mp4 otf pdf php png ppt pptx psd py raw rb sass scss sh sql svg tiff tsx ttf txt wav woff xls xlsx xml yml'.split()],lambda n:NAME[ftc(n.split('-')[1])],ft)
def fo(k,n):
    if n=='folder2': folder(k); k.p('M3.500 12h25v3.500h-25z','#fff3c0'); return
    folder(k); q=n.split('-')[1]
    if q=='symlink': arw(k,[('M9 24v-1.500a4 4 0 0 1 4-4h6',21.500,18.500,90)],'b',2.800,4.200)
    else: bd(k,q)
many('folder-check folder-minus folder-symlink folder-x folder2','yellow',fo)
@I('image-alt','green')
def _(k): k.C(9,8.500,4.500,'y'); k.p('M2.500 29 11.500 15.500l5 6.500L22 13l7.500 9.500V29z',GN,EG); k.h('M4.800 27.500 11.500 17.500l5 6.500',.9,.6)
@I('images','blue')
def _(k):
    k.r(8,3,22,17,2,GY,EK); k.g('translate(-.700 5.500) scale(.88)'); D['image'](k); k.x()
def jr(k,n):
    q=n[8:]; p='r' if q in('medical','minus','x') else 'g' if q in('plus','check') else 'b'
    k.R(5,2.500,23,27,2.200,p); k.p('M10 3h15.800A1.700 1.700 0 0 1 27.500 4.700v22.600a1.700 1.700 0 0 1-1.700 1.700H10z',WH); k.l('M10 3v26',P[p][1],.9); k.r(5,2.500,23,27,2.200,'none',P[p][1],1); [k.R(2.800,y,5,2.400,1.200,'k',.8,False) for y in(7.500,14.800,22.100)]
    k.g('translate(2.800 -2.500)')
    if q=='album': k.R(10,10,12,9,.8,'o'); k.l('M11.500 23h9',LN,1.700)
    elif q=='bookmark': k.p('M16 5.600h6.500V18l-3.250-2.700L16 18z',RD,ER)
    elif q in('text','richtext'): 
        if q=='text': k.l('M10.500 11h11.500M10.500 15h11.500M10.500 19h11.500M10.500 23h7','#5b8fb8',1.600)
        else: k.g('translate(.3 1.500)'); fac(k,'richtext',False); k.x()
    elif q: fac(k,q,True)
    else: k.r(10.500,10,11,5,.6,YE,EY,.8)
    k.x()
many('journal '+' '.join('journal-'+q for q in 'album arrow-down arrow-up bookmark check code medical minus plus richtext text x'.split()),lambda n:'red' if n.split('-')[-1] in('medical','minus','x') else 'green' if n.split('-')[-1] in('plus','check') else 'blue',jr)
@I('journals','blue')
def _(k): k.g('translate(7.500 -.6) scale(.8)'); jr(k,'journal'); k.x(); k.g('translate(-1.200 6.500) scale(.8)'); jr(k,'journal-text'); k.x()
def bm(k,n):
    q=n.split('-')[1]; D['bookmark'](k); 
    S(k,q,16,12.500,5.600,'#fff',3)
many('bookmark-check bookmark-dash bookmark-heart bookmark-plus bookmark-star bookmark-x','red',bm)
@I('bookmarks','red')
def _(k): k.g('translate(8.500 -1) scale(.78)'); k.p('M7 3h18a1.200 1.200 0 0 1 1.200 1.200V29.500L16 22.500 5.800 29.500V4.200A1.200 1.200 0 0 1 7 3z',BL,B); k.x(); k.g('translate(-1.500 6.500) scale(.8)'); D['bookmark'](k); k.x()
def cd(k,n):
    card(k)
    if 'heading' in n: k.r(3,5.500,26,6.500,1.700,BL); k.l('M7 8.800h10','#fff',2.200); k.r(2.500,5,27,22,2.200,'none',B); k.l('M6.500 16h19M6.500 19.500h19M6.500 23h11',LN,1.500)
    else:
        for y in(11,20.500): S(k,'check',8.500,y,2.800,'g',2); k.l(f'M15 {y}h10.500','#6d9fc6',2)
many('card-checklist card-heading','blue',cd)
@I('archive','orange')
def _(k): k.R(4.500,10,23,18,1.800,'t'); k.R(2.500,4,27,7,1.600,'o'); k.R(12,15,8,3.600,1.600,'w',.9,False)
