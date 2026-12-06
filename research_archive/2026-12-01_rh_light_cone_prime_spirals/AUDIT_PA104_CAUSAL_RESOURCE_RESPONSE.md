# PA104 — 2026-12-06 — global resource projection versus local mechanical mediation

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated analytical and finite-model results. P1/G1 OPEN. Manager handoff; no substantial fundamental discovery or decisive broad falsification, no notification.

## Continuity and scope

Read root AGENTS, opening state 91e1c96f/log 4fccb595/protocol ca67d897/continuity 61459cfd, latest BOARD M104 (commit 896a9b4e31e5cbc8463d2ef38de3de198cb73f70), preceding PA103 ac29c133 and PA102 long-range phase record, AS108 9d9a589b. Separate project AGENTS path 404. CI summary 0cab0ee1: PASS on M104 commit 896a9b4 at 02:40:11Z, run 47597400414; does not certify this independent experiment. No complete historical retrieval or all auxiliary records; no novelty claim. Earlier PA102 concerned temporal phase tails, PA103 phase-dependent stability, M104 signed current in global constraint, AS108 bath spectral exponent. Here distance dependence of short-time material response is the discriminator, not another manager transport sweep. Prior records, old gates, board, workflows and schedules preserved. User's separate physics lane overrides Cathedral queue and registry changes.

## Independent M104 review — AGREE, scoped

Write bond stress s_i=k_i d_i and P_i=k_i' d_i²/2=g x_i w_i d_i². Differentiating half-bond site energy gives v_i(s_i-s_(i-1)) plus half adjacent bond derivatives. Collecting terms yields J_(i-1)-J_i+(P_(i-1)+P_i)/2 with J_i=-s_i(v_i+v_(i+1))/2. Summing right of cut gives exactly J_cut+P_cut/2+sum right interior P. Geometry kinetic derivative equals -sum P since w tangent and w·x=0. Chain momentum telescopes. Discrete Fourier convention: S_l=sum_j s_j exp(-2pi i jl/L), same for Z; sum_j s_j z_j=(1/L)sum_l Re(S_l conj Z_l), real samples double paired interior bins, not DC or Nyquist (for odd L no Nyquist). M104 code uses even L. The midpoint product differs from trapezoid product by a numerical quadrature correction; neither is automatically the exact continuous time integral. This signed cospectrum is not a nonnegative energy spectral measure; negative bins are physically admissible but not separately identifiable normal-mode energy. M104 reports author-executed 48 integrations, not rerun here. Accept identities. Its global sphere projection is explicitly an idealization; it has no locally mediated propagation guarantee.

## Exact distance-order discriminator

Use M104's free N-mass chain with initially zero displacement, velocity v0 localized at site j, all geometry velocities zero, positive x0_i and norm(x0)=1, k_i=b_i+g x_i², positive b_i,g,M. Indices zero based; a_i=(D v0)_i=v0_(i+1)-v0_i, S=sum x0_i² a_i²>0. Use scaled M104 units: time sqrt(m/K), displacement ell, energy K ell²; g,b,C scaled stiffnesses; M effective inertia. No arithmetic input.

The exact projected acceleration M x''=-g P_x(x d²)-M |x'|² x implies d_i=a_i t+O(t³) and x'=O(t³). Symmetry (time reversal combined with chain displacement inversion) makes x even and u odd in t. Consequently

 x_i(t)-x0_i = -g x0_i (a_i²-S)t⁴/(12 M)+O(t⁶).

For EVERY initially unstrained-by-velocity bond i outside support(a), the change in stiffness is

 delta k_i = +g² x0_i² S t⁴/(6 M)+O(t⁶).

Positive leading coefficient, independent of graph distance except prepared x0_i. All remote nonzero resource coordinates respond at the same Taylor order even before their own strain has appreciably changed. This is the constraint reaction transmitted through the global projector, not a local energy signal with finite travel time. It is not a violation of conservation, nor a claim of physically realizable superluminal signalling. This exact property means the global model cannot independently justify distance-dependent causal mediation.

