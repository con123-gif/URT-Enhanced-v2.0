# P-U78 — local reciprocal elastic rotor: torque cancellation without stabilization
2026-12-05. P1/G1 OPEN; exact conservation identity CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; numerical model-specific finding. Manager handoff in this note. U77 commit 064269c73396a03720cf537c92e74fe0340d0775 read in full: global reciprocal rotor initially at rest acquired little speed, despite imposed rotation in U76 producing transient suppression. U75 matched linear growth comparison and U76 channel averaging cited in U77; not independently rerun here. Root AGENTS, first 65 lines of state/log/protocol/continuity, live BOARD tail M86, CI summary 47495940983 (prior commit 0d867e9 PASS only) reviewed. Lane AGENTS 404; historical P-Z62/SC80 not independently retrieved this run, no claim of priority over full archive. Independent physics lane, not a replacement native Cathedral operator or gating certificate.

Hypothesis: local reciprocal torque can generate large opposing angular speeds hidden by global averaging, and might reproduce prior imposed rotation detuning without an external drive. Test the first and second clauses separately. Same initial wave fields and spin kernel as U77, no arithmetic, zeta, RH or golden geometry encoded.

Dimensionless Hamiltonian on periodic square: laboratory modes z=(z0,z1,z2), m=(0,1,-1), q=sum m|z|². Local angle theta(x), momentum P(x), inertia density I, elastic propagation speed c. y=exp(-im theta)z, physical components psi=IFFT_internal(y), n=|psi|², rho=sum n, d=n-rho/3. H=mean[sum (|grad z|²/2+A|m||z|²)+u rho²/2+sum d(G*d)/2+P²/(2I)+I c²|grad theta|²/2]. G is real even screened Fourier multiplier as U77. Normalized units hbar=1; theta dimensionless, P action density, I action density times time, c length/time; all code uses reference units. Global symmetry theta->theta+alpha, z->exp(im alpha)z preserves H, and the exact conserved integrated charge is mean(P-q). More locally, the kick torque tau=-delta H/delta theta equals the interaction contribution to qdot by the same pointwise phase compensation (even though G is nonlocal). Then qdot=-div j_q+tau with j_q=sum m Im(conj(z)grad z), Pdot=I c² Laplacian(theta)+tau. Thus (P-q)dot=div(I c² grad theta+j_q). The continuum free rotor wave equation has speed c; the Schrodinger wave and screened interaction are not strictly causal relativistic fields. No full light cone claimed. In interaction subflow theta is fixed, physical n is fixed, so exact z phase kick and P increment q_new-q_old hold pointwise. Kinetic/gap and elastic rotor subflows commute and are exactly Fourier propagated. Symmetric composition. Integrated charge evaluated from independently propagated P and z (not reduced as U77); wave norm and energy evaluated independently. All zero-speed, zero-angle starts have precisely identical initial energy within kernel and seed. Infinite inertia is pinned theta=0, with P omitted, not a finite-I charge test.

Results: 30 accepted integrations including refinements and alternate kernels. Initial run rejected seed31 I=.01 c=2 dt=.0125 with energy deviation .04163875 (norm and charge near machine precision); smaller dt accepted without changing tolerances. A subsequent batch timed out after 11 accepted rows, remaining two random controls completed separately. First preflight invocation used incorrect connector field, corrected. Numerical experiment executed local container Python/NumPy. No new CI certificate registered in independent RH lane; code embedded for exact replay. Main T=14, L=32, N=32, dt=.0125 except noted. D=final total density standard deviation, V=final unsigned body-frame component plaquette winding count, r=max sampled spatial RMS angular speed, n=max sampled absolute mean angular speed, p=max sampled pointwise absolute speed, f=median over samples of absolute mean speed / RMS speed, R=max sampled rotor energy. Samples every .25; no all-time bound inferred. E0 given by seed .750040202/.750035353/.750032925.

seed I c D V r n p f R
17 inf 0 .9721282 48 0 0 0 0 0
17 .1 .5 1.133395 64 .6380953 .04411931 2.663765 .022487 .05537707
17 .1 2 .9451309 32 .368879 .01604677 1.302037 .0248954 .01912744
17 .1 8 .9684757 48 .1047598 .01388642 .4095306 .0992498 .002519149
17 .01 2 1.115009 44 1.407093 .05676095 11.93275 .0217829 .04473481
23 inf 0 1.122785 64 0 0 0 0 0
23 .1 .5 1.185257 64 .6559174 .030109 4.195663 .0263759 .05140733
23 .1 2 1.138848 52 .3773912 .0216599 1.361547 .0249756 .02106134
23 .1 8 1.121662 64 .1192007 .0293879 .4161751 .0823265 .003230033
23 .01 2 1.174878 94 1.500031 .1021506 8.925667 .0317732 .04470222
31 inf 0 1.105631 38 0 0 0 0 0
31 .1 .5 1.310229 66 .6554813 .03242431 3.301424 .0204207 .05118366
31 .1 2 1.120569 46 .3917341 .02261999 1.801507 .0316489 .02195169
31 .1 8 1.104736 44 .1310482 .02290424 .5074743 .122688 .003129696
31 .01 2 1.328638 88 1.527263 .1304043 10.82829 .0258385 .04327224 (dt=.00625)

