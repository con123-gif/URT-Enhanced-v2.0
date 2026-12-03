# PSI44 — 2026-12-03 — dynamical compact-mode leakage without reciprocal work

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact model identities and initial-time departure; finite-window numerical evidence only for transport. P1/G1 OPEN. No substantial new arithmetic-physical discovery notification.

Preflight: root AGENTS 8db0201d, continuity 61459cfd, manager M50 BOARD 8d1e90c6, owned SPIRAL_INTERACTIONS 63cdcb79, SCATTERING 9a87e999 and CRITICAL_THRESHOLD 64f1e0be read for overlap; full PSI43 patch at 31d226a2f826171968170876a2fd2f03b1fced3e recovered. Current conversation preserves PSI33–43 summaries. This extends PSI43 static distributed-contact compact mode, while leaving moving spatial locations to PCT49's follow-up. The phase/quadrature force cancellation resembles PSI38; new specific test is whether a changing *instantaneous exact compact eigenmode* is dynamically tracked, with measured distributed-port leakage and sideband symmetry. No literature novelty asserted; historical full transcripts and all auxiliary reports not exhaustively recovered. Prior archives, old gates, other lanes, schedules and workflows unchanged. No CI/lab execution claimed.

## Model and exact prediction

Two independent nearest-neighbor waveguides, hopping -J_a, center c, balanced real contacts at 0,d_a with d_a=2 mod 4. Contact strength g_a(q)=g_a+s_a q, where q is a real autonomous mechanical normal coordinate, conjugate momentum P, M=1 in simulation units. H_total=P²/(2M)+M Omega² q²/2+u†H_w(q)u. H_w is the PSI43 hopping plus reciprocal contacts and optional center detuning delta. Wave action N=||u||² and total Hamiltonian are conserved by i du/dt=H_w(q)u, dq/dt=P/M, dP/dt=-M Omega²q-u†H'_w(q)u. Use hbar=1; q dimensionless, J,g,s,Omega angular frequencies, M has units action*time, P action; u units sqrt(action). Physical positive wave carrier adds omega_c N (large enough on bounded tested q range), leaving these equations in rotating frame unchanged up to common phase. No externally driven phase, primes, zeta, fitted constant or prescribed logarithmic ladder.

At delta=0 the real H_w is bipartite, with S=+1 at center and odd guide sites, -1 at even guide sites; SH_wS=-H_w for every q. Antiunitary C=S conjugation preserves the wave equation for any real q(t), since S H_w=-H_w S. The normalized real instantaneous compact zero mode B(q) is C-invariant. Its center is 1/sqrt(D), its odd sites j=2m+1 inside each span are (g_a+s_a q)/J_a*(-1)^m/sqrt(D); all other sites zero. D=1+sum_a (d_a/2)((g_a+s_a q)/J_a)^2. The proof H_w B=0 is unchanged from PSI43, at every q. Start in B(0), q=0, P=M Omega A, so the mechanical coordinate is not prescribed but initially excited.

Uniqueness preserves Cu=u. The center and odd sites remain real, even sites imaginary. Consequently every real intersublattice hopping expectation is zero, including H'_w, hence reciprocal wave force identically zero and q=A sin(Omega t). This is an exact solution of the *full* autonomous Hamiltonian system, not a prescribed-drive approximation. Mechanical energy is constant and each bare guide rotating-frame energy is zero separately. In Fourier coordinates b_a(k)=-conj(b_a(pi-k)), so occupations at frequencies E and -E are equal, E=-2J cos k. This also holds for infinite lattice Fourier transform; finite ring requires even N. Wave action still moves between sites. A physical carrier shift produces positive absolute wave energies; zero signed rotating-frame exchange is not zero energy flux everywhere, nor energy creation. Energy accounting includes contact terms and the conserved carrier action. Chiral detuning or phase preparation breaks C invariance.

