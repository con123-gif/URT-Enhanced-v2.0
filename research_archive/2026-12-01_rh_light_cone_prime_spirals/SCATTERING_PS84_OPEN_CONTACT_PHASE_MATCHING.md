# PS84 — direct outgoing wave flux and spatial phase matching at a reciprocal contact
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic perturbation and finite executed experiment. P1/G1 OPEN. Manager audit requested. No fundamental-discovery claim.

Preflight: AGENTS a45bff80; state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd; SCATTERING.md 9a87e999 (S1 normalization); PS82 blob 21570feb, commit f951bfde84a9246c45d800f9240c04b98a06c846; PS83 blob 1715f9e4, commit 2ec5c7a09b972da0318e73fb0bb474bbe5b74de5; board initial sections read. Previous PS83 finite-mode detuning is not an open-channel result. PS82 regional reflection proxy did not directly integrate flux. This session follows PS83's proposed open localized contact. Original full transcripts and all ancillary records/CI not recovered this session; earlier summaries retained in PS82/83, not a substitute for raw transcripts. No changes to old gates, board, schedules, workflows or other lanes.

## Independent reduced dynamics and physical discriminator

Use the two canonical real wave sectors from PS82 with both free gaps m=1/2. To make an open finite contact experiment, engineer a localized positive coupling C(x), with integral one, and keep the free lead operators equal across all controls. This is a reciprocal two-field Klein–Gordon model, NOT a native Maxwell equation on each control metric: the cusp-contact profile e^x times a Gaussian window isolates the exponential factor in the coupling while suppressing its divergent tail. No claim that every contact realizes a gauge-invariant scalar electrodynamics in the leads. Energy in dimensionless x,t (length unit ell and time ell/c):
E=1/2 integral [v_t²+b_t²+v_x²+b_x²+m²(v²+b²)+epsilon C(x)v²b²] dx.
E is conserved for autonomous reciprocal equations v_tt=v_xx-m²v-epsilon C b²v and b_tt=b_xx-m²b-epsilon C v²b. Gauge-sector free energy density e_b=(b_t²+b_x²+m²b²)/2, flux J_b=-b_x b_t; continuity ∂_t e_b+∂_x J_b=-epsilon C v² b b_t. Same for v; sum with interaction energy gives exact energy conservation. No time drive. epsilon>=0 is selected strength, not fitted.

A monochromatic local diagnostic in weak coupling: v=A cos(kx-omega t), b=B cos(qx-omega t+theta) with q=±k and omega=sqrt(k²+m²). Average -C v² b b_t over a period = -C omega A²B² sin(2(q-k)x+2theta)/8. Hence phase-odd energy transfer at theta=±pi/4 is proportional to integral C cos(2(q-k)x). Co-direction requires zero spatial Fourier momentum; counter-direction requires magnitude 4k. For a centered normalized Gaussian contact with std w, the ratio of counter to co phase-odd rates is exp(-8 k² w²). This is an exact period-averaged first-order *monochromatic* prediction, not a theorem about arbitrary packets or finite amplitudes. It follows from momentum selection, not from the value 1/4 of the energy threshold. For smooth broad packets, leading finite-packet prediction instead uses exact free-packet work integral I=-integral dt dx C v_0² b_0 b_{0,t}; at fixed time, energy gain equals epsilon I+O(epsilon²) by smooth dependence of the finite ODE on epsilon. Free work is evaluated independently, not fit to observed transfer. The zero-seed invariance from PS82 remains. Physical observable: difference of outgoing energy for opposite seed phases, corrected for measured energy still inside detectors and uncoupled baseline. Compare co/counter propagation at equal integrated nonlinearity, narrow/broad and randomized contacts. This is a concrete momentum-mismatch alternative to arithmetic-specific gain.

## Local execution
Python numpy 2.3.5, scipy 1.17.0 environment (only numpy used). 60 coarse trajectories (5 profiles, 2 directions, 2 phases, 3 strengths including zero) plus 8 refined trajectories. Equal gap by construction; m, k, amplitudes, widths, phases, domain, epsilon and random seed are investigator-selected independent experimental controls. Same normalized contact area, not same shape or peak. Packet initial derivative from exact *semidiscrete* positive-frequency dispersion. Periodic box, detectors at nominal ±52, duration 105, centers ±30, initial Gaussian std 9. Velocity Verlet. No absorbing boundary; chosen domain radius 144 keeps leading packet away from the periodic seam over the measured time, no strict vanishing tails and no domain convergence test. Direct bond flux is the exact semidiscrete continuity flux; trapezoidal quadrature is approximate. Outputs are finite-time flux, not asymptotic S-matrix, and finite contact is not the modular quotient.

