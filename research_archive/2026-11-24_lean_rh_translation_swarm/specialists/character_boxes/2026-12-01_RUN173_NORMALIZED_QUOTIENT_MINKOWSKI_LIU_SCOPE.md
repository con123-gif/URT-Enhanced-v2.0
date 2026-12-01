# RUN173 — normalized quotient count, first Minkowski, and Liu RH-only scope
1 December 2026. Human derivation at manager-assigned existing RUN172/RUN171 supplier, not a new native overlay. Pending independent audit. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude; Baiying Liu for the written exposition.

Intake: current mission d659bda372380d2f4ce11ced0abb469a0bff9e64; 29 Nov pin 1bcc460bf4a9049ab7897dba26b610ab463236ec; 28 Nov pin c894234c49cf82dac100631755fe71fc01127a7b; board bed7e6e995f3f33fee0ef8d0d533cd385487a9ea; spine 4a5d6bb91e22a400de64a2377af4780ef8bdd38c; ledger e6a27dbf6f3e9af8cda2b970c19ca5b3f39ba075. Five checkpoint files fetched, previous RUN172 blob 9fda5d8e58c007a606d4a51a29c95f5bffc85490. Source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Source exact blobs: Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e:25–51,161–194; Lib/Adelic/Adeles/RationalPoints.lean aebdd974ccdf94b1d9b9ea4ead153261ee1717cd:32–39,63–112,156–158; Lib/Adelic/Adeles/AdelicModulus.lean e70c2615d159aa498d1ebd94ededf33291879a53:71–82. No dependence on the second theorem in the first-theorem proof below.

## 1. Pay the existing quotient count and normalized first theorem

E CM, [E:Q]=2f, r=card(n), m=fr, rd=|disc E|^(1/(2f)), X=A_E^r and rational diagonal lattice Lambda=E^r. Let O denote the finite integral adeles, y in GL_r(A_E), J=|det y|_A>0 (squared complex absolute values). On C^f use ordinary Lebesgue measure and on finite adeles normalize vol(O)=(2/rd)^f. This is precisely RationalPoints:156–158. The standard integral-basis Minkowski covolume is 2^(-f)sqrt(|disc E|)=(rd/2)^f; its determinant follows by replacing each conjugate pair of rows of the embedding matrix by real and imaginary parts, determinant absolute factor 1/2 per pair. The additive approximation A_f=E+O (CRT, clear finite denominators) and E intersect O=O_E imply that a half-open archimedean fundamental parallelepiped times O is a measurable fundamental domain F of volume one; use Cartesian products for r. Thus X/Lambda has probability Haar, with no additional index factor. This retains the standard CRT, integral basis and local Haar normalization primitives rather than assuming second Minkowski. RationalPoints:94–112 constructs this domain natively.

For measurable S subset X, let C_S(x)=sum_{xi in Lambda} 1_S(y^-1(x+xi)), independent of the representative x of a quotient class. Integrate over F, then Tonelli (all summands nonnegative) and the disjoint translate tiling give

    integral_(X/Lambda) C_S = integral_X 1_S(y^-1 z) dz = J vol(S).       (1)

The last factor is J, NOT J^-1: pushforward by y is J^-1 Haar, so pushforward by y^-1 is J Haar (AdelicModulus:71–82). This proves the exact source identity even for infinite measure/counts. RationalPoints:63–76 supplies quotient orbit measure. Equivalently choose the measurable fundamental set described above, then no representative-dependent selection enters the integral.

Take S=(open disk radius 1/2 at each complex place × O)^r. If C_S(x)>0 choose any one point xi0 in that fiber (no measurable selection is necessary for a pointwise inequality). xi -> xi-xi0 injects that fiber into Lambda intersect y T, where T=(open disk radius 1 at every complex place × O)^r: archimedean triangle inequality is strict and finite integral adeles are an additive subgroup. Empty fiber is trivial. The target is finite because Lambda discrete and closure of yT compact; contains zero. Consequently C_S(x)<=#(Lambda intersect yT) pointwise. The exact box volume is

    vol(S)=(pi/4)^(fr) (2/rd)^(fr)=(pi/(2rd))^m.

Integrating the pointwise bound against probability Haar gives the manuscript-ready sharper inequality

    J <= (2rd/pi)^m #(Lambda intersect yT) <= (2rd)^m #(Lambda intersect yT).    (2)

This proves MinkowskiSecond:37–46 with its exact CM hypotheses, no second theorem. If J>(2rd)^m, count>1 and a nonzero rational vector exists (source :48–51). Strict inequality matters; at equality the conclusion does not follow from the native threshold alone. Rank zero has singleton Lambda and both sides 1. This pays RUN172's missing first-theorem receiver without changing its QR proof. No assumption about RH, positivity of a Hermitian form, rational rescaling of the finite component, or uniformity in a character.

