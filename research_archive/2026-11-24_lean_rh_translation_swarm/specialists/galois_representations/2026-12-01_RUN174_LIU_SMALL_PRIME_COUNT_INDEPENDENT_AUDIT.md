# RUN174 — independent Liu v1 / small-prime count audit, no additive insertion

1 December 2026. Manager assignment: audit kernel RUN150. **ACCEPT the tightened mathematical count under the retained original premises; REJECT its literal replacement as compression.** The original detector is already audited, and its later OPEN marker is stale. No new RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the formal construction; Baiying Liu for the written exposition.

Intake current mission d659bda372380d2f4ce11ced0abb469a0bff9e64; board bed7e6e995f3f33fee0ef8d0d533cd385487a9ea; ledger e6a27dbf6f3e9af8cda2b970c19ca5b3f39ba075; spine 4a5d6bb91e22a400de64a2377af4780ef8bdd38c; candidate efbcf39be128f98aa9a7a48faa928dff60c3316f. Pinned directives 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52 fetched (1bcc460bf4a9049ab7897dba26b610ab463236ec, c894234c49cf82dac100631755fe71fc01127a7b). Five URT checkpoints fetched (99916ed1a2060ab6df89ed2c5e98304e71e887e3,52b7e4ba0f017c3a381cfa300db940b6cbe514bc,e3ffa2510895ddfda715a50fed35d11c9a1d5352,d1222a0c4b223842a4364dae820ff8caf80e2aee,da755b6ca49f64b39a6c97c120ceb68b8f956cb8). Root AGENTS and swarm/queue/expansion fetched. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Scope and independent source check

Direct source: Lib/Cyclotomic/OddSha/OddShaBound.lean:19–57 (71e1148ba135da7530abe211af57ba8a0d63f195); Lib/ClassField/Global/Avatars.lean:209–235 (dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa); Lib/General/NumberTheory/ClassNumberBound.lean:11–25 (e0078b852468ddabc3c288509bd9a45a79dc4aee). Prior audited ray-class primitive: audit/2026-11-30_RUN161_C1_UNIVERSAL_RAY_CLASS_DETECTOR_AUDIT.mjs, including local power index, cyclotomic discriminant and universal quotient. Keep these inputs, not newly proved. Distinct ComponentBound.lean:367–390 (61d0f229eda03e81c8d89372f05f7444ca45b09b): annihilator uses independent Jacobi choice at :372; large-prime detection at :387 onward, not paid by this argument.

Let M=N*l^2>=4, d=phi(M), K=Q(mu_M), S=places above l, I=index of the local M-power idele condition. Under the original inputs |S|<=d, I<=M^(3d) and |disc K|<=M^d, the number r of cyclic generators satisfies 2^r<=h_K I<=(2^d M^d)^(d+1) M^(3d). Native Avatars proves divisibility of the product of cyclic orders, not just its size; do not change that theorem. Each n_i>=2. The detector set uses at most d+r points even with off-image invFun values; image-only representatives are sufficient for the proof, not a claim of surjectivity.

Taking log base 2 in the positive bound yields r+d<=d(d+1)+(d(d+1)+3d)log2 M+d. Since M^2<=2^M by induction from M=4 (ratio ((M+1)/M)^2<=25/16<2), 2 log2 M<=M. Since d<=M-1, monotonicity of the polynomial in nonnegative d gives

    2(r+d) <= (M-1)(M^2+5M+2) < 2 M^3.

The last difference is M^2(M-4)+3M+2>0, including M=4. Thus #detectors<=M^3<=y^15<=y^20 under N<=y and l<=y^2; y>=1 follows N>=1. No stronger arithmetic premise or reduction of the modulus. Keep original y^20 in all callers. The tighter y^15 is a local bound on this small-prime detector, not a tightened global odd-Sha/trace budget.

Fix points before O,n,e. For any z with l^k z=0, apply the induction hypothesis to lz in the SAME original quotient module, with Selmer membership and evaluations stable under scalar multiplication. k=0 is trivial. With lz=0, G_K acts trivially on the values since it fixes mu_l, and M kills them. The restriction is a locally constant additive homomorphism, unramified off l by restriction of inertia at places above the original places. Universal generator lifts kill it; for g=h a the cocycle law and zero value on a kill z(g). All coefficients, local conditions and fixed-set quantifiers remain as in native source; this handles l=2 and n=0, no oddness or above-l vanishing needed for this universal detector. The common receiver forces l>y^2 only under its original contradiction assumptions. No dependence on e+1 derivative-family cocycle, no division by l.

## Liu provenance and exact downstream seam (not a proof by citation)

arXiv:2611.38136v1, 27 Nov 2026 18:52:49 UTC; abstract page lists only v1 at inspection 1 Dec. PDF https://arxiv.org/pdf/2611.38136 (603 printed pages, visible arXiv v1 stamp in text); rendered pp22–23,31,270–271,274–275,278,355,446,545–546,602 inspected. Alternate https://hexagonmath.org/2611.01134v1 lists v1, dated 28 Nov, PDF served 604 pages; use arXiv page numbering, not an assumed identical document. Liu §24.1 p270–271 uses the same modulus, one detector family before coefficients, y^20 bound and m0-scalar induction instead of the native l-scalar induction. Liu [46] Milne, Algebraic Number Theory v3.08, Thm4.3 (Minkowski); [48] Milne, Class Field Theory v4.03, Ch V Thms5.3/5.5 (reciprocity). These references identified, not independently read in this run. Liu §24.2.3 pp274–275 is the inverse-e component recombination audited in Galois RUN173; §24.3.2 p278 is the separate e+1 derivative construction, citing [62] Rubin, Kolyvagin's system of Gauss sums, Progr. Math. 89 (1991), pp309–324. Keep local J and component parity/quantifiers distinct.

