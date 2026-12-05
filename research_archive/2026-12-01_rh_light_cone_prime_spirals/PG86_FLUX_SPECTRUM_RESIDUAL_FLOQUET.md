# P-G86 — Outgoing energy spectrum and residual mechanical Floquet test
2026-12-05. Scoped analytic identity + executed finite-model numerical observations. PHYSICAL IDENTIFICATION PENDING; no RH or publication-novelty claim. Manager handoff; no notification for model-specific work.

Continuity: AGENTS a45bff80, RESEARCH_STATE 91e1c96f, log 4fccb595, research/continuity protocols, PRIME_GEOMETRY c633efb8 and latest BOARD 028cba40 (M86 tail) read. Exact PG85 commit 598ed95034c9b1109de8ea50e2f957b76b803c76 read, including native force and energy code. PG84 instability and PG85 ringdown are prior results, not discoveries here. Retrieved Dec 1 and Nov 30 conversation excerpts: unsigned cone law, signed-transform obstruction, prime-loop model explicitly encoding prime delay/split, no independent physical identification. Full historical transcripts and exhaustive archive search unavailable. Separate RH lane, no old gate/registry/workflow or board edits.

## Physical question and derivation
Use PG85 unaltered nondimensional chain, same autonomous reciprocal exponential attachment stiffness. At a bond j,j+1 outside attachment region, local energy e_j = v_j²/2 + [(u_j-u_(j-1))²+(u_(j+1)-u_j)²]/4. Newton's equations give e'_j = J_(j-1)-J_j - gamma_j v_j², J_j=-(v_j+v_(j+1))(u_(j+1)-u_j)/2. This is exact, not displacement power. Summing exterior sites (including half cut bond and full ghost bond at far end) gives integrated outward flux = exterior stored-energy change + exterior damping work. Both cuts are inside undamped region, with no exterior initial excitation. For a propagating right-going monochromatic mode u_j=Re(U exp(i(kj-omega t))), mean J=omega sin(k)|U|²/2, omega=2 sin(k/2); hence positivity for k in (0,pi), and mean flux=group velocity times mean energy per site. Evanescent modes alone have zero mean flux. Restore dimensions with mass m0, spring k0, lattice spacing a, time sqrt(m0/k0); dimensional J has units energy/time. No zeta inputs.

Measure signed spectral energy flux on two cuts from *unwindowed* synchronous bond strains and signed mean velocities. If S_l,V_l and S_r,V_r are NumPy unnormalized DFTs, the positive-frequency bins have integrated energy 2 dt/N Re(S_l conjugate(V_l)+S_r conjugate(V_r)); DC and Nyquist use half this weight. Parseval makes the sum exactly the sampled rectangle integral of the measured outward flux. Finite records can have negative bins (near-field/interference); never force positivity. Frequencies above the propagating band edge are controls, not propagating modes. The flux-defined radiation action proxy sum E_bin/omega_bin on .25<omega<2 has dimensions energy*time and excludes low frequencies deliberately, not an exact conservation law.

## Executed results
Local container Python 3, NumPy 2.3.5, SciPy 1.17.0, Numba 0.65.1; OPENBLAS_NUM_THREADS=1. Eight nonlinear ringdown integrations with full time-step flux records; Parseval and ledger assertions passed. No interval error bound. Bands fixed by midpoint w-Omega/2 between bare lower sideband and carrier; also .25 and band edge 2. Energies normalized by initial total E0. Data columns case | D | Qenergy | net cut flux | low (.25,mid) | high (mid,2) | dominant angular freq | action proxy/E0:
base | .8673110694 | .1313106856 | .8673110790 | .1561147696 | .7111931094 | 1.6007622875 | .6169704384
fine dt/2 | .8685711323 | .1310930521 | .8685711413 | .1558595738 | .7127083812 | 1.5997956436 | .6177531341
far cut B=200 | .8673110499 | .1313103589 | .8673110608 | .1561146572 | .7111932056 | 1.6007622875 | .6169703282
half A | .8578799836 | .1407846979 | .8578799836 | .1616612853 | .6962181132 | 1.6087048781 | .6169802595
half A fine | .8594319383 | .1402263575 | .8594319383 | .1610671892 | .6983641680 | 1.6082859991 | .6177539222
seeded random | .8176556140 | .1811687283 | .8176556143 | .1789861791 | .6386692856 | 1.5311639272 | .6376568477
quadratic mass | .5652174054 | .4338218672 | .5652174054 | .4491404441 | .1160768599 | .8380802556 | .6021245105
uncoupled | 4.31e-28 | .0000310857 | 4.34e-28 | 1.50e-28 | 2.49e-28 | (noise) | 3.98e-28

