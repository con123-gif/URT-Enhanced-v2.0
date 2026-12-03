# PCE37 — competing fermion parities and autonomous static flux
2026-12-03, Cone Energy lane. Manager handoff. Read root AGENTS, continuity protocol, BOARD through M38 and PCE35 (35b0e6a8c89f5491c70b32c857ff3803cdf3e37f), PCE36 (CONE_ENERGY_PCE36_TRANSVERSE_FLUX_STABILITY_2026-12-03.md, complete text and certificate). PCE35 excludes nonzero absolute-ground flux for one classical wave with signed elastic hops; PCE36 proves its uniform excited flux branch is an energetic saddle. Follow PCE36's explicit next step: independently conserved orthogonal occupations, using spinless fermions on a cycle. BOARD contains related TFIM fermion response but no identical parity-competition result found in the searched text. Other auxiliary files and full historical discussions not exhaustively recovered; old Cathedral project and gates out of scope. Prior art: Leggett parity effect and its counterpart, Waintal et al., Phys Rev Lett 101 106804 (2008), https://doi.org/10.1103/PhysRevLett.101.106804 (abstract checked). The single-species parity effect is established physics, not claimed new. Scoped results CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. No arithmetic input or literature-priority claim.

## 1. Signed elastic hoppings do not evade the single-species flux obstruction

Take a finite nearest-neighbor ring L>=3, 0<m<L spinless fermions at fixed number m. In action units hbar=1, the matter Hamiltonian is
 H_m(F,t) = -sum_j t_j exp(i F/L) c_(j+1)^dag c_j + h.c. + V(n),
where h.c. is included with the minus sign, t_j real, and V arbitrary real diagonal in the occupation basis (including density interactions and site potentials). The field F is dimensionless total Peierls phase, and the classical energy adds kappa F^2/2 + P^2/(2M) with kappa,M>0. Hopping t_j has energy units; kappa has energy per phase squared. No independent field bias. For native elastic hopping t_j=g_j x_j with positive g_j, spring energy k_j x_j^2/2 and p_j^2/(2I_j), changing sign of x_j does not change the spring energy. This is a semiclassical static ground-energy problem; no quantum field tunneling, local Maxwell constraint or actual material implementation is implied.

In ordered occupation basis, nearest-neighbor interior forward hop has fermionic sign +1; boundary wrap has (-1)^(m-1). At fixed positive magnitudes b_j=|t_j|, all offdiagonal elements can be made negative real at F_m=0 for odd m and F_m=pi for even m, since the only one-body gauge invariant is the product of link phases and the boundary fermionic sign is fixed in this number sector. For any normalized complex occupation vector z, replace its components by |z|; the offdiagonal energy of each transition is bounded below by -2 b_j |z_a||z_b|. Diagonal energy unchanged. Thus E_m(F,t)>=E_m(F_m,b), with E denoting lowest eigenvalue. This holds also with vanishing bonds. At strictly positive b all configurations connected by allowed hops, so Perron-Frobenius gives a positive unique ground vector at the negative-real point. Equality elsewhere requires the phase around every configuration cycle to be trivial after accounting for negative-real hopping. There is a length-L cycle of forward hops with exactly one winding: start with sites 0,...,m-1 occupied, move rightmost particle through vacancies to L-1, move remaining particles one step right in right-to-left order, then hop L-1 to 0. Hence with positive magnitudes strict inequality for any other flux mod 2pi. This is the discrete parity effect.

At F=0 choose the signs of x such that their product is (-1)^(m-1); matter energy then equals E_m(F_m,b), spring potential unchanged. Therefore for EVERY finite F and any signed elastic coordinates, there is a zero-field configuration at the same magnitudes with no higher matter energy and strictly lower total energy when F!=0. Ground must have F=0. This extends PCE35's zero-field-ground conclusion to arbitrary single-species fermion filling and density interactions, without its single-wave clique argument. No inference about excited-sector barriers, time scales or generic trajectories.

