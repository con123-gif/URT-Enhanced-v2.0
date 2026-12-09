# D2 / R1-QO-step — isolated 23-state charge-two cluster
9 December 2026, 174610Z. Candidate for manager independent replay, not a physical gate closure. RH paused.

## Scope and provenance
Manager 161309Z REPORT.md blob d53266dcbd3494468cad08a10cbb6e0580038002 requests charge-two isolation after D2 165116Z (blob 52db3a0568e348900f74382e9d3199ed683de0e2). Read these, allocation 133500Z, both state ledgers, programme and registry excerpts and latest G2, N1, L1, M2 reports. Do not duplicate their assigned radiation, covariance or detector calculations. Native NOV7 blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 verified from private Dec9 excitation replay; PDF opening and replay README inspected. Dec8 hidden exchange archive materialized, not rerun; previous lane reports record older inspections. Private title search did not find latest checkpoint; recovered public lane. No experimental data, measured target or Delta used. The manager's reduced fixed-zero-holonomy, equal stripped gains, five vertex and eight hidden complex coordinates and dimensionless Euclidean step a=1 are explicit model premises. No identification of physical time, charge, masses or full native measure.

## Exact finite-gain isolation theorem (conditional reduced model)
Let r=pi/e, v=e(2), h_j=e(mu_j), e(k)=acosh(1+k/(2r²)), b(k)=sqrt(k(r²+k/4)); mu=(18 four times,16 four times). Potential V_g=|z|²+sum mu_j |y_j|²/2-g Re(y* h(z))+g²|h(z)|²/4, h_j=z^T T_j z. Complete square gives V_g>= |z|²+sum (mu_j-2)|y_j|²/2. With normalized Gaussian convolution G and K_g=G^(1/2) exp(-V_g) G^(1/2), nonzero spectra agree with the symmetric transfer A_g=exp(-V_g/2) G exp(-V_g/2). Compact positive operator, U(1) charge sectors preserved. Compare K_g<=K_c free hidden stiffness mu-2. Relative to unperturbed vacuum negative-log eigenvalue, comparator energies shift by -D where D=4(e(18)-e(14)). In charge two, comparator's first 23 states consist of 15 symmetric pairs of positive vertex quanta (energy 2v) and 8 positive hidden quanta (energies e(14),e(16)); its 24th and later energies >=4v-D. This follows by enumerating nonnegative particle and antiparticle counts with charge n+ - n- +2(m+ - m-)=2 and e(14)>2v. Hence the full K_g charge-two 24th energy is >=4v-D.

For the original free 23-dimensional space F, A_0 eigenvalues t_i, U f_i=G^(1/2) exp(-V_0/2) f_i/sqrt(t_i) is an isometry. On F, U* K_g U = diag(sqrt(t_i)) P_F exp(-gV3-g²V4) P_F diag(sqrt(t_i)), with V3=-Re(y*h), V4=|h|²/4. In quadratic forms Jensen (scalar probability of coordinate multiplication) gives compression >= exp(-lambda_max(P_F(gV3+g²V4)P_F)) I. No claim of operator convexity. Min-max implies 23rd negative-log energy relative to free vacuum <= max h_j + ||P_F V3 P_F|| + ||P_F V4 P_F|| for |g|<=1. Here F includes hidden one-particle states, so cubic expectation is not zero in arbitrary superpositions; retaining this term is essential.

Normalize pair basis |ij>=(a_i† a_j†)|0>/sqrt(1+delta_ij). B_j=sum T_jil a_i a_l, B matrix from pair to vacuum (sqrt2 T_jii or 2 T_jil); M=sum T_j². Coordinate widths b_v=b(2), b_h=b(mu). Compression V3 has only cross block W=-diag(b_h^-1/2) B/(2 b_v). Compression V4 on pairs is (B†B+4 dGamma(M)+2 tr M I)/(4 b_v²), on hidden states tr M/(2 b_v²) I, with no cross block. Exact geometry certificate obtains tr M in (0,3/4), b_v²>3, b_h>8. Thus ||V3||<1/8, ||V4||<3/4 from ||B||²<=2tr M and ||dGamma M||<=2tr M. Rational bounds r in (23/20,29/25), v>23/20, h18<11/4, D<9/10, proved by Taylor series and a rational upper quadrature for e'(k), give gap >4(23/20)-9/10-11/4-1/8-3/4=3/40. This holds uniformly for |g|<=1 and shows a finite-gain isolated 23-state charge-two cluster, not individual 15/8 isolation or finite-g dark modes. Comparator and trial use same transfer measure and widths; vacuum shift cancels in the gap. No full interacting spectrum numerically diagonalized.

