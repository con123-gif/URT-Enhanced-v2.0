# SC88 — spontaneous sideband selection in the reciprocal symmetric Kerr model
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for linear instability of the scoped Hamiltonian; P1/G1 OPEN. Manager handoff below. Source: SC87 commit 753da6c40332b6f0faeb0d718f8922cd648e2ddd, root AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 1ba824b667543fd58d23a82596952172e1315c00 (M85). Recovered conversation summaries: PS35 reciprocal geometry instability, PS58 rotating mediator/waveguides, PCT82/PCT85 elastic wavelength and local-mediator selection, P-U69 material-dependent instability band, P-U75 matched growth with different nonlinear outcomes, SC87 exact symmetric broadband conversion. These are prior reported results, not independently rerun; full historical transcripts, CI and hundreds of auxiliary files not exhaustively recovered. Distinct scope here: exact dressed-species spin/mediator instability dispersion and independently controllable peak in SC87's own Hamiltonian. No literature novelty claim, no old project changes.

## Analytic prediction: arbitrary weak reciprocal coupling generates a material-dependent wavelength
Set SC87 anisotropy e=0. Transform to dressed fields c+=(z+a)/sqrt(2), c-=(z-a)/sqrt(2). This is a unitary change of variables, not a target-spectrum input. Hamiltonian with real positive lattice Laplacians D, Db, common defocusing u>=0, real g:
H=<c+,Dc+>+<c-,Dc->+<b,Db b>+sum_j [u/2(n++n-)²+g n_b(n+-n-)].
The three separate actions and H are conserved; global finite-dimensional evolution follows from bounded norms. Uniform source-only configuration of SC87 corresponds to equal dressed densities Q/2 each and mediator density rho>0. Rotate out the constant chemical potentials u Q +/- g rho and 0; background amplitudes sqrt(Q/2),sqrt(Q/2),sqrt(rho) are then stationary. Time unit chosen independently, D and g times densities have frequency units (g has frequency/action-density units); no arithmetic frequency input.

For real/imag perturbations x,y of each amplitude and a nonzero lattice Fourier mode, x'=D_k y, y'=-K_k x, D_k=diag(d,d,d_b), K_k=D_k+2 diag(sqrt(n)) G diag(sqrt(n)), G=[[u,u,g],[u,u,-g],[g,-g,0]]. Passing to common and difference quadratures, the common-density branch has squared frequency d(d+2uQ). The difference-density and mediator branch is similar to the real symmetric matrix [[d²,2g sqrt(Q rho d d_b)],[2g sqrt(Q rho d d_b),d_b²]]. Similarity uses positive D_k, not valid at k=0, which separately has only zero eigenvalues (with possible phase drift). Its lower eigenvalue is negative exactly when d d_b < 4g²Q rho. The growth exponent squared is
lambda² = [sqrt((d²-d_b²)²+16g²Q rho d d_b)-(d²+d_b²)]/2
on this band. Outside the band the modes are oscillatory; at equality a zero mode requires separate marginal analysis. Thus arbitrarily weak g produces exponential linear sideband growth in a sufficiently large lattice with gapless dispersions; for finite N threshold is set by the smallest nonzero d d_b. The exactly homogeneous solution remains homogeneous, so a perturbation is necessary. This is not a universal nonlinear instability or saturation theorem.

For proportional dispersions d_b=r d, r>0, denote L=|g|sqrt(Q rho). The unstable band is 0<d<2L/sqrt(r). The *continuously available* fastest rate and dispersion value are lambda_max=2L sqrt(r)/(1+r), d_peak=2L/(1+r). Derive by setting x=d², y=lambda² in (x+y)(r²x+y)=4L² r x; discriminant in x is zero at maximum y, giving y=4L² r/(1+r)² and x=y/r. If the physical band does not contain d_peak, or k is discretized, maximize over available modes instead. For equal dispersions r=1, lambda²=d(2L-d). With nearest-neighbour dispersion d=4J sin²(ka/2), a=lattice spacing, weak-coupling physical peak k a ~ sqrt(2L/((1+r)J)), not a logarithmic hierarchy. This mechanism depends continuously on independently measurable densities, couplings, hopping and mediator mass/dispersion. A relative mediator-dispersion change at fixed source dispersion gives a direct discriminator: r=1 to r=4 shifts d_peak from L to 0.4L and lambda_max from L to 0.8L. This excludes a material-independent selected wavelength within this linear mechanism. The common Kerr coefficient drops out of this branch by symmetry; breaking the common-mode symmetry or allowing different species dispersions changes the calculation.

