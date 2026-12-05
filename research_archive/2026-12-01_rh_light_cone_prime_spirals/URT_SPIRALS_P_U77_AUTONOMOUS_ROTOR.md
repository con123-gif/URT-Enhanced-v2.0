# P-U77 — autonomous reciprocal rotor does not reproduce imposed detuning
2026-12-05; P1/G1 OPEN; scoped Hamiltonian identity CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, numerical result model-specific. Independent RH physics lane. Prior ledger: U76 08e2c3a1b7d211a3c058de3345495b9ba3d29a66 derived the exact 3d mixing harmonic and observed imposed high-frequency suppression but native-magnitude transient failure; U75 7dd1cccff76d95b342ece97068020e350871f794 fixed linear growth contrast; U72 231438c3a97d3bdf545cd5fc5950ada054dec1af counterflow minimum-energy obstruction. Read U76 exact commit, root AGENTS, opening 65 lines of state/log/protocol/continuity, live manager BOARD tail M85 (screened reciprocal nonlocal index relative rotation), CI summary 47491121713 f8b6ca7 PASS for prior checks only. Default-branch keyword search found SC80 dynamic mediator action budget (three-wave conversion), P-Z62 dynamic scalar mediator (local charge/attraction), P-Z63 broadband mediator; excerpts not the same rotor model. Full historical records and lane-local AGENTS not recovered (latter 404). No native Cathedral operator substituted, no native gate edits.

Hypothesis: a reciprocal mechanical angle with its own finite inertia can acquire rotation from nonlinear wave torque, then self-detune the mixing harmonic and suppress density breakdown, without prescribed frequency. Use same U76 dimensionless three-component periodic 2D wave and kernel. No primes, zeta, golden pitch or RH amplitude input. New inertia I chosen for sensitivity study, not a derived universal parameter.

Analytic construction: let z be laboratory internal modes, m=(0,1,-1), Q=mean sum m|z|², a=z1 conj(z0)+z0 conj(z2), b=z2 conj(z1), C=mean conj(a)(G*b). The unrotated wave energy H_w is U76 with d=0. Introduce angle theta and canonical momentum p; H=H_w(R(theta)z)+p²/(2I), R=exp(-im theta). The terms except mixing C are rotation invariant, while C transforms to exp(3i theta)C. Thus pdot=-dH/dtheta=2 Im(exp(3i theta)C)=Qdot. The exact conserved charge is J=p-Q, not Q separately. In body modes y=R(theta)z, theta_dot=(J+Q)/I. Reduced Hamiltonian H_red=H_w(y)+(J+Q(y))²/(2I); its derivative generates the extra gap m(J+Q)/I. This is an autonomous Hamiltonian, not externally maintained rotation. At fixed J initial p=0 means J=-Q0, exactly the same initial energy across all I for each seed and no initial drive. Since Q is quadratic in small spin perturbations about pure mode 0, the added energy is fourth order near the exactly symmetric p=0 preparation (with perturbed Q0 it remains of fourth order in common initial perturbation scale), hence does not change the unperturbed linear instability. Component conjugate-index exchange y1↔y2 leaves H_w invariant (a+b conjugates, G real even); on exactly exchange-symmetric initial data p=Q=J=0 and the deterministic equations preserve Q=p=0. Thus spontaneous rotation from exact symmetric initial data is not forced by conservation. Perturbed states may rotate. At fixed norm on a finite grid H_w is bounded below, so |d|<=sqrt(2(E-H_min)/I); energy permits but does not select high speed. Global rotor couples to spatially averaged torque, not a causal local mediator. Units hbar=1, normalized action per area, I has reciprocal energy units, d is energy/frequency.

Experiment: 25 accepted simulations, T=14, periodic box L=32, same exact U76 initial fields and screened interaction. 12 rest-start main runs (3 seeds x 4 I including frozen infinite-inertia), 3 spatial refinements, 2 timestep refinements, 6 alternate-kernel controls (stable rational power-law and one random radial-bin permutation), 2 seeded positive-speed controls. Split: exact nonlinear wave kick, exact kinetic/internal gap + rotor Hamiltonian kick (Q constant during this substep), symmetric composition. Rotor angle integrated at each central step. J is enforced by exact symmetry reduction, not an independent numerical conservation test; wave norm and total reduced energy independently evaluated. Torque verified by central numerical differentiation of the wave kick. Vortex winding counted in body-frame component fields, unsigned summed count, with neutrality checked; not directly a laboratory component vortex count. All programmed assertions passed. Initial tool invocation rejected unsupported streaming argument, actual container Python/NumPy run exited 0. No failed scientific acceptance run.

