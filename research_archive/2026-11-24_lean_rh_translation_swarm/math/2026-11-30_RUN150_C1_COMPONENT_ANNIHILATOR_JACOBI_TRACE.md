# RUN150 — C1 component annihilator and the exact Jacobi input

Date: 2026-11-30  
Lane: MATH translator  
Status: **source-matched human derivation; independent audit and Lean replay
pending; no RH closure**

## Exact scope and import path

Compact source is `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`,
Lean 4.35.0 / Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
The target is

```text
Lib/Cyclotomic/Kolyvagin/ComponentBound.lean:367--378
nsmul_component_eq_zero
```

with every original variable retained: `N` is nonzero, `l` is prime, `O` is
a `PadicIntegerRing O l`, `psi` is a Dirichlet character modulo `N`, `e != 0`,
`h : IsStickelbergerBound N e X`, the character `cyc^e psi` is odd at
`cmConj`, `nu` is arbitrary, and `z` belongs to the original `component`
with values in `O/l^nu`.

The Jacobi theorem is not imported directly by `ComponentBound`.  Its exact
transitive import path is

```text
ComponentBound
  -> Lib.ClassField.GaloisCohomology.TameCocycles
  -> Lib.ClassField.GreenbergWiles.SelmerMembership
  -> Lib.Cyclotomic.Stickelberger.GaussSums
```

The definition is `GaussSums.lean:96--101`, with proof at lines 102--138.
The component itself is the locally constant cocycle module defined at
`Kolyvagin/Components.lean:31--34`; in particular it vanishes at complex
conjugation and at the original local sets.  No Selmer or continuity
hypothesis is silently removed below.

## 1. Choose the same Stickelberger data

Write

\[
 A=a^e-1,\qquad B=a^{e+1}-1.
\]

The first conjunct of `h` at the actual prime `l` supplies exactly the source
variables

\[
 t:a\equiv1\pmod N,\quad r:(l,a)=1,\quad b\in\mathbf N,
 \qquad X=ABb.                                                \tag{1}
\]

Assume for contradiction that `4 X^2 z != 0`, and put

\[
 w=(2X^2)z.                                                   \tag{2}
\]

Because `z(cmConj)=0` and the inverse component character also has value
`-1` at `cmConj`, the cocycle identity gives

\[
 ((-1)-1)w=-,4X^2z\ne0.                                    \tag{3}
\]

Thus the open zero subgroup of `w` cannot contain
`cycloGalGroup (N*l^nu)`.  The exact Chebotarev helper
`exists_frob_notMem` supplies the source objects

```text
p, P, Bplace, sigma, D, F
```

where `p` is prime, `P : p == 1 mod N*l^nu`, `D` says the selected place is
above `p`, `F` says `sigma` is its Frobenius, and

\[
 w(\sigma)=(2X^2)z(\sigma)\ne0.                              \tag{4}
\]

This explains the first factor `2` in the final `4`: Chebotarev is applied to
the half-scalar `2X^2z`, while oddness turns its conjugation difference into
`4X^2z`.

## 2. Only three Jacobi-family clauses are needed

Set `M=N*l^nu`.  Apply `exists_jacobi_family D a` with the same congruence
`P`, and put

\[
 y=J(\operatorname{ofZMod}_M(1)).
\]

For this annihilator caller, the full theorem is stronger than necessary.
Only the following three clauses are used:

1. **Equivariance:** if the cyclotomic character of `g` modulo `M` is `u`,
   then
   \(gJ(x)=J(ux)\).  In particular `y` is fixed by
   `cycloGalGroup M`.
2. **Unit away from the chosen rational prime:** at every place whose
   valuation of `p` is one, `J(x)` has valuation one.
3. **Stickelberger order:**
   \(\operatorname{ord}_{Bplace}J(x)=\operatorname{floorDiff}(a,x)\).

The theorem's first conjunct, the Davenport--Hasse distribution statement

```text
IsOfFinAddOrder (sum_b J(x+ofZMod r b) - J(r*x))
```

is not used in this caller derivation.  Nor are the complex absolute-value
and principal-unit shift clauses.  In the current native source they remain
inside the stronger common theorem and therefore remain in its compiled
dependency body.  A future premise-weakened replacement may omit them only
after original-type Lean replay and a constructor-inclusive dependency audit.

Choose the same section `s` of the surjective cyclotomic character modulo
`M`.  Equivariance and the order formula identify, without changing indices,

\[
 k(u)=\operatorname{ord}_{Bplace}(s(u)y)
     =\operatorname{floorDiff}(a,\operatorname{ofZMod}_M u).  \tag{5}
\]

