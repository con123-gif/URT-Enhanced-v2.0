import URTFiniteMeanTrace
import Lean

/-!
RUN123 — generic orbit collision transport, 29 November 2026.
PREPARED Lean, human algebraic proof and executed exact normalization tests.
Credit Alpöge, Sernau, Anthropic collaborators and Claude for the upstream.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
7cf933971cff3eb7d48a6923e7741ccce16db415, ledger B2/B3/V1,
AGENTS, SWARM, HANDOFF, EXPANSION, five mandatory lightning notes,
continuity/state/protocol openings and latest CI consulted.
Baseline 46167991747 pick/run/record all success on this run's lookup.
RUN122 note 4ded6f8017e10810aa92bcf3cb5640cabd17ddc5;
accepted RUN121 module blob 2ff16cc7e74c3e892a548795b529c4a3de3b02a1,
run 46222270569. Do not reopen that conditional trace.
Source target New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444,
re_trace_besselS_le 38–100, and its same-section hNorm in RUN121.

Dynamic search: (A) prove a complex Hilbert projector, including
self-adjointness and idempotence; (B) directly count the double average;
(C) replace the group with a free orbit action. C is invalid: matrix
conjugation has stabilizers, even the identity matrix has the entire
group. B succeeds by one permutation of the group sum and one
permutation of the carrier sum, so recompute resistance: separate
all normalization, complex conjugation and trace pairing from the
core finite bilinear identity, which holds even over a commutative
semiring. Merge the phase and indicator proofs into one transport
lemma using the same group but possibly different carriers.
No Fourier transform, inverse cardinality, freeness, orbit size, or
character assumptions are needed in the core. No general O(N) proof
discovery claim and no dependency retirement.

Human derivation: let Mv(x)=sum_g v(g*x) for a left action.
Mv(k*x)=Mv(x) since g -> g*k permutes G. Then
  sum_x Mu(x)Mv(x)
   = sum_k sum_x u(k*x)Mv(x)
   = sum_k sum_x u(x)Mv(x)
   = |G| sum_h sum_x u(x)v(h*x).
The second equality uses x -> k*x, a bijection regardless of stabilizers.
If every pairwise correlation of (u,v) equals c times the correlation
of (a,b) on a second G-set, their unnormalized orbit-sum products obey
the same equality. This is the exact finite transport needed for
RUN122. Over C set u=conj f, v=f and a=b=1_K, c=q^(2d-N) (rational
power with integer exponent). Conjugation commutes with finite sums.
Divide both sides by |G|^2, nonzero in C since G contains 1, obtaining
||Pf||^2 = c ||P1_K||^2 without proving a projection theorem.
For the actual W=Mat_n(F), X=Y=W and action by conjugation, g*x is
g x g^-1; RUN122 uses its inverse in the correlation but replacing
g by g^-1 preserves the same per-g premise. The pointwise affine
compatibility lemma (122.1) is still a separate native obligation.
Transport from W to GL uses nilpotent support as in RUN122.
Do not treat this generic transport as a proof of hNorm.

Executed Python stdlib exact integer/rational regression, /tmp/run123.py,
SHA256 ca2ae6b1050066b77e4d317acefb02288b0cbfa26052280b100f06d79243c490.
25 finite S_n-set configurations n=1..5: all subsets and each fixed
cardinality; 4 independent signed pairs each. 100 exact comparisons,
84 cases refute omission of the cardinality factor. Nonfree and
nonfaithful actions included; empty carrier and singleton controls.
This tests the new generic action identity, not the old matrix regressions.
No local lean or lake executable found; no Lean execution claimed.

Reproduce with Python:
```python
from itertools import permutations
from fractions import Fraction
from random import Random
rng=Random(123)
checks=bad=0
cases=[]
for n in range(1,6):
 G=list(permutations(range(n)))
 for size in [None,*range(n+1)]:
  X=[x for x in range(1<<n) if size is None or x.bit_count()==size]
  def act(g,x):return sum(1<<g[i] for i in range(n) if x>>i&1)
  table=[[act(g,x) for x in X] for g in G]
  for _ in range(4):
   u={x:rng.randrange(-7,8) for x in X};v={x:rng.randrange(-7,8) for x in X}
   Pu=[sum(u[row[j]] for row in table) for j,x in enumerate(X)]
   Pv=[sum(v[row[j]] for row in table) for j,x in enumerate(X)]
   lhs=sum(a*b for a,b in zip(Pu,Pv))
   rhs=sum(u[x]*v[row[j]] for row in table for j,x in enumerate(X))
   assert lhs==len(G)*rhs
   assert Fraction(lhs,len(G)**2)==Fraction(rhs,len(G))
   checks+=1
   if lhs!=rhs:bad+=1
  cases.append((n,size,len(G),len(X)))
assert sum([])==0
assert 6**2==6*6 and 6**2!=6
assert (len(cases),checks,bad)==(25,100,84)
```
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset

