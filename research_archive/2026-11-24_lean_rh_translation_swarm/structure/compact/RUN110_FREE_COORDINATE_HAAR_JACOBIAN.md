# RUN110 — B2: direct free-coordinate Haar Jacobian, without a Gaussian comparison
28 November 2026. PARTIAL / source-matched human derivation and exact finite algebra controls, not native Lean replay. Source: lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau and collaborators.

Preflight: current mission 3adc76221a978016e3505cdf3e36ad688354d7d7, live spine 4cf51182430d4eb527a76c329ef1269d7fe6dc34, obligations 579ecc1cafdb28eae7d1c97565700c571dfa7484, manuscript 619ae01be98c32e053eef1c8bcd44ccddd0664e7, SWARM, HANDOFF, AGENTS and allocation amendment 99cfbd1f04c3a4c6d02c21a8fde207f2121aef20 consulted. Latest 15 RH commit titles inspected; no competing free-coordinate Jacobian work identified. RUN109 (2f997b52178b1d0ff173e764881100688085263c) explicitly resumes here; reuse RUN107–109 rather than redo arithmetic box construction. State summary 38792291a06f798811e8274f5ccac8e81d70badf is not a verification receipt for this result.

## Source anchors
- Lib/DiscreteSeries/Bessel/RealMeasures.lean, blob 4978795502441b9137a2caf7234b7b0beef8db34: exists_measurePreserving_freeEntries 75–86, IsUnimodularHaar.of_freeEntries 88–104, besselHaar₀_spec 116–143, injective_freeEntries_besselU 149–157, measurePreserving_freeEntries_besselHaar 192–207 and instance 209–211.
- Lib/DiscreteSeries/Bessel/UnipotentCoords.lean, blob 4dbc16d9e327b2b9667b1bb7982e497d5fb6ef78: freeEntries/IsFreeEntry₀/IsFreeEntry 66–83; Gram 168–169; unipotentOf 174–178; liftUnitri 187–195; frameMatrix_liftUnitri, liftUnitri_mem_besselU 206–213; mem_besselU0_iff_unipotentOf 228–231; actual pushforward measure definitions 233–240.
- Lib/DiscreteSeries/Haar/UnitaryNorm.lean, blob 8b8e1396db15092582d473497d7a29b3c1f43059, skewOfReal 25–29.
- New/Filling/UnipotentCovolume.lean, blob 3bbfaa6cfa132887711385962f2baf09a234809b: actual product measure caller 49–58; cutoff and box measure use 93–107.

## 1. Exact normalization of U0 coordinates

Retain native Shape, let r=ϱ, k=#κ, and order the standard basis as (e, X₀, z, e*). All measures below are the source's standard product Lebesgue measures on real entries and real/imaginary parts of complex entries, not arbitrarily rescaled Haar. A is an r×k complex matrix, B an r×r real matrix, H=skewOfReal(B), K=H-AA*/2. The native U0(q) top block row is (I,A,0,K). Its free coordinates are A, K_ab for a<b and Im K_aa.

The native H_aa=i B_aa, and for a<b the coordinate pair (Re H_ab, Im H_ab) equals ((B_ab-B_ba)/√2,(B_ab+B_ba)/√2). This is a real orthogonal determinant-one 2×2 map; the diagonal real coordinate is B_aa with coefficient one. Thus B→(H_ab, Im H_aa) has absolute real determinant one, not 2^(r(r-1)/2) or a Frobenius-norm volume on all skew entries. The quadratic AA*/2 only translates the complex upper entries at each fixed A; its diagonal is real. Consequently Fubini and translation invariance give the exact product volume, with a continuous inverse in the free coordinates. This replaces the Gaussian-isometry argument in besselHaar₀_spec with elementary orthogonal blocks. Injectivity on U0 follows from the retained native surjectivity mem_besselU0_iff_unipotentOf, not from a dimension count alone.

## 2. Direct full coordinate Jacobian from a single top row

Write the actual unitriangular frame matrix x as [[T,v],[0,1]], T upper unitriangular r×r, v an r×1 complex column. Put L=(T⁻¹)*, which is lower unitriangular since det T=1. In the above order the native lift has block rows
    [T, 0, v, vv* L/2]
    [0, I, 0, 0]
    [0, 0, 1, v* L]
    [0, 0, 0, L].
The defining map of Shape.besselHaar is U0(A,B) lift(x), IN THIS ORDER. Its top block row is exactly

    (T, A, v, (H - AA*/2 + vv*/2) L).             (110.1)

