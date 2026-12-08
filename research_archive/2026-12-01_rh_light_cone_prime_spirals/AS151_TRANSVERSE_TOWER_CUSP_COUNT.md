# AS151 — transverse mode tower overwhelms the logarithmic sector of a causal cusp
2026-12-08 | Arithmetic Spectrum | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped model theorem and executed numerical certificate). Manager handoff; not a new fundamental law.

Preflight: root AGENTS, opening RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL and shared BOARD read. CI summary run 47949379041 00:20:56 UTC PASS is unrelated to this new certificate. AS150 d01d52f78dfb2d11efa4620e3cff37f30d8cd01a reread. Prior P-U85 71964b7e6119b2ebbfb4a6b5e0d483b1cbe546c3 already established expanding-horn volume count and nonuniversal threshold; PS123 d91077d177e2b86953f5c6073b2d79a36a10d23a already treated capped cusp axisymmetric scattering; PCT148 8ee20b48de8d35beb12db7186d996c6005e58c62 treats hierarchical loaded strings. Here the new incremental test is high-frequency *full confined transverse tower* of a contracting finite-area cusp, not expanding volume, scalar confinement or axisymmetric scattering. Full historical archive duplicate audit incomplete. Dedicated RH physics directive takes priority; no Cathedral gates, queue, registry, board or schedules edited.

## Physical hypothesis and exact prediction
Can the growing number of accessible transverse channels in an independently specified causal wave geometry supply the missing correlations while retaining logarithmic frequency counting? Consider the intrinsic surface metric ell²(dx²+a(x)² dtheta²), x>=0, periodic theta of period 2pi, Dirichlet boundary x=0. Wave equation u_tt=c² Delta_g u conserves E=1/2 integral (|u_t|²+c²|grad_g u|²) dvol, finite characteristic speed c, no arithmetic input. Dimensionless k=omega ell/c. In angular sector m, conjugation by sqrt(a) yields H_m=-d²/dx²+Q+m²/a², Q=f''/2+f'^2/4, f=log(a). Take a=e^-x, power null a=(1+x)^-2, and three random bounded smooth multiplicative perturbations of the exponential (formula in script). Geometry is chosen, not dynamical. Q is bounded and a decays with summable suprema on unit intervals. Each m!=0 is confined, m=0 is not counted (continuous spectrum on complete half-line). +/-m are exactly degenerate by angular symmetry.

For a=e^-x, fixed m!=0, the one-dimensional phase volume integral of sqrt(k²-1/4-m² exp(2x)) over its allowed interval divided by pi gives N_m(k)~k log(k)/pi; this leading estimate can also be obtained by Dirichlet/Neumann interval bracketing: upper bound using potential nonnegativity on the allowed length log(k/|m|)+O(1), lower bound on length (1-epsilon)log k where V/k² tends uniformly to zero, then epsilon->0. Bounded multiplicative perturbations have the same leading term by sandwiching exponential potentials with constant shifts and bounded Q. For fixed m and power null the same argument with a rescaled coordinate and Riemann bracketing yields order k^(3/2), not k log k.

For the full confined tower N_conf(k)=2 sum_{m>=1} N_m(k), the leading law is instead N_conf(k)~(k²/2) integral_0^infty a(x) dx, the ordinary area coefficient A/(4pi ell²). Proof: split at fixed R and use Dirichlet/Neumann bracketing. On [0,R], partition into finitely many intervals, sandwich Q by bounded constants and a by min/max, and count rectangular lattice points (radial nonnegative integer times pi/length, transverse signed nonzero integer divided by a). The leading area of the two half-ellipses is length*a*k²/2 per interval; removal of m=0 and boundary differences cost O_R(k) for a fixed partition. Refine partition to get the compact coefficient. For the tail, Neumann-bracket unit intervals; with Q>=-C each interval has no m above floor(sup a * sqrt(k²+C)) and at most 1+sqrt(k²+C)/pi radial levels per m. Thus N_tail/k² is bounded uniformly for k>=1 by a constant times sum_{j>=0} sup_{[R+j,R+j+1]} a, which tends to zero as R->infty. Lower bound is compact Dirichlet count, upper adds tail. This proof covers all profiles here. Full spectrum also has the unconfined m=0 scattering channel, so the confined tower is not the full spectral measure. Exact +/-m pairs imply at least half of successive spacings (up to endpoint effects) are zero in the confined tower with multiplicity; angular symmetry breaking not tested.

Physical prediction: an angular-selective drive/detector can see logarithmic mode counting in an exponential cusp, but a mode-complete confined spectral measurement gives quadratic scaling, and the coefficient varies with physical area. Neither the logarithmic count nor half-threshold fixes a unique arithmetic dynamics. No zeta data used, no RH claim. Standard wave geometry result applied to the candidate mechanism, no priority claim.

