import New.TwistedHecke.ElementaryDivisors

/-!
# RUN111 prime — rectangular transverse pairing, sharper determinant witness
28 November 2026. Human source-linked derivation; Lean helper PREPARED,
not compiled. Credit Alpöge, Sernau, Claude and collaborators.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read mission c894234c49cf82dac100631755fe71fc01127a7b, live spine
506b7eff35b209c869626443c054e635c799a3d9, ledger
e517e448ae42f472c3aded1033299db1d18fba82, all five 28-Nov URT
checkpoints, SWARM/HANDOFF/EXPANSION/AGENTS. Latest peers 2faea8c8
(DVR orbit), 84faab06 (C relative height), f3d7dfbe (shared replay)
are different tasks. Searches "of_pairing", "pairing Smith" returned
no matching commit; older Hecke pairing RUN69 concerns transfer.

Retain native terminal baseline 46167991747: retrieved immutable
state commit 8cf590a71ded71a5ebd00fbdea29d6fa45c39427 audit-5.json,
blob d37774def985d483a16867f2a034044b61da829c: 207825 nodes,
8747620 edges, zero missing, three standard axioms, no nonstandard
axioms/sorryAx/unsafe/partial. This is the accepted native alternate
endpoint using original deep suppliers, not the human reconstruction.

Actual A1 path (all source files retrieved at compact pin):
* New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547:
  exists_indexDvd_Bmu_divisible -> hasType_prod_markOperator_pow.
* New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8:
  IsMarked.hasType_markOperator -> Columns.hasType_markOperator.
* New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48:
  constructs actual frame, calls T.hasType_twisted_hecke.
* New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307:
  hasType_twisted_hecke calls of_pairing, exists_depth_factorization
  (twice), exists_projector, and the two counting estimates.
* New/Core/ModuleIndex.lean 214cc116f97852925f444db42bfa36cf563af508:
  IndexDvd.of_det_dvd consumes a square matrix determinant divisor
  and image inclusion, not merely a numerical index.

## Exact pairing replacement (human proof)

Use all the original of_pairing hypotheses, plus a != 0, w != 0.
These extra guards hold at the actual hasType_twisted_hecke caller:
a is a power of T.w, w is the nonunit T.w (w_sq, w_ne_zero).
Let O be the native valuation domain, m its maximal ideal, k its
residue field. Let J = X × (ZMod N → Monomials (Fin k) n) be the
ambient row index of native Q, and E its column index, d = #E.
Write Q,M : O^E -> O^J, R : O^J -> O^E, beta : O^J -> O^E.
RQ=1, beta M = a I mod aw. For any u,v,F with
Qu - Mv = aw F, each block F(x,.) satisfies the native translatesIn
condition modulo m. Let D be the dimension of the corresponding
residue-field subspace of X-indexed functions in of_pairing.
No change to the block conditions, T, G, B, n or residue ring.

Branch A: using beta M alone is invalid. Q=(1,0)^T, R=(1,0),
M=(0,1)^T, beta=(0,a) yields beta M=a but beta Q=0; for a=p,
z=p^3 over Z_p the index is p^3, not p. The collision-space
hypothesis is essential. Retain it.

Branch B: use only the transverse rectangle C=(I-QR)M, rather
than the original ambient square (QR M-M)R. RC=0. Take rectangular
Smith bases v_i of O^E and u_i in an ambient basis, so
C v_i = t_i u_i for nonzero diagonal entries t_i, and 0 for
remaining indices. For nonzero t_i, R u_i=0 by domain cancellation.
The context is the SAME Q,M,R,beta as at the caller. In particular
no independent choice of new pairing maps or weights.

Define good i by beta C v_i in a*m O^E (componentwise). This
includes zero t_i and any t_i=a*c_i with c_i in m, since beta
is integral. Hence each bad index has nonzero t_i dividing a
by the valuation-domain total divisibility relation. In particular
t_i divides aw. Put l=#bad, 0<=l<=d.

For every original Q basis vector q_j, take u=aw e_j, v=0:
the native collision implication places q_j in the residue
condition. For every bad i take v=(aw/t_i)v_i, u=RMv:
Qu-Mv=-C v=-aw u_i. Thus -u_i is in the SAME condition.
Their reductions are jointly independent: apply R modulo m
to a dependence to kill all u_i and recover the Q coefficients;
then use independence of the ambient Smith basis u_i. Equivalently
the explicit left inverse is R together with the bad coordinates
of U^{-1}(I-QR), where U is the ambient Smith basis matrix.
The native card_le_finrank_translatesIn applies to this augmented
frame (Q columns plus bad u_i). Consequently d+l<=D, exactly
the original of_pairing dimension premise, and no larger D used.

For good i, the identity BEFORE any norms is
 beta Q RM v_i = beta M v_i - beta C v_i
               = a(v_i+e_i), e_i in m O^E.
Let H=im(beta Q)+z O^E. Thus a(v_i+e_i) lies in H for all good i;
z v_i lies in H for bad i. The normalized columns (v_i+e_i on
good, v_i on bad) form a matrix with unit determinant, since mod m
they equal the invertible domain Smith basis. The unnormalized
columns give a square witness with determinant associated to
 a^(d-l) z^l.
