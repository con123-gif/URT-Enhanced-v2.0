# RUN169 — exact C_N multiplicity and one radial summability bound
1 December 2026. O(N) acceleration, manager 06:16 assignment. Human reconstruction under original classical measure/reduction inputs, pending independent audit. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

Intake mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint 6369213f644dce0fd862090490e048b4723ba17e directly fetched; latest mission includes mandatory lightning and subtractive gate. Five URT checkpoints consulted. Board be762e5c8e6ae0e8b0dc125d8e3f719997f1c344, ledger bf4942a62891017d4edf1c43baf7c638954c6300, spine f7049f7375e836fc9ba11bb0aac959174fa33338 (13559 whitespace words directly counted). Root AGENTS/protocol/queue/expansion fetched. RUN177 covolume-one count accepted under original premises (e661beeba87b795ce354782de99ad2a2d778374a); RUN168 Hermitian square encoding (4f2cb09e1c63416c9ffe167077bdd25ccbfa0a52) pending audit at intake, no rederivation. RUN146 f87e20ed5fd102c71c774cb744b35e42c74fba74 already proves a valid floor-decay majorant: do not reopen it as a missing theorem. Here pay its multiplicity interface exactly, and replace the exponent proof by a direct radial bound if editor/audit accept, not append another route.

## Actual caller and surviving hypotheses
Pinned lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Direct reads Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5:48–59,73–131; MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e:18–20,25–51,135–149,196–213. Fix the CM field E, f its positive number of infinite places, b=2^f, rank r, column count t. Keep V.x, compact Ω, compact profile basis set M and enlarged N, exact additive Haar covolume and separate quotient Haar, Gram/vanishing threshold d, and c bounding profile sum. All constants below fixed before profiles and g. Preserve chart audit and distinct C_E/C_N majorants.

