# PSI110 — autonomous reciprocal cavity-length selection with action exchange
2026-12-06. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the declared finite Hamiltonian; P1/G1 OPEN. No fundamental discovery notification.

Preflight: AGENTS.md read; RESEARCH_STATE and RESEARCH_LOG opening sections, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL read; native summary 027986db2e7f71c6cf8500ee9f6a5a7540e49de8 PASS at 20:12:02Z for 4e9769b, not this calculation. BOARD 84d9e91ddccb40331f89354598b0220d295d1a73 through M122; SPIRAL_INTERACTIONS 63cdcb79 and SCATTERING 9a87e999 tails read. PSI109 source commit 10e83f59c4d15313c58ac8f8feb91f4f1f0cb53c and actual derivation read. Personal-context retrieval recovered P-U14 (fixed actions select square-root ratios, not golden), P-G69 (prepared integer modes), AS88 (moving-mirror log phase tunable by preparation), P-Z112 (optomechanical compliance instability), PSI105–109. Full historical transcripts and all other ledgers not recovered. Distinct from fixed individual-action P-U14: now individual populations exchange dynamically through reciprocal coherent hopping, and the entire geometry simplex becomes exactly degenerate at an independently measured hopping threshold. M122 general many-channel escape lane is broad; this is the specific PSI109 continuation before revisiting open escape. No changes to board or other specialists' files. Conventional moving-mirror optical pressure basis: https://doi.org/10.1364/BOE.6.002448 ; this paper does not derive our particular coupled Hamiltonian. No literature novelty claim.

## Model and conservation

N closed single-mode cavities share fixed total length L. Lengths l_i>0, sum L; walls constrained to the length simplex. Equal effective mechanical masses, real symmetric all-to-all constant hopping g_phys. Isolated fundamental angular frequency pi*c/l_i. Dimensionless x_i=N*l_i/L, time unit (pi*c*N/L)^(-1); normalize total classical wave action to one by choice of action unit. Mechanical inertia dimensionless M>0 (independent physical mass, length and action calibration). Dimensionless g=g_phys/(pi*c*N/L). This is an ideal reduced coupled-mode model, not a full moving-boundary Maxwell/acoustic derivation or the previously open delay junction. Hopping assumed independent of length; no prime labels, prescribed zeta amplitudes or fitted constants. Uniform common carrier offsets add a constant times conserved action without changing trajectories; high-g mathematical controls need not be literal bare positive frequencies without such an offset.

Let A(x)=diag(1/x_i+g)-g 11^T. Complex amplitudes a obey i da/dt=A(x)a, while M x_i''=|a_i|²/x_i² - mean_j(|a_j|²/x_j²). This is Hamiltonian with H=M||x'||²/2 + a†A(x)a on constrained tangent mechanical phase space, conserved total action ||a||²=1 and sum x_i=N. H' cancels since wave term is Hermitian and x' sums to zero. Individual action is not conserved (off-diagonal hopping exchanges it); real symmetric A ensures reciprocity. Wave energy can exchange with wall kinetic energy exactly, without imposed wall motion. No dissipative selection or thermalization assumed.

## Exact collective flat threshold

For g>0, the lowest eigenvalue is simple with strictly positive eigenvector (shift A by sufficiently large multiple of I and apply Perron to the positive matrix). For a relative equilibrium a(t)=b exp(-i lambda t), x fixed, positive normalized lowest eigenvector b, zero projected force requires b_i/x_i independent of i, hence b=c0*x. Substitution into eigenvalue equation gives

    1+(g-lambda)x_i = g N  for all i.

If any two lengths differ, lambda=g and g N=1. Otherwise uniform lengths x_i=1 give lowest eigenvalue lambda0=1-(N-1)g. At g=1/N, for EVERY positive length vector of sum N,

    A-gI = diag(1/x_i) - (1/N)11^T >= 0

by Cauchy-Schwarz |sum a_i|² <= (sum x_i)(sum |a_i|²/x_i). Its one-dimensional null space is span{x}. Thus every geometry, including golden and arbitrary random ratios, is an exact ground-branch relative equilibrium at the same dimensionless frequency g. Threshold is g_phys=pi*c/L, determined by total length and wave speed, not number theory. Optical populations at equilibrium are |b_i|²=x_i²/sum x_j². There is no isolated golden optimum even at the collective critical point.

Above threshold g>1/N, uniform lengths are the unique global ground-branch energy minimum. To prove, set h=Ng-1>0. A-lambda0 I=diag(1/x_i+h)-g11^T. Rank-one positivity follows iff g sum x_i/(1+h x_i)<=1. The function x/(1+h x) strictly concave on x>0; Jensen and sum x_i=N give sum<=N/(1+h)=1/g, strict except uniform. Mechanical kinetic energy nonnegative. This establishes local Lyapunov stability at the uniform ground state modulo global phase (strict constrained local minimum); not asymptotic attraction. At critical coupling, the ground energy is exactly flat in the whole simplex, not merely quadratic curvature cancellation; no nonlinear stability claim.

