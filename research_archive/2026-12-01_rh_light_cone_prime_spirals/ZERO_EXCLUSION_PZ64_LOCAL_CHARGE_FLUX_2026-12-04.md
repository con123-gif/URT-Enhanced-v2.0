# P-Z64 — 2026-12-04 — local binding margin and charge flux in reciprocal wave packets

Manager audit requested. Preflight: AGENTS.md, CONTINUITY_PROTOCOL 61459cfd, RESEARCH_STATE 91e1c96f opening, RESEARCH_LOG 4fccb595 opening, RESEARCH_PROTOCOL ca67d897, BOARD through M66, ZERO_EXCLUSION 9dcabf1b and P-Z63 commit ac63ee6a567d66f19a5666bce4bbd2a73a52115a read. P-Z63 reports large charge amplification but no permanent binding. Full earlier transcripts and all auxiliary specialist notes not recovered; commit confined to this lane. P1/G1 open; no physical gate or schedule changes.

## Exact local energy discriminator

Use P-Z63 reciprocal PDE with complex u, real v, p=u_t,w=v_t, r=|u|², g=2M:
u_tt-u_xx+u+|u|²u+|u|⁴u-gvu=0; v_tt-v_xx+M²v=g|u|²/2.
Complete square in potential:
V=r/2-r²/4+r³/6+(M²/2)(v-g r/(2M²))².
For the decoupled control g=0 the quartic coefficient is +1/4. Because 1-r/2+r²/3 >=13/16 (minimum r=3/4), e>= (|p|²+(13/16)|u|²)/2 >=sqrt(13/16)|q|, q=Im(conj(u)p). This holds pointwise, also with the positive half-bond assignment of P-Z63. Hence B=int|q|<=4E/sqrt(13) in these models, even for exactly zero signed total Q. The lower bound is sharp for homogeneous fields at the minimizing amplitude with v static and p=i sqrt(13/16)u; it is not a localized solution assertion. The reference free particle energy per charge is 1 in units with primary mass/speed 1. If sup|u|<=a<sqrt(2), then e>=sqrt(1-a²/2)|q|. Thus a globally isolated system with E<|Q| cannot uniformly disperse to zero amplitude. This is the conventional energy-charge obstruction, not proof of a stationary soliton, orbital stability, fission stability or quantized charge. Related established work: https://link.springer.com/article/10.1140/epjc/s10052-022-10772-5 (2022). No literature novelty claimed.

For a fixed interval I, E_I=int e, Q_I=int q. With outward currents F_E=J_E(right)-J_E(left), F_Q=J_Q(right)-J_Q(left), conservation gives dE_I/dt=-F_E, dQ_I/dt=-F_Q. The local binding margin D_I=|Q_I|-E_I obeys D_I(t)>=D_I(t0)-int(|F_Q|+|F_E|)dt by triangle inequality. If a strictly positive margin persists, the above amplitude inequality requires sup_I|u|² >=2[1-(E_I/|Q_I|)²] whenever E_I<|Q_I|. Nonzero flux can remove this protection entirely; zero total charge does not conserve B or each region's signed Q. For an isolated collection of intervals to account for *all* energy with each E_I<|Q_I|, the total E must be less than B (strict sum inequality). This is only a necessary condition for that exhaustive partition, not for individual bound objects embedded in radiation. Positive local margin with a changing interval is not a conserved quantity. In particular, no proof of permanent localization follows from large B/B0.

On periodic discrete grid, e_j uses half adjacent gradient-bond energy and square-completed V. J_E is P-Z63 bond current; J_Q,j=-Im(conj(u_j)u_(j+1))/dx. Continuous-time semidiscrete identities dx e'_j=J_E,j-1-J_E,j, dx q'_j=J_Q,j-1-J_Q,j hold exactly; velocity Verlet preserves total Q algebraically. Energy and integrated current errors checked numerically. Measure (i) B/E0, (ii) maximum positive (|Q_I|-E_I)/E0 across ALL contiguous periodic intervals by a sliding prefix minimum for each sign; (iii) maximum |Q_I|/E_I at widths 4,8,16,32,64,128 with E_I>=.01E0. At t=160 select the fixed interval of (iii) and track both currents at every subsequent step until t=320. Selection is a diagnostic, not a predicted preferred wavelength or a moving cluster tracker. Sample all-interval statistics every 8 time units. Exact pointwise bound implies statistic (ii)<=4/sqrt(13)-1 in the exact energy-conserving case (finite numerical slack could be needed; observed margins far below). No primes, zeta modes, golden values or fitted constants.

## Local executed experiment, eight trajectories

