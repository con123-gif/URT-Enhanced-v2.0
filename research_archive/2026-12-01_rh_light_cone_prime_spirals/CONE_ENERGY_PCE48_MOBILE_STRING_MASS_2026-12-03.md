# PCE48 — native positive-energy string: mobile scatterer selection and protected ratios

2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact frozen continuum and conditional adiabatic force; P1/G1 OPEN. Manager handoff only. Read AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, BOARD c3b83207 through M49, CONE_ENERGY 66f5f61a, SCATTERING 9a87e999, SPIRAL_INTERACTIONS 63cdcb79 (large records sampled); PCE47 actual commit 2a3ac6a0d7fe22f4ea4a9563de663b8c897251d3 patch recovered. Board M49 asks inertia-protected ratios or explicit exclusion through participation derivative. This uses a continuum string with mobile point scatterers, not M49 strain harmonic mixing, or PCE47 envelope coupling. Old auxiliary records and separate CI verdict not exhaustively reconciled. No literature novelty claim, no physical gate or protected workflow changed.

## Independent physical model
Taut string with fixed endpoints, length L, uniform linear mass density rho>0 and tension S>0. Positive point masses m_i at distinct interior positions x_i. Frozen transverse linear energy is 1/2 integral (rho u_t²+S u_x²) dx + 1/2 sum m_i u_t(x_i)². The frozen eigenproblem is -S u''=rho omega² u between masses, u continuous, S[u']_i=-m_i omega² u(x_i), Dirichlet ends. Mass norm N=integral rho u² + sum m_i u(x_i)². No logarithmic coordinates, primes, zeta, or target ratios prescribed. Frozen model is exact for the ideal linear string with stationary masses. For slow longitudinal mobile beads, assume negligible longitudinal friction, a single isolated populated transverse branch, conserved adiabatic action J, and sufficiently small transverse slopes/speeds; the leading effective mechanical Hamiltonian is sum P_i²/(2M_i)+J omega(x). M_i are longitudinal effective inertias, which need not equal m_i in a guided-bead emulator. Energy units J times angular frequency. This is a conditional adiabatic approximation, not an exact full moving-mass string equation; convective velocity terms, mode exchange, collisions, and nonadiabaticity require separate treatment.

## Exact ground-frequency bound, no separated stationary delay selector

Let k=omega sqrt(rho/S), mu_i=m_i/rho (length), total mu. For the lowest eigenvalue 0<k<pi/L by the Rayleigh principle with the bare ground sine as test (each interior positive mass adds strictly positive norm). For such k the Dirichlet resolvent of -d²/dx²-k² has positive kernel
G_k(x,y)=sin(k min(x,y)) sin(k (L-max(x,y)))/(k sin(kL)).
The eigencondition is that k² diag(sqrt(mu_i)) G_k diag(sqrt(mu_i)) has largest eigenvalue 1. This is the first crossing: the resolvent is positive and strictly increasing in k² in quadratic-form order, and the ground solution is positive by minimization (absolute value and uniqueness of the ODE/jump continuation). The matrix is positive semidefinite. Its top eigenvalue is at most trace, and each diagonal kernel value is at most G_k(L/2,L/2), strictly unless x=L/2, from the cosine product formula. Consequently k² mu G_k(L/2,L/2) >=1, so
omega_ground(x) >= sqrt(S/rho) k_c,
where k_c mu = 2 cot(k_c L/2), unique root in (0,pi/L). Strict unless all mass is at midpoint, when the matrix is rank one and the lower bound attained by a single combined mass. The function k² mu G_k(mid,mid)=k mu tan(kL/2)/2 is strictly increasing. If beads cannot coincide, this gives an infimum, not an attained configuration. This bound covers arbitrary mass distributions of finitely many positive point masses, not only equal beads. At fixed total action J>0 and no mechanical restoring forces, the adiabatic energy favors central clustering, not a geometric hierarchy.

Stronger: for any simple frozen branch the exact derivatives at distinct interior points are
d omega/d m_i = -omega u(x_i)²/(2N),
d omega/d x_i = -omega m_i u(x_i)(u'(x_i-)+u'(x_i+))/(2N).
The mass derivative follows from the generalized Rayleigh variation. For the position derivative, let lambda=omega², vary x_i, and w=partial u/partial x_i on fixed open intervals. The concomitant W=S(u w'-u' w) has derivative -rho lambda' u². At unshifted masses [W]=-lambda' m_j u_j². At the shifted mass differentiation of moving continuity gives [w]=u'_- -u'_+, and differentiation of the derivative jump gives S[w']=-lambda' m_i u_i-lambda m_i(w_-+u'_-); u'' has equal one-sided values. Substitution yields [W]=-lambda' m_i u_i²-lambda m_i u_i(u'_-+u'_+). Integrating with Dirichlet endpoints yields the stated position derivative. The derivative applies to isolated simple eigenbranches with fixed ordering; coinciding beads are outside this derivative's domain.

Ground u>0; u''=-k²u<0 between beads and every slope jump is strictly negative. The average slopes at ordered distinct beads strictly decrease, hence at most one is zero. For two or more distinct freely mobile beads there is NO interior stationary configuration of the adiabatic ground-branch potential J omega. In particular, no golden or arbitrary logarithmic spacing can be a stationary free configuration of this specific model. For one bead the unique stationary configuration is midpoint by reflection and strict concavity (or explicit matching). For a conservative adiabatic Hamiltonian this statement does not assert asymptotic capture; mechanical stops, springs, excited branches, multiple wave actions, and other physical constitutive laws can alter it.

## Exact protected resonance ratios and participation

For any positive simple branch, d log(omega)/d log(m_i)=-m_i u_i²/(2N). Thus independence from every transverse bead mass is equivalent to nodes at every bead. At fixed positions, exactly mass-independent frequencies are bare-string frequencies omega_n=n pi sqrt(S/rho)/L satisfying n x_i/L integer for all i: if the derivative vanishes for all masses, each node kills its derivative jump and the eigenfunction is a global bare sine. Conversely the sine is an eigenfunction for all masses. If even one position fraction is irrational, there are no exactly mass-independent frequencies. If all fractions are rational, the common nodal modes are precisely multiples of the lcm of their reduced denominators. At the ground-energy clustered geometry x=L/2, n=2,4,6,... survive; ratios between these protected frequencies are rational integers or rational quotients, not an arithmetic logarithmic hierarchy. The ground branch depends strictly on total mass, and its ratio to a protected line varies continuously from the bare ratio and becomes unbounded as mass grows (k_c ~ 2/sqrt(mu L)). For arbitrary pairs the log-ratio derivative is a difference of mass participations; equal participation could allow other protected ratios and is NOT excluded by this theorem. No classification of all protected ratios claimed.

Concrete test: on a taut string independently measure tension, density, bead masses and locations. Measure frozen ground frequency and the signed slope-averaged mode derivative, then compare the calibrated slow longitudinal force to -J d omega/d x_i. Vary longitudinal inertia without altering frozen material values; force zero set unchanged within the adiabatic approximation. Under midpoint clustering, measure the fixed even bare modes and vary transverse bead mass; the ground moves, nodal lines stay fixed. Move the bead by a small irrational fraction (experimentally: a generic offset with finite resolution) to break the nodal symmetry; the previous protected lines generally shift. Finite experimental precision cannot certify irrationality. Use uniform, generic power-law, random and imposed golden-spacing controls. This contrasts genuine nodal protection with arbitrary absolute frequency selection, not an RH-specific observation.

## Local executed certificate
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, seed 481203. Units L=S=rho=1. 48 layouts (2,4,8,16 beads; uniform, power-law exponent 1.7, random, imposed golden progression; three total masses .2,1,5, random normalized positive bead masses). Compared the Green-matrix first crossing to independent exact segment shooting, checked the central lower bound and strictly ordered mean slopes, and compared 360 position and 360 transverse-mass derivatives against centered finite differences using independently integrated mass norm. Max shooting residual 9.159339953157541e-16; max absolute position derivative discrepancy 2.131179677178352e-9; mass derivative discrepancy 1.9596546607658638e-10; smallest sampled positive central-bound gap .03896845708416896. Forty protected-line shooting tests and forty broken-reflection controls: max protected residual 3.898171832521295e-17. First protected line / ground frequency at total masses .05,.2,1,5,20: 2.0998140903,2.3911573052,3.6515982797,7.2580801877,14.1666083729. All assertions passed locally. Parameters investigator-selected, not fitted. No time-dependent mobile-string simulation or laboratory verification. Numerical controls do not establish the theorem; proof above does. Reproduction follows.

~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigh
rng=np.random.default_rng(481203)
def green(k,x):
    a=np.minimum.outer(x,x); b=np.maximum.outer(x,x)
    return np.sin(k*a)*np.sin(k*(1-b))/(k*np.sin(k))
def ground(x,m):
    s=np.sqrt(m)
    def f(k): return k*k*eigh(s[:,None]*green(k,x)*s[None,:],eigvals_only=True)[-1]-1
    return brentq(f,1e-8,np.pi-1e-10,xtol=1e-14)
def shoot(k,x,m,return_states=False):
    q=np.array([0.,1.]); prev=0.; states=[]
    for a,b in zip(np.r_[x,1.],np.r_[m,0.]):
        c=np.cos(k*(a-prev));s=np.sin(k*(a-prev));q=np.array([c*q[0]+s*q[1]/k,-k*s*q[0]+c*q[1]])
        ul,dl=q; q[1]-=k*k*b*q[0];states.append((ul,dl,q[1]));prev=a
    return (q[0],np.array(states[:-1])) if return_states else q[0]
def norm_mass(k,x,m):
    q=np.array([0.,1.]);prev=0.;norm=0.
    for a,b in zip(np.r_[x,1.],np.r_[m,0.]):
        d=a-prev; A,B=q[0],q[1]/k
        norm+=A*A*(d/2+np.sin(2*k*d)/(4*k))+B*B*(d/2-np.sin(2*k*d)/(4*k))+A*B*np.sin(k*d)**2/k
        c=np.cos(k*d);s=np.sin(k*d);q=np.array([c*q[0]+s*q[1]/k,-k*s*q[0]+c*q[1]])
        norm+=b*q[0]**2;q[1]-=k*k*b*q[0];prev=a
    return norm
maxshoot=maxforce=maxmass=0.; min_gap=np.inf;rows=0; sep=0
for n in [2,4,8,16]:
 for kind in ['uniform','power','random','golden']:
  for mass in [.2,1.,5.]:
   if kind=='uniform': x=np.arange(1,n+1)/(n+1)
   elif kind=='power': x=.05+.9*(np.arange(1,n+1)/(n+1))**1.7
   elif kind=='random': x=np.sort(rng.uniform(.05,.95,n))
   else:
    w=((1+np.sqrt(5))/2)**np.arange(n+1); x=np.cumsum(w)[:-1]/sum(w)
   m=mass*rng.uniform(.5,1.5,n);m*=mass/sum(m)
   k=ground(x,m);kc=ground(np.array([.5]),np.array([mass]));min_gap=min(min_gap,k-kc);assert k>kc
   v,st=shoot(k,x,m,True);maxshoot=max(maxshoot,abs(v));assert abs(v)<1e-10
   nm=norm_mass(k,x,m);u,dl,dr=st.T
   assert np.all(u>0) and np.all(np.diff((dl+dr)/2)<0)
   fx=-k*m*u*(dl+dr)/(2*nm);fm=-k*u*u/(2*nm)
   for i in range(n):
    e=min(1e-5,.1*min(x[i]-(x[i-1] if i else 0),(x[i+1] if i+1<n else 1)-x[i]))
    dx=np.zeros(n);dx[i]=e
    df=(ground(x+dx,m)-ground(x-dx,m))/(2*e);maxforce=max(maxforce,abs(df-fx[i]));assert abs(df-fx[i])<2e-6
    e=min(1e-5,m[i]*.05);dm=np.zeros(n);dm[i]=e
    df=(ground(x,m+dm)-ground(x,m-dm))/(2*e);maxmass=max(maxmass,abs(df-fm[i]));assert abs(df-fm[i])<2e-6
    sep+=1
   rows+=1
print('cases, derivatives per kind',rows,sep,'max shoot/position/mass',maxshoot,maxforce,maxmass,'min ground bound gap',min_gap)
mx=0.;ratios=[]
for mass in [.05,.2,1.,5.,20.]:
 x=np.array([.5]);m=np.array([mass]);g=ground(x,m)
 for j in range(1,9):
  k=2*j*np.pi;e=abs(shoot(k,x,m));mx=max(mx,e);assert e<1e-10
  xb=np.array([.5+np.sqrt(2)/100]);assert abs(shoot(k,xb,m))>1e-6
 ratios.append((mass,2*np.pi/g))
print('protected residual',mx,'first protected/ground ratios',ratios)
~~~

RESUME HERE: manager audit requested, no notification as scoped model-class result, no fundamental discovery. Native ground-mode reciprocal pressure gives a mathematically clean obstruction to a separated hierarchy, and nodal protection generates a simple commensurate ladder. Next distinct question: whether competing independently populated transverse branches produce robust noncommensurate relative spectral selection under mass perturbation, using the signed average-slope force balance and participation difference; do not infer independent conservation of multiple wave actions through avoided crossings. No further parameter sweep of the ground branch. Previous research, gates, workflows and schedules unchanged.
