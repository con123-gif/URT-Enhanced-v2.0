"""Audit the completed connected runs saved before radial timeout."""
from pathlib import Path
import re
s=Path(__file__).with_name('connected_results.txt').read_text()
rows=[]
for l in s.splitlines():
 m=re.match(r'connected (\d+) (\d+) (\d+) .*? (\d+) (\d+) (\d+) dimension (\d+) lambda ([\d.eE+-]+) bare photon ([\d.eE+-]+) insertions \[\(([\d.eE+-]+), \[\(([\d.eE+-]+), ([\d.eE+-]+)\)',l)
 if m:rows.append(tuple(float(x) for x in m.groups()))
assert len(rows)==19
for L in (4,8,12):
 for nq in (7,11):
  group=sorted((x for x in rows if x[0]==x[1]==x[2]==L and x[3]==nq),key=lambda x:x[5]);assert len(group)==3
  assert [x[5] for x in group]==[0,64,256]
  assert all(b[7]>=a[7]-1e-9*b[7] for a,b in zip(group,group[1:]))
  x=group[-1];print(L,nq,'E/k',x[10]/(2*3.141592653589793/L),'bright fraction',x[11]/x[9])
assert abs(rows[0][10]-.8392907126173722)<1e-8
print('19 completed connected outputs and nesting checks audited')
