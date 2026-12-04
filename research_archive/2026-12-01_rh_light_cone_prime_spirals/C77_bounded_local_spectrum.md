# C77 — Independent M70 local assembly spectral audit — 2026-12-04

Status: REVIEW (AGREE, scoped static and homogeneous spectrum), exact conditional extension, executed sandbox certificate. Physical identification pending. Manager handoff; not a discovery notification. No prime or zeta inputs.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 35125ca1 (M70 source commit d90d3273f4ff1832337b697ff7303fe7ccfeefa3), C76 d4baf0b2; Cathedral CI 4f1df60f at 17:03:30Z PASS, unrelated to this certificate. Separate RH physics lane per user correction; Cathedral queue, registry, gates, protected files and schedules untouched. Prior M70 established static equal-bond equilibrium and homogeneous two-branch spectrum; C76 established clock-dependent amplification. Prior auxiliary and historical records not exhaustively searched. This extension tests the effect of bounded disorder in the local mechanical well depths, not another transient assembly sweep.

Hypothesis: internal elastic reservoirs and spatially varying positive well depths might select a logarithmic spectrum without specifying arithmetic. Physical nulls: homogeneous well, bounded random well depths, bounded deterministic power-law well depths, and an explicitly imposed weak-tail power law which violates uniform ellipticity in the large-N limit. Same mass and internal parameters, dimensionless units as M70. These are investigator-selected model parameters, not actual calibrated substances.

Independent derivation: H = sum v_i²/2 + sum [mu w_i²/2 + h_i V(r_i) + k(y_i-f(r_i))²/2]. In a stationary connected free chain, partial derivatives in y give y=f(r), and the first free end enforces h_1 V'(r_1)=0. Induction through particle forces enforces this for every bond. On 0<r<R the only root is r=1; at the cutoff there is no strict minimum. Thus positive heterogeneous well depths cannot create multiple active equilibrium lengths. No claim about all many-body assembly or transient resonances.

Let B be the (n-1) by n adjacent difference matrix, a_i=h_i V''(1)>0, b=f'(1), q=k/mu. In mass-normalized coordinates with translation removed, D=[[B^T diag(a_i+kb²) B, -kb B^T/sqrt(mu)],[-kb B/sqrt(mu), q I]]. The exact quadratic form is sum a_i (Bu)_i² + k||z/sqrt(mu)-b Bu||². This is nonnegative and its only kernel is translation. For homogeneous a, diagonalizing B by SVD gives lambda_j=4sin²(pi j/(2n)); the mode pair has trace lambda_j(a+kb²)+q and determinant lambda_j a q. AGREE with M70. The small-j acoustic branch is omega ~ sqrt(a) pi j/n; the optical branch tends to sqrt(q) as n increases at fixed j. No finite-time assembly trajectories rerun in this audit.

Extension 1: if 0<a_min<=a_i<=a_max, then D(a_min)<=D(a_i)<=D(a_max) as quadratic forms, hence each sorted squared frequency is bounded between the corresponding homogeneous endpoints by min-max. For fixed j and sufficiently large n, all those low sorted modes are acoustic. Therefore liminf n omega_j >= pi j sqrt(a_min), limsup n omega_j <= pi j sqrt(a_max) if endpoints are independent of n. This rules out exponentially increasing *consecutive low mode frequencies across an unbounded index range* in the acoustic limit with uniformly bounded coefficients (j/n->0); it does not rule out subsequences, other dimensions, or other spectra. In particular no unique frequency scale or arithmetic hierarchy follows merely from conservation and binding.

Extension 2: product over all nonzero squared frequencies equals n q^(n-1) product_i a_i. Proof: restrict u to the orthogonal complement of uniform translation and take the Schur complement of qI; it is B^T diag(a_i) B on that subspace. B restricted there is square and its squared determinant equals det(B B^T)=n (tridiagonal recurrence d_m=2d_(m-1)-d_(m-2), d_0=1,d_1=2). Hence the exact product is unaffected by internal coupling b, even though individual frequencies move. This is a falsifiable whole-spectrum invariant for a calibrated free chain; frequency product is dimensional, units fixed by M70, no arithmetic target.

Extension 3: for 0<s<q, count of D eigenvalues strictly below s, including the translation zero, equals number of negative eigenvalues of S(s)=B^T diag(a_i-k b² s/(q-s)) B-s I. Block congruence (Sylvester inertia) gives equality because (q-s)I is positive. This gives a practical independent spectral counting test, not an RH criterion. At s=q this elimination is singular; do not apply there. Degeneracy at s is handled by strict signs in exact arithmetic, but numerical counts near equality need certified error intervals.

