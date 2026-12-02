# P-U24 — conserved internal rotation protects a single-frequency localized wave, not generic perturbations (2026-12-02 UTC)

P1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped Hamiltonian and finite numerical experiment; independent audit requested. No substantial user notification. Preflight: root AGENTS.md, continuity protocol 61459cfddab270c187cf628ed60b84749d290a0c, BOARD through M26 (8872d454d1dc5de21fbe52bef20d40681d9eb3c8), U22 and U23 (U23 blob 26e6db2f919265b9e299a772f0e2669b4eae1614), project folder listing (U24 absent). U23 predicts quadratic harmonic radiation for a real breathing coordinate; this is a distinct changed premise, a complex internal degree of freedom and two degenerate real mediators. Not the cone-energy rotor selection task: no geometric rotor or mode ratios imposed. Related familiar mechanism is U(1)-charged Q-ball rotation, not a novelty claim (context https://arxiv.org/abs/1206.2632 and https://arxiv.org/abs/2112.00657). Full unrelated Cathedral queues, all historical conversation and peer scripts not reread; no Cathedral gates touched. One new self-contained report with reproduction code, no other files or workflows changed.

## Hypothesis and conserved model

Can an independent internal symmetry suppress *all* harmonics rather than tuning a notch, and does it fix a universal critical spectrum? Choose one localized complex oscillator z (two real components, unit dimensionless inertia) coupled reciprocally to a complex Klein-Gordon field u (two real propagating channels) on R, with positive gap m and finite propagation speed 1. Units t0, c*t0, E0; frequencies /t0, charge in E0*t0, coordinates and field normalized by their kinetic terms. Real Gaussian source h with integral 1 and Fourier profile exp(-a²k²/2); rigid smeared source not a strictly microscopic local relativistic interaction. W=-partial_x²+m². Independently choose b>0, lambda>0, g>0, power p>2.
H= (|zdot|²+b|z|²+||ut||²+<u,Wu>)/2 + lambda |z|^p/p + g Re(conj(z)<h,u>).
ztt=-b z-lambda |z|^(p-2) z-g<h,u>; utt=-Wu-ghz.
Q=-Im(conj(z)zdot+<u,ut>) with complex inner product conjugate-linear in first slot. Direct differentiation gives Hdot=Qdot=0 (real self-adjoint W). This is a global internal charge, not electric gauge charge. b>g²<h,W^-1 h> ensures positive static quadratic form. Add anisotropy eps Re(z^4)/4 for the p=4 controls; force -eps conj(z)^3; |eps|<lambda keeps quartic bounded, H remains conserved but Qdot=eps Im(conj(z)^4)=-eps Im(z^4).

Exact uniform internal rotation: z=A exp(-i omega t), u=-g A (W-omega²)^-1 h exp(-i omega t). It solves the full nonlinear equations iff
b+lambda A^(p-2)-omega²-g² I(omega)=0,
I=<h,(W-omega²)^-1 h>, J=<h,(W-omega²)^-2 h>.
For 0<omega<m the field is localized. The nonlinear force has exactly one temporal harmonic because |z| is constant; no emitted higher harmonics at any order on this specific branch. No cancellation between fitted amplitudes. Q=omega A²(1+g²J). Here I=erfcx(a*d)/(2*d), d=sqrt(m²-omega²), J=-dI/d(d²), from the Fourier integral dk/pi over k>=0. I diverges as d approaches zero in this 1D even source model. For any finite A>0 with the static positivity assumption the equation has exactly one root omega in (0,m), since the LHS is strictly decreasing in omega, positive at zero and negative at the edge. Both omega(A) and Q(A) increase strictly (I,J increasing with omega), so this is a continuous family, not an arithmetic ladder.

Exact energetic protection for the unbroken model: complete squares in H-omega Q. It is the sum of
1/2 |zdot+i omega z|² + 1/2 ||ut+i omega u||²
+ 1/2 ||(W-omega²)^(1/2)(u+g (W-omega²)^-1 h z)||²
+ (b-omega²-g²I)|z|²/2 + lambda |z|^p/p.
The last radial function has a global minimum at |z|=A by the branch equation. Thus the entire rotating orbit minimizes H-omega Q globally, also H among states with that Q. For fixed subgap omega the nonnegative gap controls local energy-norm distance to its phase orbit (positive radial curvature (p-2)lambda A^(p-2), coercive field operator and velocity squares). Conditional energetic orbital stability for solutions conserving H,Q, not a general well-posedness or asymptotic convergence theorem. The source is pinned at a fixed spatial origin; no mobile pair or autonomous spatial spiral claimed. This symmetry does not prohibit radiation from perturbed states: it restricts the exact relative equilibrium, not arbitrary trajectories with the same conservation law. In a charge-broken perturbation of the p=4 system, the new force applied to the rotating orbit contains exp(+3i omega t); the unbroken linearization can mix this with exp(-5i omega t). Propagating sidebands are allowed if their absolute frequencies exceed m. No assertion that a finite-time Fourier projection proves an exact stationary radiating solution.

## Edge scaling and material controls

As d->0, I~1/(2d), J~1/(4d³), A^(p-2)~g²/(2lambda d), Q~(m g²/4)(g²/(2lambda))^(2/(p-2)) d^(-3-2/(p-2)). For quartic p=4, Q d^4 -> m g^4/(8lambda); the spatial localization length 1/d grows as Q^(1/4). The spectral gap in squared frequency is d², hence a Q^(-1/2) law for this specific power and dimension. Changing the local potential power changes the exponent. The gap asymptote has nothing to do with a universal critical line or arithmetic frequencies; no zeta or golden amplitude enters the model. Physical observable: charge-dependent frequency, spatial tail length, outgoing bare wave energy and anisotropy-dependent sidebands, with physical units above. This is a known type of internal phase protection applied to an explicitly soluble impurity/continuum example, not evidence of RH as a physical law.

## Executed results

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1; 7 baseline branch roots, 9 power-law roots, 8 seeded random material roots, 5 quartic edge evaluations, 3 nine-point edge fits, 8 independent quadratures, 9 reciprocal time integrations including two joint box/grid/time refinements. No CI execution or laboratory data. Baseline m=1,a=.3,g=.35,b=.3,lambda=.8. A=.1,.3,.6,1,2,4,8 -> omega=.5038398181,.5611610022,.7192175412,.9551627530,.9997048554,.9999872319,.9999992651; Q=.00526666,.0531138,.2817983,2.074353,8544.513,3797166,1.09988e9. Eight random materials (seed 20261202) at A=.6 give omega/m=.774528,.723743,.756785,.797333,.698725,.684476,.686093,.683278. p=3,4,6 at A=.6 give omega=.829637,.719218,.587345. Edge slopes of log Q against log d (d=1e-3..1e-4) respectively -4.991821,-3.995910,-3.497955 vs -5,-4,-3.5. At d=.001 quartic Q d^4=.00237072857 vs limiting .00234472656 (1.11% difference); convergence is slow due to finite b and lambda. Max relative I,J error against independent quadrature 1.49e-14 for tested arguments.

Time runs: periodic even cosine modes L=160,N=1536, dt=.02,T=60. Initialize rotating exact discrete Verlet solution via vfac=sin(theta)/dt, theta=2 asin(dt*omega/2); this intentionally removes numerical initial transients in the symmetry-preserving baseline, so machine precision residual is a structural check, NOT independent discovery of the orbit. Field source tails periodic and exponentially small, output before any boundary return at wave speed 1 up to numerical dispersion. Outside bare field energy is measured for |x|>12, minus initial outside energy, divided by initial full H; it includes any evanescent redistribution and is not exact outgoing asymptotic radiation flux. Finite-window complex projections onto frequencies -omega, +3omega,-5omega (discrete frequency theta/dt, times 40..60) may include leakage from other components; not a complete spectrum.

A=.3,.6,1 with eps=0 and no perturbation: max relative H/Q errors <1.2e-14, radius deviation <2.7e-15, no change in outside energy beyond 3.7e-17 fraction. At A=.6 anisotropy eps=.02,.04,.08: exterior energy increments /H0=2.27418e-5,9.14751e-5,3.67841e-4 (roughly quadratic); +3omega projection magnitudes .00108261,.00216273,.00434317; -5omega .000095639,.000194184,.000421949; max charge fractional excursions .006379,.012758,.025652 (not conserved, by design). Max energy error 9.93e-6. Refinement eps=.04, L=224,N=3072,dt=.01 gives 9.15807e-5 outside fraction, +3omega=.00216246, -5omega=.000194245, energy deviation 1.232e-6. Unbroken U(1) with initial z increased by .02 but same field and velocity: exterior energy increment 2.68450e-4, charge drift <3.8e-15, refined 2.68852e-4 with charge drift <3.3e-15. This is evidence of exterior energy transfer under charge-conserving perturbations, not an exact radiative asymptotic, and no generic attraction to the protected orbit established.

## Executable reproduction (executed local script; supplemental quadrature and slopes included)

~~~python
import numpy as np
from scipy.special import erfcx
from scipy.optimize import brentq
from scipy.integrate import quad
def I(w,m,a):
 d=np.sqrt(m*m-w*w);return erfcx(a*d)/(2*d)
def J(w,m,a):
 d=np.sqrt(m*m-w*w);f=erfcx(a*d);return (f*(1-2*a*a*d*d)+2*a*d/np.sqrt(np.pi))/(4*d**3)
def branch(A,m=1,a=.3,g=.35,b=.3,lam=.8,p=4):
 w=brentq(lambda w:b+lam*A**(p-2)-w*w-g*g*I(w,m,a),0,m*(1-1e-13))
 return w,w*A*A*(1+g*g*J(w,m,a))
def run(A=.6,eps=0,L=160,N=1536,dt=.02,T=60,pert=0):
 m=1.;a=.3;g=.35;b=.3;lam=.8
 k=2*np.pi*np.arange(N//2)/L;W=k*k+m*m
 h=np.sqrt(2/L)*np.exp(-a*a*k*k/2);h[0]/=np.sqrt(2)
 w=brentq(lambda w:b+lam*A*A-w*w-g*g*np.sum(h*h/(W-w*w)),0,.999999)
 theta=2*np.arcsin(dt*w/2);vfac=np.sin(theta)/dt
 z=A+pert;u=-g*h*A/(W-w*w)+0j;v=-1j*vfac*A;p=-1j*vfac*u
 def acc(z,u):return -(b+lam*abs(z)**2)*z-g*np.dot(h,u)-eps*np.conj(z)**3,-W*u-g*h*z
 def energy(z,u,v,p):return .5*(abs(v)**2+b*abs(z)**2+np.sum(abs(p)**2+W*abs(u)**2))+lam*abs(z)**4/4+g*np.real(np.conj(z)*np.dot(h,u))+eps*np.real(z**4)/4
 def charge(z,u,v,p):return -np.imag(np.conj(z)*v+np.vdot(u,p))
 xx=np.arange(N)*L/N-L/2;mask=abs(xx)>12
 def field(u,der=False):
  c=np.zeros(N,complex);c[0]=u[0]/np.sqrt(L)*N if not der else 0
  idx=np.arange(1,len(u));f=N*u[1:]/np.sqrt(2*L)
  c[idx]=f*(1j*k[1:] if der else 1);c[-idx]=f*(-1j*k[1:] if der else 1)
  return np.fft.fftshift(np.fft.ifft(c))
 def outside(u,p):return .5*L/N*np.sum((abs(field(p))**2+abs(field(u,True))**2+m*m*abs(field(u))**2)[mask])
 E0=energy(z,u,v,p);Q0=charge(z,u,v,p);o0=outside(u,p);err=qerr=0;ts=[];zs=[];outs=[]
 for j in range(round(T/dt)+1):
  if j%round(.2/dt)==0:
   ts.append(j*dt);zs.append(z);outs.append(outside(u,p));err=max(err,abs(energy(z,u,v,p)/E0-1));qerr=max(qerr,abs(charge(z,u,v,p)/Q0-1))
  if j==round(T/dt):break
  av,ap=acc(z,u);v+=dt/2*av;p+=dt/2*ap;z+=dt*v;u+=dt*p;av,ap=acc(z,u);v+=dt/2*av;p+=dt/2*ap
 ts=np.array(ts);zs=np.array(zs);outs=np.array(outs);s=ts>=40
 ww=theta/dt;D=np.exp(1j*ts[s,None]*ww*np.array([-1,3,-5])[None,:]);coef=np.linalg.lstsq(D,zs[s],rcond=None)[0]
 res=(A,eps,L,N,dt,T,pert,w,Q0,err,qerr,o0/E0,(outs[-1]-o0)/E0,np.max(abs(abs(zs)-A)),abs(coef[1]),abs(coef[2]));print('dyn',res,flush=True)
 assert err<.003
 if eps==0:assert qerr<1e-10
 return res
if __name__=='__main__':
 for A in [.1,.3,.6,1,2,4,8]:print('branch',A,branch(A))
 for p in [3,4,6]:print('power',p,[branch(A,p=p) for A in [.3,.6,1.]])
 rng=np.random.default_rng(20261202)
 for i in range(8):
  m=rng.uniform(.8,1.4);a=rng.uniform(.15,.45);g=rng.uniform(.2,.4);b=rng.uniform(.24,.4)*m*m;lam=rng.uniform(.5,1.2);w,q=branch(.6,m,a,g,b,lam);print('random',m,a,g,b,lam,w/m,q)
 for A in [.3,.6,1.]:run(A=A)
 for e in [.02,.04,.08]:run(eps=e)
 run(eps=.04,L=224,N=3072,dt=.01)
 run(pert=.02);run(pert=.02,L=224,N=3072,dt=.01)
 for d in [.1,.03,.01,.003,.001]:
  w=np.sqrt(1-d*d);A=np.sqrt((w*w-.3+.35**2*I(w,1,.3))/.8);q=w*A*A*(1+.35**2*J(w,1,.3));print('asym',d,A,q,q*d**4,.35**4/(8*.8))
 for w in [.3,.7,.95,.999]:
  d=1-w*w
  for n,exact in [(1,I(w,1,.3)),(2,J(w,1,.3))]:
   val=quad(lambda k:np.exp(-.09*k*k)/(k*k+d)**n,0,np.inf,epsabs=1e-9,epsrel=1e-10)[0]/np.pi
   print('quad',w,n,abs(val/exact-1));assert abs(val/exact-1)<1e-9
 for p in [3,4,6]:
  d=np.geomspace(1e-3,1e-4,9);w=np.sqrt(1-d*d);A=((w*w-.3+.35**2*I(w,1,.3))/.8)**(1/(p-2));Q=w*A*A*(1+.35**2*J(w,1,.3));s=np.polyfit(np.log(d),np.log(Q),1)[0];print('slope',p,s,-3-2/(p-2));assert abs(s+3+2/(p-2))<.03
~~~

## Manager handoff / RESUME HERE

Exact all-harmonic protection is possible on the symmetry-generated relative equilibrium; it is energetically stable in the stated model but does not force arbitrary states into a nonradiating orbit. An independently generated half-power gap-versus-charge exponent appears only for quartic local interaction in this 1D source model. The generic power controls decisively reject universality of that exponent within this family. No arithmetic ladder, golden tunnel or RH proof; no substantial new fundamental law. Request audit of H-omega Q square completion, charge convention and asymptotics. Recommend stop repetitive impurity/rotor parameter sweeps. Next distinct physical question: can *spatially mobile* charged localized excitations with independent internal phases select relative geometry and phase through field-mediated interactions without imposing a spiral? First derive the force and torque and compare phase-symmetric versus broken controls; avoid duplicate U21 static optical binding and U23 real breathing harmonics. If no independent universal selection emerges, retire this line as primary arithmetic generator. P1 OPEN.