Max absolute normalized flux-versus-damping discrepancy 1.10e-8, maximum sampled normalized total energy ledger discrepancy .001729, timestep-halved baseline .0004090. Maximum normalized negative-bin sum 7.91e-8, absolute above-band net fraction <4e-9 in all runs. No full spectral positivity theorem for finite records. Baseline bare w=1.618034, Omega=.765147, lower sideband=.852887. About 82% of escaped energy is above the midpoint, not in the low-sideband band. Thus late displacement peak in PG85 corresponds to substantial actual energy transfer, not merely a weak-amplitude signal. The simpler fixed-frequency decay bookkeeping would require outgoing action/E0=1/w-Qenergy/(E0*Omega)=.446419 (baseline), inconsistent with measured .616970. This model fails the single-branch decay picture. Numerically the outgoing proxy is instead close to original carrier action/E0=1/w=.618034 at both amplitudes (fine: .6177531 and .6177539), even under different energy fractions; no exact action invariant derived. Generic quadratic mass control changes dominant band. No prime/log spectral claim.

## Residual transverse stability
Exact invariant orbit u=s=0, q=Q cos(Omega t). At linear order q perturbation decouples (force feedback quadratic in wave extensions), so the wave block is time-periodic linear system with k_±=kap exp(±g Q cos(Omega t)). Linear mass-normalized stiffness positive at each time, but that alone does not prove Floquet stability. E_wave'= -sum gamma v² + (1/2)sum k'_i r_i²; mechanical modulation may supply energy to perturbations. In finite chain build complete 2d×2d monodromy by propagating identity with split damping Verlet over one mechanical period, compute maximum log|lambda|/period. PG85 baseline final Q≈.6498844 inferred from mechanical energy (initial seed energy correction omitted, negligible for this diagnostic).
Executed nine monodromy calculations, no automated assertions for this subtest; max real rates:
B=25,h=.05: -8.86640024e-4
B=50,h=.05: -3.74244975e-4
B=100,h=.05: -8.65229850e-5
B=50,h=.025: -3.73899329e-4
B=50 Q=0: 3.24e-16; g=0: 3.24e-16
B=50 Q doubled: -3.39605581e-4; quadrupled: -3.54591703e-4
B=50 no damping: 1.46e-15.
No growing multiplier detected in these finite discretizations. Damped rate approaches zero with increasing size, so no uniform stability gap, no assertion of exact outgoing or nonlinear stability. The undamped neutral result is within numerical precision; not a proof of unit-circle spectrum.

## Reproduction
First two functions force and energy are exactly PG85's executable definitions (source commit above). The following is the executed continuation, using those functions with numpy as np and numba.njit. Original scripts /tmp/pg86.py and /tmp/pg86floq.py ran locally, both exit 0. Compact formatting below preserves operations.

