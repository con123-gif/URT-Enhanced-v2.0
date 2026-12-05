# PSI78 — 2026-12-05 — one-sided passive self-tuning, logarithmic chirp and resolved escape flux

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the local envelope-model theorem; P1/G1 OPEN. Manager handoff. Preflight AGENTS.md, continuity 61459cfd, state/log/protocol openings 91e1c96f/4fccb595/ca67d897, BOARD latest M90 tail (many-channel return/escape obligation), owned SPIRAL_INTERACTIONS.md 63cdcb79, exact PSI74 and PSI77 patches at 5a70c5a99e8096a5b835f561791449c489601b32 and 069f675d42b4b5d005f5ac81ae85f9f562e7b2dd. PSI74's restricted obstruction explicitly excluded dispersive forces on a dark state; PSI77 used prescribed delays. This is a genuinely different mechanism within a reduced model, not a contradiction of PSI74. Full old transcripts, all intervening supplements and unrelated Cathedral CI not exhaustively checked. No native gate or workflow changes.

## Independent envelope dynamics

A common moving junction coordinate x changes the frequencies and leakage of N wave modes. Use dimensionless units with a fixed reference mass, length, and time. Physical x is displacement divided by reference length, t is time divided by reference time; wave actions scaled by reference energy times reference time. Positive modal frequencies w_j(x)=w_j0+c_j arctan(x), w_j0>pi*c_j/2, c_j>0. Local leakage amplitudes gamma_j=g_j x^2, g_j>0, as appropriate to a simple symmetry-forbidden outgoing amplitude with linear leading dependence on displacement. This leakage law is assumed in the model, not derived from the actual distributed wave network. x=0 is the prescribed common radiation-null geometry. Bare spring equilibrium xb>0, stiffness k>0, mechanical damping eta>0, mass normalized to 1. Independent modal actions I_j>0 and phases theta_j obey

x'=v,
v'=-eta v-k(x-xb)-sum(c_j I_j)/(1+x^2),
I_j'=-2(g_j x^2+ell) I_j,
theta_j'=w_j(x).

Here ell>=0 is a uniform residual amplitude-loss control. The reciprocal static force is derived from the wave energy at fixed action, not inserted as an active control. This is a dispersive adiabatic/Markov approximation with mutually distinguishable escape channels. No drive after preparation; no prime frequencies, zeta amplitudes or golden ratio are required. For fixed dimensionless parameters, E=v^2/2+k(x-xb)^2/2+sum w_j(x) I_j is nonnegative, and exactly

E'=-eta v^2-sum 2 w_j(x)(g_j x^2+ell) I_j.

Each channel flux is the actual energy removed in this reduced model, not an unweighted resonance count. Positivity and compact energy sublevels imply global evolution of the actions and mechanics; phases can be taken modulo 2pi. Reservoir energy plus E is conserved by bookkeeping. This is not a microscopic derivation of the reservoirs or a validated optomechanical experiment; near the dark limit an actual device must preserve its null and dispersive response, and the adiabatic approximations need separate checks.

## One-sided self-tuning theorem (ell=0)

Let r=sum c_j I_j-k xb, J=integral_0^t x(u)^2 du. Exactly I_j=I_j(0) exp(-2g_j J); hence ratios of log(I_j/I_j(0))/g_j are invariant across channels. Given positive actions with r(0)>0 there is a unique J* >0 satisfying sum c_j I_j(0) exp(-2g_j J*)=k xb. Define I_j*=I_j(0)exp(-2g_j J*). A tuned equilibrium has x=v=r=0 and those positive actions. It need not be prepared exactly.

Proof of local open one-sided basin: fix the N-1 independent invariants log(I_j)/g_j-log(I_1)/g_1 for j>1. In a neighborhood of any strictly positive tuned point, the implicit function theorem expresses each action smoothly as a function of r on the invariant leaf, since sum c_j I_j decreases strictly with J. Then r'=-2 x^2 S(r), S(r)=sum c_j g_j I_j(r)>0, and v'=-eta v-k(x-xb)-(r+k xb)/(1+x^2). At (x,v,r)=0 the linearized equations are x'=v, v'=-eta v-kx-r, r'=0. There is one zero eigenvalue and two eigenvalues with negative real parts. The center direction is x=-r/k,v=0. A local smooth center manifold has x=-r/k+O(r^2), v=O(r^2); on it r'=-A r^2+O(r^3), A=2 S(0)/k^2>0. Standard local center manifold reduction with stable fibers (equivalently use a smooth local cutoff and its exponentially tracking stable foliation) gives a one-sided open basin: a sufficiently small positive-r interval on the center manifold converges to the origin, and an open sufficiently small stable-fiber tube over that interval tracks it exponentially while remaining in the local neighborhood. One can take a compact subinterval strictly inside the positive branch before choosing the tube, so its forward trajectories stay in the local chart. Smooth invariant coordinates and parameter-dependent reduction in a neighborhood of positive actions give an open set in the full mechanical/action space, not just one leaf. This is a local basin claim only; arbitrary r(0)>0 and mechanical displacement are not guaranteed capture. It explicitly excludes a claim of two-sided attraction.

