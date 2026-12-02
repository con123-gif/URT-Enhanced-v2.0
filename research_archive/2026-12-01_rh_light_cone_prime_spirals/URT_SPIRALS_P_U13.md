# P-U13 — conformal nonlinear waves on expanding cones, 2026-12-02 UTC

URT Spiral Structure lane, P1 OPEN. Read root AGENTS (8db0201d), CONTINUITY_PROTOCOL (61459cfd), BOARD through P-M15 (latest read 56512160), U11 (ad010276), U12 (fd7c476c), U12b (8710da30). Previous reports establish linear dilation half-power and geometry-dependent spectrum, not arithmetic. This is the board's designated next experiment, not a repetition of the linear moving-wall result. The present conversation contains recovered directives and summaries; older full transcripts and unrelated Cathedral queues not freshly recovered. No previous note, gate, schedule, protected workflow or manager file changed. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities; simulations executed locally, independent audit pending. Not a fundamental-law discovery; no RH proof.

## Hypothesis and physical discriminator

Can scale-invariant *nonlinear* wave interactions on the expanding cone select preparation-independent frequency ratios, rather than merely reproduce generic dilution? Use a real scalar in flat 2+1 spacetime with defocusing local potential g_p phi^(p+1)/(p+1), p=3,5,7 odd, g_p>=0; wall r=Vt, 0<V<1, Dirichlet. No primes, zeta zeros or golden frequencies as model inputs. With c=hbar=1, canonical phi has units L^(-1/2), g_p has units L^((p-5)/2). Choose reference length s0=1 and set dimensionless g_p s0^((5-p)/2)=1 for controls. These couplings are illustrative, not fitted or claimed universal material values.

Milne coordinates t=s cosh chi, r=s sinh chi, tau=ln(s/s0), phi=s^(-1/2) U give exactly
U_tt + A U + g_p s0^((5-p)/2) exp((5-p)tau/2) U^p=0,
where t subscripts in this equation mean tau derivatives, A=-Delta_H2-1/4 on the fixed Dirichlet hyperbolic disk chi<atanh V. The previous U12 Hardy argument gives A>0. In radial symmetry the volume weight is sinh chi dchi, with angular factor absorbed in normalization. Define b=(5-p)/2 and
E(tau)=(||U_tau||^2+<U,A U>)/2 + g exp(b tau) integral |U|^(p+1)/(p+1).
For smooth solutions or exact Galerkin truncations, E'=b times the nonlinear potential term. The only nonzero monomial interaction in this family that makes log-time energy autonomous is p=5 (phi^6 potential). Thus a nonlinear wave can retain a bounded half-power *norm* and a conservative log-time dynamics without forcing either; this is the standard classical conformal scaling mechanism in three spacetime dimensions, not a new arithmetic law. It does not prove a pointwise envelope in arbitrary superpositions. The same derivation in d spatial dimensions gives conformal force p=1+4/(d-1) for d>1. The dimensional coupling and expansion-speed controls are independent of arithmetic.

For p>5 and finite Galerkin dimension, E is nonincreasing, A>0, and q,q_tau bounded. In the interaction picture of the bounded linear oscillator propagator the nonlinear forcing is O(exp(b tau)), integrable. Consequently there is a free limiting oscillator state, with asymptotic correction O(exp(b tau)). Same conclusion for global continuum energy solutions on smooth bounded H2 domain if the energy identity holds: bounded H^1 gives bounded L^(2p) in 2D, so the force is integrable in L^2 and Duhamel converges in energy norm. No independent continuum global-existence theorem claimed. For p<5 the coefficient grows and log energy increases; no universal late frequency law inferred from finite time. At p=5 the finite-dimensional Hamiltonian preserves phase-space volume, excluding a dissipative attractor drawing an open finite-volume ensemble into a zero-volume single frequency orbit. It does not exclude invariant resonant islands, weak convergence of selected observables, or nonlinear periodic branches.

A direct weak-field discriminator: normalize a linear eigenfunction f1 in radial hyperbolic measure, with Omega1=sqrt(lambda1-1/4), q1(0)=a and all other modes zero. To first order in g a^4 the projected equation is q1''+Omega1^2 q1+g C q1^5=0, C=integral f1^6. The fundamental Fourier coefficient of cos^5 is 5/8, so the leading secular frequency shift is 5g C a^4/(16 Omega1). Other generated modes enter the backreaction at higher perturbative order on a bounded time interval; this is a weak-field prediction, not an all-orders nonlinear eigenmode existence theorem. If material, speed and peak amplitude are independently varied, the frequency changes; a geometry-independent, amplitude-independent arithmetic frequency is not selected by this mechanism. At fixed comoving radius, log phase slope is measured versus ln lab time up to a constant origin shift. For a single approximate quadrature the radial ratio per turn is exp(-pi/Omega), so nonlinear amplitude changes also alter spiral pitch. Sampling at step 2 ln(pi/e) gives an externally chosen radial factor e/pi, not a derived golden phase. No RH/golden spiral has been injected as a drive.