Below threshold, uniform geometry is linearly unstable. In rotating frame, each sum-zero real geometric perturbation d and associated complex optical perturbation u+iv satisfy M d''=-(2/N)d+2u/sqrt(N), u'=Ng v, v'=-Ng u+d/sqrt(N). Thus the second-order matrix on (d,u) is [[-2/(MN), 2/(M sqrt(N))],[Ng/sqrt(N),-(Ng)^2]]. Determinant 2g(Ng-1)/M; trace negative. Offdiagonal entries positive, so both squared growth rates are real. One is positive below threshold, one zero at threshold, both negative above. For N=2 and coordinate x1=1+d,x2=1-d, the effective mass in d is twice the per-wall mass. The first certificate uses effective d mass 1; equivalent many-wall M=1/2. Its matrix is [[-2,2],[2g,-4g²]] using normalized antisymmetric optical amplitude. No assumption of adiabatic following for this linearization. In the two-arm case the frozen lower branch is lambda(d)=(1-sqrt(g²(1-d²)²+d²))/(1-d²); derivative in d² has the sign of 4g²-1, for interior d²<1 (square positive factors). Consequently the below-threshold ground branch has no interior minimum, and all its unequal lengths at threshold are exactly neutral stationary preparations. Below-threshold dynamics may approach the geometric cutoff, but finite trajectories do not prove collapse or escape.

Physical discriminator: calibrate isolated frequency-length law, hopping and mechanical inertia independently, use a tunable reciprocal coupler and mechanically free length exchange under fixed total length. Prepare lowest optical supermode for several unequal wall configurations, measure wall force and action populations, then perturb equal lengths and measure instability growth versus g. Predict a force-free continuum at hopping pi*c/L, sign change of the shape restoring force across it, and population ratio equal to squared length ratio. Exact flatness is fragile to nonconstant hopping, wall elastic potentials, mode mixing or unequal media. Golden length ratio is just one arbitrary point on flat manifold, not selected. Finite-dimensional cavity frequencies are not zeta poles; no autonomous prime statistics, critical-line law or universal logarithmic spectrum.

## Executed certificate A: two-arm dynamics

Local container Python NumPy/SciPy DOP853, exit 0. 20 trajectories (8 critical shapes including equal, golden, generic power 2^(2/3) and 5 seeded random ratios; 6 above- and 6 below-threshold configurations). 6487 independent consecutive eigenvalue-grid comparisons across 13 couplings. All assertions passed. Maximum absolute energy drift 4.10749212e-12, action drift 7.42295114e-13. Maximum stationary displacement 7.924216838262055e-15. Growth predictions vs fitted rates: g=.2 .4506896877/.4470813696; g=.35 .3982157589/.3987104381; g=.49 .1148161603/.1147069674; random g=.4417783253 .2685677159/.2685284314; .1268322751 .4117042043/.4087573404; .3740242429 .3736962832/.3737284268. Fit uses finite amplitudes 1e-4 to .01 and is not a rigorous enclosure. Stable prepared perturbations remained <=1.001e-5. Some unstable paths hit artificial detector abs(d)=.8, others did not by T=45. No permanent trapping claim. Inputs/tolerances/seed investigator-selected; no parameter fits except rate diagnostic.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt
rng=np.random.default_rng(110)
def mat(d,g):return np.array([[1/(1+d),-g],[-g,1/(1-d)]])
def low(d,g):return np.linalg.eigh(mat(d,g))[0][0]
def run(d,g,T=40,M=1):
    _,U=np.linalg.eigh(mat(d,g)); a=U[:,0].astype(complex)
    def f(t,z):
        x,v=z[:2].real;b=z[2:];F=abs(b[0])**2/(1+x)**2-abs(b[1])**2/(1-x)**2
        return np.r_[v,F/M,-1j*mat(x,g)@b]
    def stop(t,z):return .8-abs(z[0].real)
    stop.terminal=True;stop.direction=-1
    z=solve_ivp(f,[0,T],np.r_[d,0,a],rtol=2e-11,atol=2e-13,method='DOP853',max_step=.08,events=stop)
    assert z.success
    x,v=z.y[:2].real;b=z.y[2:];N=np.sum(abs(b)**2,axis=0)
    H=M*v*v/2+abs(b[0])**2/(1+x)+abs(b[1])**2/(1-x)-2*g*np.real(b[0].conj()*b[1]);er=max(abs(H-H[0]));nr=max(abs(N-1));assert max(er,nr)<2e-8
    return z.t,x,b,er,nr
