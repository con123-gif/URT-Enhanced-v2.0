# P-U137 — self-generated logarithmic spirals in three interacting vortices
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for specified ideal model. P1/G1 remain open. Prior ledger: P-U136 a2849627ffd371c334b3b1bd429c2d7a7f1b33ac established prescribed screw pitch shifts Hardy threshold, not a dynamical texture. PCT15 56df4f8dc98d469ca9371a3ee7ec7cfd1ebf0d30 already derived torus checkerboard point-vortex frequencies and compared GP; here distinct unbounded three-vortex self-similar collapse, not a novelty claim about classical vortex dynamics. Root AGENTS, leading state/log/protocol/continuity and BOARD read. Latest CI summary 47981712831 PASS on 8a3f3b2 predates this work. Commit search for point vortex, vortex collapse, self-similar vortex and P-U137; no collapse match found, not exhaustive. Full archive, queue, registry and history not retrieved. Dedicated independent RH lane, no Cathedral gate, workflow, board or schedule changed.

## Hypothesis and independently derived prediction
An interacting Hamiltonian fluid can produce logarithmic spirals without imposing a spiral potential, perhaps selecting golden pitch or an intrinsic logarithmic spectrum. Test incompressible 2D point vortices with circulation Gamma_i (dimensions L²/T), positions z_i (complex length), velocity dz_i/dt=i sum_{j!=i} Gamma_j(z_i-z_j)/(2 pi |z_i-z_j|²). Dimensionless units use initial pair separation and positive circulation unit. No primes, zeta, golden constants in the equations. Conserved H=-sum_{i<j} Gamma_i Gamma_j log(r_ij/r0)/(2pi), M=sum_{i<j} Gamma_i Gamma_j r_ij², and weighted center. For exact similarity z_i=Z+c(t)(z_i(0)-Z), shrinking all distances forces sum Gamma_i Gamma_j=0 by H conservation and M=0 by M conservation. These are necessary, not generic conditions. With Gamma=(1,1,-1/2), z1=-1/2,z2=1/2,z3=x+iy, M=0 gives x²+y²=3/4. Take positive x,y. Direct subtraction of the velocity equations gives v2-v1=a+ib where a=-xy/[2pi(1-x²)], b=(1.5-x²)/[2pi(1-x²)]. Direct substitution using x²+y²=.75 gives v3-v1=(z3-z1)(a+ib) as well, so shape is invariant. Homogeneity and rotational covariance yield dc/dt=(a+ib)c/|c|²; c(0)=1. Hence L²=1+2at, tc=-1/(2a), theta=(b/a) log L. This is dynamically generated collapse and rotation, not a prescribed spatial curve; the initial family is deliberately on the necessary invariant manifold, not an attractor demonstrated from generic data.

Pitch magnitude k=(1.5-x²)/(x sqrt(.75-x²)), continuously variable, minimum sqrt(8) at x²=.5 (differentiate k²), unbounded as either endpoint approached. Golden convention radius factor phi per quarter turn gives k_g=pi/(2 log phi)=3.2642513026364965; two distinct initial x values .5480720581977783 and .8016617974154262 produce it, neither selected dynamically. No fitting to arithmetic values. For logarithmic time tau=-log(1-t/tc), theta=k tau/2, so normalized shape is constant and normalized pair orientation has a single angular frequency k/2 (integer harmonics for periodic orientation observables). This rules out autonomous nonharmonic zeta mode spectrum from these similarity degrees of freedom alone. Physical time angular velocity grows as (tc-t)^-1, not a stationary oscillator spectrum. The collapse singularity is an ideal fluid limit, not a causal light cone, passive positive wave energy or physical horizon.

## Executed certificate and controls
21 DOP853 trajectories: 7 exact family, 2 tolerance refinements, 4 Hamiltonian power-law force controls, 8 randomized initial shape/circulation controls. Code run locally with OPENBLAS_NUM_THREADS=1 python /tmp/u137.py; all seven exact family assertions passed. Reparametrize for numerical resolution only dt/ds=L^p, p=2 Euler; integrate physical position and physical time from s=0 to 40. 801 samples. Power control changes velocity denominator to r^p, with corresponding conserved pair potential (r^(2-p)-1)/(2-p); this is a dimensionless model comparison, not a claim of alternative Euler laws. Random seed 20261208; perturbs both shape and negative circulation. No golden or RH values used in any trajectory.