Same P-Z63 Gaussian/seed wavelength and zero initial mediator, enlarged periodic box 1024, T=320, dx=.5 dt=.04 and dx=.25 dt=.02 for near-resonant pair. Gaussian E0=6.97662808 (base),6.97662812 (fine), identical across masses. Power and seeded random profiles at M=1.85, base resolution; their energy differs from Gaussian. Uncoupled and heavy controls matched Gaussian initial energy. All assertions passed. Max relative energy error 9.43211e-4 overall, 1.85623e-4 fine; max normalized Q drift 5.88205e-16, max fixed-aperture flux budget residual 4.76436e-5 overall, 5.20590e-6 fine. Exact continuum convergence/error enclosure not established; smooth tails and periodic boundaries, no infinite-time claim.

Columns (M,profile,dx): maximum B/E0, maximum positive interval deficit/E0, maximum ratio (iii); final B/E0, final deficit/E0, final ratio.
1.85 Gaussian .5: .749831732,.000696754,.994479672; .74008646,0,.96611550.
1.85 Gaussian .25: .751349189,.000683720,.995635233; .74020217,0,.97542869.
2.15 Gaussian .5: .36599766,0,.85768617; .25207307,0,.84876991.
2.15 Gaussian .25: .34337793,0,.89274960; .27232870,0,.79612714.
3 Gaussian .5: .01195845,0,.11046514; .01041758,0,.08749473.
uncoupled Gaussian .5: .03577837,0,.09189822; .03577837,0,.09189822.
1.85 power .5: .794868607,.000232586,.999081292; .79384112,0,.98826317.
1.85 random .5: .589586269,.000038267,.993076949; .56930743,0,.95787958.

Fixed chosen interval at t=160, fine M=1.85 x=3 width4, (E_I,Q_I)/E0=(.03101114,-.03074612) -> (.02104305,-.01903798); integrated outward energy and signed charge currents/E0=(.00996755,-.01170815). Fine M=2.15 x=4.75 width4, (.01160052,.00864846)->(.02484343,.00705400), currents=(-.01324103,.00159446). Base M=2.15 Q_I nearly vanishes at final time; refined result differs significantly. Therefore no robust prediction about that fixed interval's final charge beyond its lack of submass protection in both grids. Power and random control final deficits also zero. In the light mediator cases some small intervals temporarily give E_I<|Q_I|, but the maximum deficit is tiny, and none is detected in any interval at final sampled time in any trajectory. Peak light deficit reproduces roughly between the two grids but no rigorous sign error enclosure, and temporal sampling could miss later transient crossings. No whole-system protected partition observed (all B/E0<1). Charge amplification alone is not evidence of a protected localized state. No permanent soliton exclusion, no new arithmetic law. This is a finite model-specific diagnostic, not substantial fundamental discovery.

## Executed reproduction (Python/NumPy)

