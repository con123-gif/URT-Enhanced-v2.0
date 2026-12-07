# PSI117 — autonomous repeated passage: resonant energy transfer self-detunes with a two-thirds scaling law

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped Hamiltonian, finite-slow-time asymptotic and local numerical certificate. P1/G1 OPEN. Manager handoff; no fundamental-law discovery notification.

Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 3525a638 latest M131, SPIRAL_INTERACTIONS 63cdcb79 (tail PSI21), PSI116 commit cdaba117543a3ced4441abfaa7ed3fa3b6a7bd88 exact patch retrieved. Latest native CI summary 44a61cf5 PASS on 9e45f79 at 05:17Z, unrelated to this certificate. PSI116 showed two-pulse dark-channel interference and a threshold due to retained internal energy; current study retains internal amplitude over hundreds/thousands of encounters, with feedback on every next arrival. M131 is piston impact sampling, not this resonance problem. Full historical conversation transcripts and auxiliary lane archive not exhaustively recovered, no priority claim. No native Cathedral operator or protected registry/workflow touched.

## Autonomous model

Dimensionless Hamiltonian H=p^2/2+sum_j [P_j^2+w_j^2(Q_j-e f(x))^2]/2. All masses one. Spatial period one, f(x)=sin^2(pi u/A) on 0<=u<=A=1/4, zero otherwise, u=x-floor(x). C1 and piecewise smooth. This is an ideal spatial array of reciprocal mechanical lever profiles, not a timed drive or reset. Start x=0,p=1,Q=P=0, H=1/2; time unit fixed by cell length divided by incoming speed. Frequencies w_j in inverse time, e in displacement units. Equations p'=e f' sum_j w_j^2(Q_j-e f), Q'=P, P'=-w_j^2(Q_j-e f). Exact conserved H. At a cell boundary measure complex Z_j=P_j+i w_j Q_j, and physical stored energy R=||Z||^2/2. Phase of next arrival determined by the coupled motion, not supplied as a random variable.

## Independently derived return map and singular scaling

For positive longitudinal velocity, use x as independent coordinate:
dZ_j/dx=(i w_j Z_j+e w_j^2 f(x))/sqrt(1-sum_k |Z_k-i e w_k f(x)|^2).
The fixed-cell map M(Z,e) is real analytic near Z=e=0: denominator bounded away from zero and coefficients piecewise continuous on fixed spatial intervals, standard analytic dependence on state and parameter. M(-Z,-e)=-M(Z,e). For e=0 the map is EXACT M_j(Z,0)=Z_j exp(i w_j/sqrt(1-||Z||^2)). At (0,0) its e derivative is b_j=w_j^2 integral_0^1 f(x) exp(i w_j(1-x))dx, obtained by the linear forced oscillator, no fit. With lambda_j=exp(i w_j), a_j=w_j/2, the expansion is

M_j(Z,e)=lambda_j Z_j+ i lambda_j a_j ||Z||^2 Z_j+e b_j+O(||Z||^5+|e| ||Z||^2+e^2||Z||+|e|^3).

The mixed quadratic terms vanish by joint oddness; pure-Z remainder comes from exact free map. This is a signed phase feedback: wave energy slows the particle, thereby advancing the internal phase per cell and eventually detuning an initially coherent recurrence.

Let e>0, h=e^(2/3), Z_n=e^(1/3) z_n, s=nh. On bounded z the scaled map is
z_(n+1,j)=lambda_j z_(n,j)+h(i lambda_j a_j ||z_n||^2 z_(n,j)+b_j)+O(h^2).
Fix a finite number of modes, fixed frequencies, and fixed slow horizon S0. For resonant indices J={j:lambda_j=1}, the limit as e->0 is the autonomous ODE
 dz_j/ds=i a_j (sum_(k in J)|z_k|^2) z_j+b_j, z(0)=0.
