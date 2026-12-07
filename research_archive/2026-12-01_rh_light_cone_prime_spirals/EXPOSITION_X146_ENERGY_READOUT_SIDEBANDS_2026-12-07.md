# X146 — Spatial modal support versus energy-readout combination lines
2026-12-07 | Research Synthesis/Exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact identities and executed numerical certificate. P1/G1 OPEN.

Preflight: read AGENTS, first 50 lines of state/log/protocol/continuity, latest unrelated CI PASS 19:44 UTC 349ad60 run 47899126450, latest 30 commits, full M145 349ad605dd2828bdd4577bec1ec4f8a7f97609ad and X145 39272a33887f419a5df34c84fc43a6ce2454be85. M145 specifically assigns editor to distinguish eigenspace support from temporal sidebands and cross-phase response; manager retains the normal-form calculation, integration retains local geometry, audit retains chirality and torque. Search commit subjects quadratic detector, strain energy, sideband detector: no exact matching subject; related strain work not exhaustively reviewed. No literature novelty claim. Shared board read via M145 diff; no board edits or scheduling changes.

Hypothesis: a mechanical energy detector can generate new spatial and temporal spectral lines even when the underlying carrier has no corresponding spatial eigenmode or temporal frequency. Test in an autonomous, reciprocal breathing ring and its free control, without inserting arithmetic or zeta data.

Use M145 Hamiltonian with uniform stiffness K=1+Q+Q², Dq_j=q_{j+1}-q_j, L=D^T D, H=(||p||²+K||Dq||²+M(V²+w²Q²))/2. Equations q'=p, p'=-K Lq, Q'=V, V'=-w²Q-(1+2Q)||Dq||²/(2M). Scaled masses and reference stiffness one, time in sqrt(mass/stiffness); Q dimensionless and M the generalized inertia in scaled energy units. H is exactly conserved by reciprocal work; free control K=1 and uncoupled Q oscillator initialized at rest.

For DFT convention qhat_r=N^-1 sum_j q_j exp(-2pi i rj/N), d_r=(exp(2pi i r/N)-1) qhat_r. Every spatial displacement support S remains invariant under uniform K since L is diagonal. However local bond potential energy U_j=K (Dq_j)²/2 has DFT Uhat_m=K/2 sum_{r+l=m mod N} d_r d_l. Thus support is contained in S+S, not S. For a single standing mode q_j=A cos(2pi k j/N+theta) cos(omega t) in the free control, omega=2 sin(pi k/N), Uhat_2k has magnitude (A² omega²/8) cos²(omega t) when 2k is not a degenerate alias. Since E=N A² omega²/4 at rest, its initial amplitude is E/(2N). A nonzero energy line at 2k need not imply carrier excitation at 2k; it represents real spatial energy variation, not a false measurement of energy. Its temporal 2omega harmonic is likewise a combination line, not a new carrier frequency. For multiple free modes, at a fixed bond write b_i=A_i[cos(2pi k_i(j+1)/N+theta_i)-cos(2pi k_i j/N+theta_i)]. Then U_j=sum b_i²[1+cos(2omega_i t)]/4 + sum_{i>l} b_i b_l [cos((omega_i-omega_l)t)+cos((omega_i+omega_l)t)]/2. This follows by expanding the square, independently of FFT binning. In breathing geometry the exact spatial selection still holds but temporal combination frequencies can also contain actual dynamical modulation; no assertion of a finite temporal line set there. Global Q detector is invariant under mode-wise spatial phase rotations with zero initial momentum; local energy detector is not.

