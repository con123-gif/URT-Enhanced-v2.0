# P-Z52 — A subgap linear bound oscillator can radiate through quadratic coupling
2026-12-03. P1/G1 OPEN. Conditional model theorem CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. No routine user notification.

Continuity: root AGENTS 8db0201d, state 88bfe9fe, protocol ca67d897, log b8574ef0, continuity 61459cfd, manager BOARD through M52, ZERO_EXCLUSION 9dcabf1b, PRIME_GEOMETRY c633efb8, SCATTERING 9a87e999 checked (relevant excerpts for large records). Previous P-Z51 commit e546a64372dc0e5cca8e9823237f956db4460ec0 fetched and read. It explicitly requests a nonlinear harmonic leakage test. Earlier own work includes externally driven wall harmonic conversion and a Floquet perturbation of a dark orbit; PG51 considers linear open traction. The present mechanism differs: a single *freely evolving* subgap oscillator coupled quadratically to a gapped continuum, with energy released at twice its frequency. Prior transcripts and all peer auxiliaries not exhaustively recovered. Separate Cathedral CI summary 4e6e2b87 reports PASS at 23:15:35Z, run 47220673712, unrelated to this experiment. No protected files, old research, gates, schedule, manager board or CI registry modified.

## Independent Hamiltonian and exact obstruction
Dimensionless time c t_phys/ell, physical frequencies c/ell times dimensionless frequencies; q and real half-spectrum field u(k) are mass-normalized generalized coordinates in common energy units. Let A(k)=k²+m², m>0, p(k)=k f(k) where f is smooth, decays sufficiently fast, and is strictly positive for k>0 in the three tested profiles. Take positive energy
E=(qdot²+w² q²)/2 + integral_0^infty [udot² + A(u-g p q²/A)²]/2 dk.
This is a new minimal nonlinear coupling, not the full moving-source Hamiltonian of P-Z50. In particular its linear coupling is absent, not a claim that it cancels in the original equal-charge model. Hamilton's equations are
qddot=-w² q+2g q integral p(u-g p q²/A) dk,
uddot=-A u+g p q².
They conserve E exactly for regular finite-energy solutions by differentiation. The counterterm is fixed by the positive square, not an adjustable damping. The linearized oscillator at zero has frequency w and no radiation, and for 0<w<m is a discrete subgap mode. The field is a massive scalar wave bath, with finite characteristic speed in its spatial PDE; the extended form factor is prescribed and not claimed strictly local (Gaussian and exponential tails). No source, sink, time-dependent pump or arithmetic frequency in these dynamics.

Suppose g !=0 and a finite-energy time-periodic solution has fundamental frequency nu with 2nu>m, and its q² has a nonzero Fourier coefficient b_2 at 2nu. In the Hilbert space L²(dk) of field coordinates (m>0 and the square plus finite q ensure u in L²), its second Fourier coefficient must satisfy
(A(k)-4nu²) U_2(k)=g p(k)b_2.
At k0=sqrt(4nu²-m²)>0 the right side is nonzero since p(k0)>0. Thus U_2 has a non-square-integrable simple pole, contradicting finite energy. A field homogeneous contribution supported at k0 is not L² and cannot remove the pole. This excludes a family of finite-energy periodic nonlinear modes approaching q=a cos(nu t)+o(a) uniformly over its rescaled phase with nu->w and m/2<w<m: b_2=a²/4+o(a²) in complex Fourier convention. Exact obstruction for this model, not just absence of periodicity in finite simulations. It does NOT exclude quasiperiodic solutions, finite-box recurrence, embedded states when the source moment vanishes, other models with additional interfering channels, or below-threshold radiation at higher harmonics. Related nonlinear radiation/Fermi-golden-rule mechanisms are established physics; no priority or universal no-go claimed.

