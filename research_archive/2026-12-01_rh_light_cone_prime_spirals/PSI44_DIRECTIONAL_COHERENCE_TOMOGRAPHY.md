# PSI44 — 2026-12-03 — directional four-port coherence tomography with reciprocal source dynamics

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the calibrated model identity, not a fundamental law. P1/G1 OPEN. No notification.

Preflight: root AGENTS (8db0201d), continuity (61459cfd), M51 manager BOARD (e51ab789), SPIRAL_INTERACTIONS (63cdcb79), prior PSI43 commit 31d226a2f826171968170876a2fd2f03b1fced3e and full diff. Cross-checked current main records CRITICAL_THRESHOLD (64f1e0be), ARITHMETIC_SPECTRUM (e3034a7c), ZERO_EXCLUSION (9dcabf1b), SCATTERING (9a87e999). PCT49 already handles static nodal counts and PCT lane owns moving contacts; do not duplicate. PSI3 and P-Z13/14 already handle nonlinear pump dynamics. M51 asks for actual many-channel escape/return joint flux. PSI43 had one common source and form-factor zeros; here two interacting sources yield a complex signed off-diagonal source covariance, measured independently by four directional ports. Full older auxiliary archives and transcripts not exhausted. No claim of new literature-level tomography. No old Cathedral work, gates, workflow, schedules or other lane files touched.

## Exact model

Two central complex amplitudes c1,c2, real symmetric 2x2 onsite/mixing matrix, four independent uniform tight-binding guides with dispersion E(k)=-2J cos k. Each guide couples reciprocally through real contacts: guide 0 to c1 at site 0 with g0; guide 1 to c2 at 0 with g1; guide 2 to c1 at 0 and c2 at d1 with common g2; guide 3 likewise at d2 with g3. All g nonzero. Full autonomous equation i udot=Hu with H real symmetric. Guides initially empty. Units: action amplitudes in square root of action, time in inverse reference hopping, J/g/onsite frequencies in inverse time, physical energy equals action times frequency (a constant carrier shift of H can make it positive without changing populations). No arithmetic frequencies are supplied. Total action and total quadratic Hamiltonian conserved, including all contact interaction energies. Each guide action derivative is the sum of 2 Im(conj(b_j) g c_s) over its contacts. Finite-time integrated contact current equals guide population, not asymptotic irreversible escape.

Define C_s(E)=integral_0^t c_s(v)exp(iEv) dv using actual reciprocal central dynamics. On periodic guides length N, the exact Fourier solution is bhat_a(k)=-i exp(-iEt) g_a/sqrt(N) times C1, C2, C1+exp(-ikd1)C2, C1+exp(-ikd2)C2 respectively. This holds for any central dynamics with the same lead equations and empty initial leads, including nonlinear internal mixing; the experiment here is linear. For an ensemble of repeated runs let A=mean |C1|², B=mean |C2|², Z=mean C1 conj(C2)=R+iS. Define measured normalized intensity I_a(k)=N mean |bhat_a(k)|²/g_a². Anchors I0=A, I1=B; interference guide j has

I_j(+k)=A+B+2 cos(kd_j)R-2 sin(kd_j)S,
I_j(-k)=A+B+2 cos(kd_j)R+2 sin(kd_j)S.

Consequently the direction-even excess D_j=(I_j(+k)+I_j(-k)-2(A+B))/4=cos(kd_j)R and direction-odd difference O_j=(I_j(-k)-I_j(+k))/4=sin(kd_j)S. Two spacings d1=1,d2=2 recover R=sum cos(kd_j) D_j / sum cos²(kd_j), S=sum sin(kd_j) O_j / sum sin²(kd_j). No assumption of random phases. Let x=cos² k. The denominators are x+(2x-1)²=4(x-3/8)²+7/16 and (1-x)(1+4x), respectively. Both are strictly positive inside the band away from k=0,pi, with the imaginary reconstruction becoming ill-conditioned approaching either edge. Direction-averaging removes all imaginary coherence information; reciprocal H does not require equal directional occupations for a general finite-time state. Repeated spacing (2,2) has interior blind bins; odd spacings (1,3) both lose real information at k=pi/2. These are physical receiver ambiguities, not missing source frequencies.

