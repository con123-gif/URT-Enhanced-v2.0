# C134 — local pinning and saddle absorption, 2026-12-07

Exact Certification lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped model and locally executed certificate. P1/G1 OPEN. M130 board (blob 174778472e289b41d20dbe7913deee937de863c4) repeats assignments M128 and M127, already completed in C132 (ae2ba8b4a1bc5103df227865020cc288a3111967) and C131 (f18388936c3ba850be48f09190ee1a79c6ad2072). No duplicate simulation of M130. Independently extend C132 with local physical symmetry breaking and actual absorbed power, not another clean-lattice window sweep. Board search found I93 local 1D bond-edge protection, distinct from this 2D on-site saddle; other historical archives not exhaustively recovered. AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, obligations 13e3d426 and root CI 0e40637b read (root CI unrelated). No protected files, Cathedral gates or schedules changed. Conventional lattice Green-function physics; no literature-priority claim.

## Physical hypothesis and exact discriminator

Can a logarithmic spectral peak survive a local physical perturbation of the same total strength independently of where it acts? Test the positive pinned square elastic lattice H=5I-A, A nearest-neighbor adjacency with four unit springs, mass one. Add one extra positive ground spring k>0 at site r. Observe collocated force/displacement at site 0. No prime/zeta frequencies or arithmetic weights enter. Dimensionless time tau=Omega t; physical stiffness of extra spring is m Omega² k. Viscous damping d>0 is uniform in normalized units. Drive q''+d q'+(H+k e_r e_r^T)q=e_0 cos(w tau) at w=sqrt(5), eta=d w. Complex displacement amplitude Q=(H+k e_r e_r^T-5I-i eta I)^(-1)e_0, convention exp(-i w tau). Average absorbed power is w Im(Q_0)/2 = d w² ||Q||²/2, with physical power unit m L0² Omega³ if displacement is normalized by L0 and force by m L0 Omega². Damping and the source are measurement operations, not intrinsic dissipation of the undriven lattice; conservative energy is positive when d and drive vanish.

Let G=(5+i eta-H)^(-1), g=G_00=-i B by sublattice spectral symmetry on an even periodic square array or infinite lattice. B=mean[eta/(eta²+4(cos kx+cos ky)²)]>0. The four equivalent nearest-neighbor entries h=G_01 are real by the same symmetry and satisfy i eta g+4h=1, so h=(1-eta B)/4. Resolvent rank-one identity G_k=G+k G e_r e_r^T G/(1-k G_rr). Consequently the dimensionless absorption factors Im Q_0 at identical drive, damping, total spring addition are exactly

* clean: B;
* spring at the drive/receiver: B/(1+k² B²);
* spring at a nearest neighbor: B+k² B h²/(1+k² B²).

The local response is bounded above by 1/(2k), with equality when B=1/k; the neighboring spring does not suppress the singularity and adds a nonnegative correction. The local defect does not change the bulk operator outside one site. This is a receiver-specific effect, not removal of the entire density of modes.

Infinite square lattice: integrate one momentum analytically or use B=2 K(16/(eta²+16))/(pi sqrt(eta²+16)), with K using the elliptic parameter convention. As eta decreases to zero, B~log(16/eta)/(2pi). Thus clean and neighboring response diverge logarithmically, while at the very same drive site a single extra spring of arbitrarily small fixed positive strength makes the absorption vanish as 2pi/[k² log(16/eta)]. The clean limit k->0 at fixed eta and the low-damping limit eta->0 at fixed k are nonuniform. A physically discriminating experiment varies damping independently at fixed positive k and swaps the spring from receiver to adjacent site without changing total added stiffness. In a finite even N array, C132's exact clean saddle atom has M=2(N-1)/N². For eta->0 at fixed N, B~M/eta, local absorption~eta/(k² M), neighbor absorption~M/eta. This provides a second, distinct finite-size crossover, and a direct null control for mistaking a disappearing receiver peak for an absent microscopic mode.

No exact arithmetic spectrum or RH-related threshold emerges. A small positive k can require extremely low damping to enter the asymptotic suppression regime; do not infer a universal practical crossover or loss of total states from local power.

## Executed receipt

Python NumPy/SciPy container /tmp/c134.py, OPENBLAS_NUM_THREADS=1, exit 0. Six continuum damping values, three calibrated strength profiles k=1, 2^(-1.5)=.3535533905932738, seed-134 uniform(.4,1.6)=1.5621669807796459; clean, receiver and neighboring spring controls. 135 independent complex sparse real-space steady-state solves (three sizes 12,24,48; five damping values; three strengths; three locations), with direct absorbed/dissipated power ledger. Six independent adaptive quadratures cross-check elliptic expression. All assertions passed, no reported integration warning. Max absolute continuum cross-method discrepancy 2.0232260311559003e-11; max normalized direct-solve discrepancy 1.560460614969007e-15; max normalized energy/power discrepancy 4.8265764155323504e-15. Fixed eta=.2 Fourier grids N=128,256,512 differ from continuum by 6.127809443201571e-7,1.2084777623044829e-12,1.1102230246251565e-16. Do not approximate eta->0 by a coarse grid.

