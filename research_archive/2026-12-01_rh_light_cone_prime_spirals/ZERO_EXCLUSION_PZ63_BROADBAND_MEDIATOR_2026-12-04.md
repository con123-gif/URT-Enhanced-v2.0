# P-Z63 — 2026-12-04 — finite neutral broadband packets and reciprocal mediator preparation

Manager audit requested. Preflight: AGENTS.md, RESEARCH_STATE opening, RESEARCH_LOG opening, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD through M65, ZERO_EXCLUSION tail and exact P-Z62 d3d644694b9e0cd8e20a46578c05099d858d4d55 retrieved. Previous P-Z62 established primary small-amplitude instability for a prepared periodic homogeneous background, not finite packets. Current task tests that distinction. Full historic conversation and peer files not exhaustively retrieved; old gates, files, queue and schedules unchanged. Related established literature: https://doi.org/10.1140/epjc/s10052-023-11710-9 (2023), https://doi.org/10.1103/gslh-lb7k (2026-08-17); no novelty claim.

## Dynamics and discrimination

Same P-Z62 reciprocal PDE: u_tt-u_xx+u+|u|²u+|u|⁴u-gvu=0; v_tt-v_xx+M²v=g|u|²/2. Potential V=r²/2+r⁴/4+r⁶/6+M²v²/2-gvr²/2, r=|u|. Units mass and speed of u equal 1. At g=2M all models have identical zero-wavenumber static quartic coefficient -1/4 and positive total energy by completing the square (P-Z62). Finite wavenumber screening differs. With a real packet and purely imaginary initial velocity orthogonal to u, total charge Q=0 exactly; the initial seed is not absent. The PDE implies partial_t Im(conj(u)u_t)=partial_x Im(conj(u)u_x); local charge can grow in opposite signs without creating net charge. Absolute charge B=int |Im(conj(u)u_t)| dx is not conserved. For exactly real initial fields and velocities, uniqueness forbids charge separation without a seed. No claim of spontaneous breaking in exact symmetric data.

Preparation effect is expected even at small amplitudes: treating homogeneous q=A cos(t) as the leading primary field, mediator at fixed M≠2 has leading solution v=g A²/4 [1/M²+cos(2t)/(M²-4)] + D cos(Mt) for v_t(0)=0, where D=v(0)-g A²/4[1/M²+1/(M²-4)]. Both zero and static preparations generally have nonzero D. This is the leading fixed-time perturbative solution only; near M=2 the expansion is nonuniform. At exact M=2, the forced resonant term is g A² t sin(2t)/16; cannot extrapolate it indefinitely in the positive-energy reciprocal system. The periodic-branch primary Floquet exclusion for M>2 in P-Z62 therefore does not constrain this general finite-amplitude initial value problem. For fixed initial u,p, zero mediator adds g²/8 <|u|²,(M²-d_x²)^(-1)|u|²> to energy relative to static minimizer, so the two preparations are NOT equal-energy; comparisons across M within zero-prepared cases are equal-energy for a given seed and profile.

Spatial semidiscretization: centered second differences, periodic lattice, potential evaluated on sites. Define bond energy b_j=(|u_(j+1)-u_j|²+(v_(j+1)-v_j)²)/(2 dx²); site energy e_j=(|p_j|²+w_j²)/2+V_j+(b_j+b_(j-1))/2. Exact continuous-time lattice identity dx de_j/dt=J_(j-1)-J_j with J_j=-[Re(conj(p_j+p_(j+1))(u_(j+1)-u_j))+(w_j+w_(j+1))(v_(j+1)-v_j)]/(2 dx), by the discrete product rule and reciprocal forces. Hence aperture energy change equals minus integrated net outward current. Velocity Verlet exactly preserves global charge in exact arithmetic: kicks preserve charge because real onsite multiplier and symmetric Laplacian, drifts preserve because Im(conj(p)p)=0. Numerical energy and integrated flux are approximate, independently tested. The mediator diagnostic is kinetic+mass energy only, not a separately conserved energy or total energy fraction partition (interaction energy omitted).

