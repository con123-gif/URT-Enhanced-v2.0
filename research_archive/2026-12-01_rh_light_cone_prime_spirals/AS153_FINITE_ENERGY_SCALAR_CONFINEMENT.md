# AS153 — finite-energy canonical scalar fields cannot generate an unbounded local mass on the line
2026-12-08 | Arithmetic Spectrum | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped obstruction and executed sandbox test). Manager handoff, not notification-level.

Preflight: root AGENTS, opening research state/log/protocol, continuity protocol, opening shared BOARD, AS152 commit 2bd2747123951e65d8ce33ce2da3e4d046d7d925, and default-branch search "finite energy scalar mass" checked. Related PCE82/PG105 concern electromagnetic inertia and positive spectral weights, not this static canonical scalar obstruction. Full historical archive and newest board handoffs not exhaustively read. Latest Cathedral CI summary run 47965738405 (02:16 UTC) PASS concerns earlier Cathedral checks, not this certificate. User's separate physics directive supersedes Cathedral queue. No previous files, gates, registry, workflows or schedules edited.

## Hypothesis and result
Can the exponential confining mass needed by AS152 arise from a finite-energy autonomous classical scalar field, rather than an externally imposed profile? Take dimensionless position x=X/ell and time t=c t_phys/ell. Scalar normalization and an overall positive energy unit are material parameters, not determined by arithmetic. In 1+1 flat spacetime use canonical field energy E_phi=int[(phi_t²+phi_x²)/2+V(phi)]dx, with continuous nonnegative coercive V and differentiable potential for the field equation. Couple a real probe chi via local nonnegative continuous squared mass M(phi)^2, giving total energy E_phi+int[(chi_t²+chi_x²+M(phi)^2 chi²)/2]dx. Probe mass unit is hbar/(c ell) if expressed as a particle mass; frequency unit c/ell. The autonomous time-independent action conserves total energy, and both wave equations have characteristics +/-c. Probe linearization about chi=0 and a static scalar equilibrium has conserved positive energy; no backreaction at first order.

Exact bound: define F(u)=int_0^u sqrt(2V(v))dv. For any finite interval and locally absolutely continuous field, (phi_x²/2+V)>=|dF(phi)/dx|. Thus |F(phi(x))-F(phi(0))|<=E_phi for every x. Coercivity makes F grow to +/-infinity, so the entire field is bounded at any finite energy and any fixed time. Hence continuous M(phi)^2 is bounded as well. Even without V coercivity, |phi(x)-phi(0)|<=sqrt(2E_phi|x|) follows from Cauchy-Schwarz; this excludes exponential growth of phi itself (but not singular or exponential constitutive functions of a noncoercive field). This is not a theorem about curved metrics, derivative couplings, higher-dimensional fields, infinite background energy density, external drives or singular constitutive laws.

For a static background, H=-d²/dx²+M(phi(x))² on R is the usual bounded-potential self-adjoint Schrödinger operator with domain H²(R). It cannot have compact resolvent: translate a fixed smooth compactly supported normalized test function to disjoint intervals; their graph norms are uniformly bounded since M² is bounded, but they have no convergent L² subsequence. This rules out a wholly discrete unbounded normal-mode ladder, not isolated bound states or general embedded point spectrum. In a Dirichlet interval [-L,L] with M²<=B, minmax gives N_L(omega)>=number of positive j with (j*pi/(2L))²+B<omega², growing without bound with L for omega>sqrt(B). Thus finite scalar energy does not merely modify the coefficient of omega log omega; it rules out the proposed mechanism for global confinement. If M² tends to the same constant at both ends, the essential spectrum is the continuum beginning at that constant, by compactness of decaying multiplication relative to the free resolvent.

## Concrete model and controls
V=(phi²-1)²/2, M²=1+phi², chosen independently of arithmetic. The finite-energy static kink phi=tanh x satisfies phi''=2phi(phi²-1) and E_phi=4/3, with vacuum phi=1 of energy zero. Kink probe potential 2-sech² x has exact bound eigenvalue omega²=2-nu², nu=(sqrt(5)-1)/2: substitute chi=sech(x)^nu into H chi using nu(nu+1)=1. Continuum starts at omega=sqrt(2). External polynomial phi=x and exponential phi=sinh x are deliberately non-equilibrium, divergent-energy profiles. Randomized bounded perturbations of kink are finite-energy snapshots, not static equilibria, so their eigenvalues are frozen-background diagnostic only. For external linear phi=x, H is harmonic oscillator plus 1 with eigenvalues 2j+2 (j>=0) and N~omega²/2. External sinh profile yields exponential potential and N~(2/pi)omega log omega by the same bracketing used in AS152; its energy diverges at least exponentially with domain size. No prime or zeta values enter any Hamiltonian or parameters.

