# SC91 — physical length scaling and independent temporal spectrum
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the linearized dispersion result and finite sandbox observations; P1/G1 OPEN. Preflight branch observed 04a22560044985069ba739d00e6d446ee7aa8b4c; read AGENTS.md, continuity/state/log/protocol excerpts, manager BOARD (M89 and handoff), and exact SC90 commit b9c031e48acf6c2ad4830ff23284430bdd3ac2a8. SC90's leakage bound is a prior result, not rediscovered here. Full historical transcripts, native CI and all auxiliary archives not recovered; no claim of literature novelty. Dedicated research only; no edits to other lanes, old physical gates, schedules or workflows.

## Derived continuum instability scale
Use SC90's autonomous Hamiltonian i z_t=D z+diag(G(|z|²-rho))z, with real symmetric G=[[g,g,g],[g,g,-g],[g,-g,0]], rho=(1/2,1/2,1), positive g; D_j=(d,d,r d), r>0. On a ring of physical circumference L and mesh a=L/N, d=4 sin²(ka/2)/a² in normalized units, k=2 pi j/L. In the continuum d=k² (or d=κ k² when restoring a dispersion coefficient with dimensions length²/time). Independent species actions and Hamiltonian are conserved. Set z=sqrt(rho)+u+iv; linearization gives u_t=D v, v_t=-(D+2C)u, C=diag(sqrt(rho))G diag(sqrt(rho)). Symmetric source/receiver coordinate decouples and is stable for d>0; antisymmetric coordinate couples to mediator with C off diagonal g and diagonal zero. Its two squared growth eigenvalues are minus the eigenvalues of D(D+2C). Therefore the positive branch is
lambda²(d)=[d sqrt((1-r²)² d²+16g²r)-(1+r²)d²]/2.
It is positive precisely for 0<d<2g/sqrt(r). This is SC88/90's growth expression, now optimize over continuous physical d rather than bin index. Put A=(1-r²)², B=16g²r, C0=1+r². Interior stationarity is (2A d²+B)/sqrt(A d²+B)=2 C0 d. Squaring (both sides positive) gives B²=16r² d²(A d²+B), strictly increasing RHS on positive d; its unique solution d*=2g/(1+r) is inside the unstable band. Both endpoints have zero growth, hence it is the unique maximum. Substitution gives lambda*=2g sqrt(r)/(1+r). For physical dispersion d=κ k², k*=sqrt(2g/[κ(1+r)]). For g=.3, κ=1, r=1 and 4, k*=.54772256 and .34641016, growth .3 and .24 respectively. Thus selection is a material-dependent physical wavelength rather than a fixed mode index; varying g or r continuously moves it. This is a linear perturbation prediction, not a prediction of late nonlinear temporal frequencies. In the laboratory g is a nonlinear frequency coefficient evaluated at the stated background density; r is a dispersion ratio. No primes or zeta data in dynamics.

## Executed experiment and observations
Local Python/NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/sc91.py, exit 0, 108 nonlinear trajectories. L=32,64,128; mesh a=1 and .5 at respective dt=.04 and .02, plus a=.5 at dt=.01. r=1,4. Six preparations per condition: p=0,2 power-law amplitude, with random phase, golden chirp, irrational non-golden chirp, in that order. Seed bandwidth |k|<=2 in physical coordinates; independently normalized species actions; within each L identical Fourier seed data across grids. Distinct L use different random seeds; not identical realizations across L. Fixed t=100. First 1% nonzero Fourier source+receiver action crossing; largest nonzero spatial bin at that crossing; peak absolute nonzero action at sampled times. Independently measure local source+receiver density temporal series at x=0, sample .2; subtract mean and Hann-window [50,100), angular frequency bin width 2 pi/50=.1256637. Temporal peak is not a spatial bin or an eigenfrequency estimate from the linearized matrix. Coarse and fine mesh differences reflect combined space/time changes; fine-grid timestep comparison isolates timestep error.