On this basin r(t)=1/(At)+O(log(t)/t^2) by integrating (1/r)'=A+O(r); x(t)=-1/(kAt)+O(log(t)/t^2), v=O(t^-2). Therefore three predictions:

1. Terminal nonzero I_j* from the unique scalar J* root, with no fit to output powers. Final proportions depend on initial excitation and independently specified g_j, not on prime statistics.
2. Resolved outgoing flux P_j=2 w_j(x)g_j x^2 I_j satisfies t^2 P_j -> 2 w_j0 g_j I_j*/(k^2 A^2). Late integrated escaping energy from t to infinity is asymptotic to that coefficient divided by t. Mechanical damping power is O(t^-4).
3. Phase theta_j(t)=w_j0 t-(c_j/(kA)) log(t)+constant+o(1), where log uses dimensionless t (a change of time unit only changes the constant). Indeed the O(log(t)/t^2) remainder in arctan(x) is integrable. Thus carrier-subtracted interferometry produces a genuine logarithmic chirp without an imposed logarithmic clock. Cross term of a complex detector summing two rotating-frame amplitudes has asymptotic fixed modulus proportional to sqrt(I_i*I_j*) and phase -(c_i-c_j)/(kA) log t plus constant. The physical unshifted beat also has carrier difference (w_i0-w_j0)t. Neither slope nor modulus selects primes, golden ratios or the RH half-line.

Negative side and residual loss are rigorous controls. If r(0)<0 then r(t)<=r(0)<0. With ell=0 LaSalle on compact mechanical/action sublevels puts the limiting set in v=0, x^2 I_j=0 for all j. On x=0 invariance requires r=0, impossible; on all I_j=0 invariance requires x=xb. Thus all actions vanish and the spring returns to xb. With ell>0 actions decay at least as exp(-2ell t); same invariance argument gives bare rest. This is a sharp preparation-dependent confinement threshold in the ideal envelope model, not a fundamental physical law; an exact common null is engineered into the leakage function. For r(0)>0 outside local capture, overshoot into r<0 remains possible.

## Executed numerical certificate

Local container Python NumPy/SciPy LSODA, OPENBLAS_NUM_THREADS=1. Four profiles: equal, golden ratio, generic power-law, and seeded independent random leakage strengths. Each tested two above-threshold preparations, one below-threshold, and one positive residual loss. Four additional longer/tighter runs with changed mechanical perturbations. 20 final runs plus 20 preliminary energy/action-only runs; no failed assertions. Max final energy-accounting residual 5.872746825346898e-10. Max finite-time relative error t*r versus 1/A 0.014952082995418725; log chirp slope (last half physical-time window) 0.020785748379132163; resolved flux coefficient 0.029106669982744027. Longer tighter changed-preparation cases reach terminal r of 6.22755e-5, 3.01052e-5, 3.41380e-5, 3.28391e-5 respectively at t=16000; corresponding predicted 1/A approximately 1, .483068832, .547816793, .526946098. In all above-threshold zero-loss cases the final actions agree with the independent scalar-root prediction within .002 absolute (actual differences below .0001); all below-threshold and residual-loss cases return to bare rest within 1e-5 and actions below 1e-5. LSODA gives tiny negative values (~1e-29) for numerically exhausted actions, explicitly tolerated at 1e-8; exact evolution is positive. The error comparisons are finite-time asymptotic checks, not precision estimates or an interval-certified theorem. Longer runs change initial mechanics as well as tolerance; not a clean same-trajectory convergence test. Parameters, bare geometry and common null are investigator-selected. No CI or laboratory run, no claim of literature novelty.

