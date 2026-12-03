# AS44 — native logarithmic orbital energies versus rotational collision selection (2026-12-03)

Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped selection rule and local numerical calculation; P1/G1 OPEN. Preflight: AGENTS, continuity protocol, Cathedral state/log/protocol excerpts, BOARD M39, AS main headings, AS43 e844e1b, P-Z39. Prior M2 already tested a half-line logarithmic trap and imposed equal-coupling factorization; this test is distinct: native rotational angular momentum quantization and actual rotationally invariant pair coupling. AS43 retired cluster/flux scans, so moved to this investigator-selected mechanism rather than repeating preparation experiments. No claim of novelty for central forces or angular selection rules. Older auxiliary records not exhaustively searched. Cathedral queue, protected workflows, all previous notes and schedules untouched.

## Hypothesis and exact physical predictions
A cylindrical line-charge electrostatic field in the attractive sign gives central force -kappa/r with kappa>0 an energy scale (for the ideal infinite line, kappa=|q lambda|/(2 pi epsilon)); choose arbitrary additive potential reference. Consider two distinguishable particles in the resulting 2D central trap, same mass M_p, l=hbar/sqrt(M_p kappa), energy units kappa and time hbar/kappa. This is externally generated geometry, not self-assembled charge; magnetic and axial dynamics neglected. Classical circular orbits obey r_c=|L|/sqrt(M_p kappa), angular frequency Omega=kappa/|L|, energy E_c=kappa[1/2+log(r_c/l)] with L angular momentum. Thus native continuous logarithmic orbital energy, and winding quantization L=m hbar gives log m at classical level, not prime input. Quantum radial Hamiltonian for u=sqrt(r)R in dimensionless r is -1/2 d²/dr²+(m²-1/4)/(2r²)+log r. Restrict m positive integers. Large-m harmonic expansion with r=m x gives E_m/kappa = log m+1/2+1/(sqrt(2)m)+O(m^-2) as a semiclassical prediction, not an interval-certified asymptotic proof: x=1 is leading minimum with curvature 2, effective hbar=1/m. Radial zero point is nonzero.

Exact obstruction to a particular arithmetic mechanism: rotationally invariant interactions conserve total angular momentum. Two-particle transitions (a,b)->(c,d) require a+b=c+d. Even with perfect log energies, degeneracy requires ab=cd. Equal sum and product identify the same unordered pair (roots of the same quadratic). Thus no nontrivial exactly product-matched two-to-two channel between positive angular labels, even if the log energy grid were exact. This is a symmetry selection rule, not an exclusion of all resonant interactions, radial excitations, additional particles, anisotropic traps or RH. It survives arbitrary rotationally invariant radial interactions and potentials. Conditional on strict concavity of the actual lowest-radial E_m, E_a+E_(S-a) increases strictly for a<S/2 (difference of successive one-body increments); no distinct unordered pair degeneracy at fixed S. Concavity tested finitely, not assumed globally. In an actual finite interaction quench, nondegenerate transitions can still occur.

## Executed numerical certificate
Local container, Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/as44.py, exit 0. Twelve potential/grid cases x47 m sectors = 564 radial eigenproblems; 33 projected pair Hamiltonian evolutions, each 301 samples to dimensionless t=3000. Native log, three power controls p=.25,.5,1 with V=(r^p-1)/p (same force magnitude at r=1), six seeded bounded radial log-periodic perturbations, separate grid and domain refinement. No zeta data in operator. Angular labels post hoc compared by products. For m=1..47 there are 627 distinct unordered pair-pair equal-product collisions, all with unequal sums and hence exactly forbidden as direct transitions under rotational symmetry. At S=48 all tested E_m second differences negative and unordered pair energies strictly increasing. Native fine E1=1.0396398093, E47=4.3650862367; largest deviation from above leading log plus zero point across last ten m=1.6197693e-4. Native median equal-product energy mismatch .0205982333 (fine); power controls .2036080,.5416640,1.8067082; random .0205369–.0517292. Minimum fixed-S pair energy gap native .00163927763. Radial grid change max eigenvalue shift 2.33491e-6; separate domain extension at same nominal step max 2.79728e-5 (largest low-m tail; no rigorous continuum enclosure). Native contact matrix max grid change 4.38834e-8. Max interpolated radial norm error .000116515.

Contact projection: in fixed S=48, retain only lowest radial state for each positive m for two distinguishable particles. For rotationally invariant contact interaction, dimensionless matrix K_ab,cd=1/(2pi) integral u_a u_b u_c u_d dr/r if a+b=c+d, zero otherwise. In the retained sector it is a positive Gram matrix. g is contact coefficient in units kappa*l². Closed projected H=diag(E_a+E_(S-a))+gK, initial m=23,25, distinguishable. Count probability outside unordered initial pair, not outside one distinguishable state. Native fine time-sampled maxima at g=.1,1,10 are .006221979,.380798706,.499787952; base .006221081,.380783973,.499784547. Power controls at g=.1 .0115581,.0216548,.0851953; random .0024071–.0081670. Strong interaction produces ordinary redistribution, not product selection. Maximum absolute dimensionless energy drift 1.52767e-13, norm drift 6.66134e-15. Every evolved state lies in S=48 by construction. This is actual unitary propagation of a projected effective model; full 2D contact interaction needs ultraviolet regularization and radial/negative-m channels, especially at g=10; no claim that these strong-coupling numbers represent full physical dynamics. Exact angular selection remains valid independently of projection. No fitted target, interval certificate, laboratory, zeta-mode emergence or independent CI. Radial grid, contact strength, S, controls and initial state investigator-selected.

