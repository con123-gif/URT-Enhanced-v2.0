# P-U68 — longitudinal current distinguishes density motion from sound
2026-12-04. P1 OPEN. Independent physics lane; manager handoff. Resume P-U67 commit 0ce8edb14e6ffa9f1a8466d80abe66abeda21c91. Read root AGENTS, state/log/protocol/continuity excerpts, summary (unrelated Cathedral CI run 47423344226 at 636a4e6), U67 and board tail (blob fda76e3c). Board M75 assigns this lane reciprocal nonlocal index response vs local Kerr, no preset pitch. U67's outstanding current separation tested first, then pivot to that assignment. No native Cathedral operator or gate claim, no changes to existing schedules, protected files, registry or prior evidence. Local NumPy computation, not a CI replay.

Physical hypothesis: the apparent nonstandard dispersion of interacting vortex density in U67 is primarily moving-core contamination, and longitudinal current is a more direct sound receiver. GP dynamics i psi_t=-Laplace(psi)/2+(|psi|²-1)psi. No arithmetic or golden inputs. Continuity gives rho_t+div j=0, j=Im(psi* grad psi). With spatial and temporal Fourier conventions exp(-i k.x), exp(-i omega t), J_parallel=-omega rho/k for nonzero k, up to endpoint/window terms. Thus high-frequency weighting of density is not independent evidence of a new mode: longitudinal current contains essentially the same information. The longitudinal projection of j/sqrt(rho) is a second, density-weighted velocity diagnostic, not a pure sound projector. Independently calibrated conventional small-amplitude dispersion omega=sqrt(k²+k⁴/4). Compare acoustic k, quadratic k²/2 and generic log sqrt(1.25)*log(1+k)/log(2) (illustrative, not an exhaustive log family). Prescribed translating Gaussian depression has omega=k_x v; tests contamination without asserting it is a GP solution. Random phase controls matched to vortex energy and norm, reversed-vortex control same energy. T=32 (shorter than U67), L=32, dt=.02,.01,.005, sample=.1. Use same 208 k modes, window halfwidth 1.5 bins; bin .19573786. Curves can overlap, especially for random controls at low k; ridge fractions are not exclusive probabilities.

## Executed results
Eight actual split-step GP trajectories and one kinematic translation null. Each row has density / current / weighted density / longitudinal density-weighted velocity ridge fractions in order Bogoliubov, acoustic, quadratic, logarithmic. Eerr is max relative energy drift, d is normalized L1 power disagreement between measured J and frequency-weighted density (not a pointwise continuity residual; window and mean removal affect relation).
|N,dt,case|density|current|weighted density|velocity|Eerr|d|
|---|---|---|---|---|---|---|
|64,.02,weak|.9946/.2876/.0043/.3223|.9945/.2156/.0028/.2427|.9946/.2026/.0011/.2382|.9945/.2156/.0028/.2427|4.05e-4|.04539|
|64,.02,collision|.2154/.2220/.5212/.1291|.5997/.5985/.3798/.4631|.6251/.6174/.3719/.4882|.5856/.5967/.3542/.4523|2.51e-6|.12848|
|64,.02,out|.0958/.0937/.5642/.0657|.4564/.4242/.3447/.4161|.4694/.4363/.4108/.3903|.5585/.5214/.2369/.5152|3.06e-6|.18405|
|64,.02,random17|.9324/.8555/.0473/.8445|.9292/.8067/.0427/.8037|.9358/.7923/.0236/.8167|.9170/.8154/.0481/.8048|3.15e-5|.08891|
|64,.02,random23|.9366/.8695/.0411/.8537|.9339/.8287/.0370/.8185|.9398/.8149/.0207/.8270|.9226/.8352/.0418/.8180|2.59e-5|.09068|
|96,.01,collision|.2154/.2220/.5212/.1291|.5996/.5985/.3798/.4630|.6251/.6174/.3719/.4882|.5907/.6018/.3524/.4573|6.26e-7|.12847|
|96,.005,collision|.2154/.2220/.5212/.1291|.5996/.5985/.3798/.4630|.6251/.6174/.3719/.4882|.5907/.6018/.3524/.4573|1.56e-7|.12846|
|96,.01,weak|.9946/.3360/.0040/.3523|.9947/.2593/.0028/.2718|.9947/.2446/.0010/.2648|.9947/.2593/.0028/.2718|9.35e-5|.04945|
|kinematic v=.6|.0931/.1263/.7082/.0138|.1432/.1893/.7980/.0200|.2056/.2808/.7886/.0503|not a GP velocity|n/a|.18761|

