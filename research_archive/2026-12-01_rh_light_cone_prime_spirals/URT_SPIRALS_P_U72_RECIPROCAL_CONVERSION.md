# P-U72 — coherent conversion counterflow and common-index rotation obstruction
2026-12-05. P1/G1 OPEN. Model-level analytic result, no physical identification. Prior U71 b051380 radial continuity; U69/U70 finite-band instability and onset. BOARD M79 (3a0f0f14) assigns screened reciprocal nonlocal index with independent length. Root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 145e1658 retrieved (only opening excerpts of Cathedral records inspected; CI unrelated to this experiment). Auxiliary specialist/history not exhaustively searched; no novelty claim. Separate RH lane, no other files or schedules changed.

Hypothesis: reciprocal conversion of two waves with opposing radial currents may sustain an autonomous spiral without external sources, even though isolated scalar stationary vortex cannot. Model in hbar=M=1 units:
i dPsi/dt = [(-Delta/2 + V + g K*n) I + Omega sigma_x] Psi,
n=Psi^dagger Psi, K=(1-ell² Delta)^(-1) real self-adjoint screened response, g positive, both components same mass, trapping potential and common index; local control ell=0. The conserved norm is integral n and energy is integral [|grad Psi|²/2+V n+g n(K*n)/2+Omega Psi^dagger sigma_x Psi]. Angular momentum conserved in circular geometry, m=1 imposed in both components (not spontaneously created). In dimensionful terms Omega is a frequency, coupling energy hbar Omega, ell a length, kinetic coefficient hbar²/(2M). Instantaneous screened response not finite-speed causal model.

EXACT prediction: U(t)=exp(-i Omega sigma_x t), Psi=U(t) Phi, where Phi solves the same nonlinear equation with Omega=0. U is independent of position; n and total current invariant pointwise. Hence constant reciprocal coherent conversion cannot independently generate any new TOTAL-density or total-current pattern in this symmetric common-index model, even for nonlinear nonlocal interactions, arbitrary initial data and geometry with spin-independent boundaries. Individual currents/populations need not be invariant. This is a standard unitary change of frame, not discovery of a new law. Spatially varying differential potential, spin-dependent mass or interaction, or noncommuting spatial coupling can break it; test one such positive control.

Individual continuity: rho_1,t+div j_1=2 Omega Im(psi_1* psi_2)=S; rho_2,t+div j_2=-S. For stationary axisymmetric profiles with regular origin, r rho_1 f_1'= integral_0^r s S(s) ds, with opposite flux for component 2. If both regular same nonzero winding |m|, rho_i ~ c_i r^(2|m|), c_i>0, then |f_i'| <= (2|Omega|/(2|m|+2)) sqrt(c_other/c_i) r (1+o(1)); hence no nonzero log-phase gradient extending to the common regular core even though opposite fluxes can balance in an annulus. Does not exclude annular, asymmetric, transient, externally driven, or different-mass systems. Near-core bound is conditional on stationary regular comparable densities, not general. For equal constant densities in annulus and f_i=+-a log(r/r0) plus constant phases, individual radial flux is constant; stationary S must vanish pointwise, inconsistent with nonzero a and nonzero constant Omega. Variable densities can support nonconstant flux. Physical discriminator: measure both local populations/currents, integrated conversion source and total density as uniform mixing frequency changes at identical preparation. Same total pattern predicted in symmetric medium; differential potential control should break it.