Let M=H-AA*/2+vv*/2 and D=ML. The new frame coordinates are precisely (T_ab:a<b,v), so the frame coordinates are unchanged. A is also unchanged. At each fixed (T,v,A), for a<b and a=b respectively,

    D_ab = M_ab + Σ_{c>b} M_ac L_cb,
    Im D_aa = B_aa + Im Σ_{c>a} M_ac L_ca.         (110.2)

For a<b, every c>b is >a, so no eliminated lower-triangle entry is ever used. For each row order its upper complex entries by decreasing column index, then its diagonal imaginary entry last. The real map in (110.2) is triangular with identity 2×2 diagonal blocks for upper entries and identity 1×1 for the diagonal imaginary entry. It is an affine bijection of absolute real determinant one, even with arbitrary fixed v and A. In particular the direct computation retains the exact normalization

    |det_R d_B (D_ab (a<b), Im D_aa)| = 1.        (110.3)

Combine the orthogonal B-map in section 1 with this triangular conditional shear. The complete coordinate change (x,A,B)→freeEntries IsFreeEntry (U0(A,B) lift(x)) preserves standard product volume by Fubini, affine change of variables on B fibres and permutation of the finite coordinate labels. Equivalently for any nonnegative measurable test f, integration in the actual defining parameters equals integration of f on the native free-entry product space. All maps are polynomial in A,B,v and entries of T,T⁻¹ (the latter is a finite nilpotent series), hence continuous. Empty rank uses the empty products and determinant one. This gives the exact conclusion of measurePreserving_freeEntries_besselHaar with no choice of an unspecified Haar scalar.

## 3. Actual Haar instance and covolume consumer

The more general native right-translation lemma remains useful for subgroups defined by fixed entries. For U itself, at a free position (a,j), the right-multiplication formula is
    (ug)_aj = u_aj+g_aj+Σ_i (u-I)_ai(g-I)_ij.
Here e_a≠j, and the nonzero cross terms satisfy a<level(i)<level(j). If j is free then level(j)<level(e*_a)=2r-a; all contributing (a,i) are free, of strictly smaller column level. For j=e*_a take imaginary parts and the same strict inequalities hold. In the general fixed-entry version the omitted (a,i) with P(e_a,i) are zero in u-I, and hp in line 75 supplies precisely the remaining positions; use the source's fixed-entry premise hS. For right translation order coordinates by INCREASING level (contrast the row order in (110.2)); the complex map is unitriangular and the real diagonal components are final additive shears. This is the volume preservation at RealMeasures 75–86. Retain the source's closed-subgroup, conjugation invariance, cutoff existence and Haar uniqueness inputs in IsUnimodularHaar.of_freeEntries; do not infer left Haar merely from a coordinate chart.

For the original UnipotentCovolume caller, apply (110.3) at EVERY infinite place and take the finite product. Reindex the complex entries from (place,a,j) to (a,j,place), and the imaginary entries from (place,a) to (a,place). Each rearrangement preserves product volume; hence the preimage of the box ∏_a F_a × ∏_a F'_a has exactly its product Lebesgue volume. This is the map p of lines 49–52 and its use in line 106. RUN108–109 give the unique arithmetic box representatives with precisely these coordinates, and RUN107 supplies the lattice scaling/covolume cancellation. No new normalization constant appears between that arithmetic box and the actual Haar measure. The separate native fundamental-domain unfolding, group-measure invariance and cutoff partition-of-unity are retained, not silently replaced by the Jacobian. No B2 root closure.

## 4. Failed or unsafe routes
- Taking Haar up to a scalar is insufficient at the explicit covolume consumer.
- Dividing off-diagonal skew entries by 1 instead of √2 gives real volume factor 2^(r(r-1)/2); dividing the diagonal by 1 instead of 2 gives 2^r. Both are actual rejected controls below.
- Counting all off-diagonal entries as independent doubles the skew dimension; lower entries are conjugate-determined.
- Dropping -AA*/2 or +vv*/2 is permissible only as a translation in the Jacobian, NOT in the actual isometry or coordinate formula.
- Right versus left multiplication and upper versus lower triangular inverse are not interchangeable; (110.1) uses the precise defining order.
- Triangularity does not follow from determinant one of an arbitrary full matrix after restriction to partial coordinates; (110.2) shows the closed row recursion.
- Im K_aa, not Re K_aa or the whole complex diagonal, is the independent scalar coordinate.
- A measure-preserving chart alone is not a proof of left/right/inversion invariant Haar or of a cutoff.
- A finite matrix test does not verify Lean, the actual arithmetic lattice or the full proof.

