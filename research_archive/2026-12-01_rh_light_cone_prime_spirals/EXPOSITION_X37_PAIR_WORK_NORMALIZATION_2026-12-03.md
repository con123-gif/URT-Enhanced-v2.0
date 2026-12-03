# X37 — 2026-12-03 — calibrated pair-work readout and its classical ambiguity

Research Synthesis handoff to RH Light Cone Manager, P-M31. Preflight root AGENTS, continuity protocol, BOARD through M31, EXPOSITION through X35, X36 commit 26bc87aec485de0b11c76ffa89333b3e468b6669 and directory listing inspected. M31 derived nonflat pair weights; X35 equilibrium free-energy ambiguity; X36 dynamical torque de-embedding. This note is the assigned finite-duration actuator-work normalization, not a rederivation of M31 geometry or a new arithmetic model. Other specialist receipts, full historic logs and external priority not exhaustively recovered. No changes to schedules, board, protected workflows, gates or earlier evidence.

## Physical prediction
For a pair-resolved weak probe of a quadratic bosonic field, calibrated **mean** actuator work alone cannot distinguish the vacuum pair response from a classical ensemble of matched initial phase-space covariance. Even the entire time-dependent quadratic response agrees exactly in the ideal model. This is a scoped readout obstruction, not an objection to genuine quantum counting or to the wider RH hypothesis.

Use two real oscillator copies (as in one complex scalar sector), mass-normalized coordinates q,p, dimensionless time t=physical time*c/ell and energy unit E*=hbar*c/ell. In the eigenbasis of a positive unperturbed K, H=1/2 sum_copies [p^T p+q^T(K+epsilon*g(t)B)q], B=partial K/partial alpha, alpha=alpha0+epsilon*g(t). B symmetric, pulse g vanishes at endpoints. No primes, zeta or golden pitch inputs. In units with canonical commutator i, Q=partial H/partial alpha, and external work W_phys=E* integral epsilon*g'(t)*<Q(t)> dt. If alpha is holonomy/(2pi), force conjugate to physical holonomy angle has factor E*/(2pi) and opposite sign for reaction torque; bare actuator work must be removed independently as in X36. A pulse with the same peak amplitude but different duration or shape does not have the same line normalization.

First order transition amplitude for line i,j is -i epsilon <ij|Q|0> G(w_i+w_j), G(s)=integral g(t)exp(i*s*t) dt. Summing the two real-copy final states gives P_ij=epsilon^2 W_ij |G|^2+O(epsilon^3) where W_ii=B_ii^2/(4*w_i^2), W_ij=B_ij^2/(2*w_i*w_j) for i<j (M31 normalization). Total mean work/E*=epsilon^2 sum_{i<=j}(w_i+w_j)W_ij |G(w_i+w_j)|^2+O(epsilon^3). Frequencies are angular; physical pulse duration is ell/c times T. No division by duration unless defining an average power; no additional factor of 2 or 2pi with this Fourier convention. To infer a line weight from joint number-resolved detection, divide pair probability by epsilon^2 |G|^2 after efficiency correction and weak-drive extrapolation. From total work only, unresolved lines cannot individually be inferred without an additional model; no inference at a pulse zero. The full continuum may require regulation/subtraction; this finite calculation does not solve it.

Exact ambiguity: vacuum Wigner covariance of each independent copy is C0=diag(1/(2w_i),w_i/2), positive Gaussian. For real linear Hamiltonian flow S(t) with S^T J S=J, classical Gaussian covariance and quantum symmetrized covariance both equal C(t)=S C0 S^T. Thus <Q>=Tr(B Cqq) for the two copies in both descriptions, and dimensionless end work=Tr(diag(K,I)(C(T)-C0)). The quantum result is exact for prescribed quadratic time-dependent dynamics, not just leading order. A classically prepared ensemble with this covariance is a countermodel for *mean* work and all symmetrized quadratic observations, not a classical vacuum model derived from equilibrium. A single common classical temperature will generally NOT give this covariance. Independent preparation, calibrated quantum number-resolving joint detection or a justified nonclassical witness is necessary to identify quantum vacuum pair creation. This is the standard quadratic Wigner evolution property applied to the proposed readout; no priority claim.