Main results (seed,I, final density RMS, final vortex count, peak sampled speed, integrated angle):
17,inf,.9721282,48,0,0
17,1,.9721176,48,.003087506,-.00005454043
17,.1,.9722025,46,.01329473,.00002109202
17,.01,.9731337,48,.04160193,.007796315
23,inf,1.122785,64,0,0
23,1,1.122769,64,.00332403,-.001581442
23,.1,1.122603,64,.01634221,-.006547413
23,.01,1.121516,64,.05696343,-.01875542
31,inf,1.105631,38,0,0
31,1,1.105866,36,.005564042,.003660479
31,.1,1.106714,34,.02982918,.01368359
31,.01,1.109126,40,.06401813,.009129237
Maximum initial energy across I agrees to printed precision (seed17 .750040202; 23 .750035353; 31 .750032925); equality follows directly from p0=0. In all nine finite-I rest-start screened runs, final RMS changes by <=0.32% relative to its pinned control, and peak sampled d is <=.0641, far below imposed d=4.8/9.6 that suppressed U76 early dynamics. At I=.01 the peak Q changes are .0004160/.0005696/.0006402 vs pinned .0036059/.0038557/.0064685; thus reduced imbalance is not evidence of suppression. Integrated net angle is <.019 rad in all rest-start screened runs (at listed main resolution). Max sampled rotor energies <=4.45e-5. No persistent fast rotation selected.
N64 seed17 I=inf/.1/.01: final D=.9734412/.9734998/.9744822, counts 50/50/52, peak d=0/.0101313/.04042557, net angle=0/.005751613/.01541851. N32 dt=.00625 I=.1/.01: D=.9723028/.9732351, counts 46/48, peak d=.01329969/.04171369; energy errors 8.628e-6/8.612e-6 versus 3.451e-5/3.442e-5 (~4-fold). No claim of converged exact vortex counts.
Power control all I D=2.587438e-5, zero vortices, peak d <=2.842e-6; random kernel I=inf/.1/.01 D=1.567086/1.583914/1.615302, counts 200/222/214, peak d=0/.04223577/.3771304; no suppression. Alternative kernels not energy/growth matched with screened, but inertia controls exactly initial-energy matched within family.
Seeded rotor initial d0=1.2 I=.1/.01: D=.7951212/.8481609, counts 28/36, peak d=1.200006/2.160142, net angle=10.90913/6.955316. Initial energies .822040202/.757240202 are deliberately larger, not matched to unseeded runs. Seeded rotation can affect waves but is not spontaneous. Max normalized energy deviation overall .0003403 (seeded); unseeded max .00007113; all norm errors <1e-9, max torque residual 6.376e-10. Samples every .25 time units; peak speed not all-time maximum and sampled mean speed may differ from angle/T. No continuous-time bound on observed peak inferred.