Nonresonant z_j=O(h), uniformly on 0<=nh<=S0. Proof: on a ball of radius B, iterate each nonresonant scalar linear map with the cubic term treated as O(h)|z_j|, constant forcing summed geometrically (bounded by 2h|b_j|/|1-lambda_j|), and O(h^2) remainder summed over O(1/h) steps. Discrete Gronwall gives O(h) with constants depending on fixed frequencies, B and S0. Thus their contribution to the norm squared is O(h^2). Resonant components are Euler steps for the displayed Lipschitz ODE plus O(h^2); the standard finite-horizon Euler error is O(h). Bootstrap: the ODE exists globally because norm growth is bounded by ||b|| (rotation contributes zero radial work), choose ball larger than its max norm on S0, and apply preceding estimates up to first exit, which cannot occur for sufficiently small h. Intermediate cell states stay small by continuous dependence, so longitudinal speed stays positive and the map is physically realized. No uniformity as a nonresonant frequency approaches an integer multiple of 2pi.

Define S=sum_(j in J)|z_j|^2. The slow ODE has exact conserved real Hamiltonian-like quantity
 F=S^2/4-sum_(j in J) Im(conj(b_j) z_j)/a_j=0.
Indeed S'=2 Re sum conj(z_j)b_j, and derivative of the second term is S Re sum conj(b_j)z_j. Cauchy-Schwarz implies ||z|| <= (4 ||(b_j/a_j)_(j in J)||_2)^(1/3). A single resonant mode with b!=0 has nontrivial response and reaches this turning radius in the limiting ODE (rotate b positive: radial derivative b cos phase, sin phase=a r^3/(4b) from F=0; the finite travel integral converges at the upper endpoint). Hence resonant R scales as e^(2/3) on cell counts n proportional to e^(-2/3), not e^2 n^2 indefinitely. When J is empty the entire response is O(e^2) in energy on that horizon. For a fixed nonresonant mode in a mixed system, its energy is also O(e^2) on this horizon. In single-mode case the independent peak coefficient is (4|b|/a)^(2/3)/2. The bound for multiple resonant modes need not be attained. This is not an all-time trapping theorem at fixed e; long-time higher-order resonances may change it. The exponent is in physical coupling strength, not a logarithmic-time decay exponent or an RH line. Integer resonance is a prepared relation between measured transit time and intrinsic frequencies, not spontaneous prime selection.

Discriminating physical test: construct identical spatial cells, one translating mass and a reciprocally coupled elastic mode carried along (or equivalent calibrated mechanical circuit). Measure oscillator energy and transit time at each cell boundary; vary displacement coupling e by factors of eight, compare peak energy at fixed rescaled traversal count, predicted reduction factor four at resonance versus 64 off-resonance, and compare first-turn coefficient from independently measured frequency and cell profile. Fixed energy preparation, no timed pumping. Golden, generic power and random frequency families with one common resonant mode must approach the same leading peak. Cell shape, equal masses, frequencies, controls and initial energy are investigator choices. Friction, finite array, calibration detuning and finite precision are limitations. This is ordinary conservative resonance feedback; no arithmetic spectrum encoded or observed.

## Executed local certificate