## Executed experiments
Local Python/NumPy/SciPy sandbox. Reflecting disk R=12 radial finite-volume, fixed winding m=1, harmonic trap frequency .22, g=6; total radial norm 1 (angular 2pi absorbed in normalization). Random low-order cosine radial phases (opposite at preparation; no log, prime or golden phase inserted), three seeds. Scan independent ell=0,1.2,2.4 and Omega=0,.2,.5; 15 baseline plus 2 refinement trajectories. Sample t=4..18 every .1 (141 observations each); log fits restricted to fixed annulus 1<=r<=4 where both densities>.002. Golden target quarter-turn ratio phi: |a|=pi/(2 log phi)=3.26425. Candidate requires both slopes within 10%, opposite signs, both log fit MSE<.05 and integrated stationarity defect<.1. Chosen diagnostic thresholds, not fitted. Defect = L2(source_integral minus individual outward flux) / [L2(individual outward flux)+sqrt(2)L2(source_integral)]. Discrete radial flux identity compared against direct Hamiltonian derivative, not a finite-difference estimate in time.

All 2397 sampled observations: zero golden hits; max |a|=1.03058. For Omega=.2, ell=1.2 median defect by seed .35189,.47869,.91682; ell=2.4 .22803,.39360,.89329; local ell=0 .57805,.60457,.87589. Minimum sampled defect across all runs .11663. No stationary counterflow found under these preparations. Baseline seed17 slope max .69088755; half dt .69088825; doubled n .69144650. Median defect .35188957,.35189021,.35134463. Max energy relative discrepancy 9.333e-7, max norm discrepancy 1.695e-12, max discrete continuity residual 7.723e-16. Baseline energy error 1.23978e-7 -> 3.09944e-8 with half dt. No stochastic or geometric inference from correlated snapshots. Control energies not matched; the identical-preparation exact symmetry comparison below is the relevant control for total density.

Additional 14 trajectories (7 paired comparisons, same initial data Omega=0 vs .2, three random phase seeds, plus one refinement): common-index exact prediction vs differential potential +/-d(r/4)^2. Density difference measured by radial weighted L1, total norm=1, rotation residual in weighted L2, maximum over t<=18. Results columns seed,d,dt,density difference,rotation residual,energy error,norm error:
~~~text
17 0 .025 3.44459e-14 1.08903e-13 6.25561e-7 5.81757e-14
17 .1 .025 .3316634568 1.3503599944 1.01479e-6 4.35207e-14
23 0 .025 3.21897e-14 7.89212e-14 7.85824e-7 3.73035e-14
23 .1 .025 .3507477854 1.3376957587 1.17081e-6 2.95319e-14
31 0 .025 3.57213e-14 1.01246e-13 5.47323e-7 5.86198e-14
31 .1 .025 .3723550434 1.1748655447 1.00141e-6 5.32907e-14
17 .1 .0125 .3316641619 1.3503611404 2.53705e-7 1.10800e-13
~~~
All programmed assertions passed; rotation invariance is exact for the stated symmetric model, not a generic empirical result. Symmetry-broken control is a detectable effect, not evidence of golden or arithmetic modes. No direct interacting RH/golden spiral or golden tunnel geometry tested. No independent audit/CI replay of these scripts, no laboratory evidence. Investigator selected parameters, imposed axial symmetry and winding, reflecting finite disk, finite duration, only three phase seeds, no claim about large amplitude or full 2D spontaneous chirality. Symmetry theorem independent of these numerical choices.

## Replay 1 (save as urt_u72.py)
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.special import jv
R=12.; m=1; phi=(1+np.sqrt(5))/2; target=np.pi/(2*np.log(phi))
def matrices(n):
 d=R/n;r=(np.arange(n)+.5)*d; w=r*d; face=np.arange(1,n)*d
 off=-face/(d*np.sqrt(w[1:]*w[:-1])); diag=np.zeros(n)
 diag[:-1]+=face/(d*w[:-1]);diag[1:]+=face/(d*w[1:]); A=np.diag(diag)+np.diag(off,1)+np.diag(off,-1)
 H=A/2+np.diag(m*m/(2*r*r)+.5*(.22*r)**2)
 return r,w,face,H,A