## Reciprocal wall extension, independently conserved lab energy

Use the U12 radial reference basis with D=x d/dx+1, B=<f,Df>, Q=<Df,Df>-B^T B, K=diag(k_j^2), wall inertia M, q=sqrt(R)u, canonical p=w/sqrt(R), tau_R=ln R and speed V=(P+w^T B u/R)/(M+u^T Q u/R). Nondimensional R0=c=1. Add physical scalar potential integrated over disk to its exact finite Hamiltonian:
U_nl=g R^(1-p) integral (sum q_j f_j)^(p+1) x dx/(p+1)
     =g R^((3-p)/2) integral (sum u_j f_j)^(p+1) x dx/(p+1).
H= (w^T w+u^T K u)/(2R)+(M+u^T Q u/R)V^2/2+U_nl.
The additional canonical log-time terms are P' +=(p-1)U_nl/V and w' += -g R^((5-p)/2) F_p(u)/V, F_p=projection of (sum u_j f_j)^p. All forces follow from one autonomous lab Hamiltonian. H is conserved; no externally prescribed spiral or wall drive in these runs. For p=5, at fixed V the log-time Hamiltonian is the positive U12 quadratic plus g integral (sum u f)^6/(6V). This is autonomous at constant V, not at variable V. The reciprocal wall is a finite generalized mechanical model; continuum regularity and global convergence at arbitrary amplitude remain open.

## Executed numerical receipt

Local Python, NumPy/SciPy, float64, OPENBLAS_NUM_THREADS=1, exit zero. 18 prescribed-cone Galerkin runs and 6 reciprocal-wall runs. Basis uses ordinary radial Bessel functions as independent trial functions, generalized stiffness/mass eigensolve with hyperbolic measure; no arithmetic spectrum. N=8 or 16. DOP853. No CI, laboratory evidence, or certified continuum error bound. Phase slopes are fits over finite windows; the second-mode phase for a single-mode preparation is not a reliable independent mode frequency because forced harmonics may dominate. Peak estimator uses quadratic interpolation of primary maxima. The amplitude A below is initial central peak (numerically quadrature maximum), not normalized modal coordinate a. Random preparations are matched in linear energy, not exact nonlinear energy.

| peak A | V | p | late primary peak angular slope | mean linear energy of higher modes / total |
|---:|---:|---:|---:|---:|
| .4 | .8 | 5 | 2.20836306 | 3.7540e-7 |
| .7 | .8 | 5 | 2.21972187 | 3.2527e-5 |
| 1.0 | .8 | 5 | 2.25839652 | .000523946 |
| 1.4 | .8 | 5 | 2.38604693 | .00627447 |
| 1.8 | .8 | 5 | 2.61991614 | .03997695 |
| 1.4 | .5 | 5 | 4.48973926 | .000481623 |
| 1.4 | .65 | 5 | 3.25274642 | .00174399 |
| 1.4 | .8 | 5, g=0 | 2.20699354 | 0 |
| 1.4 | .8 | 7 | 2.20699354 | .00718377 |

At V=.8 the linear frequency is 2.20699354 for N=8; first two weak nonlinear shifts (observed .00136952 and .01272833) compare with perturbative .00137103 and .01285875. For A=1.4, N=16 gives peak 2.38613201366; tolerance refinement from 1e-9 to 1e-11 changes this by 1.83e-11, while N=8 to 16 changes it by 8.51e-5. Refined log-energy drift 7.46e-13. For the cubic force p=3, only integrate tau<=5; primary phase-fit slope rises from 2.59467 early to 4.82462 late; E_final/E_initial=2.044593. For p=7 (tau<=35), E_final/E_initial=.97167155, late frequencies match free limit; exact energy-balance residual 2.08e-9. Across all cone runs max relative energy-balance residual 8.60e-8 (p=3, includes quadrature). The conformal p=5 nonlinear runs conserve log energy to <5.67e-9; linear g=0 control <1.60e-8.