If hopping signs are physically locked positive, even m instead has gap D=E_m(0,b)-E_m(pi,b)>0, so for 0<kappa<2D/pi^2 a nonzero ground flux exists at fixed b. Odd m always minimizes at zero. This sufficiency condition need not be sharp. It is a direct independent distinction between an elastic sign-flippable network and a positive-hop network.

## 2. Two independently conserved species can frustrate the shared sign compensation

Use two noninteracting distinguishable spinless species, both coupled to the same F and the SAME signs of the hopping, with uniform fixed magnitude b>0. Fixed magnitudes are a constrained variant, not the fully adaptive native spring model. They might be approached with strong double-well links, but no finite-stiffness extension is assumed. Both particle numbers strictly between zero and L. For odd m_o and even m_e, the effective flux f is F plus either 0 or pi according to shared sign product. A single common sign change cannot simultaneously compensate opposite fermion parities.

Free uniform one-particle spectrum -2b cos((2pi k+f)/L). Filling the m lowest consecutive modes on 0<=f<=pi and summing the geometric progression gives
 E_o(f)=-A_o cos(f/L), E_e(f)=-A_e cos((pi-f)/L),
 A_m=2b sin(pi m/L)/sin(pi/L)>0.
Odd filling centers consecutive integers at zero; even filling centers at the half-integer appropriate to positive f. Endpoint degeneracies cause cusp at disfavored flux. Evenness and 2pi-periodicity hold for both. Minimizing over sign product yields pi-periodic even matter energy. Since positive quadratic field cost favors smallest |F| among equivalent representatives, restrict to 0<=F<=pi/2 for absolute minimization. Write A=max(A_o,A_e), B=min(A_o,A_e). Comparing the two shared sign sectors, cos(F/L)>=cos((pi-F)/L) in that interval, so exact minimized energy (zero kinetic terms) is
 V(F)=-A cos(F/L)-B cos((pi-F)/L)+kappa F^2/2.
At F=0 its right derivative is -B sin(pi/L)/L<0; at pi/2 derivative is kappa pi/2 + (A-B)sin(pi/(2L))/L>0. V''=kappa+[A cos(F/L)+B cos((pi-F)/L)]/L^2>0. Thus exactly two opposite nonzero global field values +/-F_* exist for every finite kappa>0, uniquely determined by
 kappa F_* = [B sin((pi-F_*)/L)-A sin(F_*/L)]/L.
The ground states may have additional sign-pattern and endpoint species degeneracies; exactly two field VALUES is the claim. F_* decreases continuously with kappa (implicit derivative -F_*/V''), and kappa F_* -> B sin(pi/L)/L for kappa->infinity. At kappa->0 the positive solution tends to L arctan[B sin(pi/L)/(A+B cos(pi/L))], no larger than pi/2. If species have same parity, a common sign choice achieves both individual minima at F=0 so absolute ground flux is zero. If signs are independently adjustable for each species, each can also attain its preferred effective phase at zero; competing parity depends on sharing the signs. This is a concrete mechanism whereby matter statistics can defeat the one-species sign-compensation bound without externally imposing a nonzero flux. It is not a universal flux ratio: magnitude depends on b,kappa,L and fillings. The ground-energy cusp derives from exact clean-ring degeneracy; it need not survive disorder. No zeta or prime spectrum follows. No claim about access to equilibrium in isolated Hamiltonian evolution or superselection transitions.

Physical discriminator: use independently calibrated uniform fixed-magnitude synthetic tunneling ring with two separately conserved polarized species and common hopping phases/signs, compare (1,2) against (1,3) and (2,4). Couple the shared flux to independently measured positive inductive stiffness (units energy/phase^2). Measure constrained ground energy vs flux by spectroscopy, equilibrium field magnitude and current/force; in positive branch kappa F balances -dE_matter/dF, with no dependence on classical inertias. For fixed same-sign sector, the static branch is a genuine minimum locally, but adiabatic dynamics requires separately established timescale/gap control. Compare site/bond disorder and power-law hopping profiles, and independently sign-adjustable links if implementable. An actual finite quantum field can have a symmetry-preserving ground state with zero mean flux even if classical energy has two minima; not modeled. A classical system without equilibration cannot be assumed to converge. Laboratory validation and independent manager audit outstanding.

