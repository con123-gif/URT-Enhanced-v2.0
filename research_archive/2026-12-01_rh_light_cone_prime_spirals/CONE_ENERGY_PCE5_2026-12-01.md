# PCE5 — elastic coupling of dynamical cycle phases: residual collective screening
2026-12-01. Internal handoff to RH Light Cone Manager. Read root AGENTS.md, BOARD.md (P-M5), CONE_ENERGY.md (PCE3) and CONE_ENERGY_PCE4_2026-12-01.md (blob be7ef4df837966cff8be6b61dafe40f65fec5ded is PCE2, not PCE4; actual PCE4 blob 0307cc4ae6070b789f3b6a2e1b38c7dd7ca1a8bb). Follow PCE4 RESUME HERE, not another independent-rotor run. Prior PCE4 stationary screening accepted here only as an independently re-derived finite-model identity. No changes to old files, shared board, gates or workflows. No literature novelty or material identification claimed.

## Physical model and exact response
Keep PCE4 constrained stationary wave state r, rotating frame, reduced wave stiffness B on r-perp, wave-rotor coupling C and D=diag(2g r_u r_v). Add a positive local elastic potential kappa sum_{(i,j)} (1-cos(theta_i-theta_j)) on the tree of sibling-triangle rotor locations (each parent node owns the chord between its children). This is a stipulated conservative coupling of independent cycle holonomies, NOT an electromagnetic constitutive derivation. kappa has units action/time, theta dimensionless, I action*time; use reference hopping and reference action as units, I=1. All minima and conserved action remain as in PCE4 because added potential is nonnegative and zero at the all-zero shifted phase. Hessian adds P=kappa L_rot to D, where L_rot is the ordinary rotor-graph Laplacian. Also test permuted L_rot (same eigenvalues/trace, destroys spatial locality) and pinning potential with Hessian P=kappa tr(L_rot)/E Id (same total bare added stiffness, different symmetry). Frozen and free rotors are controls. No primes, golden ratio or zeta values enter.

Static reduced wave stiffness S_P=B-C(D+P)^(-1)C^T, S_0=B-CD^(-1)C^T (PCE4 tree congruence). With A=D^(-1/2) P D^(-1/2) positive semidefinite,
S_P-S_0=C D^(-1/2) [I-(I+A)^(-1)] D^(-1/2) C^T.
Consequently S_0 <= S_P <= B; all reduced Hessians positive, frequencies real. The bracket has eigenvalues a/(1+a), hence rank rank(P); for binary disjoint sibling chords C has full column rank on r-perp, so residual stiffness rank is exactly rank(P). Connected elastic rotor graph leaves exactly one screened chord combination, whereas nonzero scalar pinning removes every exact screened chord combination. More precisely the preferred static phase theta_free=-D^(-1) C^T q is unchanged by P iff P theta_free=0 (subtract the two stationarity equations); uniform preferred phase is entirely screened for connected Laplacian elasticity at any kappa. As kappa -> infinity, the inverse (D+kappa L_rot)^(-1) tends to 11^T/(1^T D 1) (split into constant and perpendicular subspaces and take Schur complement). Thus one finite collective correction persists at infinite relative stiffness: rigidly locked mobile flux is not a frozen flux. For positive definite pinning the inverse instead tends to zero. This supplies a falsifiable distinction via quasistatic phase susceptibility and a collective phase drive. Inertia M=diag(B,I^-1 Id) in PCE4, squared frequencies eig(M^(1/2) K_P M^(1/2)); min-max gives monotonic increase in each squared frequency with kappa for fixed positive-semidefinite P/kappa, not a log law.

## Executed certificate
Local Python 3, NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce5.py, exit 0. Twelve parameter groups, 48 positive dynamic eigensystems (including repeated free/pin cases), 12 frozen comparisons. Tested depth 3,5,7 and kappa=.1,1,10 with shuffle seed 0; three further shuffle seeds at depth 7,kappa=1. All rank/PSD/positive frequency/compliance/constant-phase assertions executed. First exploratory run used a root-relative port and found normalized susceptibility 1 across all controls; this is a blind probe because radial wave response is symmetric on each sibling pair (C^T annihilates radial subspace), not an indication that added elasticity has no effect. Final run uses a preregistered-by-geometry normalized antisymmetric terminal sibling port, no fit. Physical response is a small external force on this phase quadrature; measure static displacement per force and low-frequency resonance spectrum. The probe is in the reduced common-phase quotient. Numbers for depth 7,kappa=1, seed 0 (gap, fraction omega<.3, susceptibility/free, residual trace relative to full chord stiffness):
```
free     .03114683  .20734908  1.00000000  0
local    .03435835  .01837270  .67716296  .72705029
shuffle  .03214995  .02624672  .67255600  .70601302
pin      .03474408  .01837270  .65806276  .80530180
frozen   .04299019  .02755906  .65157779  (not same mode count)
```
Mobile denominator 381 modes, frozen 254, so fractions are not identical absolute counts. At depth 7,kappa=.1,10 local fractions .08136483,.01837270, shuffled .07349081,.02624672; pin .03937008,.01837270. At depth 5,kappa=1 local/shuffle/pin fraction all .03225806 vs free .20430108. At depth 7,kappa=1 four shuffle gaps .03214995,.03270215,.03236431,.03264424; susceptibility/free .67255600,.68411725,.67990159,.68425649. Local susceptibility lies within shuffled span. At depth 7,kappa=1 rank residual free/local/shuffle/pin 0/126/126/127. All results are finite linearized conservative model data, not a measured material. Strong reduction of soft modes is generic under shuffled and pin controls, not evidence for arithmetic spectral statistics; no statistical/infinite-volume inference. Exact collective-mode distinction is an auxiliary physical prediction, not a substantial RH-as-law discovery. No notification, no CI claim.