## Actual local execution
Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1 python /tmp/sc88.py. N=64, J=1, Q=rho=1, u=.3, perturbation amplitude 1e-7, times 0..8, 41 samples. 24 seeds (six independently random phases per p=0,1,2 power profile, plus quadratic golden and non-golden chirps per profile). Six coupling/dispersion cases, two numerical tolerances = 288 nonlinear trajectory integrations, compared to independent matrix-exponential linear flow and analytic dispersion. All assertions succeeded. Maximum absolute conserved energy-density/species-action discrepancy 8.881784197001252e-16 (absolute background-scale, not an accuracy certificate for tiny perturbation energy); fine maximum relative perturbation error 1.55938912909e-5; max relative tolerance refinement discrepancy 5.78726995902e-5; max projected growing-mode rate discrepancy 6.09496292044e-6. Finite growth measured at infinitesimal amplitude; no saturation or asymptotic nonlinear selection claimed.

Fine results: (g,r): peak positive mode, growth rate, number unstable positive modes
(0,1): none,0,0
(.15,1): 4,.1499832597673,5
(.3,1): 6,.2977020304384,8
(.6,1): 8,.5998316219112,11
(.3,.25): 7,.2397696797891,11
(.3,4): 4,.2348780066180,5

At p=0, fraction of final perturbation Fourier-quadrature power in predicted band (mean +/- SE for six random seeds; golden/non-golden):
(.15,1) .43630763 +/- .01657068; .36324573/.41336869
(.3,1) .80232735 +/- .01803851; .79641407/.83690450
(.6,1) .99629266 +/- .00054068; .99632045/.99825412
(.3,.25) .82027128 +/- .01954449; .81015591/.85734618
(.3,4) .70875877 +/- .02756607; .66827721/.69977865
At (.3,1), p=1 .94894886 +/- .00574955, .94415137/.95429147; p=2 .98415370 +/- .00205966, .98805239/.98920154. The increasing band fraction is partly prepared by low-mode power profiles. Not an absolute conversion measure; the absolute perturbation remains small. Neither golden phases nor primes occur in the evolution equation; chirps are only finite preparation controls with unmatched higher-order energies, six random samples descriptive uncertainty only. No universal golden advantage, laboratory validation or arithmetic-specific fundamental law. Investigator-selected geometry and coefficients. No CI or independent audit claimed.

Exact executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(881205)
phi=(1+np.sqrt(5))/2
N=64;j=np.arange(N);q=np.minimum(j,N-j);d=4*np.sin(np.pi*j/N)**2
u=.3;eps=1e-7;times=np.linspace(0,8,41)
def op(a,d): return np.fft.ifft(d*np.fft.fft(a,axis=-1),axis=-1)
# normalized real quadrature seeds in all three species, independent of target frequencies
seeds=[]; labels=[]
for p in (0,1,2):
 w=(1+q)**(-p/2)
 for k in range(6):
  a=np.fft.ifft(w*np.exp(2j*np.pi*rng.random((3,N))),axis=-1)
  a-=a.mean(axis=-1,keepdims=True); a/=np.sqrt(np.mean(abs(a)**2));seeds.append(a);labels.append((p,f'random{k}'))
 # quadratic phases rather than linear phase translations
 for name,beta in [('gold',phi**-2),('nongold',np.sqrt(2)-1)]:
  a=np.fft.ifft(w*np.exp(2j*np.pi*beta*(j[None,:]**2+np.arange(3)[:,None]*j)),axis=-1)
  a-=a.mean(axis=-1,keepdims=True);a/=np.sqrt(np.mean(abs(a)**2));seeds.append(a);labels.append((p,name))
