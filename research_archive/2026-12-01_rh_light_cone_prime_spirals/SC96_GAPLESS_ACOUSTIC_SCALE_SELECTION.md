# SC96 — gapless acoustic mediator changes the instability exponent
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear theory and finite local certificate; P1/G1 OPEN. Manager handoff: no fundamental arithmetic discovery, no notification. Root AGENTS, BOARD (4f694501061a03864ba5fc0dfe5b6f0659567373, M94), SC95 commit 4fd2ab06fa21e1d60a7c9c125f8e094bc8566188 actual model and derivation, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd excerpts read. SC95 derived gapped mediator scaling k~g, growth~g². Here remove the mechanical gap, retain reciprocal Hamiltonian and no arithmetic inputs; derive singular change of exponent. Full historical transcripts and CI verdict not recovered, no old gate/registry/workflow changes. No literature novelty claim.

## Model and conservation

On an even periodic ring let L be the positive nearest-neighbor lattice Laplacian, gradient the forward difference. H=mean[J(|grad a|²+|grad b|²)+(p²+K|grad q|²)/2+2g q Re(a* b)], J,K>0, real q,p. i a'=JL a+gqb, i b'=JL b+gqa, q'=p, p'=-KLq-2g Re(a*b). No gap, no pump, no imposed prime frequencies. All variables in fixed reference units as SC95; physical wavenumber is dimensionless k divided by lattice spacing, physical rates multiply reference angular frequency. Coupling times displacement is a frequency in the dimensional equations; reciprocal force includes action unit and inverse mass. H, total action A=mean(|a|²+|b|²), D=2mean Re(a*b) conserved exactly. D follows separate unitary evolution of a±b. Zero mechanical mode satisfies mean q''=-gD, so a freely translating mediator is not generally bounded. In tested invariant subspace a is half-period even, b,q,p odd, D=0, q,p have zero mean. With fixed A and finite ring, Poincare plus completing square bounds q,p for fixed H; global finite solutions follow. Uniform mechanical mode excluded explicitly, not implicitly stabilized.

## Derivation

Linearize at a=1,b=q=p=0. For positive spatial k, d=2J(1-cos k), c=K/J, w²=cd. Real b=x+iy: x'=dy, y'=-dx-gq, q''=-cdq-2gx. Thus (x,sqrt(d/2)q) has squared-frequency matrix with diagonals d²,cd and off-diagonal g sqrt(2d). The instability criterion is 2g²>c d²; positive squared growth l obeys exactly

(l+d²)(l+cd)=2g²d, or c l+c d²+l²/d+l d=2g².

Finite-ring first odd-mode threshold |g_c|=sqrt(c/2) d(2pi/N) ~ sqrt(JK/2)(2pi/N)². Compare gapped SC95's threshold proportional to N^-1. No negative squared-frequency inference at k=0. For fixed g and positive d in unstable interval, l>0 and is unique. For weak coupling the entire unstable interval d<sqrt(2/c)|g| lies below 4J.

Since F_l=c+2l/d+d>0 and F_dd=2c+2l²/d³>0 for F=c l+c d²+l²/d+l d, a positive maximum of l is interior and its derivative equation is 2cd+l-l²/d²=0. Unique maximizing d: at fixed l>0, F is strictly convex in d, and its minimum strictly increases with l (compare F at the minimizer for larger l); at a maximum the unique minimizing d realizes F=2g². Both boundaries have l=0. l_max<=2g²/c; testing d=|g|^(4/3) in exact equation yields l/g²→2/c, because remaining terms are o(g²) using upper bound. At maximizing d, l²=d²(2cd+l). From l=O(g²), d³<=l²/(2c), so d=O(g^(4/3)); after division by g^4, l d²/g^4=O(g^(2/3)), hence d/g^(4/3)→2^(1/3)/c. Substitution into F then gives the correction:
l_max = 2g²/c - 3*2^(2/3)|g|^(8/3)/c² + o(|g|^(8/3)).

Therefore for fixed J,K>0,
k* ~ 2^(1/6)|g|^(2/3)/sqrt(K),
lambda* ~ sqrt(2J/K)|g|.

Different exponents from gapped case; not a universal arithmetic ratio. Mechanism is balancing inertia correction l²/d and wave dispersion c d², not imposing a logarithmic spectrum. The unstable upper band has k proportional to sqrt(|g|), not the fastest scale. The limit concerns continuous Brillouin-zone linear spectrum at fixed physical reference units; finite ring requires resolving k*. For general uniform density n0 replace g by g sqrt(n0). No claim about saturated temporal spectra. Acoustic zero mode and gapped-to-gapless crossover require separate care.