## 3. Executed local numerical certificate

Python NumPy/SciPy in local container; no CI claim. All assertions passed. 585 interacting single-sector signed-phase checks across L=4,6,8, every nontrivial filling, uniform/power/random bond profiles with independently sampled diagonal onsite and nearest-neighbor interactions; corresponding free Fock vs one-body checks. Max bound numerical violation 1.1546319456101628e-14, max signed compensation discrepancy 1.0658141036401503e-14, min strict opposite-phase energy gap 0.00016733150891185683, max free consistency discrepancy 1.3322676295501878e-14. 459 two-species uniform curve checks at L=6,8,12 and three filling pairs, three stiffnesses; 27 minimizer comparisons. Max curve discrepancy 5.329070518200751e-15, max scalar-minimizer discrepancy 1.0654013504751703e-7. For filling (1,2), stiffness (.03,.3,3) in b=1 units, exact predicted F_* rows:
 L=6: .9473626475916589,.37443896396949805,.0530032986344289
 L=8: .8171868587157435,.24734908406966885,.030995179786101758
 L=12: .613420733551653,.1267732169702095,.01418847836463822
8127 finite mesh matter-energy checks on three sizes, three bond profiles and three filling pairs, evaluated at three stiffnesses; all 54 same-parity mesh minima at zero. For opposite parity (1,2), all nine uniform stiffness-size cases nonzero; all 18 power/random stiffness-size cases had mesh minimum at zero (not rigorous proof of zero exact minimizer and not a statistical generalization). Normalized b, seed, control ranges, finite grid and tolerance investigator-selected without fitting. No time integrations, laboratory measurements, rigorous numerical enclosure, independent resolution sweep or full finite-stiffness adaptive two-species calculation. These controls indicate strong lack of robustness to generic heterogeneity; no fundamental arithmetic-specific discovery and no routine notification.

### Reproduction (executed script)
~~~python
import numpy as np
from itertools import combinations
from scipy.optimize import brentq, minimize_scalar
rng=np.random.default_rng(371203)
def fock(L,m,t,v,U,F):
 states=[sum(1<<j for j in s) for s in combinations(range(L),m)]; idx={b:i for i,b in enumerate(states)}
 H=np.zeros((len(states),len(states)),complex)
 for i,b in enumerate(states):
  n=np.array([(b>>j)&1 for j in range(L)]); H[i,i]=v@n+U@(n*np.roll(n,-1))
  for j in range(L):
   k=(j+1)%L
   if n[j] and not n[k]:
    r=idx[b^(1<<j)^(1<<k)]; z=-t[j]*np.exp(1j*F/L)*((-1)**(m-1) if j==L-1 else 1)
    H[r,i]+=z; H[i,r]+=z.conjugate()
 return np.linalg.eigvalsh(H)[0]
def free(L,m,t,F):
 H=np.zeros((L,L),complex)
 for j in range(L):
  k=(j+1)%L; z=-t[j]*np.exp(1j*F/L); H[k,j]+=z; H[j,k]+=z.conjugate()
 return np.linalg.eigvalsh(H)[:m].sum()
