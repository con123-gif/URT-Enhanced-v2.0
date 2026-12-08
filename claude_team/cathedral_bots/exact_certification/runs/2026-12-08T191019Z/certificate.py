"""NOV7 mixed neutral H3+ H5- scattering — exact geometry closure witness.
Run 2026-12-08T191019Z; conditional candidate, not promoted. No RH work.

PROVENANCE: NOV7 research_archive/2026-11-07_joint_interacting_native/
cathedral_constructed_joint_dynamics_2026_11_07.py blob
7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, verified by git hash-object.
STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00; RESEARCH_STATE
aff4ebd7e15b06b58411317ba87c669c79afe101; AGENTS
a45bff80c17a9ffcfe344ffd61366806e726226d; preceding exact worker REPORT
523dfa2dd6efdf5ffda47e76b343f9f3e790a36f. Seven requested Dec8
packages retrieved and report openings inspected. Energy sibling 175101Z
private checkpoint read (direct report path 404); source sibling 174603Z
and preceding exact 170852Z reviewed. Historical review incomplete.

HYPOTHESIS: canonical Lorentzian kinetic normalization, equal unit portal
gain, one clock pair, tree-level external 3+1 Minkowski kinematics.
No target inputs. Geometry prefix executed without Delta/eta assignments.
Mixed H3+ H5- <-> v_i+ v_j- and its conjugate preserve charge and clock
at both vertices. T_s,aij=sum_f Q_s,fa X_fi X_fj, X=RU, R=C Plinear.
Residue A_l,abij=sum_{q in l} T_3,aiq T_5,bjq.
Amplitude (4/N) sum_l A_l/(lambda_l+clockshift-t) using sibling
normalization. Charge signs distinguish legs; no identical-pair factor.

PROOF: B=RR^T=C(P_vertex,3+P_vertex,5)C^T follows from the portal
partial isometry (native dipole and quadrupole frames). Sum over internal
eigenspaces gives closure tensor C_abij=sum_fg Q3_fa Q5_gb X_fi X_gj B_fg.
Expanding squared Frobenius norm and contracting all external frames yields
sum_fg B_fg [(P3 Hadamard B) B (P5 Hadamard B)]_fg.
Exact incidence/spectral projectors in Q(sqrt(5)) evaluate it to
24/5+48 sqrt(5)/25 >0. Thus at least one mixed amplitude is a nonzero
rational function of t, since its leading 1/t coefficient is nonzero.
If such a channel is physically open and t varies over a nonempty
pole-free interval, integrated squared amplitude is strictly positive:
a nonzero rational function cannot vanish identically on an interval.
This exact lemma applies to the full external sum, NOT every individual
channel. The actual two lowest sourced blocks are tested numerically.
An initially guessed ideal pure 5 and pure 3 external closure was zero;
the actual stiffness blocks' portal images are not proportional to these
ideal Gram matrices. Full external closure removes that assumption.

COM cross sections with incoming/outgoing momenta p,q and total energy W:
sigma_f=(q/p)/(32 pi W^2*16) integral_-1^1 |M|^2 du;
sigma_r=(p/q)/(32 pi W^2*15) times the same integral.
Exact reciprocal identity 16 p^2 sigma_f=15 q^2 sigma_r.
Four chosen excess energies and 64/128 node convergence tested.
No measured inputs, no SI identification. On-shell numbers not interval
certified. No unique stationary preparation or population odds derived.

KINETIC EXTENSION: adding positive mixed reactions to previous full-sign
network cannot decrease rank; if each new column preserves E,Q then rank
remains n-2. For same finite bins and a positive feasible point, the
previous unique interior entropy maximizer and explicit attracting basin
therefore extend. Actual moving kernel integration and enlarged relaxation
test remain to be implemented. A separate attempted C5-equivariant
rotating-wave construction failed projected Hermiticity in all-five
stiffness blocks; C5 symmetry of full carrier was not demonstrated.
Do not infer stability of that branch. Failed script retained privately.
Next: derive mixed moving angular kernel, insert into both grids, test
relaxation and microcanonical connectivity with actual capacities; check
all branch pairs and interval support. No gate closure, CI, independent
review, or notification.

REPRODUCE:
git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py
OPENBLAS_NUM_THREADS=1 python certificate.py /tmp/nov7.py
numpy scipy sympy git required.

LOCAL STDOUT (executed certificate body):
exact closure norm squared 48*sqrt(5)/25 + 24/5
external Gram factor/residual 0.4041684743945347 0.23668357431890083
external Gram factor/residual 0.9834351378008379 0.7229965694329931
residue norm squared 1.0447528828548938e-05 rank 3
clock 9 18 masses 4.243845982730506 4.001278386358272 1.4151178065360037 1.5438302082873818
excess 0.01 sigma forward/reverse,t range 2.550769611267524e-13 7.554315359656174e-16 -16.428826642398594 -13.300646746010186
excess 0.1 sigma forward/reverse,t range 7.843417272288842e-14 2.278283070008807e-15 -20.63347730788462 -10.590258257453925
excess 1.0 sigma forward/reverse,t range 1.8968080226146282e-14 4.6104346166781984e-15 -41.832491490379695 -5.22449380698373
excess 4.0 sigma forward/reverse,t range 4.382038587121658e-15 2.712644110661385e-15 -109.52918655731617 -2.0023767163975634
PASS exact geometry witness and numerical scattering checks
"""
import sys, subprocess
from pathlib import Path
import numpy as np
import sympy as s
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
n={}; exec('\n'.join(l for l in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),n)
C=s.Matrix(n['C'].astype(int)); L=s.Matrix(n['Lface'].astype(int)); I=s.eye(20); Ph=I-C*(C.T*C).inv()*C.T; P3=Ph*(5*I-L)/2; P5=Ph*(L-3*I)/2
A=s.Matrix(n['Aico']); V=5*s.eye(12)-A; roots=[0,5-s.sqrt(5),6,5+s.sqrt(5)]
def proj(z):
 q=s.eye(12)
 for a in roots:
  if a!=z:q=q*(V-a*s.eye(12))/(z-a)
 return q.applyfunc(s.simplify)