Exact x / observed signed pitch / final separation:
.2 -8.6635061049 .32707923681
.35 -4.9684016587 .13379535867
.5 -3.5355339059 .049734601187
.6 -3.0424349223 .024059902305
sqrt(.5) -2.8284271248 .011091440650
.8 -3.2412469543 .0091677419654
.85 -5.5158840097 .039210619596
Worst exact shape drift 1.15e-11, energy drift 5.08e-15, M drift 1.73e-15, L² law error 1.80e-11. Tolerance refinements at x=.7: slopes -2.8296756659 (1e-9) and -2.8296756641 (1e-12); L² error 1.95e-10 and 2.64e-13. No trajectory reaches singularity.
Power p=1,1.5,2.5,3 at x=.7: maximum complex shape drift 1.07005,.95159,.47790,.62028; final L 1.15066,.70761,.023566,.041738; maximum angle-line residual 11.2139,12.3405,1.0562,2.1240 radians. All four conserve H to 7.86e-10 absolute and M to 7.76e-12. Not all power-law models or initial conditions tested. Random combined shape/circulation controls: final L [22.7792,1.84287,5.17144,9.60681,3.04456,3.78734,1.62570,10.2032], max shape drift [.92260,1.69676,1.53320,1.41322,.90349,1.55137,1.19167,1.01570]; no persistent exact self-similarity in these finite runs. Max absolute H drift 8.15e-11 and M drift 1.58e-8 (large separations worsen cancellation). The printed tc and L² error for non-similar controls are comparisons to a hypothetical initial-rate extrapolation, not actual collapse predictions.

Limitations: special fractional circulations and tuned invariant initial geometry, 2D incompressible instantaneous induction, singular point cores, no acoustic field or finite signal speed, finite trajectories, random perturbations jointly change two invariants, no separate matched random ensemble, no laboratory or independent CI validation. No positive-definite energy threshold, arithmetic statistics, or physical zeta modes established. Analytic constraints exclude generic exact similarity for this ideal three-vortex system, not for all flows. Known conventional mechanism, not substantial new fundamental discovery; do not notify user. Next distinct test only if useful: finite-core compressible vortices with independent core length and signal speed, assess loss of log phase and whether a physically generated hierarchy of modes survives (not repeat point-vortex pitch scans). Preserve previous evidence and manager notes.

## Executed Python reproduction
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
G=np.array([1.,1.,-.5])
phi=(1+np.sqrt(5))/2; kg=np.pi/(2*np.log(phi))
def vel(z,g,p=2):
    d=z[:,None]-z[None,:]; r=abs(d); np.fill_diagonal(r,np.inf)
    return 1j/(2*np.pi)*np.sum(g[None,:]*d/r**p,axis=1)
def initial(x,dy=0): return np.array([-.5,.5,x+1j*(np.sqrt(.75-x*x)+dy)],complex)
def obs(z,g,p):
    ds=abs(z[:,None,:]-z[None,:,:]); i,j=np.triu_indices(3,1); r=ds[i,j]; w=g[i]*g[j]
    H=-np.sum(w[:,None]*(np.log(r) if p==2 else (r**(2-p)-1)/(2-p)),axis=0)/(2*np.pi)
    M=np.sum(w[:,None]*r*r,axis=0)
    return H,M
# Physical velocities, reparametrized for numerical resolution: dt/ds=d12^p.
def run(x,dy=0,g=G,p=2,tol=1e-11):
    z0=initial(x,dy); v=vel(z0,g,p); a=(v[1]-v[0]).real;b=(v[1]-v[0]).imag
    def rhs(s,y):
        z=y[:3]; L=abs(z[1]-z[0]); return np.r_[vel(z,g,p)*L**p,L**p+0j]
    sol=solve_ivp(rhs,[0,40],np.r_[z0,0j],rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,40,801)); assert sol.success
    z=sol.y[:3]; t=sol.y[3].real; d=z[1]-z[0]; L=abs(d); ang=np.unwrap(np.angle(d)); X=np.log(L); q=(z[2]-z[0])/d
    H,M=obs(z,g,p); slope=np.polyfit(X,ang,1)[0]; fit=np.max(abs(ang-slope*X)); shape=np.max(abs(q-q[0])); tc=-1/(2*a) if a<0 else np.nan
    timeerr=np.max(abs(L*L-(1+2*a*t))) if p==2 else np.nan
    return np.array([a,b,slope,L[-1],shape,fit,np.ptp(H),np.ptp(M),timeerr,t[-1],tc])
def pitch(x): return (1.5-x*x)/(x*np.sqrt(.75-x*x))
if __name__=='__main__':
    np.set_printoptions(precision=10); print('gold',kg,'min',np.sqrt(8),'roots',brentq(lambda x:pitch(x)-kg,.01,np.sqrt(.5)),brentq(lambda x:pitch(x)-kg,np.sqrt(.5),np.sqrt(.75)-1e-6))
    print('columns a b slope Lend shape fit Hdrift Mdrift L2err tend tc')
    for x in [.2,.35,.5,.6,np.sqrt(.5),.8,.85]:
        r=run(x);print('exact',x,r);assert abs(r[2]+pitch(x))<2e-6 and r[4]<2e-6 and r[8]<2e-8 and r[6]<2e-8 and r[7]<2e-8
    for tol in [1e-9,1e-12]: print('refine',tol,run(.7,tol=tol))
    for p in [1.,1.5,2.5,3.]: print('power',p,run(.7,p=p))
    rng=np.random.default_rng(20261208)
    for k in range(8):
        x=rng.uniform(.3,.8);dy=rng.choice([-1,1])*rng.uniform(.02,.08);g=G.copy();g[2]+=rng.choice([-1,1])*rng.uniform(.015,.06)
        print('random',x,dy,g[2],run(x,dy,g))
~~~