The unit clause supplies the local alternative required by
`artin_law_component` with its witness `r=0`; it is not an assumption that
`y` is globally a unit.

## 3. Artin law and the exact cancellation

Invoke `artin_law_component` with exactly

```text
ha=r, h1=t, hB=D, hphi=F, hx=hz, hq'=P, m=l^nu,
y=J(ofZMod M 1), phi=sigma.
```

The quotient `O/l^nu` supplies `m*z(g)=0`.  Equations (5) and the Artin law
give, for

\[
 S=\sum_{u\in(\mathbf Z/M\mathbf Z)^\times}
   \operatorname{floorDiff}(a,\operatorname{ofZMod}_M u)
   \,u^e\psi(u),
\]

the equality

\[
 S\,(2A)\,z(\sigma)=0\quad\text{in }O/l^\nu.                 \tag{6}
\]

The previously audited bounded Stickelberger input is used at precisely one
further point.  `sum_floorDiff_dvd h hc he nu t r` has the same `M,a,e,psi`
and says

\[
 S\mid BX\quad\text{in }O/l^\nu.                             \tag{7}
\]

Choose `q_0` with `BX=S q_0`.  Multiply (6) by `b q_0` and cancel only by
associativity and (1):

\[
 0=bq_0S(2A)z(\sigma)
  =2Ab(BX)z(\sigma)
  =2X^2z(\sigma).                                             \tag{8}
\]

This contradicts (4), proving

\[
 \boxed{(4X^2)z=0}.                                          \tag{9}
\]

No norm estimate, division by `a`, division by `X`, or cancellation in the
quotient is used.  The multiplier `b` from `X=ABb` is essential in the
displayed algebra.  The factor `4` cannot be reduced to `2` by this route:
the Artin law itself supplies a factor `2`, while the odd-conjugation argument
needs another factor `2` to turn nonvanishing of the target into nonvanishing
of the scalar tested by Chebotarev.

## 4. First unpaid primitive after premise weakening

`exists_jacobi_family` has a native Lean body; it is not an axiom.  Its
construction defines `J` from Gauss sums and proves the three clauses needed
above before the separate finite-order distribution branch.  For an
independent human proof, the first classical arithmetic supplier is therefore
the weak Stickelberger Gauss-sum theorem

```text
Lib/Cyclotomic/Stickelberger/GaussSums.lean:70--89
stickelberger
```

together with the standard Galois action and nonzero Gauss-sum identities
used to build `J`.  The file attributes this scope to Washington, *Introduction
to Cyclotomic Fields*, section 6.2.  The Davenport--Hasse finite-order product
clause is **not a live premise of this annihilator after weakening**; it remains
live only through the current stronger native theorem body.  This distinction
is a mathematical premise reduction, not yet a verified source deletion.

The separate `exists_detecting_points_component` theorem at line 387 onward is
not used here and remains the finite-prime lane's independent Kolyvagin
obligation.

## Adaptive route record

- Full Davenport--Hasse reconstruction: backtracked because its output is not
  consumed by this caller.
- Global odd-Sha assembly: merged with RUN149 and not repeated.
- Large-prime detector: kept as a distinct context-bound state owned by the
  finite-prime lane.
- Selected state: the three-clause Jacobi input, since it feeds both the Artin
  coefficient and the exact floor-difference divisor with no extra branch.

## Verification and limitations

Executed `verify_run150_c1_component_annihilator.py` against the pinned compact
checkout.  It verifies six exact source hashes, the three-file import chain,
26 source anchors, the scalar identity in (8), exhaustive finite quotient-ring
implications, and negative controls omitting each of (6) and (7).  Local
`lake`/`lean` executables are absent, so this is a source/finite certificate,
not a Lean replay.  Independent audit is still required before editor intake.

Observed output:

```text
RUN150 source/finite audit PASS
source_hashes=6 anchors=26
scalar=1760 oddness=112640
quotient_premise_cases=154549 implications=154549
negative_controls=3 import_edges=3
scope=human annihilator and premise weakening; not Lean, Jacobi, detector, or RH proof
```

## RESUME HERE — single next action

Independently audit the three-clause weakening against the elaborated proof
term of `nsmul_component_eq_zero`, then prepare a reduced Jacobi-data lemma
containing only equivariance, unit-away-`p`, and `ord=floorDiff`; replay the
original annihilator statement and check whether the Davenport--Hasse branch
actually leaves its constructor-inclusive root.  Do not merge the separate
Kolyvagin detector or repeat RUN149.