phi=(1+sqrt(5))/2
ratios=[1.,phi,2**(2/3),*rng.uniform(.5,2,5)]
err=[]
for r in ratios:
    d=(r-1)/(r+1);t,x,b,e,n=run(d,.5,T=20);err.append([e,n]);assert max(abs(x-d))<1e-8;print('flat',r,'maxdisp',max(abs(x-d)))
for g in [.2,.35,.49,.51,.7,1.1,*rng.uniform(.1,.49,3),*rng.uniform(.51,1.2,3)]:
    t,x,b,e,n=run(1e-5,g,T=45);err.append([e,n]);K=np.array([[-2,2],[2*g,-4*g*g]]);lam=max(np.linalg.eigvals(K))
    if g<.5:
        rate=sqrt(lam);sel=(x>1e-4)&(x<.01);assert np.sum(sel)>8
        fit=np.polyfit(t[sel],np.log(x[sel]),1)[0];assert abs(fit/rate-1)<.015;print('unstable',g,rate,fit,'end',x[-1])
    else:
        assert max(abs(x))<1.001e-5;print('stable',g,sqrt(-lam),max(abs(x)))
for g in [.2,.5,.8, *rng.uniform(.05,1.5,10)]:
    d=np.linspace(0,.98,500);v=np.array([low(x,g) for x in d]);delta=np.diff(v)
    if g==.5:assert max(abs(v-.5))<1e-13
    elif g<.5:assert max(delta)<0
    else:assert min(delta)>0
print('max energy norm drift',np.max(err,axis=0),'trajectories',len(err),'grid comparisons',13*499)
~~~

## Executed certificate B: many-arm generalization

27 further full nonlinear trajectories (N=3,5,8; gN=.6,1,1.4; geometric, generic power and seeded random initial length profiles). 1800 additional random simplex spectral tests; at flat threshold exact eigenvector residual and eigenvalue verified to tolerance 1e-13, above threshold strict minimum checked, below threshold cases computed but no assertion on their static eigenvalue. All programmed assertions passed. Maximum absolute energy drift 2.79165580e-12, norm drift 2.19602114e-13, length-sum drift 1.50990331e-14. No independent solver comparison, roundoff enclosure or laboratory experiment. Code below is actual replay.

~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(111)
errs=[]; count=0; checks=0
for n in [3,5,8]:
    def A(x,g):return np.diag(1/x+g)-g*np.ones((n,n))
    for g in [.6/n,1/n,1.4/n]:
        for k in range(200):
            x=rng.uniform(.2,2,n);x*=n/x.sum()
            lam=np.linalg.eigvalsh(A(x,g))[0];l0=1-(n-1)*g
            if g==1/n:
                assert abs(lam-g)<1e-13 and np.max(abs(A(x,g)@x-g*x))<1e-13
            if g>1/n:assert lam>l0
            checks+=1
        for x in [1.1**np.arange(n),(1+np.arange(n))**.3,rng.uniform(.8,1.2,n)]:
            x=x*n/x.sum();_,U=np.linalg.eigh(A(x,g));a=U[:,0]
            def f(t,z):
                q=z[:n].real;v=z[n:2*n].real;b=z[2*n:];F=abs(b)**2/q**2
                return np.r_[v,F-F.mean(),-1j*A(q,g)@b]
            def stop(t,z):return min(z[:n].real)-.15
            stop.terminal=True;stop.direction=-1
            z=solve_ivp(f,[0,20],np.r_[x,np.zeros(n),a.astype(complex)],events=stop,method='DOP853',rtol=2e-11,atol=2e-13,max_step=.08);assert z.success
            q=z.y[:n].real;v=z.y[n:2*n].real;b=z.y[2*n:];N=np.sum(abs(b)**2,axis=0);H=np.sum(v*v/2+abs(b)**2*(1/q+g),axis=0)-g*abs(b.sum(axis=0))**2
            e=np.array([max(abs(H-H[0])),max(abs(N-1)),max(abs(q.sum(axis=0)-n))]);errs.append(e);assert max(e)<2e-8
            if g==1/n:assert np.max(abs(q-x[:,None]))<1e-8
            count+=1
print('many-arm checks',checks,'trajectories',count,'max energy norm length drift',np.max(errs,axis=0))
~~~

Manager handoff: exact rank-one critical degeneracy rules out unique geometry selection by this reciprocal action-exchange ground branch, including arbitrary many-arm golden and power profiles, but not all reciprocal networks or RH as physical law. Important distinction: a genuine autonomous mechanical threshold does not necessarily select any geometry at all. No broad new discovery notification; model-specific ordinary coupled-mode mechanism. Next distinct test: derive and execute length-dependent nearest-neighbor hopping on an independently specified physical coupling geometry; determine whether rank-one flatness is lifted into a discrete length distribution or only material-dependent shape minima. If no independent arithmetic signature, return to M122's many-channel escape obligation. P1/G1 OPEN, independent audit requested, previous records and protected workflows unchanged, no schedule changes.
