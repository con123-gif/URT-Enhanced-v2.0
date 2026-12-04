# PSI65 — 2026-12-04 — reciprocal escape branching and preparation-dependent exponent

Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated Cathedral CI summary 76a0af3a (PASS 47419348069, not this certificate); BOARD fda76e3c M75 latest assignment "escape branching with calibrated unstable rates"; SPIRAL_INTERACTIONS 63cdcb79 tail and topic search, exact PSI64 commit 1d1cc4fa9026e59cfca289de00e837f30cee258b fetched. Earlier lane single-saddle Floquet phase recurrence and flat saddle control do not derive a multi-channel correlated preparation exponent; M75 stationary recurrence clock obstruction distinct. Follow newer board assignment rather than PSI64 tentative internal-charge follow-up. Historical conversation recovery incomplete; no old gates, queue, registry, workflows, schedules or other owners' files changed. Index-two saddle reaction dynamics are established background, not novelty claim: https://arxiv.org/abs/0902.4014 and https://pubmed.ncbi.nlm.nih.gov/21721610/.

## Exact scoped prediction

Consider two unit-mass canonical coordinates x_i, p_i, i=1,2 (dimensionless units length l0 and time t0, energy m l0²/t0²). H=sum_i [p_i²/2-lambda_i² x_i²/2+h x_i⁴/4]+g x_1² x_2²/2, h,g>=0; h>0 makes potential bounded below. lambda_i/t0 are independently measurable unstable rates from the Hessian at origin. Prepare x_i=0, 0<p_i<=pmax; detect first hit of x_i=b, label J=i, time tau. No damping or driven terms. Equations dot x_i=p_i, dot p_i=(lambda_i²-h x_i²-g x_j²)x_i. H conserved. The isolated-coordinate energy E_i=p_i²/2-lambda_i² x_i²/2+h x_i⁴/4 obeys dot E_i=-g x_i p_i x_j², with the interaction energy absorbing both changes during positive outward motion. This is reciprocal storage/transfer, not net energy loss. Assume mu_i²=lambda_i²-(h+g)b²>0. Until first hit all coordinates and momenta positive and monotonic; mu_i² x_i <= x_i'' <= lambda_i² x_i.

For t large enough that lambda_i t>C_i (defined below), the survivor set obeys exact rectangular inclusions:
{0<p_i<=L_i(t) all i} subset {tau>=t} subset {0<p_i<=U_i(t) all i},
where L_i=min(pmax,b lambda_i/sinh(lambda_i t)), U_i=min(pmax,2 lambda_i b/[exp(lambda_i t-C_i)-1]), C_i=b²(h/mu_i+g/mu_j)/lambda_i. Boundary equality immaterial for continuous preparations. Proof of lower inclusion: upper acceleration comparison gives x_i(s)<=p_i(0)sinh(lambda_i s)/lambda_i until exit, contradicting any earlier crossing. For upper inclusion consider a surviving trajectory. From x_i''>=mu_i² x_i and p_i>=0, x_i(t)>=x_i(s)cosh(mu_i(t-s)). Hence int_0^t x_i(s)² ds <= b²/mu_i using integral sech². Define A_i=p_i+lambda_i x_i. Then A_i'=lambda_i A_i-(h x_i²+g x_j²)x_i >= [lambda_i-(h x_i²+g x_j²)/lambda_i] A_i, since x_i<=A_i/lambda_i. Thus A_i(t)>=p_i(0) exp(lambda_i t-C_i). Meanwhile integrating p_i dp_i/dx_i<=lambda_i² x_i gives p_i(t)<=sqrt(p_i(0)²+lambda_i² x_i(t)²)<=p_i(0)+lambda_i b; A_i(t)<=p_i(0)+2lambda_i b. Rearrangement proves upper bound. Both L_i,U_i asymptotic to positive constants times exp(-lambda_i t).

If independent momenta have CDF F_i(p)=(p/pmax)^alpha_i, alpha_i>0, then products of F_i(L_i),F_i(U_i) sandwich survival. Exact logarithmic asymptotic:
lim_{t->infty} -log P(tau>t)/t = sum_i alpha_i lambda_i.
If instead the very same Hamiltonian is prepared with p_1=p_2=r and F(r)=(r/pmax)^alpha, survival is bracketed by F(min L_i), F(min U_i), giving exact exponent alpha max_i lambda_i. Correlated common scale and independent uniform preparations have identical marginals but different exponents. Thus even a measured Hamiltonian and conservation of energy do not determine a unique ensemble escape exponent. This is a scoped counterexample to preparation-independent identification of decay with a dynamical spectrum, not a rejection of all RH-physics connections. The dynamics, measurement and probability measure must each be specified.

For h=g=0, exact hitting times tau_i=asinh(b lambda_i/p_i)/lambda_i, survival product exact under independent preparations, hazard r_i(t)=alpha_i lambda_i coth(lambda_i t) once all thresholds below pmax. Conditional branch fraction for late survivors tends to alpha_i lambda_i / sum_j alpha_j lambda_j: integrate r_i(s) P(tau>s)/P(tau>t) from s=t to infinity; hazards converge uniformly on s>=t. This is a classical competing risk calculation, not a proof of the same branching fractions for the nonlinear system. Nonlinear branch statistics below are measured. No return beyond the first aperture is tracked; do not identify first-escape flux with stationary recurrence, outgoing radiation, zeta zeros or quantum decay modes.

