# SC89 — nonlinear absolute sideband yield and invariant translation sectors
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact symmetry obstruction and finite sandbox observations); P1/G1 OPEN. Source SC88 commit 0957a89753fde112f997646b4dff692ded02ca17; SC87 753da6c40332b6f0faeb0d718f8922cd648e2ddd. Read root AGENTS.md, manager BOARD (initial sections), latest state/log/protocol/continuity excerpts and SC88 commit diff. Older full transcripts and entire board/history not recovered; no independent CI verdict claimed; separate RH lane per user override, no changes to old projects. SC88 linear growth is prior repo-reported execution, not independently rerun here. No novelty claim in nonlinear wave physics.

## Mechanism and exact restriction
Use SC88 Hamiltonian and co-rotating frame: i a'_i = D_i a_i + a_i sum_j G_ij (|a_j|²-rho_j), G=[[u,u,g],[u,u,-g],[g,-g,0]], rho=(1/2,1/2,1), D=(D,D,rD), positive ring Laplacian with eigenvalues d_k=4 sin²(pi k/N), dimensionless units (D and G*rho have inverse-time units). Dressed species a_+,a_- are related to original source/receiver by constant unitary transform. Their summed nonzero Fourier action A=sum_{k!=0}(|hat a_+|²+|hat a_-|²), with FFT/N normalization, equals absolute source-plus-receiver sideband action per site; total action exactly 1. This is not receiver-only yield or normalized tiny perturbation power. Each species action and physical energy H conserved.

If m divides N, translation by N/m sites is a symmetry of the vector field. An initial condition fixed by this translation remains fixed by uniqueness of the finite ODE (global existence via bounded norms). Equivalently all Fourier indices are multiples of m, and cubic local terms close under k1-k2+k3 modulo N. No nonlinear saturation can generate any forbidden mode, for all times, coupling strengths and dispersion ratios. Even if instability exists within such a sector, it cannot erase exact spatial preparation symmetry. This falsifies unconditional seed-independent selection of a single spectrum across all initial conditions, not generic noisy selection or RH-as-physics. Infinitesimal symmetry breaking and order of limits need separate investigation.

For a seed with overlap on the fastest unstable linear eigenmode, early A ~ C eps² exp(2 lambda t), predicting first crossing of a small fixed absolute sideband threshold at t = log(1/eps)/lambda + O(1), provided nonlinear deviations are controlled. This is a linear prediction, not a theorem on nonlinear crossing; if overlap is zero, use the available growth rates instead. Test eps ratio 100 and independently varied mediator dispersion. SC88 predicts discrete fastest rates .2977020304384 (r=1, k=6) and .2348780066180 (r=4,k=4).

## Executed finite numerical experiment
Python NumPy split-step Strang (exact linear and diagonal nonlinear subflows), OPENBLAS_NUM_THREADS=1 python /tmp/sc89.py. N=64, u=.3, time 0..60; 18 seeds (4 random phase per p=0,1,2, 1 golden and 1 sqrt(2)-1 quadratic chirp per p), eps=1e-3,1e-5, three g/r cases, dt=.04,.02: 216 trajectories; 54 additional symmetry controls (fine step only). Species actions normalized exactly for each seed; initial energies not matched. All programmed assertions passed; maximum fine absolute energy discrepancy 2.4092906357436883e-5, species-action discrepancy 2.6334490144108713e-13; max first 1% crossing time refinement .00121152, 10% crossing refinement .00135531, final absolute sideband refinement .00081597. Not precision proof of asymptotic/chaotic dynamics. No fitted constants; coefficients are experiment controls not physically derived.