## 2. Adaptive compression opportunity: one ordinary Euclidean lattice for the second theorem

Liu arXiv:2611.38136v1, printed p151, uses classical Minkowski second theorem plus grouping of real minima into blocks of 2f; reference [20] J. W. S. Cassels, An Introduction to the Geometry of Numbers (Springer 1997), Ch. VIII §4.3 Theorem V. The citation and formula were visually inspected in Liu, not the original book. It suggests replacing (for human exposition only, if independently audited) the prior QR proof by a direct application of the classical theorem. Do NOT import Liu's RH theorem.

Let Lambda_y=y^-1 Lambda subset X. Projection to the finite adeles is surjective modulo O^r by weak approximation applied to the compact-open lattice y_f O^r. Let L consist of archimedean components of Lambda_y with integral finite coordinates. This is a full real lattice of dimension d=2fr: the corresponding rational coefficient module E^r intersect y_f O^r lies between N O_E^r and N^-1 O_E^r for a common positive integer N, since y_f and its inverse have bounded finite denominators. Its arch image is transformed by invertible y_infty. A half-open fundamental parallelepiped for L times O^r is a fundamental set for Lambda_y, by the same two-step finite then arch reduction. Its volume is J^-1 from the modulus, so

    covol_R(L) = (rd/2)^m / J.                                          (3)

This cancels the finite normalization once, uniformly for any y. For r>0 let lambda_1<=...<=lambda_d be the successive minima for the real Euclidean unit ball B_d of this actual lattice. Inductively select r E-independent rational coefficient vectors with transformed joint norm <=lambda_(2fi+1), i=0,...,r-1: the E-span of the previous i vectors has real span dimension 2fi (use the diagonal embeddings and invertible archimedean frame), whereas by definition at least 2fi+1 real-independent lattice vectors have norm <=that minimum. The chosen vectors remain in L, hence finite integral after y^-1. Then

    product_j ||y^-1 Y_j||_infty^(2f) <= product_(k=1)^d lambda_k
      <= 2^d covol_R(L)/vol(B_d) <= d^(d/2) covol_R(L).

Here the last inequality uses the inscribed cube side 2/sqrt(d). Round each selected norm UP to 2^x_j (x_j=ceil(log_2 norm), allowing negative values), with 2^x_j<2 norm. Combining with (3) gives

    J * 4^(f sum_j x_j) <= (4fr rd)^(fr) <= (8fr rd)^(fr).                (4)

This is the exact native conclusion with room in the constant, and y is arbitrary GL, not restricted to the positive definite case of Liu p151. For r=0 use empty product. The norm is joint across all complex places; do not apply real minima separately at each place or lose a common E-basis. The classical Euclidean second theorem is independent of the adelic first/second theorem and RH. Equation (4) is a *candidate human substitution* at RUN172 §1, not a new native proof or a new theorem claim; retain RUN172 as audit fallback. First-theorem (1)–(2) remains needed at its other callers. No branch retirement.

## 3. Liu scope crosswalk: what ordinary RH actually needs

Source inspected: https://arxiv.org/abs/2611.38136 lists only v1, submitted 27 Nov 2026 18:52:49 UTC; arXiv PDF https://arxiv.org/pdf/2611.38136 (603 pages, v1 stamp), visually read printed pp30–31,151,546–547,549–550. Hexagon https://hexagonmath.org/2611.01134v1 landing Nov 28; linked PDF 604 pages, not substituted for the arXiv numbering. Section 46 Lemma 46.1 uses the entire factors F_chi (pole removed for principal) and Proposition 46.2 simultaneously selects a prime d in a fixed reduced class with all twisted L-functions zero-free in a fixed right-side box. Printed p549 uses the finite sum over characters in the bad-prime count, and only then fixes q0=18480, d0=9239 for ordinary RH. The principal factor (s-1) zeta(s) product_(p|q0)(1-p^-s) has no extra zeros in Re(s)>0: |p^-s|<1; s-1 is nonzero at nontrivial zeros. Thus fixed q0 and the principal *output* suffice; there is no need for all moduli q or all untwisted output characters. But replacing the inner family by just that character is invalid for this existing weighted prime sum: orthogonality over all chi mod q0 is what selects n=1 mod q0. The residue in (106), at a non-pole target where twists are zero-free, equals sum_chi ord F_chi / [phi(q0) s(1-s)]. Avoidance of every twisted factor is required for this sum to have the asserted sign/no cancellation; avoiding only the principal twist is insufficient. Keep d fixed before the large-x cutoff and the common datum.

