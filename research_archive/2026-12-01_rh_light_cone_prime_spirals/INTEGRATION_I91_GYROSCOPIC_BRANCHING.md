# P-I91 — diagonal-free gyroscopic coupling and two-channel spectral branching (2026-12-05)

Status: scoped analytic candidate with local numerical certificate, pending independent manager audit. P1/G1 OPEN. Source: I90 blob 709c8198f1b4f7d83d836190165fcc3a10070d20, commit 3fa3f1c5e47ab99fd82abe9598d310a2e1d5e0f7; BOARD M91 b1ff5b8f6d2ea6061eab4c8e6b07a11e4c2ed4b7 accepts I90, requests native locking or independent intersector transfer. MANUSCRIPT 4ed21298ead43d3a1b4a0dbc55e259bcd43b7e73; OBLIGATIONS f1b44be5ee2c7b0fa229a4c16d5741637a84dc4b tail reviewed. AGENTS a45bff80 (root), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd inspected (large records excerpts). CI summary e01570f5, run 47524499289 at b368819 predates this work. BOARD/MANUSCRIPT searched for gyroscopic, Lorentz force and magnetic coupling; M7 previously used a gyroscopic boundary to generate a logarithmic phase-velocity correction, C53 gyroscopic mode pairs. This is a distinct two-lead band-edge spectral branching calculation, not a claim of literature novelty. Full historical transcripts and other specialist auxiliary files not exhaustively retrieved. Preserve all prior records, old Cathedral queue/gates/workflows and schedules.

## Model and falsifiable prediction