## Executed certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 40 full transverse-tower counts plus 40 m=1 counts at k=20,40,80,160 for five profiles at two resolutions (8000,16000 interior radial sites, L=16); 20 independent eigensolver sector cross-checks; monotonic sector counts and empty terminal channel checks. All assertions passed. L chosen beyond relevant turning points, including power m=1 (~11.65 at k=160); finite-domain and discretization errors not interval certified. Fine grid counts (k ascending):
| profile | area coefficient | m=1 counts | full confined counts | N(160)/160² | last doubling exponent |
|---|---:|---|---|---:|---:|
| exp | .500000 | 17,43,104,243 | 164,710,3012,12402 | .484453 | 2.041779 |
| power | .500000 | 18,57,173,512 | 126,586,2606,11132 | .434844 | 2.094804 |
| random 151 | .497674 | 17,44,106,243 | 162,710,2998,12348 | .482344 | 2.042205 |
| random 152 | .532041 | 18,44,104,240 | 174,764,3218,13222 | .516484 | 2.038704 |
| random 153 | .520432 | 17,42,107,257 | 170,738,3138,12898 | .503828 | 2.039230 |
Max relative count difference between grids .002817. At k=160 exp m=1 N/(k log k)=.299251 versus asymptotic 1/pi=.318310; randomized .295556-.316492. Power null .630520 and increasing. Full counts divided by k² approach area coefficient, largest relative last-point deficit 13.0313% (power). Numerics support, not establish, the asymptotic theorem. No random-matrix or zeta spacing comparison needed for the exact degeneracy obstruction; no claim that symmetry-broken cusp spectra share that degeneracy. No independent CI or lab validation.

Manager handoff: growing angular channel multiplicity does not preserve the logarithmic count in this smooth finite-area geometry. Do not compare sector count to full zeta spectrum without independently justified physical projection. RESUME HERE: test a dynamically selected polarization/constraint with finite signal speed that genuinely removes the other transverse degrees of freedom, or a noncompact sparse network with an independently derived count and spectral correlations. Direct manager receipt unconfirmed. Not notification-level discovery or broad falsification.

## Reproduction: extract Python fence to as151.py
```python
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal

# Dimensionless intrinsic metric dx^2 + a(x)^2 dtheta^2; c=ell=1.
# f=log(a), Q=f''/2+f'^2/4.
K=np.array([20.,40.,80.,160.]); L=16.
def profile(x,kind,seed=0):
 if kind=='power': return -2*np.log1p(x), 2/(1+x)**2
 if kind=='exp': return -x,np.zeros_like(x)+.25
 rng=np.random.default_rng(seed); b=rng.uniform(.5,2,4); phase=rng.uniform(0,2*np.pi,4); amp=.06
 # zero at x=0, derivative bounded; no arithmetic inputs
 y=x[...,None]*b+phase
 f=-x+amp*np.sum(np.cos(y)-np.cos(phase),axis=-1)
 fp=-1-amp*np.sum(b*np.sin(y),axis=-1)
 fpp=-amp*np.sum(b*b*np.cos(y),axis=-1)
 return f,fpp/2+fp*fp/4

def count(k,n,kind,seed=0,verify=False):
 h=L/(n+1); x=np.arange(1,n+1)*h; f,q=profile(x,kind,seed)
 # H>= min(m^2/a^2+Q); choose safe cap based on grid
 mmax=int(np.ceil(np.exp(f.max())*np.sqrt(k*k+max(0,-q.min()))))+1
 m=np.arange(1,mmax+1); v=np.exp(-2*f); inv=1/h**2
 d=np.zeros_like(m,dtype=float); counts=np.zeros_like(m)
 # scaled Sturm LDL pivots for H-k^2 I, exact in real arithmetic away from zeros
 for j in range(n):
  z=2+h*h*(q[j]+m*m*v[j]-k*k)
  if j: z=z-1/d
  z=np.where(abs(z)<1e-14,-1e-14,z); counts+=z<0; d=z
 assert counts[-1]==0 and np.all(np.diff(counts)<=0)
 if verify:
  for j in (0,min(3,len(m)-1),len(m)//2,len(m)-1):
   ev=eigh_tridiagonal(2*inv+q+m[j]**2*v,np.full(n-1,-inv),select='v',select_range=(-1.,k*k),eigvals_only=True)
   assert len(ev)==counts[j],(kind,n,k,m[j],len(ev),counts[j])
 # two angular signs; m=0 excluded (continuous on half-line)
 return int(counts[0]),int(2*sum(counts))

def main():
 for kind,seed in [('exp',0),('power',0),('random',151),('random',152),('random',153)]:
  area_coeff=quad(lambda x:np.exp(profile(np.array(x),kind,seed)[0]),0,np.inf,epsabs=1e-9)[0]/2
  print(kind,seed,'area coeff',area_coeff,flush=True)
  prev=None
  for n in (8000,16000):
   rows=np.array([count(k,n,kind,seed,verify=(n==8000 and k==40)) for k in K]); print(n,rows.tolist(),'N/k2',rows[:,1]/K**2,'last exponent',np.log2(rows[-1,1]/rows[-2,1]),'single/klogk',rows[:,0]/(K*np.log(K)),flush=True)
   if prev is not None: print('relative grid diff',np.max(abs(rows[:,1]-prev[:,1])/rows[:,1]),flush=True); assert np.max(abs(rows[:,1]-prev[:,1])/rows[:,1])<.02
   prev=rows
   assert abs(rows[-1,1]/K[-1]**2-area_coeff)/area_coeff<.14
if __name__=='__main__': main()
```