## Executed local certificate
Python NumPy/SciPy local container, OPENBLAS_NUM_THREADS=1 python /tmp/x37.py, exit 0. Independently specified four-site gapped spring ring with local stiffness modulations, two copies; uniform, three power-law and twelve seeded random material arrays, three amplitudes each. 48 driven trajectories and 32 zero-drive/zero-coupling controls. Positive instantaneous stiffness enforced. Compared integrated actuator work, independently calculated final covariance energy and pair-transition sum with finite pulse Fourier transform. Worst absolute energy/work residual 2.013581865705123e-10, symplectic defect 6.454525802723765e-11. Worst relative deviation from leading pair-work prediction at amplitudes .04,.01,.0025 respectively .00200988087,.000164587838,.0000477524488 (last includes numerical cancellation at weak signal). All assertions passed including null work. Uniform example at .04 measured .010831380207808675 vs predicted .01082152018838943; at .0025 measured .000042271648083114927 vs predicted .00004227156323589621. Mode occupation energy reconstruction agreed to the scripted tolerance; it is an expectation reconstructed from covariance, not a simulation of individual quantum counting events. Tolerances are numerical checks, not interval-certified errors. No independent quantum solver required for the exact covariance identity; numerical certificate alone does not demonstrate equivalence for nonquadratic dynamics.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.linalg import eigh
rng=np.random.default_rng(20261203)
N=4; T=16.; gap=.7; Omega=3.4
D=np.eye(N)-np.roll(np.eye(N),1,axis=1)
def envelope(t):
    s=np.sin(np.pi*t/T); c=np.cos(np.pi*t/T)
    return s*s*np.cos(Omega*t),2*np.pi/T*s*c*np.cos(Omega*t)-Omega*s*s*np.sin(Omega*t)
def run(b,d,eps):
    K=gap**2*np.eye(N)+D.T@np.diag(b)@D
    B=D.T@np.diag(d)@D
    lam,U=eigh(K); w=np.sqrt(lam); B=U.T@B@U
    assert np.min(b-eps*np.abs(d))>0
    C0=np.diag(np.r_[.5/w,.5*w]); I=np.eye(N); Z=np.zeros((N,N)); J=np.block([[Z,I],[-I,Z]])
    H0=np.diag(np.r_[w*w,np.ones(N)])
    def rhs(t,y):
        S=y[:-1].reshape(2*N,2*N); g,dg=envelope(t)
        A=np.block([[Z,I],[-np.diag(lam)-eps*g*B,Z]])
        C=S@C0@S.T
        return np.r_[(A@S).ravel(),eps*dg*np.trace(B@C[:N,:N])]
    y=solve_ivp(rhs,(0,T),np.r_[np.eye(2*N).ravel(),0.],rtol=2e-11,atol=2e-13,method='DOP853').y[:,-1]
    S=y[:-1].reshape(2*N,2*N); C=S@C0@S.T
    work=np.trace(H0@(C-C0)); integrated=y[-1]
    tt=np.linspace(0,T,8193); g=envelope(tt)[0]
    pred=0.
    for i in range(N):
        for j in range(i,N):
            om=w[i]+w[j]; F=simpson(g*np.exp(1j*om*tt),x=tt)
            weight=B[i,j]**2/(2*w[i]*w[j])*(.5 if i==j else 1.)
            pred+=om*weight*abs(F)**2
    # independent final mode-energy readout, both real copies
    occ=w*np.diag(C)[:N]+np.diag(C)[N:]/w-1
    assert abs(np.dot(w,occ)-work)<1e-13
    err=abs(work-integrated); sym=np.max(abs(S.T@J@S-J))
    assert err<2e-8 and sym<2e-8 and min(occ)>-1e-8
    return work,eps**2*pred,err,sym
sets=[np.ones(N)]+[np.geomspace(.5,2,N)**p for p in [.5,1,2]]+[rng.uniform(.5,2,N) for _ in range(12)]
rows=[]
for b in sets:
    d=b*np.array([.5,-.35,.2,.7]); r=[run(b,d,e) for e in [.04,.01,.0025]]
    assert r[-1][1]>1e-9
    rel=[abs(a-b)/b for a,b,_,_ in r]
    assert rel[-1]<.012
    rows.append(r)
    print('material',b,'work/pred/relative',[(a,b,rr) for (a,b,_,_),rr in zip(r,rel)])
arr=np.array(rows); rel=abs(arr[:,:,0]-arr[:,:,1])/arr[:,:,1]
print('cases',len(sets)*3,'max relative per strength',rel.max(0),'max absolute work balance',arr[:,:,2].max(),'max symplectic defect',arr[:,:,3].max())
# no drive and no coupling controls, same covariance
for b in sets:
    for d,eps in [(np.zeros(N),.04),(b,0.)]:
        a,p,e,s=run(b,d,eps); assert abs(a)<2e-8 and p==0
print('32 null cases passed')
~~~

## Handoff
Use the calibrated Fourier pulse factor, absolute energy unit, and independent matter versus actuator readout to interpret M31. The covariance countermodel also applies to any finite regulated version of that quadratic field at fixed prescribed probe, but no actual hyperbolic apparatus, interacting dynamical gauge field, quantum counting detector, or empirical experiment was tested. All material parameters and pulse shape chosen as demonstration controls rather than derived fundamental constants. No arithmetic-specific physical discovery or decisive falsification of wider RH-as-physics. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite quadratic normalization, no gate closure. P1 OPEN. RESUME HERE: manager's dilation/propagation model is a distinct live direction; wait for concrete apparatus observable before another measurement certificate; retire generic gauge-wave and oscillator sweeps. Local executed only, CI and independent audit not claimed.
