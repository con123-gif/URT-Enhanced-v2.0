# SC90 — current-controlled transverse instability and algebraic conversion at zero carrier curvature
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact dispersion and two-mode solution; P1/G1 OPEN. Prior SC89 51c6e50ff6eec452497e90ae00afa69f3bf15ad5 read actual commit diff; SC88 0957a89753fde112f997646b4dff692ded02ca17 and SC87 753da6c40332b6f0faeb0d718f8922cd648e2ddd prior references, not rerun here. Read AGENTS a45bff80, continuity 61459cfd, protocol ca67d897, state 91e1c96f and log 4fccb595 excerpts, SPIRAL_COMPUTATION b5cf0ec0, targeted BOARD search and latest manager M87 (board blob 1b52819e7cb5dc4c2ddc5cd6b5ed421654f8cb4e). No exhaustive archive or original historical transcript recovery, no independent CI receipt. Separate RH lane per user override; no physical gate, workflow, schedule or old research changes.

## Exact mechanism
Extend SC89 to a uniform-density current-carrying plane wave on the same reciprocal ring. All three dispersion coefficients equal (r=1, unit hopping chosen as inverse-time unit). Carrier angle alpha=2*pi*K/N; positive lattice Laplacian d(k)=2-2*cos(k). Remove common carrier exp(i*alpha*x-i*d(alpha)*t) and species constant nonlinear phases. Relative complex envelopes obey
 i adot_i = D_alpha a_i + a_i sum_j G_ij (|a_j|^2-rho_j),
 D_alpha(k)=d(alpha+k)-d(alpha), G=[[u,u,g],[u,u,-g],[g,-g,0]], rho=(1/2,1/2,1), u,g>0.
The physical kinetic energy is nonnegative before the rotating-frame shift. H_rot=sum D_alpha(k)|ahat_i(k)|^2 + (1/2) mean (dens-rho)^T G(dens-rho) differs from physical energy by conserved charges and constants. Each species action and H_rot conserved. Uniform envelope sqrt(rho) is an exact solution. D_alpha has real even part B=4 cos(alpha) sin^2(k/2) and real odd part A=2 sin(alpha) sin(k). In the real/imaginary perturbation variables (Q,P) in Fourier space, density coupling C=diag(sqrt(rho)) G diag(sqrt(rho)), whose orthogonal eigenvalues are u,g,-g. For each eigenvalue c:
 Qdot=-i A Q+B P; Pdot=-i A P-(B+2c)Q.
Thus eigenvalues -i A +/- sqrt(-B(B+2c)). Growth requires opposite signs of B and B+2c. At positive curvature (cos(alpha)>0) only the negative branch c=-g is unstable; at negative curvature positive branches u,g can be unstable. At alpha=pi/2 (N divisible by four), B=0 exactly, every mode has purely imaginary eigenvalues, with generally nontrivial Jordan shear: Q(t)=exp(-iAt) Q(0), P(t)=exp(-iAt)(P(0)-2c t Q(0)). This is not nonlinear stability; it excludes exponential growth of the linearization at that exact carrier. Small broadband density perturbations have polynomial rather than exponential early growth. The fastest modes and growth depend on carrier and independent interaction coefficients, not a universal arithmetic ratio. For continuum k, when the target is in band, positive-curvature fastest B=g, negative-curvature fastest B=-max(u,g); finite ring picks discrete closest B in branch. No universal golden scaling.

Exact nonlinear algebraic conversion: in the relative period-two sector only k=0,pi are populated (SC89 translation symmetry). At alpha=pi/2, D_alpha vanishes on both; hence arbitrary even/odd envelope values a_i^e,a_i^o evolve only by local phase, at constant density and frequencies omega_i^e,o=sum_j G_ij(|a_j^e,o|^2-rho_j). Set Delta_i=omega_i^e-omega_i^o. The opposite-carrier action is
 |ahat_i(pi,t)|^2 = (|a_i^e|^2+|a_i^o|^2-2 Re[a_i^e conj(a_i^o) exp(-i Delta_i t)])/4.
