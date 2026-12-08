"""Independent numerical reproduction of gauge_pole 141900Z finite transverse diagnostic.
Original v61 gamma_matrices / R_EXACT / M_EXACT extracted from pinned source.
Run: python gauge_crosscheck.py /path/to/Newton_Cathedral_Full_v61.py
No mass fitting or target inputs. This is not an independent directed-rounding proof.
"""
import ast, hashlib, sys
from pathlib import Path
from fractions import Fraction
from itertools import product
import numpy as np
raw=Path(sys.argv[1]).read_bytes(); assert hashlib.sha256(raw).hexdigest()=='e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75'
tree=ast.parse(raw); env={'np':np,'Fraction':Fraction}
for node in tree.body:
    if (isinstance(node,ast.FunctionDef) and node.name=='gamma_matrices') or (isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('R_EXACT','M_EXACT') for t in node.targets)):
        exec(compile(ast.Module(body=[node],type_ignores=[]),'native_v61.py','exec'),env)
g,g5=env['gamma_matrices']();r=float(env['R_EXACT']); M=float(env['M_EXACT']); I=np.eye(4)
D=np.array([(0,1,0,0),(0,0,1,0),(0,0,0,1)]+[(1,*b) for b in product([0,-1],repeat=3)])
P=np.array([g5@((g[j+1]-r*I)/2) if j<3 else g5@((g[0]-I)/16) for j in range(11)])
shape=np.array([6,4,4,4]); pp=(np.array(list(np.ndindex(*shape)))+[.5,0,0,0])*2*np.pi/shape
k=np.array([np.pi/3,0,0,0]); assert D[0]@k==0

def h(p):
    A=np.einsum('j,jab->ab',np.exp(1j*D@p),P)
    return (3*r+1-M)*g5+A+A.conj().T
values=[]; gaps=[]
for p in pp:
    x,y=h(p),h(p+k); X,Y=np.linalg.inv(x),np.linalg.inv(y)
    A=P[0]*np.exp(1j*D[0]@p); J=1j*(A-A.conj().T); W=-(A+A.conj().T)
    values.append(np.trace(Y@J@X@J.conj().T-X@W).real)
    gaps.append(np.min(abs(np.linalg.eigvalsh(x))))
f=np.mean(values); assert abs(f-(-.25109413880298925))<1e-11
assert min(gaps)>.8
jf=4*(1+r*r); wn=8.; gap=.8; err=44e-12/gap**2
rounderr=err*2/gap*jf+err*wn
masssum=4/40000*(16896+4608*9/4)
bound=16*(888*(f+rounderr)+masssum*(3*jf/gap**4+wn/gap**3))
assert bound< -1446
print('384 independent direct-inverse momenta; transverse diagonal',f,'min gap',min(gaps))
print('worker analytic error budget evaluated in float: all-mass upper',bound)
print('PASS; numerical reproduction only, finite box not thermodynamic limit')
