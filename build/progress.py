"""Updates PROGRESS.csv. Usage: python3 build/progress.py <pack folder>"""
import sys,csv
from icons import NAMES
O=sys.argv[1]; F=O+'/PROGRESS.csv'; R=list(csv.DictReader(open(F))); done=set(NAMES); alln={r['icon'] for r in R}
twin=lambda n:n.endswith('-fill') and n[:-5] in alln
for r in R: r['status']='done' if r['icon'] in done or (twin(r['icon']) and r['icon'][:-5] in done) else 'to do'
w=csv.DictWriter(open(F,'w',newline=''),['icon','category','status'],lineterminator='\n'); w.writeheader(); w.writerows(R)
bad=done-alln; assert not bad,bad
print(len(done),'drawings,',sum(r['status']=='done' for r in R),'of',len(R),'names')
