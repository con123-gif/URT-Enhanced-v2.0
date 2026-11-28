import New.Filling.Moments

/-!
# RUN107 — replace the family of fixing-set energy estimates by one weighted budget
28 November 2026. SOURCE-MATCHED CONDITIONAL derivation; executable scalar
certificate PREPARED, not compiled. Credit Alpöge, Sernau, Anthropic
collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION, RUN106 and recent peer commits.
Prior art: integration 10d0bbef (maximum over fixed masks), 8e91cbf3
and 157aec2c (conditioned slack, reduced local floor); RUN106 faeb21547663669f8785ad152c8431699c21dd9f
(average over directions and maximum over prefixes). Do not redo them.
New step: eliminate the pointwise-in-label AND pointwise-in-depth arithmetic
budget from that latter argument. Replace both by ONE native energy functional.

## Exact source/caller
New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444
sum_le_of_positive_type, energy_fixingSet_le, Fits.exists_translate_finrank_comap_le.
New/Filling/CrudeBoundDefs.lean 0ba0d2532b14c414b9032466b79e10d4d60c3d18:
fixingSet(A,D) requires all the prescribed vector fixers AND
(A=univ OR some chosen place has all leading minors nonzero).
New/Filling/SchurTest.lean bcb1fd28783bdeb4d0e3c7d83559d0ef99cecdea:
energy(Amp,Omega)=sum_c sum_c' sum_(s in Omega) ||Amp(c,s,c')||² / nu².
Therefore EXACTLY energy(Amp,Omega)=sum_(s in Omega) e(s) with
e(s)=energy(Amp,{s}), Amp=S.amplitudeSum .univ, nu=S.unipCovolume.
Do not insert another factor of nu, group order, or label count.
OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6 supplies
card_mul_sum_det_le. RUN106 supplies the averaged refinement conditional
on its verified-in-mathematics Fourier/tensor and prefix embedding steps;
its new Lean replay remains outstanding.

## One weighted energy criterion
Retain all original nonnegative positive-type Gram, support, and scale
premises. Write A0 for the initial mask, a=|A0|, and I(s) for its
prescribed simultaneous fixer indicator. Enumerate unused places
w_0,...,w_(f-1) without repetition; the order may be arbitrary but fixed.
Let H(s) be the GLOBAL good indicator (exists place with all minors
nonzero). It is independent of j and not the indicator of goodness
at just the newly selected place. Let p_j(s) be RUN106's fraction
of ordinary/dual nonzero full-frame vectors fixed at w_j,
i.e. (q^d0+q^d1-2)/(2(q^n-1)). Put
  P_0(s)=1, P_(j+1)(s)=P_j(s) p_j(s),
  T_j(s)=Theta(s) P_j(s), M_j=sum_s T_j(s).
These are nonnegative positive-type functions: each p is the uniform
convex mean of actual subgroup indicators, Gram-realized by orbit
vectors, and products by tensoring. No independence of group components
or distribution of s is assumed. Independence in expanding the product
means only that all tuples of labels are averaged with product weights.

Let
  E_j=sum_s e(s) I(s) P_j(s) H(s) (j<f),
  E_f=sum_s e(s) I(s) P_f(s).
By exact finite expansion, E_j is the uniform mean of native
energy(fixingSet(A_j,D)) over all new prefix labels with the initial
D unchanged; E_f is the corresponding mean at the full mask.
Proof: expand P_j as sum of the product indicators divided by the
product of their finite label counts and interchange finite sums.
The H factor is present exactly at proper masks, absent at full mask.
Original domination hB on singletons implies Theta(s)<=e(s).
On support I(s)=1. Hence good mass of T_j <= E_j, and M_f<=E_f.

RUN106 gives for selected place w_j, with local q,n,r,
  mass_(T_j)(bad at w_j) <= c_j M_j + K_j M_(j+1),
  c_j=2n/q, K_j=n q^(r/2)(q^n-1)/q.
On H=0 that place necessarily has a bad leading minor. Thus for j<f
  d_j M_j <= E_j + K_j M_(j+1), d_j=1-c_j>0.
These constants need not be made uniform. Define
  W_0=1, W_(j+1)=W_j K_j/d_j.