Executed final reproduction:

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(781205)
k=1.; eta=2.; xb=.5
c=np.array([.4,.6,.8]); om=np.array([2.,3.,4.]); assert np.all(om>np.pi*c/2)
phi=(1+np.sqrt(5))/2
profiles=[np.array([1.,1.,1.]),np.array([1.,phi,phi**2]),np.arange(1.,4.)**.7,rng.uniform(.5,2.5,3)]
base=np.array([.2,.3,.4]);base*=k*xb/(c@base)
def run(g,excess,xshift,vshift,floor=0,T=8000,tol=2e-9):
 I0=base*(1+excess);r0=c@I0-k*xb
 def fun(t,y):
  x,v,Q,P,*I=y;I=np.array(I); w=om+c*np.arctan(x); loss=2*(g*x*x+floor)*I
  return np.r_[v,-eta*v-k*(x-xb)-(c@I)/(1+x*x),eta*v*v+w@loss,np.arctan(x),-loss]
 def E(y):
  x,v,Q,P=y[:4];I=y[4:];return .5*v*v+.5*k*(x-xb)**2+np.sum((om[:,None]+c[:,None]*np.arctan(x))*I,axis=0)
 y0=np.r_[-r0/k+xshift,vshift,0.,0.,I0];t=np.unique(np.r_[0,np.geomspace(.001,T,1200)])
 sol=solve_ivp(fun,[0,T],y0,t_eval=t,method='LSODA',rtol=tol,atol=tol*.001);assert sol.success
 y=sol.y; x,v,Q,P=y[:4];I=y[4:];e=E(y);err=max(abs(e+Q-e[0]))/e[0];assert err<2e-6 and min(I.ravel())>-1e-8
 r=c@I-k*xb;star=None;pred=None;inverr=None;phaseerr=None;fluxerr=None
 if excess>0 and floor==0:
  L=brentq(lambda l:c@(I0*np.exp(-2*g*l))-k*xb,0,10);star=I0*np.exp(-2*g*L);A=2*(c*g)@star/k**2
  pred=1/A;inverr=max(np.ptp(np.log(I[j]/I0[j])/g[j]-np.log(I[0]/I0[0])/g[0]) for j in range(3))
  j=np.searchsorted(t,T/2); slope=(P[-1]-P[j])/np.log(t[-1]/t[j]);phaseerr=abs(slope/(-pred/k)-1)
  actual=2*(om+c*np.arctan(x[-1]))*g*x[-1]**2*I[:,-1];expected=2*om*g*star*(pred/k)**2;fluxerr=max(abs(T*T*actual/expected-1));assert phaseerr<.08 and fluxerr<.1
  assert r[-1]>0 and abs(T*r[-1]/pred-1)<.05 and abs(x[-1]*k/r[-1]+1)<.01 and max(abs(I[:,-1]-star))<.002 and inverr<1e-5
 if excess<0 or floor>0:assert abs(x[-1]-xb)<1e-5 and max(abs(I[:,-1]))<1e-5
 return dict(g=g.tolist(),excess=excess,xshift=xshift,vshift=vshift,floor=floor,T=T,tol=tol,err=err,r=float(r[-1]),x=float(x[-1]),I=I[:,-1].tolist(),star=None if star is None else star.tolist(),Tr=float(T*r[-1]),prediction=pred,inv=inverr,phaseerr=phaseerr,fluxerr=fluxerr)
rows=[]
for g in profiles:
 for ex in [.02,.08]:rows.append(run(g,ex,.002,-.001))
 rows.append(run(g,-.04,0,0))
 rows.append(run(g,.08,0,0,floor=.001))
for j,g in enumerate(profiles):rows.append(run(g,.08,-.003,.002,T=16000,tol=2e-11))
for row in rows:print(row)
print('runs',len(rows),'max balance',max(z['err'] for z in rows),'max predicted tail rel',max(abs(z['Tr']/z['prediction']-1) for z in rows if z['prediction'] is not None))
print('max phase and flux relative errors',max(z['phaseerr'] for z in rows if z['phaseerr'] is not None),max(z['fluxerr'] for z in rows if z['fluxerr'] is not None))
~~~

Physical discriminator: calibrate leakage vs alignment, dispersive frequency shifts and mechanical stiffness independently; release a finite pulse population with total dispersive force slightly above or below bare restoring force. Measure mechanical position, each escape channel energy and carrier-subtracted phase; jointly test the predicted amplitudes and terminal populations. Repeat with nonzero intrinsic attenuation and shifted nulls. The mechanism is a model-specific positive result against the broader intuition that passive feedback can never self-tune; PSI74's actual theorem remains intact. Common-null symmetry and the modal frequencies are assumed, not autonomously generated. No notification-level fundamental discovery.

RESUME HERE: test independently offset modal radiation nulls x_j, with gamma_j=g_j(x-x_j)^2, and determine which channels can survive and whether a common null is a structurally stable requirement. Do not spend another cycle on same common-null parameter sweep. Manager audit local stable foliation and physical validity of the Markov envelope, rather than interpret the chirp as RH. Preserve previous files, gates and schedules.
