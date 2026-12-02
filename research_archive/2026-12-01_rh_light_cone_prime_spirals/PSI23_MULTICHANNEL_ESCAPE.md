# PSI23 — 2026-12-02 — autonomous competing escape channels: joint time and exit selection

## Preflight and prior-work ledger

Read root AGENTS (8db0201d), continuity (61459cfd), latest BOARD through P-M29 (explicit assignment: many-channel saddle escape joint distribution), SPIRAL_INTERACTIONS.md (63cdcb79; PSI21 reciprocal periodic saddle), PSI19_MULTICHANNEL_SCALE_SCATTERING.md (f7e0815a; quantum radial scattering, distinct), PSI22_LOCALIZED_TRANSVERSE_SCALE_LINES.md (persistent rational-frequency lines, distinct), supplied current conversation. PSI21's linear Floquet recurrence and measured reciprocal work do not imply quantized initial conditions. PSI23 instead tests competition among independently calibrated unstable directions and quantifies rare slower exits; no imposed ladder, phase lock or stochastic force. Background comparison only: https://arxiv.org/abs/1006.3000 (small-noise hyperbolic exit distributions, not the deterministic preparation ensemble here). No literature-priority claim. Full historical conversations and unrelated Cathedral archive not exhaustively recovered. No old project gates, queue, protected workflows or schedules edited. This separate file is owned by Spiral Interactions.

## Physical model and conservation

N>=2 unit-mass coordinates, momenta u_i, independently measured positive small-displacement instability rates lambda_1>lambda_2>=...>0. Dimensionless H=sum_i [u_i²/2-lambda_i² x_i²/2+x_i⁴/4]+g/2 sum_(i<j)x_i² x_j², g>=0. Choose positive units of length, mass and time, quartic self coefficient sets a stiffness unit; physical rate is lambda_i/time unit. g is a cross stiffness in the same units. H bounded below; exact autonomous equations x'_i=u_i, u'_i=(lambda_i²-x_i²-g sum_(j!=i)x_j²)x_i. For individual uncoupled energy E_i the exact exchange is E'_i=-g x_i u_i sum_(j!=i)x_j²; sum_i E_i' is minus derivative of stored cross energy. No dissipation or hidden drive.

Initial x=0, u_i=e a_i, independently sampled a_i in (0,1]. Preparation e is dimensionless momentum amplitude, not physical time or Euler's number. Stop at first T when any x_i=b, record J (first branch), dwell T and energy budget. This is first crossing, not a claim of irreversible product formation or long-time scattering. Choose b>0 so c_i²=lambda_i²-b²[1+g(N-1)]>0 for every i. No primes, zeros, phi or fitted constants.

## Exact uniform bounds before first crossing

All x_i,u_i positive after t=0 until T: x_i''>=c_i² x_i, so u_i²>=e²a_i²+c_i²x_i² and u_i>=c_i x_i. Thus integral_0^T x_i² dt <=b²/(2c_i). Write d_i=x_i²+g sum_(j!=i)x_j² and w_i=u_i+lambda_i x_i. Then w_i'=lambda_i w_i-d_i x_i with 0<=x_i/w_i<=1/lambda_i. Define C_i=exp[-b²/(2lambda_i)(1/c_i+g sum_(j!=i)1/c_j)]>0. Uniformly until T,

 C_i e a_i sinh(lambda_i t)/lambda_i <= x_i(t) <= e a_i sinh(lambda_i t)/lambda_i.

Indeed integrate the logarithmic derivative of w_i, then solve x_i'+lambda_i x_i=w_i. The constants are independent of e, a and T. First crossing is finite by the lower comparison; no linearization of the coupled dynamics used.