- g=0: no seed reaches 1% by t=60 at either eps.
- g=.3,r=1: all seeds reach 10%; first 1% peak k=4..6; 100-fold reduction in seed amplitude delays crossing by mean 16.0611081 +/- .1087411 SE (descriptive pooled 18 seeds including deterministic chirps), range 15.6014..17.2844; linear fastest-mode prediction 15.4690587. At t=60, absolute sideband action ranges .543.. .957 for eps=1e-3, .132.. .676 for eps=1e-5; final peaks vary k=1..6. 
- g=.3,r=4: all seeds reach 10%; first 1% peak k=2..4; delay mean 20.2196782 +/- .0777121, range 19.7849..20.9205; predicted 19.6066471. At t=60 absolute sideband ranges .544.. .939 (eps=1e-3), .546.. .851 (eps=1e-5). Final peaks vary k=1..4. 
- Golden vs non-golden p=0 first crossing r=1,eps=1e-3: 22.014 vs 22.887, p=1 21.248 vs 21.871, p=2 21.677 vs 22.095. For r=4 same eps: p=0 26.600 vs 25.976; p=1 24.436 vs 23.856; p=2 23.765 vs 23.214. No universal golden advantage in this finite comparison.
- Symmetry control at g=.3,r=1,eps=1e-3: m=2,4,8 each exactly zero forbidden action in numerical FFT. Maximum observed absolute sideband action across time/seeds .8492560629,.8030869178,.02560278193 respectively. m=8 is inside the edge of the unstable band; this is not a stability result. Symmetry runs not independently timestep-refined; structural zero is exact by ODE symmetry and FFT implementation.

Nonlinear dynamics do convert infinitesimal perturbations into substantial absolute redistribution, but onset shifts with physical dispersion and seed scale; late spectra vary and exact symmetry sectors cannot mix. No evidence for emergent arithmetic spectrum; no primes/zeta frequencies inserted or tested as fit targets. No receiver-only yield, laboratory validation, infinite-size extrapolation or independent audit. 

## Exact executed replay
~~~python
import numpy as np
rng=np.random.default_rng(891205)
N=64;j=np.arange(N);q=np.minimum(j,N-j);d=4*np.sin(np.pi*j/N)**2
rho=np.array([.5,.5,1.]);base=np.sqrt(rho)[None,:,None];phi=(1+np.sqrt(5))/2
S=[];labels=[]
for p in (0,1,2):
 w=(1+q)**(-p/2)
 for k in range(6):
  beta=rng.random((3,N)) if k<4 else ([phi**-2,np.sqrt(2)-1][k-4])*(j[None,:]**2+np.arange(3)[:,None]*j)
  a=np.fft.ifft(w*np.exp(2j*np.pi*beta),axis=-1);a-=a.mean(axis=-1,keepdims=True);a/=np.sqrt(np.mean(abs(a)**2));S.append(a);labels.append((p,k))
S=np.array(S)
# Match each species action exactly for all seeds and perturbation amplitudes.
def run(g,r,eps,dt):
 ds=np.array([d,d,r*d]);G=np.array([[.3,.3,g],[.3,.3,-g],[g,-g,0.]])
 a=base+eps*S;a*=np.sqrt(rho[None,:,None]/np.mean(abs(a)**2,axis=-1,keepdims=True))
 P=np.exp(-.5j*dt*ds); times=np.arange(round(60/dt)+1)*dt; out=[]; peaks=[]; H0=None; err=0.; normerr=0.
 def measure(a):
  f=np.fft.fft(a,axis=-1)/N;power=abs(f)**2;dens=abs(a)**2
  H=np.sum(ds*power,axis=(-1,-2))+.5*np.mean(np.sum(dens*np.einsum('ij,bjk->bik',G,dens),axis=1),axis=-1)
  # source + receiver sideband action, basis-invariant, absolute per site; total Q=1
  spec=power[:,:2,:].sum(axis=1);spec[:,0]=0
  return H,np.max(abs(power.sum(axis=-1)-rho)),spec.sum(axis=-1),q[np.argmax(spec,axis=-1)]
 H0=measure(a)[0]
 for t in times:
  H,ne,side,peak=measure(a);err=max(err,np.max(abs(H-H0)));normerr=max(normerr,ne);out.append(side);peaks.append(peak)
  if t==times[-1]:break
  a=np.fft.ifft(P*np.fft.fft(a,axis=-1),axis=-1)
  a*=np.exp(-1j*dt*np.einsum('ij,bjk->bik',G,abs(a)**2-rho[None,:,None]))
  a=np.fft.ifft(P*np.fft.fft(a,axis=-1),axis=-1)
 out=np.array(out);peaks=np.array(peaks)
 def crossing(th):
  mask=out>=th;ix=mask.argmax(axis=0);valid=mask.any(axis=0);ii=np.arange(len(S));prev=np.maximum(ix-1,0);den=out[ix,ii]-out[prev,ii];frac=np.divide(th-out[prev,ii],den,out=np.zeros_like(den),where=den!=0)
  return np.where(valid,times[prev]+dt*frac,np.nan),np.where(valid,peaks[ix,ii],-1)
 t1,k1=crossing(.01);t2,k2=crossing(.1)
 return t1,k1,t2,k2,out[-1],peaks[-1],err,normerr
