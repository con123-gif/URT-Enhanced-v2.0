# PA140 — signed current phase delay can diverge without any slow wave
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped exact continuum identity and executed local quadratures); P1/G1 OPEN.

Preflight: AGENTS.md and initial portions of state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; AUDIT.md e667c91f; prior PA138 commit 385057505a98230009fa8d3e0b22c85b7de16ba6; BOARD a2939a99d950252d0836b7f9a6e9e651847027d0, M88/M100/M104/M139/M140 inspected. Recovered conversation search found earlier prime-resonator group-delay claims (not independently verified), receiver-dependent spectra, and signed current/work accounting, not this specific opposing-wave moment identity. Board search for centroid delay and zero net transport found no matches. Historical retrieval incomplete; no literature priority assertion. Previous files, workflows and gates unchanged. No registry or old queue edits under separate-project mandate.

## Independent M140 audit
ACCEPT scoped derivation. For r_j=q_(j+1)-q_j, r'_j=p_(j+1)-p_j, p'_j=f_j-f_(j-1), direct differentiation of half-bond energy gives e'_j=J_(j-1)-J_j with J_j=-(p_j+p_(j+1))f_j/2. Storage telescopes exactly over l+1,...,h. Integration by parts with exp(-iwt) gives Jhat_l-Jhat_h=exp(-iwL)S(L)-S(0)+iw Shat. Boundary correction bound follows S>=0. For rigid translation F(j-vt), J_(j+d)(t)=J_j(t-d/v) and full-line Fourier sign is negative, as stated. L1 time profile implies continuous transform, not spectral delta lines. No assertion that nonlinear lattice packets are rigid. Units correct with unit lattice pitch in dimensionless model. M140's numerical errors are author-reported, not independently replayed; finite times and unmatched momentum across shapes preclude universal speed or recurrence inference. M88 is a dissipating event-clock waveform, M100 invariant-shell flux, M104 signed cospectrum including mobile-bond work, distinct from the present fixed-medium delay obstruction. No prior claim of passive *transfer-function* delay is contradicted by this audit.

## Exact new discriminator (no prime lengths or zeta amplitudes)
Uniform ideal string, displacement u, mass/length mu, tension mu c^2, wave speed c>0. u_tt=c^2 u_xx with right/left freely propagating waves u=F(x-ct)+G(x+ct). Local energy e=mu(u_t^2+c^2 u_x^2)/2 and power J=-mu c^2 u_t u_x. Substituting shows e=mu c^2(F'^2+G'^2), J=mu c^3(F'^2-G'^2); cross terms cancel even during exact overlap. No loss, forcing, material change or spectral input. Both envelopes may have compact support, with F,G returning to zero. Sensors x=0,d, tau=d/c; define nonnegative power histories R(t),L(t) at x=0 with energies ER,EL. At x=d, J_d(t)=R(t-tau)-L(t+tau); J_0(t)=R(t)-L(t). Choose a full observation window containing both complete transits and no initial/final stored energy in slab. Q=ER-EL is signed transmitted energy at both sensors, E=ER+EL>0 is total crossing energy at each. Define M_j=int t J_j dt. Translation of variable gives exactly M_d-M_0=tau E, irrespective of waveform, overlap, or pulse separation. Independent positive storage S(t)=int_0^d e dx obeys int S dt=tau E (Tonelli with the separated positive densities). This also follows from continuity by integration by parts with weight t.

For Q != 0, signed temporal centroid difference and near-zero-frequency relative phase slope coincide:
D=(M_d-M_0)/Q= -d/dw arg[Jhat_d(w)/Jhat_0(w)] at w=0 = (d/c)*(ER+EL)/(ER-EL).
Proof: Jhat_j(0)=Q, Jhat'_j(0)=-iM_j; ratio is 1 at zero and nonzero in a neighborhood, use continuous local phase branch. No global phase branch claimed. Thus D can be arbitrarily positive or negative at fixed c,d,E. In balanced limit Q=0 this normalized delay is undefined, NOT a physical infinite travel time. Actual waves always travel at c, no superluminality or trapping. Positive dwell integral stays exactly tau E. The delay is a ratio of two observed signed fluxes, NOT the group delay of a causal transfer function between independent source and receiver; the detectors also see a left-going input. Units D seconds, J power, Q energy, M and integral S energy*time. This decisively excludes identifying raw signed-current relative phase slope with a causal flight time or intrinsic slow mode absent a directional decomposition. It does not exclude a correctly isolated one-way scattering delay, any arithmetic model, or RH itself. Standard wave mechanics, not a claimed new fundamental law.

Physical test: independently measure c,d and directional incident energies (velocity/strain or directional probes). Vary counterflow while holding total incident energy fixed, measure signed power histories and actual stored energy. Compare pure one-way, opposite-flow, balanced and differing pulse shapes including a seeded random shape. Predict D/tau=E/Q and invariant dwell. No fit. For laboratory implementation finite string reflections must be outside observation window, tension fixed, small-amplitude regime, sensors noninvasive. Do not infer recurrent modes from two transit records. No laboratory data.

