# I147 — coherent cancellation in simultaneous local recoil resonance paths (2026-12-07)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped fixed-time expansion and counterexample to a phase-blind resonance graph. Manager audit pending. P1/G1 OPEN. Preflight AGENTS a45bff80, continuity 61459cfd, BOARD M148 d120d99b8af6be85faec5245f4cd531d9707d14b, I146 6c7ef119bda4a3b7bdb9e18c9cb99874d2e288fb, manuscript 5c6c3a6bab4d8c9eb57830984240ce20ceb65406, obligations b65d8f8e7277378a326282d7d7dbddf4f9498482, current conversation. Old Cathedral logs/CI, full historical conversations and all specialist auxiliary records not exhaustively retrieved. Distinct from I146 independent pair ensemble and manager radial escape. No literature novelty asserted.

## Scope and derivation

I145/I146 Hamiltonian H=sum eps_k |a_k|²+sum Omega_q |b_q|²+g sum_j x_j |a_j(real-space)|², eps_k=-2J cos(2pi k/N), Omega_q=sqrt(w²+4C sin²(pi q/N)/M), with unitary FFT and X_q=(b_q+conj(b_-q))/sqrt(2M Omega_q). Here a,b in displayed energy are laboratory-frame canonical Fourier coordinates. H and A=sum |a_k|² conserved. Initially b=0. Finite N, fixed bounded observation interval: wave rotating amplitudes A_k(t)=A_k(0)+O_T(g²), mechanical B_q=O_T(g); direct substitution into integral equations gives

B_q(t)=-ig/sqrt(2MN Omega_q) sum_l A_(l+q)(0) conj(A_l(0)) F_t(eps_(l+q)-eps_l-Omega_q)+O_T(g³),
F_t(delta)=int_0^t exp(-i delta u)du.

Boundedness follows from conservation on fixed wave action by completing the positive quadratic mechanical energy square against the density coupling, or continuous dependence at g=0 on a compact interval. Parity (g,b)->(-g,-b) with mechanical rest also implies absence of even powers in B. Fixed N,T only. In contrast to independent pair ensemble, simultaneous paths add amplitudes, not probabilities. For independent uniform initial phases the leading expected q action equals g²/(2MN Omega_q) times sum_l |A_(l+q) A_l|² |F_t(delta_l)|² (q nonzero; distinct oriented pairs have distinct phase characters even if they share a vertex). Deterministic phases need not obey this average.

At N=32m, q=8m, l=m, r=7m, k=l+q=9m, s=r+q=15m. Only seeded q-differences l->k, r->s; cosine gap equality exact since l+r+q=N/2. Choose J=M=1 in normalized units, C=1 and w²=(eps_k-eps_l)²-2>0, deliberately calibrated to q resonance. C=5 with same w detunes; above I146 threshold C>=4. Equal populations 1/4 in the four seeds, phase bright (1,1,1,1)/2 or dark (1,1,1,-1)/2 in order l,k,r,s. Both have identical H at mechanical rest, action, bare dispersion, graph, and pair populations. Bright sum=1/2, dark sum=0, independent of time and detuning since both gaps equal. Bright on-shell action =g² t²/(8MN Omega_q)+O_T(g⁴); dark action O_T(g⁶), not necessarily identically zero. For random independent phases the expected leading coefficient is half the bright coefficient; for relative path phase difference theta with equal populations, leading response/bright = cos²(theta/2). This is an exact counterexample to phase-blind graph sufficiency for leading transfer, not a no-go for all cascade mechanisms. Nonzero cubic coefficient not established analytically; observed g^6 is finite-time numerical evidence only. Other channels still exchange energy; not a globally dark state.

Size caveat: all four modes are multiples of m, so the invariant Fourier subgroup (I144) maps each N=32m experiment exactly to the 32-site periodic pattern with effective g/sqrt(m). In physical coordinates a_j and b_j are replicated with factor 1/sqrt(m) to keep action fixed. The FFT normalization therefore reduces nonlinear coupling by 1/sqrt(m). These sizes are a consistency check, not independent thermodynamic connectivity or increased active degrees of freedom. No cascade, logarithmic spectrum or arithmetic selection claimed.

## Local executed test and receipts

72 full reciprocal DOP853 runs (3 sizes x 2 C x 4 profiles x 3 g), 241 samples t=0..24, rtol 2e-10, atol 2e-12, max step .3. g=.4,.2,.1. Bright and dark identical initial energy/action; inverse-square amplitudes and seeded random phases controls; power profile has different initial H, not matched across all profiles. Max sampled absolute H discrepancy 1.2375265742714525e-11, action 5.218048215738236e-14. All assertions passed. At N32 on-shell bright peak actions .15025368855/.03822472769/.00956664078, dark 6.97754576e-6/1.09036883e-7/1.70371372e-9; last halving exponents 1.99842189 and 5.99998949. At g=.1 total mechanical energy peaks .02292492265 bright, .00023664132 dark: suppression specific to prepared phase, not zero overall mechanical energy. Detuned bright .00002413429536 and dark 9.94591634e-13 peak q action at fine g; total mechanical energy .00037248221 and .00025273404. N64 fine on-shell dark 2.129642929e-10; N128 2.662053922e-11, consistent with repeated-pattern scaling. Fine power and random control at N32 on-shell .00214693580 and .00818020065. One random seed (different phases per material/size, not matched across these), no independent solver, timestep refinement, direct work quadrature, lab or CI. Fixed finite-time peak not spectral linewidth or infinite-time bound.