Multiply each recurrence by W_j/d_j and sum. The intermediate masses
cancel EXACTLY, with no maximum or scalar norm inequality:
  M_0 <= sum_(j<f) W_j E_j/d_j + W_f E_f
      = sum_s e(s) I(s) [ H(s) sum_(j<f) W_j P_j(s)/d_j
                          + W_f P_f(s) ].                 (WE)
The proof also covers f=0 (empty sum, W_f=P_f=1, no H).
In particular the RHS of (WE) <= (1+9/b^4) mainEnergy b^(-6ka)
is ONE sufficient arithmetic premise for the exact original moment
conclusion. At a=0 the factor b^(-6ka) is 1. This is not a restatement
of RH: the weighted functional is an explicit nonnegative finite sum
in the actual amplitude energy and fixed-vector counts.

## Compare to the original premise and preserve every obligation
Original uniform energy_fixingSet_le yields E_j<=C h^(a+j),
C=(1-delta)(1+9delta) mainEnergy, delta=b^-4, h=b^(-6k).
RUN106 native scale bounds c_j+K_j h<=delta imply
  (1-delta)/d_j + K_j h/d_j <= 1.
Backward induction from E_f gives M_j<=C h^(a+j)/(1-delta);
alternatively the scalar RHS of (WE) itself has that bound.
Thus existing source implies (WE)'s sufficient premise; no stronger
assumption introduced. Conversely a single aggregate bound does not
in general force each E_j to satisfy its separate uniform bound.
Example scalar d=.99,K=.25, h=.1, target=100, C=90:
E0=90,E1=20>9, but (90+.25*20)/.99<100. This is a strictness
example for the scalar interface, not a claim that these values arise
from admissible arithmetic data. The full-mask terminal term is
essential: d=1,K=1/4,E0=0,M1=E1=4,M0=1 satisfies recurrence
but the proper-prefix sum alone is zero.

Potential arithmetic benefit: estimate the positive weighted functional
directly, without sharp energy for each label or each depth. It is
not enough to bound just the good-cell energy, nor can the full-mask
term be discarded. We have NOT proved the new aggregate arithmetic
estimate without the native supplier, so no B3 closure. Neither
RUN106 native certificate nor the new weighted caller has yet compiled.
No original/reduced graph or axiom acceptance for these files. The
existing accepted restricted-depth local replay is distinct. Actual
peer shared import-closure job status path returned 404 this run;
no new native verdict inferred. Local lean/lake absent. Do not start
a duplicate cold build; use the authenticated Moments cache.
No native rh_scan/prune/reduce/auto/frontier available locally.
Preserve all original and alternative arithmetic suppliers/graphs.
No URT advantage claimed.

## Executed checks
CPython Fraction exact finite model GL(2,F2)^2, two places, both native
action types with identity Gram frame and all initial labels at each
depth. 94 assertions compare explicit label averages and the single
pointwise weighted energy, including full mask and f=0. 54 exact
nonconstant-coefficient recurrence cases (depth 0..5), two controls
above. These are finite algebra checks, not the arithmetic estimate
or native Lean execution. Reproduction below.

RESUME HERE: in the existing authenticated Moments cache, compile
RUN106_SUMMED_SINGULAR_MINORS first, then this scalar certificate;
instantiate the telescoping theorem at the actual averaged prefix
energies and audit the original/reduced moment callers, retaining
the original fixing-set supplier unless (WE) is independently proved.
HANDOFF Landau / integration / audit. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
open Finset

namespace RHPositivityRun107

/-- Exact cancellation of all intermediate prefix masses. -/
theorem telescope (m g w : ℕ → ℝ) (n : ℕ)
    (h : ∀ j < n, w j * m j ≤ w j * g j + w (j+1) * m (j+1)) :
    w 0 * m 0 ≤ (∑ j ∈ range n, w j * g j) + w n * m n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hp := ih (fun j hj => h j (Nat.lt_succ_of_lt hj))
    have hn := h n (Nat.lt_succ_self n)
    rw [sum_range_succ]
    linarith