Fine-grid dt=.01 receipt (arrays follow p=0 random/golden/non-golden, p=2 random/golden/non-golden):
L32 r1: crossing [27.6074,30.5001,28.2207,29.4656,29.6489,27.6394]; k [ .58905,.39270,.58905,.58905,.39270,.58905 ]; omega [.50265,.25133,.12566,.12566,.12566,.37699]; strongest temporal power fraction [.4108,.3822,.377,.252,.3922,.3076].
L32 r4: crossing [36.3075,35.4058,34.8268,37.9282,34.1834,33.5999]; k all .39270; omega [.62832,.50265,.75398,.62832,.50265,.75398]; fraction [.2523,.3605,.1932,.2916,.3553,.172].
L64 r1: crossing [30.7266,29.0614,32.9859,29.0709,28.58,32.1583]; k [.49087,.58905,.39270,.49087,.49087,.39270]; omega [.50265,.12566,.50265,.25133,.12566,.50265]; fraction [.3251,.4329,.3271,.3947,.4846,.4617].
L64 r4: crossing [39.552,37.0556,35.0969,33.369,35.7456,33.8631]; k [.39270,.39270,.39270,.29452,.39270,.39270]; omega [.12566,.25133,.62832,.12566,.25133,.75398]; fraction [.3355,.4867,.2626,.4085,.5173,.2093].
L128 r1: crossing [29.4995,29.3952,29.8586,29.0079,28.9265,29.3589]; k [.49087,.53996,.58905,.49087,.53996,.44179]; omega [.25133,.12566,.50265,.37699,.62832,.37699]; fraction [.3924,.2265,.3128,.2417,.2669,.2901].
L128 r4: crossing [36.6612,36.5022,36.6584,35.3603,35.285,35.5231]; k [.29452,.34361,.39270,.29452,.34361,.39270]; omega [.62832,.50265,.25133,.37699,.50265,.25133]; fraction [.22,.3543,.2869,.3382,.3433,.3089].

All programmed assertions succeeded. Max fine Hamiltonian error 4.430994664128551e-6, max fine species action error 1.13509202037676e-12; max crossing-time timestep refinement .00027665300740409293, max combined mesh/time crossing shift .13298966327457862. All fine-grid temporal peak bins were unchanged under timestep halving; they are NOT all unchanged across spatial meshes (e.g. L32 r1 random p0 changes .12566 to .50265). At fine grid all peak nonzero source+receiver wave action lies between .7450 and .9961; finite observation maxima, not asymptotic transfer. At L128 mean k at first crossing r1 ~.5154 and r4 .3436; finite initial seeds shift individual peaks from ideal maximizer. Dominant temporal bins vary with initial phase/power, physical parameters and grid, even for identical onset spatial k; maximum fraction .5173 on fine grid, no isolated universal temporal line. Golden versus non-golden onset ordering reverses with L and r; one random control per p and size, no inference of population uncertainty or universal effect. Discrete spectral bin resolution, one window, two meshes and deterministic controls limit inference. No fitted constants, no arithmetic target encoded; no comparison against zeta-zero frequencies claimed.

