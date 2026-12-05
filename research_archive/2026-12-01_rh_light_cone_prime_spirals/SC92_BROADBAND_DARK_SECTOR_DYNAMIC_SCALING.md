# SC92 — broadband dark sector and physical dynamic structure-factor scaling
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite-lattice symmetry and scaling identities; late spectral numerical convergence OPEN. P1/G1 OPEN. Prior SC91 exact commit 1c17e8c7dabcf904d14a3e98030948d896328963 fetched and read, manager BOARD M90 tail read (broadband branch mixing, no shared pump), AGENTS and continuity protocol read, state/log/protocol opening excerpts read (91e1c96f, 4fccb595, ca67d897). Earlier SC89/90 translation-sector and growth restrictions are prior work, not claimed here. Full historical transcripts, earlier auxiliary archives and latest CI not exhaustively checked. No literature novelty claimed. This is a separate project under the user's directive; no edits to old gates, workflow, board or other owners' notes.

## Exact predictions: broadband exchange-dark submanifold and similarity
Continue the SC91 autonomous three-component Hamiltonian on a periodic lattice with positive nonlinear frequency g, dispersion coefficient kappa (length squared/time), relative mediator dispersion r>0, G=g M, M=((1,1,1),(1,1,-1),(1,-1,0)), rho=(1/2,1/2,1), D=(d,d,r d), d=4 kappa sin²(ka/2)/a². The evolution is i z_t=D z+diag(G(|z|²-rho))z, with each species action and Hamiltonian conserved. The continuum analogue uses -kappa partial_x² for d. Nonlinearity has no arithmetic labels.

An exact exchange-dark broadband submanifold exists: z2=e^(i theta) z1 with constant theta, and z3 spatially uniform of modulus 1. Then the mediator potential is identically g(|z1|²-|z2|²)=0, and the uniform mode has zero kinetic frequency. Both source/receiver obey the SAME scalar defocusing equation i z1_t=d z1+g(2|z1|²-1)z1. The stated ansatz solves the full equations; uniqueness of the finite smooth ODE, with global boundedness from the conserved actions, preserves it for all time. No restriction on the broadband source's spatial Fourier support or phases. This is not the earlier translation-invariant Fourier subgroup, nor a two-mode preparation. All absolute nonzero mediator Fourier action remains identically zero while the source itself evolves nonlinearly. It falsifies unconditional preparation-independent mediator excitation in this particular Hamiltonian, not generic instability or RH-as-physics. A laboratory analogue requires matched source/receiver fields including pointwise density, equal dispersions, and independent calibration of reciprocal signs; mismatch, loss and noise can escape this invariant sector. Compare dark and small imbalance preparations at equal conserved actions, not assumed equal energies.

A second exact discriminator is scaling covariance. In the continuum set X=x sqrt(g/kappa), tau=g t; i z_tau=diag(-partial_X²,-partial_X²,-r partial_X²) z+diag(M(|z|²-rho))z. Same covariance on finite lattice if ell=L sqrt(g/kappa), N fixed, and a scaled with L: d/g=4 sin²(q ell/(2N))/(ell/N)², q=2pi j/ell. All physical spacetime data for identical dimensionless preparation and r are mapped by k=sqrt(g/kappa) q, omega=g Omega. For example, two-dimensional Fourier transform of a dimensionless density fluctuation over corresponding physical windows acquires only the overall Jacobian sqrt(kappa/g)/g; normalized spectral power maps are therefore identical after axes rescale. This extends SC91's linear maximum to fully nonlinear time-dependent readouts. No claim that dimensionless ratios are fixed across r or initial conditions, nor that a fixed physical device changes size automatically. Length and density units must be independently calibrated. Observing this data collapse alone cannot distinguish arithmetic from generic autonomous nonlinear dynamics. Any arithmetic claim must survive independent variation of the dimensionless parameters and predict nontrivial dimensionless line ratios, not merely physical unit rescaling.

