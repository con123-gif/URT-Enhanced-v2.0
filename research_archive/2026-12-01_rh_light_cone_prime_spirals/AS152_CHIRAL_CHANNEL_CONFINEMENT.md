# AS152 — a genuinely chiral channel cannot supply the logarithmic confined spectrum
2026-12-08 | Arithmetic Spectrum | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped exact result and sandbox numerical certificate). Manager handoff. Not a fundamental discovery or broad falsification.

Preflight: root AGENTS, opening research state/log/protocol, continuity protocol and shared BOARD read; AS151 cb7fb0b8cd4859bd9ae386d45004c9ef689a8d0f read. Latest CI summary 47958144835 PASS at 01:18 UTC concerns earlier Cathedral checks, not this certificate. Dedicated physics directive overrides Cathedral queue; no Cathedral gates, registry, board or schedules changed. Full historical archive duplicate audit incomplete.

## Hypothesis and exact obstruction
A physically enforced unidirectional mode, such as an ideal single chiral edge branch, could remove the transverse channel multiplicity that defeated AS151. Does static geometric or scalar-potential disorder within this sector produce logarithmic counting and nontrivial spacing? Consider the autonomous effective Hamiltonian H=-i*hbar*(v(x)*d/dx+v'(x)/2)+V(x) with smooth strictly positive bounded speed v and real scalar V. No arithmetic or zeta data. The time evolution conserves norm and energy; the probability continuity equation is d_t rho + d_x(v rho)=0. Signal characteristics follow dx/dt=v(x). The speed and potential profiles are selected for the test, not derived from a microscopic edge theory.

On a periodic ring of circumference L, define optical coordinate y=int_0^x dx'/v(x'), total travel time tau, and rescale wavefunction chi=sqrt(v)*psi. This is a unitary map from L²(dx) to L²(dy). H becomes -i*hbar*d/dy+V(x(y)). A periodic phase multiplication exp[-i/hbar int_0^y (V(x(y'))-Vbar)dy'] removes the fluctuating potential, with Vbar=tau^-1 int_0^tau V dy. The exact energies are E_n=2*pi*hbar*n/tau+Vbar for every integer n. Thus positive-energy count is linear with slope tau/(2*pi*hbar), nearest-neighbour spacings are exactly constant and no static scalar disorder can generate spectral correlations or reflection in this isolated chiral channel. On a complete line with infinite optical length in both directions the same local unitary phase removes the entire scalar potential; the generator is the free translation operator with continuous spectrum, not discrete confinement. This is a single-particle effective branch statement, not a claim about all topological matter, and the infinite linear branch is not a bounded-below many-body Hamiltonian.

Counterpropagating control: take H_D=-i*sigma2*d/dx+sigma1*m(x) in units hbar=c=ell=1, so physical energy unit is hbar*c/ell. This first-order relativistic wave has characteristics +/-c and conserved norm and energy for a static real mass. H_D²=-d²/dx²+m²-sigma3*m', i.e. the two supersymmetric partner scalar potentials m² +/- m'. For smooth positive m growing at both ends there is no normalizable zero solution (the formal exp(+/-int m) diverges at one end), and anticommutation with sigma3 yields +/- energies; the partners have the same strictly positive spectrum by intertwining. Each partner eigenvalue contributes one positive Dirac energy. The m term mixes the two velocity eigenchannels, since [sigma1,sigma2] is nonzero. For m=cosh(x) or bounded smooth multiplicative perturbations with bounded log derivatives, each partner has asymptotic potential comparable to exp(2|x|). Dirichlet/Neumann bracketing on allowed length 2 log E+O(1), and a lower bound using length 2(1-epsilon)log E where the potential/E² vanishes uniformly, give N_+(E)~(2/pi) E log E; let epsilon tend to zero. For m=1+x², the potentials grow as x^4 and bracketing/rescaling gives order E^(3/2). Log counting is recovered only in this test by abandoning isolated chirality and imposing a growing mass; no claim of unique or self-generated mass profile. It is not an independent derivation of zeta frequencies or their threshold.

Physical discriminator: vary static scalar gates or speed disorder in an ideal chiral ring while independently measuring circulation time. All level spacings must rescale by the inverse travel time and remain uniform; scalar gates alter only their common offset. Nonuniform spacings or elastic backscatter would falsify the isolated linear chiral model (or its static assumptions). Counterpropagating mixing can produce confinement but cannot be explained by this single-channel constraint.

## Executed test
Container Python with NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 10 dense Hermitian Fourier spectra of five independent smooth random velocity/potential profiles at cutoffs +/-192 and +/-384; 250 nearest-target checks for n=-12..12, max error 9.94760e-14 in dimensionless energy, travel times 6.40685..6.65930. These are target presence checks, not an exhaustive absence-of-spurious-levels test; exact spectrum follows from the unitary map. An initial cutoff +/-48 failed the unchanged 1e-6 tolerance (seed 153 error .00138374); increased both cutoffs without loosening tolerance. No prime inputs. Dirac: 20 scalar partner spectra, five profiles at 12000/24000 interior sites on [-12,12], 40 paired count comparisons, both grids identical counts; max paired energy discrepancy 3.84900e-7 (not a continuum error certificate). Counts below E=10,20,40,80:
| profile | counts | N(80)/(80 log 80) | last doubling exponent |
|---|---|---:|---:|
| cosh | 17,43,104,243 | .693172 | 1.224373 |
| power | 16,48,138,395 | 1.126762 | 1.517184 |
| random 152 | 17,43,104,241 | .687467 | 1.212450 |
| random 153 | 17,44,105,241 | .687467 | 1.198644 |
| random 154 | 17,43,104,244 | .696025 | 1.230298 |
Asymptotic exponential coefficient 2/pi=.636620; finite energy differences expected, no fit. All final assertions passed. Power turning point at E=80 near sqrt(79)<12; finite-domain and grid errors not interval certified. No experimental or independent CI validation. Neither spectral correlations nor a physical mechanism for generating mass were demonstrated. No priority claim; elementary transport theorem applied to the candidate.

Manager handoff: single linear chiral projection cannot yield both confinement and logarithmic counting; two directions with static exponentially increasing mass recover only the generic leading count. RESUME: test whether independently generated dynamical scalar mass from a finite-energy field equilibrium can grow over an increasing optical region without externally prescribed unbounded sources or suppressing causal waves; include bounded vacuum and polynomial controls. If no such equilibrium, move to sparse network dynamics. Direct receipt unconfirmed. Not notification-level.

## Reproduction (extract to as152.py)
```python
import numpy as np
from scipy.linalg import eigvalsh,eigh_tridiagonal
from scipy.integrate import trapezoid
K=np.array([10.,20.,40.,80.]); L=12.
def ring(seed,N):
 rng=np.random.default_rng(seed); x=np.arange(4096)*2*np.pi/4096
 a=rng.uniform(-.13,.13,5); b=rng.uniform(-.13,.13,5); u=rng.uniform(-2,2,5); w=rng.uniform(-2,2,5)
 j=np.arange(1,6); v=1+np.cos(x[:,None]*j)@a+np.sin(x[:,None]*j)@b
 V=.37+np.cos(x[:,None]*j)@u+np.sin(x[:,None]*j)@w
 assert v.min()>0
 tau=2*np.pi*np.mean(1/v); theta=2*np.pi*np.mean(V/v)
 n=np.arange(-N,N+1); delta=n[:,None]-n[None,:]; vf=np.fft.fft(v)/len(x); Vf=np.fft.fft(V)/len(x)
 H=(n[:,None]+n[None,:])/2*vf[delta%len(x)]+Vf[delta%len(x)]
 e=eigvalsh(H); target=(2*np.pi*np.arange(-12,13)+theta)/tau
 err=np.max(np.min(abs(e[:,None]-target),axis=0)); return tau,theta,err

def mass(x,kind,seed):
 if kind=='power': return 1+x*x,2*x
 m=np.cosh(x); d=np.sinh(x)
 if kind=='exp': return m,d
 rng=np.random.default_rng(seed); j=np.arange(1,5); a=rng.uniform(-.06,.06,4); b=rng.uniform(-.06,.06,4)
 f=np.cos(x[:,None]*j)@a+np.sin(x[:,None]*j)@b
 fp=-np.sin(x[:,None]*j)@(j*a)+np.cos(x[:,None]*j)@(j*b)
 return m*np.exp(f),np.exp(f)*(d+m*fp)
def dirac(kind,seed,N):
 h=2*L/(N+1); x=-L+h*np.arange(1,N+1); m,mp=mass(x,kind,seed)
 counts=[]; spectra=[]
 for sign in [-1,1]:
  ev=eigh_tridiagonal(2/h**2+m*m+sign*mp,np.full(N-1,-1/h**2),select='v',select_range=(0,K[-1]**2),eigvals_only=True)
  e=np.sqrt(ev); spectra.append(e); counts.append([int(np.sum(e<k)) for k in K])
 assert np.array_equal(*counts),(kind,seed,N,counts)
 assert len(spectra[0])==len(spectra[1]); err=np.max(abs(spectra[0]-spectra[1])); assert err<.02
 return np.array(counts[0]),err

def main():
 for seed in [152,153,154,155,156]:
  for N in [192,384]:
   tau,theta,err=ring(seed,N); print('ring',seed,N,tau,theta,err); assert err<1e-6
 for kind,seed in [('exp',0),('power',0),('random',152),('random',153),('random',154)]:
  old=None
  for N in [12000,24000]:
   count,err=dirac(kind,seed,N); print('dirac',kind,seed,N,count.tolist(),'coefficient',count/(K*np.log(K)),'exponent',np.log2(count[-1]/count[-2]),'partner error',err,flush=True)
   if old is not None: assert np.max(abs(old-count))<=1
   old=count
if __name__=='__main__':main()
```
