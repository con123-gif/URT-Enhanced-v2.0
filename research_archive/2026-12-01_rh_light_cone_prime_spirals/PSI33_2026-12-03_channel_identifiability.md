# PSI33 — 2026-12-03 — exact many-channel escape/return non-identifiability

Preflight: root AGENTS.md, BOARD P-M39 (latest retrieved section; spiral lane many-channel joint escape/return), continuity 61459cfd, protocol ca67d897, state 9ae17501, log f75c47f2, owned SPIRAL_INTERACTIONS.md (retrieved tail PSI21), conversation PSI29/31/32 receipts. PSI29 deals with commensurate circulation and weak symmetry breaking, PSI31 band-edge confinement, PSI32 bulk vs local survival. Here the question is whether a complete central return history identifies independently resolved outgoing channel distributions. Later auxiliary files not exhaustively retrieved, no claim of novelty. No dedicated AGENTS (404). No changes to board, existing notes, gates or workflows. Standard invariant-subspace reductions in continuous-time quantum walks are known (Novo et al., https://arxiv.org/abs/1412.7209; weighted-tree examples https://doi.org/10.1007/s11128-026-05111-6, abstract/excerpts checked). This is a scoped physical discriminator, not a new fundamental law.

## Exact prediction

An autonomous conservative coupled-mode network has central complex amplitude a, groups k of m_k independent chains b_{kj,n}, identical intragroup onsite angular frequency Omega_k and hopping J_k, distinct possible intergroup dispersion. Centre frequency Omega_0 and real interface couplings g_{kj}. i dpsi/dt = H psi with real symmetric H and initial a=1, all b=0. Units: H in inverse time, t in time, amplitudes normalized to unit wave action. Quantum one-excitation interpretation energy hbar psi*Hpsi; classical complex Hamiltonian model conserves psi*Hpsi and action separately. This is a reduced lossless coupled-mode description, not an exact arbitrary mechanical wave equation. Positive frequencies in test ensure positive H by diagonal dominance. No drive, arithmetic labels, log clock, zeta amplitudes or phi.

Define G_k = sqrt(sum_j g_{kj}^2)>0 and u_{kj}=g_{kj}/G_k. Set B_{k,n}=sum_j u_{kj} b_{kj,n}. Complete u to an orthogonal basis in each group. Because the identical chain operator acts as identity on channel index, all perpendicular combinations evolve homogeneously, with zero initial data, hence vanish identically. Thus b_{kj,n}=u_{kj} B_{k,n} for all t, and the exact reduced network is one chain per group coupled by G_k to a. The entire central complex return A(t)=a(t) (not merely intensity), its Fourier spectral measure and all group-aggregated occupation and bond currents are identical for every redistribution of g with fixed G_k. This holds for finite chains and bounded semi-infinite chains by unitary evolution, including reflections and signed interference. Also follows from central resolvent [z-Omega_0-sum_k G_k^2 <1|(z-H_k)^(-1)|1>]^-1. No assumption of Markov escape or random phase.

Detector cut between sites ell and ell+1: P_{kj}(t)=sum_{n>ell}|b_{kj,n}|^2, j_{kj}(t)=2J_k Im(conj(b_{kj,ell+1}) b_{kj,ell}). Continuity dP/dt=j holds with closed far boundary (and in square-summable infinite chain by summability). Hence P_{kj}=u_{kj}^2 P_k, j_{kj}=u_{kj}^2 j_k and integral_0^t j_{kj}=P_{kj}. Current may be negative, so P is occupation beyond the cut, not a first-passage or absorbing detection probability. Likewise a normalized positive occupation conditional on being beyond the cut has joint branch probability u_{kj}^2 P_k/sum_h P_h when denominator positive. Within a group all relative signed interference and time-frequency behaviour share the same scalar amplitude; changing weights reshuffles the branch action without modifying any central measurement. One may use arbitrary uniform, power-law or random u. Even the number of identical parallel branches can vary without changing return, at fixed G. This is an exact obstruction to inferring prime-selective microscopic branching from a central log-frequency or critical-energy signal alone, within this family; it is not an obstruction to all RH-inspired physical systems. We do not derive a logarithmic spectrum in this model.

Falsifiable lab protocol: prepare only the central resonator; independently calibrate isolated chain dispersion and junction coupling from two-resonator splitting (2|g| for degenerate pair); redistribute couplers among equivalent waveguides keeping sum of squares fixed. Measure complex central field, action on each side of a fixed bond, and phase-sensitive bond current using calibrated complex amplitudes. Compare branch-resolved fractions with g^2/G^2 and total return with original. Detune one chain to break equivalence and repeat. If losses, dispersion mismatch, nonlinear response or detector loading are present, measure separately; theorem does not cover them. No physical laboratory execution.

## Executed local certificate

Python/NumPy/SciPy sparse expm_multiply, OPENBLAS_NUM_THREADS=1, all 11 propagations completed: eight redistributions (uniform, power exponent 1.2, five random lognormal, concentrated), repeated power control, longer chain and finer time grid, single-chain detuning. Group parameters (Omega,J,G,m): (5,1,.55,3), (5.6,.75,.65,5), (4.4,.6,.45,7); central 5.1. These are investigator-selected dimensionless calibrations, not fits. 48 sites per chain, cut after 6, t=0..12, dt=.025; refinement 72 sites and dt=.0125. Maximum difference across equivalent preparations in central complex return or group cut occupation or group flux: 2.0666952674754616e-14. Maximum within-group factorization residual across occupations, fluxes and whole-lead action: 5.551115123125783e-16. Max norm residual 1.587618925213974e-14; absolute energy residual 8.615330671091215e-14. Max trapezoid integrated-current vs direct cut occupation 1.14497002502989e-5. Group 0 at t=12: uniform [.11014357,.11014357,.11014357], power [.26202534,.04964452,.01876084], first random [.00093530,.24860449,.08089091], concentrated [.330166562,.000132066625,.000132066625]. Same central return. Power refinement max aligned central/branch-cut difference 4.286619298048776e-15; trapezoid residual .000009086660840512684 -> .0000022715708213050245 (factor ~4, second-order quadrature). Detuning first group first chain by .37 changes central return by .03997684017815313 and violates within-group occupation split by .0039690289270914725, while norm and energy residuals remain 1.5543122344752192e-15 and 1.9539925233402755e-14. All numerical assertions passed on first run. No CI replay or independent manager audit. Combined length/time refinement is not an independent asymptotic convergence proof. Local data are finite-time net-current measurements, not a first-passage distribution. No continuum extrapolation or physical novelty claimed.

Executed reproduction (equivalent source; unused variables/comments omitted):

~~~python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import cumulative_trapezoid
rng=np.random.default_rng(331203)
spec=[(5.,1.,.55,3),(5.6,.75,.65,5),(4.4,.6,.45,7)]
cut=6
def weights(kind):
 out=[]
 for _,_,_,m in spec:
  a=np.arange(1,m+1,dtype=float)
  if kind=='uniform': a[:]=1
  elif kind=='power': a=a**-1.2
  elif kind=='random': a=rng.lognormal(0,1,m)
  elif kind=='concentrated': a[:]=.02;a[0]=1
  out.append(a/np.linalg.norm(a))
 return out
def model(w,L=48,dt=.025,detune=0):
 n=1+L*sum(map(len,w)); rows=[0];cols=[0];vals=[5.1];groups=[];start=1
 def bond(i,j,v):rows.extend([i,j]);cols.extend([j,i]);vals.extend([v,v])
 for k,((omega,J,G,m),u) in enumerate(zip(spec,w)):
  g=[]
  for j,v in enumerate(u):
   idx=np.arange(start,start+L);start+=L;g.append(idx)
   rows.extend(idx);cols.extend(idx);vals.extend([omega+(detune if (k,j)==(0,0) else 0)]*L)
   bond(0,idx[0],G*v)
   for a,b in zip(idx[:-1],idx[1:]):bond(a,b,J)
  groups.append(g)
 H=coo_matrix((vals,(rows,cols)),shape=(n,n)).tocsr(); a=np.zeros(n,complex);a[0]=1
 t=np.linspace(0,12,round(12/dt)+1); X=expm_multiply(-1j*H,a,start=0,stop=12,num=len(t),traceA=-1j*H.diagonal().sum())
 norm=np.sum(abs(X)**2,axis=1);energy=np.einsum('ij,ij->i',X.conj(),(H@X.T).T).real
 lead=[]; flux=[];pop=[]
 for g,(_,J,_,_) in zip(groups,spec):
  pp=np.array([np.sum(abs(X[:,idx[cut:]])**2,axis=1) for idx in g])
  jj=np.array([2*J*np.imag(X[:,idx[cut]].conj()*X[:,idx[cut-1]]) for idx in g])
  lead.append(pp);flux.append(jj);pop.append(np.array([np.sum(abs(X[:,idx])**2,axis=1) for idx in g]))
 residual=max(np.max(abs(cumulative_trapezoid(j,t,axis=1,initial=0)-p)) for j,p in zip(flux,lead))
 return t,X[:,0],lead,flux,pop,max(abs(norm-1)),max(abs(energy-5.1)),residual
ref=None; maxsame=0;maxsplit=0;maxnorm=0;maxenergy=0;maxquad=0
for kind in ['uniform','power','random','concentrated']+['random']*4:
 w=weights(kind);r=model(w);t,a,lead,flux,pop,n,e,q=r
 if ref is None:ref=r
 same=max(np.max(abs(a-ref[1])),max(np.max(abs(p.sum(axis=0)-q.sum(axis=0))) for p,q in zip(lead,ref[2])),max(np.max(abs(p.sum(axis=0)-q.sum(axis=0))) for p,q in zip(flux,ref[3])))
 split=max(max(np.max(abs(p-u[:,None]**2*p.sum(axis=0))) for p,u in zip(z,w)) for z in [lead,flux,pop]);maxsame=max(maxsame,same);maxsplit=max(maxsplit,split);maxnorm=max(maxnorm,n);maxenergy=max(maxenergy,e);maxquad=max(maxquad,q)
 print(kind,'same',same,'split',split,'norm',n,'energy',e,'quad',q,'g0 detected',lead[0][:,-1],flush=True)
 assert same<2e-12 and split<2e-12 and n<2e-12 and e<2e-11 and q<2e-4
w=weights('power');r=model(w);fine=model(w,L=72,dt=.0125);err=max(np.max(abs(r[1]-fine[1][::2])),max(np.max(abs(p-q[:,::2])) for p,q in zip(r[2],fine[2])));print('refine',err,'quad',r[-1],fine[-1]);assert err<2e-11 and fine[-1]<r[-1]/3.8
r=model(w,detune=.37);change=np.max(abs(r[1]-ref[1]));split=max(np.max(abs(p-u[:,None]**2*p.sum(axis=0))) for p,u in zip(r[2],w));print('detuned',change,split,r[-3:]);assert change>.01 and split>.001 and r[-3]<2e-12 and r[-2]<2e-11
print('max',maxsame,maxsplit,maxnorm,maxenergy,maxquad)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact joint current/occupation identifiability obstruction in this model. No independent arithmetic selection, P1/G1 OPEN. Manager handoff: central return is insufficient even with exact complex phases; independently resolved outgoing currents are essential. No need for further identical-branch parameter scans. Next distinct task: assess whether reciprocal local nonlinear junction dynamics can remove the branch-redistribution ambiguity, with independently calibrated nonlinear coefficients, conserved action/energy, and symmetry-breaking controls; check overlap with manager/other lanes first. No user notification warranted. Prior work and schedules unchanged.