For positive real initial values close to sqrt(rho_i), the first maximum is at pi/|Delta_i| if Delta_i !=0, tending to rho_i as density modulation vanishes. If all initial densities match on the two sublattices, Delta_i=0 and no action redistribution occurs, even with a phase modulation. This is exact, autonomous, finite absolute conversion on an inverse-seed timescale, in contrast to the logarithmic instability-onset timescale. It is inside a prepared period-two sector, not spontaneous escape from it, and does not generate a broadband logarithmic spectrum. For a_i^e/o proportional to sqrt(rho_i) +/- eps v_i, with normalization to each rho_i, Delta_i = sum_j G_ij * 4 sqrt(rho_j) eps v_j rho_j/(rho_j+eps^2 v_j^2). Nonzero leading coefficient gives peak time proportional to eps^-1. No nonlinear stability assertion for arbitrary noise at these long times.

## Local executed experiment
NumPy Strang splitting in local container, OPENBLAS_NUM_THREADS=1 python /tmp/sc90.py, with appended independent-noise block subsequently run by executing the same definitions and the appended block. N=64, u=.3, g=.2. Twelve broadband phase preparations (two independent random, golden and sqrt(2)-1 quadratic chirps for each p=0,1,2 power envelope), action-normalized but energies not matched. Fixed alternating seed v=(1,-.6,.4); broadband noise excludes relative modes 0 and 32. Forbidden action L sums all three species outside these modes (total action 2, not receiver-only yield or normalized percent). First crossing threshold L=1e-4. Time refinement .04/.02. All programmed assertions passed. 336 primary trajectories, 7 exact sector controls (fine step only), 12 exact period-two replay trajectories, 324 independent noise/control trajectories =679 total. The replay uses numerical approximations, not interval enclosures.

At K=0,8,14,16,18,24,32 predicted fastest growth rates respectively .19670444,.19725680,.19990230,0,.29967034,.29926328,.29770203. Corresponding relative peak index 5,5,11, none,14,7,6; branch -g for first three, u for last three. K=16 floating cosine produced a spurious ~9.90e-9 printed rate; exact B=0 by geometry. At t=10, maximum relative complex tangent prediction discrepancy .00103114731 across 168 refined broadband trajectories. Primary max fine absolute H_rot drift 8.25184876e-5, max species-action drift 1.12132525e-13, crossing refinement .0009105841. At K=16 no crossing by t=60 even for eps=1e-4 (L at t60 range 1.08925e-5..1.53945e-5); eps=1e-6 gives range 1.08990e-9..1.54217e-9. Other carriers show exponential growth and some subsequent large absolute redistribution. Golden versus non-golden phases did not uniformly win: e.g. first peak index at K=14 ranges 9..13; phase controls not a fully energy-matched golden hypothesis test, do not infer universal phase ranking. Exact forbidden-sector controls L<1e-20.

Independent noise block: fixed alternating eps=1e-4; vary forbidden noise 1e-4,1e-6,1e-8. All 12 seeds crossed by t90 for K=0,18, none for K=16. Mean crossing times for K=0: 32.16955,56.47884,80.15685; successive lags 24.30930 +/- .10340 and 23.67801 +/- .02283 (descriptive SE across mixed deterministic and random preparations; fastest-mode prediction log(100)/lambda=23.4116 approximately). K=18 means 20.09164,36.13238,51.84194; lags 16.04074 +/- .06339,15.70956 +/- .05166 (prediction 15.37 approximately). Removing alternating seed at same noise changes crossing time by at most .000701 (K0) or .000035 (K18); no such crossing at K16. At K16, final L ranges 2.42556e-5..3.43588e-5, 2.43741e-9..3.45821e-9, 2.43752e-13..3.45842e-13, consistent with quadratic noise dependence at fixed T. Max crossing refinement .0010967823, max fine absolute H_rot discrepancy including no-sector controls 9.10198594e-5. Late nonlinear spectra not fully compared across steps; no infinite-time or thermodynamic limit inferred.