def amp(L,m): return 2*np.sin(np.pi*m/L)/np.sin(np.pi/L)
count=0; maxbound=0.; maxgauge=0.; minstrict=100.; maxfree=0.
for L in [4,6,8]:
 for m in range(1,L):
  for kind in ['uniform','power','random']:
   t={'uniform':np.ones(L),'power':np.arange(1,L+1.)**(-.7),'random':rng.uniform(.3,1.7,L)}[kind]
   v=rng.uniform(-.25,.25,L); U=rng.uniform(-.2,.4,L)
   best=0 if m%2 else np.pi
   e=fock(L,m,t,v,U,best); t0=t.copy();t0[-1]*=1 if m%2 else -1
   e0=fock(L,m,t0,v,U,0); maxgauge=max(maxgauge,abs(e-e0)); assert abs(e-e0)<1e-10
   gap=fock(L,m,t,v,U,np.pi-best)-e; minstrict=min(minstrict,gap);assert gap>1e-8
   for F in np.linspace(-np.pi,np.pi,13):
    s=rng.choice([-1,1],L);eF=fock(L,m,t*s,v,U,F);maxbound=max(maxbound,e-eF);assert eF>=e-1e-10;count+=1
    a=fock(L,m,t,np.zeros(L),np.zeros(L),F); b=free(L,m,t,F);maxfree=max(maxfree,abs(a-b));assert abs(a-b)<1e-10
print('single sector checks',count,'max bound violation',maxbound,'max signed compensation error',maxgauge,'min opposite parity flux gap',minstrict,'max free consistency',maxfree)
n=0; maxcurve=0.; maxmin=0.; rows=[]; kappa_list=[.03,.3,3.]
for L in [6,8,12]:
 for mo,me in [(1,2),(3,2),(L-1,L-2)]:
  A,B=sorted([amp(L,mo),amp(L,me)],reverse=True)
  for kap in kappa_list:
   f=lambda F:kap*F-(B*np.sin((np.pi-F)/L)-A*np.sin(F/L))/L
   root=brentq(f,0,np.pi/2,xtol=1e-14)
   def V(F,t):
    return min(sum(free(L,m,t,F+q) for m in (mo,me)) for q in (0,np.pi))+kap*F*F/2
   t=np.ones(L)
   for F in np.linspace(0,np.pi/2,17):
    pred=-A*np.cos(F/L)-B*np.cos((np.pi-F)/L)+kap*F*F/2
    err=abs(V(F,t)-pred);maxcurve=max(maxcurve,err);assert err<1e-10;n+=1
   r=minimize_scalar(lambda F:V(F,t),bounds=(0,np.pi/2),method='bounded',options={'xatol':1e-11})
   err=abs(r.x-root);maxmin=max(maxmin,err);assert err<1e-6
   assert V(root,t)<V(0,t)
   if (mo,me)==(1,2): rows.append((L,kap,root,float(V(0,t)-V(root,t))))
print('two species uniform curve checks',n,'max error',maxcurve,'max flux minimizer error',maxmin,'sample roots',rows)
ctrl=[]; nctrl=0; same=0
for L in [6,8,12]:
 for kind in ['uniform','power','random']:
  t={'uniform':np.ones(L),'power':np.arange(1,L+1.)**(-.7),'random':rng.uniform(.3,1.7,L)}[kind]
  grid=np.linspace(0,np.pi/2,301)
  def mat(F,ms):return min(sum(free(L,m,t,F+q) for m in ms) for q in (0,np.pi))
  for ms in [(1,3),(2,4),(1,2)]:
   E=np.array([mat(F,ms) for F in grid]); nctrl+=len(grid)
   for kap in kappa_list:
    V=E+kap*grid**2/2; j=np.argmin(V)
    if ms[0]%2==ms[1]%2:
     assert j==0;same+=1
    else:ctrl.append((L,kind,kap,float(grid[j]),float(V[0]-V[j])))
print('controls',nctrl,'same parity minima',same,'opposite parity mesh results',ctrl)
~~~

RESUME HERE: a single fermionic sector retains zero-ground-flux bound for sign-symmetric native springs; two opposite-parity species evade it in clean fixed-magnitude shared-sign ring, but sampled heterogeneity suppresses effect. Before investing further, determine whether finite elastic adaptation necessarily lifts the clean degeneracy (Peierls distortion) or allows a robust open region of nonzero flux with an independently calibrated stiffness, separating dynamic phase stability from ground-energy comparison. Avoid redundant generic scans; do not claim prime law. No protected workflow, old gate, queue, board or schedule edits. Manager audit pending.
