# PS96 — finite-frequency cusp-port clock versus independently stored energy

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified separable, conservative port model. P1/G1 OPEN. No RH proof, novel literature theorem or laboratory discovery. Manager audit requested; no routine notification.

Preflight: root AGENTS a45bff80; state 91e1c96f, log 4fccb595 (head and tail), protocol ca67d897, continuity 61459cfd, CI summary c7365c0d (03:20, d8dd9dc, unrelated PASS); project AGENTS not found. Board 33ac32df (M105), PS95 commit 25317f37372a09b226db9e941a050d65b04e2c0c, blob e7b9ec10, retrieved. Board searched for dwell time, self/boundary interference, Airy, Bessel and group delay. Manager M83 matched propagating branches gave dwell=group delay, not this reflective cutoff; integration I76 used endpoint term at a fixed exterior momentum (bounded there); prior Dec 2 radial scattering delay grew with barrier stiffness, different parameter. Recovered Nov 30 18:57 cusp Fourier operator and distinction between edge and resonance, Dec 1 06:14 scattering/echo convention, Dec 1 14:16 golden tunnel; Dec 3 03:19 single-channel versus full spectrum Weyl laws. Earlier Dec 5 06:19 reference to independent reflection-group-delay threshold has no details recovered; cannot assert novelty relative to that record. Full historical logs and earlier raw receipts not recovered. This is a finite-frequency **local** cusp experiment following PS95, not its full modular section or a claim of equivalence to its invariant ray return distribution. No changes to board, other lanes, registry, protected files, old gates or schedules.

Background check: Levitin and Strohmaier, Computations of eigenvalues and resonances on perturbed hyperbolic surfaces with cusps, https://www.researchgate.net/publication/329641462_Computations_of_eigenvalues_and_resonances_on_perturbed_hyperbolic_surfaces_with_cusps (Fourier Bessel boundary operator); Hunsicker, Roidos and Strohmaier, https://doi.org/10.4171/JST/66 (generalized cusp scattering); group delay interpretation caveat https://pmc.ncbi.nlm.nih.gov/articles/PMC5732014/. Derivation below independent of their detailed formulae.

## Physical system and independently calibrated measurements

Unit curvature radius and wave speed for dimensionless expressions; restore length ell, physical time ell/c and omega_phys=c*omega/ell. Modular cusp region y>=1, x mod 1, r=log y. Metric ell^2(dr^2+e^(-2r)dx^2). Scalar wave equation with positive Laplace operator. Set u=e^(r/2) v(r) exp(2pi i n x); measure becomes dr for v and the operator is -d_r^2+1/4+a^2 e^(2r), a=2pi |n|. This follows by conjugation of -d_r^2+d_r-e^(2r)d_x^2. Independent channels are integer transverse Fourier modes (not primes). Attach a designed constant canonical-potential lead on r<0 with V_total=1/4+a^2, continuity of v,v' at r=0. This is a calibrated port in the reduced canonical wave equation, not the full modular compact core and not automatically a bare cylinder with geometric matching. Hamiltonian H=1/2 integral (v_t^2+v_r^2+V_total v^2) dr, nonnegative, local energy flux -v_t v_r. Real fields can be reconstructed with cos transverse modes. For n=0 the cusp potential is constant 1/4, so in this port model it transmits without reflection; the global modular zeta scattering coefficient would instead require the compact core's matching. Global threshold 1/4 does not determine transverse channel opening omega0=sqrt(1/4+a^2).

Fix n>0 and omega>omega0, p=sqrt(omega^2-1/4-a^2), k=sqrt(a^2+p^2). Decaying right solution f=K_(ik)(a exp r), real up to constant. The left field exp(ipr)+R exp(-ipr), time convention exp(-i omega t); match to right psi=(1+R)f/f(0). With m=f'(0)/f(0), R=(ip-m)/(ip+m), |R|=1. A zero of f(0) is handled by the unnormalized expression; below we exclude those isolated points and use continuous limits if needed. Near p=0 there are no such zeros: f solves f''=a^2(e^(2r)-1)f at threshold, decays at infinity and can be chosen positive, f'<0 at 0. A zero would contradict integration of f(-f''+q f)=0 with q>=0 and Dirichlet endpoint. Convexity then gives f'(0)<0. In particular m0<0 finite. The control has the same port and identical wall value/slope, but V_total=1/4+a^2(1+2r), right f=Ai((2a^2 r-p^2)/(2a^2)^(2/3)). It too has m0<0. This is a linear power-law *potential* control, not a constant-curvature surface.