namespace Filling

/-- Unnormalized orbit sums: valid for arbitrary finite left actions,
including nonfree and nonfaithful actions. -/
lemma urt_orbit_sum_corr {G X R : Type*} [Group G] [Fintype G]
    [Fintype X] [MulAction G X] [CommSemiring R] (u v : X → R) :
    (∑ x, (∑ k : G, u (k • x)) * (∑ h : G, v (h • x))) =
      (Fintype.card G : R) * ∑ h : G, ∑ x, u x * v (h • x) := by
  classical
  let V : X → R := fun x ↦ ∑ h : G, v (h • x)
  have hV (k : G) (x : X) : V (k • x) = V x := by
    let e : G ≃ G :=
      { toFun := fun h ↦ h * k
        invFun := fun h ↦ h * k⁻¹
        left_inv := by intro h; simp [mul_assoc]
        right_inv := by intro h; simp [mul_assoc] }
    change (∑ h : G, v (h • (k • x))) = ∑ h : G, v (h • x)
    refine Fintype.sum_equiv e _ _ (fun h ↦ ?_)
    change v (h • (k • x)) = v ((h * k) • x)
    rw [mul_smul]
  have hshift (k : G) :
      (∑ x, u (k • x) * V x) = ∑ x, u x * V x := by
    let e : X ≃ X :=
      { toFun := fun x ↦ k • x
        invFun := fun x ↦ k⁻¹ • x
        left_inv := by intro x; simp
        right_inv := by intro x; simp }
    refine Fintype.sum_equiv e _ _ (fun x ↦ ?_)
    change u (k • x) * V x = u (k • x) * V (k • x)
    rw [hV]
  have hlast : (∑ x, u x * V x) =
      ∑ h : G, ∑ x, u x * v (h • x) := by
    simp only [V, Finset.mul_sum]
    exact Finset.sum_comm
  calc
    _ = ∑ x, ∑ k : G, u (k • x) * V x := by
      simp only [V, Finset.sum_mul]
    _ = ∑ k : G, ∑ x, u (k • x) * V x := Finset.sum_comm
    _ = ∑ _k : G, ∑ x, u x * V x := by
      exact Finset.sum_congr rfl (fun k _ ↦ hshift k)
    _ = (Fintype.card G : R) * ∑ x, u x * V x := by
      simp [nsmul_eq_mul]
    _ = _ := by rw [hlast]

/-- Transfer a termwise correlation identity to orbit-sum products.
No normalization or complex-specific lemma enters this proof. -/
lemma urt_orbit_collision_transport {G X Y R : Type*} [Group G]
    [Fintype G] [Fintype X] [Fintype Y] [MulAction G X]
    [MulAction G Y] [CommSemiring R]
    (u v : X → R) (a b : Y → R) (c : R)
    (h : ∀ g : G, (∑ x, u x * v (g • x)) =
      c * ∑ y, a y * b (g • y)) :
    (∑ x, (∑ k : G, u (k • x)) * (∑ j : G, v (j • x))) =
      c * ∑ y, (∑ k : G, a (k • y)) * (∑ j : G, b (j • y)) := by
  rw [urt_orbit_sum_corr (G := G) u v,
      urt_orbit_sum_corr (G := G) a b]
  simp_rw [h]
  rw [← Finset.mul_sum]
  ring

end Filling

open Lean in
run_cmd do
  let n := ``Filling.urt_orbit_collision_transport
  let a ← getConstInfo n
  let some v := a.value? (allowOpaque := true) | throwError "missing proof"
  unless v.getUsedConstants.contains ``Filling.urt_orbit_sum_corr do
    throwError "URT orbit correlation supplier missing"
  for m in #[n, ``Filling.urt_orbit_sum_corr] do
    let axs ← collectAxioms m
    unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
      throwError "URT orbit transport unexpected axiom {m}"
  logInfo "URT_ORBIT_COLLISION_GUARDS_OK"

#print axioms Filling.urt_orbit_sum_corr
#print axioms Filling.urt_orbit_collision_transport

/- HANDOFF integration/audit: this is a prepared generic proof, not a
native receipt; no source retirement. RESUME HERE: register this
module as the next stage of the accepted RUN121 authenticated shared
runner, compile both declarations and inspect their axiom/guard output.
Then the sole next mathematical bridge is RUN122.1 character sum and
affine intersection cardinality at the exact trace pairing. -/