Exact density-modulated period-two positive control K=16 at eps=.01,.001,.0001: first peak times 476.5237004,4764.2487334,47642.3885055; species-1 opposite-carrier action .49990002,.49999900,.49999999 of conserved .5. Equal-density phase-only controls have max opposite-carrier action <2 eps^2 after t=1/eps, as exactly predicted. Max field discrepancy versus exact solution 4.80253246e-10; here the linear subflow is identity on the exact sector, so long steps are valid for this special control, not for broadband. Analytic degeneracy explicitly removes roundoff at relative indices 0,32. Full nonlinear noisy evolution to inverse-seed times is untested.

## Replay (exact executed source, including appended block)
~~~python
import numpy as np
rng=np.random.default_rng(901205)
N=64; j=np.arange(N); q=np.minimum(j,N-j); rho=np.array([.5,.5,1.]); b=np.sqrt(rho)[None,:,None]
u=.3; g=.2; G=np.array([[u,u,g],[u,u,-g],[g,-g,0.]])
C=np.sqrt(rho[:,None]*rho[None,:])*G; c,V=np.linalg.eigh(C); phi=(1+np.sqrt(5))/2
assert np.max(abs(c-np.array([-g,g,u])))<1e-14
S=[];labels=[]
for p in (0,1,2):
 for k in range(4):
  phase=rng.random((3,N)) if k<2 else ([phi**-2,np.sqrt(2)-1][k-2])*(j[None,:]**2+np.arange(3)[:,None]*j)
  z=np.fft.ifft((1+q)**(-p/2)*np.exp(2j*np.pi*phase),axis=-1);z[...,]=z-z.mean(axis=-1,keepdims=True);z/=np.sqrt(np.mean(abs(z)**2));S.append(z);labels.append((p,k))
S=np.array(S)
# Relative carrier frame, all species have equal nearest-neighbour dispersion.
def dispersion(K):
 k=2*np.pi*j/N; alpha=2*np.pi*K/N
 return 2*np.cos(alpha)-2*np.cos(alpha+k),2*np.sin(alpha)*np.sin(k),4*np.cos(alpha)*np.sin(k/2)**2

def prep(eps,noise=None):
 z=b+eps*S
 if noise is not None:
  # fixed small alternating density perturbation and independent out-of-sector noise
  f=np.fft.fft(S,axis=-1);f[...,::32]=0
  z=b+eps*np.array([1.,-.6,.4])[None,:,None]*(-1.)**j+noise*np.fft.ifft(f,axis=-1)
 return z*np.sqrt(rho[None,:,None]/np.mean(abs(z)**2,axis=-1,keepdims=True))

def tangent(z,K,t):
 _,A,B=dispersion(K); a=z-b
 Q=np.einsum('ij,bjk->bik',V.T,np.fft.fft(a.real,axis=-1)/N);P=np.einsum('ij,bjk->bik',V.T,np.fft.fft(a.imag,axis=-1)/N)
 s=-B*(B+2*c[:,None]); pos=s>1e-14; neg=s< -1e-14; w=np.sqrt(abs(s));co=np.ones_like(s);sn=np.full_like(s,t);co[pos]=np.cosh(w[pos]*t);sn[pos]=np.sinh(w[pos]*t)/w[pos];co[neg]=np.cos(w[neg]*t);sn[neg]=np.sin(w[neg]*t)/w[neg]
 # eigenvalue of relative dispersive shift has odd part A
 phase=np.exp(-1j*A*t);Q1=phase*(co*Q+B*sn*P);P1=phase*(co*P-(B+2*c[:,None])*sn*Q)
 return np.einsum('ij,bjk->bik',V,Q1+1j*P1)

