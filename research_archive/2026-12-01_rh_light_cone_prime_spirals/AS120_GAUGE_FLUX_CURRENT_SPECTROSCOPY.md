# AS120 — gauge-flux current spectroscopy (2026-12-06)

Arithmetic Spectrum lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the model-specific exact identity; finite numerical evidence for selection. Continue AS119 f87a49b21095b14264278cf9d3c702191e5b7d57 (density sum rule). AGENTS.md, first 40 lines of research state/log/protocol/continuity and CI summary checked. Latest prior Cathedral CI run 47677242070 PASS for ee2bfb4, not this independent RH experiment. No named Cathedral operator used. Shared Spaces list empty. Historical archive review incomplete. Preserve earlier results, existing schedules, and no gate changes.

Hypothesis: a uniform physical gauge field might select a universal spectral threshold in the same microscopic, locally interacting many-body system where density response was gapless. Independent observable: zero-temperature optical current absorption of half-filled hard-core bosons on a periodic ring, with Peierls phase t=flux/L (dimensionless, flux in radians; J is energy unit, physical angular frequency gap/hbar). H(t)=exp(it)T+exp(-it)T†+density interactions, T=-sum_i J_i b†_(i+1)b_i. The uniform time-dependent vector potential probes K=dH/dt; no prime/zeta inputs. With nondegenerate ground state g, M=d²H/dt²=-H_hop, perturbation theory gives E_g''=<M>-2 sum_(a>0)|<a|K|g>|²/(E_a-E_g). Derive by differentiating eigenvalue equation and projecting g' onto excited eigenspaces. The regular optical weight is the subtracted sum; stiffness is curvature. Established Kohn formula, not a novel identity: https://arxiv.org/abs/2004.04561. Particle number and energy conserved under static H; probe supplies energy when time dependent. Flux periodicity 2pi is independently required by large gauge transformation. For uniform free hopping the Jordan-Wigner map in a fixed particle sector gives simultaneous diagonalization of H and K by twisted plane waves, so no nonzero-frequency uniform current absorption for a nondegenerate ground state. This is exact, not merely a numerical dark line.

Executed 48 full complex Hermitian diagonalizations (L=8,10,12, 8 models, 2 fluxes), 240 ground-energy-only checks including finite difference and flux periodicity. Max dimension 924. Interactions and random hopping controls as AS119. Fixed tolerance checks passed. Maximum curvature discrepancy per site 1.0775579747009563e-7; finite-difference refinement discrepancy/site 2.516505522483688e-7; ground residual 4.7307287731921624e-14; free regular weight fraction 4.766451702979281e-30; flux periodicity energy error 1.5987211554602254e-14. Computation in Python/SciPy container.

L=12 zero flux results (regular fraction, stiffness/site, first bright energy in J, centroid in J):
free (0 to precision,.643950551,none,none)
nn (.005708217,.628816028,3.749531,4.634887)
strong (.329402986,.310983801,4.143243,4.650125)
power2 (.000777293,.640446839,3.819817,4.717681)
power3 (.002169879,.636450292,3.787535,4.701814)
random17 (.335131062,.427161344,.815089,1.502021)
random43 (.293541622,.453748881,.666614,1.804420)
random89 (.141364507,.547042270,.732930,2.118960)
At flux .7 the nn first bright energy is 2.542965 and random43 .609211, with regular fractions .006147840 and .327178287. A fixed per-eigenvector threshold of 1e-8 times diamagnetic weight is illustrative and basis-dependent within degenerate subspaces; not a true optical gap. The integrated weights and moments are basis independent. No arithmetic spectral identification or direct zeta matching attempted. Exact free darkness and changing finite-frequency spectral weight show that gauge invariance alone cannot force a nonzero universal arithmetic absorption spectrum in this family. Not a falsification of broad RH-as-physics hypothesis. No new fundamental discovery. Model choices, observable, flux, sizes, detection threshold, interaction strengths selected by investigator; three random seeds, no nested thermodynamic sequence, no independent CI/lab validation. Next: move beyond this lattice chain; investigate physically distinct autonomous wave scattering with geometry/topology independently fixed, and pre-register a discriminating spectral statistic prior to arithmetic comparison. No routine notification.

Reproduce (Python, numpy, scipy, threadpoolctl; code executed as below; full 48-row JSON receipt printed):
~~~python
import itertools,json
import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

def run():
 rows=[]; err=dict(curvature=0.,refinement=0.,residual=0.,free_dark=0.,periodicity=0.)
 for L in (8,10,12):
  bits=np.array(sorted(sum(1<<i for i in c) for c in itertools.combinations(range(L),L//2)))
  occ=((bits[:,None]>>np.arange(L))&1)-.5; n=len(bits)
  for kind in ('free','nn','strong','power2','power3','random17','random43','random89'):
   J=np.ones(L); V=0. if kind=='free' else 4. if kind=='strong' else 1.
   if kind.startswith('random'):
    J=np.random.default_rng(int(kind[6:])).uniform(.5,1.5,L);J/=J.mean()
   p=np.zeros(L//2);p[0]=1
   if kind.startswith('power'):
    p=np.arange(1,L//2+1,dtype=float)**(-int(kind[-1]));p[-1]*=.5;p/=p.sum()
   d=V*sum(w*np.sum(occ*np.roll(occ,-r,axis=1),axis=1) for r,w in enumerate(p,1))
   T=np.zeros((n,n))
   for i in range(L):
    j=(i+1)%L;a=np.flatnonzero((occ[:,i]>.0)&(occ[:,j]<.0));b=np.searchsorted(bits,bits[a]^((1<<i)|(1<<j)));T[b,a]=-J[i]
   def mats(t):
    A=np.exp(1j*t)*T; B=A+A.conj().T
    return B+np.diag(d),1j*(A-A.conj().T),-B
   for flux in (0.,.7):
    t=flux/L;H,K,M=mats(t);e,U=eigh(H);g=U[:,0];gap=e[1:]-e[0];assert gap.min()>1e-7
    w=2*np.abs(U[:,1:].conj().T@(K@g))**2/gap; diam=float(np.vdot(g,M@g).real);D=diam-w.sum()
    def energy(t):return eigh(mats(t)[0],subset_by_index=[0,0],eigvals_only=True)[0]
    def fd(h):return (energy(t+h)-2*e[0]+energy(t-h))/h**2
    c1,c2=fd(.0004),fd(.0002);c=(4*c2-c1)/3
    err['curvature']=max(err['curvature'],abs(c-D)/L);err['refinement']=max(err['refinement'],abs(c1-c2)/L)
    err['residual']=max(err['residual'],np.linalg.norm(H@g-e[0]*g));err['periodicity']=max(err['periodicity'],abs(energy(t+2*np.pi/L)-e[0]))
    if kind=='free':err['free_dark']=max(err['free_dark'],w.sum()/diam)
    assert D>=-1e-6 and diam>0
    rows.append(dict(L=L,kind=kind,flux=flux,regular_fraction=float(w.sum()/diam),stiffness_per_site=float(D/L),first_bright=float(gap[w>diam*1e-8].min()) if np.any(w>diam*1e-8) else None,centroid=float(w@gap/w.sum()) if w.sum()>1e-10 else None))
 assert err['curvature']<1e-5 and err['refinement']<1e-5 and err['residual']<1e-9 and err['periodicity']<1e-9 and err['free_dark']<1e-10
 return dict(rows=rows,errors=err)
if __name__=='__main__':
 with threadpool_limits(limits=1):print(json.dumps(run(),indent=2))
~~~