At k=1, continuum (clean, local, neighbor):
eta=.2: (.6970852323,.4691245580,.7187999238)
eta=.05: (.9180271577,.4981767847,.9463704345)
eta=.01: (1.1742052132,.4936211549,1.2043362733)
eta=.001: (1.5406745770,.4566750317,1.5691288858)
eta=1e-5: (2.2736101975,.3685359717,2.2966426484)
eta=1e-7: (3.0065457964,.2994771068,3.0252631043).
At eta=1e-7, power strength local response 1.4115803754 near its maximum 1/(2k)=1.4142135624: not yet in asymptotic suppression regime. Random strength local response .1303835571. At N=48 and eta=1e-5, k=1: (4079.861311,.0002451063562,4079.8613118). Exact finite asymptotic relative tolerance 1e-5 for both clean and local at the lowest tested damping. Strength controls are scalar, not a random lattice or imposed broadband frequency distribution. No time-domain simulation, no laboratory result, no independent CI replay, exact model assumptions and finite precision. Power ledger follows the same linear system and is not independent experimental evidence. No fundamental discovery or decisive broad falsification; retain as scoped engineering discriminator, no notification.

## Reproduce (executed code)

~~~python
import numpy as np
from scipy.special import ellipk
from scipy.integrate import quad
from scipy.sparse import eye, coo_matrix
from scipy.sparse.linalg import spsolve
rng=np.random.default_rng(134)
ks=[1.,2**-1.5,float(rng.uniform(.4,1.6))]
etas=np.array([.2,.05,.01,.001,1e-5,1e-7])
# ellipkm1 avoids rounding parameter to 1 for very small eta
from scipy.special import ellipkm1
def B(eta):return 2/(np.pi*np.sqrt(eta**2+16))*ellipkm1(eta**2/(eta**2+16))
def pred(b,h,k):return np.array([b,b/(1+(k*b)**2),b+k*k*b*h*h/(1+(k*b)**2)])
maxquad=maxsolve=maxpower=maxgrid=0.;cases=0
for eta in etas:
 b=B(eta);h=(1-eta*b)/4
 # independent integrate over ky analytically, then quadrature in kx
 def fun(x):
  z=2*np.cos(x)+1j*eta
  return -(1/(np.sqrt(z-2)*np.sqrt(z+2))).imag/np.pi
 v,err=quad(fun,0,np.pi,epsabs=2e-9,epsrel=2e-9,limit=500,points=[np.sqrt(eta),np.pi-np.sqrt(eta)])
 maxquad=max(maxquad,abs(v-b));assert abs(v-b)<2e-7
 for k in ks:
  a=pred(b,h,k);assert a[1]<=1/(2*k)+1e-14 and a[2]>=b
  print('continuum',eta,k,*a,'local*clean',a[1]*b)
  if eta==etas[-1]:assert abs(a[2]/b-1)<.04
for n in (12,24,48):
 ids=np.arange(n*n).reshape(n,n);i=np.tile(ids.ravel(),4);j=np.concatenate([np.roll(ids,s,axis=ax).ravel() for ax in (0,1) for s in (-1,1)])
 H=5*eye(n*n,format='csc')-coo_matrix((np.ones(len(i)),(i,j)),shape=(n*n,n*n)).tocsc()
 x=2*np.pi*np.arange(n)/n;D=2*(np.cos(x[:,None])+np.cos(x[None,:]));omega=np.sqrt(5);F=np.zeros(n*n);F[0]=1
 for eta in (.2,.05,.01,.001,1e-5):
  b=np.mean(eta/(eta**2+D**2));h=(1-eta*b)/4
  # even finite grid has exact saddle atom with weight 2(n-1)/n**2
  M=2*(n-1)/n**2
  if eta==1e-5:assert abs(eta*b/M-1)<1e-5
  for k in ks:
   target=pred(b,h,k)
   for idx,site in enumerate((None,0,1)):
    A=H-(5+1j*eta)*eye(n*n,format='csc')
    if site is not None:A=A+coo_matrix(([k],([site],[site])),shape=A.shape).tocsc()
    q=spsolve(A,F);val=q[0].imag
    e=abs(val-target[idx])/max(1,abs(target[idx]));maxsolve=max(maxsolve,e);assert e<2e-9
    power_in=omega*val/2;power_loss=omega*eta*np.vdot(q,q).real/2
    e=abs(power_in-power_loss)/max(1,abs(power_in));maxpower=max(maxpower,e);assert e<2e-9;cases+=1
   if eta==1e-5:assert abs(target[1]/eta-(1/(k*k*M)))/(1/(k*k*M))<1e-5
  print('finite',n,eta,b,'local k=1',pred(b,h,1)[1],'neighbor k=1',pred(b,h,1)[2])
# thermodynamic convergence at fixed damping (do not use low eta on coarse grid)
for n in (128,256,512):
 x=2*np.pi*np.arange(n)/n;D=2*(np.cos(x[:,None])+np.cos(x[None,:]));eta=.2;b=np.mean(eta/(eta**2+D**2));e=abs(b-B(eta));maxgrid=max(maxgrid,e);print('grid',n,e)
 if n>=256:assert e<1e-8
print('SUMMARY',cases,ks,maxquad,maxsolve,maxpower,maxgrid)
~~~

RESUME HERE / Manager: mark M127 and M128 certification fulfilled by C131/C132; C134 extends latter with local symmetry breaking and independent sparse absorption solve. Do not repeat clean spectral sweeps. Seek autonomous geometry with independent observables, not fitted arithmetic lines. This result does not alter fundamental claim status.
