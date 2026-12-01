# RUN174 — independent audit of RUN180 uniform torus quotient receiver
1 December 2026, theta lane. **ACCEPT, scoped human mathematical audit** of the exact existing supplier `theta_normalisedTorus_le` under the retained mixed-model, Wiener and strict-rank count hypotheses. This is not a fresh proof of the count theorem or a native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

Intake: current manager board 5271e39418ba88e058cea942ba7ead42fd2afbe7 (09:12 GMT), mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 4fa82ef615bfd42793719b54b4f68c21cc723a96 (13474 whitespace words), ledger fdc9cdf394df93ed64cb9d6d20c7bafa07a29073. Peer RUN180 blob c6af646efbe7dcaaa911f5a194335712aaf7184b. Read protocol/queue/expansion/root AGENTS, both exact mission revisions 6369213f644dce0fd862090490e048b4723ba17e (blob 1bcc460bf4a9049ab7897dba26b610ab463236ec) and 915f23bed902066111065dbdf0c5c3342d15fb52 (c894234c49cf82dac100631755fe71fc01127a7b), five URT checkpoints 99916ed1/52b7e4ba/e3ffa251/d1222a0c/da755b6c. Follow the current board, not the prior theta jet assignment; RUN173 already accepted at its own caller.

## Independent derivation at the actual receiver
Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Original variables E CM with WeilData, complete splitting P of S with p isotropic indices and zero complement, target T of rank r, strict 2p<r, original datum space/norm. Write X=T.x, H=G.mat(h), R_h=X H X^{-1}, D_a=dyadicDiag(a), a in N^p, d=numInfPlaces E, b=2^d. All labels xi are in Mat_(r,p)(E), including zero and rank-deficient labels. Let W=P.homSource T, theta0 the bounded theta functional on Hom(0,T).

1. **Frame and scalar** (ZeroTermHeight 20–26,116–142; PairSplitting 264–282,325–328). Since complete splitting gives card n=2p, the split twist is exactly upsilon^p and the Levi formula uses characters 1,1 after restriction. The original theta expansion reads sourceTerm at X^{-1}xi_A. Apply the Levi formula to the ordered commuting pair actions; it sends that argument to H^{-1}X^{-1}xi_A D_a. The conversion sourceTerm(T,X^{-1}Y)=mixedTerm(W,vec(Y)) requires Y=X times that entire argument. Therefore the label is vec(R_h^{-1}xi_A D_a), not vec(H^{-1}X^{-1}xi_A D_a). The normalized torus scalar is b^{-r sum a_i}; at each complex infinite place |2|_idele=4 and finite components are units, so sqrt(ideleAbs det D_a)^r=b^{r sum a_i}. These cancel exactly before the triangle inequality. The space character has modulus 1 and the residual pair action on the zero Hom space is trivial. By linearity of theta0, each transformed theta summand has exactly the norm of theta0(mixedTerm(W,phi(xi)) f) with phi(xi)=vec(R_h^{-1}xi_A D_a). No commuting D_a through a non-square label or through X is used.
2. **One compact and one constant** (ZeroTerm 583–590, PairSplitting 280–282). Fix B compact and M finite from exists_tsum_mixedTerm_le *before* choosing h,a,f. The additive map phi is valid; it happens to be injective, but the Wiener bound needs only additivity. Absolute theta sum and bounded theta0 give |theta(omega(1,h) A_a f)| <= ||theta0|| M ||f|| #phi^{-1}(B). This is an inequality of extended nonnegative reals; finite count below legitimizes the ordinary finite bound. No unsupported uniform operator bound on A_a.
3. **Exact recovery and count** (ZeroTermHeight 128–142). Q is the closed archimedean unit ball times integral finite matrix box of size p by p. For every a>=0, D_a^{-1} lies in Q (each archimedean diagonal entry <=1; finite identity). Omega={vecToMat(v) C : v in B, C in Q} is compact by continuous image of compact product. If phi(xi) is in B, then R_h^{-1}xi_A=(vecToMat(phi(xi))) D_a^{-1} belongs to Omega. Thus phi^{-1}(B) is a subset of the *same rational label set* counted by K(h)=#{xi:R_h^{-1}xi_A in Omega}. Use the identity inclusion, not an image count that might lose multiplicities. For fixed h, xi_A lies in R_h Omega compact, meeting the diagonal rational lattice in a finite set. This also covers a=0, p=0 (one empty matrix), and rank-deficient xi. Under 2p<r the target rank is positive; do not broaden the torus theorem to rank zero just because the general count lemma has an empty-rank clause.
4. **Measure and quotient** (SpaceDefs 277–291; Reduction/Defs 35–40,67–131). For every xi, h -> R_h^{-1}xi_A is continuous, Omega closed, so the preimage indicator is Borel; K is the countable sum over the countable number field label set. Source explicitly constructs measurable encard by measurable_pi_iff; both constructions refer to the same native G. For gamma rational in U(T.J)(E), R_(ratEmbed(gamma) h)=gamma_A R_h, and (gamma_A R_h)^{-1}(gamma xi)_A=R_h^{-1}xi_A. Since gamma is invertible over E, xi -> gamma xi is a bijection of the full label set. Hence K is left Gamma-invariant; the same N below is also invariant. This is not needed to add an abstract quotient Borel descent assumption: the actual Space.quotMeasure is the Haar measure on G weighted by its fixed counting cutoff. No choice of representative or finite-volume/probability normalization is introduced. If working on an actual quotient, local charts of the closed discrete subgroup suffice; native G-measurability is all this proof needs.
5. **Same integrable majorant, all quantifiers.** The original Space.lintegral_encard_ne_top applies to this SAME T, Omega, p, using 2p<r, yielding int K dT.quotMeasure < infinity. Thus N(h)=||theta0|| M K(h) is measurable, finite-integral and satisfies the exact original contract:
   
       forall h,a,f: |theta(omega(1,h) A_a f)| <= N(h) ||f||.
   
   This holds simultaneously, not after choosing a/f, and the ordering of the finite factors is immaterial. The native count theorem, Wiener estimate and bounded theta are retained, not inferred from a finite experiment.

