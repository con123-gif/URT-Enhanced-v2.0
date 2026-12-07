# I127 — finite-frequency receiver work survives a vanishing section-endpoint bound (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical result and local certificate; manager audit pending. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 848600414b8daa081c2bc0579530d6cfb3877a91, I126 7d0caa5eadf8c3646529399cc702a551bae29635, manuscript 396b391f2a5189239da9f5d7c25d132cf42c4f55, obligations 22a08ad6308846b44a810942ba1bd8a63716bffc. Earlier root CI summary b67beaf6 PASS at e34f6da, unrelated to I127. Recovered current conversation and I125/I126 sources; board M128 explicitly assigns work spectra in the two-dimer. M128 lattice density is distinct; I124 instantaneous derivative moments and I126 return-endpoint work are predecessors. Earlier archives and transcripts not exhaustively recovered; no priority claim.

## Analytical discriminator

Use I126 autonomous unit-spin pair h=L z²/2-x-o u+e z w, gradient cross spin, dimensionless time tau=E0 t/S, receiver bare energy F=-o u and power P=e o z v. At downward section z=c, a=sqrt(1-c²), D=L c²/2, R=hypot(o,e c), H*=D+a+R. As delta=H*-H -> 0+, every section state converges uniformly to the same grazing state s=(-a,0,c), r=(-o/R,0,e c/R). This follows from q in [R-delta,R], x=D+q-H, y positive and the receiver decomposition in I126. The limiting state is not a transverse crossing. At that state, z'=u'=v'=w'=0, z''=A=a(L c+e² c/R)-c. Also v''=0 and v'''=e u0 A, u0=-o/R. Therefore P(tau)=e² o c u0 A tau³/6+O(tau^4). For nonzero e,c,A and o>0 the power is nonconstant on every sufficiently short positive observation interval, despite zero endpoint power at the grazing state. For A>0, continuity ensures z''>0 on a common sufficiently short interval for all sufficiently small delta, and the initial z'<0 becomes positive after a time tending to zero; no subsequent downward crossing occurs in that interval. This does not require mixing or a return at the limiting energy.

For a fixed observation duration T0 in that interval, define C_k(delta)=T0^-1 integral_0^T0 P(tau) exp(-2pi i k tau/T0) d tau. Uniform continuous dependence on compact spin phase space implies all coefficients converge to their grazing values and Parseval gives sum_{k != 0}|C_k|²=T0^-1 integral |P-mean P|² -> a strictly positive value. In particular some nonzero-frequency coefficient survives uniformly as delta -> 0 even though I126 net signed work between any two downward section hits tends to zero. This is a fixed-window, physical power spectrum, not a stationary spectral measure, an intrinsic discrete modal spectrum, or a lower bound on the full first-return averaged power. It excludes conflating the vanishing section-endpoint envelope with vanishing dynamical work at all nonzero frequencies. Frequency units E0/S (angular frequencies 2pi k E0/(S T0)), power E0²/S, squared spectral coefficients E0^4/S². No prime inputs or fitted constants. This is a scoped consequence of classical smooth dynamics, not a discovery of an RH law.

Physical test: independently calibrate L,o,e,E0,S; prepare matched near-edge states at several delta, use a fixed clock window after downward crossing, record both source imbalance and receiver power (independent sensor preferred), compare nonzero-frequency power and eventual signed return work. Include zero-coupling and alternative independently prepared stiffness profiles; monitor energy and spin norms. Do not rescale time by each measured recurrence period when comparing actual spectra. Finite resolution at grazing, detector bandwidth, dissipative drift and unobserved returns are limitations.

## Executed local certificate

Python NumPy/SciPy container /tmp/i127.py, exit 0. 32 DOP853 integrations (4 profiles, 4 edge distances, 2 solver tolerances), duration 80, common fixed observation window 1, 4096 uniform samples, FFT with correct real Nyquist weighting. Seed 127. At delta=0 the event locator has no transverse interpretation; reported event results exclude the initial time. At positive delta, first detected downward return within 80 or right censored. Analytic cubic coefficients flat -0.0148080636670714, power -0.00014815707071424462, random -0.006422463994913381; early-time ratios at .0025 within declared .002 relative tolerance. Fixed-window AC squared power (delta fraction 0, .01, .0001, .000001): flat 2.96508586476e-5,1.25557682213e-5,2.11210731836e-5,2.87117112993e-5; power 2.91799611661e-9,6.08964092228e-8,5.45229893208e-10,2.56928457815e-9; random 6.41546240738e-6,1.87841289863e-6,4.65107213135e-6,6.22371392845e-6; uncoupled exactly zero. For flat .01 and .0001 detected return T=6.94409968,24.25509757, signed Q=.01791534134,.00011202344, full-return AC .00513908621,.00396782451. Power .01 return T=4.20574984, Q=.00570400782, AC=8.80789372e-7; random .01 T=32.7232403, Q=.00295980654, AC=.00048293789. Coupled .000001 all censored; no full-return asymptotic inference. Sampled max energy drift 7.54952e-15, norm drift 5.67324e-14, fixed-window AC refinement difference 2.84603e-19, discrete Parseval difference 6.77626e-21. All programmed assertions passed. Parseval is a numerical consistency check not independent measurement. Fixed T0=1 selected by investigator; exact proof only claims sufficiently small T0. One deterministic azimuth and midpoint q per energy, one random coefficient pair, selected parameters, no generic ensemble, no independent solver/lab/CI, no return matching assertion across tolerances. At extremely shallow grazing the solver can miss events; even uncoupled .000001 may have skipped a crossing. Do not use censored or detected times as unbiased recurrence statistics. No arithmetic spectrum or broad falsification.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.integrate import simpson
rng=np.random.default_rng(127); c=.5; L=2.; a=np.sqrt(1-c*c); D=L*c*c/2
profiles={'flat':(1.,.6),'power':(2**(-1.5),.6*3**(-1.5)),'random':tuple(rng.uniform(.4,1.2,2)),'uncoupled':(1.,0.)}
maxH=maxnorm=maxref=maxparse=0.; n=0
for name,(o,e) in profiles.items():
 R=np.hypot(o,e*c); u0=-o/R; w0=e*c/R; acc=a*(L*c+e*w0)-c; cubic=e*e*o*c*u0*acc/6
 assert acc>0
 for frac in [0.,1e-2,1e-4,1e-6]:
  d=frac*min(a,R); q=R-d/2; x=D+q-(D+a+R-d); y=np.sqrt(max(0,a*a-x*x)); th=.7; r=np.sqrt(max(0,1-(q/R)**2)); s=np.array([x,y,c,-o*q/R**2+e*c/R*r*np.cos(th),r*np.sin(th),e*c*q/R**2+o/R*r*np.cos(th)])
  def f(t,s):
   x,y,z,u,v,w=s; A=L*z+e*w; return [-A*y,A*x+z,-y,-e*z*v,e*z*u+o*w,-o*v]
  def hit(t,s):return s[2]-c
  hit.direction=-1
  out=[]
  for tol in [1e-9,1e-11]:
   sol=solve_ivp(f,[0,80],s,rtol=tol,atol=tol/10,dense_output=True,events=hit,max_step=.05,method='DOP853'); assert sol.success
   hits=sol.t_events[0]; hits=hits[hits>1e-5]; T=hits[0] if len(hits) else np.nan
   t=np.arange(4096)/4096; z=sol.sol(t); P=e*o*z[2]*z[4]; C=np.fft.rfft(P)/len(P); AC=np.mean((P-P.mean())**2); spec=2*np.sum(abs(C[1:-1])**2)+abs(C[-1])**2; maxparse=max(maxparse,abs(AC-spec)); assert abs(AC-spec)<1e-12
   zz=sol.y; H=L*zz[2]**2/2-zz[0]-o*zz[3]+e*zz[2]*zz[5]; he=max(abs(H-(D+a+R-d))); ne=np.max(abs(np.sum(zz.reshape(2,3,-1)**2,axis=1)-1)); maxH=max(maxH,he);maxnorm=max(maxnorm,ne);assert max(he,ne)<1e-7
   Q=eventAC=np.nan
   if np.isfinite(T):
    st=sol.sol(T); Q=-o*(st[3]-s[3]); bound=o*o*d/R**2+2*abs(o*e*c)/R*np.sqrt(2*d/R); assert abs(Q)<=bound+1e-7
    tt=np.arange(8192)*T/8192; zt=sol.sol(tt); Pt=e*o*zt[2]*zt[4]; eventAC=np.mean((Pt-Pt.mean())**2)
   out.append((AC,T,Q,eventAC));n+=1
  maxref=max(maxref,abs(out[0][0]-out[1][0])); assert abs(out[0][0]-out[1][0])<1e-8
  if frac==0 and e:
   ts=np.array([.01,.005,.0025]); z=sol.sol(ts); ratios=e*o*z[2]*z[4]/ts**3; print('cubic',name,cubic,ratios);assert abs(ratios[-1]/cubic-1)<.002
  print(name,frac,'acc',acc,'fixedAC,T,Q,eventAC',out[-1])
print('runs',n,'maxH',maxH,'norm',maxnorm,'ref',maxref,'parse',maxparse)
~~~

RESUME HERE: manager audit cubic, uniform grazing-state convergence, absence of new downward hit for common sufficiently short time, fixed-window Parseval and units. Do not equate finite-window harmonics to intrinsic modes. Retire repetitive grazing sweeps; if assigned, pursue an independently generated stationary spectral measure with a discriminating arithmetic observable. I107 pending. No notification. No native gate or prior project changes.