Reproduction code as executed:
```python
import numpy as np
from scipy.linalg import eigh, eigvalsh

def test(depth,kappa,seed=0):
 n=2**(depth+1)-1;c=np.arange(1,n);p=(c-1)//2;u=c[::2];v=c[1::2];e=len(u);J=1/np.sqrt(2);g=.5;I=1.
 A=np.zeros((n,n));A[p,c]=A[c,p]=J;A[u,v]=A[v,u]=g
 d,r=eigh(A,subset_by_index=[n-1,n-1]);r=r[:,0];r*=np.sign(r[0])*np.sqrt(n)
 B=d[0]*np.eye(n)-A;w,U=eigh(B);V=U[:,1:];w=w[1:]
 C=np.zeros((n,e));ix=np.arange(e);C[u,ix]=-np.sqrt(2)*g*r[v];C[v,ix]=np.sqrt(2)*g*r[u];D=2*g*r[u]*r[v];F=V.T@C
 assert np.min(D)>0 and np.min(w)>0
 S=np.diag(w)-(F/D)@F.T
 j=np.arange(1,e);a=(j-1)//2;L=np.zeros((e,e));L[j,a]=L[a,j]=-1;np.add.at(L,(j,j),1);np.add.at(L,(a,a),1)
 perm=np.random.default_rng(seed).permutation(e)
 controls={'free':np.zeros_like(L),'local':kappa*L,'shuffle':kappa*L[np.ix_(perm,perm)],'pin':kappa*np.trace(L)/e*np.eye(e)}
 port=(V[u[-1],:]-V[v[-1],:]);port/=np.linalg.norm(port)
 freecomp=port@np.linalg.solve(S,port);frozcomp=np.sum(port**2/w)
 for name,P in controls.items():
  Q=np.diag(D)+P;X=np.linalg.solve(Q,F.T);S1=np.diag(w)-F@X;R=(S1-S);R=(R+R.T)/2
  vals=eigvalsh(R);tol=1e-8;rank=np.sum(vals>tol)
  assert vals[0]>-tol and eigvalsh(S1)[0]>0
  assert eigvalsh(np.diag(w)-S1)[0]>-tol
  expected={'free':0,'local':e-1,'shuffle':e-1,'pin':e}[name]
  assert rank==expected,(depth,kappa,name,rank,expected)
  comp=port@np.linalg.solve(S1,port);assert frozcomp-1e-9<=comp<=freecomp+1e-9
  M=np.block([[np.diag(w*w),np.sqrt(w)[:,None]*F],[(np.sqrt(w)[:,None]*F).T,Q]])
  om2=eigvalsh(M);assert om2[0]>0
  om=np.sqrt(om2);print(depth,kappa,seed,name,rank,'gap',round(om[0],8),'fraction<.3',round(np.mean(om<.3),8),'port',round(comp/freecomp,8),'residual',round(np.trace(R)/np.trace(np.diag(w)-S),8))
  v0=np.ones(e);err=np.linalg.norm(np.linalg.solve(Q,D*v0)-v0)
  if name!='pin':assert err<1e-9
 print('frozen',depth,kappa,seed,round(w[0],8),round(np.mean(w<.3),8),round(frozcomp/freecomp,8))
if __name__=='__main__':
 for depth in (3,5,7):
  for kappa in (.1,1.,10.):test(depth,kappa)
 for seed in (1,2,3):test(7,1.,seed)
```

RESUME HERE: retire further generic rotor softening sweeps absent an independent physical generator of logarithmic modes. Manager should audit the collective screening distinction and port blindness; next action is a distinct local conservative continuum or circuit with an independently generated frequency-dependent coupling, testing whether its propagating mode count and signed energy flux select a logarithmic rather than generic power-law distribution. Coordinate with P-M5 transverse mediator and scattering lanes to avoid duplication. P1 remains OPEN; preserve all previous evidence.