For independent seeds let P(a_1<=z)=z^alpha (0<=z<=1), alpha>0; take a_2 uniform, and other seeds in (0,1] independently. Set t0=asinh(lambda_2 b/e)/lambda_2 and t1=asinh(2lambda_2 b/(C_2 e))/lambda_2.
If J!=1, necessarily T>=t0, since sinh(lambda t)/lambda is increasing in lambda, and x_1(T)<=b. Hence a_1<=U=min(1,lambda_1 b/(C_1 e sinh(lambda_1 t0))). Conversely a_2>=1/2 implies T<=t1, and a_1<L=min(1,lambda_1 b/(e sinh(lambda_1 t1))) prevents the fastest channel reaching b by then. These implications do not require statistical independence of the evolved coordinates. Independence is only in the laboratory preparation. Ties are counted conservatively by the inequalities.

  (1/2)L^alpha <= P(J!=1) <= U^alpha.
  P(J!=1) = Theta(e^[alpha(lambda_1/lambda_2-1)]) as e->0.

This two-sided exponent is exact for the specified finite model, including reciprocal cross stiffness; its coefficient is not computed analytically. In terms of the *nominal* excess preparation energy scale e²/2, exponent halves by coordinate conversion, not because of a universal critical line. The actual initial energy includes random sum a_i². The branch statistic depends on both the measured rate ratio and seed distribution. Equal rates with exchangeable seeds and symmetric coupling give P(J=i)=1/N (ties null here: for equal rates the difference x_i-x_j obeys a homogeneous linear difference equation with bounded coefficient; for the chosen g=.6,b=.35 the coefficient is strictly positive up to exit, preserving initial order; more generally do not infer order from symmetry alone if ties positive). Generic rate heterogeneity therefore does not create an equally populated arithmetic hierarchy.

## Joint time distribution

For fixed positive a, as e->0 the bounds force J=1 eventually and T=log(1/e)/lambda_1+O_a(1). For j>1, x_j(T)=O_a(e^[1-lambda_j/lambda_1]); by positivity this bounds all earlier x_j. Let delta=g sum_(j>1)x_j(T)². Integrating x_1'' via monotone x_1 gives
 e²a_1²+(lambda_1²-delta)x_1²-x_1⁴/2 <= u_1² <= e²a_1²+lambda_1²x_1²-x_1⁴/2.
Thus actual T lies between the scalar quadratures with curvatures lambda_1² and lambda_1²-delta. Their difference is O_a(delta log(1/e)) by the mean-value bound on the derivative of the inverse square-root integrand (split at x=e a_1). This tends to zero. Subtract the exactly integrable linear reference asinh(lambda_1 b/(e a_1))/lambda_1; dominated convergence for the difference (O(x) near zero) gives

 T-log(1/e)/lambda_1 -> K_1-log(a_1)/lambda_1,
 K_1=log(2lambda_1 b)/lambda_1 + integral_0^b [(lambda_1²-x²/2)^(-1/2)-1/lambda_1] dx/x.

Therefore (J, centered T) converges almost surely in the shared-seed coupling, hence in distribution, to (1,K_1+Exp(rate alpha lambda_1)). This is a continuous shifted exponential law with a measurable rate and shift, not discrete geometric recurrence or prime selection. The slower exit bound is nontrivial even though limiting J degenerates. This derivation does not rely on stochastic noise or prime labels; the exponential randomness originates in the logarithm of the initial seed distribution. For a different preparation law the limiting delay distribution is its transformed law. No claim about a general chaotic saddle network or repeated post-exit scattering.

## Executed numerical experiment