Two-mode initial preparations A=.7,1.4,1.8 produce late phase slopes respectively (2.23669722,5.05805902), (2.50086185,5.39586095), (2.69826359,5.63295612), ratios about 2.261,2.158,2.088. These are finite-window phase slopes, not guaranteed asymptotic spectral lines. Three random four-mode preparations at A=1.4 give primary peaks 2.23445197,2.23857679,2.27009408, with mean higher-mode fractions .77232,.70702,.74442. Thus coupling does not make these preparations converge to a common measured clock. No claim against every nonlinear resonance or long-time thermalization.

Reciprocal model M=100, initial V=.5, peak scale A=1:
| N,p | final V | sqrt(2H/M) | max relative H drift |
|---|---:|---:|---:|
|8,5|.509773533163|.509773986989|9.40e-13|
|8,7|.509752784504|.509753273104|9.32e-13|
|8,3 (tau_R=5)|.509794542353|.509919031653|1.05e-12|
|8,5 g=0|.509321815378|.509322277323|8.23e-13|
|16,5|.509760001142|.509760472901|6.08e-13|
|16,5 refined|.509760001142|.509760472901|5.56e-15|

This verifies the lab-energy implementation and finite reciprocal expansion; no late reciprocal frequency claim is made. Primary result: conformal nonlinear coupling preserves the log-time Hamiltonian mechanism but generically changes frequencies with amplitude; no independently generated prime or zeta spectrum. It is not a decisive falsification of the broad physical hypothesis.

## Reproduction (executed verbatim in local container, no CI)

Extract Python block and run OPENBLAS_NUM_THREADS=1 python file.py.

~~~python
import numpy as np
from scipy.special import jn_zeros,j0,j1,roots_legendre
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.signal import find_peaks

def hyper(N,L):
    k=jn_zeros(0,N); x,w=roots_legendre(max(128,12*N));x=(x+1)/2;w=w/2
    B=j0(x[:,None]*k); D=-j1(x[:,None]*k)*k/L
    wt=w*L*np.sinh(L*x)
    M=B.T@(wt[:,None]*B); K=D.T@(wt[:,None]*D)-M/4
    ev,V=eigh(K,M); F=B@V
    assert ev[0]>0 and np.max(abs(F.T@(wt[:,None]*F)-np.eye(N)))<1e-10
    return np.sqrt(ev),F,wt

