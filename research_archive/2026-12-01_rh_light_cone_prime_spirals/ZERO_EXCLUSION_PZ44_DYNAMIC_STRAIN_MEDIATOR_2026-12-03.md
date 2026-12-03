# P-Z44 — Autonomous strain-mediated spin instability selects a material wavelength, not arithmetic

2026-12-03. Manager audit requested; P1/G1 OPEN. No discovery notification warranted. Read root AGENTS 8db0201d, continuity 61459cfd, BOARD 29a1ae6c through M44, ZERO_EXCLUSION 9dcabf1b, SCATTERING and SPIRAL_INTERACTIONS, and P-Z43 commit de67e4a3a780ec4e99047191581fcd443694a7ca and full note. P-Z43 prescribed the profile; this time the mediator is a dynamical field with no patterned coefficient. Prior P-Z15 distributed common-port mediator and PSI16 codimension-dependent logarithmic window are distinct, not this strain-driven symmetry breaking. Auxiliary notes/full historical transcripts incompletely retrieved. Established related physics (not priority claim): Kim and Han, Phys Rev B 76 054431 (2007), https://doi.org/10.1103/PhysRevB.76.054431, exchange-striction magnon/phonon instability. No old Cathedral gate, queue, CI, or workflow modified.

## Exact model and falsifiable threshold

Periodic interval of dimensionless length L, complex spinor (a,b), real classical elastic coordinate q with canonical momentum p=q_t. Energy density
H = (|a_x|²+|b_x|²)/2 + Delta |b|² + (n-1)²/2 + (p²+c² q_x²+w² q²)/2 + g (D q) S,
n=|a|²+|b|², S=2 Re(conj(a)b), D=partial_x (strain) or D=1 (direct displacement control). Parameters Delta,c,w strictly positive. Energy is integral of H; norm integral of n conserved. Units x=physical x/ell, t=physical t/t0, t0=m ell²/hbar for Schrödinger field, energy hbar/t0, spinor scaled to fixed background density; q normalized so its dimensionless kinetic coefficient is unity, conjugate momentum in corresponding units. The model is a nondimensional Hamiltonian, not a claim to derive these material constants from nature. No prime or zeta input. No external patterned forcing. Canonical dynamics:
i a_t=-a_xx/2+(n-1)a+g(Dq)b;
i b_t=-b_xx/2+[Delta+n-1]b+g(Dq)a;
q_t=p, p_t=c²q_xx-w²q-g D* S.
Periodic integration by parts and Hamiltonian evolution give exact conservation of energy and norm. Strain coupling integrates to zero for spatially uniform S; uniform q mode is dynamically decoupled from spin. Background a=1,b=q=p=0 is an exact equilibrium, not a prescribed spatial pattern.

Linearize b=u+iv; background a changes only at quadratic order for these perturbations. Fourier k, epsilon=Delta+k²/2, nu²=w²+c²k², d=ik for strain or 1 for direct. u_t=epsilon v, v_t=-epsilon u-g d q, q_t=p, p_t=-nu²q-2g conj(d)u. Squared mode frequencies solve
(Omega²-epsilon²)(Omega²-nu²)=2 epsilon g² |d|².
Discriminant is (epsilon²-nu²)²+8 epsilon g²|d|², so the lower squared frequency changes sign precisely at 2g²|d|²=epsilon nu². For strain k=0 never destabilizes, while the continuum onset is
k_*=(2 Delta w²/c²)^(1/4),
g_*²=(Delta c²+w²/2)/2+sqrt(Delta w² c²/2).
Proof: g²_required(k)=(Delta w²/k²+Delta c²+w²/2+c² k²/2)/2; minimize over k²>0. On a finite periodic interval take minimum over allowed nonzero k instead. For direct coupling g²_required(k)=epsilon nu²/2 minimized at k=0. For g above threshold the fastest growing k need not be the onset minimizer. At threshold the linear zero mode is marginal, not asymptotic stability. Uniform density perturbations of a have usual real Bogoliubov modes for the specified positive density interaction and do not couple to the linear b/q block.

This is an independent mechanism selecting a finite spatial scale from measured gaps and stiffness, rather than inputting the selected Fourier mode. The onset wave number changes continuously as Delta,w,c change. Linear instability is not proof of stable nonlinear patterned equilibrium or late-time dominant mode. The law predicts k_*^4 c²/(Delta w²)=2, not an arithmetic constant or RH half-line.

