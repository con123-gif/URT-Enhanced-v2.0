# PA43 — 2026-12-03 — same relaxed logarithmic constitutive response, opposite dynamical stability

Internal manager handoff. Preflight: root AGENTS, current BOARD 2ab28b6e (M43), PA42, CERTIFICATION C49, OBLIGATIONS P-I42 (manager source 8adfc57f), MANUSCRIPT, state, log and protocol/continuity retrieved. Topic search in board, obligations, manuscript and state/log for elastic mediator, susceptibility, negative energy and Krein instability. M35–39 independently addressed in PA35–39; M42 in C49 and PA42 (same massive-edge exponent, distinct PA42 matched crossover; do not count twice); M43 reserved for exact certification. Manager already accepted I42's static identities. This is a new dynamical audit of that actual model, not a static log-fit scan or GP counterflow duplication. Earlier full transcripts and auxiliary archives not exhaustively recovered; no priority claim. Standard mechanism: Hamiltonian-Hopf / mixed energy signature, see https://scholarpedia.org/article/Stability_of_Hamiltonian_equilibria (checked overview). The new scoped result is the exact instability band for I42's selected bath, not a new type of bifurcation.

## Independent derivation

I42 finite Hamiltonian is H=J(z1* z2+z2* z1)+sum_ja[p²/(2mu)+(a+r_j)q²/2-g_a q]-F_ref sum_j|z_j|², r_j=2|z_j|², norm=1. Here z1* means complex conjugate. J>0, a>0, positive masses. Time tau=Omega t_phys, energy S0 Omega, physical growth/frequency = dimensionless rate times Omega. Use the exact same variable u=q(a+1)/g, c_a=g_a²/(a+1)², mu_a=(a+1)/w_a² (g nonzero); F_j=sum c_a(u_ja²-1). Full equations i z_j'=J z_other+F_j z_j, u_j''=w_a²[1-(a+r_j)u_j/(a+1)]. Exact independent checks: completing square in static mechanical energy and subtracting F_ref sum|z|² yields I42's H_rel up to constant; differentiation gives F'(r)=-2 integral a/(a+r)^3 da for linear density, full derivative -1/r and cutoff bound L²/m³+2/U. ACCEPT those scoped static results. No infinite energy or hardware claim.

Let d=(r1-r2)/2, theta=arg z2-arg z1, near equal in-phase background z1=z2=exp(-iJ tau)/sqrt(2), u_ja=1. This is a relative equilibrium (not a fixed complex phase). Local phase chart, |d|<1. Exactly:
 d'=2J sqrt(1-d²) sin(theta)
 theta'=-2J d cos(theta)/sqrt(1-d²)+F1-F2.
Set x_a=(u_1a-u_2a)/2. Linearization gives d'=2J theta, theta'=-2J d+4 sum c_a x_a, x_a''=-w_a² x_a-w_a² d/(a+1). Symmetric mediator perturbations decouple at first order. Thus for general independent masses, away from poles and with e^(-i omega tau) convention,
 (F1-F2)/d=-4 sum_a c_a w_a²/[(a+1)(w_a²-omega²)].
At omega=0 the derivative is -4S where S=sum c_a/(a+1)>0. Static equilibrium q_eq and its entire F(r) curve are independent of masses. Dynamic response is not; independently changing inertia alters susceptibility poles without modifying static law. The formula describes a harmonic particular response, not a dissipative steady state or the complete initial-value solution; free bath oscillations and resonant poles matter.

Use I42 common clock w_a=w>0, S fixed by static calibration F'(1)=-2S. Set b=sum c_a x_a. Then d''=-4J²d+8J b, b''=-w² b-w² S d. Orthogonal dark coordinates (subtracting the vector proportional to (a+1)^(-1) b) are free oscillators of frequency w; they do not change this visible block. Write y=omega². Exact characteristic equation:
 (4J²-y)(w²-y)+8J w² S=0.