## Executed reproduction
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal,eigh
from scipy.integrate import trapezoid
rng=np.random.default_rng(441203)
M=48; ms=np.arange(1,M); t=np.linspace(0,3000,301)
def solve(p,coef,h,extent=7):
 E=[]; U=[]; R=[]
 for m in ms:
  scale=m**(2/(p+2)); n=round(extent/h); x=np.arange(1,n)*extent/n; dx=extent/n; r=scale*x
  v=np.log(r) if p==0 else np.expm1(p*np.log(r))/p
  if coef is not None:
   v+=sum(a*np.cos((j+1)*np.log(r)) for j,a in enumerate(coef))
  d=1/(scale*dx)**2+(m*m-.25)/(2*r*r)+v
  off=np.full(len(d)-1,-.5/(scale*dx)**2)
  e,u=eigh_tridiagonal(d,off,select='i',select_range=(0,0)); u=u[:,0]/np.sqrt(scale*dx)
  if u[np.argmax(abs(u))]<0:u=-u
  E.append(e[0]);U.append(u);R.append(r)
 r=np.arange(.025,extent*max(ms)+.025,.025)
 F=np.array([np.interp(r,x,y,left=0,right=0) for x,y in zip(R,U)])
 return np.array(E),r,F
def test(p,coef,h,extent=7,do_dynamics=True):
 E,r,F=solve(p,coef,h,extent)
 D=E+E[::-1]; curv=np.diff(E,2); a=np.arange(1,M//2+1)
 gaps=np.diff(D[:len(a)]); counts=(int(np.sum(curv>=0)),int(np.sum(gaps<=0)))
 product_groups={}
 for i in ms:
  for j in range(i,M):product_groups.setdefault(i*j,[]).append((i,j))
 pairs=[(i,j,k,l) for g in product_groups.values() for z,(i,j) in enumerate(g) for k,l in g[z+1:]]
 assert all(i+j!=k+l for i,j,k,l in pairs)
 defects=np.array([abs(E[i-1]+E[j-1]-E[k-1]-E[l-1]) for i,j,k,l in pairs])
 print('spectrum',p,None if coef is None else coef.tolist(),h,'E1,47',E[0],E[-1],'curv',curv.min(),curv.max(),'nonconcave/nonmonotone',counts,'min pair gap',min(abs(gaps)),'equalproduct pairs',len(pairs),'median mismatch',np.median(defects),'max log asympt residual',max(abs(E[-10:]-np.log(ms[-10:])-.5-1/(np.sqrt(2)*ms[-10:]))) if p==0 and coef is None else None,flush=True)
 B=(F*F[::-1])/np.sqrt(2*np.pi*r[None,:]); K=B@B.T*.025
 normerr=max(abs(np.sum(F*F,axis=1)*.025-1));assert normerr<.002
 assert np.linalg.eigvalsh(K).min()>-1e-12
 if do_dynamics:
  for g in (.1,1.,10.):
   H=np.diag(D)+g*K; v,Q=eigh(H);init=22
   q=Q@(Q[init,:,None]*np.exp(-1j*v[:,None]*t)); pr=abs(q)**2
   leak=1-pr[init]-pr[M-2-init]; energy=np.sum(q.conj()*(H@q),axis=0).real
   err=max(abs(pr.sum(0)-1));ee=max(abs(energy-energy[0]));assert err<1e-10 and ee<1e-10
   print('dynamics',p,g,'new pair max',leak.max(),'energy error',ee,'norm error',err,'radial interp norm err',normerr,flush=True)
 return E,K
base,K=test(0,None,.004)
fine,Kf=test(0,None,.002)
large,Kl=test(0,None,.004,extent=9,do_dynamics=False)
print('refinement',max(abs(base-fine)),max(abs(K-Kf).ravel()),'domain',max(abs(base-large)),flush=True)
for p in (.25,.5,1.):test(p,None,.004)
for _ in range(6):test(0,rng.uniform(-.04,.04,3),.004)
~~~

Physical discriminator: independently calibrate radial force, mass, orbital angular frequencies and single-particle radial energies. Prepare two positive winding states and read out both winding numbers and radial occupations after a weak symmetric collision; the product-matched example (3,8)->(4,6) is forbidden by one unit of net angular momentum difference even if spectroscopy cannot resolve its energy mismatch. An independently calibrated non-axisymmetric torque can remove the selection rule, but its added angular momentum must be measured; this is a prediction for a separate experiment, not simulated. For fixed total angular momentum compare nearest detuned pairs and independently measured interaction strengths. Actual line charge finite core, finite length and radial excitation would alter energies. No laboratory validation. Retire symmetric two-to-two lowest-branch log-angular collision as autonomous factor selector; not a broad RH falsification. No discovery notification. Request manager audit and distinct next assignment, avoid another central trap spectrum or cluster sweep. Prior work preserved.