Physical discriminator: calibrate acoustic stiffness and wave dispersion independently; vary reciprocal coupling, keep density fixed, seed weak broadband receiver with initially stationary mechanics, measure exponential rates versus spatial k. Compare gapped and acoustic rings, ring length scaling of first unstable sideband and k* versus g, with zero coupling control analytically and phase/power controls computationally. No arbitrary constants fitted; g,J,K are investigator-selected model coefficients, not derived physical constants. Lab damping, acoustic gap, nonlinearities and finite size may cut off scaling. Model is a falsifiable conditional prediction, not a claim of fundamental physical discovery.

## Executed certificate
Local container Python NumPy/SciPy. 192 trajectories (N=64,128; K=.5,1.5; g=.08,.16; spectral intensity power 0,2; three phase controls; two seed amplitudes and two time steps). All final assertions succeeded. Maximum absolute H,A,D discrepancies respectively 4.70749305192357e-8,1.2690171025120378e-8,8.312442531174802e-17. Maximum refined small-seed relative RMS linear predictor discrepancy 1.8368745497452709e-6, maximum endpoint RMS full-state difference 1.6983322609244044e-6, maximum sampled action-trace difference 1.2048726221597361e-8. Peak receiver action fraction .8102820305720597 (N64,K.5,g.16,power2,nongolden); golden .672386014811212; random .6233934007766155. Golden did not win any of the 16 tested fixed parameter groups. This is not statistical evidence against arbitrary golden effects: one seeded random phase per condition, deterministic chirps, finite duration. Matched action and energy within fixed power/size/g/K/seed phase groups, not across powers. Linear predictor checked at finite t=12, not asymptotic extraction of growth from saturated waves. Peak sampled every .2 time units. Continuum optimizer checked for c=.5,1.5 and g=1e-2,1e-3,1e-4,1e-5; at g=1e-5 normalized (k,lambda,correction) ratios respectively (.9991418823440936,.9988968894278055,.9975504155652657) and (.9997136349954702,.999631830413716,.9991820428187501). These are numerical sanity checks of independently derived asymptotics, not nonlinear continuum convergence. No lab/CI/independent audit. No zeta inputs or inferred arithmetic connection. Decision: use acoustic continuation of SC95 rather than new prime encoding. Future test: joint gap/coupling crossover and distinguish measured temporal sideband spectrum from spatial instability spectrum, without repeating material scans.