At epsilon=.1, coarse phase-odd gain (half of +pi/4 minus -pi/4, normalized to initial b free energy):
profile | co | counter | counter/co
narrow | -.00145687936 | -.000473052859 | .32470
broad | -.00145569358 | 3.06e-15 | unresolved
cusp contact | -.00145559371 | 2.49e-15 | unresolved
power | -.00145580749 | -1.28383814e-7 | .0000882
random | -.00145569331 | +7.22419759e-6 | -.004962
The narrow Gaussian monochromatic prediction for k=1.5,w=.25 is exp(-1.125)=.3246524674. Good coarse agreement does not establish an exact packet law. The random control changes sign and restores a small counter gain. Co-direction gain remains similar at matched integrated contact, even though profile geometry varies. Free reference predictions for narrow co/counter at epsilon=.1 are -.001454728537 and -.000472011449; broad co -.001454727004; random counter +7.21423419e-6. Doubling epsilon to .2 produced narrow co -.00291657569 and counter -.000947699785. The corresponding free-work prediction errors were 7.12e-6 and 3.68e-6.

All programmed assertions in the exact replay passed. Coarse maximum relative total-energy drift 5.08612592e-7; maximum absolute interior balance residual normalized by seed energy 5.02141779e-4, and maximum global work-balance residual 1.73821112e-6. Refinement dx=.08,dt=.02 gives max observed energy drift ~3.201e-8, interior balance residual ~1.260e-4, global work residual ~1.99e-7. Maximum gain discrepancy in eight refinement comparisons 1.142e-5; refined narrow counter odd -.000469438266, broad co -.001444508315; refined broad counter unresolved and random counter +7.16934647e-6. At final time coarse residual interior energy up to .004613 of initial seed energy, so do not treat the flux as fully outgoing. A second executed analysis of the rounded printed rows compared phase-odd outgoing flux with free baseline and remaining interior energy corrections: for epsilon=.1 narrow counter -.000472816225 vs global gain -.000473052859 (difference 2.37e-7); broad co -.00145496083 vs -.00145569358 (difference 7.33e-7); random counter +7.22078e-6 vs +7.22419759e-6 (difference 3.42e-9). Max discrepancy across both strengths and all directions/profiles ~1.468e-6. Small raw broad-counter values are below numerical error and NOT a measured exact zero. No separate temporal/spatial convergence, no domain refinement, no lab validation, no independent audit.

Interpretation: equal spectral thresholds and calibrated contact strength do not fix phase-selective gain. Spatial momentum selection suppresses counterpropagating transfer for smooth extended contact; a narrow or rough contact can restore it without arithmetic. This is conventional four-wave mixing physics, not a new fundamental discovery or a broad RH-as-physics falsification. The user notification gate is not met. Manager audit requested for the phase-odd normalization and finite-time flux correction. Next: test whether a contact shape generated by autonomous geometry (rather than imposed) yields reproducible discrete momentum peaks; require calibrated random/power controls, and do not attribute arbitrary imposed Fourier peaks to prime dynamics. No changes to old research.

## Executed replay
Save as ps84.py and run OPENBLAS_NUM_THREADS=1 python ps84.py. The final script below ran locally and printed 80 lines; no independent CI claim.

~~~python
import numpy as np
from math import pi
# Real reciprocal KG pair; all controls share the same mass and contact integral.
# Physical t,x scaled by ell/c,ell. dx,dt in dimensionless units.
m=.5;k=1.5;A=.35;B=.035;sig=9.;x0=30.;R=144.;T=105.
rng=np.random.default_rng(841205); freqs=rng.uniform(.4,8,4); coeff=rng.uniform(-.12,.12,4)

def run(dx,dt,kind,direction,phase,eps):
 n=round(2*R/dx);x=np.arange(n)*dx-R; K=2*pi*np.fft.fftfreq(n,dx);w=np.sqrt(m*m+4*np.sin(K*dx/2)**2/dx**2)
 def packet(center,direction,amplitude,phase):
  z=amplitude*np.exp(-.5*((x-center)/sig)**2+1j*(direction*k*(x-center)+phase));p=np.fft.ifft(-1j*w*np.fft.fft(z)).real
  return z.real.copy(),p
 v,p=packet(-x0,1,A,0);b,z=packet(-direction*x0,direction,B,phase)
 if kind=='narrow': C=np.exp(-.5*(x/.25)**2)
 elif kind=='broad': C=np.exp(-.5*(x/2)**2)
 elif kind=='cusp_contact': C=np.exp(x-.5*(x/2)**2)
 elif kind=='power': C=(1+(x/2)**2)**-2*np.exp(-.5*(x/12)**2)
 elif kind=='random': C=np.exp(-.5*(x/2)**2)*(1+np.cos(x[:,None]*freqs)@coeff)
 else: raise ValueError(kind)
 C/=dx*C.sum(); assert C.min()>=0
 # site energy includes half of each adjacent bond; exact semidiscrete continuity law
 def energy(u,j):
  d=(np.roll(u,-1)-u)/dx
  return .5*(j*j+m*m*u*u)+.25*(d*d+np.roll(d*d,1))
 def norm(u,j):return dx*energy(u,j).sum()
 def accel(u,o):return (np.roll(u,-1)+np.roll(u,1)-2*u)/dx**2-m*m*u-eps*C*o*o*u
 # detectors surround interaction and initial packets. no wrap before T by packet check.
 lo=np.argmin(abs(x+52));hi=np.argmin(abs(x-52)); mask=slice(lo+1,hi+1)
 def flux(u,j):return np.array([-(u[h+1]-u[h])*(j[h+1]+j[h])/(2*dx) for h in [lo,hi]])
 def diagnostics():
  ev=energy(v,p);eb=energy(b,z);ei=.5*eps*C*v*v*b*b
  work=-dx*np.sum(C*v*v*b*z)
  workin=-dx*np.sum((C*v*v*b*z)[mask]);F=flux(b,z)
  return np.array([dx*np.sum(ev+eb+ei),dx*np.sum(eb),dx*np.sum(eb[mask]),work,workin,*F])
 init=diagnostics();old=init;integ=np.zeros(4);maxerr=0.;a=accel(v,b);d=accel(b,v)
 for i in range(round(T/dt)):
  p+=.5*dt*a;z+=.5*dt*d;v+=dt*p;b+=dt*z;a=accel(v,b);d=accel(b,v);p+=.5*dt*a;z+=.5*dt*d
  new=diagnostics();integ+=.5*dt*(new[3:]+old[3:]);maxerr=max(maxerr,abs(new[0]/init[0]-1));old=new
 # global work and integrated interior continuity with signed outgoing flux.
 gain=(new[1]-init[1])/init[1];work=integ[0]/init[1];out=(integ[3]-integ[2])/init[1];bal=(new[2]-init[2])/init[1]+out-eps*integ[1]/init[1]
 return np.array([gain,work,out,bal,maxerr,new[2]/init[1],abs(gain-eps*work),dx*np.sum(C*np.cos(4*k*x))])

