# P-U67 — calibrated density space-time spectra of vortex interactions
2026-12-04. P1 OPEN; independent physics lane. Manager handoff. Resumes U66 commit 0fe3e406; U65/U66 present in live directory. Root AGENTS, research state/log/protocol/continuity excerpts and BOARD first 65 lines read; board blob 6d61c070; latest Cathedral CI run 47413307048 PASS at a48bec2, not a replay of this study. Latest board tail not retrieved. Prior gates, files, schedules and workflows unchanged. Single final commit, independent sandbox computation, not registered Cathedral CI. No claim of new physical law.

Hypothesis: interacting vortex dipoles generate a density-frequency spectrum distinct from ordinary weak sound, with an independently emerging logarithmic frequency law. Same dimensionless conservative GP dynamics and initial preparation as U66, L=32, time up to 48, sample interval .1, two resolutions and fixed-grid timestep refinement. No prime, zeta or golden constants encoded. Independently linearize psi=1+u+iv: u_t=-Laplace(v)/2, v_t=Laplace(u)/2-2gu; omega^2=g k^2+k^4/4. This is conventional Bogoliubov physics (see https://qm.qft.org/many-body/gross-pitaevskii-equation/ and Pitaevskii/Stringari https://academic.oup.com/book/26678/chapter-abstract/195458863). Calibrate via randomized weak broadband real perturbation amplitude 1e-4. Additional controls: reversed charges (same initial energy), random phase matched to initial collision energy and norm, free g=0 same initial vortex preparation, acoustic omega=k, quadratic omega=k^2/2, and generic log omega=sqrt(1.25)*log(1+k)/log(2) matched at k=1. This last curve is an investigator-chosen illustrative log dispersion, not a comprehensive test of all logarithmic ladders or prime counting. 

Measure temporal power of mean-subtracted Hann-windowed complex density Fourier modes, folding positive and negative frequencies, integer wavevector magnitudes 3..12, 208 modes in half-plane. Report fraction of non-DC power within 1.5 frequency bins of each predicted curve. Also compute weighted RMS peak deviation in reproduction output. Full window bin .130628; late half bin .260713 (looser absolute acceptance, do not interpret increase as physical improvement alone). Density signal includes moving cores and waves, not isolated sound; free density of general wave superpositions contains beat frequencies, so agreement with quadratic curve does not identify the excitation mechanism in interacting cases. Track minimum same-sign separation on periodic grid when exactly two vortices of that sign exist, not individually labeled trajectories.

## Executed receipt
NumPy container, 11 completed simulations; energy, norm, neutrality, random-energy match assertions all passed. Maximum relative energy error 4.05e-4 in tiny-energy weak calibration; maximum norm deviation 2.31e-12. Collision N96 relative energy error 6.26e-7 at dt=.01 and 1.56e-7 at dt=.005 (fourfold). All results below are rounded. No significance testing or independent replay yet.

|N|dt|case (offset,seed)|full Bog/acoustic/quadratic/log|late Bog/acoustic/quadratic/log|energy error|
|---|---|---|---|---|---|
|64|.02|weak|.9941/.2346/.0000/.2476|.9932/.3655/.0348/.3579|4.05e-4|
|64|.02|collision 0|.1201/.1196/.4945/.0901|.3340/.3474/.5688/.1991|2.51e-6|
|64|.02|out|.0740/.0693/.3985/.0590|.2855/.3040/.5960/.1720|3.06e-6|
|64|.02|collision 1.5|.0902/.0844/.4654/.0713|.2205/.2461/.6877/.1164|2.71e-6|
|64|.02|random seed17|.8883/.7812/.0067/.6127|.9553/.8603/.2361/.8409|3.15e-5|
|64|.02|free|.0016/.0158/.9377/.0160|.3257/.4534/.9685/.1648|3.88e-13|
|96|.01|weak|.9942/.2694/.0000/.2898|.9921/.4096/.0434/.4069|9.35e-5|
|96|.01|collision 0|.1201/.1196/.4945/.0902|.3340/.3474/.5688/.1992|6.26e-7|
|96|.01|out|.0740/.0693/.3985/.0590|.2855/.3040/.5960/.1720|7.66e-7|
|96|.01|random seed23|.8910/.7870/.0065/.6367|.9549/.8599/.1945/.8436|6.49e-6|
|96|.005|collision 0|.1201/.1196/.4945/.0902|.3341/.3474/.5688/.1992|1.56e-7|

At N96 head-on minimum same-sign distance 4.26875 from initial 8.43274, at t=40.6; outward minimum 4.71405 at t=30.7; N64 offset 1.5 minimum 4.12311 at t=6.3. Late approach includes periodic recirculation. These measurements do not demonstrate physical core collision/annihilation. Weak calibration places >99% power on conventional ridge, random energy-matched control ~89%, but interacting density is dominated by slower structures. Log control performs worse than quadratic for both interacting and outward cases. Refinement confirms the spectral measurement, not its physical attribution. No evidence for the selected log dispersion, not a falsification of every arithmetic spectrum. No genuine new discovery. Finite time, periodic boundaries, imposed vortices, two seeds across resolutions (confounded), limited k range, no matched momentum/microscopic spectra, no independent mode identification, no direct golden tunnel measurement. No user notification.

## Reproduction
Save below as u67.py and run OPENBLAS_NUM_THREADS=1 python u67.py > u67_results.jsonl. Executed locally; no CI replay. 
~~~python
import numpy as np, json
L=32.; T=48.; sample=.1

def run(N,dt,kind,b=0,seed=17):
 dx=L/N; x=(np.arange(N)+.5)*dx-L/2; X,Y=np.meshgrid(x,x); k=2*np.pi*np.fft.fftfreq(N,dx); KX,KY=np.meshgrid(k,k); K2=KX*KX+KY*KY
 g=0 if kind=='free' else 1; w=np.clip((15-np.hypot(X,Y))/4,0,1); w=w*w*(3-2*w)
 amp=np.ones_like(X); phase=np.zeros_like(X)
 for a,c,s in [(-4,b/2+1.5,1),(-4,b/2-1.5,-1),(4,-b/2+1.5,-1),(4,-b/2-1.5,1)]:
  amp*=np.tanh(np.hypot(X-a,Y-c)); phase+=s*np.arctan2(Y-c,X-a)*(-1 if kind=='out' else 1)
 z=(1+w*(amp-1))*np.exp(1j*w*np.angle(np.exp(1j*phase)))
 def energy(z):
  return float(dx*dx*(np.sum(K2*abs(np.fft.fft2(z))**2)/(2*N*N)+g*np.sum((abs(z)**2-1)**2)/2))
 target=energy(z); norm0=np.mean(abs(z)**2); rng=np.random.default_rng(seed)
 if kind=='random':
  p=sum(np.cos(2*np.pi/L*(i*X+j*Y)+a) for i,j,a in zip(rng.integers(-3,4,12),rng.integers(-3,4,12),rng.uniform(0,2*np.pi,12)))/np.sqrt(6)
  lo,hi=0.,3.; assert energy(np.sqrt(norm0)*np.exp(1j*hi*p))>target
  for _ in range(45):
   mid=(lo+hi)/2
   if energy(np.sqrt(norm0)*np.exp(1j*mid*p))<target: lo=mid
   else: hi=mid
  z=np.sqrt(norm0)*np.exp(1j*(lo+hi)/2*p); assert abs(energy(z)/target-1)<1e-8
 if kind=='weak':
  p=rng.normal(size=(N,N)); f=np.fft.fft2(p); f*=((K2>0)&(K2<(2.6)**2)); p=np.fft.ifft2(f).real; z=(1+1e-4*p/p.std()).astype(complex)
 E=energy(z); n=np.mean(abs(z)**2); U=np.exp(-.5j*dt*K2); err=ne=0.; data=[]; dist=[]
 modes=[(i,j) for i in range(-12,13) for j in range(-12,13) if 3<=np.hypot(i,j)<=12 and (i>0 or i==0 and j>0)]
 ii,jj=np.array(modes).T; kk=2*np.pi/L*np.hypot(ii,jj)
 for step in range(round(T/dt)+1):
  if step%round(sample/dt)==0:
   rho=abs(z)**2; data.append(np.fft.fft2(rho)[jj%N,ii%N]/N**2); err=max(err,abs(energy(z)/E-1)); ne=max(ne,abs(rho.mean()/n-1))
   a=np.roll(z,-1,1); c=np.roll(z,-1,0); d=np.roll(a,-1,0); q=np.rint((np.angle(a*z.conj())+np.angle(d*a.conj())+np.angle(c*d.conj())+np.angle(z*c.conj()))/(2*np.pi)).astype(int); assert q.sum()==0
   if kind in ('collision','out'):
    ds=[]
    for sign in [-1,1]:
     loc=np.argwhere(q==sign)
     if len(loc)==2:
      delta=abs(loc[0]-loc[1])*dx; ds.append(np.linalg.norm(np.minimum(delta,L-delta)))
    dist.append(min(ds) if ds else np.nan)
  if step==round(T/dt): break
  z*=np.exp(-.5j*dt*g*(abs(z)**2-1)); z=np.fft.ifft2(U*np.fft.fft2(z)); z*=np.exp(-.5j*dt*g*(abs(z)**2-1))
 assert err<.03 and ne<1e-8,(N,dt,kind,err,ne)
 def spectrum(arr):
  A=np.array(arr); A=A-A.mean(0); P=abs(np.fft.fft(A*np.hanning(len(A))[:,None],axis=0))**2; f=2*np.pi*np.fft.fftfreq(len(A),sample); P=P[1:len(A)//2]+P[-1:-(len(A)//2):-1]; f=f[1:len(A)//2]; delta=f[1]-f[0]; pred=np.sqrt(kk**2+kk**4/4); peak=f[np.argmax(P,axis=0)]; weight=P.sum(0); valid=weight>weight.max()*1e-8
  def metric(p):
   mask=abs(f[:,None]-p[None,:])<=1.5*delta
   return [float((P*mask).sum()/P.sum()),float(np.sqrt(np.average((peak[valid]-p[valid])**2,weights=weight[valid])))]
  return dict(bin=delta,modes=int(valid.sum()),bog=metric(pred),acoustic=metric(kk),free=metric(kk**2/2),log=metric(np.log(1+kk)*np.sqrt(1+1/4)/np.log(2)))
 return dict(N=N,dt=dt,kind=kind,b=b,seed=seed,energy_err=err,norm_err=ne,initial_energy=E,full=spectrum(data),late=spectrum(data[len(data)//2:]),same_sign_initial=dist[0] if dist else None,same_sign_min=float(np.nanmin(dist)) if dist else None,same_sign_min_t=float(np.nanargmin(dist)*sample) if dist else None)
if __name__=='__main__':
 rows=[]
 for N,dt,kind,b,seed in [(64,.02,'weak',0,17),(64,.02,'collision',0,17),(64,.02,'out',0,17),(64,.02,'collision',1.5,17),(64,.02,'random',0,17),(64,.02,'free',0,17),(96,.01,'weak',0,17),(96,.01,'collision',0,17),(96,.01,'out',0,17),(96,.01,'random',0,23),(96,.005,'collision',0,17)]:
  r=run(N,dt,kind,b,seed); rows.append(r); print(json.dumps(r),flush=True)
~~~

RESUME HERE: distinguish translating core density from radiative sound using longitudinal current or a separately validated comoving core-subtraction observable, compare against uniformly translating dipoles and energy-matched randomized controls; do not interpret quadratic ridge overlap as evidence of a new dispersion. Consider pivot to independent scale-symmetric physical systems if no distinct mode survives. Manager audit requested; preserve previous negative evidence.