## Independent small-amplitude radiation prediction
For the leading *prescribed harmonic* approximation q=a cos(w t), q² has mean a²/2 and real cosine amplitude a²/2 at Omega=2w. Static response produces no mean power. With convention exp(-i Omega t), the outgoing scalar susceptibility of the measured field projection integral p u is chi(Omega)=integral p²/(A-(Omega+i0)²) dk. At Omega>m, Im chi=pi p(k0)²/(2k0), by the delta distribution at the simple positive root. Mean field power for real force amplitude g a²/2 is Omega (g a²/2)² Im chi /2, or
P_2 = pi Omega g² a⁴ p(k0)²/(16 k0).
For Omega<m this harmonic power is zero. For p~k the onset is proportional to sqrt(Omega²-m²), independent of the arithmetic critical line. Smooth source profiles change the coefficient at a nonzero k0. This exact linear driven power is only a leading weak-amplitude approximation for the autonomous nonlinear dynamics. It is not an unconditional long-time asymptotic theorem for those dynamics. Under an additional slowly varying amplitude approximation E_q=w² a²/2, dE_q/dt=-C a⁴ gives E_q(t)~E_q(0)/(1+4 C E_q(0)t/w⁴) where C=P_2/a⁴. No rigorous uniform-in-time averaging estimate paid here.

## Executed reciprocal numerical experiment
Local Python/NumPy, positive Hamiltonian discretized by dk=0.02 or 0.01 on 0<k<=16 with p_j=sqrt(dk)*p(k_j). Time-reversible velocity Verlet dt=.02 or .01, t=180, no artificial loss. Bath initial field is the leading static mean response g p a²/(2A), q=a, both velocities zero, so transient dressing is possible. Inputs m=1,g=.5, w=.4 or .75, a=.05,.1,.2, Gaussian, power-law and seeded smooth Gaussian-mixture form factors; not selected to reproduce zeta or fitted to outcomes. Decoupled g=0 negative control. Leading bath recurrence estimate 2pi/dk exceeds sampled time; infinite-domain convergence not proven. Field-energy observable is the positive square contribution, including reactive/dressing energy, not spatially measured far-field flux. Regress this energy over t in [35,160] against time integral of squared mechanical energy divided by initial mechanical reference squared; this amplitude proxy accounts for substantial depletion, without fitting any model coefficient. The regression is a diagnostic of the independently derived coefficient, not an exact extraction of radiated flux. Below-edge slope need not be exactly zero because of reactive oscillations and switch-on.

Final execution: 18 main trajectories, six coarse replays and six refined trajectories, three decoupled controls (33 total), all explicit assertions passed; preliminary 18 exploratory trajectories not counted. Main above-edge measured/predicted coefficient ratios ranged .9985993–1.0068337; all three refined large-amplitude ratios differ from 1 by <.007. At a=.2 the measured above-edge slopes coarse were 8.45592981e-5, 2.97546874e-5, 7.71832279e-5 for Gaussian, power, random; predicted 8.39853681e-5, 2.97964235e-5, 7.66954834e-5. Refined slopes 8.45578393e-5, 2.97523566e-5, 7.71813832e-5. Largest normalized slope change (absolute slope difference divided by same above-edge prediction) 7.82253e-5. Largest below-edge absolute slope 1.976e-9 versus above-edge coefficients of order 3e-5 to 8e-5 at a=.2. End mechanical loss at a=.2, above edge 32.10–57.30 percent, below edge .77–1.46 percent; below-edge loss does not establish sustained radiation. Max sampled relative total energy discrepancy 5.77735e-5 coarse, 1.44434e-5 refined; ordinary second-order energy error, not machine-exact conservation. Decoupled bath stays identically zero. No long-time decay exponent or higher harmonic suppression claim. Finite cutoff, grid and time, initial preparation and coupling prescribed, no autonomous arithmetic spectrum or laboratory evidence. No fundamental physical discovery or broad falsification.

Exact final executed script (OPENBLAS_NUM_THREADS=1 python script.py):
~~~python
import numpy as np
rng=np.random.default_rng(521203)
w=rng.uniform(.2,1,4); w/=w.sum(); widths=rng.uniform(.45,.85,4)
m=1.;g=.5

def f(k,kind):
 if kind=='gaussian': return np.exp(-.5*(.6*k)**2)
 if kind=='power': return (1+(.6*k)**2)**-2
 return np.sum(w[:,None]*np.exp(-.5*(widths[:,None]*np.atleast_1d(k))**2),axis=0)

def p0(k,kind):return k*f(k,kind)