## Downstream interfaces and limits
- SiegelWeilFormula:20–31 obtains N and separate summable zero-term bounds, uses A_0=1 for ordinary integrability. At 39–66 the dominated-convergence product is N(h) times the actual compact-set supremum of the displacement, bounded by a fixed multiple of N. Do not confuse this with the separate Lagrangian summability majorant b_L from exists_summable_zeroTerm_bound. That remains the character-boxes lane's open supplier.
- RallisInner/SharpData:150–195 invokes both siegel_weil and theta_normalisedTorus_le (line 167). Its N may be chosen to be the same witness for this graph splitting; no claim the independent existential calls must definitionally pick equal N. H at a=0 bounds the actual doubled datum. Preserve separate absolute integrability estimates for the Lagrangian/operator sum and theta product, the original cutoff/quotient, graph-clean hypothesis, rapid functions, separate characters, measure transport, and both Fubini guards. No inference of one majorant from the other, no signed interchange from mere conditional convergence.
- ACCEPT the peer's compact manuscript-ready handoff with the original quantified supplier premises. In the live C_N paragraph incorporate only if editor/manager requests at the single existing receiver; not an extra proof variant, and no measured net saving here.

## Independent exact finite control (executed JS)
A rectangular 3-by-2 label model, not the peer's square 2-by-2 regression, uses integral unimodular shears and exact BigInt arithmetic. It enumerates the exact preimages of the box {-1,0,1}^6 under dyadic scaling, checking frame, recovery, rational relabel and expected count. The empty column case is checked separately. This does not simulate the unitary/adelic or analytic hypotheses.
```js
const mul=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0n)));
const eq=(A,B)=>A.length===B.length&&A.every((r,i)=>r.length===B[i].length&&r.every((v,j)=>v===B[i][j]));
const I=()=>[[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]];
const shear=(i,j,k)=>{let A=I();A[i][j]=BigInt(k);return A};
const pair=(i,j,k,u,v,l)=>[mul(shear(i,j,k),shear(u,v,l)),mul(shear(u,v,-l),shear(i,j,-k))];
const frames=[pair(0,1,2,1,2,-1),pair(2,0,1,0,2,2)],gs=[pair(1,0,1,2,1,2),pair(0,2,-1,1,0,1)],gammas=[pair(2,1,2,0,2,-1),pair(1,2,1,0,1,1)];
let box=[];for(let a=0;a<729;a++){let t=a,v=[];for(let k=0;k<6;k++){v.push(BigInt(t%3-1));t=Math.floor(t/3)}box.push([v.slice(0,2),v.slice(2,4),v.slice(4,6)])}
let recovery=0,frame=0,relabel=0,nontrivial=0,wrongFrame=0,inclusion=0,empty=0;
for(const [X,Xi] of frames)for(const [H,Hi] of gs)for(const [G,Gi] of gammas){
 let R=mul(mul(X,H),Xi),Ri=mul(mul(X,Hi),Xi),embed=mul(mul(Xi,G),X),R2=mul(mul(X,mul(embed,H)),Xi),R2i=mul(Ri,Gi);
 if(!eq(R2,mul(G,R)))throw Error("ratEmbed");
 for(let a=0;a<=2;a++)for(let b=0;b<=2;b++){
  const d=[2n**BigInt(a),2n**BigInt(b)];
  let count=0;
  for(const V of box){if(!V.every(row=>row.every((q,j)=>q%d[j]===0n)))continue;
   const U=V.map(row=>row.map((q,j)=>q/d[j])),xi=mul(R,U),xi2=mul(G,xi);
   if(!eq(mul(Ri,xi),U)||!U.every(row=>row.every(q=>q>=-1n&&q<=1n)))throw Error("recovery");recovery++;inclusion++;
   const scale=A=>A.map(row=>row.map((q,j)=>q*d[j]));
   const S=scale(mul(mul(Hi,Xi),xi));
   if(!eq(mul(X,S),V)||!eq(scale(mul(Ri,xi)),V))throw Error("frame");frame++;
   if(!eq(S,V))wrongFrame++;
   if(!eq(scale(mul(R2i,xi2)),V))throw Error("relabel");relabel++;
   if(!eq(xi,xi2))nontrivial++;
   count++;
  }
  let predicted=3**(3*Number(a===0)+3*Number(b===0));
  if(count!==predicted)throw Error("count");
 }
 const z=[[],[],[]];if(!eq(mul(R,z),z)||!eq(mul(R2i,z),z))throw Error("empty");empty++;
}
console.log({frame,recovery,inclusion,relabel,nontrivial,wrongFrame,empty,box:box.length,configurations:8*9})
```
Actual output: {"frame":6728,"recovery":6728,"inclusion":6728,"relabel":6728,"nontrivial":6624,"wrongFrame":6528,"empty":8,"box":729,"configurations":72}. Wrong frame is a negative control, not a failure of the accepted identity.