Apply the actual IndexDvd.of_det_dvd to the image inclusion H.
This gives IndexDvd top H (a^(d-l)*z^l), stronger than the
original a^d*z^l. It implies the exact old bound by divisibility
(and the same dimension estimate) without any new assumption at
the actual caller. No standalone numerical index argument.

Branch C after this success: compare a and z using total
divisibility. If z divides a, simply take z times every basis
column. If a divides z, retain the mixed determinant. In valuation
notation over any rank-one valuation domain the common result is
 v(det witness) = (d-l)*min(v(a),v(z)) + l*v(z).
The divisibility formulation works without rank-one/discrete
assumptions. If z=0 choose the a-divides-z branch; no finite
valuation claim in that case. At the actual caller z=T.p^m !=0.

## Dynamic state and scope
Branch A rejected (counterexample); B opens after keeping collision
condition, reducing Smith input from J×J to J×E. Once Smith data
are available, the initial bad count (#nonzero t_i dividing aw)
can be reduced to #nonzero t_i dividing a, then recomputed from
actual beta C v_i / a modulo m. The resistance is the remaining
dimension charge l and determinant exponent, conditional on SAME
frame and same residue space. Branch C recomputes the exponent
using z. Equivalent scalar costs can be merged only at this
determinant bound, not as identities of different operators.
This retains the original deep projector and counting assumptions.
Rectangular Smith and residue arithmetic still have a cost; no
general O(N) discovery or matrix algorithm claim. No actual root
deletion until full replacement and constructor-inclusive audit.

## Reproducible executed exact finite arithmetic regression
Connector JS BigInt, no random inputs. For each p=2,3,5; A=1..3;
W=1,2; S=0..5; i,j,k=0..5 use d=3, a=p^A,w=p^W,z=p^S,
t_h=p^e_h except e_h=5 encodes zero, e=(i,j,k).
Q=[I;0], R=[I,0], V=[[1,1,2],[0,1,1],[0,0,1]],
Vinv=[[1,-1,-1],[0,1,-1],[0,0,1]].
Let q_h be true iff e_h=5 or e_h>A or (i+j+k+h)%3=0.
M=[diag(q);diag(t)] Vinv.
beta=V [diag(a*q),diag((1-q)*a/t)] + aw K,
where division is only evaluated for q=false and K_hb=(h+b)%3-1.
Compute C=(I-QR)M; good iff every entry of beta C V column
is divisible by a*p. Check beta M-aI divisible by aw, bad
count <= count(t!=0,t|a) <= count(t!=0,t|aw), each bad collision
exactly -aw times its lower ambient basis column, normalized
good columns beta Q RM v_i/a integral and normalized full
matrix determinant prime to p. Choose mixed witness columns
beta Q RM v_i for good and A<=S, otherwise z v_i; check exact
det valuation min(A,S)*(3-l)+S*l using BigInt determinant.
Executed 23,328 configurations, no mismatch; 12,024 strict
cutoff improvements (t|a versus t|aw); 11,664 further strict
improvements from actual beta column criterion relative to t|a.
Also 1,080 diagonal sharp-bound configurations p=2,3,5;
d=1..5,l=0..d,A=1..3,S=0..5: product of individual capped
diagonal elementary divisors equals stated exponent. These are
constructed models, not actual native Hecke matrices.
General result follows from the proof, not finite tests.

Local lean/lake absent (command -v returned no paths).
No native rh_scan/rh_prune/rh_reduce/rh_auto/frontier executed,
no new kernel evidence. The helper below isolates the actual
IndexDvd determinant bridge; the rectangular Smith adaptation
and full original-statement bridge are not yet formalized.
Preserve previous full-mark and partial-mark routes, graph, axioms
and all live obligations.

RESUME HERE: in the authenticated shared ElementaryDivisors
workspace implement the rectangular Smith/frame construction
above as a replacement for TwistingData.of_pairing with actual
a,w nonzero guards; use the determinant helper, check original
caller type, and compare constructor-inclusive graphs. Request
theta/kernel independent audit. Do not rebuild cold or retire
original of_pairing until replacement passes.
-/

open Matrix Submodule

theorem run111_pairing_index_scaled_basis
    {O E : Type*} [CommRing O] [IsDomain O] [ValuationRing O] [Fintype E]
    [DecidableEq E] {N : Submodule O (E → O)}
    (U : Matrix E E O) (d : E → O) (hU : IsUnit U.det)
    (hN : Submodule.map (U * Matrix.diagonal d).mulVecLin ⊤ ≤ N) :
    IndexDvd ⊤ N (∏ i, d i) := by
  classical
  apply IndexDvd.of_det_dvd (A := U * Matrix.diagonal d) ?_ hN
  rw [Matrix.det_mul, Matrix.det_diagonal]
  rcases hU with ⟨u, hu⟩
  refine ⟨↑u⁻¹, ?_⟩
  rw [← hu]
  simp [mul_assoc, mul_left_comm, mul_comm]

#print axioms run111_pairing_index_scaled_basis
