# I130 — autonomous nonlinear frequency pulling versus arithmetic selection (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for sufficient analytic phase-lock condition; manager audit pending. P1/G1 OPEN. Read root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 3525a638 (M131 accepts I129), manuscript 0cd0650e, obligations 13e3d426, I129 3a5f5e33. Native CI summary 0d38108e PASS for f018ec5, unrelated to this model. M131 requests autonomous changing receiver frequencies. I128/I129 are fixed bare-frequency spin controls; C46 DNLS self-trapping bounds occupation, not this sufficient condition for relative phase winding or heterodyne mean-frequency equality. Searched board/manuscript/ledger for dimer, DNLS, Kerr, Josephson, self-trapping and nonlinear detuning. Related earlier work exists; not a claim of literature novelty, no exhaustive auxiliary or historical recovery. No URT, prime, zeta or golden parameters in dynamics.

## Exact positive Hamiltonian and physical discrimination

Two canonical complex amplitudes a1,a2, normalized conserved action N=|a1|²+|a2|²=1, dimensionless time tau=E0 t/S. Hamiltonian in units E0:
H=w N+d(n1-n2)+c(n1²+n2²)+g(a1* a2+a2* a1),
where n_i=|a_i|², w>|d|+g, d>g>0, c>=0. Thus H>= (w-|d|-g)N>0 for nonzero N. i a'_j=partial H/partial conjugate(a_j); N and H are exact invariants, with reciprocal coupling. The uncoupled physical angular rates are (E0/S)(w±d+2c n_i), varying autonomously with populations when c>0. Let z=n1-n2, x+i y=2 conjugate(a1) a2=sqrt(1-z²)exp(i theta). Then x²+y²+z²=1 and reduced conserved h=H-w-c/2=f(z)+g x, f(z)=d z+c z²/2. Bare detuning in units E0/S is 2(d+c z). Actual relative phase obeys theta'=2(d+c z)-2g x z/(1-z²) away from zero amplitudes, and z'=2g y.

If h<min_{[-1,1]} f, necessarily x<0 at ALL times, since g x=h-f(z). In fact x<=(h-fmin)/g<0, giving a uniform nonzero occupation bound and theta continuously trapped inside (pi/2,3pi/2) modulo a fixed branch. Hence |[theta(T)-theta(0)]/T|<pi/T and the asymptotic difference of the two measured average phase rates is exactly zero (even without existence of each mean individually). This is autonomous nonlinear frequency pulling from a positive conservative Hamiltonian despite nonzero bare detuning at equal initial population, not an attractor. Sufficient, not necessary. For initial z=0,x=-1, h=-g. If c>=d then fmin=-d²/(2c), so c>d²/(2g) together with c>=d suffices. For c<d fmin=-d+c/2. Strict inequality gives open set of preparations. Reduced flow preserves sphere area (Hamiltonian in action and relative phase), so no positive-area basin collapsing onto a smaller-dimensional phase orbit; no dissipation or convergence assertion.

Linear control c=0 and same z0=0,x0=-1: Bloch vector rotates around axis (g,0,d) up to orientation, with angular frequency 2 sqrt(g²+d²). Projection in x,y is an ellipse centered at x=-g²/(g²+d²), x semiaxis d²/(g²+d²), y semiaxis d/sqrt(g²+d²). Since d>g origin strictly inside: relative phase winds once per period, mean winding magnitude 2 sqrt(g²+d²). Thus strong nonlinearity changes winding into libration without imposing equal bare frequencies. Receiver bare energy F=(w-d)n2+c n2², P=-(w-d+2c n2)g y, in units E0 and E0²/S; n2'=-g y. Energy transfer can persist even while relative mean frequencies coincide. A bounded relative phase does not imply zero instantaneous detuning or zero power. No arithmetic spectrum: calibrated c,d,g and preparation enter the dynamics, and the phase-lock criterion has no arithmetic constants.

Falsifiable laboratory setup: two conservative nonlinear optical or classical wave modes with measured common action, independently calibrated linear detuning, reciprocal coupling and onsite nonlinear shifts, record both mode intensities (receiver energy) and phase against a shared heterodyne reference. Compare bounded relative phase plus oscillating intensity against linear and weak-nonlinear controls; test strict h<fmin rather than selecting observed locked traces. Compare power spectrum at different nonlinear shifts. Optical propagation coordinate can realize the equations but then rates are spatial phase rates; use a temporal resonator for temporal interpretation. Loss, pump, unequal nonlinearities, mode truncation, calibration and finite phase resolution invalidate exact assumptions. No physical laboratory or independent solver claim.

## Executed local certificate

