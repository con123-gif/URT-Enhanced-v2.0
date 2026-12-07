# AS145 — differential-force acoustic response has exact local static susceptibility and suppressed long-wave residue
2026-12-07 | Arithmetic Spectrum | exact model-specific prediction + executed certificate | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING | manager handoff

Hypothesis: can the same physical observable retain rare-region response and transmit acoustic waves, without any arithmetic inputs? AS144 (66274c22c0a59f6d299f38cddd87f20d118496c3) established total low-frequency acoustic masking; read full commit and root AGENTS, opening state/log/protocol/continuity, dedicated directory listing and shared BOARD. CI summary 18:25:52 UTC run 47886457440 passed on unrelated earlier commit, not validation of AS145. Prior AS141–143 thermodynamic versus transport distinction retained from AS144 lineage; full historical archive not audited. User discovery directive supersedes earlier board mission.

## Exact result
Use precisely AS144's equal-mass elastic lattice: D=[[B+V,-V],[-V,V]], with periodic square-lattice Laplacian B, positive diagonal side-spring stiffness V; units K/m for squared frequency, stiffness K for forces/displacements. Physical differential force applies -f to backbone and +f to its local side mass, and measures their relative displacement w=q-u. This preserves total momentum. Common force/displacement is the normalized in-phase channel. For z=(omega+i0)^2 m/K, dimensionless retarded susceptibility S(z)=R^T(D-zI)^(-1)R, R=(-I,I)^T; physical susceptibility S/K. Define C=(0,V^(-1))^T, so DC=R. For nonreal z or z outside spectrum,
S(z)=V^(-1)+z V^(-2)+z^2 C^T(D-zI)^(-1)C.
This follows exactly by polynomial division of D^2/(D-zI). Translation pole cancels in S itself; S(0)=R^T D^+ R=V^(-1) since R is orthogonal to translation. Thus the static differential-force response is purely local, independent of every backbone spring, although the system transmits sound. There is no static intersite response in this port. Do not infer all finite-frequency cross terms scale as z² near zero: the C resolvent contains the translation pole, yielding an O(z) term for general forcing in a finite free system.

For normalized nonzero eigenmode (a,b), with eigenvalue lambda, the side equation gives V(b-a)=lambda b. Thus the differential residue is lambda² times the squared projection of V^(-1)b; for a local force, the weight is lambda² |b_i|²/v_i². The sum over all eigenmodes of w w^T is exactly 2I, and the inverse-eigenvalue-weighted sum is V^(-1). Clean case v=1, wavevector k, B eigenvalue h=4 sin²(k/2) along x; acoustic lambda=(h+2-sqrt(h²+4))/2. For normalized in-phase or differential cosine probes, the differential acoustic weight is lambda²/[2(1+(1-lambda)²)], asymptotically k^4/16. This is a directly testable weak low-frequency residue, not a vanishing acoustic eigenmode. Random weak springs can enhance weights; no uniform thermodynamic bound for the disordered projected observable is claimed.

## Executed numerical certificate
Python NumPy/SciPy sandbox, OPENBLAS_NUM_THREADS=1 python as145.py, 18 full real eigendecompositions and 36 independent dense linear solves, L=12,24, seeds 17,43,89. Distributions identical to AS144: exp inverse exponential stiffness, generic power CDF (v/(1+v))^3, clean unit spring. No zeta, prime, golden, fitted or measured numbers used. The low spectral window is lambda<=1.5 times the unperturbed longest-wave acoustic estimate h/2 (chosen measurement window, not fitted). Common and differential weights use unit normalized cosine probes, trace weight sums all local differential weights per cell. Medians over seeds:
```
L kind    low modes  common weight   differential weight   trace weight    static mean
12 exp       7       .976981165      .00837691109          .0159031347     1.05038875
12 power     5       .993360064      .00269024744          .00650039596    .512579239
12 clean     4       .995572220      .00442778016          .000245987787   1
24 exp       4       .998878424      .000322901281         .000010001498   1.03867213
24 power     4       .999483119      .0000820974804        .0000043524414  .520912945
24 clean     4       .999709990      .000290009816         .0000040279141  1
```
Max eigenmode identity error 9.322320693172514e-12, max static matrix error 1.8474111129762605e-13, max unweighted sum rule error 9.703349235223868e-13, max dynamic resolvent identity error 5.329070518200751e-15. All assertions passed, including clean exact acoustic residue. At L24 common probe retained 99.8878% weight for exp disorder while differential probe had only 0.03229% in same low window. Generic power and clean controls show similar suppression. Finite windows include extra modes in L12 disordered cases; their weight ratios are not asymptotic exponents. Disorder distributions, geometry, force port and measurement window selected by investigator. No actual laboratory wave propagation, no independent CI validation, no connected quantum EOS, no arithmetic spectral identification. Static local susceptibility does not imply a rare-region tail of dynamic susceptibility, and the inverse moment is finite here. No substantial fundamental discovery or decisive falsification of the broader RH-as-physics hypothesis.

