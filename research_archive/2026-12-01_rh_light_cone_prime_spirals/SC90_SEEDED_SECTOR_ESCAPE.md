# SC90 — seeded escape from translation sectors, finite-time bound and dispersion controls
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-dimensional estimate and sandbox observations; P1/G1 OPEN. Parent SC89 commit 51c6e50ff6eec452497e90ae00afa69f3bf15ad5, SC88 0957a89753fde112f997646b4dff692ded02ca17. Read root AGENTS, state/log/protocol/continuity excerpts, SC89 exact commit diff, and manager BOARD beginning and latest M88 handoff (broadband mixing). Full historical transcripts, all auxiliary records and native CI verdict not retrieved. No changes to existing Cathedral, queue, workflows, gates or schedules. No claim of novelty in standard nonlinear wave analysis.

## Exact finite-time leakage constraint
Use SC89's Hamiltonian i z'=D z+F(z), F(z)_i=z_i sum_j G_ij(|z_j|²-rho_j), G real symmetric, D a self-adjoint translation-invariant dispersion on a finite periodic ring. Independent species actions rho_i are conserved. Let P average over the finite subgroup of translations by N/m sites, m|N. Its range consists of Fourier multiples of m, Q=I-P, y=Pz and w=Qz. Because F(y) belongs to range P and Q commutes with D, d||w||²/dt is solely from F(z)-F(y), with the real diagonal multiplier of w making zero contribution. At each site,
F(z)-F(y)=diag(G(|z|²-rho))w+diag(y)G(|z|²-|y|²).
Here |z|² is componentwise, and M(t)=max_{i,x}|z_i(x,t)| also bounds |y| since y is a subgroup average. Componentwise |||z|²-|y|²||_2 <=2 M ||w||_2. Thus the second term has norm <=2 ||G||_2 M² ||w||_2 (also after summation over sites). With norm normalized by N,
||Qz(t)||² <= ||Qz(0)||² exp(4||G||_2 integral_0^t M(s)² ds).
This holds for fully nonlinear solutions, all finite times, without a small perturbation approximation. M²<=N max_i rho_i gives a finite but loose universal bound. For forbidden action threshold A*>A0, the integral of M² must be >=log(A*/A0)/(4||G||_2). In particular at fixed N and bounded time the escape yield goes to zero with seed amplitude. If M remains bounded uniformly in N the same conclusion holds uniformly; that hypothesis is not established. This establishes necessary logarithmic delay, not an upper bound on escape time or proof of noncommuting infinite-time limits. Measured source-plus-receiver forbidden action is <= total forbidden action used in the bound. Units: normalized fields; G rho and D have inverse-time dimensions, exponent dimensionless.

## Executed numerical experiment
Separate within-sector seed of RMS .001, outside-sector seed independently varied 0, .001, .00001, .0000001, m=8, N=64; same independently normalized species actions as SC89. Initial energies not matched. Four random-phase and one golden and one non-golden chirp per generic power p=0,1,2, 18 paired seeds. Two dispersion ratios r=1,4; g=u=.3; 80 time units, dt=.04,.02; 288 trajectories. Executed local Python/NumPy OPENBLAS_NUM_THREADS=1 python /tmp/sc90.py, exit zero. All programmed assertions succeeded. Max fine absolute Hamiltonian discrepancy 2.628282380476299e-5, species action discrepancy 4.2099657093785936e-13, crossing time refinement .002197320566892813. Zero seed exactly zero forbidden source+receiver action at all sampled times in both timestep resolutions. Every nonzero seed reaches .01. Peak absolute forbidden source+receiver action for eps=1e-7: r=1 .562841.. .759135, r=4 .608495.. .822475. These are maxima up to t=80, not asymptotic values.
- r=1: 100x seed reduction from 1e-3 to 1e-5 gives mean delay 16.018303 +/- .081252 SE, then to 1e-7 gives 15.975111 +/- .098298; SC88 uniform-background linear estimate 15.469059. First 1% crossing peaks mostly k=5,6.
- r=4: corresponding delays 20.300567 +/- .096729 and 19.796027 +/- .018840; linear estimate 19.606647. First crossing peaks k=3,4 in smallest seed case.
- At eps=1e-7 golden/non-golden crossing times for p=0,1,2: r=1 (52.9663,55.5801),(52.3386,54.9781),(52.9235,55.6310); r=4 (66.2260,65.5198),(64.4487,63.7911),(64.1927,63.5801). Opposite ordering with dispersion; no universal golden advantage. These are deterministic paired examples, not statistical estimates of a universal effect. SEs above are descriptive across pooled deterministic and random preparations, not population inference.
- Folded spatial wavenumber ratios (strongest / second strongest forbidden spectral bin, not temporal frequencies) at eps=1e-7 and first crossing: r=1 mostly 1.2 or .8333, one 1.6667; r=4 .75 or 1.3333. No evidence for robust scale-independent selection. These discrete ratios are not a prime-spectrum comparison or proof against other models.