## Executed receipt — failures retained, no late-spectrum convergence claim
Local Python/NumPy, OPENBLAS_NUM_THREADS=1. 9 preparations per run: two spectral amplitude powers p=0,2 each random-phase, golden chirp, non-golden irrational chirp; plus matched broadband carrier with imbalance eps=0,1e-5,.01. g/kappa varied with dimensionless L and N held fixed, r=.5,1,4. Uniform background not a held external pump. Distinct species seeds, broadband independent phases except explicit dark controls. Initial species actions matched, energies not matched. N=64, ell=32. Sample three real density readouts (total source/receiver minus 1, difference, mediator minus 1) on all sites. Demean at each site per time window, Hann taper, time rFFT and spatial FFT; exclude zero spatial and temporal bins. Two windows tau=[10,25),[25,40). Normalized joint power overlap sum sqrt(P Q) is an intensity-distribution similarity, NOT phase coherence or cross-spectral coherence; no universal line inference from high overlap. RMS omega/g and medians are computed from the nonzero power marginal; no zeta data fed to generator. Frequency bin spacing 2pi/15; last run sample .025 so Nyquist angular frequency ~125.66, but no time sampling convergence claim.

First 108 trajectories, step .01/.005, sample .1, binary scaling (.15,2),(.6,.5), failed predeclared early trajectory tolerance .03: max early density timestep discrepancy .08406159; late rms discrepancy .63535757; energy discrepancy /g .000585294. Binary scaling made arrays exactly identical, a weak test of roundoff. Symmetry and dark action exactly zero. Tightened both step and sampling; used nonbinary physical parameter pairs (.19,1.7),(.61,.53).

Second 108 trajectories (exact replay below), step .005/.0025, sample .025. Again overall exit 1: full-duration scale covariance numerical tolerance 1e-5 FAILED with max density discrepancy .00127253617 (mathematical similarity exact; late trajectory sensitive to roundoff). Early timestep discrepancy .02105931342 met predeclared .03. Late rms refinement discrepancy .61295765419 is large; no convergence/robust comparison of fine late spectral peaks or ratios. Maximum normalized energy error .0001197440154; action error 3.86668475016e-12. Dark control source/receiver difference and mediator nonzero action exactly zero in every run. At fine step, for r=.5,1,4 respectively, maximum sampled nonzero mediator action for eps=1e-5 was .99879773,.99802094,.85000691; eps=.01 was .99621058,.99576882,.88478623. These are finite sampled maxima; not certified asymptotic or universal conversion. Generic broadband cases reach .97956008 to .99998563 across fine runs. Dark control has exactly zero power, hence any normalized spectrum for that control is undefined; code uses denominator floor for arrays and excludes controls from spectral reported statistics.

At fine step the late symmetric-density RMS frequency ranges (dimensionless) were 2.5949–3.6429, 2.7382–3.4130, 3.1817–3.6688 at r=.5,1,4. Late power overlap between total and difference readouts ranges .7681–.8891. Same-channel overlap across the two windows ranges .7247–.8639. Examples of late RMS triplets for p=0 random/golden/non-golden, r=.5: [2.7285,2.4710,1.9681], [3.0029,2.4947,1.5473], [3.1775,2.9450,2.1490]; r=4: [3.6611,3.5410,2.4753], [3.3935,3.0519,2.6657], [3.1817,2.7762,2.2713]. These describe the finite output only; late uncertainty precludes inference of fixed ratios or golden advantage. One randomized phase per power, not an ensemble uncertainty estimate.

Independent short 81 trajectories, tau<=10, same final generator truncated before spectral postprocessing, .0025 step: exit 0, all short assertions succeeded. Nonbinary scale covariance max density error 2.3849366925787763e-11; H/g 1.05926910239608e-5; action 6.563638521583925e-13; dark exchange difference and mediator power exactly zero. Total executed trajectories 297 including both failed long batches. No CI, interval certification, spatial refinement or laboratory data. Full-window numerical similarity and late dynamic structure-factor convergence remain OPEN, not silently weakened to make the failed tests pass.

