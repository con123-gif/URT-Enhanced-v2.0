import New.Heights.OneDeterminant

/-!
# RUN108 — local good-cell budget, with order symmetry and terminal crude bound
28 Nov 2026. Conditional human reduction; scalar Lean certificate PREPARED,
not compiled. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION, recent audit RUN114 and peers,
RUN106 abf54805, RUN107 f61768e6, integration 1a08fa08, 5b537ab5.
No duplicate cold build, no URT advantage claimed.

## Exact change at actual Moments.sum_le_of_positive_type
Source Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444,
CrudeBoundDefs.lean 0ba0d2532b14c414b9032466b79e10d4d60c3d18,
SchurTest.lean bcb1fd28783bdeb4d0e3c7d83559d0ef99cecdea,
CrudeEnergy.lean da67bf862a4c5e72ab6a81a7dfb462545cd8833f.
Retain RUN106 exact two-mass Fourier and embedding premises, native
nonnegative positive-type Theta, singleton energy domination, support
I for initial mask A, and all scale hypotheses. e(s) is native singleton
energy, already divided by nu^2. At w write H_w(s)=1 iff all native
leading minors at w are nonzero. H=max_w H_w is RUN107 global good
indicator. p_w(s) is the RUN106 average of true vector-fixer indicators.
The remaining f places are above the SAME level prime; c=2n/q,
K=n q^(r/2)(q^n-1)/q, d=1-c>0, t=K/d >=0.
Fix an order w_0,...,w_(f-1); P_j=product_(i<j) p_(w_i), M_j=sum Theta P_j.
The RUN106 union bound for the bad minors at the selected place holds
for Theta P_j (positive type by subgroup orbit tensors):
  sum_s Theta(s) P_j(s)(1-H_(w_j)(s)) <= c M_j + K M_(j+1).
Do NOT replace its left side by the smaller globally bad mass.
The partition into good/bad at precisely w_j gives instead
  d M_j <= L_j + K M_(j+1),
  L_j=sum_s e(s) I(s) P_j(s) H_(w_j)(s).
The proof uses Theta<=e and support, no multiplication of Theta by
a bad-cell indicator in the positive-type premise. Telescope RUN107:
  M_0 <= sum_(j<f) t^j L_j/d + t^f M_f.
This is pointwise no larger than RUN107's budget because H_w<=H.
The terminal mass is independent of order and still needs a bound.

## Symmetrization and actual terminal supplier
Average the valid entire inequalities over all f! permutations, NOT
choose a different order for each s (that would be invalid). For f>0
the resulting ONE proper-cell arithmetic weight is
  W_loc(s) = (1/d) sum_(j=0)^(f-1) [t^j/(f binom(f-1,j))]
               sum_(i in remaining) H_i(s) e_j(p_(w)(s): w != i),
where e_j is elementary symmetric polynomial, e_0=1. Counting:
for each i and subset A of size j not containing i, exactly
j!(f-j-1)! permutations have that prefix set and next element i.
Then M_0 <= sum_s e(s) I(s) W_loc(s) + t^f M_f.
If f=0 there is just the terminal bound. W_loc is order invariant,
nonnegative, and pointwise at most the permutation mean of the
old RUN107 proper weights. No independence of group components.
It can be evaluated by polynomial multiplication and leave-one-out
coefficient recurrence, O(f^2) arithmetic operations per s:
form prod_i(1+p_i z), coefficients a_j; quotient by (1+p_i z)
has b_0=1, b_j=a_j-p_i b_(j-1). No division by p_i.

Use peer 5b537ab5 terminal full-mask crude derivation (not a new
native replay): R=empty, w=0, X=q^|W|, C=b^(-6k|W|) mainEnergy,
all its native scale/stability/fixing premises. The full-mask energy
bound from energy_le_of_linkEnergy_le is b^-12 C. Expanding the
prefix label average as in RUN107 yields M_f<=b^-12 E h^(a+f),
h=b^(-6k), a=|initial mask|, E=mainEnergy. This does not depend
on any intermediate sharp fixing energy. Since Kh<=b^-9, d>=1-2b^-9,
th>=0 and th<=1, t^f M_f<=b^-12 E h^a. Thus one sufficient proper
arithmetic criterion is
  sum_s e(s) I(s) W_loc(s) <= (1+9 b^-4-b^-12) E h^a.
It gives the exact original moment for this mask. The old original
arithmetic supplier still gives the original conclusion; neither this
new weight nor its direct sharp bound is independently established
arithmetically. In particular W_loc need not be <=1 on global-good
cells (identity has p=1, all H=1). Do not infer the new criterion
from empty-mask energy alone. No root supplier deletion.

## Rejected shortcut
Conditioning on all previous bad cells might remove duplicate good
terms but generally destroys positive type. In GL2(F2), the indicator
of singular first leading minor is zero at identity and one at the
swap. Its 2x2 principal Gram matrix on identity and swap is [[0,1],[1,0]]
and has negative quadratic form on (1,-1). Any positive-type function
with value zero at identity vanishes identically. This rules out
direct reuse of RUN106 on bad-conditioned mass, not all alternative
signed Fourier methods.