S=np.array(seeds);n=len(S);rho=np.array([.5,.5,1.]);base=np.sqrt(rho)[None,:,None]
y0=base+eps*S
# exact co-rotating frame, removes chemical potentials. All norms and physical H still conserved.
def run(g,r,tol):
 db=r*d; ds=np.array([d,d,db]); G=np.array([[u,u,g],[u,u,-g],[g,-g,0.]])
 def rhs(t,y):
  a=y.reshape(n,3,N); delta=abs(a)**2-rho[None,:,None]
  return (-1j*(op(a,ds)+np.einsum('ij,bjk->bik',G,delta)*a)).ravel()
 def energy(a):
  dens=abs(a)**2
  return np.sum(np.real(a.conj()*op(a,ds))+.5*dens*np.einsum('ij,...jk->...ik',G,dens),axis=(-2,-1))/N
 sol=solve_ivp(rhs,(0,times[-1]),y0.ravel(),t_eval=times,method='DOP853',rtol=tol,atol=tol*.05);assert sol.success
 a=sol.y.T.reshape(-1,n,3,N); act=np.mean(abs(a)**2,axis=-1); H=energy(a)
 err=max(np.max(abs(act-act[0])),np.max(abs(H-H[0])))
 # real/imag perturbation Fourier coefficients; compare to independent linear flow per mode
 from scipy.linalg import expm
 delta0=y0-base; init=np.concatenate([np.fft.fft(delta0.real,axis=-1),np.fft.fft(delta0.imag,axis=-1)],axis=1)
 ref=np.empty_like(init); lam=[]; projerr=[]; growth=[]
 delta=a[-1]-base; actual=np.concatenate([np.fft.fft(delta.real,axis=-1),np.fft.fft(delta.imag,axis=-1)],axis=1)
 for k in range(N):
  D=np.diag(ds[:,k]);K=D+2*np.sqrt(rho[:,None]*rho[None,:])*G
  M=np.block([[np.zeros((3,3)),D],[-K,np.zeros((3,3))]])
  ref[:,:,k]=init[:,:,k]@expm(M*times[-1]).T
  eig=np.linalg.eigvals(M);lam.append(max(eig.real))
  if k>0 and k<N//2 and max(eig.real)>1e-6:
   from scipy.linalg import eig as eigLR
   vals,left,right=eigLR(M,left=True,right=True);ix=np.argmax(vals.real);v=left[:,ix].conj()
   s0=init[:,:,k]@v;s1=actual[:,:,k]@v
   mask=abs(s0)>1e-9
   growth.extend(np.log(abs(s1[mask]/s0[mask]))/times[-1]-vals[ix].real)
 L=np.array(lam); pred=np.sqrt(np.maximum(0,(np.sqrt((d*d-db*db)**2+16*g*g*d*db)-(d*d+db*db))/2))
 assert np.max(abs(L-pred))<1e-7
 rel=np.linalg.norm(actual-ref,axis=(1,2))/np.linalg.norm(ref,axis=(1,2))
 assert err<1e-10 and max(rel)<.005,(err,max(rel))
 # measured power in unstable band, across independent preparations, no arithmetic target
 power=np.sum(abs(actual)**2,axis=1); power/=power.sum(axis=-1,keepdims=True); frac=power[:,pred>1e-8].sum(axis=-1)
 print('g,r',g,r,'peak mode',q[np.argmax(pred)],'rate',max(pred),'unstable positive modes',sum(pred[1:N//2]>1e-8),'conservation',err,'linear relative max',max(rel),'projected rate error max',max(map(abs,growth),default=0.))
 for p in (0,1,2):
  ids=[i for i,(pp,k) in enumerate(labels) if pp==p];rr=frac[ids[:6]]
  print('p',p,'band power random mean SE',rr.mean(),rr.std(ddof=1)/np.sqrt(6),'gold/non',frac[ids[6:]])
 return actual,err
for g,r in [(0.,1.),(.15,1.),(.3,1.),(.6,1.),(.3,.25),(.3,4.)]:
 a,e=run(g,r,2e-12);b,f=run(g,r,2e-13)
 discrepancy=np.linalg.norm(a-b)/np.linalg.norm(b);print('refinement relative',discrepancy);assert discrepancy<.001
print('conditions',n*6,'nonlinear integrations',n*6*2)
~~~

## Manager handoff / RESUME HERE
Scoped conventional modulational instability, analytically material-dependent. Exact g=0 control and dispersion-ratio discriminator distinguish genuine independent wavelength selection from arithmetic interpretation. Test nonlinear departure from the uniform mediator beyond infinitesimal seeding: quantify total redistributed source and receiver Fourier action, compare time to saturation versus initial perturbation size (linear prediction log(1/eps)/lambda), and check whether resulting spectra are independent of seed and physical dispersion. Distinguish extensive absolute yield from normalized perturbation power. Audit the exact analytic peak before promotion. No broader decisive falsification or new fundamental law, no notification. Previous files, workflows, gates and schedules unchanged.