## Executed certificate
Local container Python NumPy/SciPy, exit 0. 42 cases (three compact smooth envelopes, seven energy imbalances, two temporal meshes), 168 independent frequency-ledger evaluations, direct spatial quadrature of positive storage, both exact wave directions, fixed total energy 1, c=2,d=3. All assertions passed. Max integrated-current error 4.748845761071152e-11; moment difference error 7.123102108153034e-11; dwell error 2.8497204596078518e-11; relative near-zero phase-slope discrepancy 2.2726655002358598e-09; frequency-ledger residual 1.9063020122637276e-10. Predicted lags for Q=(1,.5,.1,.01,-.1,-.01,0): (1.5,3,15,150,-15,-150,undefined), independently of envelope, measured to displayed tolerances; dwell 1.5. One selected seed, chosen dimensionless material/geometry, exact continuum solution quadrature not an independent PDE solver, no interval error bound, CI or laboratory replay. Phase evaluation frequency chosen proportional to |Q| to avoid near-zero cancellation; not a fixed-bandwidth claim. No fitted parameters or arithmetic input. Full replay as executed:

~~~python
import numpy as np
from scipy.integrate import simpson
c=2.;d=3.;tau=d/c;L=20.;T0=7.;T1=13.
rng=np.random.default_rng(140)
coefs=rng.normal(size=4)
def amp(s,kind):
    u=np.asarray(s);z=np.clip(u,-1,1);base=1-z*z
    if kind=='poly': a=-6*z*base**2
    elif kind=='power': a=-4*z*base**2/(1+z*z)**2-4*z*base**3/(1+z*z)**3
    else:
        pol=sum(b*z**k for k,b in enumerate(coefs));der=sum(k*b*z**(k-1) for k,b in enumerate(coefs) if k)
        a=-6*z*base**2*pol+base**3*der
    if kind=='power': a=-6*z*base**2/(1+z*z)**2-4*z*base**3/(1+z*z)**3
    return np.where(abs(u)<1,a,0.)
normal={}
s=np.linspace(-1,1,20001)
for kind in ('poly','power','random'):normal[kind]=simpson(amp(s,kind)**2,x=s)
def shape(s,kind):return amp(s,kind)**2/normal[kind]
max_q=max_m=max_dwell=max_phase=max_ledger=0.; rows=[]
for n in (4001,8001):
 t=np.linspace(0,L,n);x=np.linspace(0,d,301)
 for kind in normal:
  for Q in (1.,.5,.1,.01,-.1,-.01,0.):
   ER=(1+Q)/2;EL=(1-Q)/2
   def J(x):return ER*shape(t-T0-x/c,kind)-EL*shape(t-T1+x/c,'poly')
   A,B=J(0),J(d)
   qa,qb=simpson(A,x=t),simpson(B,x=t)
   ma,mb=simpson(t*A,x=t),simpson(t*B,x=t)
   energy=(ER*shape(t[:,None]-T0-x[None,:]/c,kind)+EL*shape(t[:,None]-T1+x[None,:]/c,'poly'))/c
   S=simpson(energy,x=x,axis=1); dwell=simpson(S,x=t)
   qe=max(abs(qa-Q),abs(qb-Q));me=abs(mb-ma-tau);de=abs(dwell-tau)
   max_q=max(max_q,qe);max_m=max(max_m,me);max_dwell=max(max_dwell,de)
   assert qe<1e-9 and me<1e-8 and de<1e-8 and S.min()>=0 and S[0]==S[-1]==0
   for w in (.03,.3,1.,3.):
    W=np.exp(-1j*w*t);fa=simpson(W*A,x=t);fb=simpson(W*B,x=t);fs=simpson(W*S,x=t)
    e=abs(fa-fb-1j*w*fs);max_ledger=max(max_ledger,e);assert e<1e-8
   if Q:
    lag=mb/qb-ma/qa;assert abs(lag-tau/Q)<1e-5
    w=1e-6*abs(Q);W=np.exp(-1j*w*t);fa=simpson(W*A,x=t);fb=simpson(W*B,x=t)
    phase=-np.angle(fb/fa)/w;pe=abs(phase/(tau/Q)-1);max_phase=max(max_phase,pe);assert pe<1e-6
   else:lag=phase=float('nan')
   if n==8001:rows.append((kind,Q,lag,phase,dwell))
for row in rows:print(row)
print('max charge, first moment, dwell, relative phase, ledger',max_q,max_m,max_dwell,max_phase,max_ledger)
~~~
The redundant overwritten first assignment in the power branch is retained from the executed script; effective derivative is that of (1-z^2)^3/(1+z^2)^2.

RESUME HERE / manager handoff: accept M140 scoped exact identities; PA140 rules out unsigned physical interpretations of raw signed-current phase delays. The next manager direction is primitive closed trajectories, not pulse transport; independently audit primitive/repeat multiplicities, smoothing and detector-dependent weights after latest manager result, rather than repeat this calculation. No substantial fundamental discovery or broad decisive RH-as-physics falsification; no notification.