## 5. Actual exact algebra controls (local SymPy 1.14.0)
Executed eight block/Jacobian cases for r=1..4, k∈{1,2}, with explicit matrices below. Checked native block product and both Gram identities exactly, and |det_R|=1. Eight diagonal and six off-diagonal wrong-normalization controls rejected, giving precisely the factors in section 4. Reproduction (run in Python with SymPy):
```python
import sympy as s
I=s.I
checks=0
for r in range(1,5):
 for k in (1,2):
  T=s.eye(r)+s.Matrix(r,r,lambda a,b: (a+1)+I*(b+1) if a<b else 0)
  L=T.inv().H
  v=s.Matrix(r,1,lambda a,b:a+1-I)
  A=s.Matrix(r,k,lambda a,b:a+b+I*(a-b))
  B=s.Matrix(r,r,lambda a,b:2*a-b+1)
  def sk(B, off=s.sqrt(2),diag=2):
   return s.Matrix(r,r,lambda a,b:((1+I)*B[a,b]-(1-I)*B[b,a])/(diag if a==b else off))
  K=sk(B)-A*A.H/2
  U=s.BlockMatrix([[s.eye(r),A,s.zeros(r,1),K], [s.zeros(k,r),s.eye(k),s.zeros(k,1),-A.H], [s.zeros(1,r),s.zeros(1,k),s.eye(1),s.zeros(1,r)],[s.zeros(r,r),s.zeros(r,k),s.zeros(r,1),s.eye(r)]]).as_explicit()
  G=s.BlockMatrix([[T,s.zeros(r,k),v,v*v.H*L/2], [s.zeros(k,r),s.eye(k),s.zeros(k,1),s.zeros(k,r)],[s.zeros(1,r),s.zeros(1,k),s.eye(1),v.H*L],[s.zeros(r,r),s.zeros(r,k),s.zeros(r,1),L]]).as_explicit()
  assert (U*G)[:r,:].applyfunc(s.simplify)==T.row_join(A).row_join(v).row_join((K+v*v.H/2)*L).applyfunc(s.simplify)
  J=s.BlockMatrix([[s.zeros(r,r),s.zeros(r,k),s.zeros(r,1),s.eye(r)],[s.zeros(k,r),s.eye(k),s.zeros(k,1),s.zeros(k,r)],[s.zeros(1,r),s.zeros(1,k),-s.eye(1),s.zeros(1,r)],[s.eye(r),s.zeros(r,k),s.zeros(r,1),s.zeros(r,r)]]).as_explicit()
  assert (G.H*J*G-J).applyfunc(s.simplify)==s.zeros(2*r+k+1)
  assert (U.H*J*U-J).applyfunc(s.simplify)==s.zeros(2*r+k+1)
  def coords(M):
   return s.Matrix([w for a in range(r) for b in range(r-1,a,-1) for w in (s.re(M[a,b]),s.im(M[a,b]))]+[s.im(M[a,a]) for a in range(r)])
  def jac(off=s.sqrt(2),diag=2):
   return s.Matrix.hstack(*[coords(sk(s.Matrix(r,r,lambda a,b:int(a*r+b==i)),off,diag)*L) for i in range(r*r)]).applyfunc(s.simplify)
  det=s.simplify(jac().det()); assert abs(det)==1,det
  assert abs(s.simplify(jac(diag=1).det()))==2**r
  if r>1: assert abs(s.simplify(jac(off=1).det()))==2**(r*(r-1)//2)
  checks+=1
print(f'{checks} exact block/Jacobian cases; 8 diagonal and 6 off-diagonal wrong-normalization controls rejected')
```
Actual output: 8 exact block/Jacobian cases; 8 diagonal and 6 off-diagonal wrong-normalization controls rejected. No fresh Lean execution, no graph deletion or URT performance claim. Compared with the source Gaussian norm proof and general skew-product transfer, the direct block calculation uses only elementary affine determinant and Fubini for this human interface. No protected workflows or other lanes modified.

HANDOFF TO integration/audit: prefer (110.1)–(110.3) for the Haar normalization paragraph accompanying RUN107–109; keep the general group Haar and arithmetic suppliers. The exact source statement replacement is pending native replay; this is a human derivation, not proof of a new native dependency cut.

RESUME HERE: audit the actual norm-to-coordinate orthogonality supplier BesselSystem.orthonormal in New/RealPlace/BesselOrthonormal.lean 10–26 (blob 7d412ab10f96adecb5ede2bfa386efc89916ec9c): prove the scalar Gram identity using the native irreducibility and tail L²/L∞ hypotheses and exact quotient measure transport, connecting it to the existing Schur bound. Do not redo the Jacobian.
