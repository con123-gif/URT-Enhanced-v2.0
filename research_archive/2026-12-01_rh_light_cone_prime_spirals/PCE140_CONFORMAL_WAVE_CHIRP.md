# PCE140 — scale-symmetric nonlinear waves: equal energy, opposite focusing
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped continuum identities and executed finite-grid certificate; P1/G1 OPEN. Manager audit via lane-owned note. No routine notification.

Preflight: root AGENTS, state 91e1c96f, native log 4fccb595, protocol ca67d897, continuity 61459cfd, CI b8bc8381 (2026-12-07 20:44:46Z PASS for unrelated b12b5f6), BOARD 7eb93135 opening, keyword search across full retrieved text and M146 tail, CONE_ENERGY 66f5f61a opening and search, OBLIGATIONS 476c4f62 tail and search. Resumed PCE139 at 7d48a3bbb226b1b57cbd3ca364478d59335f5ba9. Prior inverse-square radial spectral work M60, repulsive conformal mechanics I120/I121 and PCE139 reciprocal wave-threshold drift are distinct. No Townes/nonlinear Schrodinger/virial collapse matches in retrieved board. Not exhaustive auxiliary/history reconciliation; full prior conversations and other specialists' auxiliary records not read. Literature background for known pseudoconformal transformation and global/non-global correspondence: Cazenave and Weissler, Proc Royal Soc Edinburgh A 117 (1991), DOI https://doi.org/10.1017/S0308210500024719 . This is a standard mathematical mechanism, not a novelty claim. No old files, protected workflows, gates or schedules changed.

## Independently specified autonomous scale dynamics
Consider the homogeneous two-transverse-dimensional focusing cubic envelope equation on R², i u_t=-Delta u-g|u|²u, g=1 after amplitude scaling; also g=0 linear control. In physical paraxial optics t is a scaled longitudinal propagation distance, not fundamental time; in an appropriate matter-wave approximation it is physical time in scaled units. Dispersion coefficient D has dimensions length²/time; the cubic coefficient times intensity has inverse-time units; choose length R, time R²/D, amplitude sqrt(D/(g_phys R²)) for positive cubic coefficient. No prime inputs, imposed frequencies, zeta amplitudes or fits. Local cubic envelope is an assumed constitutive law with independently calibrated focusing and dispersion, not derived from URT or fundamental physics.

For smooth decaying solutions with finite variance define M=int |u|², E=1/2 int |grad u|² - g/4 int |u|⁴, I=int |x|²|u|², J=Im int x·conj(u) grad u. Mass and E are conserved. Continuity is d_t |u|²=-2 div Im(conj(u)grad u). Integrate by parts to get I'=4J. Differentiating J and integrating by parts gives J'=2 int |grad u|² - g int |u|⁴=4E in two dimensions. Thus I''=16E, I(t)=I0+4J0 t+8Et². Exact signed invariant 32 E I-I'^2=32 E I0-16 J0²; derivative vanishes. This is an energy/phase constraint, not a spectral theorem. The positive energy E referred to here is the envelope Hamiltonian relative to reference, not relativistic total energy.

For any real smooth rapidly decaying base f with I0>0 and E0<0, set u_±(0,x)=f(x) exp(± i b |x|²), b>0. Both have precisely identical intensity, mass, total E=E0+2b² I0, and zero total momentum when the base centroid vanishes. J0=±2bI0. Their signed invariant is identical, 32E0I0<0, but their initial radial currents are opposite. Choose b>sqrt(-E0/(2I0)) so E>0. Exact variance becomes
I_±(t)=I0(1±4bt)²+8E0t².
Let a=sqrt(-8E0/I0)<4b. Inward branch's first zero is t_c=1/(4b+a), so it cannot remain a regular nonzero finite-variance solution beyond t_c. This uses local wellposedness/blowup alternative and mass conservation: zero variance would imply a square-integrable nonzero wave supported at a point, impossible. It does not assert equality of actual blowup time and bound. Outward polynomial is strictly positive for t>=0 but that fact alone does not imply global existence.

For sufficiently large b the outward branch IS globally regular in the ideal R² model, by direct pseudoconformal transformation. If v solves the same equation from f on [0,t0] for some t0>0, set B(t)=1+4bt, tau=t/B, y=x/B,
u_+(t,x)=B^(-1) exp(i b|x|²/B) v(t/B,x/B).
Substitution: B'=4b, tau'=B^-2; the y-transport terms cancel phase gradients and the quadratic phase term cancels its own time derivative, leaving B^-3 exp(i phase)[i v_tau+Delta_y v+g|v|²v]=0. Since tau in [0,1/(4b)) for t>=0, choose 1/(4b)<t0 as well as E>0. For each finite t the transform is nonsingular; H1 and finite variance follow from v. Inward sign is the conjugate initial condition (time reversal), with the same conserved quantities but finite future breakdown. No assumption that numerical b=1 satisfies the rigorous sufficient outward global condition. Note the transformed time is fractional linear, not logarithmic. The family admits continuously chosen b, and the exact collapse bound changes continuously. Scale invariance, energy and unsigned geometry do not select one physical clock, one scale or critical spectrum; signed phase direction matters even with matched signed invariant. No RH implication and no universality no-go.