for g,r in [(0,1),(.3,1),(.3,4)]:
 fine=[]
 for eps in (1e-3,1e-5):
  a=run(g,r,eps,.04);b=run(g,r,eps,.02);fine.append(b)
  good=np.isfinite(a[0])&np.isfinite(b[0]);good2=np.isfinite(a[2])&np.isfinite(b[2]);assert np.array_equal(np.isfinite(a[0]),np.isfinite(b[0]))
  diff=np.max(abs(a[0][good]-b[0][good]),initial=0);diff2=np.max(abs(a[2][good2]-b[2][good2]),initial=0)
  print('case',g,r,eps,'H coarse/fine',a[-2],b[-2],'norm fine',b[-1],'cross refine',diff,diff2,'final side diff',max(abs(a[4]-b[4])))
  assert b[-1]<1e-10 and b[-2]<.002 and diff<.1
  for p in (0,1,2):
   sl=slice(6*p,6*p+6);print('p',p,'t01',np.round(b[0][sl],3),'peak01',b[1][sl],'t10',np.round(b[2][sl],3),'peak10',b[3][sl],'end',np.round(b[4][sl],3),'endpeak',b[5][sl])
 if g:
  db=r*d;lam=np.sqrt(np.maximum(0,(np.sqrt((d*d-db*db)**2+16*g*g*d*db)-(d*d+db*db))/2));lag=fine[1][0]-fine[0][0];print('predicted lag',np.log(100)/max(lam),'observed lag mean SE',np.mean(lag),np.std(lag,ddof=1)/np.sqrt(len(lag)), 'range',np.min(lag),np.max(lag))
 else:assert np.all(np.isnan(fine[0][0])) and np.all(np.isnan(fine[1][0]))
print('integrations',3*2*2*len(S))
# Symmetry control: translation-invariant subspace indexed by Fourier multiples m.
for m in (2,4,8):
 B=np.fft.fft(S,axis=-1);B[...,j%m!=0]=0;B=np.fft.ifft(B,axis=-1);B/=np.sqrt(np.mean(abs(B)**2,axis=(1,2),keepdims=True))
 a=base+1e-3*B;a*=np.sqrt(rho[None,:,None]/np.mean(abs(a)**2,axis=-1,keepdims=True));dt=.02;G=np.array([[.3,.3,.3],[.3,.3,-.3],[.3,-.3,0.]])
 P=np.exp(-.5j*dt*d);leak=0.;peakside=0.
 for k in range(3001):
  f=np.fft.fft(a,axis=-1)/N;leak=max(leak,np.max(np.sum(abs(f[...,j%m!=0])**2,axis=(-2,-1))));peakside=max(peakside,np.max(np.sum(abs(f[:,:2,1:])**2,axis=(-2,-1))))
  if k==3000:break
  a=np.fft.ifft(P*np.fft.fft(a,axis=-1),axis=-1);a*=np.exp(-1j*dt*np.einsum('ij,bjk->bik',G,abs(a)**2-rho[None,:,None]));a=np.fft.ifft(P*np.fft.fft(a,axis=-1),axis=-1)
 print('symmetry',m,'max forbidden action',leak,'peak sideband action',peakside);assert leak<1e-20
~~~

## Manager handoff / RESUME HERE
Exact invariant sectors plus finite absolute sideband growth; ordinary material-dependent instability, not fundamental discovery or broad decisive falsification. Next isolate symmetry-breaking perturbations with independent amplitudes in and out of an invariant sector, determine the time to escape and whether size/noise limits commute, then compare scale ratios in independently generated spectra. No protected file, workflow, gate or schedule changes. User requests no routine notification.