## 1. Exact denominator: OPEN unit box, transpose, same profile
Choose an original profile basis Y at moving frame y, z with y^-1 Y_A D_z^-1 in M, as Defs:94. Put w_ij=(z_i-z_j)^+, D=sum w_ij. Minkowski with multiplicity (MinkowskiSecond:37–38) applied to dyadicDiag(w) on ordered pairs gives at least L_z=b^(2D)/(2 rootDiscr(E))^(f r^2) rational arrays u with t0^(-w_ij) u_ij in the OPEN archimedean unit ball and integral finite adeles (t0=twoAtInfinity). Here L_z>0. When z_i<=z_j, w_ij=0; the algebraic-integer house bound forces u_ij=0, including ties and diagonal. Do not use the closed unit ball here: u=1 is a counterexample to that vanishing. Set U=I+u^T. Ordered by increasing z, U is upper unitriangular even with ties, hence det U=1. In entry (i,j), D_z U_A D_z^-1 contributes t0^(z_i-z_j)u_ji, exactly t0^(-w_ji)u_ji when nonzero; finite components are integral, off-diagonal archimedean norms <1, diagonal 1. This puts the conjugated matrix in the native determinant>=1 CLOSED bounded compact. Consequently y^-1(YU)_A D_z^-1=(y^-1Y_A D_z^-1)(D_z U_A D_z^-1) lies in N. The inverse label extraction is u=(Y^-1Y'-I)^T, so distinct arrays produce distinct bases Y'. This preserves Defs:110–125 and establishes n_z(y)>=L_z for the chosen original-profile witness, not for arbitrary z with no witness. For fixed y,z the basis count is finite by rational discreteness and compactness. No division by an unknown zero count.

For the chosen z the point count <= C1 b^(2t A), A=sum(-z_i)^+, and n_z/L_z>=1. Therefore dominate the point count by the nonnegative sum of C1 b^(2t A)n_z/L_z over admissible profiles (extend only after bound); other terms need not have n_z>=L_z. Apply the existing chart unfolding with fixed ambient frame, and RUN168 Hermitian bound C2 b^H, H=sum_ij(z_i+z_j)^+, to the weighted counts. This gives C sum_admissible b^(H+2t A-2D), where all constants are finite and fixed. This is the actual C_N receiver, conditional on retained suppliers, not a second majorant or a claim of uniformity over varying Ω.

## 2. Direct radial inequality (replacement for RUN146 floor argument, not additional obligation)
Let s=sum z_i<=c, k=#negative coordinates, and choose the determinant permutation σ with z_j+z_σ(j)>=d for every j. Write a^+=max(a,0), c_+=max(c,0), d_-=max(-d,0). Positive-part subadditivity after permuting the second index gives
H-D <= r sum_j (z_j+z_σ(j))^+ <= r(2s+r d_-).
Also D>=sum_{j:z_j<0}sum_i(z_i-z_j)=r A+k s, because every positive part dominates its argument. With m=r-2t>0 and ||z||_1=2A+s, combine directly:
    H+2t A-2D <= (2r-k)s+r^2 d_- -m A
                <= (2r+m/2)c_+ + r^2 d_- -(m/2)||z||_1.
Indeed (2r-k)s<=2r c_+ and s<=c_+. Thus sum over all integer profiles after domination is <= b^K [(1+b^(-m/2))/(1-b^(-m/2))]^r with K=(2r+m/2)c_+ + r^2 d_-, finite. This avoids choosing an individual upper bound on paired sums and the floor split in RUN146. At r=2t=2, z=(-a,a), H=D=2a, A=a, s=0, d=0: exponent identically zero. Strict stability cannot be weakened by this argument. Rank zero: rational matrices with zero rows form a singleton, the automorphic group is trivial, and the integral is zero or its finite singleton Haar mass; no m>0 needed. Finite quotient measure follows separately at t=0 with Ω={empty matrix}, exactly Defs:129–131.

## Adaptive route / editor handoff
Started with RUN168 square count; no repeat. First tried counting enlarged bases without multiplicity; blocked because chart sum has the explicit denominator. Reused accepted RUN177 first-Minkowski multiplicity; recomputed frontier at transpose and strict box, rejected closed-ball vanishing and untransposed orientation. Remaining exponent already paid by RUN146; simplify via aggregated paired sums, not a fresh analytic supplier. Rejected dropping strict r>2t by exact boundary family. The old floor proof remains valid and is preserved; no mathematical dependency retired. Editor may replace the existing C_N exponent sentence (not append a variant) with: “At the same profile, open-box Minkowski gives at least b^(2D)/(2rd)^(fr²) arrays u, u_ij=0 for z_i≤z_j. The distinct bases Y(I+uᵀ) lie in the enlarged compact because the dyadic conjugate is bounded unitriangular. Thus chart unfolding costs b^(H+2tA−2D). For s=Σz_i≤c, k=#negative and z_j+z_σ(j)≥d, H−D≤r(2s+rd₋), D≥rA+ks. Hence H+2tA−2D≤(2r+m/2)c₊+r²d₋−m‖z‖₁/2, m=r−2t>0, a product geometric sum; rank zero is trivial.” This pays an explicit interface and simplifies the prior inequality; not a claimed net manuscript reduction. Preserve fixed frame, separate C_E and all compactness/measure hypotheses.

## Executed exact finite regression
Integer exponent check uses doubled inequality, avoids rounding. The scalar denominator test is only a Z model, not CM proof. Actual JS output: cases 78432, strict 223860, rankZero 1, boundary 51, minSlack 0, denomCases 231. Reproduce with Node:
```js
let cases=0,strict=0,rankZero=0,boundary=0,minSlack=Infinity,denomCases=0;
for(let r=0;r<=5;r++){let z=Array(r).fill(0);
function go(i){if(i<r){for(let a=-3;a<=3;a++){z[i]=a;go(i+1)}return}
let s=z.reduce((a,b)=>a+b,0),A=z.reduce((a,b)=>a+Math.max(-b,0),0),k=z.filter(a=>a<0).length,H=0,D=0;
for(let a of z)for(let b of z){H+=Math.max(a+b,0);D+=Math.max(a-b,0)}
if(D<r*A+k*s)throw Error("D");
let q=z.slice().sort((a,b)=>a-b),d0=r?Math.min(...q.map((a,i)=>a+q[r-1-i])):0;
for(let d of [d0-1,d0])for(let c of [s,s+1]){
if(H-D>r*(2*s+r*Math.max(-d,0)))throw Error("H-D");cases++;
for(let t=0;2*t<r;t++){let L=z.reduce((a,b)=>a+Math.abs(b),0),m=r-2*t,K2=(4*r+m)*Math.max(c,0)+2*r*r*Math.max(-d,0),slack=K2-m*L-2*(H+2*t*A-2*D);if(slack<0)throw Error("decay");minSlack=Math.min(minSlack,slack);strict++}}
if(r===0)rankZero++}go(0)}
for(let a=0;a<=50;a++){let z=[-a,a],H=0,D=0;for(let x of z)for(let y of z){H+=Math.max(x+y,0);D+=Math.max(x-y,0)}if(H+2*a-2*D!==0)throw Error("boundary");boundary++}
for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)for(let u=-7;u<=7;u++){let w=Math.max(a-b,0);if(Math.abs(u)>=2**w)continue;if(a<=b&&u!==0)throw Error("strict integral guard");if(Math.abs(u*2**(b-a))>=1)throw Error("scale");denomCases++}
let out={cases,strict,rankZero,boundary,minSlack,denomCases};
if(JSON.stringify(out)!==JSON.stringify({cases:78432,strict:223860,rankZero:1,boundary:51,minSlack:0,denomCases:231}))throw Error("coverage");
console.log(out)
```
RUN109 historical native jobs 141049757839,141049807770,141054376890 directly re-read all completed success. No new native Lean replay, rh_scan/prune/reduce/auto/frontier or dependency graph modification; no CI dispatch. No native compression, no general O(N) proof-discovery assertion. A1–C3 OPEN, D/E conditional, ten-page goal unmet.

RESUME HERE: independent audit of the exact OPEN-box transpose denominator and radial bound against Defs:107–127; after acceptance merge with RUN177/RUN168 at the existing C_N receiver only. Manager then selects next unpaid root-reachable obligation; do not reopen counting.
HANDOFF TO: manager/editor/positivity.
