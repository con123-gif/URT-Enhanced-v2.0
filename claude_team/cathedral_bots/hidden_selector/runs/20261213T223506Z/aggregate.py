from pathlib import Path
import re,numpy as np
rows=[]
for f in sorted(Path('.').glob('batch*.out')):
 s=f.read_text();x=[]
 for k in ['cross amplitude power','coherent Cesaro hidden occupancy','Zeno elapsed count-time occupancy','Zeno stationary hidden-exit flux']:
  a=re.search(re.escape(k)+r' \[([^\]]+)\]',s).group(1);x.append([float(t) for t in a.split()])
 rows.append(x)
assert len(rows)==4
for k,r in zip(['power','Cesaro','elapsed time','exit flux'],np.mean(rows,axis=0)):
 print(k,r,'total',r.sum(),'P5 share',r[1]/r.sum(),'odds',r[1]/r[0])
