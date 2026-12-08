"""Run: python certificate.py [original_nov7.py]. No target inputs."""
from itertools import combinations, product
from pathlib import Path
import sys
import sympy as s
import numpy as np
phi=(1+s.sqrt(5))/2
v=[]
for a,b in product([-1,1],repeat=2):
    p=(0,a,b*phi)
    v.extend([p,p[1:]+p[:1],p[2:]+p[:2]])
v=list(map(s.Matrix,v))
E={e for e in combinations(range(12),2) if s.simplify((v[e[0]]-v[e[1]]).dot(v[e[0]]-v[e[1]]))==4}
F=[f for f in combinations(range(12),3) if all(e in E for e in combinations(f,2))]
assert (len(E),len(F))==(30,20)
C=s.Matrix(20,12,lambda i,j:int(j in F[i]))
L=3*s.eye(20)-s.Matrix(20,20,lambda i,j:int(len(set(F[i])&set(F[j]))==2))
Ph=s.eye(20)-C*(C.T*C).inv()*C.T
P3=(5*s.eye(20)-L)*Ph/2; P5=(L-3*s.eye(20))*Ph/2
assert P3*P3==P3 and P5*P5==P5 and P3*P5==s.zeros(20)
for P,k in [(P3,3),(P5,5)]:
    assert P.rank()==4 and L*P==k*P and P*C==s.zeros(20,12)
    assert P*s.ones(20,1)==s.zeros(20,1)
remaining=set(range(12)); pairs=[]
while remaining:
    i=min(remaining);j=next(j for j in remaining-{i} if s.simplify(v[i]+v[j])==s.zeros(3,1))
    pairs.append((i,j));remaining-={i,j}
M=s.zeros(64,20); H=15*s.eye(64)
for x in range(64):
    chosen={p[(x>>i)&1] for i,p in enumerate(pairs)}
    for j,f in enumerate(F): M[x,j]=int(set(f)<=chosen)
    for i,j in combinations(range(6),2): H[x,x^(1<<i)^(1<<j)]=-1
Uh=M*Ph/s.sqrt(2)
assert Uh.T*Uh==Ph
for P,k in [(P3,18),(P5,16)]:
    Q=Uh*P*Uh.T
    assert Q.rank()==4 and Q*Q==Q and H*Q==k*Q
print('Exact native projectors: face 3/5, H64 18/16, ranks 4; bridge-null face blocks.')
A=s.sqrt(3)+s.sqrt(18); B=s.sqrt(5)+4; det=B-A
assert s.sqrt(5)-s.sqrt(3)>s.sqrt(18)-4
assert 3+18==5+16 and det>0
print('canonical detuning:',s.N(det,18))
G=s.Matrix([[a*s.sqrt(3),b*s.sqrt(5),c*3*s.sqrt(2),4] for a,b,c in product([-1,1],repeat=3)])
assert G.T*G==s.diag(24,40,144,128)
print('Galois Gram:',list((G.T*G).diagonal()))
assert 4*(s.Rational(22,7)/s.Rational(8,3))**2<6
bound=2/(s.sqrt(11)+3)-2/(s.sqrt(18)+4)
assert bound>0
r=np.pi/np.e; theta=2*np.pi/float(phi)**2; m=np.arange(24)
c=2*r*r*(1-np.cos(theta-2*np.pi*m/24)); d=2*r*r*(1-np.cos(2*theta-2*np.pi*m/24))
D=2/(np.sqrt(5+c[:,None])+np.sqrt(3+c[:,None]))-2/(np.sqrt(18+d[None,:])+np.sqrt(16+d[None,:]))
assert D.size==576 and D.min()>float(bound)
print('same-clock-index detuning rigorous lower bound:',s.N(bound,18))
print('all 576 golden-clock pairs: min/max detuning',format(D.min(),'.15g'),format(D.max(),'.15g'))
if len(sys.argv)>1:
    p=Path(sys.argv[1]); ns={}
    source=p.read_text().split('# The KMS state is a clean internal reference')[0]
    exec(compile(source,str(p),'exec'),ns)
    g=ns['geom']['icosahedron']; o=g['offset']+g['V']+g['E']
    X=np.zeros((190,20)); X[o:o+20,:]=ns['Ph']
    e1=np.linalg.norm(ns['Cbridge']@X)
    e2=np.linalg.norm(ns['D']@ns['D']@X-X@ns['Lface'])
    assert e1<1e-12 and e2<1e-12
    rng=np.random.default_rng(42); z=rng.normal(size=(24,190)); zz=z+rng.normal(size=(24,20))@X.T
    e3=np.max(np.abs(ns['vertex_from_z'](zz)-ns['vertex_from_z'](z)))
    assert e3==0
    print('NOV7 native bridge norm, D^2 intertwiner norm, vertex-source change:',format(e1,'.15g'),format(e2,'.15g'),e3)
print('ALL ASSERTIONS PASSED')