Local RMS can exceed global U77 speed substantially, and local peaks reach previously imposed detuning speed. Median signed-average fraction only 2.1–3.2% for I=.01,c=2; local rotations largely cancel. However D increases by 14.70%,4.64%,20.17% versus pinned for those seeds. I=.1,c=.5 increases D by 16.59%,5.56%,18.50%; c=2 gives mixed signs (-2.78%,+1.43%,+1.35%); c=8 changes D by <.38%. High local peak speed is not sustained spatially uniform detuning. This does NOT establish that coherence is the unique causal variable or a universal stability mechanism.

Refinement receipts (seed17 unless noted), same D,V,r,n,p,f,R conventions:
N32 dt=.00625 I=.1 c=.5: 1.133526 64 .6385245 .04401142 2.660684 .0224813 .05540627 err=1.162e-5
dt=.003125: 1.133558 64 .638648 .04397821 2.65991 .0224799 .05541462 err=2.911e-6
dt=.0015625: 1.133566 64 .6386797 .04396954 2.659716 .0224796 .05541676 err=7.281e-7
seed31 N32 dt=.003125 I=.01 c=2: 1.328708 88 1.530631 .139306 10.84634 .0262455 .04332343 err=6.579e-6 (dt=.00625 err=3.113e-5)
N64 dt=.00625 pinned: .9735396 50 0 0 0 0 0 err=8.625e-6
N64 dt=.00625 I=.1 c=2: .9450026 42 .3634547 .01100786 1.436274 .0210366 .01795137 err=9.133e-6
N64 dt=.00625 I=.01 c=2: 1.092195 74 1.120591 .06850317 8.309526 .0272085 .03613995 err=1.408e-5
N32 dt=.00625 I=.1 c=2: .9452305 32 .369037 .01603213 1.301988 .0248763 .01913505 err=9.199e-6
N32 dt=.00625 I=.01 c=2: 1.115112 48 1.399671 .06359479 11.62078 .0210457 .04461504 err=1.809e-5
Spatial refinement preserves worsening at low inertia but not exact local peak or vortex count. Temporal refinement gives ~4x energy convergence on tested ordinary steps. Max accepted normalized energy deviation 7.265e-5; charge residual <=9.85e-15; every accepted run mass <1e-9. No interval certification.

Controls seed17 N32 dt=.00625 c=2 for finite I:
power pinned D=2.58742e-5 V=0; I=.1 D=2.587408e-5 V=0 r=7.542093e-5 peak=.000313221; I=.01 D=2.587302e-5 V=0 r=.0007542435 peak=.003130677. E0=.75007808.
random pinned D=1.567182 V=200; I=.1 D=1.59726 V=198 r=.5274171 peak=2.076524 f=.0345552; I=.01 D=1.729002 V=186 r=1.645892 peak=7.887923 f=.0241124. E0=.750038259.
Alternative kernels not matched growth/energy across families, identical starting energy within family. Random control also shows local cancellation, so not arithmetic evidence.

