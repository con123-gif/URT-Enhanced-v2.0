# P-G85 — Autonomous nonlinear depletion of a compact wave into a mechanical oscillator and outgoing phonons
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for energy identity and scoped finite-reservoir numerical observation. Not an RH result or universal physical discovery. Manager handoff below. No user notification requested for model-specific results.

Continuity: read AGENTS.md, RESEARCH_STATE (91e1c96f), log (4fccb595), protocol (ca67d897), continuity (61459cfd), PRIME_GEOMETRY (c633efb8), BOARD (1ba824b6, M85), historical CI summary 46cd2147 (not a verdict on this work). Exact prior PG84 commit f09426f6ddaa5cc2127681130fa0f548c75bdfce read: balanced compact wave can have outgoing transverse Floquet instability, not yet full nonlinear depletion. PG83 referenced there. Full historical transcripts and exhaustive auxiliary search not recovered. Separate RH project, not native Cathedral gate work; no old queue, registry, peer file or workflow edits.

## Native model and exact energy ledger
Use PG84 unit lattice masses and nearest-neighbor unit springs; sites 0 through L between attachments, B additional sites each side, fixed outer ghost sites. Side masses mu, coordinate s_i, extension r_i=s_i-u_i, i=0,L; mechanical coordinate q with unit mass and potential Omega^2 q^2/2. Positive stiffness k_i=kap exp(±g q), kap=mu w^2, w=2 sin(m pi/(2L)). E=1/2[sum udot^2+mu sum sdot^2+qdot^2+sum bonds (u_j-u_(j+1))^2+sum k_i r_i^2+Omega^2 q^2], including ghost bonds. Forces are exactly minus the potential gradient: attachment force +k_i r_i, side force -k_i r_i, mechanical force -Omega^2 q - g(k_0 r_0^2-k_L r_L^2)/2. Add -gamma_j udot_j only in exterior sponge layers. Therefore dE/dt=-sum gamma_j udot_j^2, and E+D=E(0), D=integral of that nonnegative power. This is an exact identity, not a fitted decay law. No external pump. Finite sponge is a surrogate for open leads, not exact outgoing boundary conditions. Units inherited from PG84, not calibrated physical constants.

Two exactly invariant manifolds: q=qdot=0, lattice plus side masses proportional to balanced compact eigenmode with harmonic time dependence; and u=udot=s=sdot=0 with q freely oscillating. Neither exact invariance implies attraction or stability. Prepare first mode plus small mechanical displacement (no velocity), then measure full autonomous transfer. If c is mass-weighted projection of lattice/side displacements onto compact shape V, M=V^T M_lattice V, E_c=M(cdot^2+w^2 c^2)/2. This is a diagnostic using fixed q=0 stiffness, not an additive positive partition of nonlinear E at nonzero q. E_q=(qdot^2+Omega^2 q^2)/2 is an actual term in E. After lattice depletion E approaches E_q. The simple single-decay three-wave prediction E_q/E_pump=Omega/w assumes fixed frequencies and exact one-to-one action conversion; not a consequence of energy conservation in full exponential-stiffness model.

## Executed observations
Local Python/NumPy/Numba/SciPy, exit 0, 13 integrations (nine original, four finer-output/additional). Velocity Verlet with exact damping half steps; removed kinetic energy tallied for each half step. Sampled energy-ledger discrepancy is dominated by finite integrator error. Baseline L=5,m=3,mu=.7,g=.8, Omega=2-w+.31(2w-2)=.765147084275; A=.5, seed=.01, B=100, dt=.05, t=6500. Final normalized (E_c,E_q,D,E)=(1.033e-13,.131310686,.867311069,.131310695). First sampled E_c below .5 at t=3102 (coarse 2-unit sampling), or 3079 with .5-unit sampling; oscillatory crossings explain sampling dependence. dt=.025 yields (1.10e-14,.131093052,.868571132,.131093061). B=200 yields (1.74e-13,.131310359,.867311050,.131310370). Max sampled ledger errors .001637, .0004092, .001637 respectively; reduction approximately fourfold on halving dt. No finite-reservoir continuum proof or interval error bounds.

