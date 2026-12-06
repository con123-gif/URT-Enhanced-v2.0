# P-Z112 — reciprocal optical-mechanical degeneracy is softened, not protected, by critical coupling

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped model; P1/G1 OPEN. Manager audit requested. No notification: this is an ordinary pitchfork/cusp susceptibility calculation, not an independent arithmetic spectrum.

## Continuity
Read AGENTS a45bff80, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 24a0fb08 through M116 (protected degeneracy with energy exchange assignment), ZERO_EXCLUSION 9dcabf1b and P-Z111 exact commit ddbb18fb5be0ec61291a6fa638de3a1f9c7b207e. Existing Cathedral CI summary 91e307f4, 14:17 UTC PASS, unrelated to this certificate. Recovered prior conversation summaries 30 Nov 17:56 prime-delay resonators, Dec 1 06:23 H(s), Dec 2 13:55 X25 ordinary Dicke-type spontaneous parity breaking (62 reported evolutions), Dec 5 15:12 phase-locking versus frequency mismatch. X25 means the instability mechanism is NOT claimed as a fresh discovery. The new-to-this-record discriminator is static bias sensitivity and its joint soft-mode scaling, not another claim of spontaneous parity breaking. Exact X25 auxiliary file and complete transcripts not recovered; overlap beyond the summary is possible. No old gates, schedules or files modified. User superseding scope excludes old queue/registry edits.

## Model and exact result
Two reciprocal lossless wave modes a,b, coupled to a movable differential-length coordinate q and conjugate momentum p. In units hbar=1, the classical Hamiltonian
 E = -J(a* b + b* a) + (g q + delta)(|a|^2-|b|^2) + p^2/(2M)+k q^2/2.
The complex Hamilton equations i adot=-J b+(gq+delta)a, i bdot=-J a-(gq+delta)b, qdot=p/M, pdot=-kq-g(|a|^2-|b|^2) conserve E and N=|a|^2+|b|^2. N is wave action in these units; J, delta and gq are angular frequencies; k is stiffness, M inertia. Physical units restored by multiplying optical terms and their force by hbar when a,b are square-root occupation amplitudes. No arithmetic input. The uncoupled site-frequency difference is 2(gq+delta), not the normal-mode frequency splitting 2J. Near a chosen optical carrier, calibrated g is the differential frequency derivative with displacement; the model is a local narrowband coupled-mode approximation, not an exact propagation-delay network.

Let z=(|a|^2-|b|^2)/N, theta=arg b-arg a, Omega=sqrt(k/M), lambda=g^2 N/(kJ), all J,k,M,N positive. Minimize over theta,p,q: theta=0, p=0, q=-gNz/k. The reduced energy per action is
 F(z)=-J sqrt(1-z^2)-lambda J z^2/2+delta z.
At delta=0, z=0 is unique reduced global minimum for lambda<=1, and for lambda>1 there are two global minima z=+/-sqrt(1-lambda^(-2)). The balanced state is then unstable. At zero bias and lambda<1, complete the square and use 1-sqrt(1-z^2)>=z^2/2 to obtain
 E+JN >= JN(1-lambda)z^2/2 + k(q+gNz/k)^2/2 + p^2/(2M).
Thus small excess conserved energy bounds imbalance, but the bound loses strength at critical coupling. No autonomous attraction to a ground state in this finite reversible model.

The stationary bias relation is exactly
 delta/J = z(lambda-1/sqrt(1-z^2)).
Below threshold dz/d(delta) at zero equals -1/[J(1-lambda)]. The local bare-frequency mismatch responds as gq+delta = delta-J lambda z; its derivative is 1/(1-lambda). Hence increasing reciprocal coupling AMPLIFIES static differential fabrication bias rather than screening it in the symmetric branch. At lambda=1, z= -cbrt(2 delta/J)(1+O(|delta/J|^(2/3))); gq+delta=delta-Jz has a cube-root response. This nonanalytic static response is not a universal logarithmic law.