Python/NumPy/SciPy DOP853, /tmp/i130.py, exit 0. Thirty full complex-amplitude integrations: five profiles, three nearby initial conditions, two tolerances. w=2,d=1,g=.25; c=0, 2^-1.5, seed-130 uniform(.5,1.5)=.953280396229837, 4, 8. T=160, 8193 samples. Chosen controls (not universal parameters), no fitting. At z0=0,theta0=pi, fine runs: linear mean phase rate 2.06154114, bare mean 2, z span .47058823, phase span 329.846582, RMS work .171493, dominant sampled angular frequency 2.0810511; power control 1.88946231,1.81554758,.51105709,302.313969,.24631315,1.88472552; random 1.46323354,1.33856907,.63553541,234.117367,.37232001,1.45280926; c=4 .00367970,.09997680,.46887854,2.05760551,.91727513,1.88472552; c=8 .00145573,.05568811,.24231317,1.42787452,1.17410544,2.74855805. Both nonlinear cases satisfy strict lock criterion for all three starts and retain nonzero intensity exchange. Finite mean phase rate need not be exactly zero, bounded by pi/T. Frequency peaks finite-window Hann FFT, not proof of intrinsic spectral atoms or arithmetic pattern. Max sampled H error 7.53480775e-7, N error 7.02600766e-8, max absolute six-observable tolerance refinement discrepancy 4.52388473e-7. All programmed assertions passed. Work trapezoid check shares equations with endpoint energy, not independent laboratory measurement. One random scalar, selected strong nonlinear cases, no matched fixed reduced energy across all shifted initial states, finite observation, same solver; no independent CI/lab.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(130)
w,d,g=2.,1.,.25
profiles={'linear':0.,'power':2**-1.5,'random':rng.uniform(.5,1.5),'nonlinear':4.,'nonlinear2':8.}
T=160.; t=np.linspace(0,T,8193)
maxH=maxN=maxref=0.; records={}
for name,c in profiles.items():
 for z0,theta0 in [(0.,np.pi),(.03,np.pi+.1),(-.03,np.pi-.1)]:
  a0=np.array([np.sqrt((1+z0)/2)+0j,np.sqrt((1-z0)/2)*np.exp(1j*theta0)])
  for tol in [2e-10,2e-12]:
   def rhs(t,a):
    n=abs(a)**2
    return -1j*((w+np.array([d,-d])+2*c*n)*a+g*a[::-1])
   sol=solve_ivp(rhs,(0,T),a0,t_eval=t,rtol=tol,atol=tol/10,method='DOP853');assert sol.success
   a=sol.y;n=abs(a)**2;z=n[0]-n[1];co=np.conj(a[0])*a[1];x=2*co.real;y=2*co.imag
   H=w*n.sum(0)+d*z+c*(n*n).sum(0)+g*x
   h=H[0]-w-c/2; fmin=-d*d/(2*c) if c>=d else -d+c/2
   phase=np.unwrap(np.angle(co)); wind=(phase[-1]-phase[0])/T
   bare=2*(d+c*z); bareavg=np.trapz(bare,t)/T
   power=-(w-d+2*c*n[1])*g*y
   recv=(w-d)*n[1]+c*n[1]**2
   work=np.trapz(power,t); workerr=abs(work-(recv[-1]-recv[0]))
   Herror=np.max(abs(H-H[0]));Nerror=np.max(abs(n.sum(0)-1));maxH=max(maxH,Herror);maxN=max(maxN,Nerror)
   spec=abs(np.fft.rfft((power-power.mean())*np.hanning(len(t))))**2;peak=2*np.pi*np.fft.rfftfreq(len(t),t[1]-t[0])[np.argmax(spec[1:])+1]
   assert Herror<1e-6 and Nerror<1e-7 and workerr<.003
   if h<fmin:
    assert np.max(x)<0 and np.ptp(phase)<np.pi and abs(wind)<np.pi/T
   if c==0: assert abs(wind)>1.5
   key=(name,z0)
   vals=np.array([wind,bareavg,np.ptp(z),np.ptp(phase),np.sqrt(np.mean(power**2)),peak])
   if tol==2e-10: records[key]=vals
   else:
    err=np.max(abs(vals-records[key]));maxref=max(maxref,err);assert err<.001
    print(name,c,z0,'h',h,'fmin',fmin,'wind,bare,zspan,phase_span,work_rms,peak',vals.tolist(),'workerr',workerr,'Herr',Herror,'Nerr',Nerror,'ref',err,flush=True)
print('maxH',maxH,'maxN',maxN,'maxref',maxref,'30 runs exit-ready')
~~~

RESUME HERE: manager audit positive H, sign of phase and work, strict sufficient winding criterion, linear ellipse, area scope, dimensional interpretation and distinction between heterodyne phase rate and power spectrum. I107 pending. P1/G1 OPEN. This ordinary nonlinear dimer mechanism demonstrates autonomous frequency pulling in a prepared invariant region, not spontaneous prime hierarchy. Next distinct question if assigned: test whether intermode energy-dependent frequency pulling survives a network with multiple independently calibrated competing rates and predicts any parameter-independent ratio, rather than repeating one-dimer parameter scans. No substantial discovery or broad decisive falsification; no notification. Prior work, board, gates, schedules and protected workflows unchanged.