Downstream check: Liu §3.4 p22, Lemma25.1 (pp280–281), §28.5 and §32.2 require same-family normalized Selmer tests and separate trace multipliers. Prop32.1 p355 requires original integral tests perpendicular to all false-lift spaces; its trace coefficient bound includes sel, ramification, local and error contributions. §38 p446 requires one twist per coefficient place for all signed critical pairs; §45 pp545–546 uses this same twist at both conjugate embeddings and the fixed completed basis with common scalar. Native New/Selmer/FitTwistsExist.lean:24–end da769eba595af2f883eed9b82dbd322a521aea14 chooses a single tau per kappa by exists_mFoldTwist_selmerLengthLe and uses exists_length_shaOdd_le in aggregate row/crude-unit budgets. New/Endgame/LongForms.lean:63–71 9eff36cf003ac398fbd24361e80e95a03d0b0e05 consumes exists_isFitFamily in the lower covolume estimate. This is the exact relevant arithmetic connection; the tighter detector alone neither establishes that fit family nor the trace/period/determinant suppliers. No new proof of them; don't transpose Liu's constants.

Prop5.3 p31: from c<=n(A-mR+L), delta<=D I0 and D(A-3L)<=c+2delta, one obtains nmR<=(n-D)(A+L)+D(4L+2I0). Dropping the deficit requires n<=D and A+L>=0; then n>=D/2 yields mR<=8L+4I0. Correct conditional cancellation, not a replacement of the difficult two bounds. The manager/editor own the native H sign and scalar rewrite; do not duplicate them.

## Actual verification and editorial decision

Independent exact JS regression: M=4..10000, 9997 power guards, 9997 polynomial differences; all 44847 degree cases for 4<=M<=300 and 1<=d<M; 497 exact totients for M=4..500; 1624350 scale triples 2<=y<=50, 1<=N<=y, 2<=l<=y^2 (all integers, not just primes). These are finite checks of the elementary estimate, not validation of class field theory. Reproduce:

```js
let guards=0, degreeChecks=0, scaleChecks=0, exactTotient=0, strictChecks=0;
const ok=(x,msg)=>{if(!x)throw Error(msg)};
for(let M=4n;M<=10000n;M++){
 ok(M*M<=2n**M,"power guard");guards++;
 ok(2n*M**3n-(M-1n)*(M*M+5n*M+2n)===M*M*(M-4n)+3n*M+2n,"identity");
 ok(M*M*(M-4n)+3n*M+2n>0n,"strict");strictChecks++;
 if(M<=300n)for(let d=1n;d<M;d++){
  const rhs=2n*d*(d+1n)+(d*(d+1n)+3n*d)*M+2n*d;
  ok(rhs<2n*M**3n,"degree bound");degreeChecks++;
 }
 if(M<=500n){let t=M,n=M;for(let p=2n;p*p<=n;p++){if(n%p===0n){t=t/p*(p-1n);while(n%p===0n)n/=p}}if(n>1n)t=t/n*(n-1n);ok(t<=M-1n,"totient");exactTotient++;}
}
for(let y=2n;y<=50n;y++)for(let N=1n;N<=y;N++)for(let l=2n;l<=y*y;l++){
 let M=N*l*l;ok(M>=4n&&M**3n<=y**15n&&y**15n<=y**20n,"scale");scaleChecks++;
}
console.log({guards,degreeChecks,scaleChecks,exactTotient,strictChecks});
```

Fresh literal gate: {"sha":"4a5d6bb91e22a400de64a2377af4780ef8bdd38c","old":109,"new":112,"unique":1,"reverse":true,"links":true,"opens":42,"openPreserved":true,"spine":13222,"projected":13225}. The peer candidate is mathematically valid but costs three additional words; no insertion and no compression credit. The original accepted paragraph at live line 67 suffices (N<=y in scope). The phrase "hZ and small-prime detector OPEN" in the derivative paragraph is stale for the detector; hZ separately audited by RUN173 but must be reconciled only with its actual proof at line 63. Editor should replace the stale detector status after scope check, without re-adding the argument or deleting hP,h2,h3, all six J outputs, tame-generator, cyclotomic existence/rigidity and local valuation/character suppliers. Distinct small-prime and hZ premises remain linked to their own evidence.

Adaptive route: compare Liu local count to existing native same-context ray-class bound, reject duplicated derivation; tighten elementary inequality using actual totient guard, reprice literal candidate and reject additive rewrite. Do not reduce M, change O or choose a new evaluation family for each exponent. Then trace to the existing aggregate fit budget, not an independent period proof. No native replacement, new rh_scan/prune/reduce/auto/frontier run, full graph scan, terminal dependency/axiom retirement or general O(N) proof discovery. Historical baseline 46167991747 directly reread: jobs 141049757839,141049807770,141054376890 completed/success. No new Lean compilation or dispatch; frozen endpoint and original/reduced graphs preserved. No canonical edit; net native subtraction zero.

RESUME HERE: editor reconcile stale small-prime marker using the existing audited paragraph, preserve y^20 and all separate primitive suppliers, and integrate hZ once using RUN173. Galois next take the manager's next distinct arithmetic audit; no repeat of RUN150 or scalar cancellation. Ten-page proof remains incomplete.