## Independent geometry and verification
Exact distance graphs and dipole L5 bridge give full lambda2 dimension five (dodecahedron quadrupoles). Native all-five whitening contains tetrahedral dipole/quadrupole mixing: offdiagonal 4 sqrt(6)/9 between x and yz etc, so discarding mixed Gram terms gives incorrect tr M=0.6430792803 (first attempt, rejected). Full exact symbolic contraction and rational interval evaluation gives tr M=0.6571188010070014..., independently reconstructed from full NOV7 geometry numeric tr M=0.6571188010070015. The first attempt is private only; correct code and exact outputs follow. Five finite-gain upper/lower checks; sharpest tested g=1 upper 2.942051578180715, comparator lower 3.7621831287731737, gap 0.8201315505924587 (floating illustration, not claimed sharp). All final assertions passed. No CI or independent manager replay yet. No material claim.

## Manager handoff
R1-QO-step, owner manager/J1, independent audit checker: now 23-state isolation candidate at unit gain. Next compute certified within-cluster effective matrix / spectral intervals separating pair and hidden branches, and reconcile with full active spatial transfer. Inputs original NOV7 blob, reduced measure, exact width and compression. Closure requires resolved physical-state assignment, same-measure interacting dispersion and native action selection; not merely cluster isolation. D1 oldest ready: signed phase-calibrated detector or spatially labelled exits, raw data not obtained this run. No notifications. No RH work or modifications to other lanes.

## Reproduction
Python 3, NumPy, SciPy, SymPy. Obtain native source with `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py`. Run `OPENBLAS_NUM_THREADS=1 python exact.py` and `OPENBLAS_NUM_THREADS=1 python audit.py nov7.py`. Audit strips Delta/eta definitions and only executes native geometry/history prefix. Exact.py is independent geometric reconstruction. Outputs included below. Private archive contains original source for replay, not published as a duplicate. No unrelated information.

## exact.py

