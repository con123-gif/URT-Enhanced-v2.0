# D2 follow-up: native bridge and grading compatibility

The graded-clock repair in REPORT_AND_REPLAY.txt is conditional on the artificial connected incidence graph. Test its compatibility with the actual NOV7 intersolid bridge. Native degree grading Gamma0 is +1 on vertices/faces, -1 on edges. It anticommutes with original D and commutes with original Cbridge, but does not anticommute with the four additional vertex-to-vertex tree edges. Connected-tree grading Gamma1=(-1)^solid_index Gamma0 anticommutes with both original D and those edges, but no longer commutes with Cbridge. In fact Cbridge is an orthogonal direct sum of eight copies of L5=5I-11^T (one each constant vertex and face, three each dipole vertex and face), plus zero on their complement. Gamma1 restricts to diag(+,-,+,-,+) up to overall signs, so squared Frobenius norm of its commutator is exactly 8*4*2*3*2=384. Thus the alternative grade is not automatically compatible with the original full quadratic geometry, a precise dependency for J1/C1. Do not infer that the original action selects either sign, or introduce an independent time carrier solely to obtain desired suppression. A viable next comparison is the native degree-graded product before artificial joins, with original Cbridge retained as a separate even potential and a separately derived local gauge dressing.

Reproduce with original NOV7 source and OPENBLAS_NUM_THREADS=1 python native_grade.py nov7.py:

```python
import numpy as np, sys
from pathlib import Path
s=Path(sys.argv[1]).read_text().split('# Canonical normalized 50-vertex')[0];s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta=')))
g={};exec(s,g);D,C,geom=g['D'],g['Cbridge'],g['geom'];n=len(D)
a=np.ones(n,int);b=a.copy();J=np.zeros_like(D);roots=[]
for k,v in enumerate(geom.values()):
 o,V,E,F=v['offset'],v['V'],v['E'],v['F'];roots.append(o);a[o+V:o+V+E]=-1;b[o:o+V+E+F]=(-1)**k*a[o:o+V+E+F]
for i,j in zip(roots,roots[1:]):J[i,j]=J[j,i]=1
for label,z in [('native_degree',a),('connected_tree',b)]:
 G=np.diag(z);print(label,'anticomm original D',np.linalg.norm(G@D+D@G),'anticomm tree joins',np.linalg.norm(G@J+J@G),'bridge commutator squared',np.linalg.norm(G@C-C@G)**2)
assert np.linalg.norm(np.diag(a)@C-C@np.diag(a))<1e-12
assert abs(np.linalg.norm(np.diag(b)@C-C@np.diag(b))**2-384)<1e-9
print('exact bridge norm2 = (1+1+3+3)*4*2*3*2 = 384')
```

Exact stdout:
```
native_degree anticomm original D 0.0 anticomm tree joins 5.656854249492381 bridge commutator squared 0.0
connected_tree anticomm original D 0.0 anticomm tree joins 0.0 bridge commutator squared 384.0000000000002
exact bridge norm2 = (1+1+3+3)*4*2*3*2 = 384
```

## Publication receipt

Main report, replay ZIP and stdout published in append-only commit 062d7224d6ce538bc7c79730ac2075b43f80f988, blob e6c7ef3b84bf687e752dad957d5f9bc2fffe45fd; full text readback matched exactly. ZIP SHA256 1cd718d144ff79eedcd6378f6149b555d870815889248c8786745670ac2fd712. Private checkpoint successfully stored. Additional native-grade calculation executed 09:01:18–19 UTC, wall from run start 08:51:32 to final test 587 s, including retrieval/coding/proof and publication; total wall at final publication may exceed ten minutes, active duration not metered, no idle padding or ten-active-minute claim. Scope: no native physical identification, no measurement, no manager-validated breakthrough. No changes to original files, RH archives, or schedules.