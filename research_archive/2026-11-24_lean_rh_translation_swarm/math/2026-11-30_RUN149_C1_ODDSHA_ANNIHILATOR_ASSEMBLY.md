# RUN149 — C1 bounded Stickelberger integer to the actual odd-Sha caller

Date: 2026-11-30  
Lane: MATH translator  
Status: **manuscript-ready caller derivation, conditional on the named Kolyvagin
component theorems; no new Lean replay and no RH closure**

## Exact scope and pins

- Compact source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`,
  Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Actual theorem: `Lib/Cyclotomic/OddSha/OddShaBound.lean`, lines 63–134,
  `exists_length_shaOdd_le`.
- Inputs now independently agreed: RUN147's bounded Stickelberger integer and
  RUN148's normalization/parity/Fourier/integrality audits.  This note begins
  after those results and does not repeat their determinant.
- Direct algebraic length lemma:
  `Lib/General/Algebra/FittingDuality.lean`, lines 147–155.
- Component inputs: `Lib/Cyclotomic/Kolyvagin/ComponentBound.lean`, lines
  362–388.
- The separate `e=0` class-field detector is
  `Lib/ClassField/Global/Avatars.lean`, lines 209–217.

All quantifiers from the caller are retained: `N>=1`; `E` is a CM number field
embedded in `Q(zeta_N)`; `l` is any prime; `O` is any characteristic-zero
`l`-adic discrete valuation ring covered by `PadicIntegerRing`, with the
specified roots of unity; `0<=e<t`; and `n` is arbitrary.

## 1. One integer before all local choices

For each `e` with `0<e<t`, the audited Stickelberger theorem supplies an
integer `X_e != 0`, chosen before `l,O,n` and the character, such that

\[
 X_e\le 2^{(N+e+3)^6},\qquad
 \operatorname{IsStickelbergerBound}(N,e,X_e).                 \tag{1}
\]

Put

\[
 y=N+t+3,\qquad
 Y_e=4\varphi(N)\,(4X_e^2)=16\varphi(N)X_e^2,                 \tag{2}
\]

and choose the caller's single integer

\[
 W=\left(\prod_{0<e<t}Y_e\right)^{y^{20}}h_E,                \tag{3}
\]

where `h_E` is the class number.  Every factor in (3) is nonzero.  Crucially,
`W` is fixed before every prime, coefficient ring, exponent `n`, character,
and detecting family.

The source bound follows without changing constants.  Since
`N+e+3<=y`, (1) gives `X_e<=2^(y^6)`.  Also

\[
 16\varphi(N)\le 2^{2y^6},
 \qquad X_e^2\le2^{2y^6},
 \qquad Y_e\le2^{4y^6}.                                      \tag{4}
\]

There are at most `t-1<=y` indices.  Therefore

\[
 W\le
 \left(2^{4y^6(t-1)}\right)^{y^{20}}h_E
 \le 2^{4y^{27}}h_E,                                         \tag{5}
\]

which is the literal conclusion at lines 69–72.

## 2. The positive-twist annihilator

Fix `0<e<t`, a prime `l`, a permitted ring `O`, and `n`.  For
`x in shaOdd(l,E,O,e,n)`, lines 86–120 construct, for every Dirichlet
character `psi mod N`, a Fourier component

\[
 z_\psi=\sum_{u\in(\mathbf Z/N\mathbf Z)^\times}
   (\operatorname{cyc}^e\psi)(u)\,x(b(u,g)),                  \tag{6}
\]

with the exact source choices `s(u)=S(u)/S(1)` and `b`.  The proof establishes

\[
 z_\psi\in\operatorname{component}(l,e,\psi,n).              \tag{7}
\]

The oddness condition on `x`, the character orthogonality available over
`O`, and both values at `1` and complex conjugation give the reconstruction
implication

\[
 (\forall\psi,\ z_\psi=0)\quad\Longrightarrow\quad
 4\varphi(N)x=0.                                               \tag{8}
\]

The factor is `4*phi(N)`, not `phi(N)` and not `2*phi(N)`; it is the scalar
displayed at source lines 113–120.

Now apply the named component theorem to (7):

\[
 4X_e^2 z_\psi=0\quad\text{for every }\psi.                   \tag{9}
\]

Formation of (6) commutes with scalar multiplication.  Hence the components
of `4X_e^2 x` all vanish, and (8) applied to that scalar multiple yields

\[
 Y_e x=16\varphi(N)X_e^2x=0.                                  \tag{10}
\]

Equation (10) is the exact bounded-integer-to-annihilator passage.  It does
not by itself bound the length: a module killed by one scalar can have
arbitrarily many generators.  The remaining task is to bound the number of
evaluation coordinates.

## 3. One detector lemma, reused in both prime ranges

Let `p_i` (`i` in a finite set of size `c`) detect `shaOdd`: a class vanishing
at every `p_i` is zero.  By (10), `Y_e x(p_i)=0` for every class and every
`i`.  The source lemma `length_le_of_detecting_points` embeds `shaOdd` in the
kernel of the diagonal matrix with diagonal entries `Y_e` and gives

\[
 \operatorname{length}_O(\operatorname{shaOdd})
 \le v_O\!\left(\prod_iY_e\right)
 =v_O(Y_e^c).                                                  \tag{11}
\]

If `c<=y^20`, then `Y_e` divides `A:=prod_(0<j<t)Y_j`, so

\[
 Y_e^c\mid A^{y^{20}}\mid W.                                  \tag{12}
\]

Monotonicity of the additive valuation converts (11)–(12) into

\[
 \operatorname{length}_O(\operatorname{shaOdd})\le v_O(W).    \tag{13}
\]

This explains the otherwise very coarse exponent `y^20`: it is a uniform
upper bound for the number of detecting evaluations, not a second
Stickelberger exponent.

## 4. Why every prime has at most `y^20` evaluations

### Small-prime route

`exists_detecting_points_cocycles` supplies a finite set detecting the whole
Selmer module, hence its `shaOdd` submodule, and proves

\[
 c\le y^{20}\quad\text{whenever}\quad N\le y, l\le y^2.       \tag{14}
\]

Thus (13) follows immediately for `l<=y^2`.

### Large-prime route

Assume `l>y^2`.  Since `e<t`, this implies `l>N+e+3`, so
`exists_detecting_points_component` gives, for every `psi`, exactly

\[
 v_l(X_e)+1                                                       \tag{15}
\]

component-detecting Galois elements.  Pull them back through the same `b` and
`s` used in (6).  The combined index is

\[
 c=\varphi(N)\cdot\#\{\psi\pmod N\}\cdot(v_l(X_e)+1)
  =\varphi(N)^2(v_l(X_e)+1),                                   \tag{16}
\]

where the second equality uses the caller's
`HasEnoughRootsOfUnity O (exp((ZMod N)^x))` hypothesis.

From `l^(v_l(X_e))<=X_e<=2^(y^6)` and `l>=2`,
`v_l(X_e)<=y^6`; the source deliberately relaxes this to
`v_l(X_e)+1<=y^18`.  Together with `phi(N)<=N<=y`,

\[
 c\le y\cdot y\cdot y^{18}=y^{20}.                            \tag{17}
\]

To verify detection, suppose `x` vanishes at every combined point.  Each
summand of (6) then vanishes at every component detector, so `z_psi=0` for
all `psi`.  Equation (8) gives `4phi(N)x=0`.  Independently, the quotient
`O/l^n` gives `l^n x=0`.  Because `l>y^2`, `l` is odd and `l>N`, hence

\[
 \gcd(l^n,4\varphi(N))=1.                                     \tag{18}
\]

Bezout applied to (18) gives `x=0`.  Thus the combined family detects, and
(11)–(13) apply.  This is exactly the branch assembled at source lines
121–134.

## 5. The separate `e=0` branch

The argument above uses positive twist and must not be extended to `e=0`.
For `e=0`, `exists_detecting_points_hom` with empty ramification set and
`m=0` supplies points `p_i` and integers `d_i>=2` such that

\[
 d_i x(p_i)=0,\quad
 (x(p_i)=0\ \forall i\Rightarrow x=0),\quad
 \prod_i d_i\mid h_E.                                         \tag{19}
\]

The same diagonal-kernel lemma gives

\[
 \operatorname{length}_O(\operatorname{shaOdd}(e=0))
 \le v_O\!\left(\prod_i d_i\right)
 \le v_O(h_E)\le v_O(W).                                      \tag{20}
\]

This remains valid even when the product over positive `e` in (3) is empty.

## 6. First unpaid primitive, not hidden by the assembly

The arithmetic assembly (2)–(20) is now explicit.  The first remaining deep
human supplier after the audited `IsStickelbergerBound` input is

```text
ComponentBound.lean:367  nsmul_component_eq_zero
```

namely (9), the assertion that `4X_e^2` kills each odd twisted component.
Its native proof is present, but RUN147/RUN148 did not reconstruct it: after a
Chebotarev choice it invokes `exists_jacobi_family` from
`Stickelberger/GaussSums.lean:96–101`, then the Artin-reciprocity law
`artin_law_component` and the twisted floor-sum divisibility.  The first
unpaid classical arithmetic primitive inside that chain is the Jacobi-family
Gauss-sum/Davenport–Hasse construction.  The subsequent large-prime count also
depends on `exists_detecting_points_component` (lines 387–388), the
Kolyvagin–Rubin detector theorem.  Neither is retired by this caller
derivation.

Thus the correct status is:

- bounded Stickelberger determinant and its normalization: independently
  audited;
- bounded integer to global odd-Sha valuation bound: derived here conditional
  on the named component annihilation/detection theorems;
- Jacobi-family/Kolyvagin component mathematics: **OPEN for independent human
  reconstruction/audit**, though native source bodies exist;
- native replay, terminal audit, and RH: not claimed.

## Verification and failed routes

Executed:

```text
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run149_c1_oddsha_annihilator.py \
  --source-root /workspace/scratch/fd93126e52da/grh_compact_src/grh-compact