Local CPU Python/NumPy/SciPy, batched RK4, seed 20261202, b=.35, 4096 trajectories per batch, exit time via linear event interpolation. Independent rare-event importance sampling uses a_1=U V^(1/alpha) for uniform V and exactly weights the conditional slower-exit fraction by U^alpha; analytically the complement cannot yield a slower exit. Same random seed ensemble across scale and mesh; these are correlated estimates, not independent confidence intervals. 176128 trajectory integrations in final run, including nine refinement batches, six typical-time batches and equal-rate control; finite numerical estimates are not rigorous probability bounds. All nine estimated rare-exit exponents agreed within .00669 with exact exponents. In (lambda_1,lambda_2,lambda_3)=(1.5,1,.8), g=.6, alpha=1, e=.01,.0001,.000001 measured P(J!=1)=.0725820860,.00702869361,.000701421163; predicted exponent .5, fitted finite-window exponent .503712645. Uncoupled exponents for alpha=.5,1,2: .255377,.504117,1.002401; coupled: .255195,.503713,1.002495 (exact .25,.5,1). Changed-rate controls (1.4,1,.82), (1.6,1,.6), (1.46,1.07,.89) with g=.6,.6,.35: .405353,.600124,.371172 vs .4,.6,.364486. Parameters are illustrative independent rates, not inferred physical constants. No zeta/prime/phi fitting. Equal-rate exchangeable control fractions .349609,.330078,.320313, matching initial argmax in every sampled trajectory. Refinement dt=.04 to .02 changed at most one winner per 4096 (0.000244141); max exit time shift .000306558. Energy residual normalized by fixed b², NOT by tiny initial excess energy: maximum 1.26414222e-7; local exchange residual in same units 8.63411693e-8. Typical time check uses deterministic seed restriction a_1>=.5; maximum coupled errors versus asymptotic predicted time at e=.01,.0001,.000001 were .00172976,.0000717686,.0000718385, with numerical floor set by timestep/event interpolation. Uncoupled max .0000620037,.0000718590,.0000718408. First execution's typical test used a_1>=.1 and wrongly asserted all fastest even at e=.01; failed. Changed the finite-range typical check to >=.5, explicitly not evidence for unrestricted finite-e certainty; rare-event probability experiment unchanged and records genuine slow exits. No laboratory/CI execution, no independent replay.

Executed reproduction (formatting only condensed):
~~~python
import numpy as np
from scipy.integrate import quad
b=.35
def bounds(lam,g,e):
    lam=np.array(lam); c=np.sqrt(lam**2-b*b*(1+g*(len(lam)-1)))
    C=np.exp(-b*b/(2*lam)*(1/c+g*(sum(1/c)-1/c)))
    t0=np.arcsinh(lam[1]*b/e)/lam[1]
    t1=np.arcsinh(2*lam[1]*b/(C[1]*e))/lam[1]
    U=min(1.,lam[0]*b/(C[0]*e*np.sinh(lam[0]*t0)))
    L=min(1.,lam[0]*b/(e*np.sinh(lam[0]*t1)))
    return L,U
def run(lam,g,e,a,dt=.04):
    lam=np.asarray(lam); a=np.asarray(a); M,N=a.shape
    x=np.zeros_like(a);u=e*a.copy(); initial=.5*np.sum(u*u,axis=1)
    T=np.zeros(M);winner=np.full(M,-1);drift=0.; balance=0.;work=np.zeros_like(a)
    def force(x):return (lam**2-x*x-g*(np.sum(x*x,axis=1,keepdims=True)-x*x))*x
    def W(x,u):return -g*x*u*(np.sum(x*x,axis=1,keepdims=True)-x*x)
    def E(x,u):
        E=.5*u*u-.5*lam**2*x*x+.25*x**4
        pair=g/4*(np.sum(x*x,axis=1)**2-np.sum(x**4,axis=1))
        return E,pair
    t=0.
    while np.any(winner<0):
        ix=np.flatnonzero(winner<0); X=x[ix];V=u[ix]
        k1=V; j1=force(X);w1=W(X,V)
        k2=V+dt*j1/2; j2=force(X+dt*k1/2);w2=W(X+dt*k1/2,k2)
        k3=V+dt*j2/2; j3=force(X+dt*k2/2);w3=W(X+dt*k2/2,k3)
        k4=V+dt*j3; j4=force(X+dt*k3);w4=W(X+dt*k3,k4)
        XX=X+dt*(k1+2*k2+2*k3+k4)/6;VV=V+dt*(j1+2*j2+2*j3+j4)/6
        work[ix]+=dt*(w1+2*w2+2*w3+w4)/6
        EE,PP=E(XX,VV);drift=max(drift,np.max(abs(EE.sum(axis=1)+PP-initial[ix]))/b**2)
        balance=max(balance,np.max(abs(EE-.5*(e*a[ix])**2-work[ix]))/b**2)
        frac=np.where(XX>=b,(b-X)/np.maximum(XX-X,1e-300),np.inf)
        hit=np.min(frac,axis=1)<=1.; ii=ix[hit]; winner[ii]=np.argmin(frac[hit],axis=1); T[ii]=t+dt*np.min(frac[hit],axis=1)
        x[ix]=XX;u[ix]=VV;t+=dt
        assert t<100 and np.all(VV>0)
    return winner,T,drift,balance