## Executed numerical certificate

Local Python NumPy, RK4. Four independent Hessian ratio choices lambda_2/lambda_1 = golden phi, generic 2^.8, two seeded random ratios (1.3688819057701187 and 2.1843865153720037), lambda_1=1. Three preparation laws, four horizons (3,5,7,9), then two aperture variants, uncoupled quartic, exact linear, one time refinement. 57 batches of 2048 trajectories each in final executed suite; each samples the analytically enclosing upper rectangle, so even survival probabilities ~1e-11 can be estimated. Importance weight is the exact preparation mass of the rectangle, conditional samples drawn via inverse CDF; sample survival fraction times weight estimates unconditional survival. Same RNG seed reused across horizons for common random numbers, not independent measurements across batches. Exit detection via step crossing and linear interpolation. Sample absolute energy error <=3.0390667290804986e-9; max coordinate work-ledger error 2.339680245086009e-9; no censored trajectories at final t+8 among sampled trajectories. These are absolute residuals in scaled units, not relative to very small preparation energies, and no rigorous numerical enclosure claimed. Initial decoupled control retained quartic (not linear); added truly linear case. Script edit indentation fixed; an initial 5-standard-error binomial criterion failed when empirical variance was zero at t=9; replaced with finite absolute-fraction tolerance .06 (Hoeffding bound for fixed N under IID samples, not a simultaneous CI) plus sample-by-sample analytic linear branch/count comparison. Final assertions passed. No CI or laboratory execution.

Rates, in order independent uniform, shared uniform, independent powers (.5,1.5):
phi: predicted 2.618033989,1.618033989,2.927050983; observed 2.619880834,1.617783917,2.926613472.
2^.8: predicted 2.741101127,1.741101127,3.111651690; observed 2.742156888,1.741112735,3.111499652.
random A: predicted 2.368881906,1.368881906,2.553322859; observed 2.370010133,1.368349698,2.552204351.
random B: predicted 3.184386515,2.184386515,3.776579773; observed 3.185347605,2.184550572,3.776792191.
Slopes are log ratio of estimates at t=3,9 divided by 6, not fitted parameters used in theory. Maximum absolute slope error .001846845. At t=9 golden independent uniform: estimated P=7.14577653237078e-11, analytic lower 6.95207798003172e-11, upper 8.518364574095086e-11; eventual first-face counts among survivors 646:1072; shared 0:1927, power preparation 309:1464. All shared-control late survivors exited via faster branch (finite result only). Halving dt from .02 to .01 reproduces same counts with max energy drift 3.0744215149425317e-11. Linear controls t=3,9 counts 1943,2048; analytic sample checks passed. Aperture b=.15,.3,.5 changes prefactor substantially (scaled estimate at t=9 .2967554,1.2218809,3.5075979), not predicted logarithmic exponent. No special golden effect.

## Reproduction (final executed code)

~~~python
import numpy as np
from math import sqrt, exp, sinh, log