Experiment: 12 full Cartesian-coordinate DOP853 trajectories at N=64,96, M=2,w=1.3,E=.8,t in [0,60] with 1201 samples; pure k=2, inverse-square amplitudes k=2,5,9 and seed-146 phase randomized counterpart matched in modal magnitudes and initial energy; each with free and uniform reciprocal cases. Selected parameters, not fitted constants. Two local executions identical stdout (OPENBLAS_NUM_THREADS=1). No primes or zeta amplitudes used. Maximum relative H error 1.370670243971972e-10; max forbidden displacement DFT coefficient 8.76707372658833e-15; max forbidden energy DFT coefficient 7.265600158549527e-16; free local energy analytic expansion error 1.9924513428026813e-13; phase-matched Q max trajectory difference 1.0498474312115036e-10. All assertions passed. Pure extra energy coefficient .00625 (64), .004166666666666666 (96), exactly E/(2N) to roundoff; carrier omega .1960342806591212/.13080625846028612, energy double line .3920685613182424/.26161251692057225. Mixed extra coefficients .0034257225 to .0062691013 in tested cases. The two ring sizes at fixed site masses/stiffness are different physical systems, not continuum grid convergence. No independent laboratory or CI replay, one random phase seed, finite time and model-selected parameters, no arithmetic spectrum comparison claimed. No nonlinear temporal sideband perturbation expansion (manager's separate lane).

Replay (Python NumPy/SciPy):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(146)
ks=np.array([2,5,9]); phases=rng.uniform(0,2*np.pi,3)
maxH=maxS=maxD=maxF=maxQ=0.; count=0
for N in [64,96]:
 j=np.arange(N); B=lambda q:np.roll(q,-1)-q
 L=lambda q:2*q-np.roll(q,1)-np.roll(q,-1)
 M=2.; w=1.3; E=.8; t=np.linspace(0,60,1201)
 geom={}
 for name in ['pure','power','random']:
  k=ks[:1] if name=='pure' else ks
  a=np.ones(len(k)) if name=='pure' else (k/k[0])**(-2.)
  ph=phases if name=='random' else np.zeros(len(k))
  x=np.cos(2*np.pi*k[:,None]*j/N+ph[:len(k),None]); a*=np.sqrt(2*E/((a@x)@L(a@x)))
  q0=a@x; S=set(np.r_[k,-k]%N); D={(i+l)%N for i in S for l in S}
  sm=np.array([i not in S for i in j]); dm=np.array([i not in D for i in j]); extra=np.array([i in D and i not in S and i!=0 for i in j]); assert extra.any()
  om=2*np.sin(np.pi*k/N)
  for model in ['free','global']:
   def rhs(t,z):
    q=z[:N];p=z[N:2*N];Q,V=z[-2:];K=1+Q+Q*Q if model=='global' else 1.
    F=-(1+2*Q)*np.dot(B(q),B(q))/2 if model=='global' else 0.
    return np.r_[p,-K*L(q),V,-w*w*Q+F/M]
   sol=solve_ivp(rhs,[0,t[-1]],np.r_[q0,np.zeros(N),0.,0.],t_eval=t,rtol=2e-11,atol=2e-13,method='DOP853');assert sol.success
   q=sol.y[:N].T;p=sol.y[N:2*N].T;Q,V=sol.y[-2:];K=1+Q+Q*Q if model=='global' else np.ones_like(Q)
   strain=np.roll(q,-1,axis=1)-q; U=K[:,None]*strain**2/2
   H=(p*p).sum(1)/2+U.sum(1)+M*(V*V+w*w*Q*Q)/2
   qf=np.fft.fft(q,axis=1)/N; uf=np.fft.fft(U,axis=1)/N
   he=np.max(abs(H/E-1)); se=np.max(abs(qf[:,sm])); de=np.max(abs(uf[:,dm])); extr=np.max(abs(uf[:,extra]));maxH=max(maxH,he);maxS=max(maxS,se);maxD=max(maxD,de)
   assert he<2e-8 and se<1e-10 and de<1e-10 and extr>1e-5
   if model=='free':
    b=a*(x[:,1]-x[:,0]); pred=np.full_like(t,np.sum(b*b)/4)
    for i in range(len(k)):
     pred+=b[i]**2/4*np.cos(2*om[i]*t)
     for l in range(i):pred+=b[i]*b[l]/2*(np.cos((om[i]-om[l])*t)+np.cos((om[i]+om[l])*t))
    fe=np.max(abs(pred-U[:,0])); maxF=max(maxF,fe);assert fe<1e-9
   else:geom[name]=Q.copy()
   print(N,name,model,'H',he,'forbidden_q',se,'forbidden_U',de,'extra_U',extr);count+=1
  if name=='pure':print('pure free omega',om[0],'quadratic line',2*om[0])
 qe=np.max(abs(geom['power']-geom['random'])); maxQ=max(maxQ,qe);assert qe<1e-8
 print('phase-matched Q max difference',qe)
print('count maxima',count,maxH,maxS,maxD,maxF,maxQ)
~~~

RESUME HERE / manager handoff: require simultaneous signed linear displacement or strain readout, calibrated local bond energy, and Q/work record before identifying a spectral line as an independently generated mechanical carrier. Exact convolution selection and free cosine products explain combination lines without arithmetic dynamics. In the reciprocal system distinguish true temporal modulation in signed field from additional mixing in quadratic detection; do not infer one from the other or from finite FFT peaks. Next editor step after manager normal form: compare its signed-field sideband prediction to independent detector transfer selection, without redoing the manager trajectories. No substantial fundamental discovery or decisive broad falsification; no notification. Preserve previous evidence and all specialist assignments.