Python/NumPy/SciPy/Numba in local container. Six profiles, three coupling strengths .0002,.000025,.000003125; slow horizon 1.2. 36 spatial trajectories (two RK4 resolutions, exact free segment) totaling 88404 cell passages; six independent full reciprocal Newton trajectories of 12 cells each, six sets of three reduced-ODE comparisons. Spatial solver reconstructs longitudinal velocity from conservation, so that solver does NOT independently test energy conservation; time solver evolves p separately and its energy residual was checked. All final per-profile assertions completed across two processes; first five profiles finished before timeout on final off-resonant profile, which was rerun separately at adequate resolution, exit 0. First attempt using 128/256 steps per pulse failed refinement on integer profile; increased resolution to 512/1024 for first five profiles, without relaxing tolerances. Off-resonant completed with 128/256. No global maximum of independent time-solver energy residual for first five printed because process timed out; each was asserted below 1e-8, with phase-space agreement below 1e-7. Off-resonant direct residual 2.6167845668112477e-11 and complex amplitude error 9.670842073634048e-11. Maximum completed scaled spatial refinement discrepancy 2.28454229089481e-6 (integer). Numerical asymptotic errors measured as maximum Euclidean distance between scaled complex amplitudes and reduced ODE at cell endpoints, in coupling order above:
single: .04203584508,.01046451481,.00261337586
integer: .83076197405,.20671225106,.05150422533
golden: .10679794643,.02628439554,.00653926793
power: .29670330439,.07420109002,.01857391601
random: .13236385122,.03435842578,.00859223940
off-resonant: .22886288813,.05662564770,.01414218691.
Peak R/e^(2/3):
single 1.6566513483,1.6570597603,1.6571587354;
integer 3.3491195834,3.3606492701,3.3632751707;
golden 1.6574711627,1.6570732067,1.6571617685;
power 1.6659405144,1.6576876749,1.6571758327;
random 1.6585083501,1.6572107532,1.6571622766;
off-resonant .02618911078,.00160323199,.000100000725.
Single resonant b modulus 4.73907513; radius bound 1.8205442427153797; corresponding energy coefficient 1.65719 (rounded). Integer bound radius 2.6117266636769765. Seeded random ratios [1,3.48127999,1.65259651]. No golden-specific selection. Final errors decrease approximately fourfold per factor-eight reduction of e, consistent with analytic O(h); no fitted exponent used.

