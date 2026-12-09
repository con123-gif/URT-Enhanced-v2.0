#!/usr/bin/env python3
"""Gauge pole 20261209T101703Z -- conditional compact interacting determinant ensemble.
Manager independent reproduction requested. Not a physical gate closure. No RH work.
Continuity: AGENTS blob a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE
dd68baf057d534da9f1b36a4f01bb2ca747f2c00, opening RESEARCH_STATE
3e308e61b16e9b270f3ad036d564d14143ebaafd, manager 090802Z CHECKPOINT.py
1aded23424a29a158047020f38d91add13a859eb and source_interactions 081401Z
56cdbe5f76b252c7865c6048fc1f7723bff16884 read. Prior gauge public blobs
3b8ae24742852803f6960513ed8de252bfefc157 (092401Z), 52c632b913c4f4501924497d095eb7e8403861e3
(082409Z) and private 092401Z ZIP recovered. Those runs read all seven specified
Dec8 packages; this run reused the original arrays, not a fresh full import or
reread of all seven packages. Attempted 071951Z path 404. Not exhaustive history/CI.
Source original research_archive/2026-11-17_q161_thermodynamic_photon/
Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py SHA256
fccc08219b0780a0b2185b440224e19c3faab819a247b9047c667b039f386366.
Reproduce: decode the BEGIN_BUNDLE base64 ZIP in prior 092401Z/REPORT_AND_BUNDLE.txt
and copy its native.npz next to this file, or run its load.py from original checkout.
native.npz SHA256 2647f3feafcc8e20bf5d50421ec1855612d9d416c1ccdd12aed2074e96d6e5e4.
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u certificate.py
Python NumPy SciPy. Exact executed computation below; report and stdout at end.
"""
import numpy as np
from itertools import product
from pathlib import Path
from scipy.optimize import minimize
from scipy.linalg import null_space
z=np.load(Path(__file__).with_name('native.npz'))
D,F,B,g5,r,M,e=[z[x] for x in ('D','F','B','g5','r','M','e')]
assert len(e)==888
qms=[(1.,6),(2/3,18),(1/3,18)];k=1/256
mm=(k*e)**2;_,ix=np.unique(np.round(mm,13),return_inverse=True);w=np.bincount(ix);m=np.bincount(ix,weights=mm)/w
T=g5@F;assert np.max(abs(g5@B-T.conj().transpose(0,2,1)))<1e-12
shape=(2,2,2,2);sites=np.array(list(product(*(range(n) for n in shape))));V=len(sites);L=11*V;N=4*V
x=np.repeat(np.arange(V),11);l=np.tile(np.arange(11),V);y0=sites[x]+D[l];sg=(-1.)**(y0[:,0]//shape[0]);y=np.ravel_multi_index((y0%shape).T,shape)
a=4*x[:,None,None]+np.arange(4)[None,:,None];b=4*y[:,None,None]+np.arange(4)[None,None,:];t=sg[:,None,None]*T[l];base=np.kron(np.eye(V),(3*r+1-M)*g5).astype(complex)
G=np.zeros((L,V));G[np.arange(L),x]=1;G[np.arange(L),y]-=1
C=[];phase=[]
for i,j in [(0,1),(0,2),(1,2)]:
 A=np.arange(V)*11+i;B0=y[A]*11+j;C0=y[np.arange(V)*11+j]*11+i;D0=np.arange(V)*11+j
 c=np.zeros((V,L));rows=np.arange(V)
 for v,s in [(A,1),(B0,1),(C0,-1),(D0,-1)]:np.add.at(c,(rows,v),s)
 assert np.max(abs(c@G))==0;C.append(c);phase.append(np.exp(-2j*np.pi*sites[:,i+1]/shape[i+1])/np.sqrt(V))
def matrices(A):
 H=[]
 for q,c in qms:
  h=base.copy();u=t*np.exp(1j*q*A[:,None,None]);np.add.at(h,(a,b),u);np.add.at(h,(b,a),u.conj());H.append(h)
 return H
def val(H,full=False):
 ms,ws=(mm,np.ones(888)) if full else (m,w);s=0.
 for h,(_,c) in zip(H,qms):
  E=np.linalg.eigvalsh(h);s-=.5*c*np.sum(np.log(E[:,None]**2+ms)@ws)
 return s
def vg(A):
 s=0.;g=np.zeros(L)
 for h,(q,c) in zip(matrices(A),qms):
  E,U=np.linalg.eigh(h);den=E[:,None]**2+m;s-=.5*c*np.sum(np.log(den)@w);R=(U*(E*((1/den)@w)))@U.conj().T
  g-=2*c*np.sum((R[b,a]*t*np.exp(1j*q*A[:,None,None])*1j*q).real,axis=(1,2))
 return s,g
def obs(A):return np.array([p@np.exp(1j*(c@A)) for p,c in zip(phase,C)])
def delta(H,A,j,u):
 K=[]
 for h,(q,c) in zip(H,qms):
  h1=h.copy();du=t[j]*np.exp(1j*q*A[j])*np.expm1(1j*q*u);np.add.at(h1,(a[j],b[j]),du);np.add.at(h1,(b[j],a[j]),du.conj());K.append(h1)
 return K
rng=np.random.default_rng(12)
curved=np.r_[np.full(3,3*np.pi/4),[-np.pi/4,np.pi/2,np.pi/2,5*np.pi/4,np.pi/2,5*np.pi/4,5*np.pi/4,2*np.pi]]
toron=D@(3*np.pi/(2*np.array(shape))*np.array([0,1,1,1]));starts=[np.tile(curved,V),np.tile(toron,V),rng.uniform(-3*np.pi,3*np.pi,L)]
A=starts[0]+rng.normal(0,.2,L);d=rng.normal(size=L);d/=np.linalg.norm(d);eps=1e-5;s,g=vg(A)
fd=(vg(A+eps*d)[0]-vg(A-eps*d)[0])/(2*eps);assert abs(fd-g@d)<.002;assert np.max(abs(G.T@g))<1e-7
H=matrices(A);assert abs(val(H,True)-s)<1e-6;assert max(np.linalg.norm(h-h.conj().T) for h in H)<1e-10
A2=A.copy();A2[7]+=.41;assert max(np.linalg.norm(h-h1) for h,h1 in zip(delta(H,A,7,.41),matrices(A2)))<1e-12
assert abs(val(matrices(A+G@rng.normal(size=V)))-s)<1e-6
p=2*np.pi*np.array(list(product(*(range(n) for n in shape))),float)/shape;p[:,0]+=np.pi/shape[0]
for h,(q,c) in zip(matrices(starts[1]),qms):
 ep=np.exp(1j*(p@D.T+q*toron));hp=g5@((3*r+1-M)*np.eye(4)+np.einsum('pj,jab->pab',ep,F)+np.einsum('pj,jab->pab',ep.conj(),B));assert np.max(abs(np.linalg.eigvalsh(h)-np.sort(np.linalg.eigvalsh(hp).ravel())))<1e-10
print('gradient/ward/dense/full masses/Bloch/update/gauge checks passed',flush=True)
sols=[]
for name,A in zip(['curved','toron','random'],starts):
 A=A+rng.normal(0,.015,L);s=vg(A)[0];res=minimize(vg,A,jac=True,method='L-BFGS-B',options={'maxiter':300,'gtol':1e-6,'ftol':1e-14});sols.append(res)
 print('minimum',name,'initial',s,'final',res.fun,'grad',np.linalg.norm(res.jac),'iterations',res.nit,flush=True)
res=min(sols,key=lambda x:x.fun);A=res.x;U=null_space(G.T);eps=1e-4
J=U.T@np.column_stack([(vg(A+eps*d)[1]-vg(A-eps*d)[1])/(2*eps) for d in U.T]);assert np.linalg.norm(J-J.T)/np.linalg.norm(J)<1e-6
J=(J+J.T)/2;ev=np.linalg.eigvalsh(J);print('quotient inertia',sum(ev>1e-6),sum(ev<-1e-6),'min',ev[0],'max',ev[-1],flush=True)
for c in C:print('square W mean',np.mean(np.exp(1j*c@A)),flush=True)
assert ev[0]>0
pred=[]
for c,p in zip(C,phase):
 d=(p*np.exp(1j*c@A)*1j)@c@U;pred.append(np.vdot(d,np.linalg.solve(J,d)).real)
pred=np.array(pred);print('Gaussian connected square structure',pred,flush=True)
for seed in (120,121):
 rng=np.random.default_rng(seed);A1=A.copy();H=matrices(A1);s=val(H);X=[];acc=np.zeros(3,int);tot=np.zeros(3,int);scale=1/np.sqrt(np.median(ev));chol=np.linalg.cholesky(J)
 for sweep in range(16):
  for j in rng.permutation(L):
   u=rng.normal(0,2*scale);K=delta(H,A1,j,u);ss=val(K);tot[0]+=1
   if np.log(rng.random())<s-ss:A1[j]+=u;H=K;s=ss;acc[0]+=1
  d=U@np.linalg.solve(chol.T,rng.normal(size=len(J)))*(.8/np.sqrt(len(J)));A2=A1+d;K=matrices(A2);ss=val(K);tot[1]+=1
  if np.log(rng.random())<s-ss:A1=A2;H=K;s=ss;acc[1]+=1
  j=rng.integers(4);u=rng.uniform(-3*np.pi,3*np.pi)/shape[j];A2=A1+np.tile(D[:,j]*u,V);K=matrices(A2);ss=val(K);tot[2]+=1
  if np.log(rng.random())<s-ss:A1=A2;H=K;s=ss;acc[2]+=1
  assert abs(val(matrices(A1))-s)<1e-6
  if sweep>=4:X.append(obs(A1))
 X=np.array(X);var=np.mean(abs(X-X.mean(axis=0))**2,axis=0);print('chain',seed,'acceptance',acc/tot,'N',len(X),'connected',var,'ratio to Gaussian',var/pred,'halves',[np.var(z,axis=0).tolist() for z in np.array_split(X,2)],flush=True)
print('all reached assertions passed',flush=True)
# Second route: global preconditioned Hamiltonian Monte Carlo on the gauge quotient.
# Kinetic metric is proposal-only; target action unchanged. Coordinates unwrapped,
# observables and transition projected to the compact quotient torus.
P=U@np.linalg.solve(np.linalg.cholesky(J).T,np.eye(len(J)))
for seed in (240,241):
 rng=np.random.default_rng(seed);A1=A.copy();s,g=vg(A1);X=[];acc=0;de=[]
 for it in range(224):
  v=rng.normal(size=len(J));v0=v.copy();a1=A1.copy();f=s;gg=g.copy();step=.17;steps=int(rng.integers(7,15))
  v-=step/2*(P.T@gg)
  for j in range(steps):
   a1+=step*(P@v);f,gg=vg(a1);v-=step*(P.T@gg)*(0.5 if j==steps-1 else 1.)
  dh=f-s+(v@v-v0@v0)/2;de.append(dh)
  if np.log(rng.random())<-dh:A1=a1;s=f;g=gg;acc+=1
  if it>=32:X.append(obs(A1))
 X=np.array(X);var=np.mean(abs(X-X.mean(axis=0))**2,axis=0);lag1=np.real(np.sum((X[1:]-X.mean(axis=0))*np.conj(X[:-1]-X.mean(axis=0)),axis=0))/np.sum(abs(X-X.mean(axis=0))**2,axis=0)
 print('HMC',seed,'accept',acc/224,'N',len(X),'connected',var,'ratio',var/pred,'lag1',lag1,'halves',[np.var(z,axis=0).tolist() for z in np.array_split(X,2)],'median abs dH',np.median(abs(np.array(de))),flush=True)
print('HMC completed',flush=True)

REPORT=r"""
# Compact interacting Wilson ensemble, preconditioned HMC
Candidate for manager independent review. No fitted constants, measured inputs,
Delta, target insertion, determinant divisor or changed original action.
Inherited k=1/256 is a diagnostic, not a derived scale. 43 numerical squared mass
groups, spread ~5.12e-17, all 888 native modes included with multiplicity.
The tiny 2^4 volume is selected for full matrix computational feasibility.
No bare action; determinant-only Haar ensemble, conditional on physical measure.

For each link A of period 6pi and q in {1,2/3,1/3}, c=(6,18,18), original
Hermitian gamma5 Wilson H_q(A), spatial periodic, temporal antiperiodic:
S=-1/2 sum_(q,m) c_q log det(H_q^2+(k e_m)^2 I).
Analytic differential dS=-sum c Re Tr[H(H^2+mu^2)^(-1) dH].
Full spectrum evaluated directly; compression checked against all 888 masses
at control configuration. Bloch vs dense spectrum, exact square conservation,
gradient Ward, gauge shift, Hermiticity, link update and FD checked.
Three full 176-link starts (perturbed curved, toron, random), first two
descend to near-identical action and locally flat spatial squares. Random
higher and not converged. Best quotient Hessian (central differences of analytic
gradient) 161 positive eigenvalues, min 15.0325. Gradient residual .00848 absolute;
not certified stationary or globally minimizing. Not all minima tested for stability.

Integer charge-one square currents C satisfy CG=0, with G site-link incidence.
For spatial i<j, W_x=exp(i C_x A), O=V^(-1/2) sum exp(-2pi i x_i/n_i) W_x.
Connected structure factor E|O-E O|^2 is gauge invariant and nonlinear.
Gaussian prediction dO J^-1 dO* on quotient, all three .00041846. This is
Nyquist-momentum structure factor, NOT Coulomb pole or alpha.

A: Local and correlated random-walk Metropolis with toron proposals, symmetric
increments and min(1,exp(-Delta S)) establish detailed balance for declared
compressed action against compact Haar. Direct reassembly checked each sweep.
Two 16-sweep chains, 12 retained. No toron moves accepted, poor mixing.
B: Gauge quotient HMC. U spans ker G^T orthonormally; J=L L^T positive,
P=U L^-T. In whitened coordinates standard Gaussian momentum, force -P^T grad S.
Reversible volume-preserving leapfrog plus Metropolis correction preserves
compressed Haar target on quotient torus; periodic gauge-invariant potential
allows projection from covering coordinates. Preconditioner proposal-only,
not new physical kinetic law. Step .17, independent trajectory length 7..14,
seeds and counts chosen numerically. Two 224-trajectory chains, 192 retained.
Acceptance .987/.964; first observable ratio to Gaussian ~.95 both, others
.775-1.170. Lag-one correlations mostly negative; both chains start near same
saddle and halves vary. No global sector mixing or precision convergence
certificate, no independent CI. Preliminary within visited region only.
No physical pole or electromagnetic gate closure. Next: numerical replica
exchange, target replica exactly S, not fitted; global symmetry moves; larger
volumes with efficient force, matched conserved low-momentum loops and
oblique physical frame before pole identification. Manager replay requested.
No changes to prior research or schedules.

Exact local stdout (last digits platform-dependent):
gradient/ward/dense/full masses/Bloch/update/gauge checks passed
minimum curved initial -1602037.0698947618 final -1605201.5857448233 grad 0.0096417838964035 iterations 201
minimum toron initial -1602292.3262161638 final -1605201.5857451307 grad 0.008482308760590413 iterations 252
minimum random initial -1098626.190533955 final -1533118.8254052554 grad 2.6826065035360864 iterations 300
quotient inertia 161 0 min 15.03250451745205 max 13169.301409230926
square W mean (0.9999999999999619+2.2003004293910536e-22j)
square W mean (0.9999999999999722+2.77559503284464e-17j)
square W mean (0.9999999999999911+5.551124387548643e-17j)
Gaussian connected square structure [0.00041846 0.00041846 0.00041846]
chain 120 acceptance [0.42329545 0.625      0.        ] N 12 connected [0.00039128 0.00025968 0.00035792] ratio to Gaussian [0.93506219 0.62057433 0.85533679] halves [[0.0003880914385583395, 0.000304153928304168, 7.948866169047983e-05], [0.00038222783779972555, 0.00019773095573053109, 0.0005182633757014194]]
chain 121 acceptance [0.4350142 0.75      0.       ] N 12 connected [8.43248057e-05 6.65159092e-05 4.05972690e-04] ratio to Gaussian [0.20151288 0.15895456 0.97016205] halves [[5.641622832271761e-05, 4.8930844274616805e-05, 0.0005079189601001783], [0.00010737489591100976, 5.1064101443568136e-05, 6.507732950012289e-05]]
all reached assertions passed
HMC 240 accept 0.9866071428571429 N 192 connected [0.0003978  0.00032438 0.00040728] ratio [0.95062869 0.77518489 0.97328466] lag1 [-0.13301303 -0.16326559 -0.19339882] halves [[0.0004859507495674372, 0.0003197265231431275, 0.00046578551378539343], [0.0003094871477165335, 0.0003230864593616163, 0.00034860992888007696]] median abs dH 0.05894381966588469
HMC 241 accept 0.9642857142857143 N 192 connected [0.00039806 0.0003712  0.00048952] ratio [0.95125682 0.88706354 1.16982398] lag1 [-0.16973597  0.10517478 -0.22292351] halves [[0.0003185130423015749, 0.0003848047148194016, 0.0005252803474212541], [0.00047727426265163235, 0.0003568834566309146, 0.00044226945286816773]] median abs dH 0.055021331891914826
HMC completed
"""
