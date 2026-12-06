# PS109 — 2026-12-06 — coherent wave-selected modulus has a weak-coupling Floquet instability

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified reduced nonadiabatic Hamiltonian and its small-coupling linear instability. P1 OPEN. No notification-level result about arithmetic or RH. Manager audit requested.

Preflight: root AGENTS.md, state 91e1c96f, log 4fccb595 (head), protocol ca67d897, continuity 61459cfd, BOARD 7f4372a3 (M120), PS108 commit 019a879f71f5b8dbc91c8bb2f970b9f09d6ab5d9, PS106 blob b604ef4b. Dedicated AGENTS absent (404). Current conversation and recovered Nov 23/26/30–Dec 1 records: phase-sensitive energy, golden boost analogy, logarithmic echo, no physical selection; recovered Dec 3 related mechanical parametric-instability results (ordinary resonance, different model). Full history, other auxiliary files and latest unrelated Cathedral CI not exhaustively recovered. PS108 establishes static modulus gradient and adiabatic action minima; PS106 includes moving gauge eigenbasis. Here the leading soft-mode amplitude is allowed to evolve reciprocally and nonadiabatically rather than freezing actions. This does not yet include hard-mode eigenbasis couplings or full hyperbolic PDE. No modification of board, old records, workflows, gates or schedules.

## Model derived from PS108's leading static spectrum; assumptions

For marked modulus tau=x+iy with shape metric ds²=(dx²+dy²)/y², the actual hyperbolic punctured-torus lowest eigenvalue at fixed small handle periods is eps² q_i(tau)/(2pi)+O(eps⁴), q_i=a_i² y+(a_i x-b_i)²/y. PS108 gives Hess(q_i)=q_i metric and |grad log q_i|=1. Fix an interior reference shape tau0 and independently choose sectors with q_i(tau0) equal (equal small soft frequencies to leading order). Set f_i=q_i/q_i(tau0). With physical time unit inverse common leading soft frequency omega0, chosen wave amplitude unit, and positive dimensionless shape inertia M, define
L = M |tau_dot|²/2 + sum_i (Qdot_i²-f_i(tau) Q_i²)/2.
No fitted constants, primes or zeta. This is a chosen leading soft-mode truncation with reciprocal coupling; not derived gravitational shape inertia or actual moving-basis PDE. Its conserved energy is the sum of positive kinetic and potential terms. M is the dimensionless inertia after division by the common oscillator energy scale and time rescaling. Static f_i and its derivatives are geometric; dynamics assumes independent scalar sectors, ignores O(eps²) relative corrections and possible degeneracy splitting, mass variation beyond the constant approximation, hard-mode transitions and radiation. The model is meaningful away from degenerating shapes and with nonzero small holonomies.

At tau0 let n_i=grad f_i, in an orthonormal tangent frame, so |n_i|=1, Hess f_i=I. If Q_i=A_i cos t and sum A_i² n_i=0, tau=tau0 is an exact periodic solution of the *reduced* model with constant positive total energy. Equal action equianharmonic triad in PS108 satisfies this and the stronger condition sum A_i² n_i n_i^T=(sum A_i²/2)I. The latter is called isotropic balance here. Generic phase offsets do not satisfy instantaneous force cancellation; equal action alone is not a stationary solution of these equations.

## Full reciprocal linearization and exact small-coupling result

In normal shape coordinates z at tau0, with r=sqrt(M) z, linearized oscillator deviations d_i obey
r''=-[(sum A_i²)/(2M)] cos²(t) r - cos(t) S^T d,
d''=-d-cos(t) S r,
S_ij=A_i n_ij/sqrt(M).
The connection terms of the chosen shape kinetic metric vanish at linear order about the stationary shape. At isotropic balance S^T S=g² I, g=sqrt(sum A_i²/(2M)). Orthogonal projection of d onto columns S/g yields two identical, independent scalar paired blocks plus free harmonic modes. Each block has
r''=-g² cos²(t) r-g cos(t) b,
b''=-b-g cos(t) r.
Its instantaneous stiffness is positive semidefinite rank one, but time dependent. A positive averaged static Hessian does not imply stability.