A concrete prediction for a sufficiently broad focusing beam or quasi-2D matter wave: prepare the same real amplitude and apply calibrated opposite quadratic phase masks. Measure transverse second moment and radial current independently. Compare equal energy for the pair, predicted I_+(t)-I_-(t)=16 b I0 t, mean I/I0=1+8Et²/I0, and the sign of initial radial current. Independently calibrated diffraction, g, waist and phase curvature are needed; test free propagation and generic radial power-law and smooth randomized amplitude controls. Negative base E and positive chirped E are separate measurements. Do not extrapolate collapse through finite bandwidth, saturation, loss, nonlocality, higher-order diffraction or breakdown of paraxial/quasi-2D approximation. No logarithmic spectrum, prime selection or zeta-specific signal measured.

## Executed numerical certificate
Actual /tmp/pce140.py in local Python/NumPy container, exit 0. 16 Strang split-step trajectories (four profiles, two chirps, two grids). Periodic square [-12,12)^2, T=.08, N=192/256, dt=.0004/.0002. Gaussian, radial power (1+r²/4)^-3, random smooth amplitude modulation of Gaussian (one seed), and free Gaussian. All have M=5pi; only ± pairs match energy, not different profiles or focusing/free. For ideal Gaussian f=sqrt(5) exp(-r²/2), I0=M=5pi, E0=-5pi/8, b=1, E=75pi/8>0, exact inward upper-bound t_c=.2. No near-collapse numerical test. At .08 measured normalized variance vs analytic prediction (fine):
gauss inward .456000081503/.456; outward 1.735999934299/1.736.
power inward .453465017821/.453464922052; outward 1.733459816682/1.733464922052.
random inward .457267426892/.457267352411; outward 1.737267293185/1.737267352411.
free inward .488000000000/.488; outward 1.768000000000/1.768.
Fine E0 and E respectively: gauss -1.96349540849,29.4524311274; power -2.74124369883,28.6746383324; random -1.75492231529,33.2570363241; free 7.85398163397,39.2699081699. Maximum sampled normalized I error 5.293e-6 (power outward), relative E drift 2.803e-6, relative mass drift 9.805e-14, max outer mass fraction r>8 9.166e-6. Gaussian fine inward peak intensity 13.2325651 vs outward max 5 (initial peak). All programmed assertions passed. Grid and time step co-varied, so not independent convergence tests; power tails have finite periodic boundary error and differ from whole-plane data; no boundary-domain refinement, no independent numerical solver, no lab, no fresh CI for this note. Finite-window variance and energy diagnostics do not establish global existence or actual collapse time; analytic arguments carry those scoped conclusions. Model and control inputs selected, no fit to arithmetic data.

## Replay (actual executed code)
~~~python
import numpy as np
from numpy.fft import fft2,ifft2,fftfreq
rng=np.random.default_rng(140)
phase=rng.uniform(0,2*np.pi,4)
for N,dt in [(192,.0004),(256,.0002)]:
 L=12.;dx=2*L/N;x=np.arange(N)*dx-L;X,Y=np.meshgrid(x,x,indexing='ij');r2=X*X+Y*Y;k=2*np.pi*fftfreq(N,dx);k2=k[:,None]**2+k[None,:]**2
 gauss=np.exp(-r2/2);power=(1+r2/4)**-3;rand=gauss*(1+.15*sum(np.cos(a*X+b*Y+p) for (a,b),p in zip([(1,0),(0,1),(1,1),(2,-1)],phase)))
 D=lambda a: dx*dx*np.sum(a)
 for name,base in [('gauss',gauss),('power',power),('random',rand),('free',gauss)]:
  base=base*np.sqrt(5*np.pi/D(base**2));I0=D(r2*base**2);M0=D(base**2);g=0 if name=='free' else 1
  grad=lambda u: dx*dx*np.sum(k2*abs(fft2(u))**2)/N**2
  energy=lambda u:.5*grad(u)-g/4*D(abs(u)**4)
  E0=energy(base);b=1.;a=E0+2*b*b*I0
  print('setup',N,name,'M,I,E0,E',M0,I0,E0,a,flush=True)
  for sign in [-1,1]:
   u=base*np.exp(1j*sign*b*r2);E=energy(u);assert abs(E-a)/a<2e-5
   T=.08;steps=round(T/dt);lin=np.exp(-1j*k2*dt);errI=errE=errM=0.;peak=0.;edge=0.
   for j in range(steps+1):
    if j%20==0 or j==steps:
     t=j*dt;I=D(r2*abs(u)**2);pred=I0*(1+sign*4*b*t)**2+8*E0*t*t
     errI=max(errI,abs(I-pred)/I0);errE=max(errE,abs(energy(u)-E)/abs(E));errM=max(errM,abs(D(abs(u)**2)-M0)/M0);peak=max(peak,float(np.max(abs(u)**2)));edge=max(edge,D(abs(u)**2*(r2>64))/M0)
    if j==steps:break
    u*=np.exp(1j*g*abs(u)**2*dt/2);u=ifft2(lin*fft2(u));u*=np.exp(1j*g*abs(u)**2*dt/2)
   print('run',N,name,sign,'I/I0',I/I0,'pred',pred/I0,'errI,E,M',errI,errE,errM,'peak',peak,'outer',edge,flush=True)
   assert errI<2e-4 and errE<.001 and errM<1e-10
print('ALL ASSERTIONS PASSED')
~~~

RESUME HERE: do not repeat chirp sweeps. Investigate if a physically justified scale-breaking term can select a dimensionless stable size independently of initial chirp and calibrated material parameters, or derive its dependence by variational scaling and an independent dynamical test. Distinguish spatial logarithmic scale from temporal spectral lines. Manager audit requested; no arithmetic emergence or substantial new fundamental discovery.
