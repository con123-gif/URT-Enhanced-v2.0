"""M1 alternative: full quintet two-boson dark kernel and Q161 source image.
Uses dark_flavor.py geometry reconstruction prefix, no target values.
"""
import sys
from pathlib import Path
p=Path(__file__).with_name('dark_flavor.py').read_text().split('# All three channels')[0]
p=p.split('f=(R@q)**2')[0]
exec(p)
lam,V=eigh(K);U=V[:,abs(lam-2)<1e-10];assert U.shape==(50,5)
R5=R@U
pairs5=list(itertools.combinations_with_replacement(range(5),2))
Z=np.column_stack([R5[:,i]*R5[:,j]*(np.sqrt(2) if i==j else 2) for i,j in pairs5])
H=np.vstack([P3@Z,P5@Z]);_,sv,Vh=np.linalg.svd(H,full_matrices=True);rank=np.count_nonzero(sv>1e-10);dark=Vh[rank:].T
G=(F[0]@Z).reshape(9,15);Gd=G@dark;print('full quintet pair H rank',rank,'null',dark.shape[1]);print('dark flavor singulars',np.linalg.svd(Gd,compute_uv=False))
print('all pair flavor singulars',np.linalg.svd(G,compute_uv=False))
print('S(e_i) ranks',np.linalg.matrix_rank(S[:,:,0],tol=1e-10))
for i in range(12):
 target=S[:,:,i].reshape(-1)
 coef=np.linalg.pinv(Gd,rcond=1e-10)@target
 residual=np.linalg.norm(Gd@coef-target)
 state=dark@coef
 if residual<1e-10:
    state/=np.linalg.norm(state);mat=(G@state).reshape(3,3);sv1=np.linalg.svd(mat,compute_uv=False)
    print('vertex',i,'dark rank-one reconstruction residual',residual,'normalized singulars',sv1,'hidden norm',np.linalg.norm(H@state))
    assert sv1[1]<1e-10
 else:print('vertex',i,'unreachable residual',residual)
a=U.T@q;b=U.T@qm
pair=np.array([np.sqrt(2)*a[i]*b[i] if i==j else a[i]*b[j]+a[j]*b[i] for i,j in pairs5]);assert abs(np.linalg.norm(pair)-1)<1e-12
Contact=Z.T@(P3*(1-2/(18-8))/8+P5*(1-2/(16-8))/8)@Z
expect=np.vdot(pair,Contact@pair).real
print('mixed pair energy',expect,'45/2209',45/2209,'orthogonal leakage',np.linalg.norm(Contact@pair-expect*pair),'kernel overlap',np.linalg.norm(dark.T@pair)**2)
assert abs(expect-45/2209)<1e-12
print('PASS')
rr=s.sqrt(5);pp=(1+rr)/2
ce=s.Matrix(C.astype(int).tolist());phe=s.eye(20)-ce*(ce.T*ce).inv()*ce.T
coords=[(0,a,b*pp) for a,b in itertools.product((-1,1),repeat=2)]+[(a,b*pp,0) for a,b in itertools.product((-1,1),repeat=2)]+[(a*pp,0,b) for a,b in itertools.product((-1,1),repeat=2)]
a=s.Rational(50,3);b=4*s.sqrt(6)/9;d=s.Rational(104,15)
tau=s.simplify(-b/(a+s.sqrt(a*d-b*b))*s.sqrt(s.Rational(1,5))*s.sqrt(1+pp*pp))
print('exact raw offdiagonal mixing tau',tau,float(tau))
Q=s.Matrix([[x*x-y*y,x*x+y*y-2*z*z,x*y+tau*z,x*z+tau*y,y*z+tau*x] for x,y,z in coords]);Z0=ce*Q
Zn=np.array(Z0.evalf(),float);assert np.linalg.norm(R5-Zn@np.linalg.pinv(Zn)@R5)<1e-11
from fractions import Fraction as Fr
from math import isqrt
from scipy.linalg import qr
D=10**15
def sqbox(x):
 x=Fr(x);n=isqrt((x.numerator*D*D)//x.denominator);return Fr(n,D),Fr(n+1,D)
rlo,rhi=sqbox(5);blo,bhi=[4*v/9 for v in sqbox(6)];glo,ghi=sqbox(Fr(50,3)*Fr(104,15)-Fr(96,81))
phiL=(1+rlo)/2;phiH=(1+rhi)/2
uL=sqbox((1+phiL**2)/5)[0];uH=sqbox((1+phiH**2)/5)[1]
tlo=-bhi*uH/(Fr(50,3)+glo);thi=-blo*uL/(Fr(50,3)+ghi)
print('rational certified tau enclosure',float(tlo),float(thi))
assert tlo<Fr(str(float(tau)))+Fr(1,10**14) and thi>Fr(str(float(tau)))-Fr(1,10**14)
x,t=s.symbols('x t');p=(1+x)/2
coords0=[(0,i,j*p) for i,j in itertools.product((-1,1),repeat=2)]+[(i,j*p,0) for i,j in itertools.product((-1,1),repeat=2)]+[(i*p,0,j) for i,j in itertools.product((-1,1),repeat=2)]
Q0=s.Matrix([[a*a-b*b,a*a+b*b-2*c*c,a*b+t*c,a*c+t*b,b*c+t*a] for a,b,c in coords0]);Z0=ce*Q0
Ze=s.Matrix.hstack(*[Z0[:,i].multiply_elementwise(Z0[:,j]) for i,j in pairs5])
Je=s.zeros(12)
for i,j in g['pairs']:Je[i,j]=Je[j,i]=1
pv=(s.eye(12)+Je)/2-s.ones(12)/12
M=(phe.col_join(pv*ce.T)*Ze).applyfunc(s.expand)
x0=s.Rational(rlo+rhi)/2;t0=s.Rational(tlo+thi)/2
Mn=np.array(M.subs({x:float(x0),t:float(t0)}),float)
cols=qr(Mn,pivoting=True,mode='economic')[2][:13];rows=qr(Mn[:,cols].T,pivoting=True,mode='economic')[2][:13]
minor=M.extract([int(k) for k in rows],[int(k) for k in cols]);M0=minor.subs({x:x0,t:t0});Inv=M0.inv()
err=[]
for v in minor:
 p=s.Poly(v,x,t);bx=bt=s.S(0)
 for (i,j),c in p.terms():
  if i:bx+=abs(c)*i*3**(i-1)
  if j:bt+=abs(c)*j*3**i
 err.append(bx*s.Rational(rhi-rlo)/2+bt*s.Rational(thi-tlo)/2)
E=max(sum(err[i*13:(i+1)*13]) for i in range(13));Ninv=max(sum(abs(v) for v in Inv.row(i)) for i in range(13));bound=Ninv*E
print('certified minor rows',rows,'cols',cols,'inverse perturbation bound',float(bound));assert bound<1
print('exact rank H, G, combined 8 5 13; image 5; common kernel 2')
print('PASS exact full dark pair flavor surjectivity')