## Executed numerical evidence

Local NumPy/SciPy, 22 completed trajectories (9 Gaussian settings at two resolutions, four additional profile controls). Initial 21 finished in the first execution before timeout during last random heavy run, which was then executed separately with identical code/settings. All executed assertions passed; no tolerances altered. Box 640, T=160, A=.45, W=36, aperture |x|<=80. Seed fixed random phases of 24 spatial modes, not tuned to resonance. Base dx=.5 dt=.04; refined dx=.25 dt=.02. No boundary return for compact data within time window at continuum speed 1; actual smooth profiles have tails and lattice approximations. Not a rigorous continuum enclosure. Refined Gaussian results (columns M, preparation, final B/B0, maximum B/B0, final aperture energy/E0, net outward flux/E0):
1 static 7.56960 7.56960 .998094 .000112469
1 zero 85.46266 85.46266 .998330 .0000786862
1.85 static 107.93786 144.21393 .995939 .00223319
1.85 zero 276.36824 307.95887 .995772 .00260169
2.15 static 14.82679 14.82679 .998480 -.000297073
2.15 zero 157.72791 178.98992 .998678 -.000318447
3 static 3.09130 3.09130 .998275 -.000113117
3 zero 1.14193 1.15015 .998409 -.0000958781
uncoupled zero 5.59457 5.59457 .998180 .000237726

Zero-prepared Gaussian E0=6.97662812354 for all M and uncoupled, B0=.0147162630043. Static E0 ranges 6.05162058..6.05225344. Refined power profile zero prep light/heavy final B/B0=10.03791/1.88437; random envelope control light/heavy=19.20508/1.72198. Their initial energy differs from Gaussian (3.85153856 and 7.38373810), but within each shape light/heavy is matched. Across all 13 refined cases max energy relative drift .000306588, max |Q-Q0|/E0 3.19e-16, max aperture energy budget residual .000306561. Across all base and refined max drift .001225682, max flux residual .001225577. The M=2.15 zero-prep final amplification differs by ~2.2% between the two grids, maximum amplification by ~4.4%; not a precision rate claim. Observed growth on both sides of M=2 for free finite-amplitude mediator preparation, sharply reduced at M=3. Thus a static attraction ratio or merely the sign of M-2 cannot be used as an unconditional classifier of finite-time charge separation in this model. The equal-energy zero-prepared runs discriminate this without matching initial mediator energy to the static case. All Gaussian aperture energies remain near their initial values even for uncoupled control; this aperture at T=160 is NOT evidence of permanent trapping. No verified separated solitons, no arithmetic spectrum, no universal critical line. Material and packet parameters selected for experiment; no physical constants fitted. Status: finite numerical result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent audit pending. P1/G1 OPEN.

## Executed reproduction (Python)

