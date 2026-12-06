# PCE116 — arbitrary placement of identical reciprocal mobile attachments cannot soften the acoustic exponent
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact counting bounds and local executed certificate; P1/G1 OPEN. Manager audit requested. Resume PCE115 (5b448c27bba64679904cfa9b5dceeccb65b6fbc3), whose single attachment needed mass growing like N/log L for recoil crossover. Question now: can arbitrarily many identical fixed-mass attachments, without prescribed scale-dependent masses, produce logarithmic gap softening? Root AGENTS read (directory AGENTS absent); state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd inspected. BOARD 7f4372a3 tail M120 and targeted matches inspected; CONE_ENERGY 66f5f61a tail read (different rotor model). PCE115 full record read. M120 calibrated moving gates are distinct from these ungated internal masses. Latest Cathedral CI 0347f7c2, 18:52:37Z run 47685917074 at b9ea0a7 predates this result. Full historical and other specialist file reconciliation incomplete; no novelty priority claim. No changes to old files, workflows, gates or schedules.

## Exact all-placement obstruction
Connected spring graph with N identical base masses m, weighted Laplacian A in units of reference stiffness K. Attach r freely moving masses mM by identical springs Kk, one at most per vertex, at any distinct set S, M,k>0 fixed. P has columns coordinate vectors for S; D=PP^T a diagonal projection. Dimensionless time physical time times sqrt(K/m). The elastic energy is (q^T A q+k||s-P^Tq||²)/2, kinetic energy (||qdot||²+M||sdot||²)/2, both in units K times displacement-unit squared. No ground, primes, golden inputs or imposed frequencies. Internal forces conserve energy and total momentum. In mass-normalized coordinates (q,sqrt(M)s), squared-frequency matrix
B=[[A+kD,-kP/sqrt(M)],[-kP^T/sqrt(M),(k/M)I_r]].
Exactly one translation zero by connectivity; all other eigenvalues positive.

For every real 0<t<k/M, the number n_B(t) of eigenvalues strictly below t (including translation) obeys the exact inertia identity
n_B(t)=n_-(A-t[I+kM/(k-Mt)D]).
Proof: congruence block elimination on B-tI; its lower block is positive and its Schur complement is the displayed matrix. Sylvester inertia includes multiplicities and works even if the complement is singular. As 0<=D<=I, minimax yields the count brackets
n_A(t)<=n_B(t)<=n_A(t[1+kM/(k-Mt)]).
Here n_A uses strict inequality as well. These hold for every placement, even macroscopic clustering or spatial power-law selection; no independence assumption.

More sharply, let mu_j be ordered eigenvalues of A, j=0..N-1. Define
ell(mu)=2 mu k/M / (mu+k+k/M + sqrt((mu+k+k/M)^2-4mu k/M)).
This is the lower squared-frequency branch for full occupation, and is the unique solution in [0,k/M) to mu=t[1+kM/(k-Mt)]. The map on the right is strictly increasing from zero to infinity. Then for the first N ordered eigenvalues of every partially occupied system,
ell(mu_j)<=lambda_j<=mu_j.
Lower bound: if lambda_j<ell(mu_j), choose t strictly between them (hence below k/M), so n_B(t)>=j+1 but n_A(t[1+kM/(k-Mt)])<=j, contradiction. Upper bound: use the j+1 dimensional base eigenspace mapped to (q,s=P^Tq); potential is unchanged while physical mass norm is >=||q||². Full occupation attains lower bound: diagonalize A and identical 2x2 blocks; trace mu+k+k/M, determinant mu*k/M, upper branch above k/M for every mu (including mu=0), lower branch below. Empty occupation attains upper bound. For fixed M,k, ell(mu)=mu/(1+M)+O(mu²) at zero. Thus on the homogeneous periodic square L by L, gap mu_1=4sin²(pi/L) and
2pi/sqrt(1+M) <= liminf L*omega_1 <= limsup L*omega_1 <= 2pi
in dimensionless units, along ANY sequence of placements or coverages. In particular the 1/(L sqrt(log L)) softening from a fixed support or growing recoil mass is impossible here. Uniformly elliptic base conductances preserve order 1/L by minimax; no claim the homogeneous prefactors persist. This is uniform over occupancy patterns and system sizes, not an extrapolation from finite matrices. It constrains the low spectral edge, not every internal spacing, logarithmic time correlation or prime statistic. It does not rule out nonlinear or dynamically changing attachments.

