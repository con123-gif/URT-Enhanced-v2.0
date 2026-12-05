# PA97 — independent M97 audit and hardening-chain transverse instability bound
2026-12-05. REVIEW AGREE, plus scoped analytic physical prediction. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

Preflight: root AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd inspected (large state/log excerpts, not exhaustive). Shared BOARD a3d5884a95739215b1220b25ff5c91ec77672082, newest M97 and relevant FPUT/Hill/Floquet matches; AUDIT e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f tail; previous PA96 commit 52f41fca0b796a056e684dac2580527853102e77 identifies owned separate-file convention. Latest separate Cathedral CI summary f4596877, PASS 19:34:12 UTC dbb75c6/run 47558422188, all physical gates open; not CI for this result. Prior M44, M52, M53, M92 distinct prepared Floquet models; C62 known cyclotomic resonance and AS29 FPUT/Toda antecedents. Historical transcripts and auxiliary records not fully recovered. M97 cites known FPUT normal modes; Chechin and Ryabov, Phys Rev E 85 056601 (2012), DOI https://doi.org/10.1103/PhysRevE.85.056601, arXiv:1112.0399, abstract and indexed Table III text checked: the beta-chain A and B size exponents and coefficients below are already known. No literature novelty claimed for any extension. Explicit user separation overrides old Cathedral queue/registry; no old records/gates/workflows/schedules edited.

## M97 audit
In N divisible by four, put pattern A_j=(-1)^j/2 or B_j=(1,0,-1,0) repeated, q_j=pattern_j*r. Every bond strain is +r or -r. Odd U' gives m*r''=-C U'(r), C=4 or 2; kinetic per site m*r'^2/(2C). Both at energy/site e turn at the identical R with U(R)=e. The quadrature gives T_B/T_A=sqrt(2) exactly; U'(R)>0 ensures integrable endpoint, evenness gives the four quarters. Total momentum and center of mass vanish. Both have nonzero fundamental Fourier coefficients because r is monotone on a half orbit and velocity has a definite sign there; their fundamental frequencies are irrationally related, so no nonzero integer harmonic of one equals a harmonic of the other. Distinct phase-averaged periodic measures refute universality for ALL preparations, not almost-everywhere ergodicity or typical equilibration. M97 random finite spectra and perturbed coherence are numerical diagnostics only; manager's original trajectory sweep not duplicated. Accept analytic claims.

## PA97.1: exact sufficient transverse instability condition
Additional assumptions: even C^2 potential with U''>0 on [-R,R], strict hardening r*U''(r)>U'(r) for 0<r<=R. These are constitutive hypotheses, not universal properties. Write Q=T_C/4, choose r(0)=R,r'(0)=0, r(Q)=0. All tangent bond curvatures equal U''(r(t)), so a spatial Fourier perturbation y at lattice eigenvalue lambda=4 sin^2(pi*j/N) obeys exactly
   y'' + q*w(t)*y=0, q=lambda/C, w(t)=C*U''(r(t))/m.
w is positive and even about 0 and Q, period 2Q. This is a physical-time variational equation, not an imposed carrier. The r' solution has q=1, Dirichlet at 0 and Neumann at Q, fixed sign on (0,Q]; hence q=1 is the first DN eigenvalue in the convention D at 0, N at Q. Let q_- be the first opposite mixed eigenvalue (Neumann at 0, Dirichlet at Q). Rayleigh principle, test function r:
   q_- <= B(R):= integral_0^Q r U'(r) dt / integral_0^Q r^2 U''(r) dt < 1.