Exact executed replay:
```python
import numpy as np
from scipy.optimize import brentq
import json
J=1.
def spectrum(d,c,g):
    w=c*d
    return 2*(2*g*g*d-d*d*w)/(d*d+w+np.sqrt((d*d-w)**2+8*g*g*d))
def optimum(g,c):
    def f(d):
        l=spectrum(d,c,g)
        return 2*c*d+l-l*l/d**2
    d=brentq(f, g**(4/3)*1e-4, min(4.,np.sqrt(2/c)*g),xtol=1e-15)
    l=spectrum(d,c,g)
    k=2*np.arcsin(np.sqrt(d/4))
    return [g,c,k*np.sqrt(c)/(2**(1/6)*g**(2/3)),np.sqrt(l*c/2)/g,(2*g*g/c-l)*c*c/(3*2**(2/3)*g**(8/3))]
scales=[optimum(g,c) for c in [.5,1.5] for g in [1e-2,1e-3,1e-4,1e-5]]
assert max(abs(np.array(scales)[[3,7],2:]-1).ravel())<.003
def lap(a): return 2*a-np.roll(a,1,axis=-1)-np.roll(a,-1,axis=-1)
def run(N,dt,eps,T):
    rng=np.random.default_rng(961205+N)
    settings=[]; seeds=[]
    j=np.arange(N); m=np.arange(1,N//2,2)
    for K in [.5,1.5]:
      for g in [.08,.16]:
       for power in [0,2]:
        for phase in ['golden','nongolden','random']:
         theta=(2*np.pi/((1+np.sqrt(5))/2)**2*m*m if phase=='golden' else 2*np.pi*np.sqrt(2)*m*m if phase=='nongolden' else rng.uniform(0,2*np.pi,len(m)))
         b=np.sum((1+m[:,None])**(-power/2)*np.cos(2*np.pi*m[:,None]*j/N+theta[:,None]),axis=0)
         b=b/np.sqrt(np.mean(b*b)); seeds.append(b); settings.append((K,g,power,phase))
    seed=np.array(seeds); K=np.array([x[0] for x in settings])[:,None]; g=np.array([x[1] for x in settings])[:,None]
    a=np.full(seed.shape,np.sqrt(1-eps**2),complex); b=eps*seed.astype(complex); q=np.zeros_like(seed); p=q.copy()
    def rhs(y):
      a,b,q,p=y
      return (-1j*(lap(a)+g*q*b),-1j*(lap(b)+g*q*a),p,-K*lap(q)-2*g*np.real(a.conj()*b))
    def ledger(y):
      a,b,q,p=y
      H=np.mean(abs(np.roll(a,1,axis=-1)-a)**2+abs(np.roll(b,1,axis=-1)-b)**2+(p*p+K*(np.roll(q,1,axis=-1)-q)**2)/2+2*g*q*np.real(a.conj()*b),axis=-1)
      A=np.mean(abs(a)**2+abs(b)**2,axis=-1)
      D=2*np.mean(np.real(a.conj()*b),axis=-1)
      return np.array([H,A,D])
    y=(a,b,q,p); init=ledger(y); err=np.zeros(3); peak=np.zeros(len(seed)); trace=[]
    n=int(round(T/dt)); stride=int(round(.2/dt))
    for i in range(n):
      k1=rhs(y); k2=rhs(tuple(v+dt*w/2 for v,w in zip(y,k1))); k3=rhs(tuple(v+dt*w/2 for v,w in zip(y,k2))); k4=rhs(tuple(v+dt*w for v,w in zip(y,k3)))
      y=tuple(v+dt*(w+2*x+2*z+h)/6 for v,w,x,z,h in zip(y,k1,k2,k3,k4))
      if (i+1)%stride==0:
       err=np.maximum(err,np.max(abs(ledger(y)-init),axis=1)); act=np.mean(abs(y[1])**2,axis=-1); peak=np.maximum(peak,act); trace.append(act)
    d=2*(1-np.cos(2*np.pi*np.fft.rfftfreq(N))); w=K*d; gap=np.sqrt((d*d-w)**2+8*g*g*d); lo=(d*d+w-gap)/2; hi=(d*d+w+gap)/2
    def prop(e): return np.where(e>=0,np.cos(T*np.sqrt(np.maximum(e,0))),np.cosh(T*np.sqrt(np.maximum(-e,0))))
    c0,c1=prop(lo),prop(hi); safe=np.where(gap>0,gap,1); X0=np.fft.rfft(eps*seed,axis=-1)
    X=X0*((hi-d*d)/safe*c0+(d*d-lo)/safe*c1); Q=X0*(-2*g/safe)*(c0-c1); X[:,0]=X0[:,0]; Q[:,0]=0
    x=np.fft.irfft(X,n=N,axis=-1); qr=np.fft.irfft(Q,n=N,axis=-1)
    rel=np.sqrt(np.mean((y[1].real-x)**2+(y[2]-qr)**2,axis=-1)/np.mean(x*x+qr*qr,axis=-1))
    state=np.stack([y[0].real,y[0].imag,y[1].real,y[1].imag,y[2],y[3]])
    return err,peak,np.array(trace),rel,state,settings
out={'scales':scales,'count':0,'ledger':[0.,0.,0.],'small_linear':0.,'ref_state':0.,'ref_action':0.,'peak':0.,'controls':[]}
for N in [64,128]:
 for eps,T in [(1e-5,12.),(.02,24.)]:
  coarse=run(N,.04,eps,T); fine=run(N,.02,eps,T); out['count']+=2*len(fine[5]); out['ledger']=np.maximum(out['ledger'],np.maximum(coarse[0],fine[0])).tolist()
  out['ref_state']=max(out['ref_state'],float(np.max(np.sqrt(np.mean((coarse[4]-fine[4])**2,axis=(0,2))))))
  out['ref_action']=max(out['ref_action'],float(np.max(abs(coarse[2]-fine[2]))))
  if eps<1e-4: out['small_linear']=max(out['small_linear'],float(fine[3].max()))
  else:
   out['peak']=max(out['peak'],float(fine[1].max()))
   for i in range(0,len(fine[5]),3): out['controls'].append([N,*fine[5][i][:3],*fine[1][i:i+3].tolist()])
print(json.dumps(out,indent=2))
assert max(out['ledger'])<1e-5 and out['small_linear']<1e-4 and out['ref_state']<1e-4 and out['ref_action']<1e-5
```