## Exact second long-batch replay (expected failing final assertion)
Save as /tmp/sc92.py. First batch differs by sample stride .1, windows (100,250),(250,400), rFFT sample .1, steps .01/.005, physical controls (.15,2),(.6,.5), early comparison [:101], energy tolerance .005; use those substitutions to replay first failure.
~~~python
import numpy as np
rho=np.array([.5,.5,1.]); M=np.array([[1.,1.,1.],[1.,1.,-1.],[1.,-1.,0.]])
phi=(1+np.sqrt(5))/2
N=64; ell=32.; q=2*np.pi*np.fft.fftfreq(N)*N/ell; J=np.flatnonzero((abs(q)<=2)&(q!=0)); j=np.fft.fftfreq(N)*N

def prepare():
 rng=np.random.default_rng(921205); Z=[]
 for p in (0,2):
  for c in range(3):
   phase=rng.uniform(0,2*np.pi,(3,len(J))) if c==0 else 2*np.pi*[phi**-2,np.sqrt(2)-1][c-1]*(j[J][None,:]**2+np.arange(3)[:,None]*j[J])
   f=np.zeros((3,N),complex);f[:,J]=(1+abs(q[J]))**(-p/2)*np.exp(1j*phase);f/=np.linalg.norm(f,axis=1,keepdims=True)
   z=np.sqrt(rho[:,None])*(1+.08*N*np.fft.ifft(f,axis=-1));z*=np.sqrt(rho[:,None]/np.mean(abs(z)**2,axis=-1,keepdims=True));Z.append(z)
 for eps in (0.,1e-5,.01):
  z=Z[0].copy();z[1]=z[0]+eps*(Z[1][1]-Z[0][0]);z[1]*=np.sqrt(.5/np.mean(abs(z[1])**2));z[2]=1.;Z.append(z)
 return np.array(Z)
Z=prepare()

def run(g,kappa,r,step):
 L=ell*np.sqrt(kappa/g); a=L/N; k=2*np.pi*j/L; d=4*kappa*np.sin(k*a/2)**2/a**2; ds=np.array([d,d,r*d]); dt=step/g; P=np.exp(-.5j*dt*ds); G=g*M
 z=Z.copy(); H0=None; herr=0.; aerr=0.; traces=[]; sym=0.; medmax=np.zeros(9); nstep=round(40/step); stride=round(.025/step)
 for it in range(nstep+1):
  if it%stride==0:
   den=abs(z)**2; f=np.fft.fft(z,axis=-1)/N; pw=abs(f)**2
   H=np.sum(ds*pw,axis=(-1,-2))+.5*np.mean(np.sum(den*np.einsum('ij,bjk->bik',G,den),axis=1),axis=-1)
   if H0 is None:H0=H
   herr=max(herr,np.max(abs(H-H0))/g); aerr=max(aerr,np.max(abs(pw.sum(axis=-1)-rho)))
   u=np.stack([den[:,0]+den[:,1]-1,den[:,0]-den[:,1],den[:,2]-1],axis=1);traces.append(u)
   medmax=np.maximum(medmax,pw[:,2,1:].sum(axis=-1));sym=max(sym,np.max(abs(z[6,0]-z[6,1])))
  if it==nstep:break
  z=np.fft.ifft(P*np.fft.fft(z,axis=-1),axis=-1);z*=np.exp(-1j*dt*np.einsum('ij,bjk->bik',G,abs(z)**2-rho[None,:,None]));z=np.fft.ifft(P*np.fft.fft(z,axis=-1),axis=-1)
 y=np.array(traces); stats=[]; maps=[]
 for lo,hi in [(400,1000),(1000,1600)]:
  v=y[lo:hi].copy();v-=v.mean(axis=0);v*=np.hanning(len(v))[:,None,None,None]
  F=np.fft.fft(np.fft.rfft(v,axis=0),axis=-1); S=abs(F)**2; S[0]=0;S[:,:,:,0]=0
  w=2*np.pi*np.fft.rfftfreq(len(v),.025); S=S[1:];w=w[1:];
  total=S.sum(axis=(0,3)); freqpow=S.sum(axis=3); rms=np.sqrt((freqpow*w[:,None,None]**2).sum(0)/np.maximum(total,1e-30)); med=w[(np.cumsum(freqpow,axis=0)>=.5*total[None]).argmax(0)]
  B=S.transpose(1,2,0,3).reshape(9,3,-1); B/=np.maximum(B.sum(-1,keepdims=True),1e-30);maps.append(B)
  overlap=np.sum(np.sqrt(B[:,0]*B[:,1]),axis=-1);stats.append((rms,med,overlap))
 repeat=np.sum(np.sqrt(maps[0]*maps[1]),axis=-1)
 return y,stats,repeat,herr,aerr,medmax,sym