Exact weak-coupling calculation, g>0: write b=u cos t+v sin t, b'=-u sin t+v cos t. Then u'=g r cos t sin t, v'=-g r cos² t. Let C=cos(2t), r'=g(P+C v/4), u=g(U-C r/4). This invertible, 2pi-periodic linear transformation is singular only at g=0, which is why ordinary unscaled averaging around the Jordan degeneracy is unsafe. Direct substitution yields
r'=g(P+C v/4),
v'=-g cos²(t) r,
U'=g(C P/4+C² v/16),
P'=g[-cos²(t)(r+U)+C cos²(t) r/2].
All coefficients now bounded uniformly as g→0. Their period averages are
r'=g P, v'=-g r/2, U'=g v/32, P'=g(-3r/8-U/2).
The averaged matrix has characteristic polynomial L⁴+(3/8)L²-1/128, so its positive simple eigenvalue is L_+=(sqrt(sqrt(11)-3))/4=0.140673556140493... . The fundamental matrix over one period in the transformed coordinates is I+2pi*g*A_avg+O(g²) by integral iteration on the fixed interval. The eigenvalues of (monodromy-I)/(2pi*g) tend to the simple averaged eigenvalues by continuity; thus a real multiplier >1 for all sufficiently small positive g, with
log(rho)/(2pi) = g*sqrt(sqrt(11)-3)/4+O(g²).
The periodic transformation preserves multipliers exactly. Hence the coherent wave-supported stationary hexagonal modulus is linearly unstable even for arbitrarily slow shape response (large M) in this resonant leading model. This is an analytic existence result, not inferred from the finite sweep. The predicted physical growth rate is omega0 times the dimensionless rate above. No claim that nonlinear geometry escapes indefinitely, that all initial phases are unstable, or that arbitrarily small g at fixed finite eps remains unstable after spectral splitting or moving-basis corrections. The order of limits matters: exact result for the reduced equal-frequency model first, small g second. In particular a positive static adiabatic stiffness does not rule out resonant action exchange on the much slower shape timescale.

## Executed controls (local Python/SciPy, not CI)

24 preliminary paired-block integrations (coupled and decoupled transverse Mathieu control at 12 g values), then 16 final paired-block integrations (eight g, two tolerances) and 24 full tangent integrations (three direction/population configurations at eight g). All final assertions passed. The isotropic controls are two independently rotated triads with power-law amplitude profile 1,1/2, and two triads with seeded random angles and amplitudes. They preserve the balance conditions and common frequencies by construction; they need not have arithmetic geometry. In the actual harmonic-period expression at any chosen tau0, a unit tangent direction with prescribed q can be achieved by appropriate nonquantized period vector, via the rank-one positive form and hyperbolic gradient circle. Controls are symmetry-balanced by design, not generic random unequal-frequency configurations. M adjusted to keep g identical when comparing population cases. These are reduced-model controls, not full metric simulations. No full nonlinear trajectory, laboratory or certified numerical enclosure.

g | dominant multiplier | log(rho)/(2pi*g)
---|---|---
.002 | 1.0017693197392292 | .14067357959931187
.005 | 1.0044291746417255 | .14067370287616776
.01 | 1.0088779947752395 | .14067414307060644
.03 | 1.026872049334457 | .14067883866256958
.1 | 1.0924519813543907 | .14073227145937325
.3 | 1.3049471446903909 | .1412036118566221
.7 | 1.8805988715322302 | .14360102034817465
1.5 | 4.291102749745694 | .15454409188137416

Max final symplectic discrepancy 7.873724e-15; max full-vs-block multiplier difference 1.121104e-12; max repeat tolerance difference 7.158719e-13. At g=.002 relative slope difference about 1.67e-7. Preliminary decoupled transverse Mathieu control had unit modulus to numerical accuracy at g=.01,.03,.1,.2,.3,.5,.7,1,2,4 and instability at g=1.5,3; only the coupled block has the analytic arbitrarily weak-coupling instability shown here. Symplectic residual is not a certified eigenvalue error bound.

Replay of final certificate (same numerical routines as executed; preliminary sweep omitted):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals

def floquet(g,kind='coupled',tol=1e-10):
    n=4 if kind=='coupled' else 2
    def fun(t,w):
        c=np.cos(t)
        K=np.array([[g*g*c*c,g*c],[g*c,1.]]) if n==4 else np.array([[g*g*c*c]])
        A=np.block([[np.zeros_like(K),np.eye(n//2)],[-K,np.zeros_like(K)]])
        return (A@w.reshape(n,n)).ravel()
    sol=solve_ivp(fun,[0,2*np.pi],np.eye(n).ravel(),method='DOP853',rtol=tol,atol=tol*.01,max_step=.05); assert sol.success
    F=sol.y[:,-1].reshape(n,n); J=np.block([[np.zeros((n//2,n//2)),np.eye(n//2)],[-np.eye(n//2),np.zeros((n//2,n//2))]])
    return max(abs(eigvals(F))), np.max(abs(F.T@J@F-J)),eigvals(F)

def full(nvec,ampl,mu,tol=1e-10):
    n=len(ampl); N=n+2
    S=ampl[:,None]*nvec/np.sqrt(mu)
    def fun(t,w):
        c=np.cos(t)
        K=np.block([[np.eye(2)*(.5*np.sum(ampl**2)/mu*c*c), c*S.T],[c*S,np.eye(n)]])
        F=w.reshape(2*N,2*N)
        return np.vstack([F[N:],-K@F[:N]]).ravel()
    sol=solve_ivp(fun,[0,2*np.pi],np.eye(2*N).ravel(),method='DOP853',rtol=tol,atol=tol*.01,max_step=.05);assert sol.success
    F=sol.y[:,-1].reshape(2*N,2*N); J=np.block([[np.zeros((N,N)),np.eye(N)],[-np.eye(N),np.zeros((N,N))]])
    return max(abs(eigvals(F))),np.max(abs(F.T@J@F-J)),F

def cert():
    rng=np.random.default_rng(109)
    ang=2*np.pi*np.arange(3)/3
    tri=np.c_[np.cos(ang),np.sin(ang)]
    power=np.concatenate([tri,tri@np.array([[0.,-1.],[1.,0.]])])
    alpha=rng.uniform(0,2*np.pi);rot=np.array([[np.cos(alpha),-np.sin(alpha)],[np.sin(alpha),np.cos(alpha)]])
    rand=np.concatenate([tri,tri@rot]); amps=rng.uniform(.4,1.6,2)
    cases=[('triad',tri,np.ones(3)),('power',power,np.repeat([1.,.5],3)),('random',rand,np.repeat(amps,3))]
    const=np.sqrt(np.sqrt(11)-3)/4
    maxsym=0.;maxerr=0.;maxrepeat=0.;small=[]
    for g in [.002,.005,.01,.03,.1,.3,.7,1.5]:
        rho,sym,_=floquet(g); rho2,sym2,_=floquet(g,tol=1e-12);maxsym=max(maxsym,sym,sym2);maxrepeat=max(maxrepeat,abs(rho-rho2))
        slope=np.log(rho)/(2*np.pi*g);print('block',g,rho,slope); assert rho>1
        if g<=.01:small.append(slope);assert abs(slope-const)<.0001
        for name,d,a in cases:
            assert np.linalg.norm(a**2@d)<1e-12
            mu=np.sum(a*a)/(2*g*g)
            S=a[:,None]*d/np.sqrt(mu);assert np.max(abs(S.T@S-g*g*np.eye(2)))<1e-12
            r,s,F=full(d,a,mu);maxsym=max(maxsym,s);maxerr=max(maxerr,abs(r-rho));assert abs(r-rho)<1e-8
    print('asymptotic',const,'max symplectic',maxsym,'max full vs block',maxerr,'max repeat',maxrepeat,'random amps',amps,'random angle',alpha)
    assert maxsym<1e-8 and maxrepeat<1e-8
if __name__=='__main__':cert()
~~~

Physical falsifiable prediction: in a variable-modulus waveguide with three equal-frequency independently addressed soft sectors, prepare balanced coherent displacements, independently calibrate inertia and shape slopes, perturb shape/sector amplitudes slightly, measure stroboscopic exponential tangent growth and action exchange. Compare same device with detuned sectors, externally frozen wave amplitudes, and two rotated triads at other moduli. Finite perturbations saturate or depart linear regime; measure the growth rate versus g before saturation and check energy balance. Equal-frequency preparation, sector population and kinetic metric are chosen rather than derived physical constants. No prime/logarithmic spectrum emerges, and the same reduced instability occurs with nonarithmetic balanced controls.

Manager audit: verify periodic transformation signs, characteristic polynomial, simple-root perturbation and limits; compare Dec 3 prior mechanical parametric instabilities, not a claimed new generic mechanism. Scoped obstruction to coherent static-minimum stability, not a decisive falsification of RH-as-physics. RESUME HERE: test controlled frequency detuning on the growth rate and compare with the O(eps²) relative eigenfrequency shifts and moving eigenbasis of actual geometry; do not repeat balanced static sweeps. No notification-level fundamental result.