```python
import numpy as np
from collections import deque

def run(M,g,shape='gaussian',dx=.5,dt=.04,T=320,seed=63):
 L=1024.;N=round(L/dx);x=(np.arange(N)-N//2)*dx;W=36.;A=.45
 rr=np.random.default_rng(seed);ph=rr.uniform(0,2*np.pi,24);ns=np.arange(5,29)
 r=sum(np.cos(2*np.pi*n*x/640+a) for n,a in zip(ns,ph))/np.sqrt(12)
 f=np.exp(-x*x/(2*W*W)) if shape=='gaussian' else (1+(x/W)**2)**-2
 if shape=='random': f=np.exp(-x*x/(2*W*W))*(1+.15*r)
 u=(A*f).astype(complex);p=1j*.001*A*f*r;p-=1j*u.real*np.sum(u.real*p.imag)/np.sum(u.real**2)
 v=np.zeros(N);w=np.zeros(N)
 def lap(z):return (np.roll(z,1)+np.roll(z,-1)-2*z)/dx**2
 def force():
  a=abs(u)**2;return lap(u)-u*(1+a+a*a-g*v),lap(v)-M*M*v+g*a/2
 def obs():
  r=abs(u)**2;q=(u.conj()*p).imag
  b=(abs(np.roll(u,-1)-u)**2+(np.roll(v,-1)-v)**2)/(2*dx**2)
  e=(abs(p)**2+w*w+r+M*M*(v-g*r/(2*M*M))**2)/2+(1/4-g*g/(8*M*M))*r*r+r**3/6+(b+np.roll(b,1))/2
  je=-(((p+np.roll(p,-1)).conjugate()*(np.roll(u,-1)-u)).real+(w+np.roll(w,-1))*(np.roll(v,-1)-v))/(2*dx)
  jq=-(u.conj()*np.roll(u,-1)).imag/dx
  return e,q,je,jq
 e,q,je,jq=obs();E0=dx*sum(e);Q0=dx*sum(q);B0=dx*sum(abs(q));a,b=force()
 steps=round(T/dt);dt=T/steps;stride=round(8/dt);window=None;flux=np.zeros(2);prev=np.zeros(2);base=np.zeros(2);err=0;qerr=0;ferr=0;rec=[]
 def measure(e,q):
  dmax=0.;best=None
  for sign in [-1,1]:
   z=dx*(sign*q-e);c=np.r_[0,np.cumsum(np.tile(z,2))];dq=deque([0])
   for j in range(1,2*N):
    while dq and dq[0]<j-N:dq.popleft()
    if dq and c[j]-c[dq[0]]>dmax:dmax=c[j]-c[dq[0]];best=(dq[0],j,sign)
    if j<N:
     while dq and c[dq[-1]]>=c[j]:dq.pop()
     dq.append(j)
  best_r=0.;win=None
  for width in [4,8,16,32,64,128]:
   n=round(width/dx);ce=np.r_[0,np.cumsum(np.tile(e,2))*dx];cq=np.r_[0,np.cumsum(np.tile(q,2))*dx];EE=ce[n:n+N]-ce[:N];QQ=cq[n:n+N]-cq[:N]
   ratios=np.divide(abs(QQ),EE,out=np.zeros_like(EE),where=EE>=.01*E0);j=np.argmax(ratios)
   if ratios[j]>best_r:best_r=ratios[j];win=(int(j),int(j+n-1))
  return dmax/E0,best_r,win
 for i in range(steps+1):
  if i:
   p+=dt/2*a;w+=dt/2*b;u+=dt*p;v+=dt*w;a,b=force();p+=dt/2*a;w+=dt/2*b
  if window is not None or i%stride==0:
   e,q,je,jq=obs();E=dx*sum(e);Q=dx*sum(q);err=max(err,abs(E/E0-1));qerr=max(qerr,abs(Q-Q0)/E0)
   if window is not None:
    l,h=window;cur=np.array([je[h%N]-je[(l-1)%N],jq[h%N]-jq[(l-1)%N]]);flux+=dt*(prev+cur)/2;prev=cur
    ii=np.arange(l,h+1)%N;val=dx*np.array([sum(e[ii]),sum(q[ii])]);ferr=max(ferr,np.max(abs(val-base+flux))/E0)
   if i%stride==0:
    deficit,ratio,win=measure(e,q);B=dx*np.sum(abs(q));rec.append((i*dt,B/E0,deficit,ratio))
    if abs(i*dt-160)<dt/2:
     window=win;l,h=win;ii=np.arange(l,h+1)%N;base=dx*np.array([sum(e[ii]),sum(q[ii])]);prev=np.array([je[h%N]-je[(l-1)%N],jq[h%N]-jq[(l-1)%N]])
 rec=np.array(rec);l,h=window;ii=np.arange(l,h+1)%N;val=dx*np.array([sum(e[ii]),sum(q[ii])])
 assert err<.002 and qerr<1e-10 and ferr<.002
 assert np.max(rec[:,2])<1/np.sqrt(13/16)-1+1e-6
 print(M,g,shape,dx,'E0',E0,'B0',B0,'maxB/E0,deficit,ratio',rec[:,1:].max(axis=0),'t160',rec[20,1:],'t320',rec[-1,1:],'window',x[l],(h-l+1)*dx,'start/end/flux',base/E0,val/E0,flux/E0,'errors',err,qerr,ferr,flush=True)
 return rec
if __name__=='__main__':
 for M,g in [(1.85,3.7),(2.15,4.3),(3.,6.),(1.,0.)]:run(M,g)
 for M in [1.85,2.15]:run(M,2*M,dx=.25,dt=.02)
 for s in ['power','random']:run(1.85,3.7,shape=s)
```

Physical discriminator: calibrate mass and potential independently, measure both quadratures and their velocities, mediator field and gradients; reconstruct q,e and two independent currents, not only phase winding or total charge. Compare matched Gaussian packets across resonance; use generic power/random preparations as shape controls. The laboratory energy/charge units have ratio m (or hbar times angular frequency for a canonically normalized quantum charge); simulation uses m=1, classical charge normalization. No apparatus or physical data. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact bound and finite receipt, independent audit pending; P1/G1 OPEN. No notification. RESUME HERE: derive near-resonant reciprocal slow-envelope equations from independent Hamiltonian and test mediator depletion and dispersion, rather than extend generic trajectory sweeps. In particular examine whether the nonlinear reciprocal degeneracy creates an independently observable logarithmic scale, or only ordinary material-specific beating. No presumed RH or arithmetic amplitudes.
