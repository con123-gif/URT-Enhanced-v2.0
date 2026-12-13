"""Correction: electric center coarse-grains all local Schmidt modes within each flux label."""
from pathlib import Path
import sys
exec(compile(Path(__file__).with_name('cut.py').read_text(),'cut setup','exec'))
from math import log
cc=[]
for q,L in [(1,K),(2,ns['Hbits'])]:
    w=np.sqrt(np.linalg.eigvalsh(L)+22*r*r)
    a=(r**4/q**4)/w**2
    p=float(a.sum());cc.append((q,p,2*p*(1-log(p)),2*float(np.sum(a*(1-np.log(a))))))
print('charge labels q, probability per sign per edge, center constant, charged Schmidt constant:',cc)
center_constant=sum(a[2] for a in cc);charged_constant=sum(a[3] for a in cc)
print('center constant per link',center_constant,'charged Schmidt constant per link',charged_constant,'gap',charged_constant-center_constant)
print('slab center constant',128*center_constant,'equal 58-link center constant',58*center_constant)
assert abs(charged_constant-Cconst)<1e-10 and charged_constant>center_constant