F3=(C*proj(roots[1])*C.T).applyfunc(s.simplify); F5=C*proj(6)*C.T; B=F3+F5
D=P3.multiply_elementwise(B); E=P5.multiply_elementwise(B)
val=s.simplify(sum(B.multiply_elementwise(D*B*E)))
print('exact closure norm squared',val); assert val.is_positive
idx=[i for g in n['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]; K=(n['D']@n['D']+n['Cbridge'])[np.ix_(idx,idx)]; R=n['C']@n['Plinear']; w,U=eigh(K); X=R@U
assert np.linalg.norm(X@X.T-np.array(B,float))<1e-10
blocks=[]
for a in np.unique(w.round(9)):
 b=np.flatnonzero(abs(w-a)<1e-8)
 if np.linalg.norm(X[:,b])>1e-8:blocks.append(b)
l=np.array([w[b[0]] for b in blocks]); i,j=blocks[:2]; Q=[eigh(n[k])[1][:,-4:] for k in ('P3','P5')]; T=[np.einsum('fa,fi,fj->aij',q,X,X) for q in Q]
F5n=np.array(F5,float); F3n=np.array(F3,float)
for ids,F in [(i,F5n),(j,F3n)]:
 G=X[:,ids]@X[:,ids].T; c=np.trace(G)/np.trace(F); print('external Gram factor/residual',c,np.linalg.norm(G-c*F))
res=np.array([np.einsum('aik,bjk->abij',T[0][:,i][:,:,b],T[1][:,j][:,:,b]).ravel() for b in blocks]); gram=res@res.T
print('residue norm squared',np.sum(gram),'rank',np.linalg.matrix_rank(res,tol=1e-10)); assert np.linalg.norm(gram)>1e-10
N=n['N'];r=n['r'];theta=n['theta']; m=int(np.argmin(2-2*np.cos(theta-2*np.pi*np.arange(N)/N))); k=2*m%N
shift=lambda q,j: r*r*(2-2*np.cos(q*theta-2*np.pi*j/N))
M,H=np.sqrt(np.array([18.,16.])+shift(2,k)); a,b=np.sqrt(l[:2]+shift(1,m)); ell=l+shift(1,(k-m)%N)
def momentum(W,a,b):return np.sqrt((W*W-(a+b)**2)*(W*W-(a-b)**2))/(2*W)
def avg(W,num):
 p=momentum(W,M,H);q=momentum(W,a,b);u,v=leggauss(num); E1=(W*W+M*M-H*H)/(2*W);E3=(W*W+a*a-b*b)/(2*W);t=M*M+a*a-2*E1*E3+2*p*q*u
 assert t.max()<0; z=1/(ell[:,None]-t); amp=(4/N)**2*np.einsum('in,ij,jn->n',z,gram,z); assert amp.min()>0
 sigma=q/p*np.dot(v,amp)/(32*np.pi*W*W*16)
 reverse=p/q*np.dot(v,amp)/(32*np.pi*W*W*len(i)*len(j)); assert abs(sigma*16*p*p-reverse*len(i)*len(j)*q*q)<1e-14
 return sigma,reverse,t.min(),t.max()
print('clock',m,k,'masses',M,H,a,b)
for d in [.01,.1,1.,4.]:
 W=M+H+d; x=avg(W,64); y=avg(W,128); assert abs(x[0]-y[0])<1e-10*max(x[0],1e-20); print('excess',d,'sigma forward/reverse,t range',*y)
print('PASS exact geometry witness and numerical scattering checks')