Executed independently in Python/SciPy, OPENBLAS_NUM_THREADS=1, two byte-identical output runs, 36 full eigensystems, 180 independent Schur-inertia checks, nine homogeneous spectrum comparisons, all product and comparison assertions succeeded. Max absolute log-product discrepancy 9.15179043659009e-11; max homogeneous squared-eigenvalue error and max endpoint roundoff violation both 1.4210854715202004e-13; zero count mismatches. Numerical, not interval certification. For p=3, rows list (n, material, omega1, omega2/omega1, n*omega1, number of positive omega<.5):
16 uniform .94836316 1.02697937 15.17381058 0
16 random .94481621 1.02580179 15.11705929 0
16 bounded-power .93438915 1.03674432 14.95022641 0
16 weak-tail .24013903 1.64261074 3.84222456 2
64 uniform .30794105 1.97705962 19.70822717 1
64 random .30276347 1.97224896 19.37686221 1
64 bounded-power .28942326 1.99548845 18.52308865 1
64 weak-tail .05607567 1.48370933 3.58884261 11
256 uniform .07716680 1.99912219 19.75470086 6
256 random .07593300 2.01704265 19.43884798 6
256 bounded-power .07240776 2.01641373 18.53638643 6
256 weak-tail .01354791 1.35735407 3.46826436 49

Weak-tail control has a_min~n^-2 and is deliberately imposed, not autonomous hierarchy. Its greater soft-mode count is evidence of sensitivity to local material choice, not of prime modes. Bounded random has one draw per case; no population inference. The finite-size near-optical crowding at n=16 is not the acoustic asymptote. Numerical eigenvalues are static linear resonances, not time-domain measurements on formed clusters. M70 reported max coarse/fine difference .17936 in late observables; energy conservation is not convergence of assembly statistics. This audit does not certify those trajectories, permanent binding, continuum or laboratory realization. No broad falsification, no new fundamental law, no RH proof, no novelty claim. Next: if 2D frustration or competing valence autonomously creates a nontrivial equilibrium hierarchy, measure relaxed native spectra and independent time-domain receiver response with matched bounded and weak-link controls; do not prescribe hierarchy. Manager should consolidate the exact product and endpoint bounds as controls.

Reproduce (Python with NumPy/SciPy, executed twice):

~~~python
import numpy as np
from scipy.linalg import eigvalsh
from scipy.integrate import quad
import json

def run():
    rng=np.random.default_rng(771204)
    rows=[]; max_product=0.; max_hom=0.; max_count=0; max_bound=0.
    R=1.8; k=mu=1.; c=.7; q=k/mu; b=-3*c*(R-1)**2
    for p in (2,3,4):
        a=(R-1)**2/quad(lambda r:(r-1)*(R-r)**2/r**p,1,R,epsabs=1e-13)[0]
        for n in (16,64,256):
            B=np.diff(np.eye(n),axis=0)
            lam=4*np.sin(np.pi*np.arange(1,n)/(2*n))**2
            def hom(h):
                tr=lam*(a*h+k*b*b)+q
                lo=2*lam*a*h*q/(tr+np.sqrt(tr*tr-4*lam*a*h*q))
                hi=tr-lo
                return np.sort(np.r_[lo,hi])
            for label,h in [('uniform',np.ones(n-1)),('random',rng.uniform(.75,1.25,n-1)),('bounded-power',.75+.5*(np.arange(1,n)/(n-1))**2),('weak-tail', (np.arange(1,n)/(n-1))**2)]:
                A=a*h
                D=np.block([[B.T@((A+k*b*b)[:,None]*B),-k*b*B.T/np.sqrt(mu)],[-k*b*B/np.sqrt(mu),q*np.eye(n-1)]])
                vals=eigvalsh(D); assert abs(vals[0])<1e-10 and vals[1]>0
                v=vals[1:]; l=hom(h.min()); u=hom(h.max())
                max_bound=max(max_bound,float(np.max(l-v)),float(np.max(v-u)))
                assert np.all(v>=l-1e-10) and np.all(v<=u+1e-10)
                pe=abs(np.log(v).sum()-(np.log(n)+(n-1)*np.log(q)+np.log(A).sum()))
                max_product=max(max_product,pe); assert pe<1e-5
                if label=='uniform':
                    he=np.max(abs(v-hom(1)));max_hom=max(max_hom,he);assert he<1e-10
                for z in (.02,.12,.45,.8,.95):
                    S=B.T@((A-k*b*b*z/(q-z))[:,None]*B)-z*np.eye(n)
                    sc=np.count_nonzero(eigvalsh(S)<0); dc=np.count_nonzero(vals<z)
                    max_count=max(max_count,abs(int(sc)-int(dc)));assert sc==dc
                rows.append(dict(p=p,n=n,control=label,omega1=float(np.sqrt(v[0])),omega2_over_1=float(np.sqrt(v[1]/v[0])),n_omega1=float(n*np.sqrt(v[0])),count_below_half=int(np.count_nonzero(v<.25))))
    print(json.dumps(dict(cases=len(rows),inertia_checks=5*len(rows),max_log_product_error=max_product,max_hom_error=max_hom,max_count_difference=max_count,max_bound_violation=max_bound,rows=rows),indent=2))
if __name__=='__main__':run()
~~~