def simulate(z,K,T,dt,th=1e-4):
 D,A,B=dispersion(K);P=np.exp(-.5j*dt*D);a=z.copy();n=len(a);cross=np.full(n,np.nan);peak=np.full(n,-1);err=0.;ne=0.;forbidden=np.ones(N,bool);forbidden[::32]=False;prev=np.zeros(n);res={}
 def measure(a):
  f=np.fft.fft(a,axis=-1)/N;pow=abs(f)**2;dens=abs(a)**2
  # rotating frame Hamiltonian, conserved after subtracting fixed charges
  H=np.sum(D*pow,axis=(-1,-2))+.5*np.mean(np.sum((dens-rho[None,:,None])*np.einsum('ij,bjk->bik',G,dens-rho[None,:,None]),axis=1),axis=-1)
  return f,H,np.max(abs(pow.sum(axis=-1)-rho)),pow
 H0=measure(a)[1]
 for i in range(round(T/dt)+1):
  f,H,ner,pow=measure(a);err=max(err,np.max(abs(H-H0)));ne=max(ne,ner);side=pow[:,:2,1:].sum(axis=(1,2));leak=pow[:, :,forbidden].sum(axis=(1,2));now=i*dt
  val=leak
  mask=np.isnan(cross)&(val>=th)
  if i and np.any(mask):
   cross[mask]=now-dt+dt*(th-prev[mask])/(val[mask]-prev[mask]);p=pow[:,:,forbidden].sum(axis=1);peak[mask]=q[forbidden][np.argmax(p[mask],axis=1)]
  prev=val
  if any(abs(now-t)<dt/10 for t in [10.,20.,T]):res[round(now,8)]=(f.copy(),side.copy(),leak.copy())
  if i==round(T/dt):break
  a=np.fft.ifft(P*np.fft.fft(a,axis=-1),axis=-1);a*=np.exp(-1j*dt*np.einsum('ij,bjk->bik',G,abs(a)**2-rho[None,:,None]));a=np.fft.ifft(P*np.fft.fft(a,axis=-1),axis=-1)
 return cross,peak,err,ne,res

maxerr=maxnorm=maxref=maxtan=0.;num=0
for K in (0,8,14,16,18,24,32):
 D,A,B=dispersion(K);lam=np.sqrt(np.maximum(0,-B*(B+2*c[:,None])));i,k=np.unravel_index(np.argmax(lam),lam.shape);print('carrier',K,'pred rate',lam[i,k],'peak',q[k],'branch',c[i]);
 for eps in (1e-4,1e-6):
  z=prep(eps,noise=eps) # in- and out-of-sector amplitudes scaled together
  a=simulate(z,K,60,.04);v=simulate(z,K,60,.02);num+=2*len(z)
  assert np.array_equal(np.isfinite(a[0]),np.isfinite(v[0]));good=np.isfinite(v[0]);delta=max(abs(a[0][good]-v[0][good]),default=0.);maxref=max(maxref,delta);maxerr=max(maxerr,v[2]);maxnorm=max(maxnorm,v[3]);assert delta<.05 and v[2]<2e-3 and v[3]<1e-9
  # Compare complex Fourier perturbations before nonlinear saturation (t=10).
  t=10.;pred=tangent(z,K,t);actual=v[4][t][0].copy();actual[...,0]-=b[...,0];rel=np.sqrt(np.sum(abs(actual-pred)**2,axis=(1,2))/np.sum(abs(pred)**2,axis=(1,2)));maxtan=max(maxtan,max(rel));assert max(rel)<.08
  print(' eps',eps,'cross range', (min(v[0][good]),max(v[0][good])) if good.any() else None,'peak',v[1].tolist(),'tan max',max(rel),'end leak',min(v[4][60.][2]),max(v[4][60.][2]),'ref',delta)
 # pure translation sector with fixed small alternating seed: no forbidden action
 z=prep(1e-4,noise=0.)[:1];a=simulate(z,K,60,.02);num+=1;assert a[4][60.][2][0]<1e-20
