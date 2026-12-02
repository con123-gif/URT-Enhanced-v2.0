# PA25 — independent audit of M25 and a non-Abelian cusp-control discriminator
2026-12-02 UTC. Independent audit lane. Read AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md through P-M25, AUDIT_PA24.md and current user corrections. Earlier unrelated Cathedral gates/queues, full historical transcripts and specialist separate notes not exhaustively retrieved. Prior PA24 bound accepted in its stated collar-only variational scope: a strictly positive same-winding trial suffices, not BVP uniqueness or full-surface extension. No previous file, workflow, schedule or gate changed.

## M25 independent audit

Positive mixed cyclic words with strict lexicographic inequality against every nontrivial rotation are primitive in the free group (a proper power would be cyclically periodic); free-group cyclically reduced conjugacy is exactly cyclic rotation. The inverse has negative letters and is outside the selected oriented set. At fixed finite marked library, Gaussian integration gives exp(-Sigma² DeltaL²/2) cos(K DeltaL + Delta h dot theta); uniform torus averaging is Kronecker delta on homology differences. Fourier degrees are at most 12 per component for this library, hence a 14-point grid suffices. All limits are finite-library, not uniform as library grows. The inverse-oriented real trace is not the same as the selected sum. Parabolic and identity terms, repetitions and missing primitive classes cannot simply be discarded; no physical apparatus or full wave trace measured. The exact rational controls match curvature/topology but not detailed length density.

Independently recomputed all 1375 words, 78 homologies and four geometry matrices with exact integer products and rational denominators: 412 base trace groups, 1962 base equal-trace pairs, 559 equal-homology pairs, 495 surviving all controls; 494 reversal pairs. B0,Bg for the four geometries respectively (2.3488968661770526,1.1160337580719588), (1.0714445611010788,1.0714445611010788), (1.0811667574197128,1.0811667574197128), (1.106573166023553,1.106573166023553). Independently expanded the symbolic SL2 trace equality AABABBAABBAB / AABABBABAABB, difference exactly zero for diagonal A and arbitrary B. M25 accepted in stated finite scope. Manager Gaussian quadrature and shuffle receipts read, not rerun.

## New physical control: a flat connection can remove the cusp continuum without changing geometry

Let X be the same complete once-punctured torus, curvature -1/R², with free generators a,b and cusp peripheral loop [a,b] or inverse. Independently prepare a d-component complex wave with flat unitary connection represented by arbitrary U,V in U(d); no zeta weights. Such representation exists since the group is free. The bundle wave u_tt+c² D*D u=0 has positive conserved energy (||u_t||²+c²||Du||²)/2 under static connection and metric by self-adjointness. No dynamic gauge-field work modeled. On the cusp y>=Y, x mod 1, ds²=R²(dx²+dy²)/y², diagonalize the unitary cusp monodromy C=UVU*V* with eigenvalues exp(2pi i alpha_j). The inverse convention changes alpha signs only. In a parallel gauge, u(x+1,y)=C u(x,y); separate x into exp(2pi i(n+alpha_j)x). Set r=log(y/Y), u=e^(r/2) v in each channel (up to constant norm factor). The dimensionless operator R² D*D becomes
  -d²/dr² + 1/4 + (2pi Y(n+alpha_j))² exp(2r).
This follows directly from -y² d_y² = -d_r²+d_r and the cusp measure exp(-r)dr. The physical squared frequency is c²/R² times this eigenvalue. If delta=min_j dist(alpha_j,Z)>0, every cusp channel has potential >=1/4+(2pi Y delta)² exp(2r); for a bounded quadratic-form norm the L² mass beyond r=L is bounded by (2pi Y delta)^(-2)exp(-2L) times dimensionless gradient energy, directly also by transverse Fourier Poincare in the original coordinates. Rellich compactness on each truncated compact core plus this uniform tail estimate gives compact form embedding and compact resolvent for the entire surface. If C has an invariant vector, that vector's n=0 channel yields Weyl sequences supported arbitrarily far out, so the essential spectrum contains [1/4,infinity). Below 1/4 there may be discrete eigenvalues; no lower bound of 1/4 for the full operator asserted. The scalar U(1) twist necessarily has C=1, including arbitrary independent homology phases, so cannot remove this continuum on the one-cusp torus. Rank two already can. This is established spectral theory, independently derived here, not a literature priority claim; corroboration: https://link.springer.com/article/10.1007/s40993-024-00565-y Corollary 5.10.

Consequence for M25: non-Abelian static twists give a way to measure discrete spectral sums without continuum subtraction, but parabolic terms still exist, and the measured spectrum changes with the twist. They do NOT recover the original modular scattering coefficient or remove its cusp while retaining the zeta response. A further central U(1) twist multiplies U,V by scalar phases without changing C, so homology filtering can coexist with compact resolvent. No complete twisted trace extraction claimed. A pulse into the cusp below the local barrier reflects at a phase-dependent depth; geometrical optics turning point r_t=log(sqrt((omega R/c)^2-1/4)/(2pi Y |n+alpha_j|)) when positive and a WKB regime exists; exact operator is above, not a claim of exact reflection time. A laboratory implementation needs calibrated reciprocal or synthetic unitary mode converters, matched metric, energy flux and a sufficiently long cusp; finite truncations reflect even scalar waves.