```python
import sympy as s
from itertools import product,combinations
q=s.sqrt(5); phi=(1+q)/2
simp=lambda x:s.simplify(s.expand(x))
# Same coordinate lists as pinned NOV7, independently in Q(sqrt(5)).
v=[[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],list(product((-1,1),repeat=3)),[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],list(product((-1,1),repeat=3))+[(0,a/phi,b*phi) for a,b in product((-1,1),repeat=2)]+[(a/phi,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b/phi) for a,b in product((-1,1),repeat=2)],[(0,a,b*phi) for a,b in product((-1,1),repeat=2)]+[(a,b*phi,0) for a,b in product((-1,1),repeat=2)]+[(a*phi,0,b) for a,b in product((-1,1),repeat=2)]]
def quad(vs):
    rows=[]
    for x,y,z in vs:
        den=simp(x*x+y*y+z*z)
        rows.append([simp(a/den) for a in [(x*x-y*y)/s.sqrt(2),(x*x+y*y-2*z*z)/s.sqrt(6),s.sqrt(2)*x*y,s.sqrt(2)*x*z,s.sqrt(2)*y*z]])
    return s.Matrix(rows)
E=[quad(vs) for vs in v];G=[(a.T*a).applyfunc(simp) for a in E]; gg=sum(G,s.zeros(5)); assert gg.is_diagonal() and all(a.is_diagonal() for a in G)
def adj(vs,dist):
    return s.Matrix(len(vs),len(vs),lambda i,j:int(simp(sum((a-b)**2 for a,b in zip(vs[i],vs[j]))-dist)==0))
Ad=adj(v[3],4/phi**2); assert set(Ad*s.ones(20,1))=={3};assert ((3*s.eye(20)-Ad)*E[3]-2*E[3]).applyfunc(simp)==s.zeros(20,5)
Ai=adj(v[4],4); faces=[t for t in combinations(range(12),3) if all(Ai[i,j] for i,j in combinations(t,2))]; C=s.Matrix(20,12,lambda i,j:int(j in faces[i]));P=s.eye(20)-C*(C.T*C).inv()*C.T
L=3*s.eye(20)-(C*C.T).applyfunc(lambda x:int(x==2));assert P.trace()==8
# Full whitening: tetrahedral dipole/off-diagonal quadrupole cross terms survive.
D=[s.Matrix([[simp(x/s.sqrt(x*x+y*y+z*z)),simp(y/s.sqrt(x*x+y*y+z*z)),simp(z/s.sqrt(x*x+y*y+z*z))] for x,y,z in vs]) for vs in v]
# Entire K=2 eigenspace: constants carry L5; dipoles carry diag(lambda)+L5,
# all other modes are unaffected. Verify multiplicity via exact graph charpolys.
dists=[8,4,2,4/phi**2,4]; x=s.Symbol('x'); dip=[]; multiplicity=0
for vs,dist,di,quad_i in zip(v,dists,D,E):
    A0=adj(vs,dist); L0=s.diag(*list(A0*s.ones(len(vs),1)))-A0
    assert (di.T*di).applyfunc(simp)==s.eye(3)*s.Rational(len(vs),3)
    lam=simp((di.T*L0*di)[0,0]*3/len(vs));assert (L0*di-lam*di).applyfunc(simp)==s.zeros(len(vs),3)
    cp=L0.charpoly(x).as_expr(); p=s.Poly(cp,x); m=0
    while p.eval(2)==0:p=p.exquo(s.Poly(x-2,x));m+=1
    multiplicity+=m-3*int(lam==2);dip.append(lam)
    print('graph dipole and lambda2 mult',lam,m)
assert multiplicity==5
assert simp((s.diag(*dip)+3*s.eye(5)-s.ones(5)).det())!=0
assert (s.ones(1,20)*E[3]).applyfunc(simp)==s.zeros(1,5) and (D[3].T*E[3]).applyfunc(simp)==s.zeros(3,5)
E8=[d.row_join(e) for d,e in zip(D,E)]; g8=sum([(a.T*a).applyfunc(simp) for a in E8],s.zeros(8));
A=s.Rational(50,3); B=s.Rational(104,15); c=4*s.sqrt(6)/9; t=s.sqrt(A*B-c*c)
want=s.diag(A,A,A,s.Rational(94,15),s.Rational(94,15),B,B,B)
for i,j in ((0,7),(1,6),(2,5)):want[i,j]=want[j,i]=c
assert g8==want
# G^{-1/2} on a two-by-two block: (G+tI)^-1 sqrt(tr G+2t).
den=(A+t)*(B+t)-c*c
u=-c*s.sqrt(A+B+2*t)/den; w=(A+t)*s.sqrt(A+B+2*t)/den
# Fgram coefficients using quadrupole Gram 8/3 and ico dip/quad Gram 4,8/5.
coef=[s.Rational(2,3)*u*u,s.Rational(5,3)*w*w,s.Rational(25,94),s.sqrt(s.Rational(10,9))*u*w]
# diagonal quad coefficient: (8/3)/(94/15 * 8/5)=25/94
Di=D[4][:,[2,1,0]]; Qo=E[4][:,2:5]; Qd=E[4][:,0:2]
Gm=[(C*m*C.T).applyfunc(simp) for m in [Di*Di.T,Qo*Qo.T,Qd*Qd.T,Di*Qo.T+Qo*Di.T]]
X=s.Matrix(4,4,lambda i,j:simp(s.trace(P*Gm[i].multiply_elementwise(Gm[j]))))
tr=(s.Matrix(coef).T*X*s.Matrix(coef))[0]
print('Gram contraction',X);print('trace M exact expression numerical',tr.evalf(16))
# rigorous interval via rational sqrt enclosures and interval arithmetic on expression tree
from fractions import Fraction as Q
from math import isqrt
from functools import reduce
class Iv:
    def __init__(self,a,b=None):self.a=Q(a);self.b=Q(a if b is None else b)
    def __add__(self,o):return Iv(self.a+o.a,self.b+o.b)
    def __mul__(self,o):
        p=[x*y for x in (self.a,self.b) for y in (o.a,o.b)];return Iv(min(p),max(p))
    def inv(self):
        assert self.a*self.b>0;return Iv(1/self.b,1/self.a)
    def sqrt(self):
        assert self.a>=0
        scale=10**18
        def fl(x):return Q(isqrt((x*scale*scale).numerator//(x*scale*scale).denominator),scale)
        return Iv(fl(self.a),fl(self.b)+Q(1,scale))
def ev(x):
    if x.is_Rational:return Iv(Q(int(x.p),int(x.q)))
    if x.is_Add:return reduce(lambda a,b:a+b,map(ev,x.args),Iv(0))
    if x.is_Mul:return reduce(lambda a,b:a*b,map(ev,x.args),Iv(1))
    if x.is_Pow:
        base,ex=x.args; y=ev(base)
        if ex.q==2:y=y.sqrt(); n=int(ex.p)
        else:assert ex.q==1;n=int(ex.p)
        if n<0:y=y.inv();n=-n
        return reduce(lambda a,b:a*b,[y]*n,Iv(1))
    raise ValueError(x)
triv=ev(tr);print('trace enclosure',float(triv.a),float(triv.b));assert 0<triv.a<triv.b<Q(3,4)
# rigorous rational numeric bounds: use rational finite Taylor and remainder.
from fractions import Fraction as Q
from math import factorial,isqrt
# pi bounds from Machin atan identity alternating sums; e bounds via factorial.
def atan_bounds(x,n=20):
    a=sum((-1)**j*x**(2*j+1)/Q(2*j+1) for j in range(n)); b=a+(-1)**n*x**(2*n+1)/Q(2*n+1);return min(a,b),max(a,b)
a,b=atan_bounds(Q(1,5));c,d=atan_bounds(Q(1,239));pl,pu=16*a-4*d,16*b-4*c
el=sum(Q(1,factorial(j)) for j in range(21));eu=el+Q(1,factorial(21))*Q(22,21)
assert Q(23,20)<pl/eu<pu/el<Q(29,25)
def cosh_bounds(x,n=20):
    a=sum(x**(2*j)/Q(factorial(2*j)) for j in range(n)); t=x**(2*n)/Q(factorial(2*n));ratio=x*x/Q((2*n+1)*(2*n+2));return a,a+t/(1-ratio)
assert cosh_bounds(Q(23,20))[1]<1+1/Q(29,25)**2
assert cosh_bounds(Q(11,4))[0]>1+9/Q(23,20)**2
# left rectangle bound for 4 integral [14,18] derivative; lower sqrt each by rational integer sqrt.
D=Q(0)
for j in range(64):
    k=14+Q(j,16); a=k*(k+4*Q(23,20)**2);lo=Q(isqrt((a*10**12).numerator//(a*10**12).denominator),10**6); assert lo*lo<=a; D+=Q(1,4)/lo
print('D upper',float(D));assert D<Q(9,10)
# b_v^2>3 and b_h>8 -> V3 norm < 1/8 (square bound (3/2)/(4*3*8)=1/64); V4 norm <3/4.
assert 4*Q(23,20)-Q(9,10)-Q(11,4)-Q(1,8)-Q(3,4)==Q(3,40)
print('rigorous 23-level separation >',Q(3,40));print('PASS')

```