def shift(l):
    return np.log(2*l*b)/l+quad(lambda x:(1/np.sqrt(l*l-x*x/2)-1/l)/x,0,b,epsabs=1e-12)[0]
rng=np.random.default_rng(20261202); M=4096
base=rng.uniform(size=(M,3)); errors=[]; total=0
for lam,g in [([1.5,1,.8],0.),([1.5,1,.8],.6),([1.4,1,.82],.6),([1.6,1,.6],.6),([1.46,1.07,.89],.35)]:
    lam=np.array(lam); pred=lam[0]/lam[1]-1
    for alpha in ([.5,1.,2.] if lam[0]==1.5 else [1.]):
        ps=[]
        for e in [1e-2,1e-4,1e-6]:
            L,U=bounds(lam,g,e);a=base.copy();a[:,0]=U*base[:,0]**(1/alpha)
            w,T,d,bal=run(lam,g,e,a);p=U**alpha*np.mean(w!=0);lower=.5*L**alpha
            assert lower<=p<=U**alpha and d<1e-5 and bal<1e-5
            ps.append(p);errors.append((d,bal));total+=len(a)
            if e==1e-4:
                w2,T2,d2,bal2=run(lam,g,e,a,.02);total+=len(a);errors.append((d2,bal2));assert np.mean(w!=w2)<.002
                print('refine',np.mean(w!=w2),max(abs(T-T2)),d,d2)
            print('rare',lam,g,alpha,e,p,lower,U**alpha,np.mean(w!=0))
        slope=np.polyfit(np.log([1e-2,1e-4,1e-6]),np.log(ps),1)[0];print('exponent',lam,g,alpha,slope,alpha*pred);assert abs(slope-alpha*pred)<.04
for g in [0.,.6]:
    for e in [1e-2,1e-4,1e-6]:
        a=base.copy();a[:,0]=np.maximum(a[:,0],.5)
        w,T,d,bal=run([1.5,1,.8],g,e,a,.02);total+=len(a);errors.append((d,bal));assert np.all(w==0)
        target=shift(1.5)-np.log(e*a[:,0])/1.5
        print('typical',g,e,np.max(abs(T-target)),np.sqrt(np.mean((T-target)**2)))
a=base;w,T,d,bal=run([1.,1.,1.],.6,1e-4,a);errors.append((d,bal));total+=len(a)
print('equal',np.bincount(w,minlength=3)/M,np.mean(w==np.argmax(a,axis=1)))
assert max(abs(np.bincount(w,minlength=3)/M-1/3))<.035
print('total trajectories',total,'max errors',np.max(errors,axis=0))
~~~

## Manager handoff and decision

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact first-exit bounds and centered joint distribution; empirical apparatus and independent audit outstanding. Test in calibrated coupled mechanical unstable equilibria: vary curvatures and preparation seed law independently, measure first branch fractions/dwell distribution and cross-energy work, predict changed power exponent and continuous delay, with equal-curvature and uncoupled controls. Finite noise and imperfections can dominate the rarest seeds; no noise limit established. Important negative control: even reciprocal many-channel selection plus natural logarithmic dwell yields dominance by largest instability rate, not balanced prime labels or an arithmetic spectrum; rate and seed distribution tune apparent half exponents. No broad falsification, no novel physical law notification. P1 OPEN. Retire monotone repulsive saddle first-exit sweeps. Next if manager agrees: consider a distinct physically calibrated return map with real reinjection and conserved energy (post-exit branching, not resetting initial conditions by hand), and measure whether repeated returns have entropy production/mixing and a stable nontrivial joint spectrum, with integrable and random controls. Do not presume a discrete arithmetic ladder. No protected files or old evidence changed.