All energy/norm and random energy match assertions passed, max norm deviation 1.545e-12. Collision energy drift fell 4.00x on time refinement at N96. Current ridge fraction 59.964% vs density 21.542% in refined collision; almost identical result at both resolutions. The quadratic density ridge is not evidence of quadratic radiation: a non-radiating translating Gaussian generates 70.82% overlap with it, 79.80% in current. Ordinary acoustic/Bogoliubov and log ridges overlap; neither independent log resonance nor proof of a new law. Random controls have even larger log overlap (80–82% in current) than collision (46.3%), and conventional ridge wins in every actual current run. Longitudinal current does not uniquely separate sound and moving cores: kinematic null retains longitudinal power. No comoving vortex subtraction or exact window correction implemented; this is a diagnostic advance, not a complete sound isolation. Limited random seeds, finite periodic box, imposed vortices, finite band, no matched momentum or direct golden tunnel interactions. No laboratory validation, no substantial fundamental discovery or decisive general falsification.

## Reproduction
Run OPENBLAS_NUM_THREADS=1 python u68.py. Exact experiment code (NumPy); printed JSON contains unrounded measurements. 
~~~python
import numpy as np,json
L=32.; T=32.; sample=.1
def run(N,dt,kind,seed=17):
 dx=L/N; x=(np.arange(N)+.5)*dx-L/2; X,Y=np.meshgrid(x,x); k=2*np.pi*np.fft.fftfreq(N,dx); KX,KY=np.meshgrid(k,k); K2=KX*KX+KY*KY
 w=np.clip((15-np.hypot(X,Y))/4,0,1); w=w*w*(3-2*w); amp=np.ones_like(X); phase=np.zeros_like(X)
 for a,c,s in [(-4,1.5,1),(-4,-1.5,-1),(4,1.5,-1),(4,-1.5,1)]:
  amp*=np.tanh(np.hypot(X-a,Y-c)); phase+=s*np.arctan2(Y-c,X-a)*(-1 if kind=='out' else 1)
 z=(1+w*(amp-1))*np.exp(1j*w*np.angle(np.exp(1j*phase)))
 def energy(z): return float(dx*dx*(np.sum(K2*abs(np.fft.fft2(z))**2)/(2*N*N)+np.sum((abs(z)**2-1)**2)/2))
 target=energy(z); norm0=np.mean(abs(z)**2); rng=np.random.default_rng(seed)
 if kind=='random':
  p=sum(np.cos(2*np.pi/L*(i*X+j*Y)+a) for i,j,a in zip(rng.integers(-3,4,12),rng.integers(-3,4,12),rng.uniform(0,2*np.pi,12)))/np.sqrt(6)
  lo,hi=0.,3.; assert energy(np.sqrt(norm0)*np.exp(1j*hi*p))>target
  for _ in range(45):
   m=(lo+hi)/2
   if energy(np.sqrt(norm0)*np.exp(1j*m*p))<target: lo=m
   else: hi=m
  z=np.sqrt(norm0)*np.exp(1j*(lo+hi)/2*p); assert abs(energy(z)/target-1)<1e-8
 if kind=='weak':
  p=rng.normal(size=(N,N)); f=np.fft.fft2(p); f*=((K2>0)&(K2<2.6**2)); p=np.fft.ifft2(f).real; z=(1+1e-4*p/p.std()).astype(complex)
 modes=[(i,j) for i in range(-12,13) for j in range(-12,13) if 3<=np.hypot(i,j)<=12 and (i>0 or i==0 and j>0)]
 ii,jj=np.array(modes).T; kk=2*np.pi/L*np.hypot(ii,jj); ix=ii%N; iy=jj%N; ex=ii/np.hypot(ii,jj); ey=jj/np.hypot(ii,jj); E=energy(z); n=np.mean(abs(z)**2); U=np.exp(-.5j*dt*K2); err=ne=0.; D=[]; J=[]; C=[]
 for step in range(round(T/dt)+1):
  if step%round(sample/dt)==0:
   rho=abs(z)**2; F=np.fft.fft2(z); jx=np.imag(z.conj()*np.fft.ifft2(1j*KX*F)); jy=np.imag(z.conj()*np.fft.ifft2(1j*KY*F))
   def m(v): return np.fft.fft2(v)[iy,ix]/N**2
   D.append(m(rho)); J.append(ex*m(jx)+ey*m(jy)); C.append(ex*m(jx/np.sqrt(np.maximum(rho,1e-14)))+ey*m(jy/np.sqrt(np.maximum(rho,1e-14))))
   err=max(err,abs(energy(z)/E-1)); ne=max(ne,abs(rho.mean()/n-1))
  if step==round(T/dt): break
  z*=np.exp(-.5j*dt*(abs(z)**2-1)); z=np.fft.ifft2(U*np.fft.fft2(z)); z*=np.exp(-.5j*dt*(abs(z)**2-1))
 assert err<.003 and ne<1e-8
 return dict(N=N,dt=dt,kind=kind,seed=seed,energy_err=err,norm_err=ne,initial_energy=E,**metrics(np.array(D),np.array(J),np.array(C),kk))
