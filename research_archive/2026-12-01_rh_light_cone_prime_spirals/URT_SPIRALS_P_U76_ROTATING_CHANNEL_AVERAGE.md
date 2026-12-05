# P-U76 — rotation detunes nonlinear mixing; native chiral suppression is transient
2026-12-05. P1/G1 OPEN. Scoped internal analytic result and executed computational experiment, not physical identification. Prior work: P-U75 7dd1cccff76d95b342ece97068020e350871f794, exact same growth spectrum but chiral preparation suppresses vortices at T=10; P-U74 fedd44d38b2b87547afabab24bdc62639bf38273 radial phase frustration; manager BOARD M84 latest read, assigns screened reciprocal nonlocal index/relative rotation. Read root AGENTS, opening 60 lines of state/log/protocol/continuity and CI summary (run 47486206592, 58b4478, prior PASS only). This is separate independent RH lane, no native Cathedral gate changes; full auxiliary/historical retrieval incomplete. Lane-local AGENTS absent (404).

Hypothesis: phase rotation at fixed instability growth detunes the nonlinear internal mixing channel that transfers energy into density fluctuations; an approximately conserved internal mode imbalance should emerge at high rotation rate. Test without inserting primes, zeta, phi or spiral pitch. Same dimensionless periodic 2D wave model and screened kernel as U75. In internal Fourier basis z=(z0,z1,z2), component amplitudes p=IFFT_internal(z) with unitary normalization, m=(0,1,-1); kinetic epsilon=k²/2, internal energies A|m|+dm, A=1.2, d variable. H density contains u rho²/2, u=1.5. Coupling Hermitian; arbitrary d corresponds to complex reciprocal-conjugate hopping, NOT necessarily time-reversal invariant or the original real triangle. Original compatible half-J corresponds to d=0 and original chiral J to d=-1.2 after phase redefinition and global energy shift (conjugate branch opposite sign). For |d|>A uniform z0 preparation is not the lowest internal eigenstate; these are deliberately excited preparations, not spontaneous ground-state selection. Norm and H conserved; screening instantaneous as before. d and A carry energy units (hbar=1), rates d/hbar in physical units. Fixed linear growth because spin pair frequencies d±sqrt((epsilon+A)(epsilon+A+2G/3)); density branch unchanged. No fitted arithmetic.

Exact mechanism: write a=z1 conj(z0)+z0 conj(z2), b=z2 conj(z1), rho=sum |zq|². For w=exp(2pi i/3), component densities n_j=[rho+2Re(w^j(a+b))]/3. Spin interaction H_s=(1/3) mean[(a+b)* G*(a+b)], G real even convolution. Under R(theta)=exp(-i theta m), a transforms as e^-i theta, b as e^2i theta. Thus only the cross term oscillates at 3d in the interaction frame; C=mean[conj(a) (G*b)]. H_s=H_s_avg+2Re(C)/3 and H_s_avg=mean[conj(a)(G*a)+conj(b)(G*b)]/3. Define Q=mean sum m|zq|². Its exact torque is Qdot=2 Im C (the linear and density energies commute with Q). Average over theta=0,2pi/9,4pi/9 exactly removes this harmonic. Averaged autonomous Hamiltonian has continuous internal U(1) symmetry and exactly conserves Q, while full H has only the discrete rotational invariance in general. This is an independently derived mechanism and a testable selection rule, not an RH criterion. At finite spatial discretization on bounded norm sphere the rotating-frame ODE has bounded smooth coefficients; finite-time averaging as |d| grows follows by integration by parts of oscillatory vector fields and Gronwall, with constants depending on discretization, kernel and observation time. No uniform continuum or infinite-time bound claimed. No claim of novelty of standard rotating-wave approximation.

Executed 34 simulations: first script 15 screened 3 seeds (four d + averaged each), 3 joint refinements, one averaged timestep refinement, 4 control runs =23; supplemental 4 timestep/sign runs + 3 spatial refinements + 4 extended-time runs =11; total 34. All passed energy/norm/torque/neutrality assertions. Numerical scheme: exact linear propagator and exact component phase kicks, symmetric five-stage composition for averaged nonlinear flow (second order, not exact average dynamics at finite dt). Torque independent central derivative under actual component kick agrees with analytic expression to <=7.992e-12 in all runs. Energy normalized by max(1,|E0|); maximum error .00077856866 (random kernel fast rotation), mass error <1e-9 by assertion. Averaged Q drift <7.789e-7 over all runs and ~fourfold reduction with timestep halving at seed17 (3.65981e-7 -> 9.14959e-8). Finite-sampling max Q is not all-time max. Discrete Fourier collocation with possible aliasing, separate refinement tested.