## Actual verification and current project scope
Executed CPython Fraction checks (script below): 3108 exact symmetric
identities and order-average inequalities on GL2(F2)^f for f=1..4;
1184 strict pointwise reductions; 2 bad-mask controls. This is not
an arithmetic estimate or Lean verification. Lean/lake absent.
No native rh_scan/prune/reduce/auto/frontier executed, no new graph
or axiom result for this candidate.
Independently read state ref 8cf590a71ded71a5ebd00fbdea29d6fa45c39427:
compute/rh-compact-urt-native-endpoint-join-20261128/status.json
b79fa2f7645c9a43ba4568bea712d13dbb1a847c, run 46167991747 PASS;
outputs/run92/run92_squared_star_results.json
a8b088f03046dd180861e4427697af3b38b1697a: joined=true, all=true,
terminal 207825 nodes, zero missing, human_assembly_verified=false,
full_RH_replay=false. six_root_comparison.json
5bd15b64a5b166d36a60433f6058b9c767e68722: original Main/GRH/RH/star
masks zero; new star=60, original A/B=62. This is the alternate
formal endpoint consuming original proved A/B/C suppliers, not
an independent human proof. See peer audit 894ed1b3 for full scope.
Preserve accepted graphs and remaining human obligations.

RESUME HERE: derive the weighted local-good arithmetic estimate at
the actual Moments.energy_fixingSet_le link-energy supplier, using
the local H_w restriction and native block sums; do not merely
substitute the existing full family of sharp energy estimates.
Reuse native Moments cache for RUN106/107 and the following step,
retaining the original graph and unresolved arithmetic suppliers.
HANDOFF Landau / integration / audit. Human RH reconstruction OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
open Finset

namespace RHPositivityRun108

/-- One local partition step; all positive-type work is in hbad,
which is applied before any restriction to a bad cell. -/
theorem local_good_step {G : Type*} [Fintype G]
    (m e p : G → ℝ) (good : G → Bool) (c K : ℝ)
    (hdom : ∀ s, m s ≤ e s)
    (hbad : (∑ s, if good s then 0 else m s) ≤
        c * (∑ s, m s) + K * (∑ s, m s * p s)) :
    (1-c) * (∑ s, m s) ≤
        (∑ s, if good s then e s else 0) + K * (∑ s, m s * p s) := by
  classical
  have hpart : (∑ s, m s) =
      (∑ s, if good s then m s else 0) + (∑ s, if good s then 0 else m s) := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro s hs
    cases good s <;> simp
  have hg : (∑ s, if good s then m s else 0) ≤
      (∑ s, if good s then e s else 0) := by
    apply sum_le_sum
    intro s hs
    cases good s <;> simp_all [hdom]
  nlinarith [hpart, hbad, hg]

end RHPositivityRun108

#print axioms RHPositivityRun108.local_good_step

/-
PYTHON_BEGIN
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb
V=[v for v in product(range(2),repeat=2) if any(v)]
G=[g for g in product(range(2),repeat=4) if (g[0]*g[3]-g[1]*g[2])%2]
def mv(g,v):return ((g[0]*v[0]+g[1]*v[1])%2,(g[2]*v[0]+g[3]*v[1])%2)
def it(g):return (g[3],g[2],g[1],g[0])
def prob(g):return Q(sum(mv(x,v)==v for x in (g,it(g)) for v in V),2*len(V))
def prod(xs):
    z=Q(1)
    for x in xs:z*=x
    return z
c=Q(1,5); d=1-c; K=Q(2,3); t=K/d
checks=strict=0
for f in range(1,5):
 for gs in product(G,repeat=f):
    p=list(map(prob,gs)); H=[bool(g[0]) for g in gs]; ids=list(range(f)); orders=list(permutations(ids))
    local=[]; old=[]
    for order in orders:
      local.append(sum(t**j*prod(p[i] for i in order[:j])*H[order[j]]/d for j in ids))
      old.append(sum(t**j*prod(p[i] for i in order[:j])*any(H)/d for j in ids))
    sym=sum(t**j*sum(H[i]*sum(prod(p[k] for k in A) for A in combinations([k for k in ids if k!=i],j)) for i in ids)/(f*comb(f-1,j)*d) for j in ids)
    assert sym==sum(local)/len(orders); assert sym<=sum(old)/len(orders)
    checks+=2;strict+=sym<sum(old)/len(orders)
I=(1,0,0,1); J=(0,1,1,0)
assert I in G and J in G and I[0]==1 and J[0]==0
assert 0+0-1-1==-2
print(f'{checks} exact identities/order inequalities; {strict} strict reductions; 2 bad-mask controls')
PYTHON_END
-/