def metrics(D,J,C,k):
 N=len(D); win=np.hanning(N); f=2*np.pi*np.fft.fftfreq(N,sample); delta=f[1]; freq=abs(f); keep=f!=0
 def tf(a): return np.fft.fft((a-a.mean(0))*win[:,None],axis=0)
 A,B,G=map(tf,[D,J,C]); Q=(f[:,None]/k[None,:])**2*abs(A)**2
 curves=[np.sqrt(k*k+k**4/4),k,k*k/2,np.sqrt(1.25)*np.log1p(k)/np.log(2)]
 def measure(P):
  P=P[keep]; return [float((P*(abs(freq[keep,None]-p[None,:])<=1.5*delta)).sum()/P.sum()) for p in curves]
 p=abs(B[keep])**2; q=Q[keep]; disagreement=float(np.sum(abs(p-q))/np.sum(p+q))
 return dict(bin=delta,density=measure(abs(A)**2),current=measure(abs(B)**2),weighted_density=measure(Q),compressible=measure(abs(G)**2),current_power_disagreement=disagreement)
def translate(v=.6):
 ij=np.array([(i,j) for i in range(-12,13) for j in range(-12,13) if 3<=np.hypot(i,j)<=12 and (i>0 or i==0 and j>0)])
 k=2*np.pi/L*np.linalg.norm(ij,axis=1); kx=2*np.pi/L*ij[:,0]; t=np.arange(round(T/sample)+1)*sample
 D=-np.exp(-k*k/2)[None,:]*np.exp(-1j*t[:,None]*v*kx[None,:]); J=D*v*kx[None,:]/k[None,:]
 return dict(kind='translating_kinematic_null',v=v,**metrics(D,J,J,k))
if __name__=='__main__':
 for args in [(64,.02,'weak'),(64,.02,'collision'),(64,.02,'out'),(64,.02,'random'),(64,.02,'random',23),(96,.01,'collision'),(96,.005,'collision'),(96,.01,'weak')]: print(json.dumps(run(*args)),flush=True)
 print(json.dumps(translate()),flush=True)
~~~

RESUME HERE: close this density-only dispersion branch as non-discriminating, not a global no-go. Manager M75 request: test reciprocal nonlocal index response vs local Kerr with no preset pitch. Check earlier U59 screened model to avoid duplicate, focus on independent transverse/longitudinal response and spiral formation in an optical-type nonlocal wave system with an explicit conserved Hamiltonian; compare matched weak-wave dispersion and random initial phases, seek independent observable (pitch vs radius or scale-dependent mode selection), do not insert golden angle or RH. Manager audit requested. No notification.