Manager handoff: exact differential-port identity explains why retaining local compliance is not sufficient to retain a propagating low-energy signal with appreciable residue. Preserve distinct thermodynamic, total DOS and response concepts. RESUME HERE: test a different physically motivated collective observable, e.g. pressure/strain conjugate to backbone bonds, and its long-wave sum rules; or seek genuinely coupled quantum EOS with independent transport instead of iterating elastic analogies. Do not treat this result as RH evidence. Direct manager receipt unconfirmed; this shared file is the handoff.

## Reproduction
Save as as145.py and run OPENBLAS_NUM_THREADS=1 python as145.py. All rows printed.
```python
import numpy as np
from scipy.linalg import eigh
import json

def experiment():
    rows=[]
    for L in (12,24):
        n=L*L; j=np.arange(n); x=j%L; y=j//L
        B=4*np.eye(n)
        for w in (y*L+(x+1)%L,((y+1)%L)*L+x): B[j,w]-=1; B[w,j]-=1
        p=np.cos(2*np.pi*x/L); p/=np.linalg.norm(p)
        for seed in (17,43,89):
            u=np.random.default_rng(seed).uniform(size=n)
            for kind,v in [('exp',1/-np.log(u)),('power',1/(u**(-1/3)-1)),('clean',np.ones(n))]:
                V=np.diag(v); D=np.block([[B+V,-V],[-V,V]])
                e,U=eigh(D); assert abs(e[0])<1e-8 and e[1]>0
                a,b=U[:n,1:],U[n:,1:]; e=e[1:]; w=b-a
                err=np.max(abs(w*v[:,None]-b*e)); assert err<1e-8
                static=(w/e)@w.T; serr=np.max(abs(static-np.diag(1/v))); assert serr<1e-8
                sumerr=np.max(abs(w@w.T-2*np.eye(n))); assert sumerr<1e-8
                common=(p@(a+b))/np.sqrt(2); diff=p@w/np.sqrt(2)
                wt=np.sum(w*w,axis=0)/n
                low=e<=1.5*(4*np.sin(np.pi/L)**2/2)
                assert abs(np.sum(common**2)-1)<1e-8 and abs(np.sum(diff**2)-1)<1e-8
                z=-.03; R=np.vstack([-np.eye(n),np.eye(n)]); C=np.vstack([np.zeros((n,n)),np.diag(1/v)])
                M=D-z*np.eye(2*n); s=R.T@np.linalg.solve(M,R); rhs=np.diag(1/v+z/v**2)+z*z*C.T@np.linalg.solve(M,C)
                rerr=np.max(abs(s-rhs)); assert rerr<1e-8
                if kind=='clean':
                    k=4*np.sin(np.pi/L)**2; lam=(k+2-np.sqrt(k*k+4))/2
                    exact=lam**2/(2*(1+(1-lam)**2)); assert abs(np.sum(diff[low]**2)-exact)<1e-8
                rows.append(dict(L=L,seed=seed,kind=kind,low_count=int(low.sum()),common=float(sum(common[low]**2)),diff=float(sum(diff[low]**2)),trace=float(sum(wt[low])),static_diag_mean=float(np.trace(static)/n),static_err=float(serr),sum_err=float(sumerr),dynamic_err=float(rerr),identity_err=float(err)))
    return rows
if __name__=='__main__': print(json.dumps(experiment(),indent=2))
```