/-- Variable-coefficient form; the multiplicative weight recursion is
the only normalization needed. No positivity assumption on m or e
is needed for this algebraic step. -/
theorem weighted_budget (m e d K w : ℕ → ℝ) (n : ℕ)
    (h0 : w 0 = 1) (hd : ∀ j < n, 0 < d j)
    (hw : ∀ j < n, 0 ≤ w j)
    (hstep : ∀ j < n, d j * m j ≤ e j + K j * m (j+1))
    (hW : ∀ j < n, w (j+1) = w j * K j / d j)
    (htail : m n ≤ e n) (hwn : 0 ≤ w n) :
    m 0 ≤ (∑ j ∈ range n, w j * (e j / d j)) + w n * e n := by
  have h : ∀ j < n, w j * m j ≤
      w j * (e j / d j) + w (j+1) * m (j+1) := by
    intro j hj
    have hm := mul_le_mul_of_nonneg_left (hstep j hj)
      (div_nonneg (hw j hj) (hd j hj).le)
    rw [hW j hj]
    convert hm using 1 <;> field_simp [(hd j hj).ne'] <;> ring
  have h' := telescope m (fun j => e j / d j) w n h
  rw [h0, one_mul] at h'
  exact h'.trans (add_le_add_left (mul_le_mul_of_nonneg_left htail hwn) _)

end RHPositivityRun107

#print axioms RHPositivityRun107.telescope
#print axioms RHPositivityRun107.weighted_budget

/-
PYTHON_BEGIN
from fractions import Fraction as Q
from itertools import product
from functools import reduce
q=2
V=[v for v in product(range(q),repeat=2) if any(v)]
G=[a for a in product(range(q),repeat=4) if (a[0]*a[3]-a[1]*a[2])%q]
def mv(a,v):return ((a[0]*v[0]+a[1]*v[1])%q,(a[2]*v[0]+a[3]*v[1])%q)
def it(a):return (a[3],-a[2]%q,-a[1]%q,a[0])
L=list(product((0,1),V)); S=list(product(G,repeat=2))
def fixes(g,l):return mv(it(g) if l[0] else g,l[1])==l[1]
def p(g):return Q(sum(fixes(g,l) for l in L),len(L))
def good(s):return any(g[0] for g in s)
def energy(s):return Q(1+G.index(s[0])+2*G.index(s[1]),7)
checks=0
for a in range(3):
 for start in product(L,repeat=a):
  f=2-a; es=[]
  for j in range(f+1):
   avg=Q(0)
   for tail in product(L,repeat=j):
    avg+=sum(energy(s) for s in S if all(fixes(s[i],l) for i,l in enumerate(start+tail)) and (j==f or good(s)))
   avg/=len(L)**j
   direct=sum(energy(s)*reduce(lambda x,g:x*p(g),s[a:a+j],Q(1)) for s in S if all(fixes(s[i],l) for i,l in enumerate(start)) and (j==f or good(s)))
   assert avg==direct;checks+=1;es.append(avg)
  c=Q(1,5);K=Q(2,3);d=1-c;w=Q(1);m=Q(0)
  for j,e in enumerate(es):m+=w*e/(d if j<f else 1);w*=K/d
  direct=Q(0)
  for s in S:
   if not all(fixes(s[i],l) for i,l in enumerate(start)):continue
   W=Q(0);P=Q(1);w=Q(1)
   for j in range(f):
    W+=w*P*int(good(s))/d;P*=p(s[a+j]);w*=K/d
   W+=w*P;direct+=energy(s)*W
  assert m==direct;checks+=1
nrec=0
for f in range(6):
 for seed in range(9):
  ds=[Q(2+(j+seed)%3,5) for j in range(f)];ks=[Q(1+(2*j+seed)%4,7) for j in range(f)];es=[Q(j+seed+1,3) for j in range(f+1)];M=es[-1]
  for j in reversed(range(f)): M=(es[j]+ks[j]*M)/ds[j]
  W=Q(1);rhs=Q(0)
  for j in range(f):rhs+=W*es[j]/ds[j];W*=ks[j]/ds[j]
  assert M==rhs+W*es[-1];nrec+=1
assert (Q(90)/Q(99,100)+Q(1,4)/Q(99,100)*20)<=100 and 20>9
assert Q(1,4)*4==1
print('finite GL mask/weighted-energy identities',checks,'recurrence identities',nrec,'negative/strictness controls',2)
PYTHON_END
-/
