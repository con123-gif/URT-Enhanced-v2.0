# I128 — resonant slow energy spectrum and escaping spectral moment (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical derivation; manager audit pending. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 05e57ffc41cb5be802814323de4ff144f209c35e, I127 9c4d121c62a7471471b0bb0f33f09dc8a06063d2, manuscript d75939ea63352bc3e8531fcbda3599cd3e9e355e, obligations 491fae9ab370a5603806a90b55ed210952d9498a, parent 01e50056c413ad25ff3a0daad79d52b1199612a5. Root CI b4b2d711 PASS at ce0e9aa, unrelated to I128. M129 accepts I127 and assigns stationary spectrum; I124 stationary derivative moments, I122 separatrix spectra, I123 isolated pulses and I127 grazing windows are distinct predecessors. Board and manuscript searched for rotating-frame/slow spectral terminology; no direct duplicate found in inspected material. Earlier full transcripts and auxiliary archives not exhaustively recovered. No priority claim; conventional averaging and spectral theory.

## Autonomous physical model and exact two-scale discriminator

Use I124 product-area stationary ensemble on two unit Bloch spheres a=(x,y,z), b=(u,v,w). Specialize L=0 and receiver nonlinearity zero, h=-x-(1+e d)u+e z w, e>0, fixed finite dimensionless detuning d. This is a deliberate near-resonance preparation family, not a spontaneously selected frequency relation. Both spin norms and h conserved; gradient cross spin convention. Physical reference energy E0, action S, tau=E0 t/S. Bare receiver energy -E0(1+e d)u. Independent measurements of uncoupled precession rates and interaction set e and d; no arithmetic amplitudes or fitted constants.

Remove common rotation about negative x through angle tau and set slow time s=e tau. In rotating coordinates z_lab=z cos(s/e)-y sin(s/e), w_lab=w cos(s/e)-v sin(s/e). Slow time Hamiltonian is time-periodic k_e(s)=-d u+z_lab w_lab. Average over the common angle: kbar=-d u+(z w+y v)/2. The averaged system is autonomous, preserves both norms, kbar and x+u (simultaneous rotations about x). Its receiver derivative is u_s=(y w-z v)/2. For every fixed finite slow-time interval, full rotating coordinates converge uniformly in initial states to averaged solutions with O(e) error. Proof: smooth vector fields on compact product spheres; write zero-mean oscillatory part as angle derivative of a bounded smooth periodic primitive. Integrate along full solution by parts to gain e, since its slow velocity is uniformly bounded for fixed d, then use Lipschitz estimate and Gronwall. Works also backward in time; constant can grow with interval length. No infinite-time orbit approximation or mixing claim.

Under invariant normalized product area the centered observable u has variance 1/3. Let mu_e be its stationary physical-model spectral measure in slow angular frequency, i.e. covariance E[u(s/e)u(0)] in original tau dynamics equals integral exp(i nu s) dmu_e(nu). Rotating about x does not change u. Let mu_bar be the corresponding stationary measure of averaged dynamics. Uniform finite-interval convergence gives convergence of every covariance value, and continuity at zero plus equal mass 1/3 gives weak convergence by the characteristic-function continuity theorem. This is an actual spectral measure statement, not identifying FFT bins with intrinsic lines.

Exact distinction: for every e>0, full slow derivative u_s=-z_lab v_lab, so integral nu^2 dmu_e=1/9. In the averaged flow E[(y w-z v)^2]/4=1/18 because independent uniform spins have coordinate variances 1/3 and zero cross covariance. Hence integral nu^2 dmu_bar=1/18. These spectral moment identities follow by stationary differentiability in L2 (Hamiltonian flow unitary on invariant measure). In particular mu_bar cannot be supported only at zero. Weak convergence does NOT preserve unbounded second moments: exactly half the full slow derivative spectral weight escapes to arbitrarily high slow frequencies in the ordered limits. More precisely at R tending to infinity through continuity radii of mu_bar, lim_R lim_e->0 integral_|nu|>R nu^2 dmu_e=1/18. For each such fixed R the bounded truncated moment converges by weak convergence; subtract from total. No assertion that all escaping weight occupies a particular sharp line, or that a unique decay exponent or arithmetic spectrum follows. In physical angular frequency the slow scale is e E0/S; actual receiver energy spectrum multiplies by E0^2(1+e d)^2. Bare work variance is E0^4(1+e d)^2 e^2/(9 S^2); the ordered low-frequency fraction tends to one half. Exactly uncoupled model has constant u and zero work. The noncommuting long-time and weak-coupling limits invalidate using the vanishing instantaneous coupling alone to rule out slow energy redistribution.

Physical test: prepare independent uniform spin orientations, calibrate source/receiver frequencies and e, tune detuning to e d, record receiver energy on slow-duration T S/(e E0). Compare stationary covariances in scaled time, and low-pass work variance relative to total as the bandwidth R e E0/S grows in scaled units only after taking weak coupling. Use off-resonant controls and inverse-power/random detuning selections, zero coupling, monitor total energy and both norms. Receiver energy and work should ideally be independently measured. Finite coherence time, imperfect isotropy, detuning calibration, damping and limited dynamic range constrain experiment. This result is a generic resonance mechanism, not an independently generated prime-log hierarchy, new fundamental law, or broad RH falsification.