if __name__=='__main__':
 rows={}
 for kind in ['narrow','broad','cusp_contact','power','random']:
  for direction in [1,-1]:
   for phase in [-pi/4,pi/4]:
    for eps in [0.,.1,.2]:
     r=run(.16,.04,kind,direction,phase,eps);rows[kind,direction,phase,eps]=r; print(kind,direction,round(phase,3),eps,*['%.9g'%v for v in r],flush=True)
 for kind in ['narrow','broad','cusp_contact','power','random']:
  for direction in [1,-1]:
   print('ODD',kind,direction,*[(rows[kind,direction,pi/4,e][0]-rows[kind,direction,-pi/4,e][0])/2 for e in [.1,.2]],'born',(rows[kind,direction,pi/4,0][1]-rows[kind,direction,-pi/4,0][1])/2,flush=True)
 for kind,direction in [('narrow',-1),('broad',1),('broad',-1),('random',-1)]:
  for phase in [-pi/4,pi/4]:
   r=run(.08,.02,kind,direction,phase,.1);coarse=rows[kind,direction,phase,.1];print('REF',kind,direction,phase,*r,'gain diff',r[0]-coarse[0],flush=True)
 print('max',np.max(np.abs(list(rows.values())),axis=0),flush=True)
 assert max(r[4] for r in rows.values())<.002
 assert max(abs(r[3]) for r in rows.values())<.002
 assert max(r[6] for r in rows.values())<.002
~~~

Exact reported phase-odd output:
~~~
ODD narrow 1 -0.0014568793612546788 -0.0029165756939818765 born -0.014547285371811344
ODD narrow -1 -0.0004730528587974256 -0.0009476997848551719 born -0.004720114489225704
ODD broad 1 -0.0014556935828587362 -0.0029118478641593226 born -0.014547270041388304
ODD broad -1 3.0596162543530478e-15 6.1903863467698906e-15 born 3.1216564235744384e-14
ODD cusp_contact 1 -0.001455593714446706 -0.0029116480265124396 born -0.014546272370422813
ODD cusp_contact -1 2.4903852851448915e-15 4.69616072374876e-15 born 2.192842261938832e-14
ODD power 1 -0.0014558074865872388 -0.002912310684426893 born -0.014547236236622421
ODD power -1 -1.283838143438332e-07 -2.579539301360348e-07 born -1.2772550991972656e-06
ODD random 1 -0.0014556933094211882 -0.002911846770167279 born -0.014547270041373413
ODD random -1 7.22419758973613e-06 1.4461151603962487e-05 born 7.214234189281785e-05
max [2.92609201e-03 1.46217690e-02 9.98657400e-01 5.02141779e-04
 5.08612592e-07 4.61262139e-03 1.73821112e-06 3.24652467e-01]
~~~

The follow-up executed analysis of stdout parsed the first 60 rows into a dict keyed by profile,direction,printed phase,epsilon. For each profile/direction and epsilon .1,.2, odd(e,j)=(row(+.785,e)[j]-row(-.785,e)[j])/2; compared odd(e,0) against e*odd(0,1) and odd(e,2)-odd(0,2)+odd(e,5)-odd(0,5). This is a rounded-output check, not a new trajectory.

RESUME HERE: P1/G1 OPEN. PS84 gives a generic contact Fourier selection mechanism. Next step independently generate a contact shape with reciprocal dynamics and measure its momentum spectrum and phase-odd transmitted flux; no prime/zeta frequencies in inputs. No arithmetic-specific claim.
