# PS87 — traveling-contact sidebands and reciprocal recoil saturation
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped effective-model identities and bounds. Executed local certificate. P1/G1 OPEN. Manager audit requested.

Preflight: root AGENTS a45bff80, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd excerpts, SCATTERING.md 9a87e999, BOARD e38a22a8 (M95), PS86 blob a2844a47fe5f7615af3bdc665b60fb38bbe51177, commit 486434fd8db76f4e8764f28c0c5780ffe768def7. PS86 exact common conformal clock cannot populate empty modes; here the spatially varying translating contact does. Recovered conversation summaries Dec 1 06:14/06:23 modular echo, Nov 30 19:00 modular scattering, Dec 3 16:15 recoil and Dec 5 00:11 tuned clock; PA46–48 and X89/X90 recoil are distinct prior mechanisms, not priority evidence. Full transcripts, exhaustive specialist archive and current CI verdict unchecked. M95 handoff remains frozen branch torque; PS86 completed that handoff, this is a distinct next step. No native Cathedral claims, gate changes, workflow changes, or board writes. Literature search found generic nonlinear detuning and trapping (e.g. https://doi.org/10.1103/PhysRevLett.86.4306 and https://doi.org/10.1103/PhysRevLett.99.265004); not an exhaustive priority search and those are not this model.

## Autonomous conservative model
Periodic ring, positive-frequency complex wave amplitudes a_k, integer angular mode k in [-K,K], wave action normalized to one. Effective number-conserving Hamiltonian
H=P²/(2I)+sum omega_k |a_k|²+eps a† V(theta) a,
V(theta)_{kl}=V_{k-l} exp[-i(k-l)theta], V_{-j}=conj(V_j), V0=0.
omega_k=sqrt(k²+m²), m>0. Dimensionless time unit R/c, action unit A0, energy unit A0 c/R, inertia unit A0 R/c; omega, eps are in units c/R, m is a gap in these same frequency units (not necessarily a particle mass). Rotor angle theta and angular momentum P are canonical. This is a prescribed rigid spatial profile carried by a freely evolving rotor, not autonomous formation of its shape. Positive-frequency envelope model (no pair creation); not exact relativistic scalar wave or native modular cusp. Choosing m=.5 yields a numerical squared threshold .25 but that is an input, not curvature or RH. No arithmetic or prime data used.

Hamilton equations i adot=(omega+eps V(theta))a, theta_dot=P/I, Pdot=-partial_theta H. Translation covariance gives exact J=P+L, L=sum k |a_k|²; H and N=sum |a|² conserved. In rotor frame b_k=a_k exp(i k theta+i omega0 t),
i bdot_k=(omega_k-omega0-k P/I)b_k+eps (V b)_k,
Pdot=i eps b†[diag(k),V]b, real. Independent P evolution in numerical implementation, not imposed J. A local contact now populates initially absent modes; mechanical recoil changes detuning without external drive. This is not asymptotic open scattering.

Start b=e0, P=P0=I v0, N=1. Exact energy difference, using J,
0=sum (omega_k-omega0-k v0)|b_k|²+L²/(2I)+eps b†V b.
If |v0|<vcrit=omega1-omega0 then gap g=min_{k!=0}(omega_k-omega0-k v0)>0: convexity of sqrt(k²+m²) gives increasing positive secant slopes. Let n=1-|b0|², B=norm(V_exc,0), D=operator norm(V_exc,exc). By Cauchy-Schwarz and nonnegative recoil term,
(g-eps D)n <=2 eps B sqrt(n(1-n)) <=2 eps B sqrt(n).
For eps>=0 and g>eps D, n <= (2 eps B/(g-eps D))² for all times. Not strictly zero scattering: the finite linewidth mixing is allowed, but uniformly O(eps²) at fixed detuning. This is a kinematic bound from energy and angular momentum, not a spectral decay bound.

At v0=vcrit the k=1 channel is uniquely resonant, with all k!=0,1 having strictly positive detuning. In exact two-mode model (not invariant in full ring) x=|b1|²=L. Write relative phase phi including V1 phase. Energy becomes 0=x²/(2I)+2 eps |V1| sqrt(x(1-x)) cos(phi). For eps |V1|>0 unique positive turning fraction X in (0,1) obeys
X³/(1-X)=16 I² eps² |V1|².
Indeed xdot²=4 eps² |V1|² x(1-x)-x⁴/(4 I²); initial amplitude derivative is nonzero, first rise has x~eps² |V1|² t², the positive root is simple and reached in finite time by quadrature. At small eps, X~(4 I eps |V1|)^(2/3). For infinite rotor inertia at fixed eps and initial speed, exact two-mode resonant transfer tends to one, whereas finite inertia suppresses it. This is a falsifiable recoil law, not a universal arithmetic exponent. For fixed finite I and K in full multimode model, let y=sum_{k!=0,1}|b_k|², delta=min positive detuning outside {0,1}, S=delta y+L²/(2I). Energy yields S<=eps C sqrt(n) for C=2B+D (since n<=1). Also x<=|L|+Ky, so n<=sqrt(2 I S)+(K+1)S/delta. First S<=eps C then S=O(eps S^(1/4)) as eps->0; hence S=O(eps^(4/3)), x=O(eps^(2/3)), y=O(eps^(4/3)), uniformly in time. This proves an upper bound only; no general full multimode asymptotic coefficient or lower bound claimed, constants may depend on K. No infinite-dimensional convergence theorem.

Physical test: independently calibrate wave dispersion, contact Fourier coefficient V1 and rotor inertia; initialize uniform wave and freely launch at measured adjacent frequency gap. Measure mode-1 action, rotor momentum change and higher sideband leakage. Compare at .65 times the gap and at the gap, then vary coupling without fitting. A fixed-speed external motor is a different energy source, not equivalent. Distinct profiles with same first harmonic test specificity. The resonant epsilon^(2/3) scaling is generic finite-inertia recoil; power-law and randomized profiles reproduce it. No log-frequency or prime distribution emerged. No discovery priority or arithmetic-specific claim. No physical experiment performed.

## Executed local certificate
Python NumPy/SciPy local sandbox. 28 main trajectories (4 two-mode, 24 full modes), 3 duplicate baselines and 3 combined larger-K/tighter-tolerance refinements, 34 total integrations. K=5 or 8, I=1,m=.5, eps=.002,.005,.01,.02, ratios .65 and 1; first Fourier coefficient .5 for all profiles. Random higher harmonics seed 871205. All programmed assertions passed. Main max absolute H,J,N residuals respectively 7.02267133e-11, 6.25880459e-11, 6.29077901e-11; max combined refinement difference in reported non-error outputs 1.00529974e-7. Two-mode numerical max x agrees with root within 2e-6 assertion, actual largest difference ~2.2e-9 by rounded output. Main resonant full peak x (cos,power,random) at eps=.002: .0249909309,.0249725211,.0249875921 vs root .0249867725. At eps=.02: .112670893,.111735107,.112524150 vs root .112403174. Largest sampled off-resonant other-mode population at resonance .000536026 (power .02). Subcritical peak total excitation at .002: .0000892935,.0000894545,.0000894573; at .02: .00847566,.00837073,.00847183. Bounds checked with computed g,B,D. Sampling finite window T=4/eps^(2/3), 5001 samples; sampled maxima not full continuum maxima, analytic two-mode result independent of sampling. Random and power controls have investigator-selected spectra, fixed m, I, coupling, initial uniform mode, observation window and launch speeds. Refinements only at eps=.005 and resonance; no separate cutoff and tolerance error attribution. No lab, CI, physical material realization or independent audit. Negative discriminator for generic recoil as arithmetic selector, not decisive falsification of broader RH-as-physics. No notification threshold met.

Manager audit request: verify momentum sign, turning fraction and finite-K bound; distinguish positive-frequency action and real wave energy, and compare with any previous specialist recoil results before novelty. Next investigate autonomous contact shape degree of freedom with an independently determined stiffness and whether it changes the recoil selection rule, or retire this ring family if no arithmetic discriminator. Previous research and schedules unchanged.

## Executed reproduction
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(871205)
c={j:complex(rng.normal(),rng.normal())/j**2 for j in range(2,17)}
def coeff(j,kind):
 if j<0:return np.conj(coeff(-j,kind))
 if j==0:return 0.
 if j==1:return .5
 if kind=='cos':return 0.
 if kind=='power':return .5/j**2
 return c[j]*.3

def run(kind,eps,ratio,K=5,I=1.,mass=.5,tol=2e-10,two=False):
 k=np.array([0,1]) if two else np.arange(-K,K+1); n=len(k);i0=np.where(k==0)[0][0];i1=np.where(k==1)[0][0]
 w=np.sqrt(k*k+mass*mass);d=w-mass;v0=ratio*d[i1];P0=I*v0
 V=np.array([[coeff(int(i-j),kind) for j in k] for i in k],complex);comm=(k[:,None]-k[None,:])*V
 a0=np.zeros(n,complex);a0[i0]=1
 def rhs(t,y):
  a=y[:n];P=y[n].real;v=P/I
  return np.r_[-1j*((d-k*v)*a+eps*(V@a)),(1j*eps*np.vdot(a,comm@a)).real+0j]
 T=4/eps**(2/3);t=np.linspace(0,T,5001)
 sol=solve_ivp(rhs,(0,T),np.r_[a0,P0],t_eval=t,method='DOP853',rtol=tol,atol=tol/100);assert sol.success
 a=sol.y[:n];P=sol.y[n].real;pop=abs(a)**2;L=k@pop;H=P**2/(2*I)+w@pop+eps*np.sum((a.conj()*(V@a)).real,axis=0)
 err=max(abs(H-H[0]));mom=max(abs(P+L-P0));norm=max(abs(pop.sum(0)-1));x=pop[i1];exc=1-pop[i0];other=exc-x
 pred=brentq(lambda z:z**3/(1-z)-16*I**2*eps**2*abs(V[i1,i0])**2,0,1-1e-12)
 assert max(err,mom,norm)<2e-7
 if ratio<1:
  keep=k!=0;g=min((d-k*v0)[keep]);B=np.linalg.norm(V[keep,i0]);D=np.linalg.norm(V[np.ix_(keep,keep)],2)
  if g>eps*D:assert max(exc)<(2*eps*B/(g-eps*D))**2+1e-8
 if two and ratio==1:assert abs(max(x)-pred)<2e-6
 return np.array([max(x),pred,max(other),max(exc),err,mom,norm])
rows=[]
for eps in [.002,.005,.01,.02]:
 r=run('cos',eps,1,two=True);rows.append(r);print('two',eps,r)
 for kind in ['cos','power','random']:
  for ratio in [.65,1.]:
   r=run(kind,eps,ratio);rows.append(r);print(kind,eps,ratio,r)
   if ratio==1 and eps==.002:assert abs(r[0]/r[1]-1)<.06
for kind in ['cos','power','random']:
 r=run(kind,.005,1);r2=run(kind,.005,1,K=8,tol=2e-12);print('ref',kind,r2,'diff',max(abs(r[:4]-r2[:4])));assert max(abs(r[:4]-r2[:4]))<.001
print('max errors',np.max(rows,axis=0)[4:])
~~~
