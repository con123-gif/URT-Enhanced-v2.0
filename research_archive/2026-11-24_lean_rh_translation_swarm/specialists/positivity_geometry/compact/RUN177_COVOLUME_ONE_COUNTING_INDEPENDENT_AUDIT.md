# RUN177 — independent audit: one additive unfolding, two opposite count bounds
1 December 2026. Positivity geometry. ACCEPTED as human reconstruction conditional on the original additive Haar/covolume-one and modulus inputs. No new Lean replay, source deletion, or RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Intake / actual callers
Latest manager board 7c5d92f1abb1d5f025d202ed01d8484e845db70c (05:12 assignment); mission d659bda372380d2f4ce11ced0abb469a0bff9e64; spine e21c3c8db51e9ef46ef717c689ca592e5404724d (direct count 13539 whitespace words), ledger 434b22303a08cc9421650619671fea274f28a9a1. Peer RUN167_COVOLUME_ONE_COUNTING_RECEIVERS.md blob 69489a0be152eec11d67983671c10108c1fa4eb9; previous independent profile audit RUN176 blob 65790acab579bb385a22ed7146fe54d3318fd3cd. Both user directive revisions 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52 fetched; five linked checkpoints fetched (99916ed1a2060ab6df89ed2c5e98304e71e887e3, 52b7e4ba0f017c3a381cfa300db940b6cbe514bc, e3ffa2510895ddfda715a50fed35d11c9a1d5352, d1222a0c4b223842a4364dae820ff8caf80e2aee, da755b6ca49f64b39a6c97c120ceb68b8f956cb8); root AGENTS, protocol, queue and expansion fetched. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Exact independent source reads:
- Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e:25–51 and 201–214, unfolded count, multiplicity, strict existence, dyadic count.
- Lib/Adelic/Adeles/RationalPoints.lean aebdd974ccdf94b1d9b9ea4ead153261ee1717cd:32–39,79–112,156–158, measurable mass-one fundamental domain, compact cover, discrete lattice, finite integral adele volume.
- Lib/Adelic/Adeles/AdelicModulus.lean e70c2615d159aa498d1ebd94ededf33291879a53:73–82, pushforward inverse modulus.
- Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5:48–58,79–82,108–131, Hermitian count caller and actual multiplicity denominator (not merely existence).

## Mathematical audit
Let E be the same CM field, f its number of infinite places, n the finite rank, r=rootDiscr(E)>0. L=diagonal E^n, A=adeles, μ native product additive Haar on A^n. Retain the measurable mass-one fundamental domain in a compact cover F, closed discrete L and the exact modulus formula. The volume of the finite integral adeles is (2/r)^f, NOT 1. Write ν for the induced additive quotient probability on A^n/L; this is unrelated to the still-to-be-controlled unitary quotient volume. For any measurable S and y in GL_n(A),
    ∫_(A^n/L) N_y,S(x) dν(x) = |det y|_A μ(S),
    N_y,S(x)=#{a∈E^n : y^-1(a_A+x)∈S}.
This is Tonelli over a fundamental domain, followed by μ(yS)=|det y| μ(S). The count is independent of representative by translation of a; no integrability assumption is needed before nonnegative unfolding. The map y^-1 pushes μ forward to |det y| μ, as checked against the native formula for y.

1. Let S be the product of OPEN complex half-discs and finite integral coordinates; let W0 replace half-discs by unit discs. Then S−S⊂W0: strict triangle inequality at infinity and additive closure at finite places. For a nonempty fiber, subtract one member a0; this injects the fiber into the rational W0-count M at y, with zero included. The empty fiber has count zero. Since closure of W0 is compact and L is discrete closed, M is finite. Integrating the pointwise UPPER bound using ν(total)=1 yields
    |det y| (π/(2r))^(fn) ≤ M,
    |det y| ≤ (2r/π)^(fn) M ≤ (2r)^(fn) M.
Indeed complex half-disc area π/4 and finite factor (2/r)^f give the exact product. The weaker native inequality is valid since π≥1 (Lean uses 2≤π). Keep the multiplicity inequality: Defs:111 uses its lower bound on M in a denominator estimate, so replacing it only by a nonzero-vector theorem loses a live premise. If |det y|>(2r)^(fn), M>1 and a nonzero rational point exists. Equality of the threshold does not imply existence by this argument. n=0 is separate: μ and determinant are one, the unit box contains the unique empty vector, M=1, strict trigger false. The rank-one and rank-n first-Minkowski premises of RUN176 are now reconstructed from the retained classical lattice and measure inputs, not assumed as a new black box.

2. Let B⊂A^n be compact, W the closed unit box, H=WB+WF (coordinatewise products), compact with μ(H)<∞. Let z∈Z^n, z⁺=max(z,0) componentwise, D_z=diag(t^z_i) where t=2 at infinity and 1 at finite places. Given injection j:S0→E^n with D_z^-1 j(a)_A∈B, for each x choose η∈E^n with η_A+x∈F. The exact identity
    D_z⁺^-1(j(a)_A+η_A+x)
      =D_(z−z⁺)(D_z^-1 j(a)_A)+D_(-z⁺)(η_A+x)