## Exact physical distinction between group delay, integrated norm, and energy

Let I=integral_0^infty (f(r)/f(0))^2 dr. Differentiate f''=(V_total-omega^2)f w.r.t. omega^2, integrate Wronskian derivative -f^2 with zero boundary term at infinity: d m /d(omega^2)=I. This is exact away from f(0)=0; analytic dependence near p=0 follows from the explicit decaying Bessel or Airy solution. Differentiation of R gives the reflection phase derivative at reference plane r=0:
tau_phase = 4 omega p I/(m^2+p^2) - 2 omega m/[p(m^2+p^2)] = D+B.
D is integrated |psi|^2 divided by p/omega, with unit incident amplitude (norm-based dwell observable, not generally the physical energy dwell). B is an endpoint/incident-reflected interference term. Derive the actual canonical time-averaged stored wave energy E_right=1/4 integral (omega^2 |psi|^2+|psi'|^2+V_total|psi|^2) dr and incident flux F_in=omega p/2. Integration by parts gives integral(|psi'|^2+V_total |psi|^2)=omega^2 integral |psi|^2-|psi(0)|^2 m, where |psi(0)|^2=4p^2/(p^2+m^2). Therefore
tau_energy=E_right/F_in=D+B p^2/omega^2.
It is an independent physical energy observable. The canonical field differs from the original metric energy on the cusp by a boundary term: integrating |v'+v/2|^2 subtracts |v(0)|^2/2 from the derivative-plus-1/4 integral, so the metric cusp time-average energy differs by -|psi(0)|^2/8 in these units. That correction divided by F_in is O(p), not a 1/p divergence. The canonical port model is the tested Hamiltonian.

As p->0+, omega->omega0, m=m0+O(p^2), I=I0+O(p^2), so
tau_phase ~ -2 omega0/(m0 p) -> +infinity,
D ~ 4 omega0 I0 p/m0^2,
tau_energy ~ [4 omega0 I0/m0^2 - 2/(omega0 m0)] p -> 0.
Thus arbitrarily long positive reflection group delay coexists with vanishing actual right-side energy per incident flux, and perfect reflection. It cannot be used as evidence of long cusp trapping. This exact counterexample holds at fixed geometry and fixed transverse label, not by retuning a material parameter. For fixed nonzero incident energy flux the right-side energy still vanishes; for unit incident amplitude the incoming flux itself vanishes. Distinguish phase delay from first-arrival time or delay of a broadband pulse (narrowband required, bandwidth much smaller than omega-omega0). No claim that all reflection delay is fictitious or that no delay can indicate trapping.

Classical Hamiltonian symbol comparison for the **effective reduced dispersion** omega^2=p_r^2+V_total: round-trip time from port to turning point = 2 omega integral_0^rturn dr/sqrt(omega^2-V_total). For exponential wall = 2 omega/k acosh(k/a); linear wall = 2 omega p/a^2. Both O(p). The geometric-optics metric ray ignores the conjugation correction 1/4: for same omega and n its actual time would be 2 acosh(omega/a), not the effective reduced expression; it remains finite at omega0. Neither gives divergent phase delay. This is not a comparison of distributions for PS95's global modular ray section; the finite-frequency local port is a controlled partial implementation and the global section measurement remains open.

Falsifiable prediction: build independently calibrated matched canonical scalar waveguide lead and narrowing exponential or graded linear cutoff region; inject a narrowband mode, measure reflected phase at fixed plane and integrated right-side kinetic/elastic/potential energy, separately normalize by incident flux. Approach the same transverse cutoff at fixed material. Reducing p by 10 increases phase delay by 10 but decreases right-side energy dwell by 10 asymptotically. Compare linear wall with matched value/slope, another open transverse mode at the SAME carrier, and random relative channel preparations. No primes or zeta frequencies supplied. Finite loss, aperture, imperfect lead matching, finite wall length, modal mixing, bandwidth and detector noise are limitations. This predicts a known type of threshold/interference effect, not a new fundamental law. The selected geometry, boundary, control, mode indices and momenta are investigator choices; no autonomous geometry formation. The result is not a falsification of RH-as-physics in general.