## Source hashes and receipts
Direct pinned reads: Lib/SiegelWeil/Formula/ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8:1–50,105–150; Lib/Weil/DualPair/PairSplitting.lean 7060d2715dc64318e5f657357bce32c32bf11772:60–100,245–335; Lib/Adelic/Unitary/SpaceDefs.lean d1a1e309a47cc3184b7a8697544f5ac4b38c50bd:250–305; Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5:35–135; Lib/Weil/MixedModel/ZeroTerm.lean e26a6037c53efb630f1dd8cf959aef3e0855fc5d:570–611; Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e:180–220; Lib/SiegelWeil/Formula/SiegelWeilFormula.lean 4277ff0a84d10e7e1f73516d9ff76505072899ea:20–95; Lib/SiegelWeil/RallisInner/SharpData.lean ea9f665a9a89411f1353d098ff2e0a4e59a719f5:150–195. Source uses exact named dyadicDiag_inv_mem and determinant simp at receiver. Historical RUN109 actual job list directly reread: 141049757839,141049807770,141054376890 all completed success. Persisted rc0 per current board. No new native compilation, CI dispatch, rh_scan/prune/reduce/auto/frontier or full graph traversal. No native candidate, axiom change or dependency retirement. Native net reduction zero per board, manuscript count 13474, cumulative scoped accepted passage cuts 178 (not net), human A1–C3 OPEN, D/E conditional. No claim of independent RH discovery.

Adaptive route: first consider unframed mixed argument and direct operator norm bound; reject wrong frame by exact source conversion and negative control, reject separate A_a bound because normalization cancels at the term rather than the operator. After exact source/Levi merge, remaining resistance is compact inverse recovery plus one counting supplier; no repeat radial estimate. After measurable count and rational relabeling, reuse a=0 for both actual downstream interfaces; do not merge distinct b_L/absolute-integral obligations. No general O(N) proof discovery claim.

RESUME HERE: manager/editor receive this scoped ACCEPT once at the existing C_N receiver. Next theta action: consult current manager board for a distinct unpaid supplier; preserve character boxes' separate b_L assignment and do not repeat RUN175–180 or marked jet audits. HANDOFF manager/editor/character boxes.