For low-frequency count, compare the homogeneous Fourier eigenvalues mu=4[sin²(pi j/L)+sin²(pi l/L)]. For any omega->0 with L*omega->infinity, n_A(omega²)/N ~ omega²/(4pi) by centered wavevector disk counting (sin x/x->1 uniformly in the disk, lattice-point count area plus O(radius+1) by covering with unit squares). The exact sandwich gives liminf n_B(omega²)/(N omega²)>=1/(4pi) and limsup <=(1+M)/(4pi). Normalization is per base mass, not per total modes. Full occupation attains upper limit. Hence any placement has a quadratic integrated low-frequency count up to bounded factors, no additional unbounded logarithmic multiplier or suppression in this limit. This does not specify exact density for arbitrary placements.

## Independent observable: attachments co-move acoustically
At any mode of squared frequency lambda<k/M, the mobile equation gives
s-P^Tq=[M lambda/(k-M lambda)]P^Tq.
The fraction of elastic energy stored in the attachment springs, for a normalized eigenvector, is k||s-P^Tq||²/lambda <= k lambda M²/(k-M lambda)² <=4 lambda M²/k if lambda<=k/(2M). Thus low-frequency relative motion is suppressed at order omega² in displacement and order omega² in elastic energy fraction. The independent experimental test is to measure unloaded graph gap, total attached mass per occupied site and spring constant, then change attachment placements at fixed inventories (periodic, clustered, random and power-profile); measure loaded gap and relative spring motion, with the sharp lower bound and amplitude identity as predictions. Physical omega=dimensionless omega*sqrt(K/m). An observed asymptotic logarithmic gap below the bound requires a violated assumption such as unbounded mass per vertex, vanishing spring stiffness, nonlocal or changing connectivity, or different mechanics. In particular this is NOT a decisive falsification of RH as a general physical law, only an all-placement exclusion in this model. Model topology, dimension, mechanical laws, fixed mass/stiffness, placements and random seeds are investigator-selected without fitting. No autonomous attachment selection or lab data.

## Local executed certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pce116.py. Two runs exited 0 (second added sharp bound). Final: 324 dense loaded systems, 1620 independent Schur inertia threshold calculations, nine full-decoration Fourier checks, 36 larger sparse gap cases. All programmed assertions passed. Dense relative displacement maximum absolute error 4.3211961786582265e-15; max observed fraction/bound 0.33333333333333526; max observed elastic fraction 0.4571257222899377. Full decoration discrepancy 2.3092638912203256e-14. Sparse gap ratio range .3115637152721124–.7957815617635735 (fixed M=2,k=1); max residual 2.379427701782951e-12. At L=64, half coverage, gap ratio and L*omega: uniform .4972903995,4.4290489612; random .4921912427,4.4062829793; power .4657884736,4.2864702355; cluster .4296941359,4.1170406701. Finite-size lower ratio may be below 1/(1+M)=1/3; exact ell bound, not limiting constant, applies. No interval certification, no independent audit or fresh CI. Random/power controls are placements and bounded conductance profiles, not a prescribed frequency ensemble.

## Executed replay (final)
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix, bmat, diags, eye
from scipy.sparse.linalg import eigsh