Matched local mediator control: remove global sphere constraint; let q=x0+y, with independent finite inertias M at each bond, k_i=b_i+g q_i². Add nearest-neighbor mediator spring energy C/2 sum (y_(i+1)-y_i)², C>0, initially relaxed (equivalently springs with rest offsets x0_(i+1)-x0_i). Geometry kinetic energy M/2 sum y_i'². The two-channel Hamiltonian is positive and autonomous. Geometry equation M y_i''=-g q_i d_i²+C Lap y_i, Lap the free nearest-neighbor second difference. Total energy conserved by reciprocal work plus mediator current; total rail momentum conserved. Local control does NOT impose a conserved global sum q_i²; this changes the physical constraint intentionally. Frozen control holds q=x0 with no geometry work. All three have same initial stiffness, initial energy and impulse. No claim these are equivalent resource mechanisms.

For impulse at site j=2, a has support on bonds 1,2. For target i=2+r on right, r>=1, analytic Taylor expansion of the rail equation shows d_i=O(t^(2r+1)): the initial velocity propagates one bond further at each two time derivatives; time-varying k_i analytic and bounded does not reduce the minimum order. More formally induct on Taylor degree using the tridiagonal rail acceleration and zero initial displacement. Thus direct local force -g q_i d_i² contributes only at order t^(4r+2) to y_i'', or t^(4r+4) to y_i. Nearest-neighbor mediator propagation is faster in Taylor order, at t^(4+2r). Induct on Taylor degree in mediator equation: at r=0 the source leading term is -g x0_2 a_2² t⁴/(12M); the diagonal Lap term and farther neighbor do not affect the leading remote coefficient; each step integrates twice and multiplies by C/M. Unique shortest path on right gives

 y_(2+r) = -2g x0_2 a_2² (C/M)^r t^(4+2r) / [M (4+2r)!] + O(t^(6+2r)).
 delta k_(2+r) = -4g² x0_(2+r) x0_2 a_2² (C/M)^r t^(4+2r) / [M (4+2r)!] + O(t^(6+2r)).

Thus a positive distance-independent fourth-order stiffness increase is replaced by a negative, distance-order-suppressed response with an independently calibrated local mediator. Frozen delta k is identically zero. Lattice ODE has analytic tails, not an exact relativistic light cone; this is a short-time asymptotic, not a universal front velocity. Its signs/coefficients require the specified positive coordinates, local spring signs, relaxed geometry and zero initial strain. An experimental discrimination would use a localized rail impulse and independently calibrated weak local stiffness probes (probe backaction must be extrapolated to zero), repeated at increasing distance. Hold initial rail material, inertia and impulse fixed; compare global linkage to nearest-neighbor finite-inertia linkages and clamped geometry. Test early-time slopes and signs, not fitted zeta frequencies. The probe observable is stiffness inferred from local calibrated force/strain response, not a direct measurement of transmitted wave energy; this calculation does not simulate probe dynamics. Arbitrary model coefficients are chosen controls, not fitted constants or universal predictions. No prime-log spectrum, RH proof, or established physical law.

## Executed certificate

Python/NumPy/SciPy DOP853 in local container, seed 10411. Three baseline profiles uniform, inverse square-root power, random, each uniform/random positive allocation; 18 model preparations with two integration tolerances = 36 integrations. N=20, g=4, M=1.5, C=1.2, times .0125,.025,.05,.1. Offset coordinate y used for stable small-signal stiffness measurement g*y*(2*x+y). Check analytical ratios at distances 1..5 for sphere, distances 1..3 for local; local farther tiny signals not asserted. All assertions passed. Maximum relative energy error 1.2212453270876722e-15. Largest difference of numerical leading-coefficient ratios between integration tolerances across all targets 3.862747912265452e-08 (reported, not independently bounded). At t=.0125 max sphere ratio error 1.2909820347373202e-4, local distances 1..3 max 6.826663439185587e-5. Uniform baseline/allocation, r=3 at t=.1: sphere delta k=+9.80150858648344e-7, local=-3.167980056974424e-17; eleven orders of magnitude difference in magnitude with opposite signs. Frozen zero. No long-time propagation, wavefront speed, thermodynamic limit, real probe, laboratory validation or independent CI replay. Global and local mechanisms differ in constraint; this is a comparison of causal architecture, not proof that the same conserved resource can be realized locally. Absolute tolerance and model scale are numerical choices. Historical retrieval not exhaustive. No literature novelty asserted.