## Distinguishing order, not merely homology

A flat U(1) connection weights any word solely by homology. A noncommuting rank-two SU(2) connection still cannot distinguish a word from letter-order reversal by character: diagonalize U, and if V has nonzero offdiagonals, choose a diagonal invertible S with S11/S22=V21/V12. Then S U S^-1=U^T and S V S^-1=V^T (if V diagonal use S=I). For SU(2) both offdiagonals vanish together or neither does. Taking traces after transpose gives tr W=tr reverse(W), including inverse letters. This is not a statement about open-path polarization. Rank three can break this obstruction with no imposed spectral target.

Explicit independent SU(3) controls: U cycles three coordinates, V=diag(z,w,(zw)^-1), z=(3+4i)/5,w=(5+12i)/13. These are unitary determinant-one rational complex matrices. C diagonal with ratios of adjacent V entries, none equal 1. Alpha=(-.48233428,-.03958342416,-.47808230), modulo integers; smallest distance .03958342416. The reversal pair AABABBB and AABBBAB has equal base trace 75 (and equal length in the real symmetric geometric model) and equal homology (3,4). Its two SU3 traces are (22463+286824i)/274625 and (256319+157368i)/274625 respectively, exact SymPy check. Real parts differ, so inverse-orientation summation does not erase that character difference. The closed-loop parallel transport trace is gauge invariant, and in a twisted orbital contribution the character is the weight; a full trace still sums coincident contributions and does not automatically identify individual paths. Additional calibrated mode/path measurements or linearly independent variation of weights are required. No claim that SU3 removes all structural length multiplicities or encodes prime periods.

Executed all 494 reversal pair comparisons using the exact cyclic SU3 gauge: 131 complex differences above 1e-9, 97 real differences; exact pair above certifies one. Four independent seeded random SU2 gauges had zero differences above 1e-9 (max 1.04e-15) although all cusp phase gaps nonzero. Four random SU3 gauges split all 494 complex characters above 1e-9; these finite controls are not a theorem of generic identifiability. Random matrices are explicitly independent gauge controls, not a surrogate Cathedral operator. No fitting, prime amplitudes or RH frequencies.

## Executed native channel experiment (not full surface or laboratory)

Finite difference on r in [0,L] with Dirichlet ends, Y=1. Compare alpha=0, explicit minimum gap alpha=.03958342416, and .2. 18 tridiagonal eigenvalue computations (3 phases, 3 lengths L=4,6,8, 2 meshes .01,.005), each lowest three eigenvalues. At L=8 fine grid:
 alpha=0: .40421252,.86684948,1.63790911; finite box formula 1/4+(j pi/L)² agrees within .0002 at every L.
 alpha=.03958342416: 2.70521864,7.38924961,13.51565369; max change L=6 to 8 <1e-4.
 alpha=.2: 11.53511417,25.5768069,41.97111037; max change L=6 to 8 <1e-4.
All mesh changes <.01. These are eigenvalues of the truncated cusp with an artificial Dirichlet inner wall, not full-surface eigenvalues; they are controls for confinement only. Three generic physical-y power potential controls (not actual hyperbolic operator) replace exp(2r) by exp(p r), p=.5,1,2. At L=8 fine grid lowest values .79564091,1.3486107,2.70521864; confinement is not unique to hyperbolic exponent. Local sandbox Python/NumPy/SciPy/SymPy, assertions passed, no CI claim. The exact compactness proof does not rely on discretization.

Reproduction (run in Python; contains the independently executed operations, with compact formatting):
~~~python
import itertools,math
from fractions import Fraction as F
from collections import Counter,defaultdict
import numpy as np
import sympy as s
from scipy.linalg import eigh_tridiagonal
def words(N):
 for n in range(2,N+1):
  for w in itertools.product(range(2),repeat=n):
   if 0<sum(w)<n and all(w<w[j:]+w[:j] for j in range(1,n)):yield w
def mul(a,b):
 x,y,z,t=a;u,v,w,k=b
 return x*u+y*w,x*v+y*k,z*u+t*w,z*v+t*k
def rat(l,q):
 C=(l*l+1)/(l*l-1);D=2*l/(l*l-1)
 return (l,0,0,1/l),(C*q,D,D,C/q)
def traces(ws,pair):
 den=[math.lcm(*(F(x).denominator for x in a)) for a in pair]
 mats=[tuple(int(x*d) for x in a) for a,d in zip(pair,den)]
 assert all(a[0]*a[3]-a[1]*a[2]==d*d for a,d in zip(mats,den))
 out=[]
 for w in ws:
  a=(1,0,0,1)
  for j in w:a=mul(a,mats[j])
  out.append(F(a[0]+a[3],den[0]**(len(w)-sum(w))*den[1]**sum(w)))
 return out
