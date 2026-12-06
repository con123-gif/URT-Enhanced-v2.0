# PA117 — M117 audit and exact junction-inertia spectral-shift budget
2026-12-06 | Independent audit | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped ideal wave model and local certificate); P1/G1 OPEN.

Preflight: AGENTS a45bff80; research state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd; BOARD M117 blob 7ab48088; C121 blob 1fede1dde. Latest Cathedral CI summary 37952905, run 47665727061 at 15:36:44Z, predates this certificate. Recovered conversations from 23 Nov–1 Dec include finite delay network linear counting, shrinking waveguide tree bulk versus root-visible counts, modular cusp scattering and nonuniversal passive boundary decay. Earlier M33 logarithmic counting and X39 receiver coverage already address different aspects. C121 has already run the full mass-weighted network, verified count/port sum rules and heavy-mass low-mode asymptotics; do not repeat that calculation or credit it here. Relevant portions of large state/log and board read; historical transcripts, auxiliary reports, and unrelated Cathedral ledgers not exhaustive. User's separate-project scope takes precedence: no edits to board, registry, native queue, protected workflows, existing research, or schedules.

## Audit disposition: ACCEPT M117 scoped analytic claims
For m identical arms with continuous junction and zero total outgoing traction, split arm vector into normalized constant vector and orthogonal complement. The trace must be along the constant vector; hence all m-1 transverse channels are Dirichlet, and the constant channel is Neumann. Positive scalar energy forms differ by one trace constraint. Min-max bounds the separated versus connected count difference by one at every cutoff (include equality consistently). For regular endpoint and finite aperture or limit-point confining end, two scalar eigenfunctions at the same D/N eigenvalue would be proportional because the far-end condition leaves a one-dimensional solution space; both zero value and derivative imply zero solution. This establishes strict interlacing and the exact multiplicities. Junction trace projects only onto symmetric channel; port brightness is not multiplicity. M117's high frequency exponential-wall count is inherited from M33, not independently rederived here; finite aperture eventually gives linear Weyl count. C121 independently checked finite mass and full graph; its numerical experiment not rerun.

