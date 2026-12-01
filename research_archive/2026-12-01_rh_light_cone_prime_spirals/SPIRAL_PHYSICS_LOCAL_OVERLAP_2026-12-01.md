# Spiral interactions physics cycle 8 — local three-wave matrix elements of independently specified log trap (2026-12-01)

Manager handoff P-M2: computed actual local cubic overlap for all incoming unordered mode pairs of the PM2 trap, versus exact harmonic eigenfunctions. This follows the current BOARD.md assignment (blob 0c6a06e0ce52d043476fe82101604c65c40ab082 at first preflight); AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, LOG_TIME.md L11 blob 85dc95c7da1b0073d214c810201b86f72db53d0b, SPIRAL_INTERACTIONS.md S18–20 blob 254efb9fb6cdfb9ad74929c248ee520b61f9c001 and prior physical checkpoint commit e89f7a0e7f67c19da645f7d0b978d472354501bb inspected. Older results preserved, separate generic physical model, no Cathedral gates changed. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite numerical diagnostic, not a rigorous continuum eigenvalue enclosure or claim of physical RH. P1 OPEN.

## Physical law and observable

Use half-line Dirichlet Hamiltonian in dimensionless position x=r/l0, energy E0=hbar²/(m l0²), time t0=hbar/E0:
L=-1/2 d²/dx² + (1/2)log(1+x²).
Real normalized eigenfunctions f_n. No integer logarithms, primes, zeta zeros or golden ratio encoded. Mode labels are ordinal eigenvalue indices. A canonical complex wave field with local quadratic susceptibility can have the real autonomous Hamiltonian
H=∫[conj(Ψ)LΨ + g(Ψ² conj(Ψ)+conj(Ψ)² Ψ)] dx,
with i∂tΨ=δH/δconj(Ψ), real g, and finite Galerkin projection. H is exactly conserved for autonomous truncated dynamics by Hamilton's equations. Norm and free quadratic energy are NOT generally conserved for this cubic Hamiltonian; the free energy is conserved in an exactly resonant rotating-wave restriction only. The cubic term alone is not globally positive; analysis is perturbative at small pump amplitudes, not a large-amplitude stability claim. An independent positive stabilizing quartic term could be added at higher amplitude but is not simulated.

For c>b>=a>=2, a,b maintained as weak pumps during time tau, isolate the sum-frequency term to first order in g. The outgoing amplitude in rotating frame is proportional to
  -i g tau (2-delta_ab) A_a A_b V_abc exp(-i Delta tau/2) sinc(Delta tau/2),
  V_abc=∫_0^∞ f_a f_b f_c dx,
  Delta=omega_a+omega_b-omega_c.
This follows by integrating exp(-i Delta t) from 0 to tau. Other difference-frequency terms are not included in this sum-frequency diagnostic; it is not full nonlinear time evolution. For a=b use the squared pump amplitude. Finite-time response divided by g² tau² |A_a A_b|² is S_abc=(2-delta_ab)² |V_abc|² sinc²(Delta tau/2). In physical position units V has dimensions l0^-1/2; multiplying by l0 gives the dimensionless squared vertex used here. Pump comparisons fix the product of amplitudes, not equal total pump energies. Real eigenfunction sign conventions cancel from a single channel intensity; multiple simultaneously driven pairs would require coherent signed summation, not the maxima reported here.

Three pre-existing references, NOT fitted to arithmetic: bare omega_n=E_n, ground omega_n=E_n-E_1, Weyl omega_n=E_n-log(sqrt(2pi)) (PM2 asymptotic density offset). The latter two require a physically shifted linear Hamiltonian or independently calibrated nonlinear reaction reference. They are NOT mere energy gauges for a number-nonconserving cubic interaction: a shift by d changes every three-wave mismatch by -d. The bare case is the independently specified operator without extra detuning. The favorable Weyl choice tests what a calibrated reaction might accomplish, not an automatically available freedom.

## Numerical protocol

N=96, tau=4N=384 (units t0), all unordered pairs 2<=a<=b<c<=N, 24 prime and 71 composite output labels (2..96). Compute actual V via normalized finite difference eigenvectors U, V=sum(U_a U_b U_c)/sqrt(h). Score is the maximum actual S over incoming pairs (empty max=0), and compare to PM2 kinematic maximum with vertex set to 1. Factor pairs ab=c are only flagged after defining the dynamics; code uses labels solely in metrics, no mask or score affects eigenproblem or overlap. Compare best factor against best unrelated channel for each composite; also match each factor pair to unrelated pair with closest absolute detuning at same output, without a caliper (not exact detuning matching; report residual). Compare AUC of prime/composite separation to 1024 label permutations of same fixed score with seed 20261201 and preserved class counts. AUC is probability composite has higher response than prime, half credit for ties; no fitted classification threshold. Permutation tail is descriptive, not independent experimental significance or evidence for a universal law. Exact harmonic control uses the odd Hermite states on half-line, energies 2n-1/2, quadrature at both h values, avoiding the large finite-difference phase errors at tau=384. This corrects the initial coarse harmonic finite-difference diagnostic which was not phase-converged; only exact harmonic control used below.

