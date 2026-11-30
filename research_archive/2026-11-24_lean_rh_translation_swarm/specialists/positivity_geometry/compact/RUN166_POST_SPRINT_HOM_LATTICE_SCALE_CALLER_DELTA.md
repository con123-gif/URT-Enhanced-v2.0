# RUN166 — Hom-lattice separation scale at the actual sparse-theta receiver
30 November 2026. Human caller derivation, independent audit pending; credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. No independent RH discovery.

Manager board 2dd926a74030e80c29fe089c814dcde3042e3ddf (18:12) assigns NaturalFormNear:136–141; current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 310ffc08b1c547e8d75a1e5062b775535905c870, spine 704360e15b419c81cc3e71a1dd01b40a3a94d5a4. Historical sprint 1bcc460bf4a9049ab7897dba26b610ab463236ec, lightning c894234c49cf82dac100631755fe71fc01127a7b and its five linked checkpoints read. Reuse RUN165_POST_SPRINT_SELECTED_POINT_DEPTH_RECEIVER.md and original near-maximum fallback. This supplies the existing C2 sparse approximation receiver, not a new alternative manuscript.

## Manuscript-ready substitution
Let S be the carrier at the chosen point x_car, T the padded target at sum(g,1), n=card CarrierIndex, n'=card(RowIndex ⊕ PadIndex j), f=D.f, d=P.d, N=N1*d, G=gProd. Keep the actual same D, j, x_car and moving g; write x for the numerical scale D.x, not the carrier point. The two first minima satisfy
    lambda_S >= (5 b x1)^(-1/2),
    lambda_T >= (5 b^24)^(-1/2).
The first is xl _ le_rfl from the existing carrier near-maximum selection with c=D.x1; the second is hl on the moving input, unchanged by adjoining the two definite standard blocks at identity: the first minimum of an orthogonal sum is at least the minimum of the component minima, and each definite block has first minimum 1. The latter follows from the product formula for the nonzero integral signed norm of a rational lattice vector and the cut-off at 1. Keep the native lattice and sign assumptions. Do not identify the carrier point with g or replace x1 by b^23.

Set C=6N f^2 n^3 n' (shortBasisConst E n N times n'n). For a nonzero rational map A in the Hom lattice choose the E-basis columns Y of S supplied by the original transference theorem, each in its base lattice and of archimedean norm <=6N(fn)^2/lambda_S. This is an E-basis of short lattice vectors, NOT an asserted integral O_E-basis. Since AY is not zero, at least one Ay_j is a nonzero vector of T's base lattice (integral finite matrices, denominator 1). Each archimedean operator norm of A is <=nn' times the full Hom arch-coordinate norm by the entrywise bound; applying it place by place and taking the combined Euclidean norm gives
    lambda_T <= ||Ay_j|| <= C ||A||_Hom/lambda_S.
Because lambda_S,lambda_T<=1 and C>=1, the same lower bound is valid after the cutoff at 1. Thus lambda_Hom >= lambda_S lambda_T/C >= 1/(5 C b^(25/2) sqrt(x1)).
This reconstructs SparseThetaSum:99–112 using the exact original short-basis and coordinate-map suppliers; no new transference constant claimed.

In NaturalFormNear the scalar is c0=N1/(piGBar^2) with nonzero denominator, whose absolute value at every infinite place is N1/G: piGBar*star(piGBar)=G. (The proof name v0 at 94 is a nonzero proof for that square.) The original modulus kernel integrality premise is separate and unchanged. The Weil datum has j_Weil=-1/sqrt(-d), Im Phi_w(j_Weil)=d^(-1/2) by the CM type/positive imaginary normalization. Hence the required separation premise hm in SparseThetaSum:135, with m_sep=b^7 x, follows if
    b^7 x N1/G <= d^(-1/4)/(5 C b^(25/2) sqrt(x1)).
We used sqrt(2pi)>=1 in the sufficient inequality, not a reversed estimate.

For explicit scale payment put X=log x, Y=log x1, L=log b, A0=P.c. AdmissibleData:29–30 gives log L>=10^12 A0, X>=100 log L, Y>=10^6 X, L>=10^6 Y, and Magnitudes:21 gives A0>=64, N0,d<=A0. Thus X>=8, log d<=X, log 5,log 6<=X. Magnitudes:146,151,155 and Different:44 give log t<=5X+8<=6X, log f<=11X+log L/5+A0<=12X and log N1=log N0+log(towerDeg)<=12X. In the actual caller n,n'<=t (h4,n). Consequently log C<=log6+log N1+log d+2log f+4log t<=62X. From g_mem both primes >=b^10, hence G>=b^20. Divide the desired sufficient inequality by its positive right hand side BEFORE estimating:
    R = 5 C x N1 d^(1/4) sqrt(x1) b^(39/2)/G
      <= 5 C x N1 d^(1/4) sqrt(x1) b^(-1/2),
    log R <= (305/4) X + Y/2 - L/2 < 0.