## Replay (exact executed source)
~~~python
import numpy as np
rho=np.array([.5,.5,1.]); G=np.array([[.3,.3,.3],[.3,.3,-.3],[.3,-.3,0.]])
phi=(1+np.sqrt(5))/2
# Physical length L, fixed physical seed bandwidth 2, matched Fourier initial data across meshes.
# 6 preparations: two power exponents, three phase controls.
def run(L,N,r,dt):
 j=np.fft.fftfreq(N)*N; k=2*np.pi*j/L; a=L/N; d=4*np.sin(k*a/2)**2/a**2; ds=np.array([d,d,r*d]); P=np.exp(-.5j*dt*ds)
 J=np.arange(-int(L/np.pi),int(L/np.pi)+1); J=J[J!=0]; K=2*np.pi*J/L; rng=np.random.default_rng(9100+L)
 z=[]
 for p in (0,2):
  for c in range(3):
   phase=rng.uniform(0,2*np.pi,(3,len(J))) if c==0 else 2*np.pi*[phi**-2,np.sqrt(2)-1][c-1]*(J[None,:]**2+np.arange(3)[:,None]*J)
   f=np.zeros((3,N),complex); f[:,J%N]=(1+abs(K))**(-p/2)*np.exp(1j*phase)
   f/=np.sqrt(np.sum(abs(f)**2,axis=-1,keepdims=True)); x=np.sqrt(rho[:,None])*(1+1e-4*N*np.fft.ifft(f,axis=-1));x*=np.sqrt(rho[:,None]/np.mean(abs(x)**2,axis=-1,keepdims=True)); z.append(x)
 z=np.array(z); H0=None; err=0.; norm=0.; first=np.full(6,np.nan); peak=np.zeros(6); prev=np.zeros(6); traces=[]; sample=int(round(.2/dt)); spec=[]
 for it in range(round(100/dt)+1):
  t=it*dt; den=abs(z)**2; f=np.fft.fft(z,axis=-1)/N; pw=abs(f)**2; sp=pw[:,:2,:].sum(axis=1); leak=sp[:,1:].sum(axis=1)
  if it%sample==0:
   H=np.sum(ds*pw,axis=(-1,-2))+.5*np.mean(np.sum(den*np.einsum('ij,bjk->bik',G,den),axis=1),axis=-1)
   if H0 is None:H0=H
   err=max(err,np.max(abs(H-H0)));norm=max(norm,np.max(abs(pw.sum(axis=-1)-rho))); traces.append(den[:,:2,0].sum(axis=1));peak=np.maximum(peak,leak)
  mask=np.isnan(first)&(leak>=.01); first[mask]=t-dt+dt*(.01-prev[mask])/(leak[mask]-prev[mask]); sp[:,0]=0
  if np.any(mask):
   for ix in np.flatnonzero(mask): spec.append((ix,abs(k[sp[ix].argmax()])))
  prev=leak
  if it==round(100/dt):break
  z=np.fft.ifft(P*np.fft.fft(z,axis=-1),axis=-1);z*=np.exp(-1j*dt*np.einsum('ij,bjk->bik',G,abs(z)**2-rho[None,:,None]));z=np.fft.ifft(P*np.fft.fft(z,axis=-1),axis=-1)
 # Temporal local source+receiver density power spectrum in fixed late window [50,100), not spatial bins.
 y=np.array(traces)[250:500];y-=y.mean(axis=0); y*=np.hanning(len(y))[:,None]; s=abs(np.fft.rfft(y,axis=0))**2;s[0]=0;freq=2*np.pi*np.fft.rfftfreq(len(y),.2); fpk=freq[s.argmax(axis=0)]
 # fraction of power in strongest temporal bin, not a coherence proof
 concentration=s.max(axis=0)/s.sum(axis=0)
 spatial=np.array([v for _,v in sorted(spec)]); assert len(spatial)==6 and np.all(np.isfinite(first));assert norm<1e-9
 db=r*d;lam=np.sqrt(np.maximum(0,(np.sqrt((d*d-db*db)**2+16*.3**2*d*db)-(d*d+db*db))/2));pred=abs(k[lam.argmax()]);return first,spatial,peak,fpk,concentration,err,norm,pred
if __name__=='__main__':
 for L in (32,64,128):
  for r in (1,4):
   # dx=1 and .5, second time resolution on fine grid
   A=run(L,L,r,.04);B=run(L,2*L,r,.02);C=run(L,2*L,r,.01)
   for N,dt,x in ((L,.04,A),(2*L,.02,B),(2*L,.01,C)):
    print('L N r dt',L,N,r,dt,'first',np.round(x[0],4),'spatial',np.round(x[1],5),'peak',np.round(x[2],4),'omega',np.round(x[3],5),'conc',np.round(x[4],4),'H norm pred',x[5:])
   print('time refinement crossing',np.max(abs(B[0]-C[0])),'temporal peak delta',np.max(abs(B[3]-C[3])),'mesh crossing delta',np.max(abs(A[0]-B[0])))
   assert np.max(abs(B[0]-C[0]))<.02 and C[5]<.002
~~~

## Manager handoff / RESUME HERE
Physical length increase separates fixed physical wavelength from Fourier bin index. Late local temporal readout does not inherit the spatial instability peak as a universal clock. Scope: investigator-chosen Hamiltonian, periodic ring, g/r, seed controls, single local observable, no matched initial energies, not a continuum convergence theorem, no laboratory calibration. This is conventional wave instability and finite numerical control, no substantial new fundamental discovery or decisive falsification of broad RH-as-physics. Next: test spatiotemporal dynamic structure factor and scale-dependent coherence using independent windows and ensemble controls, or retire this Hamiltonian as a direct arithmetic generator if no scale-invariant temporal signatures survive material changes; manager to audit. No routine notification requested.