Replay (same numerical operations and assertion thresholds; first five and off-resonant split by optional command-line profile, numba accelerates RK4):
```python
import numpy as np
from scipy.integrate import quad,solve_ivp
from numba import njit
from math import pi
import sys
A=.25
@njit
def rhs(x,z,w,e):
    f=np.sin(pi*x/A)**2 if x<A else 0.
    q=z.imag/w;p=z.real
    v2=1.-np.sum(p*p+(w*(q-e*f))**2)
    if v2<=0:raise ValueError('turning')
    return (1j*w*z+e*w*w*f)/np.sqrt(v2)
@njit
def run(w,e,N,m):
    z=np.zeros(len(w),np.complex128);out=np.zeros((N+1,len(w)),np.complex128)
    dx=A/m
    for n in range(N):
        for k in range(m):
            x=k*dx
            k1=rhs(x,z,w,e);k2=rhs(x+dx/2,z+dx*k1/2,w,e);k3=rhs(x+dx/2,z+dx*k2/2,w,e);k4=rhs(x+dx,z+dx*k3,w,e)
            z=z+dx*(k1+2*k2+2*k3+k4)/6
        v2=1.-np.sum(np.abs(z)**2)
        if v2<=0:raise ValueError('turning')
        z=z*np.exp(1j*w*(1-A)/np.sqrt(v2));out[n+1]=z
    return out
def coefficients(w):
    return np.array([o*o*(quad(lambda x:np.sin(pi*x/A)**2*np.cos(o*(1-x)),0,A,epsabs=1e-12)[0]+1j*quad(lambda x:np.sin(pi*x/A)**2*np.sin(o*(1-x)),0,A,epsabs=1e-12)[0]) for o in w])
def limit(w,s):
    b=coefficients(w);res=abs(w/(2*pi)-np.round(w/(2*pi)))<1e-12
    if not res.any():return np.zeros((len(s),len(w)),complex),0.,0.
    br=b[res];a=w[res]/2
    def ode(t,z):return 1j*a*np.sum(abs(z)**2)*z+br
    y=solve_ivp(ode,(0,s[-1]),np.zeros(len(br),complex),t_eval=s,rtol=2e-11,atol=2e-13,method='DOP853').y.T
    H=np.sum(abs(y)**2,axis=1)**2/4-np.sum((np.conj(br)*y).imag/a,axis=1)
    bound=(4*np.linalg.norm(br/a))**(1/3)
    assert np.max(abs(H))<1e-7 and np.max(np.linalg.norm(y,axis=1))<=bound+1e-8
    out=np.zeros((len(s),len(w)),complex);out[:,res]=y
    return out,bound,np.max(abs(H))
def direct(w,e,N):
    n=len(w);z=np.zeros(2+2*n);z[1]=1.;ret=[np.zeros(n,complex)];maxdrift=0.
    for k in range(N):
        for end in [k+A,k+1]:
            pulse=end==k+A
            def ode(t,y):
                x,p=y[:2];q=y[2:2+n];P=y[2+n:]
                u=min(A,max(0.,x-k));f=np.sin(pi*u/A)**2 if pulse else 0.;fp=pi/A*np.sin(2*pi*u/A) if pulse else 0.
                return np.r_[p,e*fp*np.sum(w*w*(q-e*f)),P,-w*w*(q-e*f)]
            def event(t,y):return y[0]-end
            event.terminal=True;event.direction=1
            so=solve_ivp(ode,[0,5],z,events=event,rtol=2e-11,atol=2e-13,method='DOP853',max_step=.025)
            assert len(so.t_events[0])==1
            x,p=so.y[:2];q=so.y[2:2+n];P=so.y[2+n:];f=np.sin(pi*np.clip(x-k,0,A)/A)**2 if pulse else np.zeros_like(x)
            H=.5*(p*p+np.sum(P*P+(w[:,None]*(q-e*f))**2,axis=0));maxdrift=max(maxdrift,np.max(abs(H-.5)));z=so.y[:,-1]
        ret.append(z[2+n:]+1j*w*z[2:2+n])
    return np.array(ret),maxdrift
phi=(1+np.sqrt(5))/2;rng=np.random.default_rng(117)
profiles={'single':[1.],'integer':[1.,2.,3.],'golden':[1.,phi,phi**2],'power':[1.,2**1.5,3**1.5],'random':np.r_[1.,rng.uniform(1.25,3.8,2)],'off-resonant':[1.17,1.91,2.74]}
scales=[2e-4,2.5e-5,3.125e-6];maxdiff=maxdrift=maxref=0.;total=0
for name,ratios in profiles.items():
    if len(sys.argv)>1 and name!=sys.argv[1]:continue
    w=2*pi*np.array(ratios);errs=[];peaks=[];off=[];res=abs(w/(2*pi)-np.round(w/(2*pi)))<1e-12
    m=128 if name=='off-resonant' else 512
    for e in scales:
        h=e**(2/3);N=int(1.2/h);s=np.arange(N+1)*h
        z=run(w,e,N,m);z2=run(w,e,N,2*m);ref=np.max(np.linalg.norm(z-z2,axis=1))/e**(1/3);maxref=max(maxref,ref);assert ref<1e-5
        lim,bound,ham=limit(w,s);sc=z2/e**(1/3);err=np.max(np.linalg.norm(sc-lim,axis=1));errs.append(err);peaks.append(np.max(np.sum(abs(sc)**2,axis=1)/2));off.append(np.max(np.linalg.norm(sc[:,~res],axis=1)) if not res.all() else 0.);total+=2*N
        if e==scales[0]:
            n=min(N,12);d,drift=direct(w,e,n);dif=np.max(abs(d-z2[:n+1]));maxdiff=max(maxdiff,dif);maxdrift=max(maxdrift,drift);assert dif<1e-7 and drift<1e-8
    print(name,'ratios',ratios,'b',abs(coefficients(w)),'errors',errs,'peak scaled energy',peaks,'offres',off,'bound',bound,flush=True)
    assert errs[-1]<errs[0] and errs[-1]<.15
print('cells',total,'max RK refinement scaled',maxref,'max time coordinate diff',maxdiff,'max time energy drift',maxdrift)
```

RESUME HERE: P1/G1 OPEN. This is a generic self-detuning mechanism, not an RH-specific physical discovery. Manager audit requested for odd analytic return-map remainder and finite-horizon resonant/nonresonant separation. Next test a spatial event network whose branch lengths emerge from an independently specified internal geometry instead of a fixed unit cell, with independent energy ledger and controls; avoid another tuned resonance sweep. No user notification, no schedule changes, no protected or other specialist files changed.