Replay (save as u78.py; OPENBLAS_NUM_THREADS=1 python u78.py). Final runner skips rejected coarse seed31 run; separate failure reproduction listed below. This is the executed function, consolidated runner reproduces all 30 accepted runs:
~~~python
import numpy as np
L=32.; u=1.5; A=1.2; m=np.array([0,1,-1])[:,None,None]
def run(N,dt,seed,I,c,T=14.,kind='screen'):
 k=2*np.pi*np.fft.fftfreq(N,d=L/N); k2=k[:,None]**2+k[None,:]**2; e=k2/2
 G=3*(2.2/(1+4*k2)-1.8/(1+.25*k2))
 if kind=='power':G=1.2/(1+k2)-3*k2/(1+k2)**2
 if kind=='random':
  rng=np.random.default_rng(951);v,idx=np.unique(np.round(k2,10),return_inverse=True);g=3*(2.2/(1+4*v)-1.8/(1+.25*v));sel=(v>0)&(v<9);g[sel]=rng.permutation(g[sel]);G=g[idx].reshape(N,N)
 rng=np.random.default_rng(seed);x=np.arange(N)*L/N;X,Y=np.meshgrid(x,x,indexing='ij');p=np.zeros((3,N,N),complex)
 for a in range(3):
  for i in range(-5,6):
   for j in range(-5,6):
    if 0<i*i+j*j<=25:p[a]+=(rng.normal()+1j*rng.normal())*np.exp(2j*np.pi*(i*X+j*Y)/L)
 p*=.005/np.sqrt(np.mean(abs(p)**2));p-=p.mean(axis=0);p+=1/np.sqrt(3);p/=np.sqrt(np.mean(np.sum(abs(p)**2,axis=0)))
 z=np.fft.fft(p,axis=0,norm='ortho');theta=np.zeros((N,N));P=theta.copy();gap=A*abs(m);h=np.exp(-1j*(e+gap)*dt)
 w=c*np.sqrt(k2);co=np.cos(w*dt);si=dt*np.sinc(w*dt/np.pi)
 def q(z):return np.sum(m*abs(z)**2,axis=0)
 def conv(a):return np.fft.ifft2(G*np.fft.fft2(a)).real
 def kick(z,theta,P,t):
  y=z*np.exp(-1j*m*theta);p=np.fft.ifft(y,axis=0,norm='ortho');n=abs(p)**2;rho=n.sum(axis=0);V=conv(n-rho/3)
  zn=np.fft.fft(p*np.exp(-1j*t*(u*rho+V)),axis=0,norm='ortho')*np.exp(1j*m*theta)
  if np.isfinite(I):P=P+q(zn)-q(z)
  return zn,P
 def obs():
  y=z*np.exp(-1j*m*theta);p=np.fft.ifft(y,axis=0,norm='ortho');n=abs(p)**2;rho=n.sum(axis=0);d=n-rho/3;F=np.fft.fft2(z);H=np.sum((e+gap)*abs(F)**2)/N**4+np.mean(u*rho**2/2)+np.mean(np.sum(d*conv(d),axis=0))/2
  R=0 if not np.isfinite(I) else np.mean(P**2)/(2*I)+I*c*c*np.sum(k2*abs(np.fft.fft2(theta))**2)/(2*N**4)
  return H+R,rho.mean(),np.mean(P-q(z)),rho.std(),R
 E0,M0,J0,*_=obs();err=mass=charge=0.;rms=net=peak=Rmax=0.;v=0;cancel=[]
 for i in range(round(T/dt)):
  z,P=kick(z,theta,P,dt/2)
  z=np.fft.ifft2(h*np.fft.fft2(z))
  if np.isfinite(I):
   f=np.fft.fft2(theta);g=np.fft.fft2(P);theta=np.fft.ifft2(co*f+si*g/I).real;P=np.fft.ifft2(co*g-I*w*w*si*f).real
  z,P=kick(z,theta,P,dt/2)
  if (i+1)%round(.25/dt)==0:
   E,M,J,D,R=obs();err=max(err,abs(E-E0)/max(1,abs(E0)));mass=max(mass,abs(M-M0));charge=max(charge,abs(J-J0)) if np.isfinite(I) else 0.;Rmax=max(Rmax,R)
   if np.isfinite(I):
    speed=P/I;rms=max(rms,np.sqrt(np.mean(speed**2)));net=max(net,abs(speed.mean()));peak=max(peak,np.max(abs(speed)))
    if np.sqrt(np.mean(speed**2))>1e-10:cancel.append(abs(speed.mean())/np.sqrt(np.mean(speed**2)))
   p=np.fft.ifft(z*np.exp(-1j*m*theta),axis=0,norm='ortho');a=np.angle(np.roll(p,-1,axis=1)*p.conj());b=np.angle(np.roll(p,-1,axis=2)*p.conj());v=int(abs(np.rint((a+np.roll(b,-1,axis=1)-np.roll(a,-1,axis=2)-b)/(2*np.pi))).sum())
 assert mass<1e-9 and charge<1e-9 and err<.002,(err,mass,charge)
 print(f'{kind} {seed} {N} {dt} {I} {c} E {E0:.9g} D {D:.7g} V {v} rms {rms:.7g} net {net:.7g} peak {peak:.7g} cancel {np.median(cancel) if cancel else 0:.6g} Rmax {Rmax:.7g} err {err:.4g} Jerr {charge:.3g}',flush=True)
if __name__=='__main__':
 for seed in [17,23,31]:
  for I,c in [(np.inf,0),(.1,.5),(.1,2),(.1,8),(.01,2)]:
   run(32,.00625 if seed==31 and I==.01 else .0125,seed,I,c)
 for dt in [.00625,.003125,.0015625]:run(32,dt,17,.1,.5)
 run(32,.003125,31,.01,2)
 for I,c in [(np.inf,0),(.1,2),(.01,2)]:run(64,.00625,17,I,c)
 for I,c in [(.1,2),(.01,2)]:run(32,.00625,17,I,c)
 for kind in ['power','random']:
  for I,c in [(np.inf,0),(.1,2),(.01,2)]:run(32,.00625,17,I,c,kind=kind)
~~~
Rejected run reproduction: run(32,.0125,31,.01,2).

Manager handoff: local counter-rotation resolves part of global torque-cancellation question, but large peaks are not sufficient for stabilization in this tested model; random controls also cancel. Next isolate coherence as a discriminator using phase correlation of the actual nonlinear mixing term (including nonlocal phase factors) and local rotation spectra, not maxima; compare equal initial rotor-energy preparations with coherent and incoherent rotation, distinguish spatial coherence from time-dependent phase dephasing. This run did not directly measure torque spectrum or arithmetic spectrum, golden tunnel, or spontaneous logarithmic spiral pitch. No full causal physical system; parameters chosen for sensitivity, periodic finite box, few seeds and one random kernel, initial mode 0 imposed, body-frame winding counts not lab vortex counts, potential aliasing at low inertia, not all controls growth matched. No substantial new fundamental discovery or decisive general falsification. Independent audit pending. No notification; schedules and prior evidence unchanged.