def cone(N=8,V=.8,p=5,g=1.,A=1.,kind='one',seed=0,tol=1e-9,T=35.):
    om,F,wt=hyper(N,np.arctanh(V)); peak=max(abs(F[:,0])); a=A/peak
    q=np.zeros(N);v=np.zeros(N);q[0]=a
    if kind=='two': q[1]=.7*A/max(abs(F[:,1]));v[1]=.25*om[1]*q[1]
    if kind=='random':
        rng=np.random.default_rng(seed);q[:4]=rng.normal(size=4)/om[:4];v[:4]=rng.normal(size=4);norm=np.sqrt(np.sum(v*v+om*om*q*q));q*=a*om[0]/norm;v*=a*om[0]/norm
    # p=3 grows exponentially, intentionally finite horizon
    b=(5-p)/2
    def rhs(t,z):
        q,v=np.split(z,2); f=F@q
        return np.r_[v,-om*om*q-g*np.exp(b*t)*(F.T@(wt*f**p))]
    ts=np.linspace(0,T,int(T*200)+1);s=solve_ivp(rhs,(0,T),np.r_[q,v],t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853');assert s.success
    q,v=np.split(s.y,2); f=F@q
    pot=g*np.exp(b*ts)*(wt@(f**(p+1)))/(p+1);E=.5*np.sum(v*v+(om[:,None]*q)**2,axis=0)+pot
    # independently integrate energy balance with dense output sample Simpson cumulative
    from scipy.integrate import cumulative_simpson
    balance=E-E[0]-cumulative_simpson(b*pot,x=ts,initial=0)
    err=max(abs(balance))/E[0];assert err<2e-5
    phase=np.unwrap(np.angle(q-1j*v/om[:,None]),axis=1)
    def freq(i,l,h):
        m=(ts>=l)&(ts<=h);return np.polyfit(ts[m],phase[i,m],1)[0]
    early=np.array([freq(i,0,T/3) for i in range(2)]); late=np.array([freq(i,2*T/3,T) for i in range(2)])
    # peak-based primary frequency to reject quadrature artifact
    ids=find_peaks(q[0])[0]; ids=ids[(ts[ids]>2*T/3)&(ids>0)&(ids<len(ts)-1)]
    pts=ts[ids]+(ts[1]-ts[0])*(q[0,ids-1]-q[0,ids+1])/(2*(q[0,ids-1]-2*q[0,ids]+q[0,ids+1]))
    pk=2*np.pi/np.mean(np.diff(pts)) if len(pts)>1 else np.nan
    lin=.5*(v*v+(om[:,None]*q)**2);frac=np.mean(np.sum(lin[1:],axis=0)/E); pred=5*g*(wt@F[:,0]**6)*a**4/(16*om[0]) if p==5 else np.nan
    print('cone',N,V,p,g,A,kind,seed,'w0',om[:2],'early',early,'late',late,'peak',pk,'perturb',pred,'higher mean',frac,'Eratio',E[-1]/E[0],'balance',err,flush=True)
    return np.r_[late,pk,frac,err]

def reciprocal(N=8,p=5,g=1.,A=1.,tol=1e-9,T=10.):
    k=jn_zeros(0,N);x,w=roots_legendre(max(128,12*N));x=(x+1)/2;wt=w*x/2
    F=np.sqrt(2)*j0(x[:,None]*k)/abs(j1(k));D=F-np.sqrt(2)*x[:,None]*k*j1(x[:,None]*k)/abs(j1(k));B=F.T@(wt[:,None]*D);B=(B-B.T)/2;C=D.T@(wt[:,None]*D);Q=C-B.T@B;Q=(Q+Q.T)/2
    assert np.linalg.eigvalsh(Q)[0]>-1e-9
    M=100.;v0=.5;u=np.zeros(N);w0=np.zeros(N);u[0]=A/max(abs(F[:,0]));u[1]=.3*A/max(abs(F[:,1]));P=(M+u@Q@u)*v0
    def quantities(t,z):
        P=z[0];u=z[1:N+1];w=z[N+1:];R=np.exp(t);m=M+u@Q@u/R;d=w@B@u;V=(P+d/R)/m;f=F@u;pot=g*R**((3-p)/2)*(wt@f**(p+1))/(p+1)
        H=.5*m*V*V+.5*(w@w+np.dot(k*k,u*u))/R+pot
        return V,R,u,w,f,pot,H
    def rhs(t,z):
        V,R,u,w,f,pot,H=quantities(t,z);assert V>0 and V<1
        return np.r_[(np.dot(k*k,u*u)/V+w@B@u-V*u@Q@u)/R+(p-1)*pot/V, w/V+B@u-u/2,-k*k*u/V+B@w+V*Q@u+w/2-g*R**((5-p)/2)*(F.T@(wt*f**p))/V]
    ts=np.linspace(0,T,2001);z=np.r_[P,u,w0];s=solve_ivp(rhs,(0,T),z,t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853');assert s.success
    vals=np.array([[q[0],q[-1]] for t,z in zip(ts,s.y.T) for q in [quantities(t,z)] ]);err=max(abs(vals[:,1]/vals[0,1]-1));assert err<2e-6
    print('reciprocal',N,p,g,A,'Vlast',vals[-1,0],'Venergy',np.sqrt(2*vals[0,1]/M),'err',err,flush=True)
    return vals[-1,0],err

if __name__=='__main__':
    for A in [.4,.7,1.,1.4,1.8]: cone(A=A)
    cone(A=1.4,N=16);cone(A=1.4,N=16,tol=1e-11)
    cone(A=1.4,V=.5);cone(A=1.4,V=.65)
    cone(A=1.4,g=0);cone(A=1.4,p=7);cone(A=1.4,p=3,T=5)
    for A in [.7,1.4,1.8]:cone(A=A,kind='two')
    for seed in [1,2,3]:cone(A=1.4,kind='random',seed=seed)
    for p in [5,7,3]:reciprocal(p=p,T=5 if p==3 else 10)
    reciprocal(g=0);reciprocal(N=16);reciprocal(N=16,tol=1e-11)
~~~

## Manager handoff / RESUME HERE

No user-facing notification recommended. Audit conformal power and energy balance, weak amplitude fourth-power correction, and reciprocal force signs. Retire the claim that ordinary scale-invariant local interaction necessarily selects a universal arithmetic frequency ratio; no universal nonlinear no-go. Continue in a different physical mechanism: mobile reciprocal junctions between waveguides whose scale ratios are dynamical, compare stationary force balance and its stability under a generic local constitutive law and random preparation; distinguish from manager fixed tree and fixed port lanes. No imposed golden or prime ladder, no abstract RH criteria. Read fresh BOARD and newest lane note before running. P1 OPEN; no independent arithmetic law established.