Exact executed code, save as u77.py and run OPENBLAS_NUM_THREADS=1 python u77.py:
~~~python
import numpy as np
L=32.; u=1.5; A=1.2; m=np.array([0,1,-1])[:,None,None]
def run(N,dt,seed,I,T=14.,kind='screen',d0=0.):
 k=2*np.pi*np.fft.fftfreq(N,d=L/N); e=(k[:,None]**2+k[None,:]**2)/2; k2=2*e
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
 z=np.fft.fft(p,axis=0,norm='ortho');gap=A*abs(m); h=np.exp(-1j*(e+gap)*dt)
 def Q(z):return float(np.mean(np.sum(m*abs(z)**2,axis=0)))
 q0=Q(z);J=(I*d0 if np.isfinite(I) else 0)-q0
 def speed(q):return (J+q)/I if np.isfinite(I) else d0
 def conv(a):return np.fft.ifft2(G*np.fft.fft2(a))
 def kick(z,t):
  p=np.fft.ifft(z,axis=0,norm='ortho');n=abs(p)**2;rho=n.sum(axis=0);V=conv(n-rho/3).real
  return np.fft.fft(p*np.exp(-1j*t*(u*rho+V)),axis=0,norm='ortho')
 def obs(z):
  p=np.fft.ifft(z,axis=0,norm='ortho');n=abs(p)**2;rho=n.sum(axis=0);q=Q(z);a=z[1]*z[0].conj()+z[0]*z[2].conj();b=z[2]*z[1].conj();C=np.mean(a.conj()*conv(b));F=np.fft.fft2(z);H=np.sum((e+gap)*abs(F)**2)/N**4+np.mean(u*rho**2/2)+np.mean((a+b).conj()*conv(a+b)).real/3
  Er=.5*I*speed(q)**2 if np.isfinite(I) else d0*q
  return H+Er,q,rho.mean(),rho.std(),2*C.imag,Er
 E0,_,M0,*_=obs(z);err=mass=tor=0.;ds=[];qs=[];dens=[];ers=[];angles=0.;vs=[]
 for i in range(round(T/dt)):
  z=kick(z,dt/2);d=speed(Q(z));angles+=dt*d;z=np.fft.ifft2(h*np.fft.fft2(z))*np.exp(-1j*m*d*dt);z=kick(z,dt/2)
  if (i+1)%round(.25/dt)==0:
   E,q,M,D,C,Er=obs(z);err=max(err,abs(E-E0)/max(1,abs(E0)));mass=max(mass,abs(M-M0));ds.append(speed(q));qs.append(q-q0);dens.append(D);ers.append(Er)
   p=np.fft.ifft(z,axis=0,norm='ortho');a=np.angle(np.roll(p,-1,axis=1)*p.conj());b=np.angle(np.roll(p,-1,axis=2)*p.conj());w=np.rint((a+np.roll(b,-1,axis=1)-np.roll(a,-1,axis=2)-b)/(2*np.pi)).astype(int);assert np.all(w.sum(axis=(1,2))==0);vs.append(int(abs(w).sum()))
 delta=1e-5;tor=abs((Q(kick(z,delta))-Q(kick(z,-delta)))/(2*delta)-obs(z)[4]);assert mass<1e-9 and err<.002 and tor<1e-7,(err,mass,tor)
 ds=np.array(ds);print(f'{kind} {seed} {N} {dt} {I} {d0} {E0:.9g} D {dens[-1]:.7g} V {vs[-1]} peakV {max(vs)} dmax {max(abs(ds)):.7g} dmean {ds.mean():.7g} dRMS {np.sqrt(np.mean(ds**2)):.7g} angle {angles:.7g} Qmax {max(abs(np.array(qs))):.7g} Ermax {max(ers):.7g} err {err:.4g} torque {tor:.4g}',flush=True)
if __name__=='__main__':
 for seed in [17,23,31]:
  for I in [np.inf,1.,.1,.01]:run(32,.0125,seed,I)
 for I in [np.inf,.1,.01]:run(64,.0125,17,I)
 for I in [.1,.01]:run(32,.00625,17,I)
 for kind in ['power','random']:
  for I in [np.inf,.1,.01]:run(32,.0125,17,I,kind=kind)
 for I in [.1,.01]:run(32,.0125,17,I,d0=1.2)
~~~

Manager handoff: exact reciprocal global rotor construction and energy-matched controls negate the expectation that simply adding conserved backreaction selects the imposed high rotation rate in this tested preparation. Global torque cancellation may explain small net drive; next step replace global angle by a local elastic rotor field with finite propagation speed and independently conserved integrated charge, measure spatial torque spectrum, local vs global rotation, and wave energy transfer with same zero-speed starts; check P-Z62/SC80 scopes first. No inference of general absence of spontaneous rotation; arbitrary inertia/interaction parameters, finite periodic duration, few seeds and one random kernel, global nonlocal mediator, body-frame vortex counts, no direct golden tunnel or logarithmic frequency detection. No physical discovery or decisive broader falsification; independent audit pending. No notification; prior evidence and schedules unchanged.