Bench discriminator: calibrate bare wave and mechanical dispersion, inject equal-action four modes and independently sweep relative phase of the two equal-gap paths, measure canonical action in q, compare against phase-insensitive graph and random phase ensemble. Weak coupling at fixed time: expected cos²(theta/2); at theta=pi leading response vanishes, residual bounded O_T(g^6). A nonvanishing order-g² dark signal under the ideal assumptions would falsify the expansion or reveal uncontrolled phase/dispersion errors. Deliberately phase-prepared cancellation, not autonomous selection. No fitted constants or zeta inputs.

Replay (equivalent compact formatting of executed local /tmp/i147.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(147); T=np.linspace(0,24,241); maxH=maxA=0
for N in [32,64,128]:
 j=np.arange(N); neg=(-j)%N; q=N//4;l=N//32;r=N//4-l;k=l+q;s=r+q;ids=[l,k,r,s]
 eps=-2*np.cos(2*np.pi*j/N);gap=eps[k]-eps[l];assert abs(gap-(eps[s]-eps[r]))<1e-13
 for C in [1.,5.]:
  w2=gap**2-2;om=np.sqrt(w2+4*C*np.sin(np.pi*j/N)**2);O=om[q];delta=gap-O
  for name,amp in [('bright',np.ones(4)),('dark',np.array([1,1,1,-1.])),('power',np.arange(1,5.)**-2),('random',np.exp(1j*rng.uniform(0,2*np.pi,4)))]:
   z0=np.zeros(2*N,complex);z0[ids]=amp/np.linalg.norm(amp)
   S=z0[k]*z0[l].conj()+z0[s]*z0[r].conj();P=abs(z0[k]*z0[l].conj())**2+abs(z0[s]*z0[r].conj())**2
   peaks=[];allpeaks=[];errs=[]
   for g in [.4,.2,.1]:
    def phys(t,z):
     a=z[:N]*np.exp(-1j*eps*t);b=z[N:]*np.exp(-1j*om*t);X=(b+b[neg].conj())/np.sqrt(2*om);x=np.fft.ifft(X,norm='ortho').real;ar=np.fft.ifft(a,norm='ortho');return a,b,x,ar
    def rhs(t,z):
     a,b,x,ar=phys(t,z);return np.r_[-1j*g*np.fft.fft(x*ar,norm='ortho')*np.exp(1j*eps*t),-1j*g*np.fft.fft(abs(ar)**2,norm='ortho')/np.sqrt(2*om)*np.exp(1j*om*t)]
    sol=solve_ivp(rhs,[0,T[-1]],z0,t_eval=T,rtol=2e-10,atol=2e-12,max_step=.3,method='DOP853');assert sol.success
    H=[];A=[]
    for t,z in zip(T,sol.y.T):
     a,b,x,ar=phys(t,z);H.append(eps@abs(a)**2+om@abs(b)**2+g*np.dot(x,abs(ar)**2));A.append(sum(abs(a)**2))
    he=max(abs(np.array(H)-H[0]));ae=max(abs(np.array(A)-1));maxH=max(maxH,he);maxA=max(maxA,ae);assert max(he,ae)<1e-7
    peaks.append(max(abs(sol.y[N+q])**2));allpeaks.append(max(om@abs(sol.y[N:])**2))
    assert set(i for i in ids if (i+q)%N in ids)=={l,r}
    K=T*T*np.sinc(delta*T/(2*np.pi))**2;predicted=g*g*abs(S)**2/(2*N*O)*K
    errs.append(max(abs(abs(sol.y[N+q])**2-predicted))/(g*g/(2*N*O)*max(K)))
   slope=np.log(peaks[-2]/peaks[-1])/np.log(2) if peaks[-1]>1e-25 else np.nan
   assert errs[-1]<errs[0]+1e-10
   if name=='dark':assert abs(S)<1e-15 and peaks[-1]<1e-5
   print(N,C,name,delta,abs(S)**2,P,peaks,allpeaks,slope,errs)
print('max H A',maxH,maxA)
~~~

RESUME HERE: manager audit fixed-time simultaneous path amplitude, parity, phase average, exact equal gaps, subgroup replication. I107 pending. Next distinct test if assigned: break repeated-pattern subgroup using independently seeded adjacent Fourier carriers and phase ensembles at matched energy, quantify new active degrees of freedom, or retire this local recoil as arithmetic generator. No fundamental discovery or decisive broader falsification. No notification.