## Executed numerical certificate

Local NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 24 complete nonlinear split-step trajectories: 4 material/coupling cases, three common-band seeds (white, power-law amplitude envelope, random positive mode weights with conjugate symmetry), two resolutions (64,.005),(128,.0025), L=8pi, T=6, initial RMS perturbation 1e-6. Finite-grid independent reference is direct matrix exponential for each Fourier-mode linearization. No late-time pattern or finite-seed saturation claim. Random seed and material cases chosen by investigator; no fit to arithmetic. All final assertions passed. First preliminary run failed at stronger coupling (initial-energy-scale absolute error 47.4, also random grids were not matched and stable fastest-mode print was roundoff-selected). Corrected common-band random seed, chose a closer-to-onset fourth test, and used fixed near-onset reference mode in stable case. No claim of passing abandoned stronger case. Final maximum relative field/reference error 5.16417e-4, maximum paired resolution error 3.87332e-4, maximum mean norm drift 6.72795e-14. Energy residual is ABSOLUTE energy-density drift normalized by initial mean squared seed, not relative to signed conserved H: max coarse .107855742 and max fine .026965244, approximately factor four improvement for matching cases; absolute maxima 1.07856e-13 and 2.69653e-14. This normalization and cancellation matter; do not report relative energy error as near machine precision. Perturbation small, no rigorous continuum convergence bound.

Fine results, material (Delta,c,w,g), k and predicted exponential growth rate (in inverse t0):
- strain (1,1,1,1.35): k=1.5, rate .58268509; mode-vector norm gain 11.1696273 vs direct linear prediction 11.1701286.
- strain (1,1,1,.95): stable; reference k=1.25, numerical max rate roundoff <1e-12; gain 1.57620965 vs 1.57621687 (finite-time oscillatory gain not exponential growth).
- direct (1,1,1,1.35): k=0, rate .95351366, gain 78.085007 vs 78.085615.
- strain (2,.8,1,1.42): k=1.75, rate .65021597, gain 68.323472 vs 68.329870.
All three controls yield essentially the same measured selected-mode gain within each material case because their common seed modes differ by positive real scaling and linear dynamics acts modewise; this is not evidence of seed-independent nonlinear attractors. The exact discrete energy for derivative coupling uses skew-adjoint FFT symbol ik with zero Nyquist derivative; free gradient energies use full k². The split subflow rotates spin about x while n,S,q are fixed and kicks p by the exact adjoint force; the free subflow is the exact spin kinetic and elastic evolution.