Executed in local container, OPENBLAS_NUM_THREADS=2 python /tmp/spiral_local_overlap.py, exit 0; NumPy 2.3.5, SciPy 1.17.0. No CI or physical laboratory run claimed.

## Measured results (finest log h=.0125,L=600; harmonic h=.0125,L=30)

| Model/reference | Kinematic AUC | Actual local-vertex AUC | Factor wins /71 | Median best factor S | Median best unrelated S | Median detuning-matched vertex ratio factor/unrelated |
|---|---:|---:|---:|---:|---:|---:|
| Log bare | .630869 | .616197 | 1 | 8.76975e-10 | 1.63644e-5 | 1.21700 |
| Log ground | .569836 | .539319 | 4 | 7.94540e-8 | 3.18885e-5 | .93335 |
| Log Weyl | .833920 | .823944 | 49 | 5.98209e-5 | 5.66122e-6 | .91706 |
| Harmonic bare | .541667 | .446596 | 1 | 4.09083e-13 | 4.23815e-7 | 1.22762 |
| Harmonic ground | .520833 | .427230 | 0 | 7.45490e-13 | .00476334 | 1.22762 |

In the log model the median (across composites) of largest vertex amplitude among factor channels is .00979475 vs .06302242 for unrelated channels, but the unrelated family has more candidates; this is not a per-channel suppression claim. For the 138 detuning-matched factor pairs, factor vertex is larger in 54.35%,49.28%,47.10% under bare,ground,Weyl references respectively. The median absolute detuning mismatch with its control is .0110020,.00309577,.00861585; matching is approximate, particularly relative to finite-time line width .00725. Thus no evidence here of an independent, consistent local matrix-element enhancement for factor triads. Exact harmonic matching has median mismatch 0 but ties are broken by first index; its ratios are descriptive.

Log actual AUC for coarse/medium/fine/medium enlarged-domain grids:
bare .612089/.613850/.616197/.613850; ground .544014/.539319/.539319/.539319; Weyl .822183/.822770/.823944/.822770. Factor wins 1/4/49 respectively at every grid. E1=.9770154845, E96=5.4822353916 at finest grid; same-h L600->800 change in energy at displayed digits <1e-12. Ground and Weyl largest absolute score changes medium-to-fine 2.60145e-6,6.10308e-6; same-h medium L600 vs L800 agree to displayed AUC and counts. The exact harmonic AUC and wins identical at two quadratures, response medians stable within about 4e-8 absolute in ground case. Orthonormality residual asserted <1e-10 for all eigensets. This is grid refinement evidence, not a rigorous error enclosure.

Log bare/ground/Weyl shuffled-label mean AUC .49990/.49616/.49841, SD .07045/.06637/.07126, plus-one one-sided tail .05366/.26927/.000976. Weyl score has a real finite-label association beyond label shuffle, but kinematic AUC is already .83392, and actual local vertex REDUCES it to .82394. Bare actual AUC .61620 and only 1/71 factor wins; ground .53932 and 4/71. Weyl factor wins 49/71, not exact multiplication. The favorable offset is required and not predicted by the bare nonlinear model. The remaining physical question is origin of that reaction reference and an independently quantized exact scale grid with genuine local resonances.

## Reproducible executed certificate

Save the following as spiral_local_overlap.py and execute with the command above (NumPy/SciPy). It includes the exact harmonic and label-permutation controls.
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.stats import rankdata
import sys
N=96; tau=4*N
labels=np.arange(2,N+1)
prime=np.array([all(c%d for d in range(2,int(c**.5)+1)) for c in labels])
a,b=np.triu_indices(N-1); a+=1;b+=1
valid=(b[:,None]<np.arange(N)[None,:])
factor=((a[:,None]+1)*(b[:,None]+1)==np.arange(1,N+1)[None,:])&valid
other=valid&~factor
mult=np.where(a==b,1.,2.)[:,None]

def eig(h,L,kind):
 x=np.arange(1,round(L/h))*h
 v=.5*np.log1p(x*x) if kind=='log' else .5*x*x
 e,U=eigh_tridiagonal(1/h**2+v,np.full(len(x)-1,-.5/h**2),select='i',select_range=(0,N-1))
 assert np.max(abs(U.T@U-np.eye(N)))<1e-10
 return e,overlaps(U,h)

