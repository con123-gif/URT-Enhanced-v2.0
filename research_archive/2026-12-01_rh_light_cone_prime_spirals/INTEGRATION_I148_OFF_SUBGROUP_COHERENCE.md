# I148 — off-subgroup perturbations of coherent local recoil (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for fixed-time leading response under two additional seeds; manager audit pending. P1/G1 OPEN. Preflight AGENTS a45bff80, continuity 61459cfd, BOARD M149 60453fca336413511ed075ff36dd695bfd817ff1, I147 commit 1ddfa4ab03a1ae382adddd5fb56ece3b4e03d970, manuscript ec88ea555e9fe02bcd85967db0b030d77cf7acc9, obligations 70330d655fec2ed79066bd588cbb706fb057780d, current conversation. Earlier I144 coset invariance and I147 coherent-path cancellation are prior. Manager requests genuine off-subgroup seeds, not repeated patterns. Full old Cathedral state/log/CI, historical conversations and auxiliary records not exhaustively retrieved; independent project only.

## Derivation

Use I147 Hamiltonian, canonical rotating amplitudes and g expansion. With N=32m, m>=2, q=8m, l=m, r=7m, k=9m, s=15m, seed the previous dark quadruple with equal amplitudes sqrt(1-eta²)/2 and signs (+,+,+,-). Add v=l+1 and w=v+q with amplitudes eta/sqrt(2), independently set phases. Mechanical rest. Total wave action one; comparing phase choices at fixed eta and magnitudes matches full initial energy (mechanical rest). Changing eta changes initial energy. Differences now generate the entire cyclic group because v-l=1: no repeated 32-site invariant restriction. This means permitted Fourier support, not actual ergodicity. The only seeded q-directed paths are l->k, r->s, v->w. The first two have equal gap and cancel for dark signs. Thus for fixed N,T, with delta=eps_w-eps_v-Omega_q and phase difference alpha,
B_q(t)=-ig eta² exp(i alpha) F_t(delta)/(2 sqrt(2MN Omega_q))+O_T(g³).
The error is uniform in eta in [0,1] by compact initial action sphere and smooth dependence on g, with b=0 and parity (g,b)->(-g,-b). For fixed eta>0 the limiting action divided by g² is eta^4 |F_t(delta)|²/(8MN Omega_q). For eta=0 the action is O(g^6). The two mechanisms can compete at eta of order |g| in fixed dimensionless units, not a sharp crossover constant or a uniform long-time law. A single extra seed instead of two creates no additional q pair and preserves the leading cancellation even though it breaks the subgroup; this is an analytic prediction, not tested here. Generic cross paths between old and new seeds have amplitude O(eta sqrt(1-eta²)), hence off-subgroup mechanical action O_T(g² eta²) at leading order. Exact subgroup invariance at eta=0 and smooth dependence imply the off-subgroup mechanical amplitude remainder O_T(g³ eta) for fixed finite N. No prime, zeta, or URT quantity enters.

## Numerical receipt

Executed /tmp/i148.py locally with SciPy DOP853, exit 0. 72 trajectories: N64,96; eta=0,.05,.15; dark, bright, independent random-phase, inverse-square amplitude control; g=.2,.1,.05; t=0..24, 121 samples, rtol 2e-10, atol 2e-12, max step .35. J=M=C=1 and w²=(eps_k-eps_l)²-2 as in I147; deliberately calibrated main q, extra paths detuned .1426988211 and .09773853794. All programmed assertions passed (q path sets, equal main gaps, energy/action and reduction of absolute Born-amplitude error). Max sampled absolute H discrepancy 6.325279438678527e-12, A discrepancy 3.885780586188048e-15.

N64 dark at eta=0,.05,.15, g=.05: peak q action 3.327567478e-12,2.401026975e-9,2.050347990e-7; Born peak predictions ~0,2.549044259e-9,2.064725849e-7. At eta=.15 measured peak q action for g=.2,.1,.05 was 2.964454217e-6,8.032770486e-7,2.050347990e-7; corresponding peak off-subgroup mechanical action .0002829802371,.00007072110265,.00001767877585. N96 dark eta=.15 fine q peak 2.484410316e-7 vs Born 2.493527221e-7, and off-subgroup action 1.435061225e-5. N64 fine dark and bright eta=.15 H=-.01499975232 at rest and action 1; bright peak q .001138604656, random .001118911672, inverse-square .0002572115236. N96 fine dark/bright eta=.15 H=-.01590990258, bright peak .0007727319078, random .0002164352659, power .0001776936651. One RNG seed, different random phase vectors per N but matched within each size; inverse-square amplitudes normalized separately within main and added pairs and H differs, not a matched-energy control. No independent solver or step refinement, direct work quadrature, lab or CI. eta=0 sizes remain repeated patterns; eta>0 genuinely breaks subgroup, still only six deliberately prepared seeds and two sizes, no thermodynamic or long-time conclusion. Crossover and single-seed prediction not numerically isolated. No arithmetic spectrum measured.