if __name__=='__main__':
 counts=0; cov=0.; maxH=0.; maxA=0.; refearly=0.; reflatemetric=0.; maxsym=0.; maxmed=0.
 for r in (.5,1.,4.):
  base=run(.3,1.,r,.005); fine=run(.3,1.,r,.0025);counts+=18
  for g,kappa in ((.19,1.7),(.61,.53)):
   x=run(g,kappa,r,.005);counts+=9;cov=max(cov,np.max(abs(x[0]-base[0])));maxH=max(maxH,x[3]);maxA=max(maxA,x[4]);maxsym=max(maxsym,x[6]);maxmed=max(maxmed,x[5][6]);
  for x in (base,fine):
   maxH=max(maxH,x[3]);maxA=max(maxA,x[4]);maxsym=max(maxsym,x[6]);maxmed=max(maxmed,x[5][6]);
  refearly=max(refearly,np.max(abs(fine[0][:401]-base[0][:401])));reflatemetric=max(reflatemetric,np.max(abs(fine[1][1][0][:6]-base[1][1][0][:6])));
  print('r',r,'early rms',np.round(fine[1][0][0][:6],4).tolist(),'late rms',np.round(fine[1][1][0][:6],4).tolist())
  print('late median',np.round(fine[1][1][1][:6],4).tolist(),'late plus-minus overlap',np.round(fine[1][1][2][:6],4).tolist(),'window overlap',np.round(fine[2][:6],4).tolist())
  print('mediator peak',np.round(fine[5],8).tolist(),'H,action',fine[3:5],'sym',fine[6])
 print('trajectories',counts,'scale cov max',cov,'max H/g',maxH,'max action',maxA,'early grid refinement density',refearly,'late rms refinement',reflatemetric,'sym',maxsym,'sym mediator',maxmed)
 assert cov<1e-5 and maxA<1e-9 and maxH<.001 and maxsym<1e-10 and maxmed<1e-18 and refearly<.03
~~~

## Short successful certificate
Save as /tmp/sc92_short.py after saving replay above. Comments do not affect execution.
~~~python
from pathlib import Path
source=Path('/tmp/sc92.py').read_text().split("if __name__=='__main__':")[0]
source=source.replace('round(40/step)','round(10/step)').replace('y=np.array(traces); stats=[]; maps=[]','return np.array(traces),herr,aerr,medmax,sym')
exec(source)
err=0.; en=0.; ac=0.; sy=0.; me=0.; count=0
for r in (.5,1.,4.):
 b=run(.3,1.,r,.0025);count+=9
 for g,k in ((.19,1.7),(.61,.53)):
  x=run(g,k,r,.0025);count+=9
  err=max(err,np.max(abs(x[0]-b[0])));en=max(en,x[1],b[1]);ac=max(ac,x[2],b[2]);sy=max(sy,x[4],b[4]);me=max(me,x[3][6],b[3][6])
print('short trajectories',count,'density covariance',err,'H/g',en,'action',ac,'sym',sy,'med',me)
assert err<1e-8 and en<.001 and ac<1e-9 and sy<1e-10 and me<1e-18
~~~

## Manager handoff / RESUME HERE
No fundamental physical discovery or decisive falsification of broad hypothesis. Exact similarity and broadband exchange-dark manifold are conventional Hamiltonian properties and scoped restrictions. Late joint spectra unreliable under refinement: do not promote them. Next distinct actionable step: calculate statistically converged ensemble observables under matched energies and dimensionless r variations (or retire this model as direct arithmetic generator), using short independently restarted windows to quantify sensitivity rather than claiming trajectory convergence at chaotic late times. For a new mechanism consider an autonomous resonator with dynamical scale geometry and independently measured mode spacing, not another golden chirp scan. Preserve old data, schedules, all protected files. No routine notification.