ws=list(words(13));hom=[(len(w)-sum(w),sum(w)) for w in ws]
T=[traces(ws,p) for p in [((2,1,1,1),(2,-1,-1,1)),rat(F(5,2),F(4,5)),rat(F(8,3),F(3,4)),rat(F(13,5),F(5,8))]]
pairs=lambda keys:sum(v*(v-1)//2 for v in Counter(keys).values())
print(len(ws),len(set(hom)),len(set(T[0])),pairs(T[0]),pairs(zip(T[0],hom)),pairs(zip(*T,hom)))
def power(keys,a):
 c=defaultdict(float)
 for k,x in zip(keys,a):c[k]+=x
 return sum(v*v for v in c.values())/(a@a)
for ts in T:
 L=2*np.arccosh(np.array(ts,dtype=float)/2);a=L/(2*np.sinh(L/2))
 print(power(ts,a),power(zip(ts,hom),a))
l,b,c,d,e=s.symbols('l b c d e');gA=s.diag(l,1/l);gB=s.Matrix([[b,c],[d,e]])
def gt(w):
 M=s.eye(2)
 for x in w:M=(M*(gA if x=='A' else gB)).applyfunc(s.expand)
 return s.expand(s.trace(M))
assert s.expand(gt('AABABBAABBAB')-gt('AABABBABAABB'))==0
rev=lambda w:min(w[::-1][j:]+w[::-1][:j] for j in range(len(w)))
idx={w:i for i,w in enumerate(ws)}
rp=[(i,idx[rev(w)]) for i,w in enumerate(ws) if w<rev(w)]
print(len(rp))
def ut(A,B):
 out=[]
 for w in ws:
  M=np.eye(len(A),dtype=complex)
  for j in w:M=M@(A if j==0 else B)
  out.append(np.trace(M))
 return np.array(out)
A=np.roll(np.eye(3),1,axis=0).astype(complex)
z1=(3+4j)/5;z2=(5+12j)/13;B=np.diag([z1,z2,1/(z1*z2)])
C=A@B@A.conj().T@B.conj().T;alpha=min(abs(np.angle(np.diag(C)))/(2*np.pi))
tt=ut(A,B);diff=np.array([tt[i]-tt[j] for i,j in rp])
print('cusp phases',np.angle(np.diag(C))/(2*np.pi),'split counts',sum(abs(diff)>1e-9),sum(abs(diff.real)>1e-9))
AA=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
zz=(3+4*s.I)/5;ww=(5+12*s.I)/13;BB=s.diag(zz,ww,s.simplify(1/(zz*ww)))
def st(w):
 M=s.eye(3)
 for x in w:M=(M*(AA if x=='A' else BB)).applyfunc(s.expand)
 return s.expand(s.trace(M))
d=s.expand(st("AABABBB")-st("AABBBAB"));print(st("AABABBB"),st("AABBBAB"),d)
assert s.re(d)!=0
assert all(s.simplify(x-1)!=0 for x in (AA*BB*AA.T*BB.conjugate().T).diagonal())
rng=np.random.default_rng(20261202)
def haar(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q,R=np.linalg.qr(z);Q=Q@np.diag(np.diag(R)/abs(np.diag(R)));Q[:,0]/=np.linalg.det(Q);return Q
for n in [2,3]:
 for j in range(4):
  U,V=haar(n),haar(n);c=U@V@U.conj().T@V.conj().T;tt=ut(U,V)
  dif=np.array([abs(tt[i]-tt[j]) for i,j in rp])
  print(n,j,min(abs(np.angle(np.linalg.eigvals(c)))/(2*np.pi)),np.max(dif),sum(dif>1e-9))
  if n==2:assert np.max(dif)<1e-10
  else:assert sum(dif>1e-9)>400
def eig(a,L,h,p=2):
 n=round(L/h);h=L/n;r=h*np.arange(1,n);V=.25+(2*np.pi*a)**2*np.exp(p*r)
 return eigh_tridiagonal(2/h**2+V,np.full(n-2,-1/h**2),select='i',select_range=(0,2),lapack_driver='stebz')[0]
for a in [0,alpha,.2]:
 for L in [4,6,8]:
  x,y=eig(a,L,.01),eig(a,L,.005)
  print(a,L,y,max(abs(x-y)))
  assert max(abs(x-y))<.01
  if a==0:assert max(abs(y-(.25+(np.pi*np.arange(1,4)/L)**2)))<2e-4
for a in [alpha,.2]:assert max(abs(eig(a,6,.005)-eig(a,8,.005)))<1e-4
for p in [.5,1,2]:print(p,eig(alpha,8,.005,p))
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped compactness, exact gauge character example and finite checks. P1 OPEN. This is a control route and known spectral mechanism, not evidence that RH is a physical law and not a substantial discovery notification. Manager handoff: use non-Abelian twists only as deliberately changed observable/controlled comparison; cusp continuum absence does not preserve original scalar scattering. Next distinct audit: verify parabolic subtraction and whether a homology-resolved trace difference cancels cusp-local terms without canceling target geodesic signal. No competing queue edits.