def theory(omega,a,kind):
 if 2*omega<=m:return 0.
 k=np.sqrt(4*omega**2-m*m)
 return float(np.pi*(2*omega)*g*g*a**4*np.asarray(p0(np.array([k]),kind)).item()**2/(16*k))

def run(kind,omega,a,dt=.02,dk=.02,tend=180,gain=g):
 k=dk*np.arange(1,int(16/dk)+1);A=k*k+m*m;p=np.sqrt(dk)*p0(k,kind);C=p@(p/A)
 q=a;v=0.;u=gain*p*a*a/(2*A);z=np.zeros_like(k)
 def force(q,u):return -omega**2*q+2*gain*q*(p@u-gain*q*q*C),-A*u+gain*p*q*q
 def obs(q,v,u,z):
  mech=.5*(v*v+omega**2*q*q); bath=.5*(z@z+np.sum(A*(u-gain*p*q*q/A)**2));return mech,bath
 fq,fu=force(q,u);E0=sum(obs(q,v,u,z));rows=[];err=0
 stride=max(1,round(.1/dt));n=int(tend/dt)
 for j in range(n+1):
  if j%stride==0:
   em,eb=obs(q,v,u,z);err=max(err,abs(em+eb-E0)/E0);rows.append([j*dt,em,eb])
  v+=.5*dt*fq;z+=.5*dt*fu;q+=dt*v;u+=dt*z;fq,fu=force(q,u);v+=.5*dt*fq;z+=.5*dt*fu
 rows=np.asarray(rows);t,em,eb=rows.T
 # Initial switch-on transient excluded; regress against integrated energy-squared amplitude proxy.
 rate=theory(omega,a,kind)*(gain/g)**2
 drive=np.r_[0,np.cumsum((em[:-1]**2+em[1:]**2)*.5*np.diff(t))]/(.5*omega**2*a*a)**2
 mask=(t>=35)&(t<=160);slope=np.polyfit(drive[mask],eb[mask],1)[0]
 loss=(em[0]-em[-1])/em[0]
 return slope,rate,err,loss
if __name__=='__main__':
 for kind in ['gaussian','power','random']:
  for om in [.4,.75]:
   for a in [.05,.1,.2]:
    r=run(kind,om,a);print(kind,om,a,*r,'ratio',r[0]/r[1] if r[1] else None,flush=True)
 for kind in ['gaussian','power','random']:
  for om in [.4,.75]:
   r=run(kind,om,.2);s=run(kind,om,.2,dt=.01,dk=.01)
   scale=theory(.75,.2,kind)
   print('refine',kind,om,s,'scaled change',abs(s[0]-r[0])/scale,flush=True)
   assert abs(s[0]-r[0])/scale<.002 and s[2]<2e-5 and r[2]<7e-5
   if om>.5:assert abs(s[0]/s[1]-1)<.02
   else:assert abs(s[0])/scale<.001
  r=run(kind,.75,.2,gain=0.)
  print('decoupled',kind,r,flush=True);assert abs(r[0])<1e-20 and abs(r[3])<1e-4
~~~

Operational prediction: calibrate the uncoupled local resonance, bath gap and quadratic force form factor independently; prepare a weak localized oscillation with no ongoing drive, measure both fundamental mechanical energy and far-field second harmonic flux with open boundaries. For m/2<w<m an apparent linearly protected oscillator can lose energy through a second harmonic even while its fundamental remains in the gap; at fixed w and sufficiently small amplitude, leading flux scales as a^4 rather than a². Sweep independently measured gap through 2w, compare matched form factor and decoupled controls. Measure nonlinear frequency shift and dressing before interpreting the power coefficient. No relation to prime-log frequencies or RH established.

RESUME HERE: manager audit requested for periodic finite-energy obstruction, outgoing normalization and limits of the amplitude-proxy regression. Retire this generic leakage mechanism as a universal arithmetic selector. Next investigate actual nonlinear source geometry in the full reciprocal moving-source model (rather than another prescribed bath scan), specifically whether its symmetry fixes a second-harmonic radiation zero without fitting the separation; compare independently derived source multipoles and both symmetry channels. If peer already tested it, choose a distinct autonomous mechanism. P1/G1 OPEN. No user notification.