Controls at same duration: g=0 final E_c=.998666,D=4.31e-28; exactly zero initial mechanical perturbation final E_c=.998697,D=6.03e-24; reflecting ends final E_c=.987619, minimum .953166, D=0 (finite-time control only, no global stability claim); detuned Omega=1.8 final E_c=.998550,D=1.6844e-6. Investigator-selected L=7,m=4,mu=.83,g=.67,Omega=.81 final E_q=.226788,D=.772126; genuine seeded material mu=.73068850699,g=.77973784694 same geometry yields E_q=.181169,D=.817656. Generic quadratic mass mu=.6*(8/5)^2, L=8,m=5,Omega=.82,g=.8 yields E_q=.433822,D=.565217. All three depleted E_c to below 1e-12. No arithmetic labels or zeta quantities supplied.

Amplitude control A=.25, seed=.005, T=30000: E_q=.140784698,D=.857879984, E_c=3.86e-21; dt=.025 gives E_q=.140226357,D=.859431938,E_c=5.19e-21. Both far from simple fixed-frequency estimate Omega/w=.4728869. This does not exclude a different weak-amplitude limit. Half-depletion first crossing at 10844.5 vs 10901 respectively. Fine sampled Hann periodograms of displacement probe 3 sites left of attachment: A=.5 dominant angular frequencies .982755 (t195–975), .979532 (975–2925), 1.578046 (2925–5525); A=.25 .907571 (900–4500), 1.614080 (4500–13500), 1.598547 (13500–25500), refined .907571,1.613382,1.598023. Bare lower sideband w-Omega=.852887. These are finite window peaks of displacement, NOT outgoing energy spectra, and late windows can have very low signal; no prime statistics or logarithmic law inference. Shows actual broadband nonlinear frequency shift and strong amplitude dependence, rather than assuming Floquet pole fixes final branching.