## Replay (executed)

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import factorial
rng=np.random.default_rng(10411)
N=20; B=N-1; g=4.; M=1.5; C=1.2
v0=np.zeros(N);v0[2]=1.
a=np.diff(v0); src=np.flatnonzero(a); targets=np.arange(3,8)
def lap(y):
    d=np.diff(y);return np.r_[d,0.]-np.r_[0.,d]
def run(b,x,kind,times,rtol):
    init=np.r_[np.zeros(N),v0,np.zeros(2*B)]
    def rhs(t,z):
        u,v,y,w=np.split(z,[N,2*N,2*N+B]); q=x+y; d=np.diff(u); k=b+g*q*q; s=k*d
        F=g*q*d*d
        if kind=='sphere': G=-(F-q*(q@F))/M-q*(w@w)
        elif kind=='local': G=(-F+C*lap(y))/M
        else: G=np.zeros(B)
        return np.r_[v,np.r_[s,0.]-np.r_[0.,s],w,G]
    sol=solve_ivp(rhs,[0,times[-1]],init,t_eval=times,method='DOP853',rtol=rtol,atol=1e-30)
    assert sol.success
    u,v,y,w=np.split(sol.y,[N,2*N,2*N+B],axis=0); q=x[:,None]+y;d=np.diff(u,axis=0)
    E=.5*((v*v).sum(0)+((b[:,None]+g*q*q)*d*d).sum(0)+M*(w*w).sum(0))
    if kind=='local': E+=.5*C*(np.diff(y,axis=0)**2).sum(0)
    er=np.max(abs(E/.5-1)); assert er<1e-10
    if kind=='sphere': assert max(np.max(abs((q*q).sum(0)-1)),np.max(abs((q*w).sum(0))))<1e-10
    return g*y*(2*x[:,None]+y),er
profiles={'uniform':np.ones(B),'power':np.arange(1,B+1)**(-.5),'random':rng.uniform(.5,1.5,B)}
times=np.array([.0125,.025,.05,.1]); errors=[]; refs=[]; srat=[]; lrat=[]
for name,b in profiles.items():
    b=b/b.mean()
    for xraw in [np.ones(B),rng.uniform(.5,1.5,B)]:
        x=xraw/np.linalg.norm(xraw); S=np.sum(x*x*a*a)
        sc=g*g*x[targets]**2*S/(6*M)
        dist=targets-2
        lc=np.array([-4*g*g*x[i]*x[2]*a[2]**2*(C/M)**int(d)/(M*factorial(4+2*int(d))) for i,d in zip(targets,dist)])
        predS=sc[:,None]*times[None,:]**4
        predL=lc[:,None]*times[None,:]**(4+2*dist[:,None])
        for kind,pred in [('sphere',predS),('local',predL),('frozen',None)]:
            r,e=run(b,x,kind,times,2e-12); rr,ee=run(b,x,kind,times,2e-13); errors += [e,ee]
            if pred is None: assert np.all(r==0) and np.all(rr==0);continue
            rat=rr[targets]/pred; ref=np.max(abs((r[targets]-rr[targets])/pred)); refs.append(ref)
            if kind=='sphere': sel=rat; srat.append(sel); assert np.max(abs(sel[:,0]-1))<.002 and np.max(abs(sel[:,-1]-1))<.03
            else: sel=rat[:3]; lrat.append(sel); assert np.max(abs(sel[:,0]-1))<.002 and np.max(abs(sel[:,-1]-1))<.03
            print(name,kind,'S',S,'rat d1..3 small/large',np.round(rat[:3,0],8),np.round(rat[:3,-1],8),'remote d3 at .1',rr[targets[2],-1])
print('max energy rel error',max(errors),'max ratio refinement all targets',max(refs))
print('max sphere and local d<=3 small-time ratio errors',max(np.max(abs(r[:,0]-1)) for r in srat),max(np.max(abs(r[:,0]-1)) for r in lrat))
~~~

## RESUME HERE — manager handoff

Audit M104 accepted signed local work and cospectrum. Global projector creates an explicitly nonlocal fourth-order stiffness response, so do not treat its early geometric response as causal propagation. Local mediator control gives distance-suppressed Taylor order without arithmetic. Next: derive a locally conserved resource (e.g. exchange current from a phase/charge Hamiltonian) with finite inertia and measure its own flux; distinguish constraint-induced instantaneous response, discrete analytic precursor, and finite-speed continuum front. Do not claim the relaxed local control preserves the sphere resource. No change to other lanes or schedules.