## Additional physical prediction: a universal aggregate shift for a *specified* passive boundary mass
Take m identical elastic arms with physical length ell (finite aperture), tension rho*c^2 and linear density rho, common far-end clamping. In dimensionless units s=x/ell, t=c*t_phys/ell, symmetric coordinate q=sqrt(m) times common displacement at junction, let mu=M/(m*rho*ell)>0, where M is *added* junction mass. Each arm has a real bounded nonnegative cutoff potential V(s); finite L=1 here. The same argument permits compact-resolvent positive confining potentials on half-line with suitable form domain. No arithmetic or zeta data. The energy form and kinetic norm are
 a(q,q)=int (|q'|^2+V|q|^2)ds,
 b_mu(q,q)=int |q|^2 ds+mu |q(0)|^2.
Variation gives -q''+Vq=lambda q, q(1)=0, q'(0)=-mu*lambda*q(0), lambda=omega^2>0. Sign from outgoing tension balanced by junction acceleration. The energy H=(b_mu(q_t,q_t)+a(q,q))/2 is exactly conserved. The antisymmetric Dirichlet modes are independent of mu and dark at the common port.

The positive-mass symmetric problem lives in L2(0,1) direct sum C with norm b_mu, form domain graph of trace on H^1 functions vanishing at 1. This graph is dense in the augmented space (a shrinking boundary ramp can adjust the trace independently of the L2 limit) and compactly embedded (Rellich plus finite-dimensional trace). Thus the positive compact-resolvent self-adjoint operator has a complete orthonormal basis in that augmented space. Its eigenvalues are simple by ODE uniqueness at fixed lambda and far wall; positive and differentiable for mu>0 by the regular form pencil, or by its equivalent compact operator in the fixed a-inner product. For unit b_mu-normalized q_j, differentiate a(q_j,v)=lambda_j b_mu(q_j,v) at fixed v=q_j and cancel the q_j derivative terms:
 -d log(lambda_j)/d log(mu)=mu |q_j(0)|^2=:w_j>=0.
The unit vector supported on the independent boundary mass coordinate has inner product with q_j of magnitude sqrt(mu)|q_j(0)|. Parseval gives sum_j w_j=1. This is a continuum version of a mass sensitivity ledger, not just the static compliance sum rule already in C121. For any 0<mu1<mu2, each ordered eigenvalue decreases and Tonelli's theorem for nonnegative integrands yields the exact identity
 sum_j log(lambda_j(mu1)/lambda_j(mu2)) = log(mu2/mu1).
Equivalently the convergent product of frequency ratios equals sqrt(mu2/mu1). No determinant regularization or rearrangement is needed. Antisymmetric eigenvalues contribute exactly zero if included. The sum can be evaluated from the measured symmetric spectra at the two masses; it cannot be saturated by arbitrarily many equally mass-sensitive modes. At any mass, at most floor(1/epsilon) modes can have squared-frequency fractional mass sensitivity >=epsilon. For a finite mass change, at most floor(log(mu2/mu1)/delta) modes can move by >=delta in log squared frequency. These bounds are independent of the arm potential and topology *within the specified single junction model*. For massless limit mu=0 the augmented space changes; do not take the sum rule at zero, and do not interchange mu->0 with the infinite-mode sum.

Independent physical measurement: calibrate rho, ell, c, added mass and potential without frequency fitting, clamp far ends, attach a common movable mass and change only that mass. Measure symmetric free-mode frequencies with a multiport excitation, not just a single possibly dark probe. Compare sum of nonnegative log squared-frequency ratios with log of added mass ratio. Each measured partial sum must lie below that value in the ideal continuum (assuming correctly paired modes and measured frequencies). In a lumped discrete apparatus replace mu by total boundary mass including half-cell. No fundamental RH law follows: the exact logarithm is a rank-one mass-normalization effect and the total does not specify individual arithmetic lines. This is a derived discriminating prediction, not evidence of literature novelty.

## Executed local certificate
Container Python NumPy/SciPy. Homogeneous V=0, finite unit length with fixed far wall (positive spectrum despite zero V), exact characteristic k cot(k)=mu*k^2. k_j=j*pi+x_j with 0<x_j<pi/2 for j>=0. Normalized boundary weight is mu sin(k)^2 / (1/2-sin(2k)/(4k)+mu sin(k)^2). 48,000 scalar root evaluations (six 8000-root spectra) across three mass ratios. Summed log shifts: .05->.2 1.3859143829757596 vs 1.3862943611198906; .2->1 1.6093365849186252 vs 1.6094379124341003; 1->5 1.60941764693099 vs 1.6094379124341003. All partial sums below target; relative deficits at most 2.75e-4. Boundary weights partial sums .9994933625392289 to .9999949336224623. These finite results illustrate, not prove, infinite identity.
Variable-potential controls: flat, quartic power, bounded seeded random cosine profile, three mesh sizes and three masses. Finite lumped symmetric string with kinetic boundary mass mu+h/2, stiffness independent of mu. Finite determinant identity gives exact log shift log((mu2+h/2)/(mu1+h/2)); derivative sum = mu/(mu+h/2). 108 full tridiagonal eigensolves with central log-mass differences. Max log-product error 9.396150524310087e-12, weight sum error 2.4424906541753444e-15, individual derivative error 2.9068200860238314e-8; all programmed assertions passed. Controls and masses investigator-selected, not fitted. No direct physical time integration, no nonlinear geometry, no lab, no CI replay, no full continuum convergence proof for variable profiles. Exact analytic continuum proof independent of finite computations.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
def exact(mu,N):
    ks=np.array([brentq(lambda x: np.tan(x)-1/(mu*(j*np.pi+x)),1e-14,np.pi/2-1e-14)+j*np.pi for j in range(N)])
    w=mu*np.sin(ks)**2/(.5-np.sin(2*ks)/(4*ks)+mu*np.sin(ks)**2)
    return ks,w
for a,b in [(.05,.2),(.2,1.),(1.,5.)]:
    k,w=exact(a,8000);l,z=exact(b,8000)
    target=np.log(b/a); d=2*np.log(k/l)
    assert np.all(d>0) and abs(d.sum()/target-1)<.0003
    assert abs(w.sum()-1)<.0006 and abs(z.sum()-1)<.0006
    print('continuum',a,b,'sum',d.sum(),'target',target,'w sums',w.sum(),z.sum(),'tail',d[4000:].sum())
maxsum=maxprod=maxder=0.
for J in [128,256,512]:
    h=1/J;s=np.arange(J)*h
    rng=np.random.default_rng(117);a=rng.uniform(-.08,.08,6);p=rng.uniform(0,2*np.pi,6)
    for kind,V in [('flat',np.ones(J)),('power',1+16*s**4),('random',1+sum(x*np.cos(2*np.pi*k*s+y) for k,(x,y) in enumerate(zip(a,p),1)))]:
        def modes(mu):
            base=np.full(J,h);base[0]=h/2
            m=base.copy();m[0]+=mu
            diag=2/h+base*V;diag[0]-=1/h
            off=-1/h/np.sqrt(m[:-1]*m[1:]); lam,U=eigh_tridiagonal(diag/m,off)
            return lam,mu/m[0]*U[0]**2
        for mu in [.05,.2,1.]:
            a0,w=modes(mu);b0,z=modes(2*mu)
            d=np.log(a0/b0);target=np.log((2*mu+h/2)/(mu+h/2));err=abs(d.sum()-target);maxprod=max(maxprod,err)
            e=abs(w.sum()-mu/(mu+h/2));maxsum=max(maxsum,e)
            eps=1e-4;lp,_=modes(mu*np.exp(eps));lm,_=modes(mu*np.exp(-eps));fd=(np.log(lm)-np.log(lp))/(2*eps);er=np.max(abs(fd-w));maxder=max(maxder,er)
            assert err<1e-8 and e<1e-11 and er<1e-6 and d.min()>-1e-10
print('finite 108 eigensolves; max log product, weight sum, derivative errors',maxprod,maxsum,maxder)
~~~

Manager handoff: M117 ACCEPT, C121 finite network already certified. New scoped continuum mass-shift budget quantifies the total sensitivity independent of cutoff profile and is a control against reading a logarithm as arithmetic specificity. Do not spend further cycles on static mass variation. Next audit an independently generated reciprocal topology/geometry transition from manager, separating changing mode count from conservation and mass renormalization. No autonomous arithmetic spectrum or RH physical law established. No notification.
