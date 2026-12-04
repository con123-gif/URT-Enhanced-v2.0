# P-Z66 — 2026-12-04 — exact resonance sectors and rapidity ladders

Manager audit requested. Independent physics lane, no change to schedules, old projects, gates or workflows. AGENTS.md, BOARD opening (including initial ledger and M1/M2), ZERO_EXCLUSION.md (9dcabf1b), CONTINUITY_PROTOCOL (61459cfd), RESEARCH_STATE opening (91e1c96f), RESEARCH_LOG opening (4fccb595), RESEARCH_PROTOCOL (ca67d897) read. Exact predecessor fda0a0918edb9e12b640e417748f8693a774ce48 retrieved including P-Z65 code. P-Z65 established a nonarithmetic separatrix logarithm and proposed resonance networks. Full board tail, earlier transcripts and other specialists' latest detailed receipts not retrieved; no priority claim. No use of Cathedral premises. No RH equivalence used as physical input.

## Exact relativistic resonance restriction
For an equal-mass primary pair (mass m>0) and mediator of mass M>0 in 1+1 dimensions, put c=hbar=1, p_j=m sinh(y_j), E_j=m cosh(y_j). For on-shell positive-energy 2-to-1 resonance, four-momentum conservation implies
M²=(E1+E2)²-(p1+p2)²=4m² cosh²((y1-y2)/2).
Hence M<2m forbids the process; M=2m requires equal rapidities; M>2m requires y1-y2=±2a, a=acosh(M/(2m)), and mediator rapidity (y1+y2)/2. This uses only ordinary Lorentz kinematics (PDG 2024 Kinematics §§49.2,49.4.2, https://pdg.lbl.gov/2024/reviews/rpp2024-rev-kinematics.pdf, inspected pp.1,3), not new physics. At M>2m, each mediator rapidity can convert to precisely the two primary rapidities y±a, with either species assignment. Every connected primary resonance component lies in one coset of 2a Z; mediator rapidities lie in its shift by a. This is a containment statement, not a claim each component is maximally connected. At threshold each primary rapidity stands alone. It applies only to on-shell three-wave processes in 1D, not to higher-order processes or 3D.

The null momentum E+p=m exp(y) therefore has multiplicative ratios exp(2a j) within each primary component. A logarithmic ladder is generated without arithmetic input, but its spacing is material-dependent and continuously tunable by M/m. The exact resonance mechanism cannot connect arbitrary multiplicatively independent positive ratios (e.g. 2 and 3) in a single component: if 2=exp(2aj),3=exp(2ak) for nonzero integers j,k, unique factorization would be violated. Different components can have arbitrary initial offsets; assigning them prime offsets would encode arithmetic, not derive it. No assertion that general physical spectra cannot be arithmetic, nor an assertion about arbitrary recurrence frequencies of nonlinear amplitudes. Independent physical prediction: sweep M/m and measure the allowed rapidity difference or null-momentum ratio; no fit. Compare threshold and heavier controls. At M/m=2.5 ratio is 4, at 3 it is 6.854101966; golden or prime values are not selected.

## Reciprocal dispersive envelope network
Use P-Z65 envelope, B=2C, so nonlinear coefficients equal 1. In periodic Fourier modes with orthonormal convention and coupling normalized by volume (absorbed into small amplitude parameter eps), A,D have frequency k²/2, B has k²/4+delta. Exact momentum matching q=k+l and energy mismatch Delta=(k-l)²/4-delta. In interaction variables and slow time tau (physical envelope time multiplied by eps), a'_j=i sum_l b_(j+l) conj(d_l) exp(i Delta tau/eps), d'_l=i sum_j b_(j+l) conj(a_j) exp(i Delta tau/eps), b'_q=i sum_(j+l=q) a_j d_l exp(-i Delta tau/eps). No aliasing, all allowed sums retained. Here eps is a new weak-amplitude parameter of the envelope, not necessarily equal to the earlier full-PDE epsilon. Full ODE conserves both Manley–Rowe actions sum|a|²+sum|b|² and sum|d|²+sum|b|², momentum sum j(|a|²+|d|²)+sum q|b|², and original Hamiltonian H=sum omega*|mode|²-2eps Re sum conj(b)ad exp(-i Delta tau/eps).

On equally spaced k=j dk, choose delta=(r dk)²/4, integer r>0. Exact resonant truncation keeps |j-l|=r. Each primary sector j mod r=s can interact only with its own sector and B modes q=2s+r mod 2r. Separate Manley–Rowe actions for both species in each sector follow by cancellation within triads. For r odd even q are forbidden in the exact system if initially zero. This is an exact falsification of unrestricted connected mixing in this model. It does not show arbitrary recurrence periods cannot arise within sectors.

For any fixed finite grid and fixed delta, write full vector field F0(z)+sum_(Delta!=0) exp(i Delta tau/eps) F_Delta(z), including both signs. Conserved actions bound all trajectories uniformly, and all F and their derivatives are bounded on that ball. Therefore z' uniformly bounded independently of eps. Integrating each oscillatory term by parts on [0,T] bounds its primitive by eps/|Delta| times 2 sup|F_Delta|+T sup|DF_Delta| sup|z'|. Comparing with the resonant solution and applying Gronwall gives sup_(tau<=T)||z-z_res||<=C(T,grid,delta) eps. This is a genuine finite-network averaging estimate, not uniform in continuum limit, not an RH bound. Forbidden-mode action is O(eps²), sector action drift O(eps) for fixed T. Small gaps, growing grid and large T are unpaid.

## Executed local Python/SciPy experiment
13 trajectories, 13 primary modes j=-6..6 for each species and 25 mediator modes q=-12..12. dk=.5, r=3, delta=.5625 (chosen to permit exact grid resonance, not fit), tau in [0,6] sampled 301 times. Each primary initial action normalized to 1; B=0. Shape Gaussian, algebraic power-law and seeded random complex spectra. Each has exact-resonance reference and full interactions eps=.16,.04,.01; one tighter tolerance Gaussian rerun. Columns shape, eps, peak B action, max sector action drift, max forbidden even-q action:
Gaussian exact .78836818 1.51e-8 0
Gaussian .16 .75974194 .07854242 .20833916
Gaussian .04 .79745013 .04313587 .02405268
Gaussian .01 .79279307 .01045623 .00231913
power exact .63138991 1.55e-8 0
power .16 .69069581 .08713009 .20410764
power .04 .65642709 .04466213 .02439448
power .01 .63825564 .01133261 .00228618
random exact .32177917 2.61e-8 0
random .16 .41414215 .13137812 .17860584
random .04 .33381421 .02241865 .01786870
random .01 .32383161 .00498760 .00115798
Gaussian .04 refined .79745013 .04313587 .02405268; maximum absolute difference among three diagnostics below 1.1e-9. Across all runs max absolute MR drift 3.10e-8, momentum drift 3.90e-8, H drift 3.69e-8 (dimensionless, not relative). Five mass ratios x101 rapidities separately checked exact relativistic momentum/energy matching to 1e-12; computed ratio exp(2a)=1,1.32658442695,4,6.85410196625,22.95643923739 at M/m=2,2.02,2.5,3,5. All assertions executed locally and passed. No recurrence-period spectrum was extracted: exact resonance geometry is the prior necessary mechanism under examination. Finite periodic Galerkin model, not full continuum, investigator-selected masses, amplitudes, spectral shapes and horizon; no laboratory validation. This excludes a single-mediator exact-resonance explanation of a connected prime-log ladder in 1D, not RH as a physical law. This is a model-specific obstruction based on established kinematics, not a substantial new fundamental discovery.

## Reproduction
```python
import numpy as np
from scipy.integrate import solve_ivp
J=np.arange(-6,7); N=len(J); L=np.arange(-12,13); M=len(L); r=3; dk=.5; delta=(r*dk)**2/4
idx=(J[:,None]+J[None,:]-L[0]); diff=J[:,None]-J[None,:]; gap=(dk*diff)**2/4-delta; mask=abs(diff)==r
assert np.array_equal(gap==0,mask)
res=[(J%r==s,(L-(2*s+r))%(2*r)==0) for s in range(r)]
def initial(shape):
 rng=np.random.default_rng(66)
 if shape=='Gaussian': a=np.exp(-J**2/12); d=np.exp(-(J-1)**2/16)
 elif shape=='power': a=(1+J**2/4)**-.8; d=(1+(J+1)**2/4)**-.8
 else: a=rng.normal(size=N)+1j*rng.normal(size=N); d=rng.normal(size=N)+1j*rng.normal(size=N)
 return np.r_[a/np.linalg.norm(a),d/np.linalg.norm(d),np.zeros(M)].astype(complex)
def run(shape,eps,exact=False,tol=1e-8):
 z0=initial(shape); t=np.linspace(0,6,301)
 def rhs(t,z):
  a,d,b=np.split(z,[N,2*N]); phase=mask if exact else np.exp(1j*gap*t/eps)
  tmp=b[idx]*phase
  db=a[:,None]*d[None,:]*np.conj(phase); db=np.bincount(idx.ravel(),db.real.ravel(),minlength=M)+1j*np.bincount(idx.ravel(),db.imag.ravel(),minlength=M)
  return 1j*np.r_[tmp@d.conj(),tmp.T@a.conj(),db]
 sol=solve_ivp(rhs,(0,6),z0,t_eval=t,method='DOP853',rtol=tol,atol=tol*.03);assert sol.success
 a,d,b=np.split(sol.y,[N,2*N]); A,D,B=abs(a)**2,abs(d)**2,abs(b)**2
 inv=max(np.max(abs(A.sum(0)+B.sum(0)-1)),np.max(abs(D.sum(0)+B.sum(0)-1)))
 mom=J@A+J@D+L@B; md=max(abs(mom-mom[0]));sector=max(max(np.max(abs(x[ia].sum(0)+B[ib].sum(0)-x[ia,0].sum())) for ia,ib in res) for x in [A,D])
 forbidden=np.max(B[L%2==0].sum(0)); peak=B.sum(0).max()
 phase=mask[:,:,None] if exact else np.exp(1j*gap[:,:,None]*t[None,None,:]/eps)
 cubic=-2*np.real(np.sum(np.conj(b[idx])*a[:,None,:]*d[None,:,:]*np.conj(phase),axis=(0,1)))
 lin=(dk*J)**2/2@(A+D)+((dk*L)**2/4+delta)@B
 H=lin+eps*cubic; he=max(abs(H-H[0]));assert inv<3e-6 and md<1e-5 and he<1e-5
 if exact: assert sector<3e-6 and forbidden<1e-20
 print(shape,eps,exact,'peak',peak,'sector',sector,'forbidden',forbidden,'MR',inv,'P',md,'H',he,flush=True)
 return np.array([peak,sector,forbidden])
for shape in ['Gaussian','power','random']:
 ref=run(shape,.04,True)
 vals=[run(shape,e) for e in [.16,.04,.01]]
 assert vals[-1][1]<vals[0][1] and vals[-1][2]<vals[0][2]
 if shape=='Gaussian':
  refined=run(shape,.04,tol=1e-10);assert max(abs(refined-vals[1]))<2e-6
for ratio in [2,2.02,2.5,3,5]:
 a=np.arccosh(ratio/2); y=np.linspace(-4,4,101); p=np.sinh(y+a)+np.sinh(y-a); E=np.cosh(y+a)+np.cosh(y-a)
 assert max(abs(p-ratio*np.sinh(y)))<1e-12 and max(abs(E-ratio*np.cosh(y)))<1e-12
 print('M/m',ratio,'rapidity stride',2*a,'null momentum multiplier',np.exp(2*a))
```

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact kinematics, sector invariants and bounded local computation. P1/G1 OPEN, no new estimate on H or echo. RESUME HERE: introduce two independently generated mediators and test whether rank-two rapidity shifts cause broadband transport or simply a dense but unweighted additive group; compare fixed-energy power-law and random controls, distinguish exact kinematics from physical spectral weight. No user notification warranted under current significance threshold.