Bench discriminator: independently calibrate bare dispersion; compare two equal-q phase-cancelled paths with one or two small additional off-pattern seeds of controlled phase, fixed observation time and coupling sweep. Two new seeds separated by q restore order-g² action with eta^4 coefficient; a single additional seed does not restore it to leading order. Measure q action, off-subgroup action and energy balance. Distinguishes phase cancellation from a universal geometry-protected dark channel. No broad RH falsification.

Replay (equivalent formatting of executed local code):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(148);T=np.linspace(0,24,121);maxH=maxA=0
for N in [64,96]:
 m=N//32;j=np.arange(N);neg=(-j)%N;q=8*m;l=m;r=7*m;k=9*m;s=15*m;ids=[l,k,r,s];v=l+1;w=v+q
 eps=-2*np.cos(2*np.pi*j/N);gap=eps[k]-eps[l];assert abs(gap-(eps[s]-eps[r]))<1e-13
 om=np.sqrt(gap**2-2+4*np.sin(np.pi*j/N)**2);O=om[q];delta=eps[w]-eps[v]-O
 phase=rng.uniform(0,2*np.pi,6)
 for eta in [0,.05,.15]:
  for profile in ['dark','bright','random','power']:
   amp=np.array([1,1,1,-1,1,1],complex) if profile=='dark' else np.ones(6,complex)
   if profile=='random':amp=np.exp(1j*phase)
   if profile=='power':amp=np.arange(1,7.)**-2
   a0=np.zeros(N,complex);a0[ids]=np.sqrt(1-eta**2)*amp[:4]/np.linalg.norm(amp[:4]);a0[[v,w]]=eta*amp[4:]/np.linalg.norm(amp[4:]);z0=np.r_[a0,np.zeros(N,complex)]
   assert set(i for i in np.flatnonzero(a0) if a0[(i+q)%N]!=0)==({l,r,v} if eta else {l,r})
   F=lambda d:T*np.sinc(d*T/(2*np.pi))*np.exp(-1j*d*T/2)
   S=sum(a0[(i+q)%N]*a0[i].conj()*F(eps[(i+q)%N]-eps[i]-O) for i in np.flatnonzero(a0))
   pred=-1j*S/np.sqrt(2*N*O);peaks=[];errors=[];leaks=[]
   for g in [.2,.1,.05]:
    def phys(t,z):
     a=z[:N]*np.exp(-1j*eps*t);b=z[N:]*np.exp(-1j*om*t);x=np.fft.ifft((b+b[neg].conj())/np.sqrt(2*om),norm='ortho').real;ar=np.fft.ifft(a,norm='ortho');return a,b,x,ar
    def rhs(t,z):
     a,b,x,ar=phys(t,z);return np.r_[-1j*g*np.fft.fft(x*ar,norm='ortho')*np.exp(1j*eps*t),-1j*g*np.fft.fft(abs(ar)**2,norm='ortho')/np.sqrt(2*om)*np.exp(1j*om*t)]
    sol=solve_ivp(rhs,[0,T[-1]],z0,t_eval=T,rtol=2e-10,atol=2e-12,max_step=.35,method='DOP853');assert sol.success
    H=[];A=[]
    for t,z in zip(T,sol.y.T):
     a,b,x,ar=phys(t,z);H.append(eps@abs(a)**2+om@abs(b)**2+g*np.dot(x,abs(ar)**2));A.append(sum(abs(a)**2))
    he=max(abs(np.array(H)-H[0]));ae=max(abs(np.array(A)-1));maxH=max(maxH,he);maxA=max(maxA,ae);assert max(he,ae)<1e-7
    peaks.append(max(abs(sol.y[N+q])**2));errors.append(max(abs(sol.y[N+q]-g*pred)));leaks.append(max(np.sum(abs(sol.y[N:][j%m!=0])**2,axis=0)))
   assert errors[-1]<errors[0]/6+1e-12
   print(N,eta,profile,delta,H[0],max(abs(pred)**2),peaks,errors,leaks)
print('max H A',maxH,maxA)
~~~

RESUME HERE: audit leading path and uniform remainder, off-subgroup leakage and matching conditions. I107 pending. The local recoil mechanism has material-dependent resonances and phase-prepared cancellation, not independent arithmetic generation. Recommend retiring this route as direct arithmetic generator (manager decision), explore genuinely different autonomous scale generators rather than repeated perturbation sweeps. No notification.