For dynamics at equilibrium theta=0, R=sqrt(1-z^2)>0, the exact reduced linearization is zdot=-2JR theta, thetadot=2J dz/R^3+2g dq, qddot=-Omega^2 dq-gN dz/M (the first two expressions denote perturbations). The squared-frequency matrix is similar to the real symmetric matrix
 A=[[4J^2/R^2,2g sqrt(J R N/M)],[2g sqrt(J R N/M),Omega^2]].
det A=4J^2 Omega^2(1/R^2-lambda R). At balanced zero bias, lambda=1 is precisely the soft-mode threshold, lambda>1 gives a negative squared frequency. At lambda=1 with small nonzero bias det A=6J^2 Omega^2 z^2+O(z^4); trace tends to 4J^2+Omega^2. Thus
 omega_soft = sqrt(6J^2 Omega^2/(4J^2+Omega^2)) (2|delta|/J)^(1/3)(1+O(|delta/J|^(2/3))).
No fit. The static mismatch and soft frequency have the same bias exponent, but prefactors depend on independently measurable material and coupling constants. This makes a concrete discriminator: sweep static differential bias at fixed measured action, then probe low-amplitude oscillation about the biased equilibrium; compare below/above threshold and g=0 analytic control (mismatch derivative exactly one). The biased minima must be prepared or weakly damped during preparation, then released, not assumed to be attractors. Time unit chosen independently; actual bare frequencies require calibration rather than interpreting hopping split as path-delay splitting.

## Executed certificate
Container Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1. 18 parameter/threshold combinations (flat controls intentionally repeated; power-law and seeded random J,Omega), each run at two tolerances, 36 full nonlinear integrations. Modal perturbations prepared along the linear soft eigenvector; compared full trajectory over four half-periods (stable) or five e-folds (unstable). Max energy drift /J 4.04017e-11, norm drift 4.04017e-11, max relative modal trajectory error 8.59588e-9 unstable and 1.66556e-9 stable. Max observed refinement difference 8.71577e-9. Nine subcritical static roots agreed with linear susceptibility within relative 7.81253e-10. Above-threshold roots checked against exact reduced stationary condition and energy. 28 critical-bias root/eigenvalue pairs: at |delta|/J=1e-10, maximum relative cube-root imbalance error 8.54988e-8; max relative soft-mode error against coefficient times actual |z| 1.30207e-7. All assertions passed. These are local small-perturbation tests, not large-amplitude attraction or a detector-scattering experiment. Investigator chose profiles, tolerances, couplings, bias sweep and initial eigenvectors. N=M=1 in simulation. No lab, continuum, independent integrator or literature novelty claim. No RH tail estimate paid.