def run(n,dt,ell,om,seed):
 r,w,face,H,A=matrices(n); d=R/n; sw=np.sqrt(w); e,Q=eigh(H); U=(Q*np.exp(-1j*dt*e))@Q.T; a,P=eigh(A); K=(P*(1/(1+ell*ell*a)))@P.T
 rng=np.random.default_rng(seed); coeff=rng.normal(size=4); f=sum(c*np.cos((i+1)*np.pi*r/R) for i,c in enumerate(coeff)); f=.55*f/np.max(abs(f))
 amp=r*np.exp(-r*r/12); amp=amp/np.sqrt(np.dot(w,amp**2)*2); p=sw[:,None]*np.stack([amp*np.exp(1j*f),amp*np.exp(-1j*f+1j*.7)],axis=1)
 def rho(p):return abs(p)**2/w[:,None]
 def pot(p):return 6*(K@(sw*rho(p).sum(axis=1)))/sw
 def E(p):return np.real(np.vdot(p,H@p))+2*om*np.real(np.vdot(p[:,0],p[:,1]))+.5*np.dot(w,rho(p).sum(axis=1)*pot(p))
 def measure(p):
  z=p/sw[:,None]; rr=rho(p); F=face[:,None]/d*np.imag(z[:-1].conj()*z[1:]); S=2*om*w*np.imag(z[:,0].conj()*z[:,1]); cum=np.cumsum(S)[:-1]
  md=np.stack([cum,-cum],1)-F
  ix=(r>=1)&(r<=4)&(rr.min(axis=1)>.002); x=np.log(r[ix])
  if len(x)<8:return None
  phase=np.unwrap(np.angle(z),axis=0)[ix]; X=np.stack([x,np.ones_like(x)],1); fit=np.linalg.lstsq(X,phase,rcond=None)[0]; residual=np.mean((phase-X@fit)**2,axis=0)
  denom=np.linalg.norm(F)+np.linalg.norm(cum)*np.sqrt(2)+1e-15; defect=np.linalg.norm(md)/denom
  return [*fit[0],*residual,defect,np.linalg.norm(F.sum(axis=1)),np.linalg.norm(F)]
 e0=E(p); N0=np.linalg.norm(p)**2; mxE=mxN=mxbal=0; rows=[]; c=np.cos(om*dt); s=-1j*np.sin(om*dt)
 for i in range(1,round(18/dt)+1):
  p*=np.exp(-.5j*dt*pot(p))[:,None]; p=U@p; p=c*p+s*p[:,::-1];p*=np.exp(-.5j*dt*pot(p))[:,None]
  if i%round(.1/dt)==0:
   mxE=max(mxE,abs(E(p)-e0)/abs(e0));mxN=max(mxN,abs(np.linalg.norm(p)**2-N0))
   z=p/sw[:,None]; F=face[:,None]/d*np.imag(z[:-1].conj()*z[1:]); S=2*om*w*np.imag(z[:,0].conj()*z[:,1]); D=2*np.imag(p.conj()*(H@p+om*p[:,::-1])); div=np.diff(np.pad(F,((1,1),(0,0))),axis=0); src=np.stack([S,-S],1);mxbal=max(mxbal,np.max(abs(D+div-src)))
   if i*dt>=4:
    v=measure(p)
    if v is not None:rows.append(v)
 arr=np.array(rows); assert mxE<.001 and mxN<1e-9 and mxbal<1e-11,(mxE,mxN,mxbal)
 hit=(np.abs(np.abs(arr[:,:2])/target-1)<.1).all(1)&(arr[:,2:4]<.05).all(1)&(arr[:,0]*arr[:,1]<0)&(arr[:,4]<.1)
 return dict(n=n,dt=dt,ell=ell,om=om,seed=seed,obs=len(arr),hit=int(hit.sum()),max_slope=float(np.max(abs(arr[:,:2]))),med_defect=float(np.median(arr[:,4])),min_defect=float(arr[:,4].min()),median_total_to_ind=float(np.median(arr[:,5]/np.maximum(arr[:,6],1e-15))),E=mxE,N=mxN,balance=mxbal)