```python
import numpy as np
from numba import njit
from scipy.linalg import eigvals
# paste force and energy from PG85 here
@njit
def run(L,m,B,mu,g,Om,A,seed,dt,T,cut):
 w=2*np.sin(np.pi*m/(2*L));kap=mu*w*w;N=2*B+L+1
 u=np.zeros(N);v=np.zeros(N);s=np.zeros(2);sv=np.zeros(2)
 for j in range(1,L):u[B+j]=np.sin(np.pi*m*j/L)
 s[0]=-u[B+1]/kap;s[1]=-u[B+L-1]/kap
 u*=A;s*=A;q=seed;qv=0.;gam=np.zeros(N)
 for j in range(B//2):gam[j]=gam[N-1-j]=.7*((B//2-j)/(B//2))**3
 dec=np.exp(-gam*dt/2);E0=energy(u,v,s,sv,q,qv,L,B,kap,g,Om,mu);loss=0.;maxerr=0.;n=int(round(T/dt));out=np.zeros((n,4));f,fs,fq=force(u,s,q,L,B,kap,g,Om)
 a=B-cut-1;b=B+L+cut
 for i in range(n):
  out[i,0]=u[a+1]-u[a];out[i,1]=(v[a]+v[a+1])*.5
  out[i,2]=u[b+1]-u[b];out[i,3]=-(v[b]+v[b+1])*.5
  loss+=.5*np.dot(v*v,1-dec*dec);v*=dec
  v+=dt/2*f;sv+=dt/(2*mu)*fs;qv+=dt/2*fq
  u+=dt*v;s+=dt*sv;q+=dt*qv
  f,fs,fq=force(u,s,q,L,B,kap,g,Om)
  v+=dt/2*f;sv+=dt/(2*mu)*fs;qv+=dt/2*fq
  loss+=.5*np.dot(v*v,1-dec*dec);v*=dec
  if i%100==0:
   e=energy(u,v,s,sv,q,qv,L,B,kap,g,Om,mu);maxerr=max(maxerr,abs(e+loss-E0)/E0)
 return out,E0,loss,.5*(qv*qv+Om*Om*q*q),energy(u,v,s,sv,q,qv,L,B,kap,g,Om,mu),maxerr
def spectrum(x,dt):
 n=len(x);f=np.fft.rfft(x,axis=0);p=(f[:,0]*f[:,1].conj()+f[:,2]*f[:,3].conj()).real*dt/n
 p[1:-1 if n%2==0 else None]*=2
 om=2*np.pi*np.fft.rfftfreq(n,dt)
 assert abs(p.sum()-dt*np.sum(x[:,0]*x[:,1]+x[:,2]*x[:,3]))<1e-10
 return om,p
w=2*np.sin(3*np.pi/10);Om=2-w+.31*(2*w-2)
rng=np.random.default_rng(851205);mu,g=rng.uniform(.6,.9,2)
cases=[('base',5,3,100,.7,.8,Om,.5,.01,.05,6500,3),('fine',5,3,100,.7,.8,Om,.5,.01,.025,6500,3),('cut',5,3,200,.7,.8,Om,.5,.01,.05,6500,30),('half',5,3,100,.7,.8,Om,.25,.005,.05,30000,3),('half_fine',5,3,100,.7,.8,Om,.25,.005,.025,30000,3),('random',7,4,100,mu,g,.81,.5,.01,.05,6500,3),('power',8,5,100,.6*(8/5)**2,.8,.82,.5,.01,.05,6500,3),('zero',5,3,100,.7,0.,Om,.5,.01,.05,6500,3)]
for name,L,m,B,mu,g,Om,A,seed,dt,T,cut in cases:
 x,E0,D,Q,E,err=run(L,m,B,mu,g,Om,A,seed,dt,T,cut);o,p=spectrum(x,dt);p/=E0;w=2*np.sin(np.pi*m/(2*L))
 mid=(w-Om+w)/2
 bands=[p[(o>=lo)&(o<hi)].sum() for lo,hi in [(0,.25),(.25,mid),(mid,2),(2,np.inf)]]
 neg=-p[p<0].sum();peak=o[np.argmax(p)];act=np.sum(p[(o>.25)&(o<2)]/o[(o>.25)&(o<2)])
 print(name,D/E0,Q/E0,E/E0,p.sum(),err,bands,neg,peak,act,1/w-Q/E0/Om)
 assert abs(p.sum()-D/E0)<.003 and err<.003
 if g==0:assert abs(p.sum())<1e-10
def monodromy(L,m,B,mu,g,Om,Q,h,absorb=True):
 w=2*np.sin(np.pi*m/(2*L));kap=mu*w*w;N=2*B+L+1;d=N+2;per=2*np.pi/Om;n=int(np.ceil(per/h));dt=per/n
 gam=np.zeros(d)
 if absorb:
  for j in range(B//2):gam[j]=gam[N-1-j]=.7*((B//2-j)/(B//2))**3
 dec=np.exp(-gam*dt/2)[:,None];I=np.eye(2*d);x=I[:d].copy();v=I[d:].copy()
 def force(x,t):
  f=np.zeros_like(x);f[:N]=-2*x[:N];f[1:N]+=x[:N-1];f[:N-1]+=x[1:N]
  k=kap*np.exp(g*Q*np.cos(Om*t)*np.array([1.,-1.]));sm=np.sqrt(mu)
  for a,b,j in [(B,N,0),(B+L,N+1,1)]:
   r=x[b]/sm-x[a];f[a]+=k[j]*r;f[b]-=k[j]*r/sm
  return f
 f=force(x,0.)
 for i in range(n):
  v*=dec;v+=dt/2*f;x+=dt*v;f=force(x,(i+1)*dt);v+=dt/2*f;v*=dec
 e=eigvals(np.vstack((x,v)),overwrite_a=True,check_finite=True);return np.log(np.abs(e)).max()/per
L,m,mu,g=5,3,.7,.8;w=2*np.sin(3*np.pi/10);Om=2-w+.31*(2*w-2);kap=mu*w*w
M=sum(np.sin(np.pi*m*j/L)**2 for j in range(1,L))+mu*sum((np.sin(np.pi*m*j/L)/kap)**2 for j in [1,L-1]);E0=.5*M*w*w*.5**2
Q=np.sqrt(2*.1313106856*E0)/Om
for B,h,Q2,gg,ab in [(25,.05,Q,g,True),(50,.05,Q,g,True),(100,.05,Q,g,True),(50,.025,Q,g,True),(50,.05,0,g,True),(50,.05,Q,0,True),(50,.05,2*Q,g,True),(50,.05,4*Q,g,True),(50,.05,Q,g,False)]:
 print(B,h,Q2,gg,ab,monodromy(L,m,B,mu,gg,Om,Q2,h,ab))
```

## Manager handoff / resume
Physical discriminator: simultaneous strain and velocity measurements outside both attachments determine energy-flux spectrum, not simply displacement amplitude. Compare low/high branch fractions and action proxy against calibrated carrier energy/frequency as amplitude and mass change; excite mechanical-only residual and measure weak perturbation gain. Investigator-selected material laws, initial carrier, cut and frequency bands; finite sponge and finite time, no laboratory, independent audit or exact infinite-lead Floquet analysis. Next: derive action balance in weak-wave slowly modulated reciprocal scattering; test whether apparent conservation is asymptotic or accidental with an additional independently controlled sideband and an exact outgoing boundary. No autonomous prime or zeta structure yet. Preserve schedules and previous research.