Reproduction (executed final script):
~~~python
import numpy as np
from scipy.linalg import expm
from numpy.fft import fft,ifft,fftfreq
def run(kind,gap,c,w,g,seedkind,N,dt,T=6,amp=1e-6):
 L=8*np.pi;dx=L/N;k=2*np.pi*fftfreq(N,dx);kd=k.copy();kd[N//2]=0
 D=1j*kd if kind=='strain' else np.ones(N)
 nu=np.sqrt(w*w+c*c*k*k);ep=gap+k*k/2
 def op(a,sym):return ifft(sym*fft(a)).real
 rng=np.random.default_rng(1234)
 weights=rng.uniform(.2,2,13);spec=np.ones(N) if seedkind=='white' else (1+k*k)**(-.75) if seedkind=='power' else weights[np.minimum(np.rint(abs(k)*4).astype(int),12)]
 z=[]
 for j in range(4):
  f=np.zeros(N,complex);f[0]=rng.normal()
  for m in range(1,13):
   f[m]=rng.normal()+1j*rng.normal();f[-m]=f[m].conjugate()
  z.append(ifft(f*spec).real*N)
 z=np.array(z);z*=amp/np.sqrt(np.mean(z*z));u,v,q,p=z.copy()
 b=u+1j*v;a=np.sqrt(1-np.abs(b)**2).astype(complex)
 y0=fft(z,axis=1);M=[];rates=[]
 for j in range(N):
  A=np.array([[0,ep[j],0,0],[-ep[j],0,-g*D[j],0],[0,0,0,1],[-2*g*D[j].conjugate(),0,-nu[j]**2,0]],complex)
  M.append(expm(T*A));rates.append(max(np.linalg.eigvals(A).real))
 pred=ifft(np.einsum('kij,jk->ik',np.array(M),y0),axis=1).real
 rate=np.array(rates);jmax=np.argmax(rate[:N//2]) if max(rate)>1e-8 else int(round((2*gap*w*w/(c*c))**.25*4))
 def energy():
  n=abs(a)**2+abs(b)**2;s=2*np.real(a.conj()*b)
  return np.mean(.5*(abs(ifft(1j*k*fft(a)))**2+abs(ifft(1j*k*fft(b)))**2)+gap*abs(b)**2+.5*(n-1)**2+.5*(p*p+w*w*q*q+c*c*abs(ifft(1j*k*fft(q)))**2)+g*op(q,D)*s)
 E0=energy();scale=np.mean(z*z);errE=0;errQ=0
 cos=np.cos(nu*dt);sin=np.sin(nu*dt)
 ea=np.exp(-.5j*k*k*dt);eb=np.exp(-1j*ep*dt)
 def kick(h):
  nonlocal a,b,p
  n=abs(a)**2+abs(b)**2;s=2*np.real(a.conj()*b);p-=h*g*op(s,D.conj());theta=h*g*op(q,D);phase=np.exp(-1j*h*(n-1));a,b=phase*(np.cos(theta)*a-1j*np.sin(theta)*b),phase*(np.cos(theta)*b-1j*np.sin(theta)*a)
 for i in range(round(T/dt)):
  kick(dt/2);a=ifft(ea*fft(a));b=ifft(eb*fft(b));Q=fft(q);P=fft(p);q=ifft(cos*Q+sin/nu*P).real;p=ifft(-nu*sin*Q+cos*P).real;kick(dt/2)
  if i%50==0 or i==round(T/dt)-1:
   errE=max(errE,abs(energy()-E0)/scale);errQ=max(errQ,abs(np.mean(abs(a)**2+abs(b)**2)-1))
 end=np.array([b.real,b.imag,q,p]);err=np.linalg.norm(end-pred)/np.linalg.norm(pred)
 gain=np.linalg.norm(fft(end,axis=1)[:,jmax])/np.linalg.norm(y0[:,jmax]);pp=np.linalg.norm(fft(pred,axis=1)[:,jmax])/np.linalg.norm(y0[:,jmax])
 assert err<.004 and errQ<1e-10 and errE<.4,(err,errE,errQ)
 print(kind,gap,c,w,g,seedkind,N,dt,'kmax rate',k[jmax],rate[jmax],'gain',gain,'pred',pp,'errors',err,errE,errQ,flush=True)
 return err,errE,errQ,k[jmax],rate[jmax],gain,pp,end
if __name__=='__main__':
 cases=[('strain',1,1,1,1.35),('strain',1,1,1,.95),('direct',1,1,1,1.35),('strain',2,.8,1,1.42)]
 allr=[];ref=[]
 for case in cases:
  for s in ['white','power','random']:
   a=run(*case,s,64,.005);b=run(*case,s,128,.0025);allr.extend([a,b]);ref.append(np.linalg.norm(a[-1]-b[-1][:,::2])/np.linalg.norm(b[-1][:,::2]))
 assert max(ref)<.004
 print('max',np.max(np.array([r[:3] for r in allr]),axis=0),'ref',max(ref))
~~~

Physical protocol: measure bare spin and elastic dispersions and coupling by independent hybridization spectroscopy; prepare uniform polarized medium, introduce weak broadband noise, image joint strain/spin Fourier growth while varying Delta,w,c. Test finite-size quantized onset against minimum over allowed wave numbers and then continuum scaling; compare direct displacement receiver and vary coupling below threshold. Physical realization needs an actual material supporting this Hamiltonian, calibration of spinor/elastic units, sufficient gap, negligible reservoir work and controlled density response. The mechanism establishes early instability only; neither a stable patterned state nor independently produced prime logarithms or RH modes. Established class of magnetoelastic soft-mode phenomena; no broad falsification or laboratory discovery. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model linear criterion and finite numerical receipt only. Manager audit requested. RESUME HERE: do not repeat material sweeps; if board permits derive nonlinear saturation/selection from the same autonomous Hamiltonian (not a prescribed pattern), test whether selected spatial multiplicity survives local defects at fixed energy, or retire if only ordinary material-dependent pattern selection. Preserve old research and schedules.