## audit.py

```python
import hashlib, pathlib,sys, numpy as np
from scipy.linalg import eigh
src=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s=src.decode().split('# The same 64 histories')[0]
s='\n'.join(l for l in s.splitlines() if not l.startswith(('Delta=','eta=')))
d={};exec(s,d)
ix=np.concatenate([np.arange(d['geom'][n]['offset'],d['geom'][n]['offset']+d['geom'][n]['V']) for n in d['names']]);K=(d['D']@d['D']+d['Cbridge'])[np.ix_(ix,ix)]
e,U=eigh(K); V=U[:,abs(e-2)<1e-9]; assert V.shape==(50,5)
F=d['C']@d['Plinear']@V
H=np.column_stack([eigh(d[p])[1][:,-4:] for p in ('P3','P5')]); T=np.einsum('fa,fi,fj->aij',H,F,F)
M=np.einsum('aij,ajk->ik',T,T); print('M eig',np.linalg.eigvalsh(M),'trace',np.trace(M));print('T Gram',np.linalg.eigvalsh(T.reshape(8,-1)@T.reshape(8,-1).T))
r=d['r']; es=lambda k:np.arccosh(1+k/(2*r*r)); bs=lambda k:np.sqrt(k*(r*r+k/4)); v=es(2); h=es(np.array([18]*4+[16]*4)); bv=bs(2); bh=bs(np.array([18]*4+[16]*4)); D=4*(es(18)-es(14))
# normalized symmetric pair basis, B_a acting to vacuum
from itertools import combinations_with_replacement
pairs=list(combinations_with_replacement(range(5),2)); B=np.array([[T[a,i,j]*(np.sqrt(2) if i==j else 2) for i,j in pairs] for a in range(8)])
# dGamma(M) via symmetrized tensor basis
S=np.zeros((25,15));
for l,(i,j) in enumerate(pairs):
 S[5*i+j,l]=1 if i==j else 1/np.sqrt(2)
 if i!=j:S[5*j+i,l]=1/np.sqrt(2)
Dg=S.T@(np.kron(M,np.eye(5))+np.kron(np.eye(5),M))@S
V4p=(B.T@B+4*Dg+2*np.trace(M)*np.eye(15))/(4*bv*bv)
V4h=np.trace(M)/(2*bv*bv)*np.eye(8)
W=-B/(2*bv*np.sqrt(bh)[:,None]);
V3=np.block([[np.zeros((15,15)),W.T],[W,np.zeros((8,8))]])
V4=np.block([[V4p,np.zeros((15,8))],[np.zeros((8,15)),V4h]])
print('norm V3,V4',np.linalg.norm(V3,2),np.linalg.norm(V4,2)); print('v,h,D',v,h,D)
# actual 23-level lower bound using Jensen; compare next level comparator
for g in (0,.25,.5,.75,1):
 l=np.linalg.eigvalsh(g*V3+g*g*V4)[-1]; upper=max(h)+l; lower=4*v-D
 print('g',g,'lmax',l,'upper',upper,'next lower',lower,'gap',lower-upper)
 assert upper<lower
print('PASS')

```