The reconstructed Hermitian covariance is PSD by its definition as a mean outer product: A B-|Z|²>=0. It vanishes for one deterministic coherent realization, but may be strictly positive for an incoherent ensemble even though every constituent is perfectly conservative. Normalized determinant (AB-|Z|²)/(A+B)² is between 0 and 1/4 wherever total intensity is nonzero, from AM-GM. Distinguish phase averaging in the receiver from true mixed preparations. This discriminates signed cross-phase contributions from marginal power and does not supply a prime-selective coherence law. A small direction imbalance alone cannot establish incoherence. For orthogonal input preparations (1, +/- exp(i theta))/sqrt(2) with equal ensemble weights, input covariance is I/2 independent of theta; for fixed linear H the frequency-domain covariance is therefore theta-independent. This is ordinary linear coherence tomography. Neither the golden-ratio control nor the nearby generic power-law calibration is a mechanism for generating special arithmetic frequencies.

## Executed numerical receipt

Local Python/NumPy/SciPy, sparse expm_multiply and cumulative Simpson independent source and current quadratures; OPENBLAS_NUM_THREADS=1. Fourteen parameter sets with two simultaneous orthogonal preparations each (28 wave trajectories); each also reconstructed their incoherent mean without an extra propagation. Controls: g ratio 1, 1/phi, 2^(-.7), spacings (2,2) and (1,3), phases 0 and -.7, J=.75, doubled guide length 256, doubled time samples 481, four seeded random source matrices and coupling ratios. Standard length 128, time 12, 241 samples. Max norm drift 6.21724894e-15, rotating-frame total energy drift 1.40165657e-15, max antipodal sampled action 8.51095908e-38 (finite-window diagnostic only), max contact integrated-current discrepancy 5.59472834e-8, max covariance/source quadrature discrepancy normalized to maximum source trace 5.89262611e-9. Baseline source discrepancy 5.12483876e-9, refined 3.20039901e-10; baseline current discrepancy 2.60698092e-8, refined 1.63803600e-9. All assertions passed. Baseline pure-preparation normalized determinants at most 9.91e-14 in absolute value; mixture range [.007352655714,.249309169670]. Baseline normalized directional contrasts for two coherent preparations and their incoherent mean [1.0290084,.9835886,.07202217] (contrast normalized to max trace, not a probability; can exceed 1). Mean determinant and direction contrast unchanged across phases .7,0,-.7 to rounding. Golden and power ratios give respective max mixed determinant .249493902875 and .249494244482. On N=128 grid, (1,2) loses 0 interior bins, (2,2) loses 3, (1,3) loses 1, as predicted. The near-edge conditioning is not uniform over arbitrarily fine grids. No laboratory run, noise injection, CI, infinite-time convergence or independent manager replay claimed.

## Reproduction (compact equivalent transcription of local executed operations)