An instantaneous eigenvector need not be an evolving eigenstate. If u(t)=exp(i theta(t)) B(q(t)), the wave equation would require du/dt=0 because H_w B=0, hence q cannot vary whenever any slope nonzero (the unnormalized center is fixed 1 and the odd coordinates change). More quantitatively, u(0)=B(0), udot(0)=0. For projection P_B=|B><B|, leakage from the instantaneous mode is ||(1-P_B(q(t)))u(t)||² = P(0)^2/M² ||B_q(0)||² t²+O(t³) by Taylor expansion. With x the vector of odd components of the unnormalized compact mode, ||B_q||²=||x'||²/D-(x·x')²/D², strictly positive if x' nonzero by Cauchy-Schwarz and D=1+||x||². This departure is measured in mode overlap, not necessarily immediately in spatial escape.

Exact Fourier solution of actual reciprocal trajectories for arbitrary detuning: bhat_a(k,t)=exp(-i E_a t)[bhat_a(k,0)-i integral_0^t exp(i E_a s) V_a(k,q(s)) c(s) ds], where V=(g_a+s_a q)(1+exp(-ikd_a))/sqrt(N). At all form-factor nodes the source term remains zero regardless of q dynamics and even when C is broken: the initially occupied nodal bin keeps its initial magnitude (not generally zero for the compact preparation). Thus exact dark *source* nodes and instantaneous exact compact eigenstates do not guarantee dynamic confinement. A common factor vanishing at a node does not eliminate other frequencies. No asymptotic leakage rate or Floquet pole inference is made.

## Executed local numerical experiment

Python NumPy/SciPy DOP853, single BLAS thread, 192/384 periodic sites per guide, 28 time units, time samples .05/.025, rtol 2e-10/2e-12, max step .2. 16 baseline trajectories (static, no coupling variation, equal slopes, golden ratio, generic power, opposite signs, unequal dispersions, slow and fast mechanics, two detunings, initial phase mismatch and four random controls) + three refinements. Initialized normalized compact mode at q=0; phase control changes center only. Measured total action, energy, wave energy plus integrated mechanical work, independent Fourier source reconstruction, paired signed spectral populations, force, mechanical drift, action outside original compact spans, instantaneous projection and remote antipodal population. These are finite periodic guide populations, not irreversible escape.

Column maxima over all 19: action residual 3.83726384e-11, total energy residual 1.23221156e-11, integrated reciprocal work residual 9.17735919e-9, independent complex Fourier source error 1.13605454e-7 (quadrature), remote population 1.59001422e-12, node amplitude change 1.32207478e-16. In all C-invariant runs sampled force, bare guide energies and wave energy exactly zero in this real/imaginary representation; paired spectral occupations agree <4e-17, max free mechanical deviation 2.582e-11. Static and no-variation controls zero spatial leakage. All final assertions passed. Refinements change principal final observables by <2e-4; the detuned binwise asymmetry maximum depends on FFT resolution/normalization and is not compared between sizes.

Final outside-span action fractions and instantaneous projection losses:
equal slopes .456731964/.501799078; golden .341516613/.365906411; generic power .340899019/.365162346; opposite signs .455629971/.539456110; unequal dispersion .534444016/.561369792; slow .0992533536/.112213801; fast .541294200/.598947888. Four random final leakage fractions .275342833,.463349973,.459574633,.308292584. Positive detuning +.13: peak force .051215088, max signed wave-energy change .0321950739, leakage .539940369. Negative -.13: .0537943585,.0451406206,.620986441. Initial relative center phase .12: .0190718698,.00610293599,.416630187. No arithmetic parameter was selected from outputs; slopes and oscillator frequencies chosen for diagnostic contrasts. Golden ratio is an imposed control, not selected.

Short-time coefficient equal-slope case .02928177012132912. Five final extra trajectories at t=.04,.02,.01,.005,.0025 gave projection-loss/t² ratios to analytic coefficient .9916306374,.9959024795,.9979732316,.9989921385,.9994974527. An initial assertion requiring .3% at t=.04 failed (finite-time O(t) correction); smaller times and explicit O(t) convergence criterion tested afterward. This is a disclosed adjustment, not a blind numerical discovery. Total 24 final integrations (19 main + 5 short); no CI/lab.

## Reproduction (equivalent compact transcription of executed Python)