## exact_output.txt

```text
graph dipole and lambda2 mult 4 0
graph dipole and lambda2 mult 2 3
graph dipole and lambda2 mult 4 0
graph dipole and lambda2 mult 3 - sqrt(5) 5
graph dipole and lambda2 mult 5 - sqrt(5) 0
Gram contraction Matrix([[0, 1152*sqrt(5)/125 + 576/25, 768*sqrt(5)/125 + 384/25, 0], [1152*sqrt(5)/125 + 576/25, 448/125, 64/25, 0], [768*sqrt(5)/125 + 384/25, 64/25, 192/125, 0], [0, 0, 0, 1344*sqrt(5)/125 + 672/25]])
trace M exact expression numerical 0.6571188010070014
trace enclosure 0.6571188010070015 0.6571188010070015
D upper 0.8719338784927434
rigorous 23-level separation > 3/40
PASS

```

## numerical_output.txt

```text
M eig [0.1273944 0.1273944 0.1273944 0.1374678 0.1374678] trace 0.6571188010070015
T Gram [0.00150152 0.00150152 0.00150152 0.00173288 0.16034848 0.16034848
 0.16034848 0.1698359 ]
norm V3,V4 0.050018561449663504 0.18579149882453447
v,h,D 1.1578822873269692 [2.73509025 2.73509025 2.73509025 2.73509025 2.63237643 2.63237643
 2.63237643 2.63237643] 0.869346020534703
g 0 lmax 0.0 upper 2.735090250017087 next lower 3.7621831287731737 gap 1.0270928787560867
g 0.25 lmax 0.021454978194300055 upper 2.756545228211387 next lower 3.7621831287731737 gap 1.0056379005617866
g 0.5 lmax 0.062130092720858815 upper 2.797220342737946 next lower 3.7621831287731737 gap 0.9649627860352279
g 0.75 lmax 0.12362105907133217 upper 2.8587113090884193 next lower 3.7621831287731737 gap 0.9034718196847544
g 1 lmax 0.20696132816362808 upper 2.942051578180715 next lower 3.7621831287731737 gap 0.8201315505924587
PASS

```