~~~python
import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import cumulative_simpson
rng=np.random.default_rng(441203)
phi=(1+np.sqrt(5))/2
def run(N=128,nt=241,ratio=1.,ds=(1,2),J=1.,coupling=.13,omega=(.11,-.07),mix=.09,phase=.7):
 g=coupling*np.array([1.,ratio,1.,ratio]);H=lil_matrix((2+4*N,2+4*N));H[0,0],H[1,1]=omega;H[0,1]=H[1,0]=mix
 contacts=[[(0,0,g[0])],[(1,0,g[1])],[(0,0,g[2]),(1,ds[0],g[2])],[(0,0,g[3]),(1,ds[1],g[3])]]
 for a,cs in enumerate(contacts):
  ids=2+a*N+np.arange(N);js=2+a*N+(np.arange(N)+1)%N
  H[ids,js]=-J;H[js,ids]=-J
  for s,j,v in cs:H[s,ids[j]]=H[ids[j],s]=v
 H=H.tocsr();k=2*np.pi*np.fft.fftfreq(N);e=-2*J*np.cos(k);t=np.linspace(0,12,nt)
 init=np.zeros((2+4*N,2),complex);init[:2]=np.array([[1.,1.],[np.exp(1j*phase),-np.exp(1j*phase)]])/np.sqrt(2)
 u=expm_multiply(-1j*H,init,start=0,stop=t[-1],num=nt,traceA=-1j*sum(omega))
 c=u[:,:2,:];b=u[:,2:,:].reshape(nt,4,N,2);bh=np.fft.fft(b[-1],axis=1)/np.sqrt(N)
 C=cumulative_simpson(np.exp(1j*t[:,None,None,None]*e[None,:,None,None])*c[:,None,:,:],x=t,axis=0,initial=0)[-1]
 normerr=np.max(abs(np.sum(abs(u)**2,axis=1)-1))
 E=np.einsum('tij,tij->tj',u.conj(),np.array([H@v for v in u])).real;energyerr=np.max(abs(E-E[0]))
 far=np.max(np.sum(abs(b[:,:,N//2-3:N//2+4,:])**2,axis=(1,2)))
 currents=np.zeros((nt,4,2))
 for a,cs in enumerate(contacts):
  for s,j,v in cs:currents[:,a]+=2*np.imag(np.conj(b[:,a,j])*v*c[:,s])
 pop=np.sum(abs(b)**2,axis=2);fluxerr=np.max(abs(cumulative_simpson(currents,x=t,axis=0,initial=0)-pop))
 ix=np.arange(1,N//2);neg=(-ix)%N;cs=np.cos(k[ix,None]*np.array(ds));sn=np.sin(k[ix,None]*np.array(ds));cd=np.sum(cs**2,axis=1);sd=np.sum(sn**2,axis=1);valid=(cd>1e-9)&(sd>1e-9)
 errs=[];dets=[];dirs=[]
 for weights in [np.array([1.,0.]),np.array([0.,1.]),np.array([.5,.5])]:
  I=N*np.sum(abs(bh)**2*weights[None,None,:],axis=2)/g[:,None]**2
  A=(I[0,ix]+I[0,neg])/2;B=(I[1,ix]+I[1,neg])/2
  even=(I[2:,ix].T+I[2:,neg].T-2*(A+B)[:,None])/4
  odd=(I[2:,neg].T-I[2:,ix].T)/4
  R=np.sum(even*cs,axis=1)[valid]/cd[valid];S=np.sum(odd*sn,axis=1)[valid]/sd[valid];Z=R+1j*S
  actual=np.sum(C[ix,0]*np.conj(C[ix,1])*weights[None,:],axis=1)[valid]
  trueA=np.sum(abs(C[ix,0])**2*weights[None,:],axis=1)[valid];trueB=np.sum(abs(C[ix,1])**2*weights[None,:],axis=1)[valid]
  scale=max(np.max(trueA+trueB),1e-12);errs.append(max(np.max(abs(Z-actual)),np.max(abs(A[valid]-trueA)),np.max(abs(B[valid]-trueB)))/scale)
  det=(A[valid]*B[valid]-abs(Z)**2)/np.maximum((A[valid]+B[valid])**2,1e-20);dets.append([np.min(det),np.max(det)])
  dirs.append(np.max(abs(I[2:,ix]-I[2:,neg]))/scale)
 assert normerr<1e-10 and energyerr<1e-10 and far<1e-12 and fluxerr<1e-3 and max(errs)<2e-4
 assert max(abs(np.array(dets[:2]).ravel()))<1e-9 and dets[2][0]>-1e-9 and dets[2][1]>.01
 if ds==(1,2):assert min(cd)>=7/16-1e-12 and np.all(sd>=np.sin(k[ix])**2-1e-12)
 return dict(N=N,nt=nt,ratio=ratio,ds=ds,J=J,omega=omega,mix=mix,phase=phase,norm=normerr,energy=energyerr,far=far,flux=fluxerr,source=max(errs),det=dets,direction=dirs,missing=int(sum(~valid)),mincos=float(min(cd)),minsin=float(min(sd)))
rows=[]
for args in [dict(),dict(ratio=1/phi),dict(ratio=2**(-.7)),dict(ds=(2,2)),dict(ds=(1,3)),dict(phase=0),dict(phase=-.7),dict(J=.75),dict(N=256),dict(nt=481)]+[dict(ratio=rng.uniform(.5,1.5),omega=tuple(rng.uniform(-.2,.2,2)),mix=rng.uniform(.03,.17),phase=rng.uniform(-np.pi,np.pi)) for _ in range(4)]:
 r=run(**args);rows.append(r);print(r,flush=True)
assert rows[9]['source']<rows[0]['source']/8
print('FINAL',len(rows),{k:max(r[k] for r in rows) for k in ['norm','energy','far','flux','source']})
~~~

## Manager handoff and next distinct step

Independently calibrate matched dispersions, absolute contact amplitudes, positions and port direction convention. Record two independent central returns, both anchor spectra, both signed interference spectra, contact currents and total energy. Reconstruct complex off-diagonal source coherence using directional populations, compare with direct phase-sensitive central readout and repeat orthogonal preparations with equal weights. Exact identifiability away from band edges is a receiver result, not spontaneous formation of coherence. Noise, mismatch, nonempty incoming guides, unequal contact calibration, incomplete angular/directional detection and finite windows limit application. In real leads the modal readout requires spatial Fourier access or independently calibrated spectral filters; it is not directly the instantaneous flux at a distant detector. The test does not produce a new RH-specific physical law or falsify the broad RH-physics hypothesis. Retire further static receiver sweeps; next distinct step should test whether physically generated mixed-source interactions produce a reproducible signed covariance spectrum under independently calibrated heterogeneous escape rates, with actual joint currents rather than another marginal energy exponent; check manager and Zero Exclusion lane first. No schedule change or user notification.