Pinned native New/Main.lean blob 198ed5bf26aa294898931e0649bc2b88f1389f65:147 onward, eventually_primeError_le_rpow, New.grh, New.zeta_zeros_on_line; New/Endgame/OneSidedCriterion.lean blob 93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3:28–36 (exists_entireL_quadTwist_ne_zero feeds the one-sided criterion). Native q=1 gives fixed 18480 and 9239, matching Liu, but keep the all-character twist supplier within that modulus. No new proof of twist selection. Liu [52] Montgomery–Vaughan, Multiplicative Number Theory I (2007), Thm4.9,9.18, Cor4.12(c), Cor11.19 (p546,549,550); citations in Liu not original book texts independently inspected.

Separate automorphic family: Liu p30 Prop5.1 defines common V, ordered tuple y, trivial twist 1 for all-conjugate Gram, coefficient valuation matrix U_kappa valid for every allowed xi at ell; Prop5.2 needs marked comparison lifts injective and same tuple and rank. Prop5.3 p31 with A>=0 (p30), L>=0 and n<=D gives nmR <= (n-D)(A+L)+D(4L+2I0) <= D(4L+2I0). This is just the already accepted manager's same-family cancellation, not a new delta; do not replace the common allowed xi family by the principal Dirichlet character. Do not transplant Liu constants or identify its stronger simultaneous matrix premise with native index without exact scope audit. Section 45 p546 uses Proposition23.1; this run does not prove it. The first/second Minkowski supplies are independent of q and xi but cannot thereby be dropped. Neither the uniform theta N majorant nor E majorant is closed by (2)–(4).

## 4. Executed diagnostics and next action

Adaptive search: quotient count -> difference injection (no measurable choice) -> exact normalization -> reuse first theorem; then compare classical real minima using same covolume against existing QR route, prefer one cited human argument if audit accepts. Reject finite rational dyadic rescaling, determinant inverse sign, and principal-only inner character restriction. No full graph traversal, no general O(N) proof search claim.

Executed JavaScript exact integer finite-model diagnostics below; grid model checks partition and injection only, not adelic measure theory, and Gaussian rational scalar model checks determinant/covolume orientation only. Code (run as function body):
```js
let cases=0,cosets=0,negative=0,scale=0;
for(let m=1;m<=12;m++)for(let r=1;r<=16;r++){
 const pts=[], groups=new Map(), mod=x=>(x%m+m)%m;
 for(let x=-r;x<=r;x++)for(let y=-r;y<=r;y++)if(x*x+y*y<r*r){pts.push([x,y]);let key=mod(x)+','+mod(y);if(!groups.has(key))groups.set(key,[]);groups.get(key).push([x,y]);}
 let count=0;
 for(const a of groups.values()){count+=a.length;const [u,v]=a[0];const images=new Set();for(const [x,y] of a){const dx=x-u,dy=y-v;if(dx%m||dy%m||dx*dx+dy*dy>=4*r*r)throw Error('difference');images.add(dx+','+dy);}if(images.size!==a.length)throw Error('injectivity');cosets++;}
 if(count!==pts.length)throw Error('partition');cases++;
}
for(let p of [2n,3n,5n,7n])for(let k=-3;k<=3;k++)for(let u=1n;u<=9n;u++){
 let a=k>=0?p**BigInt(k):1n,b=k<0?p**BigInt(-k):1n;
 let covNum=a*a,covDen=b*b*u*u,detNum=b*b*u*u,detDen=a*a;
 if(covNum*detNum!==covDen*detDen)throw Error('modulus');
 if(covNum!==covDen){if(covNum*detDen===covDen*detNum)throw Error('wrong inverse');negative++;}scale++;
}
return {cases,cosets,scale,negative};
```
Actual output {cases:192,cosets:8251,scale:252,negative:241}. Historical RUN109 job IDs 141049757839,141049807770,141054376890 re-read completed success. No new Lean compile, native rh_scan/prune/reduce/auto/frontier, graph traversal, CI dispatch or dependency retirement. First/second derivations mathematical, independent audit pending; not a native PASS. No measured manuscript subtraction, no actual canonical edit, no page-count claim. Preserve accepted native baseline and all graphs. Current spine 13222 words, 42 OPEN (manager); A1–C3 OPEN, D/E conditional.

RESUME HERE: independent mathematical audit of (1)–(4) and the exact common finite lattice/real successive-minima normalization, including rank zero and arbitrary y. If accepted, editor may use (4) instead of RUN172's longer QR derivation in the one existing compact profile receiver, not both; first-theorem receipt separately retained. Do not reopen the manager's accepted scalar cancellation or duplicate theta W/N work. Next distinct gap only on manager assignment.