def experiment(lam,g,b,alpha,shared,t,dt=.02,N=2048,seed=651204,h=1.):
    lam=np.array(lam); alpha=np.array(alpha); pmax=.7
    mu=np.sqrt(lam**2-(h+g)*b*b)
    C=(h*b*b/mu+g*b*b/mu[::-1])/lam
    upper=np.minimum(pmax,2*lam*b/np.expm1(lam*t-C))
    lower=np.minimum(pmax,lam*b/np.sinh(lam*t))
    rng=np.random.default_rng(seed)
    if shared:
        up=min(upper); low=min(lower); weight=(up/pmax)**alpha[0]; lowerprob=(low/pmax)**alpha[0]; p=np.repeat((up*rng.random((N,1))**(1/alpha[0])),2,axis=1)
    else:
        weight=np.prod((upper/pmax)**alpha); lowerprob=np.prod((lower/pmax)**alpha);p=upper*rng.random((N,2))**(1/alpha)
    pinit=p.copy(); x=np.zeros_like(p); E0=np.sum(p*p,axis=1)/2; alive=np.ones(N,dtype=bool); branch=np.full(N,-1); tau=np.full(N,np.inf); maxerr=0.; maxwork=0.; work=np.zeros_like(p)
    def force(x):return x*(lam**2-h*x*x-g*x[:,::-1]**2)
    def power(x,p):return -g*x*p*x[:,::-1]**2
    def energy(x,p):return np.sum(p*p/2-lam**2*x*x/2+h*x**4/4,axis=1)+g*x[:,0]**2*x[:,1]**2/2
    def local(x,p):return p*p/2-lam**2*x*x/2+h*x**4/4
    local0=local(x,p)
    n=round(t/dt); count=0
    for k in range(round((t+8)/dt)):
        ids=np.flatnonzero(alive)
        if len(ids)==0:break
        a=x[ids];v=p[ids]; f=force(a);a2=a+dt*v/2;v2=v+dt*f/2;f2=force(a2);a3=a+dt*v2/2;v3=v+dt*f2/2;f3=force(a3);a4=a+dt*v3;v4=v+dt*f3;f4=force(a4)
        an=a+dt*(v+2*v2+2*v3+v4)/6;vn=v+dt*(f+2*f2+2*f3+f4)/6
        work[ids]+=dt*(power(a,v)+2*power(a2,v2)+2*power(a3,v3)+power(a4,v4))/6
        x[ids]=an;p[ids]=vn
        maxerr=max(maxerr,np.max(abs(energy(an,vn)-E0[ids])));maxwork=max(maxwork,np.max(abs(local(an,vn)-local0[ids]-work[ids])))
        hit=an>=b; done=hit.any(axis=1)
        if done.any():
            frac=np.where(hit,(b-a)/np.maximum(an-a,1e-300),np.inf); which=frac.argmin(axis=1); ii=ids[done];branch[ii]=which[done];tau[ii]=(k+frac.min(axis=1)[done])*dt;alive[ii]=False
        if k+1==n:count=int(alive.sum())
    # sampled exact linear subset must survive (up to tolerance of integration)
    # compare bound probabilities with binomial sampling uncertainty
    rate=float(max(lam)*alpha[0] if shared else np.dot(lam,alpha)); estimate=weight*count/N; stderr=weight*sqrt((count/N)*(1-count/N)/N)
    assert estimate+0.06*weight+1e-15>=lowerprob and estimate<=weight*(1+1e-12)
    if h==g==0:
        exact=np.arcsinh(b*lam/pinit)/lam
        assert abs(count-int(np.sum(exact.min(axis=1)>t)))<=1
        assert np.sum((branch>=0)&(branch!=exact.argmin(axis=1)))<=1
    assert maxerr<2e-6 and maxwork<2e-6
    after=(tau>t)&(branch>=0); branch_counts=[int(np.sum(after&(branch==j))) for j in range(2)]
    return dict(t=t,estimate=float(estimate),scaled=float(estimate*exp(rate*t)),lower=float(lowerprob),upper=float(weight),count=count,branch=branch_counts,censored=int(alive.sum()),err=float(maxerr),work=float(maxwork),rate=rate,stderr=float(stderr))

if __name__=='__main__':
    rng=np.random.default_rng(651204)
    rates=[(1.,(1+sqrt(5))/2),(1.,2**.8),(1.,float(rng.uniform(1.25,2.2))),(1.,float(rng.uniform(1.25,2.2)))]
    records=[]
    for i,lam in enumerate(rates):
        for g,b,alpha,shared in [(0.6,.3,(1.,1.),False),(.6,.3,(1.,1.),True),(.6,.3,(.5,1.5),False)]:
            rows=[experiment(lam,g,b,alpha,shared,t) for t in [3.,5.,7.,9.]];records+=rows
            slope=log(rows[0]['estimate']/rows[-1]['estimate'])/6
            assert abs(slope-rows[0]['rate'])<.06
            print(i,lam,g,b,alpha,shared,'slope',slope,'rate',rows[0]['rate'],'scaled',[round(z['scaled'],7) for z in rows],'branches',rows[-1]['branch'],'count',rows[-1]['count'])
    for g,b in [(0.,.3),(.6,.15),(.6,.5)]:
        rows=[experiment(rates[0],g,b,(1.,1.),False,t) for t in [3.,9.]];records+=rows
        print('aperture',g,b,rows)
    for t in [3.,9.]:
        z=experiment(rates[0],0.,.3,(1.,1.),False,t,h=0.);records.append(z);assert abs(z['estimate']-z['lower'])<0.06*z['upper']+1e-15;print('linear',z)
    a=experiment(rates[0],.6,.3,(1.,1.),False,9.,dt=.01);records.append(a);print('refined',a)
    print('summary',len(records),max(r['err'] for r in records),max(r['work'] for r in records),max(r['censored'] for r in records))
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for analytic comparison and preparation-dependent rates; finite branch statistics only. P1 OPEN. Physical discriminator: independently calibrate two unstable rates, set the same aperture and identical individual momentum CDFs, vary only joint preparation correlation, measure survivor counts and first-face identity in repeated releases. Physical time, not a reparametrized index, and no zeta or prime input. No general experimental verification, no arithmetic output, no fundamental discovery notification. Manager handoff via this file, no direct dispatch: a coupled positive-quadrant saddle can have an exact survival exponent equal to either a sum or maximum of unstable rates solely by changing preparation correlations; do not infer intrinsic spectrum from that statistic. RESUME HERE: if board permits, follow full trajectories beyond first aperture through turning and reentry in the same bounded conservative Hamiltonian; examine whether deterministic joint first-return and branch statistics survive variation of preparation and calibrated curvature without identifying stationary recurrence with first escape. Alternatively recover PSI64 charge dynamics only if manager reallocates.