## Local executed receipt

Python/NumPy/SciPy/mpmath in sandbox, 30 final wall/channel/momentum runs, 4 same-carrier checks and 4 tighter ODE refinements, four seeded random weighted-summary controls of independently retuned channels (NOT a common-carrier coherent mixture). No zeta evaluations or fitted parameters. Bessel/Airy phase derivative compared with independently integrated backward wave ODE, directly integrated canonical energy, exact logarithmic derivative and Wronskian identity. All final assertions passed. Maximum | |R|-1 | 2.22044605e-16, relative log derivative discrepancy 3.08003559e-9, scaled phase decomposition discrepancy 1.23191720e-8, scaled energy identity discrepancy 8.49064840e-11. Maximum sampled refinement change in D 2.78135612e-8. These are observed errors, not rigorous quadrature bounds.

Initial norm-only run passed. First energy-extension run failed assertion for exponential n=1, p=pi: direct energy dwell 1.0126126123 vs 1.0126141782 formula (short tail truncation); increased exponential endpoint margin .75->1.1 and linear Airy scale margin 8->12 without changing tolerance. Final code below. Tail integrals approximated, exact decaying logarithmic derivative at endpoint. All numeric assertions final passed.

Example exp n=1 p=.001: phase delay 3785.170755, D=.0002593346163, B=3785.170496, effective ray=.000319316154, canonical energy dwell=.0003546107593. At p=.01: phase 378.5180197, energy dwell=.003546103653. At p=.1: phase 37.86124478, energy dwell=.03545709809. Same carrier omega=12.57631784018795: n=1 p=10.8828007798 phase 2.64878121 and D=2.61638678; n=2 p=.01 phase 486.835389 and D=.00139538348. Linear control same carrier: phase 6.83003846 vs 506.6402833. Random retuned mixture (seed 961206) exp p=.001 phase ~5165.65 vs D~.000139004; p=.01 phase ~516.565 vs D~.00139004. Not a statistical claim about prime modes. No full modular billiard wave simulation, CI run, independent audit, or lab experiment.

Replay exact executed final source (save as ps96.py and run OPENBLAS_NUM_THREADS=1 python ps96.py):

~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.special import airy
import mpmath as mp
mp.mp.dps=35

def exact(a,p,kind,r=0.):
 k=np.hypot(a,p)
 if kind=='exp':
  z=mp.mpf(a)*mp.exp(r);v=1j*mp.mpf(k)
  f=mp.besselk(v,z);g=-z*(mp.besselk(v-1,z)+mp.besselk(v+1,z))/2
  return float(mp.re(g/f))
 # V=a^2(1+2r), matches cusp at boundary in value and slope
 b=2*a*a;z=(b*r-p*p)/b**(2/3);f,g,_,_=airy(z)
 return b**(1/3)*g/f

