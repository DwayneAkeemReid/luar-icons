"""Updates PROGRESS.csv and the counts in README.md. Usage: python3 build/progress.py <pack folder>"""
import sys,os,csv,re
from icons import NAMES
O=sys.argv[1]; F=O+'/PROGRESS.csv'; R=list(csv.DictReader(open(F))); done=set(NAMES); alln={r['icon'] for r in R}
twin=lambda n:n.endswith('-fill') and n[:-5] in alln
for r in R: r['status']='done' if r['icon'] in done or (twin(r['icon']) and r['icon'][:-5] in done) else 'to do'
w=csv.DictWriter(open(F,'w',newline=''),['icon','category','status'],lineterminator='\n'); w.writeheader(); w.writerows(R)
bad=done-alln; assert not bad,bad
total=len([n for n in alln if not twin(n)]); n=len(done); f=O+'/README.md'; t=open(f).read()
t=re.sub(r'There are [\d,]+ drawings( so far)?',f'There are {n:,} drawings'+('' if n==total else ' so far'),t); t=re.sub(r'[\d,]+ of [\d,]+ drawings are done',f'{n:,} of {total:,} drawings are done',t); open(f,'w').write(t); print(n,'of',total)