# Special exact resonant period-two solutions at K=N/4: real density imbalance,
# relative phase winds despite exactly zero curvature; compare phase-only control.
for eps in (1e-2,1e-3,1e-4):
 for typ in ('density','phase'):
  if typ=='density': z=prep(eps,noise=0.)[:1]
  else: z=b*np.exp(1j*eps*np.array([1.,-.6,.4])[None,:,None]*(-1.)**j)
  dens=abs(z)**2;freq=np.einsum('ij,bjk->bik',G,dens-rho[None,:,None]);delta=freq[0,:,0]-freq[0,:,1];peak_t=np.pi/abs(delta[0]) if typ=='density' else 1/eps
  exact=z*np.exp(-1j*peak_t*freq);f=np.fft.fft(exact,axis=-1)/N;side=abs(f[0,:,32])**2
  # integrate with 1000 steps; exact linear subflow is identity on two-mode sector,
  # so long time step is valid here (not a broadband simulation).
  def step(dt,n):
   a=z.copy();D=dispersion(16)[0];D[::32]=0. # exact analytic degeneracy removes roundoff only
   P=np.exp(-.5j*dt*D)
   for k in range(n):
    a=np.fft.ifft(P*np.fft.fft(a,axis=-1),axis=-1);a*=np.exp(-1j*dt*np.einsum('ij,bjk->bik',G,abs(a)**2-rho[None,:,None]));a=np.fft.ifft(P*np.fft.fft(a,axis=-1),axis=-1)
   return a
  a=step(peak_t/1000,1000);v=step(peak_t/2000,2000);num+=2
  err=max(np.max(abs(a-exact)),np.max(abs(v-exact)));assert err<1e-6
  if typ=='density':assert side[0]>.499
  else:assert max(side)<2*eps**2
  print('exact period-two',typ,eps,'time',peak_t,'side',side,'field error',err)
print('integrations',num,'max fine energy discrepancy',maxerr,'max norm',maxnorm,'crossing refine',maxref,'early tangent relative discrepancy',maxtan)
# Independent sector/noise magnitudes. Keep the alternating seed fixed and vary
# only forbidden noise, then compare with no alternating seed at the same noise.
for K in (0,16,18):
 fixed=[]
 for noise in (1e-4,1e-6,1e-8):
  z=prep(1e-4,noise=noise);a=simulate(z,K,90,.04);v=simulate(z,K,90,.02);num+=2*len(z)
  good=np.isfinite(v[0]);assert np.array_equal(good,np.isfinite(a[0]));ref=max(abs(a[0][good]-v[0][good]),default=0.);assert ref<.1 and v[2]<.002 and v[3]<1e-9
  null=simulate(prep(0.,noise=noise),K,90,.02);num+=len(z);common=good&np.isfinite(null[0]);delta=max(abs(v[0][common]-null[0][common]),default=0.)
  fixed.append(v[0]);print('fixed sector',K,noise,'hits',sum(good),'mean',np.mean(v[0][good]) if good.any() else None,'max crossing refinement',ref,'max sector seed crossing change',delta,'end leak',min(v[4][90.][2]),max(v[4][90.][2]),'energy',v[2], 'no-sector energy',null[2]);assert null[2]<.002 and null[3]<1e-9
 if K!=16:
  for a,v in zip(fixed,fixed[1:]):
   good=np.isfinite(a)&np.isfinite(v);d=v[good]-a[good];print('fixed sector lag',K,len(d),np.mean(d),np.std(d,ddof=1)/np.sqrt(len(d)))
print('total integrations',num)
~~~

## Discriminating prediction / manager handoff / RESUME HERE
A reciprocal multicomponent tight-binding ring, with independently calibrated hopping and nonlinear density-frequency coefficients, can switch from exponential sideband growth to linear Jordan shear by preparing a pi/2 carrier phase winding. The exact period-two density modulation transfers almost the entire species action to the opposite physical carrier in time proportional to the inverse density seed, whereas phase-only modulation does not. Measure both action and timescale; use same material with carrier phase detuned, independent noise and phase-only controls. Uniform carrier, equal dispersions, precise nearest-neighbour dispersion and period-two density are investigator choices; no claim of natural selection, laboratory validation or novel fundamental law. Next derive transverse perturbation evolution about the actual time-dependent even/odd phase-winding solution, not the homogeneous linearization, at times proportional to inverse seed. Determine whether it retains the algebraic transfer in the presence of broadband noise and unequal dispersions; avoid claiming an arithmetic spectrum from engineered two-mode conversion. Current scoped mechanism is conventional nonlinear phase evolution and band-curvature instability, not substantial arithmetic-specific discovery or decisive falsification of the broad RH-as-physics hypothesis. No user notification requested.
