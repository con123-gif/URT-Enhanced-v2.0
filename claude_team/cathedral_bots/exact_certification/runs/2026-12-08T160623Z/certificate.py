"""NOV7 fixed-charge dark ground classification. Python 3, numpy/scipy/sympy/git.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py nov7.py
"""
import itertools as it,sys,subprocess
from pathlib import Path
import numpy as np
import sympy as s
p=Path(sys.argv[1]); sha=subprocess.check_output(['git','hash-object',str(p)],text=True).strip(); assert sha=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={};exec('\n'.join(l for l in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),d)
assert 'Delta' not in d and 'eta' not in d
z=s.symbols('z'); S=s.sqrt(5); I=s.eye(20); C=s.Matrix(d['C'].astype(int)); L=s.Matrix(d['Lface'].astype(int)); Ph=I-C*(C.T*C).inv()*C.T; P=Ph*(L-3*I)/2; P3=Ph-P
assert P*P==P and P3*P3==P3 and P.trace()==P3.trace()==4
# Exact local spectra, dipole rank-one correction and dodeca quadrupole eigenspace.
expected=[z*(z-4)**3,z*(z-6)*(z-4)**3*(z-2)**3,z*(z-6)**2*(z-4)**3,z*(z-5)**4*(z-3)**4*(z-2)**5*(z*z-6*z+4)**3,z*(z-6)**5*(z*z-10*z+20)**3]
for (name,v),e,lam in zip(d['geom'].items(),expected,[4,2,4,3-S,5-S]):
 K=s.Matrix((v['b1']@v['b1'].T).astype(int)); assert s.expand(K.charpoly(z).as_expr()-e)==0
 X=s.Matrix([[s.nsimplify(a,[S]) for a in row] for row in v['points']]); assert (K*X-lam*X).applyfunc(s.simplify)==s.zeros(v['V'],3)
 if name=='dodecahedron':
  q=s.Matrix([[x*x-y*y,y*y-t*t,x*y,x*t,y*t] for x,y,t in X.tolist()]); assert (K*q-2*q).applyfunc(s.simplify)==s.zeros(20,5); assert q.rank()==5 and (X.T*q).applyfunc(s.simplify)==s.zeros(3,5)
rec=s.simplify(sum(1/(s.sympify(a)+3) for a in [4,2,4,3-S,5-S])); assert s.simplify(1-rec).is_positive
print('source blob',sha,'dipole Schur sum',rec,'ground dimension 5')
# All six antipodal-pair values of an even mean-zero ico quadrupole.
a,b,c,f,g=s.symbols('a b c f g'); V=(a,b,c,f,g); x=s.zeros(12,1)
for (i,j),v in zip(d['pairs'],[*V,-sum(V)]): x[i]=x[j]=v
assert P3*(C*x).applyfunc(lambda v:v*v)==s.zeros(20,1) or all(s.expand(t)==0 for t in P3*(C*x).applyfunc(lambda v:v*v))
polys=list(dict.fromkeys(s.factor(t) for t in P*(C*x).applyfunc(lambda v:v*v)))
G=s.groebner([t.subs(g,1) for t in polys],a,b,c,f); G0=s.groebner([t.subs(g,0) for t in polys],a,b,c,f); assert G.is_zero_dimensional and G0.is_zero_dimensional
LM=[p.LM(order=G.order).exponents for p in G.polys]; seen={(0,)*4}; todo=list(seen)
while todo:
 u=todo.pop()
 for i in range(4):
  v=tuple(t+(j==i) for j,t in enumerate(u))
  if v not in seen and not any(all(t>=q for t,q in zip(v,m)) for m in LM): seen.add(v);todo.append(v)
assert len(seen)==16
print('g=1 leading monomials',LM,'standard monomials',len(seen)); print('g=0 homogeneous zero-dimensional: only origin')
w=s.symbols('w'); red=lambda e:s.rem(s.expand(e),w*w+w+1,w)
roots=[tuple(5 if j==i else -1 for j in range(6)) for i in range(6)]
for A in it.combinations(range(6),2):
 if 0 not in A:continue
 for B in it.combinations(sorted(set(range(6))-set(A)),2):
  rt=tuple(1 if i in A else w if i in B else -1-w for i in range(6))
  if all(red(t.subs(dict(zip(V,rt[:5])),simultaneous=True))==0 for t in polys):roots.append(rt)
assert len(roots)==16
J=s.Matrix(polys).jacobian(V); normalized=set()
for rt in roots:
 sub=dict(zip(V,rt[:5])); assert all(red(t.subs(sub,simultaneous=True))==0 for t in polys)
 inv=s.invert(rt[-1],w*w+w+1,w) if rt[-1] in (w,-1-w) else 1/s.sympify(rt[-1]); normalized.add(tuple(red(t*inv) for t in rt))
 det=red(J.subs(sub,simultaneous=True).extract(range(4),range(4)).det(method='domain-ge')); assert det!=0
 print('root',rt,'Jacobian minor',det)
assert len(normalized)==16
# Exact Y^*Y invariants for every projective ray (unscaled ico pair values).
L=s.diag(*map(int,d['Aico'].sum(1)))-s.Matrix(d['Aico']); spec=[0,5-S,6,5+S]
def proj(e):
 out=s.eye(12)
 for y in spec:
  if y!=e:out=out*(L-y*s.eye(12))/(e-y)
 return out.applyfunc(s.simplify)