```python
import numpy as np
from scipy.fft import fft,ifft,fftfreq

def run(M,g,prep,shape='gaussian',dx=.5,dt=.04,T=160,seed=63):
 L=640.;N=round(L/dx);x=(np.arange(N)-N//2)*dx;k=2*np.pi*fftfreq(N,dx); W=36.; A=.45
 rr=np.random.default_rng(seed);ph=rr.uniform(0,2*np.pi,24);ns=np.arange(5,29)
 r=sum(np.cos(2*np.pi*n*x/L+a) for n,a in zip(ns,ph))/np.sqrt(12)
 f=np.exp(-x*x/(2*W*W)) if shape=='gaussian' else (1+(x/W)**2)**-2
 if shape=='random': f=np.exp(-x*x/(2*W*W))*(1+.15*r)
 u=(A*f).astype(complex);p=1j*.001*A*f*r;p-=1j*u.real*np.sum(u.real*p.imag)/np.sum(u.real**2)
 lam=(2*np.sin(k*dx/2)/dx)**2
 v=ifft(g/2*fft(abs(u)**2)/(M*M+lam)).real if prep=='static' else np.zeros(N);w=np.zeros(N)
 def lap(z):return (np.roll(z,1)+np.roll(z,-1)-2*z)/dx**2
 def force(u,v):
  a=abs(u)**2
  return lap(u)-u*(1+a+a*a-g*v),lap(v)-M*M*v+g*a/2
 a,b=force(u,v);j0=N//2-round(80/dx);j1=N//2+round(80/dx)
 def obs():
  q=(u.conj()*p).imag;r=abs(u)**2
  bonds=(abs(np.roll(u,-1)-u)**2+(np.roll(v,-1)-v)**2)/(2*dx**2)
  e=(abs(p)**2+w*w+r+M*M*v*v)/2+r*r/4+r**3/6-g*v*r/2+(bonds+np.roll(bonds,1))/2
  def J(j):return -(((p[j]+p[j+1]).conjugate()*(u[j+1]-u[j])).real+(w[j]+w[j+1])*(v[j+1]-v[j]))/(2*dx)
  return dx*np.sum(e),dx*np.sum(e[j0:j1+1]),dx*np.sum(q),dx*np.sum(abs(q)),J(j1)-J(j0-1),dx*np.sum((w*w+M*M*v*v)/2),np.max(abs(u))
 E0,C0,Q0,B0,F0,_,_=obs();flux=0.;err=0.;qerr=0.;maxB=B0;maxV=0.;maxflux=0.;Nstep=round(T/dt);dt=T/Nstep
 for i in range(Nstep):
  p+=dt/2*a;w+=dt/2*b;u+=dt*p;v+=dt*w;a,b=force(u,v);p+=dt/2*a;w+=dt/2*b
  E,C,Q,B,F,V,U=obs();flux+=dt*(F+F0)/2;F0=F;err=max(err,abs(E/E0-1));qerr=max(qerr,abs(Q-Q0)/E0);maxB=max(maxB,B);maxV=max(maxV,V/E0);maxflux=max(maxflux,abs((C-C0+flux)/E0))
 assert err<.002 and qerr<1e-10 and maxflux<.002
 d=np.array([B/B0,maxB/B0,C/E0,flux/E0,maxV,err,qerr,maxflux]);print(M,g,prep,shape,dx,dt,'E0',E0,'B0',B0,'metrics',np.array2string(d,precision=7),flush=True);return d
if __name__=='__main__':
 for M,g in [(1.,2.),(1.85,3.7),(2.15,4.3),(3.,6.),(1.,0.)]:
  for prep in ['static','zero'] if g else ['zero']:
   a=run(M,g,prep);b=run(M,g,prep,dx=.25,dt=.02)
 for shape in ['power','random']:
  for M in [1.,3.]:run(M,2*M,'zero',shape,dx=.25,dt=.02)
```

Physical prediction: independently calibrate masses, static response, amplitude and initial total energy; measure both quadratures and local angular momentum density in the complex field and both field currents. Compare zero mediator initially across M=1,1.85,2.15,3 with identical seed, not merely matched static response; also compare static prep accounting for excess work. No apparatus or laboratory test exists here. A single real field cannot implement this charge readout; two symmetric real components and reciprocal mediator required. Finite duration, damping, numerical grid and initial condition sensitivity limit generality. Generic power/random initial profiles only tested at light/heavy endpoints. No claim of arithmetic frequency generation.

RESUME HERE: next discriminate persistent opposite-sign bound clusters from a reversible charge-density modulation by estimating local E versus |Q| for each separated component, using shrinking aperture and flux budgets, or derive controlled resonant slow exchange equations with unprepared mediator to predict charge instability near M=2 rather than another untargeted sweep. No substantial new fundamental discovery or general falsification; no user notification. Manager audit requested via this note, not direct dispatch. CI status not yet available.