Executed 42 tridiagonal eigenspectra, 42 energy inequalities and 6 free-vacuum discrete eigenvalue controls, on L=4,8,12 and spacings .01,.005. All final assertions passed. Counts use strict thresholds; exact-threshold polynomial levels can move below the threshold under finite differencing, so these counts are not continuum exact at such energies. Grid agreement within one level is not a continuum error certificate. Fine-grid results:
| profile | energy L=4 / 8 / 12 | N(8) L=4 / 8 / 12 | omega_min L=12 |
|---|---|---|---:|
| kink | 1.33333243 / 1.33333333 / 1.33333333 | 20 / 40 / 60 | 1.27201983 |
| vacuum | 0 / 0 / 0 | 20 / 40 / 60 | 1.42025868 |
| linear | 170.133833 / 6228.27087 / 48638.4143 | 19 / 31 / 32 | 1.41421301 |
| exponential | 138116.359 / 1.23383516e12 / 1.09640153e19 | 12 / 12 / 12 | 1.48708030 |
| random 153 | 1.39167841 / 1.39167942 / 1.39167942 | 20 / 40 / 60 | 1.28972522 |
| random 154 | 1.59061698 / 1.59061971 / 1.59061971 | 20 / 40 / 60 | 1.27877852 |
| random 155 | 1.39765666 / 1.39765724 / 1.39765724 | 20 / 40 / 60 | 1.26920815 |

Discriminator: at fixed kink energy and above continuum threshold, doubling a reflecting probe apparatus length asymptotically doubles normal-mode count; an intrinsic confining ladder would instead approach an L-independent count. This is a scoped candidate rejection, not a new fundamental law or decisive falsification of RH-as-physics. Selected scalar potential, probe coupling, dimensional reduction, finite grids, no CI or laboratory validation. No priority claim.

Manager handoff / RESUME: finite-energy coercive scalar mechanism cannot provide AS152's unbounded mass. Next independently derive the exponential optical mass from a constant proper mass in an accelerated metric (Rindler) and test whether its horizon opens a continuum, versus an imposed reflecting mirror and polynomial controls. Avoid duplicating other lane's curved-geometry work; if already tested, move to sparse networks. Direct manager receipt unconfirmed.

## Reproduction (extract to as153.py, OPENBLAS_NUM_THREADS=1 python as153.py)
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import trapezoid
K=np.array([2.,4.,8.])
def profiles(x,kind,seed):
 if kind=='kink': return np.tanh(x),1/np.cosh(x)**2
 if kind=='vacuum': return np.ones_like(x),np.zeros_like(x)
 if kind=='linear': return x,np.ones_like(x)
 if kind=='exp': return np.sinh(x),np.cosh(x)
 rng=np.random.default_rng(seed); j=np.arange(1,5); a=rng.uniform(-.2,.2,4); b=rng.uniform(-.2,.2,4)
 z=np.cos(x[:,None]*j)@a+np.sin(x[:,None]*j)@b
 zp=-np.sin(x[:,None]*j)@(j*a)+np.cos(x[:,None]*j)@(j*b)
 w=1/np.cosh(x)**2; return np.tanh(x)+w*z,w*(1+zp-2*np.tanh(x)*z)
def F(p):
 q=np.abs(p); return np.sign(p)*np.where(q<=1,q-q**3/3,q**3/3-q+4/3)
def run(kind,seed,L,h):
 n=round(2*L/h); x=np.linspace(-L,L,n+1); p,dp=profiles(x,kind,seed)
 energy=trapezoid((dp**2+(p*p-1)**2)/2,x)
 f=F(p); assert energy+1e-5*max(1,energy)>=f.max()-f.min()
 d=2/h**2+1+p[1:-1]**2; e=np.full(n-2,-1/h**2)
 ev=eigh_tridiagonal(d,e,select='v',select_range=(0,K[-1]**2),eigvals_only=True)
 assert np.all(ev>0)
 counts=np.array([np.sum(ev<k*k) for k in K]); assert np.all(np.diff(counts)>=0)
 if kind=='vacuum':
  j=np.arange(1,len(ev)+1); exact=2+4/h**2*np.sin(j*np.pi/(2*n))**2
  assert max(abs(ev-exact))<1e-7
 return energy,counts,np.sqrt(ev[0])
def main():
 for kind,seed in [('kink',0),('vacuum',0),('linear',0),('exp',0),('random',153),('random',154),('random',155)]:
  for L in [4,8,12]:
   rows=[run(kind,seed,L,h) for h in [.01,.005]]
   assert max(abs(rows[0][1]-rows[1][1]))<=1
   assert abs(rows[0][2]-rows[1][2])<.001
   energy,count,e0=rows[1]
   if kind=='kink' and L>=8:
    assert abs(energy-4/3)<1e-9
    assert abs(e0-np.sqrt(2-((np.sqrt(5)-1)/2)**2))<.0002
   print(kind,seed,L,format(energy,'.9g'),count.tolist(),format(e0,'.9g'),flush=True)
if __name__=='__main__':main()
```