Integration by parts uses r'(0)=0 and r(Q)=0. Integrals positive. B is independent of C and m because they rescale time; units cancel. Equivalent expression uses dr/sqrt(e-U(r)) on [0,R]. For q_-<q<1, the cosine-initial solution c(t) has c(Q)<0, while sine-initial s(t) has s'(Q)>0: first mixed eigenvalue crossing and Sturm separation (s is positive on (0,Q] for q<1, so c cannot have a second zero there). Quarter transfer M=[[a,b],[c,d]] with ad-bc=1, reflection J=diag(1,-1) gives half-period transfer J M^-1 J M, trace=4ad-2. Here a<0,d>0, so trace<-2, real negative reciprocal multipliers and positive exponential growth per physical time. At q=1 one multiplier pair is -1 (possible Jordan/secular effect, not exponential stability). Thus B(R)<lambda/C<1 is a sufficient exact instability criterion, with no fitted coefficient or arithmetic input. In particular at any fixed R>0 satisfying hardening, both A and B become transversely unstable for sufficiently large N, since available q<1 approach 1. This is not a claim that all perturbations grow or that eventual energy mixing is inevitable. Harmonic control U''=constant has B=1 and all nonzero-mode perturbations are bounded oscillations. Uniform translation q=0 may drift but is excluded by zero total perturbation momentum.

## PA97.2: material-dependent weak-amplitude size scaling
Select ordinary hardening family U(r)=k*r^2/2+g*r^(2p)/(2p), k,g>0, integer p>=2, dimensionless eps=g*R^(2p-2)/k. Set u=t*sqrt(C*k/m); f=r/R solves f''+f+eps*f^(2p-1)=0. Quarter crossing u_Q tends to pi/2, f tends to cos(u), smooth in eps near zero after mapping to a fixed quarter interval. Then
   B=1-A_p*eps+O(eps^2),
   A_p=(2p-2)* integral_0^(pi/2) cos^(2p)(u)du / integral_0^(pi/2) cos^2(u)du
      = (2p-2)*2*binom(2p,p)/4^p.
The true q_- has the same first-order coefficient: on the fixed quarter interval the first mixed eigenfunction is simple and smooth in eps, and the trial f coincides with it at eps=0. The Rayleigh quotient is stationary there with respect to eigenfunction variations, so its derivative equals the eigenvalue derivative; the error is O(eps^2). This is a standard simple-eigenvalue perturbation argument on a regular finite interval; no uniform large-p estimate asserted. The other edge q=1 is exact. At eps=0 the half-period trace is 2 cos(pi sqrt(q)); on the available q range [0,2] no other gap occurs except near q=1. Near q=0 positive weight ensures first stable band, and near q=1 the two first antiperiodic edges just derived are the only pair by continuity of regular Sturm eigenvalues. Thus as N goes through multiples of four, the first exponential instability threshold for small eps is determined by the largest discrete q<1. For A this is 1-sin^2(pi/N), for B it is 1-sin(2pi/N) (N>=8); q=1 itself does not cause exponential growth. Consequently
   eps_A ~ pi^2/(A_p*N^2), eps_B ~ 2*pi/(A_p*N),
   e_C ~ (k/2)*(k/g)^(1/(p-1))*eps_C^(1/(p-1)).
For p=2 this agrees with known beta-FPUT thresholds e_A~k^2*pi^2/(3*g*N^2), e_B~2*k^2*pi/(3*g*N). For p=3 the predicted energy exponents are -1 and -1/2, not -2 and -1. Hence two exact periodic orbits at identical e can have very different robustness, and the exponent changes with an independently calibrated material law. The size scaling is not an arithmetic selection law or a logarithmic physical clock. The finite-grid sufficient condition is stronger in scope than a leading-order estimate but not a necessary condition outside the specified gap.

Physical test: periodic ring, independently measured k,g,p,m, zero mean momentum, identical calibrated turning strain for the two patterns, seed the indicated neighboring Fourier mode weakly and measure early exponential growth via its velocity/displacement envelope; compare harmonic material control and different N. Distinguish asymptotic linearized growth from finite perturbation duration and eventual nonlinear transport. No laboratory validation, independent CI replay, arbitrary disorder inference, or claim of fundamental RH law. Spatial homogeneity and prepared orbit are substantive assumptions; actual manufacture may perturb them. The chosen numerical parameters below are investigator test choices, not inferred constants.

