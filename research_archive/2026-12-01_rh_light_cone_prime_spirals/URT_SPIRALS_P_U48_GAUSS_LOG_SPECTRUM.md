# P-U48 — Gauss-law logarithmic confinement: state counting and thermal threshold
2026-12-04. Manager handoff P1/G1 OPEN. Resume U47 c2d02320fa2bc86d1aed9eb0d7afa73d20ed9d88 (optical peak retired as universal selector). Read root AGENTS, leading state/log/protocol/continuity, BOARD M54 tail, URT_SPIRALS, U38, PSI20, SC53, SC43, AS main and targeted repository search. Latest separate Cathedral CI PASS d64d443 run 47230117831, not validation of this lane. U38 inverse-square log nodes, PSI20 finite supercritical partial-wave rank, SC43 autonomous separatrix clock and SC53 Milne waves are distinct from a physical logarithmic confining interaction. Wider archive search and historical transcripts incomplete. No protected files, other agents' notes or schedules changed.

## Physical hypothesis
Can a local field generate a log spectrum and a sharp energy-weight threshold without importing arithmetic? In two spatial dimensions Gauss law gives a logarithmic electrostatic potential for a nonzero total source, since the circumference grows as 2 pi r. For opposite charges the relative potential is confining and grows as +g log(r/a), g>0 an energy. A smooth positive source for the attractive particle's effective potential is V(r)=(g/2)log(1+r²/a²), Delta V=2g a²/(a²+r²)², total integrated source 2 pi g. This is an idealized 2D Poisson law (or an invariant line-source electrostatic cross section); not ordinary 3D point charges. In a two-body idealization use reduced mass M and regularized pair force, conserving energy, relative angular momentum and center-of-mass momentum. For a fixed extended source, translation of the test particle is not a symmetry. Split and randomized fixed sources with the same total charge break circular symmetry and mix angular channels; they are fixed controls, not autonomous moving sources. Hamiltonian H=-(hbar²/2M)Delta+V is lower bounded and time independent; unitary evolution conserves norm and energy. Chose units a=g=M=hbar=1 for simulation (equivalently chosen dimensionless hbar²/(M a² g)=1). No arithmetic or golden phase in dynamics. The model is quantum nonrelativistic, not relativistic causal signal propagation.

## Exact counting obstruction and threshold
For any real locally bounded potential with V(x)=g log(|x|/a)+O(1) at infinity, g>0, the full plane scalar Schr Hamiltonian has compact resolvent by confinement and local Rellich compactness. Its full eigenvalue count (with multiplicity) obeys N(E)=Theta(exp(2E/g)). Elementary proof: choose disjoint translates of a fixed normalized smooth bump supported inside unit grid squares. Their Rayleigh energies are bounded by C+g log(1+|j|) with C fixed, and off-diagonal form matrix elements vanish. All grid sites within c exp(E/g) give a trial subspace with energies at most E; min-max gives lower bound. For upper bound Neumann-bracket by the same squares with the potential replaced by its infimum on each. A square at j has at most C1[1+(E-V_min(j))_+] states when V_min(j)<=E, and none otherwise, by lattice counting of the Neumann kinetic eigenvalues. V_min(j)>=g log(1+|j|)-C2. The active squares lie inside R=exp((E+C2)/g). Group sites into shells R exp(-k-1)<1+|j|<=R exp(-k), k>=0. Each shell contains O(R² exp(-2k)) sites, each contributes at most C3(1+k), and sum converges; the same bound holds down to radius one. This proves the upper bound. All constants independent of E, may depend on physical parameters and chosen squares. No semiclassical limit needed. The sharp canonical trace threshold follows by integrating the positive counting measure: Tr exp(-beta H) finite iff beta g>2 (including divergence at equality). This threshold is thermal state-counting, not a critical dynamical energy or RH abscissa. Set x=2E/g; counting grows as exp(x). Weight exp(-2 sigma x) therefore has threshold sigma=1/2; this is a consequence of our chosen normalization and exponential counting, not an independently selected arithmetic scale. Actual temperature threshold k_B T=g/2 varies with source strength. The ground state exists even when a thermal Gibbs trace diverges; no instability implied.

The same two-sided counting bound excludes an exact FULL spectrum E_p=A log p+B with fixed A>0, bounded multiplicities, and all primes represented. PNT gives count Theta(exp(E/A)/E). For A!=g/2 the exponential rates differ; for A=g/2 the missing factor E is incompatible with the lower bound. The exclusion assumes full spectrum, not a symmetry-selected subspace or oscillator strength measure. No general falsification of physical RH or relation to zero ordinates. A log correction to the potential of order log log r is outside this class. This elementary scope is a useful discriminant, not claimed literature novelty.