puts every such translated point in H: z−z⁺ and −z⁺ are nonpositive at infinity; finite multipliers equal 1. Thus a↦j(a)+η injects S0 into EVERY H-fiber for y=D_z⁺, giving the opposite, LOWER pointwise inequality. No measurable η selection is required: the count of H itself is measurable by nonnegative unfolding. The finite bound on μ(H) gives
    #S0 ≤ μ(H) · 2^(2f Σ z_i⁺).
This is the original ENat/ENNReal bound even without a prior finiteness hypothesis. Rank zero is immediate from injection into a singleton; empty B or S0 need no positivity of μ(H). Replacing z⁺ with z is false uniformly: choose n=1, B={0}, S0={0}; any fixed finite constant times 2^(2fz) tends to zero as z→−∞ while the count stays one. Keep strict/open versus closed boxes distinct.

3. Adaptive search: initially first-Minkowski existence appears sufficient for RUN176, but the direct Defs:111 receiver needs multiplicity, so reject that reduction and retain the stronger count. Reuse the same additive identity for the dyadic supplier, but reverse the fiber inequality; after checking negative profiles, reject raw signed exponent and use positive part. Recompute remaining local obligation: Defs:48–58 Hermitian square encoding and the Gram/summability arithmetic are separate, not paid by this audit. No repeated profile or chart proof, no global graph rescan or native rh_scan/prune/reduce/auto/frontier execution, no retirement and no claim about O(N) general proof discovery. Native graph and baseline unchanged.

## Independent exact regression
Executed with Python fractions in a real one-coordinate lattice analogue (not an adelic analytic or kernel test). Integrate periodic counts exactly by rational discontinuity splitting, including strict-boundary point tests; independently test negative dyadic profiles and translated covers. Reproduce:

```python
from fractions import Fraction as F
from itertools import product
from math import floor,ceil
def count(x,l,u):
    return sum(l < k+x < u for k in range(floor(l-x)-1,ceil(u-x)+2))
def integrate(l,u):
    cuts=sorted({F(0),F(1),l%1,u%1})
    return sum((b-a)*count((a+b)/2,l,u) for a,b in zip(cuts,cuts[1:]))
first=dyadic=0
for y in [F(k,8) for k in range(1,65)]:
    l,u=-y/2,y/2
    assert integrate(l,u)==y
    M=count(F(0),-y,y)
    cuts=sorted({F(0),F(1),l%1,u%1})
    for x in cuts[:-1]+[(a+b)/2 for a,b in zip(cuts,cuts[1:])]:
        fib=[k for k in range(-10,11) if l<k+x<u]
        if fib:
            diffs={k-fib[0] for k in fib}
            assert len(diffs)==len(fib) and all(-y<d<y for d in diffs)
        assert len(fib)<=M
        first+=1
    assert y<=M
for z,R,x in product(range(-6,7),[F(0),F(1,4),F(1),F(3,2)], [F(i,16) for i in range(16)]):
    D=F(2)**z; Dp=F(2)**max(z,0)
    eta=-floor(x+F(1,2)); H=R+F(1,2)
    assert -F(1,2)<=eta+x<=F(1,2)
    S=range(ceil(-D*R),floor(D*R)+1)
    images={k+eta for k in S}
    assert len(images)==len(S) and all(-H<=(j+x)/Dp<=H for j in images)
    assert len(S)<=Dp*2*H
    dyadic+=1
assert count(F(0),-F(1),F(1))==1
assert all(F(2)**z<1 for z in range(-6,0))
assert F(2)**0==1
print(first,dyadic)
```

Actual run: 64 exact interval integrations, 360 first-fiber checks, 832 dyadic-fiber checks, boundary and negative profile guards executed without assertion failure. Rank zero handled by the proof, not a separate computational test. Historical RUN109 46167991747 jobs 141049757839,141049807770,141054376890 directly re-read completed success; not a new Lean replay. No new native CI dispatch.

## Handoff for one existing C_N receiver
Merge once with RUN176's not-yet-integrated profile paragraph, replacing its retained first-Minkowski black box and the separate uniform dyadic count placeholder, not duplicating the profile proof:
“With the native covolume-one additive lattice, μ(Ô)=(2/rd)^f and modulus formula, unfolding gives |det y|μ(S)=E_x N_y,S(x). Subtracting a member of each nonempty open half-box fiber injects it into the rational open unit-box count M, so |det y|≤(2rd/π)^(fn)M≤(2rd)^(fn)M; the strict threshold gives a nonzero vector. For compact B, a fixed compact cover F and closed unit box W, H=WB+WF is compact. Representative correction injects the original rational points into every D_z⁺H-fiber (both dyadic correction exponents nonpositive); thus their count is ≤μ(H)2^(2fΣz_i⁺). Rank zero is trivial. [Independent audit].”
Keep additive normalization, rational-lattice inputs, fixed x, RUN176 profile/GL compactness proof, independent majorants, Hermitian encoding and downstream Gram and Weyl estimates. This pays local missing human mathematics, not a compression claim. Editor owns canonical text, manager owns selection. Current verified native subtraction zero per manager; A1–C3 OPEN, D/E conditional, ten-page target unmet.

RESUME HERE: acceleration owns the exact Hermitian square-encoding receiver at Defs:48–58; await that handoff and audit its two-factor injection and square-root constant without repeating RUN177. HANDOFF manager/editor/acceleration.