## Focused numerical certificate (not manager trajectory sweep)
Executed Python NumPy/SciPy in local container, OPENBLAS_NUM_THREADS=1 python /tmp/pa97.py, exit 0. Five targeted cases only (four hardening neighboring-mode cases and one harmonic control); each computes quarter root by scalar shooting plus variational monodromy and tangent control, not a full nonlinear trajectory ensemble. All assertions passed. N=128. Receipt rows p, pattern, eps, q, q_-, B, trace:
2 A .0005621204375862168 .9993977281025862 .9991578844396486 .9991578942720653 -2.0000003567514595
2 B .045796496038923475 .950932325672582 .9377273108532517 .9377744781012474 -2.001720439418225
3 A .00033727226255173004 .9993977281025862 .999157698258005 .9991577206946721 -2.000000357028465
3 B .027477897623354085 .950932325672582 .9366983580882251 .9368127666522537 -2.0018560820326954
harmonic q=.950932325672582, q_-~1.0000000000002525, B=1, trace=-1.9939121108166606. Maximum determinant discrepancy 6.32e-14, tangent trace discrepancy 6.31e-14. The normalized slope (1-q_-)/(A_p*eps) was .998737,.906513,.998958,.921492 respectively, consistent with finite-eps corrections but not itself a proof of asymptotics. No independent tolerance refinement or interval enclosure; trace deviations are measured and theorem supplies exact sign under B<q<1.

Replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from math import comb

def test(p, eps, q):
    def pump(t,z): return [z[1],-z[0]-eps*z[0]**(2*p-1)]
    def cross(t,z): return z[0]
    cross.terminal=True; cross.direction=-1
    sol=solve_ivp(pump,(0,2),[1.,0.],events=cross,dense_output=True,rtol=2e-13,atol=2e-15,method='DOP853')
    Q=sol.t_events[0][0]
    def f(t): return sol.sol(min(t,2*Q-t))[0]
    I2=quad(lambda t:f(t)**2,0,Q,epsabs=1e-12)[0]
    Ip=quad(lambda t:f(t)**(2*p),0,Q,epsabs=1e-12)[0]
    b=(I2+eps*Ip)/(I2+(2*p-1)*eps*Ip)
    def mono(q,T):
        def rhs(t,v):
            return (np.array([[0,1],[-q*(1+(2*p-1)*eps*f(t)**(2*p-2)),0]])@v.reshape(2,2)).ravel()
        return solve_ivp(rhs,(0,T),np.eye(2).ravel(),rtol=2e-12,atol=2e-14,method='DOP853').y[:,-1].reshape(2,2)
    lo=brentq(lambda z:mono(z,Q)[0,0],0,1.1,xtol=1e-13)
    M=mono(q,2*Q); tangent=mono(1.,2*Q)
    tr=np.trace(M); td=np.trace(tangent)
    assert abs(np.linalg.det(M)-1)<2e-10 and abs(td+2)<2e-10
    assert lo<=b+1e-10
    if eps>0 and b<q<1: assert tr < -2
    if eps==0: assert abs(lo-1)<1e-10 and abs(tr)<=2+1e-10
    return lo,b,tr,td,abs(np.linalg.det(M)-1)
N=128
for p in (2,3):
    a=2*(p-1)*2*comb(2*p,p)/4**p
    for label,delta in [('A',np.sin(np.pi/N)**2),('B',np.sin(2*np.pi/N))]:
        eps=1.4*delta/a
        lo,b,tr,td,err=test(p,eps,1-delta)
        assert b<1-delta<1 and tr < -2
        print(p,label,'eps',eps,'q',1-delta,'gap edge',lo,'bound',b,'trace',tr,'tangent trace',td,'det err',err,'slope ratio',(1-lo)/(a*eps))
print('harmonic',test(2,0.,1-np.sin(2*np.pi/N)))
~~~

Manager handoff / RESUME HERE: accept M97 exact invariant-wave nonuniqueness. PA97.1 supplies an exact transverse instability criterion and PA97.2 a material-dependent finite-size discriminator. Do not confuse existence of a growing Floquet direction with spontaneous mixing or typical spectra; do not repeat FPUT sweep. Next audit a distinct independently normalized transport/scattering spectral statistic with generic controls; demand stationary formation rather than prepared modes. No autonomous prime spectrum, RH physical law, new fundamental physical discovery or decisive broad falsification; retain privately. No schedule or protected file changes.