The classical phase volume in our nondimensional units N_W(E)=(1/2pi) integral (E-V)_+ d²x is exact as a phase volume, not exact quantum count. For the single smooth source this equals (exp(2E)-1-2E)/4 at E>=0. Thus semiclassical level slope 1/2 vs log rank is predicted, with coefficient not fitted; ordinary bounded source-shape modifications preserve the exponent. In physical units multiply the nondimensional expression by M g a²/hbar² and replace E by E/g. Generic increasing power-law potentials V~r^q instead give N_W(E) proportional to E^(1+2/q), so no log spectrum and no positive beta divergence in the classical phase integral. The experimental discriminator is to measure the source strength g independently, spectroscopy with a controlled finite aperture, and state count per energy bin; a log spectrum alone is inadequate, because a prime-selective count has an extra inverse energy factor. Literature check: standard log-potential/log-spectrum relation is already discussed in JHEP 01 (2024) 172 appendix A (https://d-nb.info/1325518409/34); phase-volume formula is standard semiclassical counting. Search snippets consulted, no priority claim or reliance on an unexamined theorem from those works.

## Executed local Python/SciPy certificate
Nine completed 80-level spectra (720 eigenpairs), with Dirichlet square walls, sparse five-point stencil, local container. One further refined random case timed out in a 200 s batch after the first two cases completed; not counted. Report E indices 1,20,50,80, tail linear slope E vs log(rank-.5) (last 60% ranks), tail RMS relative phase-volume count discrepancy, maximum wavefunction probability in 2-unit boundary strip. All completed assertions passed. Highest eigensolver residual 2.59e-9.

|kind,L,h|E1|E20|E50|E80|slope|Weyl err|boundary|
|---|---:|---:|---:|---:|---:|---:|---:|
|log,18,.4|.702974|2.223842|2.654695|2.894310|.488250|.026146|.027146|
|split,18,.4|.939831|2.239587|2.657555|2.900609|.482647|.024063|.036676|
|random,18,.4|.920844|2.242863|2.660482|2.897834|.482635|.024070|.026020|
|power .5,18,.4|.773966|3.087696|4.029218|4.599207|1.159456|.042861|4.83e-9|
|power 1,18,.4|.845642|3.975168|5.660625|6.732895|2.118777|.070984|1.50e-23|
|log,18,.3|.704368|2.228750|2.658705|2.900316|.488608|.022183|.037542|
|log,24,.4|.702974|2.223842|2.654636|2.884039|.484090|.027167|8.08e-5|
|log,24,.3|.704368|2.228750|2.658640|2.889985|.484115|.022563|1.23e-4|
|split,24,.3|.940459|2.244177|2.662786|2.892239|.477949|.020654|1.82e-4|

Boundary probabilities diagnose finite box contamination; refinement is not an interval enclosure. Random control is one seeded configuration, not a statistical ensemble. The power controls share leading small-r harmonic curvature; they are not globally matched energies. The numerical eigenstates demonstrate spatial angular symmetry breaking but no explicit channel conversion measurement. No real-time wave experiment, direct RH/golden spiral interaction, self-generated mobile source, measured material parameters, zeta modes or prime selection. Exact counting and thermal results conditional on the specified idealized model; independent audit pending. Known physics, not a new fundamental discovery. No user notification warranted.

## Reproduction (local execution)
Save as u48.py; OPENBLAS_NUM_THREADS=1 python u48.py; allow time for refined cases separately. 
~~~python
import numpy as np
from scipy.sparse import diags, kronsum
from scipy.sparse.linalg import eigsh
from scipy.integrate import quad
from scipy.stats import linregress

def run(L,h,kind='log',k=100):
 n=round(2*L/h)-1; h=2*L/(n+1); x=-L+h*np.arange(1,n+1); X,Y=np.meshgrid(x,x,indexing='ij'); r=np.hypot(X,Y)
 rng=np.random.default_rng(4804)
 if kind=='log': V=.5*np.log1p(r*r)
 elif kind=='split': V=.25*(np.log1p((X-1.5)**2+Y*Y)+np.log1p((X+1.5)**2+Y*Y))
 elif kind=='random':
  V=np.zeros_like(r)
  for b,c in rng.uniform(-2,2,(5,2)): V+=.1*np.log1p((X-b)**2+(Y-c)**2)
 elif kind=='power05': V=((1+r*r)**.25-1)*2
 elif kind=='power1': V=np.sqrt(1+r*r)-1
 else: raise ValueError(kind)
 D=diags([-np.ones(n-1),2*np.ones(n),-np.ones(n-1)],[-1,0,1],format='csr')/(2*h*h)
 H=kronsum(D,D,format='csr')+diags(V.ravel(),format='csr')
 E,U=eigsh(H,k=k,which='SA',tol=1e-9,ncv=min(n*n,2*k+15),v0=rng.normal(size=n*n)); idx=np.argsort(E);E=E[idx];U=U[:,idx]
 residual=np.max(np.linalg.norm(H@U-U*E,axis=0)); assert residual<1e-6
 Ns=np.array([h*h*np.sum(np.maximum(e-V,0))/(2*np.pi) for e in E]); ranks=np.arange(1,k+1)-.5
 tail=(ranks>=k*.4); slope=linregress(np.log(ranks[tail]),E[tail]).slope
 weylerr=np.sqrt(np.mean(((Ns[tail]-ranks[tail])/ranks[tail])**2))
 boundary=np.max(np.sum(abs(U.reshape(n,n,k)[np.maximum(abs(X),abs(Y))>L-2,:])**2,axis=0))
 if kind=='log': assert np.max(abs(Ns-(np.exp(2*E)-1-2*E)/4)/np.maximum(1,Ns))<.025
 print(kind,L,h,n,k,'E[0,19,49,last]',E[[0,19,49,-1]],'slope',slope,'weylerr',weylerr,'boundary',boundary,'residual',residual,flush=True)
 return E
if __name__=='__main__':
 for kind in ['log','split','random','power05','power1']:run(18,.4,kind,80)
 for L,h in [(18,.3),(24,.4)]:run(L,h,'log',80)
 # Second invocation completed only log and split before timeout:
 # for kind in ['log','split','random']:run(24,.3,kind,80)
~~~

RESUME HERE: distinguish global state count from physical spectral weight. Test whether a local angular transition receiver on a Gauss-law log trap can suppress modes by an energy-dependent factor (independently derived selection, not a prime mask); measure actual transition strengths and compare circular and broken rotational symmetries. If no special arithmetic emerges, retire full-spectrum log confinement as a prime generator and investigate physically generated mobile charges/neutral screening instead.