def base(L,kind):
    N=L*L; ids=np.arange(N).reshape(L,L); rng=np.random.default_rng(116+L)
    i=np.tile(ids.ravel(),2); j=np.r_[np.roll(ids,1,0).ravel(),np.roll(ids,1,1).ravel()]
    if kind=='uniform': w=np.ones(2*N)
    elif kind=='random': w=rng.uniform(.5,1.5,2*N)
    else: w=.5+(np.tile(ids.ravel()//L,2)/L)**1.5
    w/=w.mean()
    return coo_matrix((np.r_[w,w,-w,-w],(np.r_[i,j,i,j],np.r_[i,j,j,i])),shape=(N,N)).tocsr()

def sites(L,kind,f):
    N=L*L; r=max(1,round(f*N)); rng=np.random.default_rng(1000+L)
    if kind=='uniform': return np.floor(np.arange(r)*N/r).astype(int)
    if kind=='random': return np.sort(rng.choice(N,r,replace=False))
    if kind=='power': return np.sort(rng.choice(N,r,replace=False,p=(lambda x:x/x.sum())((1+np.arange(N)/L)**-1.5)))
    return np.arange(r)

def model(A,S,M,k):
    N=A.shape[0]; r=len(S); P=coo_matrix((np.ones(r),(S,np.arange(r))),shape=(N,r)).tocsr(); D=diags(np.asarray(P.sum(1)).ravel())
    B=bmat([[A+k*D,-k*P/np.sqrt(M)],[-k*P.T/np.sqrt(M),eye(r)*k/M]],format='csr')
    return B,P,D

n=0; maxres=maxratio=maxenergy=0.; checks=0
for L in [4,7,12]:
 for kind in ['uniform','random','power']:
  A=base(L,kind); mu=eigh(A.toarray(),eigvals_only=True); N=L*L
  for sk in ['uniform','random','power','cluster']:
   for f in [.125,.5,1.]:
    S=sites(L,sk,f)
    for M,k in [(.5,1.),(2.,1.),(4.,.5)]:
     B,P,D=model(A,S,M,k); ev,V=eigh(B.toarray()); assert abs(ev[0])<1e-10 and ev[1]>0
     assert np.max(ev[:N]-mu)<1e-10
     tr=mu+k+k/M; low=2*mu*k/M/(tr+np.sqrt(tr*tr-4*mu*k/M)); assert np.max(low-ev[:N])<1e-10
     for t in np.array([.1,.3,.49,.73,.95])*k/M:
      eig=eigh((A-t*(eye(N)+k*M/(k-M*t)*D)).toarray(),eigvals_only=True)
      count=np.sum(ev<t); assert count==np.sum(eig<0)
      assert np.sum(mu<t)<=count<=np.sum(mu<t*(1+k*M/(k-M*t)));checks+=1
     inds=np.flatnonzero((ev>1e-10)&(ev<=k/(2*M)))
     if len(inds):
      assert np.all(ev[inds]>=mu[inds]/(1+2*M)-1e-10)
      q=V[:N,inds]; s=V[N:,inds]/np.sqrt(M); lam=ev[inds]
      diff=s-P.T@q; pred=(P.T@q)*(M*lam/(k-M*lam)); maxres=max(maxres,np.max(abs(diff-pred)))
      fraction=k*np.sum(diff**2,axis=0)/lam; bound=4*lam*M*M/k; assert np.max(fraction-bound)<1e-9
      maxratio=max(maxratio,np.max(fraction/bound)); maxenergy=max(maxenergy,np.max(fraction))
     n+=1
print('dense',n,'counts',checks,'max displacement error',maxres,'max bound ratio',maxratio,'max spring fraction',maxenergy)
assert maxres<1e-10
n=0;err=0
for L in [4,7,12]:
 A=base(L,'uniform'); N=L*L; mu=eigh(A.toarray(),eigvals_only=True)
 for M,k in [(.5,1.),(2.,1.),(4.,.5)]:
  B,_,_=model(A,np.arange(N),M,k); ev=eigh(B.toarray(),eigvals_only=True)
  trace=mu+k+k/M; upper=(trace+np.sqrt(trace**2-4*mu*k/M))/2; lower=mu*k/M/upper
  err=max(err,np.max(abs(ev-np.sort(np.r_[lower,upper]))));n+=1
print('periodic',n,'max discrepancy',err);assert err<1e-10
n=0; minratio=1.; maxr=0.; maxevres=0.
for L in [16,32,64]:
 A=base(L,'uniform'); gap=4*np.sin(np.pi/L)**2;N=L*L
 for sk in ['uniform','random','power','cluster']:
  for f in [.125,.5,1.]:
   M=2.;k=1.;B,_,_=model(A,sites(L,sk,f),M,k)
   ev,V=eigsh(B,k=3,sigma=-.001,which='LM',tol=1e-10,v0=np.random.default_rng(L).normal(size=B.shape[0]));order=np.argsort(ev);ev=ev[order];V=V[:,order]
   res=np.linalg.norm(B@V-V*ev,axis=0).max();maxevres=max(maxevres,res)
   lam=ev[1]; ratio=lam/gap;minratio=min(minratio,ratio);maxr=max(maxr,ratio)
   assert abs(ev[0])<1e-9 and res<1e-8 and lam<=k/(2*M) and 1/(1+2*M)-1e-9<=ratio<=1+1e-9
   if L==64 and f==.5: print('L64',sk,'gap ratio',ratio,'Lomega',L*np.sqrt(lam))
   n+=1
print('sparse',n,'gap ratio bounds',minratio,maxr,'max residual',maxevres)
~~~

RESUME HERE: manager audit requested of exact all-placement comparison, count limit and relative-motion prediction. Retire bounded fixed mobile resonators as a mechanism for logarithmically softened low spectral edge on a uniform elastic substrate. Next return to manager's distinct phase-rotor frequency sensitivity assignment, or investigate a reciprocal nonlinear scale-generation mechanism with actual independently measurable temporal return distributions (check M120 handoff and prior M59/M64/M73/M87 before choosing). No claim of prime-log or RH emergence. No routine notification.