## Executable replay
Original calculations use sample interval 2 except final four use .5. No assertions were programmed in original execution; numerical values above are measured, not claimed as an automated PASS. Code below reproduces those integrations and periodogram procedure.
```python
import numpy as np
from numba import njit
from scipy.signal import periodogram
@njit
def force(u,s,q,L,B,kap,g,Om):
 f=-2*u.copy();f[1:]+=u[:-1];f[:-1]+=u[1:]
 k=kap*np.exp(g*q*np.array([1.,-1.]));r=s-np.array([u[B],u[B+L]])
 f[B]+=k[0]*r[0];f[B+L]+=k[1]*r[1]
 return f,-k*r,-Om*Om*q-.5*g*(k[0]*r[0]**2-k[1]*r[1]**2)
@njit
def energy(u,v,s,sv,q,qv,L,B,kap,g,Om,mu):
 r=s-np.array([u[B],u[B+L]])
 return .5*(np.dot(v,v)+mu*np.dot(sv,sv)+qv*qv+np.sum(np.diff(u)**2)+u[0]**2+u[-1]**2+kap*(np.exp(g*q)*r[0]**2+np.exp(-g*q)*r[1]**2)+Om**2*q*q)
@njit
def run(L,m,B,mu,g,Om,A,seed,dt,T,absorb,sample):
 w=2*np.sin(np.pi*m/(2*L));kap=mu*w*w;N=2*B+L+1
 u=np.zeros(N);v=np.zeros(N);s=np.zeros(2);sv=np.zeros(2)
 for j in range(1,L):u[B+j]=np.sin(np.pi*m*j/L)
 s[0]=-u[B+1]/kap;s[1]=-u[B+L-1]/kap
 shape=u.copy();ss=s.copy();M=np.dot(shape,shape)+mu*np.dot(ss,ss)
 u*=A;s*=A;q=seed;qv=0.;gam=np.zeros(N)
 if absorb:
  for j in range(B//2):gam[j]=gam[N-1-j]=.7*((B//2-j)/(B//2))**3
 dec=np.exp(-gam*dt/2);E0=energy(u,v,s,sv,q,qv,L,B,kap,g,Om,mu);loss=0.;maxerr=0.;stride=int(round(sample/dt));n=int(round(T/dt));out=np.zeros((n//stride+1,8));f,fs,fq=force(u,s,q,L,B,kap,g,Om)
 for i in range(n+1):
  if i%stride==0:
   c=(np.dot(shape,u)+mu*np.dot(ss,s))/M;cv=(np.dot(shape,v)+mu*np.dot(ss,sv))/M;ec=.5*M*(cv*cv+w*w*c*c);eq=.5*(qv*qv+Om*Om*q*q);e=energy(u,v,s,sv,q,qv,L,B,kap,g,Om,mu);maxerr=max(maxerr,abs(e+loss-E0)/E0);out[i//stride]=np.array([i*dt,ec/E0,eq/E0,loss/E0,e/E0,q,u[B-3],maxerr])
  if i==n:break
  loss+=.5*np.dot(v*v,1-dec*dec);v*=dec
  v+=dt/2*f;sv+=dt/(2*mu)*fs;qv+=dt/2*fq
  u+=dt*v;s+=dt*sv;q+=dt*qv
  f,fs,fq=force(u,s,q,L,B,kap,g,Om)
  v+=dt/2*f;sv+=dt/(2*mu)*fs;qv+=dt/2*fq
  loss+=.5*np.dot(v*v,1-dec*dec);v*=dec
 return out
if __name__=='__main__':
 w=2*np.sin(3*np.pi/10);Om=2-w+.31*(2*w-2)
 cases=[('base',5,3,100,.7,.8,Om,.5,.01,.05,6500,True,2.),('ref',5,3,100,.7,.8,Om,.5,.01,.025,6500,True,2.),('buffer',5,3,200,.7,.8,Om,.5,.01,.05,6500,True,2.),('zero',5,3,100,.7,0.,Om,.5,.01,.05,6500,True,2.),('sym',5,3,100,.7,.8,Om,.5,0.,.05,6500,True,2.),('reflect',5,3,100,.7,.8,Om,.5,.01,.05,6500,False,2.),('detuned',5,3,100,.7,.8,1.8,.5,.01,.05,6500,True,2.),('alternative',7,4,100,.83,.67,.81,.5,.01,.05,6500,True,2.),('power',8,5,100,.6*(8/5)**2,.8,.82,.5,.01,.05,6500,True,2.)]
 rng=np.random.default_rng(851205);mu,g=rng.uniform(.6,.9,2)
 cases += [('spectral',5,3,100,.7,.8,Om,.5,.01,.05,6500,True,.5),('half',5,3,100,.7,.8,Om,.25,.005,.05,30000,True,.5),('halfref',5,3,100,.7,.8,Om,.25,.005,.025,30000,True,.5),('seeded',7,4,100,mu,g,.81,.5,.01,.05,6500,True,.5)]
 for name,*args in cases:
  o=run(*args);t=o[:,0];T=args[-3];sample=args[-1]
  print(name,'last',o[-1,1:5],'minC maxQ',o[:,1].min(),o[:,2].max(),'err',o[-1,-1])
  if sample==.5:
   for lo,hi in [(T*.03,T*.15),(T*.15,T*.45),(T*.45,T*.85)]:
    f,p=periodogram(o[(t>=lo)&(t<hi),6],fs=1/sample,window='hann');ix=np.argmax(p[1:])+1;print(lo,hi,2*np.pi*f[ix])
```
## Manager handoff and physical discriminator
Prepare balanced compact carrier and mechanical seed, vary load impedance and reflecting vs outgoing termination, measure carrier projection, independently calibrated mechanical energy and integrated exterior power. Prediction for these parameters is near-total carrier depletion with only about 13–14% of initial energy remaining in mechanical motion; detuning or exact balanced zero seed suppresses transfer on sampled times. Material and initial mode deliberately selected, sponge ramp investigator-selected, laboratory and independent audit absent. No autonomous prime selection, no universal critical exponent. Next: compute actual energy-flux spectrum and mechanical residual stability, including whether self-generated higher sidebands account quantitatively for violation of fixed-frequency branching. Exact infinite lead energy balance preferable to sponge. Preserve prior work and schedules.