## Exact replay
~~~python
import numpy as np
rng=np.random.default_rng(901205); N=64;j=np.arange(N);q=np.minimum(j,N-j);d=4*np.sin(np.pi*j/N)**2
rho=np.array([.5,.5,1.]);base=np.sqrt(rho)[None,:,None];phi=(1+np.sqrt(5))/2;m=8;bad=j%m!=0
S=[];B=[];labels=[]
for p in (0,1,2):
 for k in range(6):
  w=(1+q)**(-p/2);beta=rng.random((3,N)) if k<4 else [phi**-2,np.sqrt(2)-1][k-4]*(j[None,:]**2+np.arange(3)[:,None]*j)
  f=w*np.exp(2j*np.pi*beta);f[:,0]=0
  a=np.fft.ifft(f*bad,axis=-1);b=np.fft.ifft(f*(~bad),axis=-1)
  S.append(a/np.sqrt(np.mean(abs(a)**2)));B.append(b/np.sqrt(np.mean(abs(b)**2)));labels.append((p,k))
S=np.array(S);B=np.array(B)
def run(r,eps,dt):
 G=np.array([[.3,.3,.3],[.3,.3,-.3],[.3,-.3,0.]])
 ds=np.array([d,d,r*d]);P=np.exp(-.5j*dt*ds)
 a=base+1e-3*B+eps*S;a*=np.sqrt(rho[None,:,None]/np.mean(abs(a)**2,axis=-1,keepdims=True))
 times=np.arange(round(80/dt)+1)*dt;hist=[];peaks=[];rat=[];err=0.;ne=0.;H0=None
 for t in times:
  f=np.fft.fft(a,axis=-1)/N;pw=abs(f)**2;den=abs(a)**2
  H=np.sum(ds*pw,axis=(-1,-2))+.5*np.mean(np.sum(den*np.einsum('ij,bjk->bik',G,den),axis=1),axis=-1)
  if H0 is None:H0=H
  err=max(err,np.max(abs(H-H0)));ne=max(ne,np.max(abs(pw.sum(axis=-1)-rho)))
  sp=pw[:,:2,:].sum(axis=1);hist.append(sp[:,bad].sum(axis=1));sp[:,~bad]=0
  peaks.append(q[sp.argmax(axis=1)])
  fold=sp[:,1:N//2+1].copy();fold[:,:-1]+=sp[:,-1:N//2:-1];order=np.argsort(fold,axis=1)[:,-2:]+1;rat.append(order[:,1]/order[:,0])
  if t==times[-1]:break
  a=np.fft.ifft(P*np.fft.fft(a,axis=-1),axis=-1);a*=np.exp(-1j*dt*np.einsum('ij,bjk->bik',G,abs(a)**2-rho[None,:,None]));a=np.fft.ifft(P*np.fft.fft(a,axis=-1),axis=-1)
 hist=np.array(hist);peaks=np.array(peaks);rat=np.array(rat)
 mask=hist>=.01;ix=mask.argmax(axis=0);valid=mask.any(axis=0);ii=np.arange(len(S));prev=np.maximum(ix-1,0);den=hist[ix,ii]-hist[prev,ii];frac=np.divide(.01-hist[prev,ii],den,out=np.zeros_like(den),where=den!=0)
 return np.where(valid,times[prev]+dt*frac,np.nan),np.where(valid,peaks[ix,ii],-1),np.where(valid,rat[ix,ii],np.nan),hist.max(axis=0),err,ne
for r in (1,4):
 fine=[]
 for eps in (0.,1e-3,1e-5,1e-7):
  a=run(r,eps,.04);b=run(r,eps,.02);fine.append(b);good=np.isfinite(b[0]);assert np.array_equal(np.isfinite(a[0]),good)
  ref=np.max(abs(a[0][good]-b[0][good]),initial=0.);assert b[-1]<1e-10 and b[-2]<.001 and ref<.05
  print('r eps',r,eps,'H norm refine',b[-2],b[-1],ref,'peak leak',min(b[3]),max(b[3]),'cross',np.round(b[0],4),'k',b[1],'ratios',np.round(b[2],4))
  if eps==0:assert max(b[3])<1e-20
 db=r*d;lam=np.sqrt(np.maximum(0,(np.sqrt((d*d-db*db)**2+16*.3**2*d*db)-(d*d+db*db))/2));print('lambda',max(lam[bad]),'predicted delay',np.log(100)/max(lam[bad]))
 for a,b in zip(fine[1:],fine[2:]):
  lag=b[0]-a[0];print('lag mean,SE,range',np.nanmean(lag),np.nanstd(lag,ddof=1)/np.sqrt(np.isfinite(lag).sum()),np.nanmin(lag),np.nanmax(lag))
print('trajectories',2*4*2*len(S))
~~~

## Manager handoff / RESUME HERE
Autonomous mixing outside a translation sector can be macroscopically strong at finite nonzero perturbation but there is an exact finite-time continuity bound and material-dependent delay. No prime frequencies or zeta amplitudes encoded; no arithmetic hierarchy obtained. Choice of ring, Hamiltonian, material parameters and perturbation ensembles by investigator; no matched energy, laboratory validation, size sweep or uniform-in-N escape result. Numerical peak values not independently refined, only crossing time and invariant diagnostics. No arithmetic-specific fundamental physical law and no decisive falsification of the broad hypothesis. Next: test whether spatial-frequency selection survives continuum size scaling at fixed physical dispersion and density, with temporal spectral observables distinguished from spatial FFT bins; compare independent generic controls. Preserve previous results. No routine user notification requested.