Main T=10, N=32, dt=.025 table: seed,d,avg, final density RMS, spin RMS, final signed Q-Q0, max sampled |Q-Q0|, final summed unsigned component vortex count.
17,0,0,.78855738,.55857047,.00217413,.00217413,60
17,1.2,0,.12492109,.21924262,-.09327373,.09327373,2
17,4.8,0,.06650095,.15089979,-.0000004935,.00097169,0
17,9.6,0,.06866616,.15293633,-.0000505558,.00026256,0
17,0,1,.06944613,.15473857,.00000036598,.00000036598,0
23,0,0,.83342446,.57364509,-.00077596,.00238671,54
23,1.2,0,.14162814,.22860446,-.09558541,.09558541,0
23,4.8,0,.07029495,.15695231,.00032109,.00128378,0
23,9.6,0,.07252981,.15931138,.00016414,.00045187,0
23,0,1,.07337018,.16059032,-.00000046729,.00000046729,0
31,0,0,.83816571,.57765698,.00584207,.00584207,46
31,1.2,0,.14389318,.22604295,-.08835536,.08835536,0
31,4.8,0,.07328175,.16104772,.00017288,.00149436,0
31,9.6,0,.07555995,.16355161,.00008930,.00069018,0
31,0,1,.07634067,.16470231,-.00000077889,.00000077889,0

At d=9.6 all density RMS values are within ~1.2% of averaged prediction, and max sampled imbalance drift reduced by factors ~3.7,2.8,2.2 relative to d=4.8, respectively. No guarantee of monotone suppression at low d: near native d=1.2 Q transfer is much larger than d=0. Thus small Q alone does not diagnose low vortex production (d=0 approximately balanced yet strongly nonlinear). Seed17 fixed N32 dt halving d=0/1.2/9.6 density .78861229/.12551582/.06869287; fixed dt .025 N64 density .78487653/.12547717/.06867493. Joint N64 dt=.0125 densities .78494540/.12608098/.06870163; counts 64/2/0; energy errors 3.39545e-5/8.69336e-6/3.25359e-5. N32 dt=.0125 negative native d=-1.2 density .15189384, Q transfer +.09749628, vortices 0; sign asymmetry expected for nonsymmetric seed. Power-law stable control d=0/9.6 final densities 2.62808e-5/2.62838e-5, both no vortices; random radial-bin kernel (one realization, not a local disorder ensemble) 1.47445061/.22312602 and 92/0 vortices. These controls not growth matched across kernel families; d sweeps within each family are growth matched.

Crucial extended-time falsifier of extrapolation from U75: seed17 N32 dt=.0125 T=14, d=0,1.2,9.6,avg respectively density RMS .97212819,.65581603,.11617230,.11726258; spin RMS .61939248,.48968314,.20620810,.20951214; final vortex counts 48,110,0,0; max sampled Q transfer .00360585,.26396860,.00049328,9.21292e-8. Native magnitude rotation of 1.2 delays but does not prevent strong nonlinear vortex production in this example; at T=14 the positive branch has more vortices than zero rotation. This is not a direct late-time replay of the negative d branch used in U75, nor a converged high-resolution extended-time result. Do not generalize the native suppression as a sustained stabilizer. High imposed d retains agreement with averaged density through T=14, but no proof of permanent stabilization. No spontaneous rotation frequency selection, spiral pitch, logarithmic spectrum or golden tunnel established.

Reproduction: exact executed Python code below, save as u76.py, run OPENBLAS_NUM_THREADS=1 python u76.py; then execute extra block from same directory. Initial attempted tool invocation rejected unsupported streaming parameter; actual computations used ordinary container exec, no scientific run lost. Parameters chosen to probe detuning, not energy-matched across d (initial Q is tiny but not identical energy); arbitrary high splitting is imposed rather than generated. Finite time, periodic geometry, limited seeds, random control single realization, no experimental observation. Independent audit pending.