Strictness follows directly from the two million-fold inequalities: 305X+2Y < 2L. This proves the required hm for every infinite place, in the same data and at the original receiver. No unspecified asymptotic cutoff or changed level. Retain q=2*nStar D and the original separate strict cardinality guard f n n'<q, positivity, Q homogeneity, finite modulus integrality, and the analytic sparse-theta theorem; no implication that this calculation alone proves exists_fNatural_approx.

## Adaptive search and evidence
Initial choices: replace both depth scales by a universal weaker bound (loses the half-power margin); rederive transference (expensive retained primitive); use the two distinct existing first minima and existing short-basis supplier. After sum-minimum propagation both definite components reduce to 1, so merge those states. After exact piGBar norm cancellation the archimedean inequality is independent of w; merge the place-indexed scalar obligations. Recompute resistance: only the one ratio remains. Retain G>=b^20 from the original two primes; exponent 19 instead would change the decisive b exponent from -1/2 to +1/2 in this payment. Reject that weakening. This is local source-matched navigation, not a fresh full terminal graph scan or general O(N) proof discovery. The finite graph/Lean engines were not run here; no actual dependency deletion or compiler acceptance.

Direct pinned source blobs read:
- New/Rows/NaturalFormNear.lean 2393479c4efe2c146f1251298992c00021cba4c8 (67–78, 94–115,136–141)
- New/Rows/SparseThetaSum.lean 7c3ab33ebfb2e34b81e79db63a2decc029146d53 (93–112,130–148)
- Lib/Adelic/Transference/MassBasic.lean ab9b5714cab038182220a2e1631a96f2de1ddf78 (70–99)
- Lib/Adelic/Reduction/FirstMinimum.lean 701ad5475dc3fe1156447ce513009f9a57be6525 (30–45,77–90)
- Lib/Adelic/CuspForms/Definite.lean 18f92e60bb23286d153d2263d7d91f8bd31625c5 (11–18)
- New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834 (19–75)
- New/Data/Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e (21–22,129–165)
- New/Data/Different.lean 44f64349db3642e89b752cc92979999edac5c185 (43–44,329–332)
- New/Data/WeilDataOfE.lean 8baa0621fbd228428a1226da1a8e98aa1251740d (225–243)
- New/Seesaw/IndexTypes.lean 10e0416c5d653fedde38fcd6bf895a2127a3e1a0 (piGBar_mul_star)
- Lib/DiscreteSeries/Holomorphic/NearMaximum.lean dbbca26cdd462dedf352f136a493f43596ba68f1 (27–31).

Executed exact BigInt scalar coefficient/boundary check, not a test of transference or the native theorem:
```js
const X=1n,Y=1000000n,L=1000000000000n;
const rankCost=1n+13n+24n+24n;
const total4=4n*(1n+rankCost+1n+12n)+1n;
const margin4=2n*L-2n*Y-total4*X;
if(rankCost!==62n||total4!==305n||margin4<=0n)throw Error("scale");
const power2=2n*7n+25n-2n*20n;
const badPower2=2n*7n+25n-2n*19n;
if(power2!==-1n||badPower2!==1n)throw Error("exponent");
```
Actual output rankCost=62, total4=305, margin4=1999997999695, power2=-1, badPower2=1. Normalized boundary checks homogeneous scale coefficients only; not a sample of admissible D. Actual job-list reads for 46167991747, 46232195227, 46292558378, 46437806433: each pick/run/record completed/success, 12/12 frozen receipts. Not a replay of this result. Current spine read 10413 whitespace words. Verified net source subtraction zero; no native compile, independent audit or full RH completion.

## RESUME HERE
Manager/editor/audit: independently check this exact Hom receiver, especially the two distinct scales, sign and factor in the Weil datum and E-basis (not integral basis) guard. Positivity next: at SparseThetaSum:140–159 reconstruct the actual finite Fourier projection and separated nonzero support from the original modulus integrality, carrying the now-paid separation premise without reopening the Hom/depth argument. Retain separated inverse-power sum and oscillator estimate until paid. HANDOFF manager/editor/audit.