Its discriminant is (w²-4J²)²-32 J S w². Product and sum of roots are positive. Consequently, strictly negative discriminant gives a complex conjugate y pair and a quartet of temporal eigenvalues, including exponential growth. Strictly positive discriminant gives two distinct positive y and bounded linear visible motion. At equality the visible block has a repeated eigenvalue and nonzero coupling, hence defective; no boundedness claim. The instability interval is exactly
 w_- < w < w_+,   w_± = (sqrt(32 J S+16 J²) ± sqrt(32 J S))/2.
In contrast, static substitution b=-S d gives frequency sqrt(4J²+8JS) real for all positive J,S. The full finite positive-mass system can be unstable even though the statically eliminated model is stable. This is a Hamiltonian, not dissipative, instability: relative quadratic energy about the in-phase excited state is indefinite. Explicit quadratic form includes -J(d²+theta²)/2 plus sum_a c_a[(a+1)(x_a²+x_a'^2/w²)+2d x_a] in the antisymmetric sector. The full Hamiltonian is bounded below at fixed norm and finite bath parameters; local instability does not imply unlimited nonlinear growth. No claim of exponential growth forever.

At J=.7, S=.5 (I42 static slope calibration), w interval (.5084223698589918,3.855062475995294), relaxed frequency 2.181742422927143. Increasing masses from fast-bath w=12 to resonant w=1.4 changes the growing linear exponent from zero to .739743 with no change to static response or total action/energy conservation. Frequencies scale with Omega. This is not a half-power or prime-log spectrum; controls with matching S have exactly the same visible linear block even when their finite static response differs away from r=1.

## Executed certificate

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 24 full nonlinear integrations (four stiffness-weight distributions, six independent w clocks), 24 exact-root vs independently diagonalized visible matrix comparisons, 321 sample times per trajectory through tau=8. Fixed near-equilibrium perturbation d=1e-7, theta=.37e-7, statically prepared mediator coordinates, zero velocities. Weights chosen as log-grid quadrature proxies, normalized to the common measured slope, not fitted to zeta. Random weights seeded, same bath a values; only within each distribution does changing masses leave the entire static response exactly identical. All assertions passed on first execution. Maximum relative time-series error versus matrix exponential 1.37975356e-7 (not a rigorous convergence enclosure); max absolute shifted energy drift 2.87248003e-12, norm drift 4.10360634e-12. Predicted growth rates for w=.2,.6,1.4,3,6,12 respectively 0,.272989,.739743,.729804,0,0. Peak measured |d|/d_initial respectively 3.8234,22.0944,208.1478,160.9605,1.0688,1.03 to reported precision for every control. Stable low-frequency control can still have finite transient amplification; no classification by amplitude alone. No marginal endpoints sampled numerically; analytically strict conditions stated. Full nonlinear runs compared finite-window perturbations to linear predictions, not measured asymptotic Lyapunov exponents. No CI or laboratory validation.

Executed reproduction:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
rng=np.random.default_rng(431203)
J=.7; N=32; a=np.geomspace(.03,30,N); S=.5
weights={'linear_density':a*a,'power_low':a**1.5,'power_high':a**2.5,'random':a*a*np.exp(rng.uniform(-2,2,N))}
rows=[]; tests=[]
for name,g2 in weights.items():
 c=g2/(a+1)**2;c*=S/np.sum(c/(a+1))
 for w in [.2,.6,1.4,3.,6.,12.]:
  A=np.array([[0,2*J,0,0],[-2*J,0,4,0],[0,0,0,1],[-w*w*S,0,-w*w,0]])
  eig=np.linalg.eigvals(A);pred=np.sqrt(-(np.array([4*J*J+w*w+np.emath.sqrt((4*J*J-w*w)**2-32*J*w*w*S),4*J*J+w*w-np.emath.sqrt((4*J*J-w*w)**2-32*J*w*w*S)])/2)+0j)
  expected=max(abs(pred.real));actual=max(eig.real);assert abs(actual-expected)<1e-10
  d0=1e-7;th0=0.37e-7;z0=np.sqrt((1+np.array([d0,-d0]))/2)*np.exp(1j*np.array([0.,th0]));u0=(a+1)/(a+2*abs(z0[:,None])**2);v0=np.zeros_like(u0)
  y0=np.r_[z0,u0.ravel(),v0.ravel()];ts=np.linspace(0,8,321)
  def rhs(t,y):
   z=y[:2];u=y[2:2+2*N].real.reshape(2,N);v=y[2+2*N:].real.reshape(2,N);r=2*abs(z)**2;f=np.sum(c*(u*u-1),axis=1)
   return np.r_[-1j*(J*z[::-1]+f*z),v.ravel(),(w*w*(1-(a+r[:,None])*u/(a+1))).ravel()]
  sol=solve_ivp(rhs,(0,8),y0,t_eval=ts,rtol=3e-12,atol=2e-14,method='DOP853');assert sol.success
  z=sol.y[:2].T;u=sol.y[2:2+2*N].T.real.reshape(-1,2,N);v=sol.y[2+2*N:].T.real.reshape(-1,2,N);r=2*abs(z)**2;rr=r[:,:,None];ue=(a+1)/(a+rr)
  E=2*J*np.real(z[:,0].conj()*z[:,1])+np.sum(c/2*((a+rr)*(u-ue)**2+(a+1)*v*v/w**2-(rr-1)**2/(a+rr)),axis=(1,2));ed=max(abs(E-E[0]));nd=max(abs(np.sum(abs(z)**2,axis=1)-1))
  obs=np.array([(r[:,0]-r[:,1])/2,np.angle(z[:,1]*z[:,0].conj()),(u[:,0]-u[:,1])@c/2,(v[:,0]-v[:,1])@c/2]).T
  lin=np.array([expm(A*t)@obs[0] for t in ts]);err=np.linalg.norm(obs-lin)/np.linalg.norm(lin);assert err<.0005,(name,w,err);assert ed<1e-9 and nd<1e-9
  rows.append((name,w,expected,err,ed,nd,max(abs(obs[:,0]))/d0))
  assert np.isclose(np.sum(c/(a+1)),S)
 print(name,[(w,round(g,6),round(amp,4)) for n,w,g,e,ed,nd,amp in rows if n==name])
print('runs',len(rows),'max errors (linear relative, energy abs, action abs)',np.max(np.array([r[3:6] for r in rows]),axis=0))
lo=(np.sqrt(32*J*S+16*J*J)-np.sqrt(32*J*S))/2;hi=lo+np.sqrt(32*J*S);print('band',lo,hi,'static frequency',np.sqrt(4*J*J+8*J*S))
~~~

Physical discriminator: independently calibrate J from the uncoupled dimer, S from local static phase slope, w from mediator inertia and stiffness at r=1. Prepare equal in-phase amplitudes, release with tiny density/phase offset. Vary inertias only before release, compare phase-resolved oscillation/growth rates across predicted interval boundaries, and account for both mechanical and wave energies. An out-of-phase preparation is not interchangeable with this excited relative equilibrium. The common w assumption is deliberately engineered, so frequency spread, damping, full wave propagation, actual reciprocal hardware, nonlinear saturation and laboratory uncertainty remain open. The general nonuniform-mass harmonic response above is valid but no general instability band for it is asserted.

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for I42 static checks and finite common-clock linear theorem, independently executed finite nonlinear corroboration. Scope: exact counterexample to sufficiency of relaxed logarithmic constitutive response for dynamical stability in this model, ordinary Hamiltonian-Hopf physics; does not generate arithmetic and is not a decisive general falsification of RH as physics. No user notification warranted. P1/G1 OPEN. RESUME HERE: audit newly assigned nonuniform interacting fields only if not duplicate; no additional static log fits, and do not interpret a common-frequency bath as self-selected. One new owned file; old evidence, board, gates, workflows and schedules unchanged.