## Local executed certificate

Python/NumPy container /tmp/i128.py, exit 0. 14 vectorized RK4 runs of 1024 trajectories each (3 averaged, 9 full, 2 refinement reruns), same initial sample, slow duration 16. Explicit time-dependent rotating-frame full equations, not a reduced-model simulation mislabeled full. Controls d=0, 2^(-1.5), seeded random d=.6418858930394484. These are scalar detuning controls, not power-law or random networks. Selected e=.125,.0625,.03125. RMS receiver coordinate differences from averaged solution across all recorded times respectively: resonance .04237112,.02130346,.01067524; inverse-power .04532766,.02446240,.01235030; random .02833028,.01445966,.00731256. Maximum covariance difference across all runs .00160369; at smallest e .00047223. Mean per-trajectory AC receiver variance at averaged/full smallest e: resonance .16541819/.16542867, inverse-power .11329435/.11326116, random .07067951/.07066304. Max sampled absolute energy discrepancy 5.5797441e-7, squared norm error 3.9785964e-7, resonance covariance timestep refinement 2.24216492e-8. All programmed assertions passed. No full spectral-moment escape measured numerically; that statement is analytical. Covariances and finite-window AC measured, not spectral atoms or bandwidth limit. One shared seeded sample, finite times, chosen near-resonant detuning scaling, one numerical solver and one refinement profile, no independently executed CI or lab. No actual off-resonant fixed mismatch simulation this run; proposed experimental control only. No novelty or fundamental-law claim.

Executed replay:
~~~python
import numpy as np
rng=np.random.default_rng(128); N=1024
s0=rng.normal(size=(N,2,3));s0/=np.linalg.norm(s0,axis=2,keepdims=True);s0=s0.reshape(N,6)
def run(e,d,dt,T=16):
 def rhs(t,a):
  x,y,z,u,v,w=a.T
  if e==0:
   A=np.stack((np.zeros(N),v/2,w/2),axis=1); B=np.stack((np.full(N,-d),y/2,z/2),axis=1)
  else:
   c=np.cos(t/e);s=np.sin(t/e); zl=z*c-y*s;wl=w*c-v*s
   A=np.stack((np.zeros(N),-s*wl,c*wl),axis=1);B=np.stack((np.full(N,-d),-s*zl,c*zl),axis=1)
  return np.concatenate((np.cross(A,a[:,:3]),np.cross(B,a[:,3:])),axis=1)
 def energy(t,a):
  x,y,z,u,v,w=a.T
  if e==0:return -d*u+(y*v+z*w)/2
  c=np.cos(t/e);s=np.sin(t/e);return -x-(1+e*d)*u+e*(z*c-y*s)*(w*c-v*s)
 a=s0.copy();E=energy(0,a);K=round(T/dt);dt=T/K; stride=round(.125/dt);assert K%stride==0
 rec=[];err=norm=0.
 for i in range(K+1):
  t=i*dt
  if i%stride==0:
   rec.append(a[:,3].copy());err=max(err,np.max(abs(energy(t,a)-E)));norm=max(norm,np.max(abs((a.reshape(N,2,3)**2).sum(2)-1)))
  if i==K:break
  k=rhs(t,a);l=rhs(t+dt/2,a+dt*k/2);m=rhs(t+dt/2,a+dt*l/2);n=rhs(t+dt,a+dt*m);a+=dt*(k+2*l+2*m+n)/6
 rec=np.array(rec);cov=(rec*s0[:,3]).mean(axis=1);disp=np.sqrt(np.mean((rec-rec[0])**2));assert err<3e-5 and norm<3e-5
 ac=np.mean(np.var(rec[:-1],axis=0));return rec,cov,ac,err,norm,disp
for name,d in [('resonant',0.),('inverse_power',2**(-1.5)),('random',rng.uniform(.5,1.5))]:
 avg=run(0,d,.015625);print(name,d,'avg AC,energy,norm,disp',avg[2:],flush=True);errs=[]
 for e in [.125,.0625,.03125]:
  a=run(e,d,e/8);err=np.sqrt(np.mean((a[0]-avg[0])**2));cov=np.max(abs(a[1]-avg[1]));errs.append(err); print('e',e,'rms state',err,'cov',cov,'AC',a[2],'energy',a[3],'norm',a[4],flush=True)
 assert errs[-1]<errs[0]*.6 and abs(a[2]-avg[2])<.02
 if name=='resonant':
  b=run(.0625,d,.0625/16);c=run(.0625,d,.0625/8);ref=np.max(abs(b[1]-c[1]));print('ref covariance',ref,flush=True);assert ref<.002
print('all assertions passed')
~~~

RESUME HERE: manager independently audit rotating-frame signs, finite-time uniform averaging, stationary characteristic-function convergence, moment escape and units. I107 pending. Next distinct test if assigned: fixed nonzero physical detuning (not scaled with e) and independent filtered receiver-work observable at matched physical bandwidth, to separate the deliberately tuned resonance from generic dynamics. Do not repeat grazing or derivative-only moment sweeps. No new fundamental discovery or decisive broad falsification. No notification; protected files and schedules unchanged.