```

Observed output:

```text
RUN149 source/finite audit PASS
source_hashes=5 anchors=22
size=960 detectors=12600 coprime=3150
valuation=13080 negative_controls=3153
scope=caller arithmetic regression; not Lean, Kolyvagin, or RH proof
```

The first attempted invocation omitted the mandatory `--source-root` argument
and exited with `argparse` status 2 before performing any check.  The command
above is the corrected replay against the pinned compact-source checkout; only
its displayed PASS is verification evidence.

The certificate checks five exact source hashes and 22 anchors, the symbolic
size exponents, detector cardinalities, valuation/divisibility propagation,
and the large-prime coprimality guard.  It is a finite/source regression, not
a Lean build or a proof of the named Kolyvagin theorems.

Rejected routes retained:

- Killing by `Y_e` alone does not imply a length bound; the detector count is
  essential.
- The `e=0` branch cannot be folded into the positive-twist Fourier argument.
- A character detector for each `psi` is not enough until all characters and
  all unit translates are combined as in (16).
- `l>N` alone does not explicitly exclude `l=2`; the source's stronger
  `l>y^2` simultaneously supplies oddness and the valuation budget.

## RESUME HERE — single next action

Expand and independently audit `nsmul_component_eq_zero` at
`ComponentBound.lean:367–378`, beginning with the exact hypotheses and output
of `exists_jacobi_family`; preserve the later Kolyvagin detector as a separate
OPEN supplier and do not repeat RUN147/RUN148 or this global assembly.