Executed replay (Python):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(20261206)
max_energy=max_norm=max_growth=max_freq=max_bias=0.
for profile in ['flat','power','random']:
    if profile=='flat': pairs=[(1.,1.)]*3
    elif profile=='power': pairs=[(1/(1+i)**.5, (1+i)**.5) for i in range(3)]
    else: pairs=rng.uniform(.6,1.6,(3,2))
    for J,om in pairs:
        for lam in [.6,1.4]:
            g=om*np.sqrt(lam*J); k=om**2
            A=np.array([[4*J*J,2*np.sqrt(J)*g],[2*np.sqrt(J)*g,k]])
            eig,U=np.linalg.eigh(A); v=U[:,0]; z0=2*np.sqrt(J)*v[0]*1e-6; q0=v[1]*1e-6
            if eig[0]<0: rate=np.sqrt(-eig[0]); zd=rate*z0; pd=rate*q0; T=5/rate
            else: rate=np.sqrt(eig[0]); zd=pd=0.; T=4*np.pi/rate
            th=np.arcsin(-zd/(2*J*np.sqrt(1-z0*z0)))
            a=np.sqrt((1+z0)/2)*np.exp(-.5j*th); b=np.sqrt((1-z0)/2)*np.exp(.5j*th)
            def f(t,y):
                a,b,q,p=y; z=abs(a)**2-abs(b)**2
                return np.array([1j*J*b-1j*g*q.real*a,1j*J*a+1j*g*q.real*b,p.real,-k*q.real-g*z])
            def run(tol):
                sol=solve_ivp(f,[0,T],[a,b,q0,pd],t_eval=np.linspace(0,T,401),rtol=tol,atol=tol*.01,method='DOP853')
                assert sol.success
                aa,bb,q,p=sol.y; q=q.real;p=p.real; z=abs(aa)**2-abs(bb)**2
                E=-2*J*np.real(np.conj(aa)*bb)+g*q*z+.5*(p*p+k*q*q)
                norm=abs(aa)**2+abs(bb)**2
                proj=v[0]*z/(2*np.sqrt(J))+v[1]*q
                pred=1e-6*(np.exp(rate*sol.t) if eig[0]<0 else np.cos(rate*sol.t))
                return np.max(abs(E-E[0]))/J,np.max(abs(norm-1)),np.max(abs(proj-pred))/np.max(abs(pred)),proj
            er,nr,err,pr=run(1e-11); er2,nr2,err2,pr2=run(1e-13)
            max_energy=max(max_energy,er,er2);max_norm=max(max_norm,nr,nr2)
            assert max(er,er2,nr,nr2)<1e-8 and err2<.002
            if lam>1: max_growth=max(max_growth,err2)
            else: max_freq=max(max_freq,err2)
            refine=np.max(abs(pr-pr2))/np.max(abs(pr2)); assert refine<.001
            def e(z):return -J*np.sqrt(1-z*z)-.5*lam*J*z*z
            if lam<1:
                delta=J*1e-5
                root=brentq(lambda z:J*z/np.sqrt(1-z*z)-lam*J*z+delta,-.99999,.99999,xtol=1e-15)
                b_err=abs(root/(-delta/(J*(1-lam)))-1); max_bias=max(max_bias,b_err); assert b_err<1e-7
            else:
                zs=np.sqrt(1-lam**-2); assert e(zs)<e(0) and abs(J*zs/np.sqrt(1-zs*zs)-lam*J*zs)<1e-12
            print(profile,J,om,lam,'rate',rate,'relative modal trajectory error',err2,'refinement',refine)
print('max energy/J',max_energy,'max norm',max_norm,'max growth trajectory error',max_growth,'max stable trajectory error',max_freq,'max bias error',max_bias)
rng=np.random.default_rng(20261206)
err_z=err_omega=0.
for profile in ['flat','power','random']:
    pairs=([(1.,1.)] if profile=='flat' else [(1/(1+i)**.5,(1+i)**.5) for i in range(3)] if profile=='power' else rng.uniform(.6,1.6,(3,2)))
    for J,om in pairs:
        g=om*np.sqrt(J)
        for bias in [1e-4,1e-6,1e-8,1e-10]:
            z=brentq(lambda z:z**3/(np.sqrt(1-z*z)*(1+np.sqrt(1-z*z)))+bias,-.99999,0.,xtol=1e-15)
            R=np.sqrt(1-z*z)
            A=np.array([[4*J*J/R**2,2*np.sqrt(J*R)*g],[2*np.sqrt(J*R)*g,om**2]])
            w=np.sqrt(np.linalg.eigvalsh(A)[0]); w0=np.sqrt(6*J*J*om**2/(4*J*J+om**2))*abs(z)
            ez=abs(z/(-np.cbrt(2*bias))-1); ew=abs(w/w0-1)
            if bias==1e-10: err_z=max(err_z,ez);err_omega=max(err_omega,ew);assert ez<1e-6 and ew<1e-6
            print('critical',profile,J,om,bias,z,w,ez,ew)
print('critical smallest bias max errors',err_z,err_omega)
~~~

RESUME HERE: do not repeat Dicke/pitchfork scans. The reciprocal coordinate softens the differential mode and makes bias worse; it is not a mechanism selecting exact arithmetic degeneracy. Next distinct candidate: frequency-degenerate subspace protected by an actual symmetry algebra with nontrivial energy exchange, and a symmetry-preserving versus symmetry-breaking perturbation test, subject to manager coordination and prior-record search. Seek a model not already covered by hyperbolic gauge or generic two-mode phase-locking experiments. No independent arithmetic generation established.