~~~python
import numpy as np
L=32.; u=1.5; A=1.2; m=np.array([0,1,-1])[:,None,None]
def run(N,dt,seed,d,avg=False,T=10.,kind='screen'):
 k=2*np.pi*np.fft.fftfreq(N,d=L/N); e=(k[:,None]**2+k[None,:]**2)/2; k2=2*e
 G=3*(2.2/(1+4*k2)-1.8/(1+.25*k2))
 if kind=='power': G=1.2/(1+k2)-3*k2/(1+k2)**2
 if kind=='random':
  rng=np.random.default_rng(951); vals,idx=np.unique(np.round(k2,10),return_inverse=True); v=3*(2.2/(1+4*vals)-1.8/(1+.25*vals)); sel=(vals>0)&(vals<9); v[sel]=rng.permutation(v[sel]); G=v[idx].reshape(N,N)
 rng=np.random.default_rng(seed); x=np.arange(N)*L/N; X,Y=np.meshgrid(x,x,indexing='ij'); p=np.zeros((3,N,N),complex)
 for a in range(3):
  for i in range(-5,6):
   for j in range(-5,6):
    if 0<i*i+j*j<=25:p[a]+=(rng.normal()+1j*rng.normal())*np.exp(2j*np.pi*(i*X+j*Y)/L)
 p*=.005/np.sqrt(np.mean(abs(p)**2));p-=p.mean(axis=0);p+=1/np.sqrt(3);p/=np.sqrt(np.mean(np.sum(abs(p)**2,axis=0)))
 z=np.fft.fft(p,axis=0,norm='ortho');gap=A*abs(m)+d*m
 def conv(a):return np.fft.ifft2(G*np.fft.fft2(a))
 def kick(z,t,theta=0):
  R=np.exp(-1j*m*theta);p=np.fft.ifft(R*z,axis=0,norm='ortho');n=abs(p)**2;rho=n.sum(axis=0);s=n-rho/3;V=conv(s).real
  return R.conj()*np.fft.fft(p*np.exp(-1j*t*(u*rho+V)),axis=0,norm='ortho')
 def K(z,t):
  if not avg:return kick(z,t)
  for theta,w in [(0,1/6),(2*np.pi/9,1/6),(4*np.pi/9,1/3),(2*np.pi/9,1/6),(0,1/6)]:z=kick(z,t*w,theta)
  return z
 def obs(z):
  p=np.fft.ifft(z,axis=0,norm='ortho');n=abs(p)**2;rho=n.sum(axis=0);q=np.mean(np.sum(m*abs(z)**2,axis=0));a=z[1]*z[0].conj()+z[0]*z[2].conj();b=z[2]*z[1].conj();C=np.mean(a.conj()*conv(b));F=np.fft.fft2(z);H=np.sum((e+gap)*abs(F)**2)/N**4+np.mean(u*rho**2/2)+(np.mean((a.conj()*conv(a)+b.conj()*conv(b)).real)+(0 if avg else 2*C.real))/3
  return float(H),float(q),float(rho.mean()),float(rho.std()),float(np.sqrt(np.mean((n-rho/3)**2))),float(2*C.imag),float(np.sqrt(np.mean(abs(b)**2)))
 h=np.exp(-1j*(e+gap)*dt); E0,Q0,M0,*_=obs(z);err=mass=qdr=tor=0.; frames=[]
 for i in range(round(T/dt)):
  z=K(z,dt/2);z=np.fft.ifft2(h*np.fft.fft2(z));z=K(z,dt/2)
  if (i+1)%round(.25/dt)==0:
   E,Q,M,D,S,C,B=obs(z);err=max(err,abs(E-E0)/max(1,abs(E0)));mass=max(mass,abs(M-M0));qdr=max(qdr,abs(Q-Q0));frames.append([round((i+1)*dt,6),D,S,Q-Q0,B])
 delta=1e-5; plus=obs(kick(z,delta))[1];minus=obs(kick(z,-delta))[1]; torque=(plus-minus)/(2*delta); target=obs(z)[5];tor=abs(torque-target)
 assert mass<1e-9 and err<.002 and tor<1e-7,(err,mass,tor)
 if avg: assert qdr<1e-5,qdr
 p=np.fft.ifft(z,axis=0,norm='ortho');a=np.angle(np.roll(p,-1,axis=1)*p.conj());b=np.angle(np.roll(p,-1,axis=2)*p.conj());w=np.rint((a+np.roll(b,-1,axis=1)-np.roll(a,-1,axis=2)-b)/(2*np.pi)).astype(int);assert np.all(w.sum(axis=(1,2))==0)
 print(seed,N,dt,d,avg,kind,'density spin Q B',frames[-1][1:],'v',abs(w).sum(),'max Q',qdr,'energy',err,'torque',tor,flush=True)
 return frames
if __name__=='__main__':
 for seed in [17,23,31]:
  for d in [0.,1.2,4.8,9.6]:run(32,.025,seed,d)
  run(32,.025,seed,0,True)
 for d in [0.,1.2,9.6]:run(64,.0125,17,d)
 run(32,.0125,17,0,True)
 for kind in ['power','random']:
  for d in [0.,9.6]:run(32,.025,17,d,kind=kind)
~~~
~~~python
from u76 import run
for d in [-1.2,0.,1.2,9.6]:run(32,.0125,17,d)
for d in [0.,1.2,9.6]:run(64,.025,17,d)
for d in [0.,1.2,9.6]:run(32,.0125,17,d,T=14)
run(32,.0125,17,0,True,T=14)
~~~

Manager handoff: exact 3d mixing harmonic and Q torque verified, independent averaged model predicts the high imposed detuning suppression; native-magnitude positive branch at longer time actually exceeds zero rotation vortex counts, so U75 early nonlinear contrast cannot be extrapolated to stable golden geometry. This is a conventional nonlinear resonance mechanism, not a substantial new fundamental discovery. Next: test endogenous rotation via a dynamical reciprocal mediator with independently conserved total charge, rather than increasing external detuning; first check existing local mediator records. If exploring native late-time effect, compare both chirality signs, spatial refinement and additional seeds, not more fixed-detuning sweeps. No arithmetic spectrum or critical threshold encoded or detected. No schedule changes or protected file edits. No notification.