lo,hi=proj(spec[1]),proj(spec[-1]); assert (lo*hi).applyfunc(s.simplify)==s.zeros(12)
# DomainMatrix exact multiplication over common algebraic field (no float).
from sympy.polys.matrices import DomainMatrix
om=(-1+s.sqrt(3)*s.I)/2; field=s.QQ.algebraic_field(S,om)
def dm(M):return DomainMatrix.from_Matrix(M).convert_to(field)
ld,hd=dm(lo),dm(hi)
for n,rt in enumerate(roots):
 x0=x.subs(dict(zip(V,rt[:5])),simultaneous=True); aa=(C.T*(C*x0).applyfunc(lambda t:red(t*t))).subs(w,om); F=s.diag(*aa); T=hd*dm(F.conjugate())*ld*dm(F)*hd
 target=hd*field.convert(s.Rational(81,5)) if n>=6 else hd*field.zero
 assert (T-target).is_zero_matrix
print('all 6 real rays: Y*Y=0; all 10 chiral rays: Y*Y=(81/5) P_hi for displayed pair values')
# The all-five whitening mixes tetrahedral dipoles with off-diagonal
# quadrupoles. Its graph has a common nonzero coefficient; compute the
# parity cross-polynomial independently of that coefficient.
xyz=s.Matrix([[s.nsimplify(v,[S]) for v in row] for row in d['ico']['points']]); Q=s.Matrix([[u*u-v*v,v*v-t*t,v*t,t*u,u*v] for u,v,t in xyz.tolist()]); qi=((Q.T*Q).inv()*Q.T).applyfunc(s.simplify)
odd=(xyz*s.Matrix((qi*x)[2:])).applyfunc(s.simplify)
ss=lambda M:M.applyfunc(lambda v:s.simplify(s.expand(v)))
assert ss(P*(C*odd).applyfunc(lambda v:v*v))==s.zeros(20,1)
assert ss(P3*(C*odd).applyfunc(lambda v:v*v))==s.zeros(20,1)
assert ss(P*s.matrix_multiply_elementwise(C*x,C*odd))==s.zeros(20,1)
actual=[]
for n,rt in enumerate(roots):
 sub=dict(zip(V,rt[:5])); xx=x.subs(sub,simultaneous=True); oo=odd.subs(sub,simultaneous=True)
 cross=(P3*s.matrix_multiply_elementwise(C*xx,C*oo)).applyfunc(lambda v:s.simplify(red(v)))
 if cross==s.zeros(20,1): actual.append(n); assert ss(oo)==s.zeros(12,1)
assert actual==[6,7]
print('native parity-coupled portal survivor indices',actual)
# Independent exact moment check of the nonzero mixing and diagonal norm.
gram=[]; mix=0
for name,g0 in d['geom'].items():
 X=s.Matrix([[s.nsimplify(v,[S]) for v in row] for row in g0['points']]); G=0
 for u,v,t in X.tolist():
  rr=s.simplify(u*u+v*v+t*t); G+=s.simplify((u*u-v*v)**2/(2*rr**2)); mix+=s.simplify(s.sqrt(2)*u*v*t/rr**s.Rational(3,2))
 gram.append(s.simplify(G))
assert s.simplify(mix-4*s.sqrt(6)/9)==0
ratio=s.simplify(gram[3]/sum(gram)); sy=s.simplify(3*ratio/(4*s.sqrt(5)))
print('diagonal Gram',gram,'mix',s.simplify(mix),'portal norm squared',ratio,'unit source singular',sy,float(sy))
# Realize the actual five-dimensional graph numerically, check its parity
# structure and every survivor on the original all-five map.
idx=[i for v in d['geom'].values() for i in range(v['offset'],v['offset']+v['V'])]; K=(d['D']@d['D']+d['Cbridge'])[np.ix_(idx,idx)]; ev,U=np.linalg.eigh(K); B=U[:,abs(ev-2)<1e-9]; R=d['Plinear']@B; assert R.shape==(12,5)
perm=np.zeros((12,12))
for i,j in d['pairs']:perm[i,j]=perm[j,i]=1
Re=(R+perm@R)/2; Ro=(R-perm@R)/2; assert np.linalg.matrix_rank(Re)==5
M=np.asarray(xyz,float)@np.asarray(qi,float)[2:]@Re; k=np.vdot(M,Ro).real/np.vdot(M,M).real; assert abs(k)>1e-6 and np.linalg.norm(Ro-k*M)<1e-12
N,r,theta=d['N'],d['r'],d['theta']; gaps=2-2*np.cos(theta-2*np.pi*np.arange(N)/N); m=np.sqrt(2+r*r*min(gaps)); assert gaps.argmin()==9
print('portal graph odd coefficient',k,'frequency',m,'singular per charge',float(sy)/m)
for n in actual:
 rt=roots[n]; xx=np.array(x.subs(dict(zip(V,rt[:5])),simultaneous=True).subs(w,om),dtype=complex).ravel(); co=np.linalg.lstsq(Re,xx,rcond=None)[0]; assert np.linalg.norm(R@co-xx)<1e-11
 q=B@co/np.linalg.norm(co); xx=d['Plinear']@q; h=(d['C']@xx)**2; assert np.linalg.norm((d['P3']+d['P5'])@h)<1e-11 and np.linalg.norm(K@q-2*q)<1e-11
 Y=np.asarray(lo,float)@np.diag(d['C'].T@h)@np.asarray(hi,float); sv=np.linalg.svd(Y,compute_uv=False)[:3]; assert np.max(abs(sv-float(sy)))<1e-11
 print('native ray',n,'source singulars',sv)
print('PASS')