if __name__=='__main__':
 for ell,om in [(1.2,0),(1.2,.2),(1.2,.5),(0,.2),(2.4,.2)]:
  for seed in [17,23,31]:print(run(96,.0125,ell,om,seed),flush=True)
 for n,dt in [(96,.00625),(192,.0125)]:print(run(n,dt,1.2,.2,17),flush=True)
~~~
## Replay 2 (save as urt_u72_symmetry.py; OPENBLAS_NUM_THREADS=1 for both)
~~~python
import numpy as np
from scipy.linalg import eigh
from urt_u72 import matrices,R
def run(seed,det,dt=.025,n=96):
 r,w,face,H,A=matrices(n);sw=np.sqrt(w);e,Q=eigh(H);U=(Q*np.exp(-1j*dt*e))@Q.T;a,P=eigh(A);K=(P*(1/(1+1.2**2*a)))@P.T
 rng=np.random.default_rng(seed); f=sum(c*np.cos((i+1)*np.pi*r/R) for i,c in enumerate(rng.normal(size=4))); f=.55*f/np.max(abs(f)); amp=r*np.exp(-r*r/12);amp/=np.sqrt(2*np.dot(w,amp**2));p0=sw[:,None]*np.stack([amp*np.exp(1j*f),amp*np.exp(-1j*f+.7j)],1)
 def pot(p):return 6*(K@(np.sum(abs(p)**2,axis=1)/sw))/sw
 def energy(p,om):return np.real(np.vdot(p,H@p))+2*om*np.real(np.vdot(p[:,0],p[:,1]))+np.dot(det*(r/4)**2,abs(p[:,0])**2-abs(p[:,1])**2)+.5*np.dot(np.sum(abs(p)**2,axis=1),pot(p))
 p=p0.copy();q=p0.copy(); om=.2; z=det*(r/4)**2; mxe=mxn=mxd=mxr=0.; E0=[energy(p,0),energy(q,om)]
 def step(v,o):
  b=np.sqrt(z*z+o*o);c=np.cos(b*dt/2);s=-1j*dt/2*np.sinc(b*dt/(2*np.pi))
  def local(x):return np.exp(-.5j*dt*pot(x))[:,None]*(c[:,None]*x+s[:,None]*(z[:,None]*x*np.array([1,-1])+o*x[:,::-1]))
  return local(U@local(v))
 for i in range(1,round(18/dt)+1):
  p=step(p,0);q=step(q,om);t=i*dt
  if i%round(.1/dt)==0:
   mxd=max(mxd,np.sum(abs(np.sum(abs(p)**2-abs(q)**2,axis=1))));mxr=max(mxr,np.linalg.norm(q-(np.cos(om*t)*p-1j*np.sin(om*t)*p[:,::-1])))
   for v,o,e0 in [(p,0,E0[0]),(q,om,E0[1])]:mxe=max(mxe,abs(energy(v,o)-e0)/abs(e0));mxn=max(mxn,abs(np.linalg.norm(v)**2-1))
 assert mxe<.001 and mxn<1e-9
 if det==0:assert mxd<1e-9 and mxr<1e-9
 return seed,det,dt,mxd,mxr,mxe,mxn
if __name__=='__main__':
 for seed in [17,23,31]:
  for det in [0,.1]:print(run(seed,det))
 print(run(17,.1,.0125))
~~~

Manager handoff: audit rotation identity and individual continuity sign, near-core hypotheses. Retire uniform mixing as independent total-density selector in exactly common-index model. RESUME: use genuinely reciprocal spin-density-dependent screened response (energy term proportional to difference density K difference density) with independent response length and conservation checks, measure whether spin phase winding survives against local and common-index controls, not another sweep of uniform Rabi mixing. No substantial fundamental discovery or decisive broad falsification, no notification.