def obs(a,p,kind,rtol=1e-9):
 w=np.sqrt(.25+a*a+p*p);k=np.hypot(a,p)
 m=exact(a,p,kind)
 R=(1j*p-m)/(1j*p+m)
 # differentiate phase in p (well conditioned at threshold), convert to omega
 d=1e-5*min(1.,p)
 def refl(q):
  z=exact(a,q,kind);return (1j*q-z)/(1j*q+z)
 phase=np.angle(refl(p+d)/refl(p-d))/(2*d)*w/p
 # independent backward ODE and integral (normalization at boundary)
 turn=np.log(k/a) if kind=='exp' else p*p/(2*a*a)
 end=turn+(1.1 if kind=='exp' else max(.75,12/(2*a*a)**(1/3)))
 b=exact(a,p,kind,end)
 def rhs(r,y):
  V=a*a*np.exp(2*r) if kind=='exp' else a*a*(1+2*r)
  return [y[1],(V-k*k)*y[0]]
 sol=solve_ivp(rhs,[end,0],[1.,b],rtol=rtol,atol=rtol*.01,dense_output=True)
 assert sol.success
 f,g=sol.y[:,-1];m2=g/f
 grid=np.linspace(0,end,5001);v=sol.sol(grid)[0]/f
 I=simpson(v*v,x=grid)
 dwell=4*w*p*I/(m*m+p*p);boundary=-2*w*m/(p*(m*m+p*p))
 ray=2*w/k*np.arccosh(k/a) if kind=='exp' else 2*w*p/(a*a)
 dv=sol.sol(grid)[1]/f
 V=.25+a*a*(np.exp(2*grid) if kind=='exp' else (1+2*grid))
 amp2=4*p*p/(m*m+p*p)
 energy=amp2*simpson((w*w+V)*v*v+dv*dv,x=grid)/(2*w*p)
 ep=dwell+boundary*p*p/(w*w)
 assert abs(energy-ep)/max(1,abs(ep))<1e-6,(a,p,kind,energy,ep)
 return np.array([phase,dwell,boundary,ray,m,abs(R)-1,abs(m-m2)/max(1,abs(m)),abs(phase-dwell-boundary)/max(1,abs(phase)),energy,abs(energy-ep)/max(1,abs(ep))])

rows=[]
for kind in ['exp','linear']:
 for n in [1,2,4]:
  a=2*np.pi*n
  for p in [.001,.01,.1,.5*a,2*a]:
   v=obs(a,p,kind);rows.append((kind,n,p,v));print(kind,n,p,*['%.10g'%x for x in v],flush=True)
   assert abs(v[5])<1e-12 and v[6]<1e-6 and v[7]<1e-5,(kind,n,p,v)
  lo=rows[-5][3];hi=rows[-4][3];m0=exact(a,0,kind);w0=np.sqrt(.25+a*a)
  assert abs(.001*lo[0]/(-2*w0/m0)-1)<1e-5
  assert abs(lo[1]/hi[1]*10-1)<1e-3
  assert lo[0]>100*lo[1] and lo[0]>100*lo[8]
  assert abs(lo[8]/hi[8]*10-1)<1e-3
# seeded random channel mixture: distinct channel cutoffs, no arithmetic amplitudes.
rng=np.random.default_rng(961206);weights=rng.dirichlet(np.ones(3))
for kind in ['exp','linear']:
 for p in [.001,.01]:
  z=np.array([v for c,n,q,v in rows if c==kind and q==p]); print('mixture independent retuning',kind,p,weights@z[:,:4])
# same physical carrier frequency control: only channels 1,2 open just above n=2 threshold
for kind in ['exp','linear']:
 a=4*np.pi;w=np.sqrt(.25+a*a+.01**2);p1=np.sqrt(w*w-.25-(2*np.pi)**2);v1=obs(2*np.pi,p1,kind);v2=obs(a,.01,kind)
 print('same carrier',kind,w,p1, v1[:4],v2[:4]);assert v2[0]>10*v1[0]
# refinement of independent ODE at near edge and above
for kind in ['exp','linear']:
 for p in [.01,4*np.pi]:
  v=obs(2*np.pi,p,kind,1e-11);base=next(x for c,n,q,x in rows if c==kind and n==1 and abs(q-p)<1e-12);print('refinement',kind,p,abs(v[1]-base[1]));assert abs(v[1]-base[1])<1e-6
print('max flux error, m error, delay decomposition error',np.max(np.abs([v[[5,6,7,9]] for _,_,_,v in rows]),axis=0));print('all assertions passed')
~~~

Manager audit: verify Wronskian signs, reference-plane phase derivative, canonical stored energy correction, distinction from geometric metric energy and ray clock. Check possible duplication with Dec 5 reflection threshold result before promotion. RESUME HERE: global modular cusp-core gluing (nonseparable mode conversion); choose an explicitly specified finite core and calibrated zero-mode input, then compare its open-channel reflection with independent localized energy and late-time flux, and a nonarithmetic core control. No further repeats of single-channel threshold scaling; full modular geometry remains an implementation blocker, not a result. No notification threshold met.