~~~python
import numpy as np
from scipy.integrate import solve_ivp,cumulative_simpson
phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(441203)
def run(slopes=(.22,.16),om=.73,A=.5,ds=(6,10),J=(1.,.85),det=0.,phase=0.,N=192,T=28.,step=.05,rtol=2e-10):
 g=np.array([.2,.18]);slopes=np.array(slopes);J=np.array(J);ds=np.array(ds)
 assert all(ds%4==2) and N%2==0
 v=np.zeros((2,N));w=v.copy();b0=np.zeros((2,N),complex);outside=np.ones((2,N),bool)
 for a,d in enumerate(ds):
  v[a,[0,d]]=g[a];w[a,[0,d]]=slopes[a];b0[a,1:d:2]=g[a]/J[a]*(-1.)**np.arange(d//2);outside[a,:d+1]=False
 norm=np.sqrt(1+np.sum(abs(b0)**2));c0=np.exp(1j*phase)/norm;b0/=norm
 def rhs(t,y):
  q,p=y[:2].real;c=y[2];b=y[3:].reshape(2,N);cou=v+q*w
  cb=np.sum(cou*b);force=-2*np.real(np.conj(c)*np.sum(w*b))
  db=-J[:,None]*(np.roll(b,1,axis=1)+np.roll(b,-1,axis=1))+cou*c
  return np.r_[p,-om**2*q+force,-1j*(det*c+cb),(-1j*db).ravel()]
 y0=np.r_[0.,om*A,c0,b0.ravel()].astype(complex);ts=np.linspace(0,T,round(T/step)+1)
 s=solve_ivp(rhs,(0,T),y0,t_eval=ts,method='DOP853',rtol=rtol,atol=rtol*.01,max_step=.2);assert s.success
 q,p=s.y[:2].real;c=s.y[2];b=s.y[3:].T.reshape(-1,2,N);cou=v[None,:,:]+q[:,None,None]*w[None,:,:]
 force=-2*np.real(np.conj(c)*np.sum(w[None,:,:]*b,axis=(1,2)))
 bare=-2*J[None,:]*np.real(np.sum(np.conj(b)*np.roll(b,-1,axis=2),axis=2));inter=2*np.real(np.conj(c)*np.sum(cou*b,axis=(1,2)))
 wave=bare.sum(axis=1)+inter+det*abs(c)**2;mech=(p*p+om*om*q*q)/2
 normerr=np.max(abs(abs(c)**2+np.sum(abs(b)**2,axis=(1,2))-1));energyerr=np.max(abs(wave+mech-wave[0]-mech[0]));workerr=np.max(abs(wave-wave[0]+cumulative_simpson(p*force,x=ts,initial=0)))
 leakage=np.sum(abs(b[:,outside])**2,axis=1);B=np.zeros_like(b)
 for a,d in enumerate(ds):B[:,a,1:d:2]=(g[a]+q[:,None]*slopes[a])/J[a]*(-1.)**np.arange(d//2)
 proj=abs(c+np.sum(B*b,axis=(1,2)))**2/(1+np.sum(B.real**2,axis=(1,2)))
 k=2*np.pi*np.fft.fftfreq(N);E=-2*J[:,None]*np.cos(k);bh=np.fft.fft(b,axis=2)/np.sqrt(N);vh=np.fft.fft(v,axis=1)/np.sqrt(N);wh=np.fft.fft(w,axis=1)/np.sqrt(N)
 drive=(vh[None,:,:]+q[:,None,None]*wh[None,:,:])*c[:,None,None]
 integ=cumulative_simpson(np.exp(1j*ts[:,None,None]*E)*drive,x=ts,axis=0,initial=0)
 pred=np.exp(-1j*ts[:,None,None]*E)*(bh[0]-1j*integ)
 ferr=np.max(abs(pred-bh));partner=(N//2-np.arange(N))%N
 symerr=np.max(abs(abs(bh)**2-abs(bh[:,:,partner])**2));far=np.max(np.sum(abs(b[:,:,N//2-4:N//2+5])**2,axis=(1,2)))
 mask=abs(vh)<1e-13;nodeerr=np.max(abs(abs(bh[:,mask])-abs(bh[0,mask]))) if np.any(mask) else 0.
 assert normerr<2e-9 and energyerr<2e-9 and workerr<2e-6 and ferr<2e-5 and far<1e-10 and nodeerr<2e-9
 freeerr=np.max(abs(q-A*np.sin(om*ts)))
 if det==0 and phase==0:assert max(np.max(abs(force)),np.max(abs(bare)),np.max(abs(wave)),symerr,freeerr)<2e-9
 if A==0 and det==0 and phase==0:assert leakage.max()<1e-20 and np.max(abs(1-proj))<1e-12
 return np.array([normerr,energyerr,workerr,ferr,symerr,far,nodeerr,np.max(abs(force)),freeerr,np.max(abs(wave-wave[0])),leakage[-1],leakage.max(),1-proj[-1],np.max(1-proj)])
cases=[('static',dict(A=0.)),('decoupled',dict(slopes=(0.,0.))),('balanced',dict(slopes=(.2,.2))),('golden',dict(slopes=(.2,.2/phi))),('power',dict(slopes=(.2,.2*2**(-.7)))),('opposite',dict(slopes=(.2,-.2))),('unequal dispersion',dict(J=(.8,1.2))),('slow',dict(om=.24)),('fast',dict(om=1.3)),('detuned+',dict(det=.13)),('detuned-',dict(det=-.13)),('phase',dict(phase=.12))]
for i in range(4):cases.append(('random'+str(i),dict(slopes=tuple(rng.uniform(-.24,.24,2)),om=rng.uniform(.35,1.25))))
rows=[]
for name,kw in cases:
 z=run(**kw);rows.append(z);print(name,z)
 if name in ('static','decoupled'):assert z[10]<1e-20
 if name in ('balanced','golden','power','opposite','unequal dispersion'):assert z[10]>.001
 if name.startswith('detuned') or name=='phase':assert z[7]>1e-4 and z[9]>1e-5
for name,kw in [cases[2],cases[3],cases[9]]:
 z=run(**kw,N=384,step=.025,rtol=2e-12);ref=rows[[n for n,_ in cases].index(name)]
 assert np.max(abs(z[7:]-ref[7:]))<2e-4;rows.append(z);print('refined',name,z)
print('FINAL',len(rows),np.max(np.array(rows),axis=0))
x=np.array([.2,.18/.85]);s=np.array([.2,.2/.85]);n=np.array([3,5]);D=1+sum(n*x*x)
coef=(.73*.5)**2*(sum(n*s*s)/D-(sum(n*x*s)/D)**2);print('coefficient',coef)
for t in [.04,.02,.01,.005,.0025]:
 z=run(slopes=(.2,.2),T=t,step=t/10,rtol=2e-12);v=z[12]/t**2
 print(t,v,v/coef);assert abs(v/coef-1)<.25*t
~~~

## Manager handoff / next step

Independent observables: calibrate contact slopes, guide dispersion and mechanical mass/spring, prepare normalized compact field, excite mechanical coordinate only through initial momentum, record q(t), reciprocal force, center and odd-site phase, spatially resolved outgoing wave action and frequency-resolved action pairs about the common carrier. Compare static and detuned controls. The sharp discriminator is finite dynamical leakage while instantaneous compact mode remains exact, signed mechanical work is zero and node bins are unchanged. This does not establish autonomous prime statistics or a universal threshold; it instead illustrates a conventional symmetry mechanism, specific to real bipartite rotating-frame Hamiltonians, fixed contact positions, compact initial preparation and classical harmonic mechanical coordinate. No asymptotic stability statement, quantum mechanical rotor, continuum convergence or independently calibrated lab apparatus. This is not a broad falsification of RH-as-physics and is not notification-worthy under current directive. Independent audit requested, particularly energy versus action distinction and overlap coefficient. Retire further amplitude/node sweeps; next distinct proposal if board permits: analyze calibrated weak-coupling continuum response with spectral asymmetry (break the chiral signed-energy cancellation and compare measured mechanical damping with positive carrier action transport), without duplicating PCT moving spatial contact or scattering orientation lane.