A source oscillator, a high-cutoff full-line rail o and a lower-cutoff full-line rail a, with stiffness operator K=diag(Delta, Delta+L, Delta_a+L), L discrete nearest-neighbor Laplacian with spectrum [0,4] in reference mass/stiffness units. Assume 0<Delta_a<Delta<Delta_a+4; all masses normalized to one. Source and high-cutoff rail share identical bare onsite oscillator construction. This bare equality is a chosen structural identity, not autonomous self-assembly or a demonstrated symmetry protecting arbitrary fabrication defects. No spring/inertance ratio cancellation is used. Add ideal gyroscopic interaction G real antisymmetric, G_(0,o)=g a^T, G_(0,a)=g b^T, reverse blocks negative transpose, all others zero. a,b fixed real positive finite support vectors. Physical dimension of G before normalization is inverse time; g is dimensionless here. The second rail is a lower gapped band (not a strictly gapless acoustic field). Static magnetic/gyroscopic or lossless gyrator implementation is a candidate; exact linear equations idealize coupling hardware. Unlike I89, no change in diagonal loading from varying g, by antisymmetry. Nonreciprocity/time-reversal breaking is an essential changed premise, not a proof for the earlier reciprocal architecture.

    q'' + G q' + K q = 0.
    E_tot = (||q'||² + <q,Kq>)/2, dE_tot/dt = -<q',Gq'>=0.

No external time-dependent pump, arithmetic labels or selected zeta amplitudes. On energy variables u=K^(1/2)q, v=q', H=i[[0,K^(1/2)],[-K^(1/2),-G]] Hermitian, i d(u,v)/dt=H(u,v). Source-only initial velocity q'=e0, q=0 defines a unit positive energy spectral probability. Let frequency w in upper half-plane, E=w² (use w near positive frequencies), Q_j(E)=a_j^T(E-K_j)^(-1)a_j (a_o=a, a_a=b). Block elimination of w-H gives source resolvent

    m(w)=w/F(E), F(E)=E-Delta-g² E (Q_o(E)+Q_a(E)).

Conjugation sends H to -H; real initial state implies symmetric positive/negative frequency probabilities. Folding to E=w² gives unit positive probability with Stieltjes transform 1/F(E) (analytic continuation to upper E). For each propagating band the additive nonnegative spectral density is

    rho_j(E)=g² E [-Im Q_j(E+i0)]/(pi |F(E+i0)|²).

This is the normalized source energy spectral measure resolved by absorptive lead contributions, not yet a theorem of asymptotic spatial flux or measured energy arrival in individual rails. Driven harmonic source power in the two leads has the same partial absorptive factors, with appropriate frequency/drive prefactors; a physical test should independently measure local source spectral response and lead-resolved outgoing power at calibrated frequencies, and separately test time-domain wave-packet energy arrival.

Let A=sum a, C=(Delta A²/2)^(2/3), s=Cg^(4/3). For fixed x>0, E=Delta+s x, Q_o(E)=-i A²/(2 sqrt(s x))+O(1), Q_a is bounded near Delta, so s rho_o(Delta+s x) tends to sqrt(x)/(pi(x³+1)), integrating to 1/3 (substitution x^(3/2)). Convergence uniform on compact positive x intervals. Below the high edge at E=Delta+s x for x<0, Re F/s tends to x+1/sqrt(-x), with derivative tending to 1+1/[2(-x)^(3/2)] locally, by expansion of explicit full-line Green function. The real center E_g of Re F=0 near Delta-s is unique there by derivative positivity, and E_g=Delta-s(1+o(1)), F'_real(E_g)->3/2. Assume B=-Im Q_a(Delta+i0)>0 (exclude contact Fourier nodes at the low-band on-shell momentum). For E=E_g+g² y fixed y, F(E)/g² -> (3/2)y+i Delta B, locally uniformly; rho_o=0 there and

    g² rho_a(E_g+g² y) -> Delta B/[pi((3y/2)²+(Delta B)²)].

The integral over all real y is 2/3. The two compact windows are disjoint for small g, each partial measure nonnegative and their sum bounded by unit full source spectral probability. Compact exhaustion implies integrated optical partial weight ->1/3, lower-band partial weight ->2/3; any other spectral weight ->0, without assuming no finite-g remote poles. This turns the I89 trapped spectral component into a lower-band narrow resonance in this ideal model. Width in squared frequency is (2/3)Delta B g² at leading order, distinct from the g^(4/3) center displacement. Neither exponent nor split is peculiar to golden geometry; both are conditional on shared bare cutoff, one-dimensional square-root singularity, smooth nonzero lower-band channel and chosen gyroscopic mechanism. A fabrication offset in bare source frequency squared must be o(g^(4/3)) to preserve the exact limiting split (finite scaled offsets change it as in I90); no arbitrary-defect protection. No arithmetic spectrum, RH identification or universal physical law.

Lab discriminator: use two dispersive transmission rails and a calibrated diagonal-free gyroscopic/gyrator source coupler; sweep g at fixed independently measured bare resonance and band thresholds. Measure two distinct squared-frequency scales, optical integrated source response and lower-band absorptive response. Compare uniform/inverse-power/golden/random contact weights, g=0, lower-channel Fourier-node and bare detuning controls (last three analytical scope/ proposed controls, not numerically executed here). The second band can be switched off to restore a below-edge pole, as the same F with b=0 shows, but no time-domain switching experiment performed. Finite rail length and recurrence, coupler parasitic inertia, dissipation, and narrow resonance resolution matter. No physical device has been built.

## Local numerical receipt

OPENBLAS_NUM_THREADS=1 python -W error /tmp/i91.py, exit 0 on final run. First run failed due to quadrature roundoff warning at requested abs 2e-10/rel 2e-9; final quadrature requests abs 2e-8/rel 2e-7, explicitly relaxed, no independent interval error certification. Final assertions unchanged. 24 finite-g two-band integration cases (48 band integrals with subsegments), 24 independent finite-chain quadratic-pencil vs infinite-chain complex resolvent comparisons, 8 Hermitian energy-generator checks. At g=.01,.001,.0001 respectively maximum root relative errors .0543359749,.0119694598,.00259101720; derivative absolute errors .0430680506,.00908544952,.00194853917; optical fractions absolute errors .0145432173,.00320130158,.000692751985; low-band errors .0145432191,.00320130158,.000692749713; total integrated ledger errors 2.82161228e-9,6.93565205e-11,8.42282022e-9. At weakest g optical fractions .3329553709–.3340260853, lower-band .6659739170–.6670446266; width/g² .2588256688–.4625958215. Finite complex resolvent max discrepancy 4.043976051593164e-13, Hermiticity residual zero. No finite-time energy propagation simulation, independent CI replay, or laboratory result. Numerical choices are investigator-selected controls, not native Cathedral operators.

Exact final script:
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.linalg import solve
rng=np.random.default_rng(911205);phi=(1+np.sqrt(5))/2
profiles=[np.ones(1),np.ones(4),1/np.arange(1,5),phi**-np.arange(4)]+[rng.uniform(.2,2,4) for _ in range(4)]
profiles=[a/a.sum()*A for a,A in zip(profiles,[1,.8,1.2,1,.7,.9,1.3,1.5])]
D=1.25;Da=.5
def Q(E,cut,a):
 z=complex(E-cut); s=np.sqrt(z)*np.sqrt(z-4); r=(2-z+s)/2
 dist=abs(np.arange(len(a))[:,None]-np.arange(len(a))[None,:])
 return (a@(r**dist)@a)/s
def F(E,g,a,b):return E-D-g*g*E*(Q(E,D,a)+Q(E,Da,b))
def partial(E,g,a,b,cut):
 q=Q(E,cut,a if cut==D else b)
 return -g*g*E*q.imag/(np.pi*abs(F(E,g,a,b))**2)
def integ(f,lo,hi,points):
 p=sorted(set([lo,hi]+[x for x in points if lo<x<hi]));return sum(quad(f,l,r,epsabs=2e-8,epsrel=2e-7,limit=150)[0] for l,r in zip(p[:-1],p[1:]))
rows=[]; errors=np.zeros((3,5));n=0
for j,a in enumerate(profiles):
 b=np.array([1.,.3]) if j%2==0 else np.array([.5,.2,.4]); b=b/b.sum()
 C=(D*a.sum()**2/2)**(2/3)
 for i,g in enumerate([.01,.001,.0001]):
  scale=C*g**(4/3); center=brentq(lambda E:F(E,g,a,b).real,D-3*scale,D-.2*scale,xtol=1e-15)
  step=scale*1e-4; deriv=(F(center+step,g,a,b).real-F(center-step,g,a,b).real)/(2*step)
  width=F(center,g,a,b).imag/deriv;assert width>0
  points=[D,Da+4]+[center+k*width for k in [-1000,-100,-10,-1,0,1,10,100,1000]]+[D+scale*k for k in [-100,-10,-1,-.1,.1,1,10,100]]
  def band(c):
   def f(t):return partial(c+4*np.sin(t)**2,g,a,b,c)*4*np.sin(2*t)
   return integ(f,0,np.pi/2,[np.arcsin(np.sqrt((p-c)/4)) for p in points if c<p<c+4])
  optical=band(D); acoustic=band(Da)
  errors[i]=np.maximum(errors[i],[abs((D-center)/scale-1),abs(deriv-1.5),abs(optical-1/3),abs(acoustic-2/3),abs(optical+acoustic-1)])
  if i==2: rows.append((j,optical,acoustic,width/g**2))
  n+=1
print(n, 'cases; errors root, derivative, optical, acoustic, ledger',errors,'rows',rows,sep='\n')
assert max(errors[-1,:4])<.02 and errors[-1,4]<1e-5
err=0; eerr=0
for a in profiles:
 b=np.array([.5,.2,.4]); N=161; mid=N//2; dim=1+2*N; K=np.zeros((dim,dim)); K[0,0]=D
 for c,cut in [(1,D),(1+N,Da)]:
  K[c:c+N,c:c+N]=np.diag(np.full(N,cut+2))+np.diag(np.full(N-1,-1),1)+np.diag(np.full(N-1,-1),-1)
 G=np.zeros_like(K);g=.05
 for c,w in [(1,a),(1+N,b)]:G[0,c+mid:c+mid+len(w)]=g*w;G[c+mid:c+mid+len(w),0]=-g*w
 v=np.eye(dim)[:,0]
 for om in [1+.2j,1.3+.1j,1.6+.3j]:
  m=om*solve(om**2*np.eye(dim)-K+1j*om*G,v,assume_a='gen')[0]
  err=max(err,abs(m-om/F(om**2,g,a,b)))
 L=np.linalg.cholesky(K); H=1j*np.block([[np.zeros_like(K),L.T],[-L,-G]])
 eerr=max(eerr,np.max(abs(H-H.conj().T)))
print('finite checks',len(profiles)*3,'resolvent max',err,'Hermiticity',eerr)
assert err<1e-9 and eerr==0
~~~

RESUME HERE: manager audit requested of energy-generator folding, positivity, disjoint-window compact exhaustion and physical scope. Next obligation: derive actual outgoing channel energy from the initial-value solution, distinguishing asymptotic flux from absorptive source spectral density, and test with independently calibrated finite-time propagation/recurrence controls. Do not repeat steady spectral sweep. P1/G1 OPEN. No substantial fundamental discovery or broad decisive falsification; no notification. Prior records and schedules unchanged.