def overlaps(U,h):
 C=np.empty((len(a),N))
 for i in range(0,len(a),128):
  sl=slice(i,i+128); C[sl]=(U[:,a[sl]]*U[:,b[sl]]).T@U/np.sqrt(h)
 return C

def auc(s,p):
 r=rankdata(s); m=sum(~p); n=sum(p)
 return (sum(r[~p])-m*(m+1)/2)/(m*n)

def metrics(w,C,seed=20261201):
 det=w[a,None]+w[b,None]-w[None,:]
 line=np.sinc(tau*det/(2*np.pi))**2
 response=(mult*C)**2*line
 def mx(q,mask):return np.max(np.where(mask,q,0),axis=0)[1:]
 fc=mx(response,factor); nc=mx(response,other); allc=mx(response,valid)
 cl=mx(line,valid); fov=mx(abs(mult*C),factor); nov=mx(abs(mult*C),other)
 comp=~prime
 fidx,ci=np.where(factor); d=abs(det[fidx,ci]); ni=[]
 for j,k in zip(fidx,ci):
  candidates=np.flatnonzero(other[:,k])
  if len(candidates): ni.append((j,k,candidates[np.argmin(abs(abs(det[candidates,k])-abs(det[j,k])))]))
 arr=np.array(ni); j,k,l=arr.T
 rat=abs(mult[j,0]*C[j,k])/np.maximum(abs(mult[l,0]*C[l,k]),1e-300)
 dr=abs(det[l,k])-abs(det[j,k])
 rng=np.random.default_rng(seed); null=np.array([auc(allc,rng.permutation(prime)) for _ in range(1024)])
 print('kinematic AUC',round(auc(cl,prime),8),'physical AUC',round(auc(allc,prime),8),'permuted mean/sd/p>=obs',np.mean(null),np.std(null,ddof=1),(1+sum(null>=auc(allc,prime)))/(1+len(null)))
 print('factor wins',sum(fc[comp]>nc[comp]),'of',sum(comp),'median factor/nonfactor peak response',np.median(fc[comp]),np.median(nc[comp]),'median peak amplitude overlap',np.median(fov[comp]),np.median(nov[comp]))
 print('matched pairs',len(rat),'median overlap ratio',np.median(rat),'factor larger',np.mean(rat>1),'median |detuning mismatch|',np.median(abs(dr)))
 print('median all response prime/composite',np.median(allc[prime]),np.median(allc[comp]),'max factor response',np.max(fc),'min composite response',np.min(allc[comp]))
 return allc

if __name__=='__main__':
 prev=None
 for h,L in [(.05,600),(.025,600),(.0125,600),(.025,800)]:
  e,C=eig(h,L,'log'); print('LOG',h,L,'E1 E96',e[0],e[-1],flush=True)
  print('bare'); metrics(e,C)
  print('ground'); g=metrics(e-e[0],C)
  print('Weyl'); s=metrics(e-.5*np.log(2*np.pi),C)
  if prev is not None:print('max absolute response change',np.max(abs(g-prev[0])),np.max(abs(s-prev[1])))
  prev=g,s
 for h in [.025,.0125]:
  x=np.arange(1,round(30/h))*h
  u=np.pi**(-.25)*np.exp(-x*x/2);v=np.sqrt(2)*x*u
  cols=[v.copy()]
  for k in range(1,2*N-1):
   u,v=v,np.sqrt(2/(k+1))*x*v-np.sqrt(k/(k+1))*u
   if (k+1)%2: cols.append(v.copy())
  U=np.array(cols).T*np.sqrt(2*h)
  assert U.shape[1]==N and np.max(abs(U.T@U-np.eye(N)))<1e-10
  C=overlaps(U,h);e=2*np.arange(N)+1.5
  print('HARMONIC EXACT',h,'E1 E96',e[0],e[-1]); print('bare');metrics(e,C);print('ground');metrics(e-e[0],C)
```

## Manager significance and RESUME HERE

The local interaction does not repair the PM2 detuning obstruction, and the unshifted model largely fails to select multiplicative triads. This is a reproducible model-specific negative control plus partial conditional association, not an independent fundamental discovery or decisive universal falsification. No user notification requested for this scoped result. No RH proof, golden tunnel, zeta spectrum, empirical observation or critical-line behavior claimed.

Next single action if manager retains this lane: derive whether an independently specified physical three-field reaction with distinct branch rest energies and local susceptibility fixes an offset by conservation (not a tuned chemical potential); then measure phase-coherent multi-pair sum-frequency output only if that offset has an independent dynamical origin. Otherwise redirect away from this trap rather than fitting its spectrum or increasing N on the same failure. Manager can audit this note and compare to X7/AUDIT, whose quartic/realizability tasks differ. Prior research, peer files, schedules, protected workflows unchanged.
