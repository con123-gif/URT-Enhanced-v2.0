/*
RUN165 — independent audit of RUN161 direct inverse-Hecke height witness, 30 November 2026.
AGREE (conditional human algebra), PARTIAL (RH). Credit Levent Alpöge, Luke Sernau,
Anthropic collaborators and Claude. No Lean replay, graph change or net source subtraction.
Manager board ab28c0fdbe643232e1635ff1853e01716bbc14b3, mission d659bda372380d2f4ce11ced0abb469a0bff9e64,
ledger c03051f3e883d31cc3a261f8c92b95291dcfd5ce, spine ba29faf539250996d1d3825b45ed74a2c507e60f
(10296 whitespace words), sprint pin 6369213f and lightning pin 915f23be with five linked
checkpoints read. RUN161 candidate blob 920b7520eaaaf63fe4c64e0658fe4f18337532eb.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Direct source reads:
  New/Rows/HeckeValueHeight.lean:154–216 f61d2e3c521863d4f814e3338e37c4e2c2fd1f84
  New/Heights/Heights.lean:19–23,34–60 a18a99e1f76a6e963113cae8f906ddc99814f518
  New/Rows/Separation.lean:83–95 cbd60ebb20b771dc6107f3d54df0397ee7707e4d
  New/Selmer/FitTwists.lean:256–263 c62935a73ccbef6c7fc42f45c83f111e811a5825
  New/Selmer/RankOneDenominator.lean:43–47 18776ac0e6b71a1f66075e9c7276e3aff757f18b
  New/Exchange/AlgebraicPartDefs.lean:249–255 7d791291bd2f9b6e9bd1a21b20254632c3a3606c
  New/Exchange/TriangleLevelExponent.lean:125–155 e1b3a17423c1f003c1d5311ef484638973750ac4
  New/Curve/LiveSum.lean:19–24 3efab3907b063bb2c59d182df981ad62862f8a1b
  New/Columns/SizeEstimates.lean:29–40 0b666c5f3cead375b65b97c6af8a25675486b473
  New/Data/AdmissibleData.lean:131–151 04208a5044bb7cf6464ef142a14d939148bed834

Independent derivation at actual heightLe_inv_ratio assembly (175–196).
Fix D, o, j, p, hE and all flat families and selected V in the source; N is the
positive finite cardinal of StdClasses at chosenLevel (retain native finiteness,
nonempty and nonzero guards). Let S_i=||L_i||² where L_i=Pair.trivialLift H ϑ_i,
S0 its untwisted square, R_i=q2.ratio ϑ_i, Q_i=levelNorm ϑ_i, d=card n-1.
The scalar normalized lift is nonzero and spans the same line as the unscaled lift;
R_i is nonzero and star-fixed. Use the source K at the SAME i and i composed
with star, choosing the two tested forms x,y separately but using the SAME V,
twist and gamma. Let P be orthogonal projection onto L_i. With conjugate-linear
first argument, <x,L_i> conjugate(<y,L_i>)=S_i <x,P y>. Thus multiplication of K
and rank_one_bound give
 |i(V star(V))| l^(-2 F_l) <= |i(N^4 S_i <x,P y>/R_i²)|
 <= |i(N³ S_i/R_i²)| exp(gamma_l).
Divide by the nonzero factor, NOT by an assumed local unit N. Therefore
 |i((V star V/N³)*(R_i²/S_i))| <= exp(gamma_l+2F_l log l).
For EVERY sigma, |sigma(V star V/N³)|<=exp(2B0-3log N), using hV at sigma AND
sigma composed with star (do not assume they commute). Rational N is fixed.

Useful audit refinement for the literal patch: it is unnecessary to destructure
the first two HeightLe witnesses. Put N^-3 into the THIRD witness only; its family
becomes R_i²/S_i instead of R_i²/(N³ S_i). This is exactly the same local product
as the existing third HeightLe constructor. The sharper arch exponent is
2B0-3log N; for the unchanged theorem it suffices to use 2B0 since N>=1.
Existing HeightLe.mul and pow combine with the two original witnesses. This
removes the need to manually unfold their cutoffs; retain the original API.
No proposed Lean line count or build; this is an algebraic simplification of
RUN161's intended literal patch, not a separate candidate declaration.

For full quantifier audit, write a,b for original HeightLe(B0-J,S0) and
HeightLe(x^999,R_i^-1) witnesses, J=sum jetSize(w0). W=a*b²*V*star(V)/N³
is one nonzero complex number chosen before all embeddings. Original ratio and
intAlgPart identities (same pair and rank, trivial level norm 1) give
 p.ratio_i^-1 = (S0/S_i) Q_i^d.
Q_i is a unit at i by original fit coprimality (native o.1 l at the same power
twist); N is NOT necessarily a unit. Thus exact factorization
 W*p.ratio_i^-1=(a*S0)*(b/R_i)²*(V*star(V)*R_i²/(N³*S_i))*Q_i^d
has local logarithmic upper bound e_a(l)+2e_b(l)+gamma_l+2F_l log l.
This is a bound on W times the target family, NOT W alone. e_a,e_b are signed.
Take M >= max of the two eventual cutoffs and ceil(x1), no extrapolation of
individual bounds to every M. gamma sums <=B0 over every finite prime set.
SizeEstimates:29–30 and AdmissibleData:151 give exactly sum_(l<M)2F_l log l=J-dirCost,
using nominalWeight<=a, not w0 in the primeSum. The arch exponent is
A_a+2A_b+2B0-3log N. Total <= (B0-J)+2x^999+3B0+J-dirCost-3log N
<=6B0-dirCost-3log N<=6B0-dirCost, since x^999<=B0 and N>=1.
Hence the stronger bound is valid with ALL original suppliers. No new hypothesis
or independent proof of K, hV, fit, denominator or rank-one projection.
If a proposed proof removes N^-3 while removing it from the family too, the
local bound fails at primes dividing N. Counterexample to that transformation:
N=2 at l=2 gives norm of N^-3 equal to 8; the corresponding valuation shift
is -3. Also rejecting the no-star pairing route, separate local witnesses,
nonnegative signed exponents, and min instead of max cutoff. After projection
identity succeeds merge both K branches into one local product and shift N^-3
to its witness; remaining obligations unchanged (same context); no new graph
scan, native rh_* run or asymptotic proof discovery claim.

Executed below (exact small Gaussian integer identities and rational valuation
exponents; budget/cutoff integer models, not tests of automorphic premises):
{"projection":46875,"wrongStar":33828,"rational":123120,"nonunit":27252,"wrongDen":27252,"wrongConductor":4320,"cutoff":3584,"earlyCutoff":504,"budget":33660}
Run: node this file. JS Number operations here bounded and exact.
Historical jobs API directly fetched for 46167991747,46232195227,46292558378,
46437806433: all 12 completed success. This is not fresh native verification.
No new dispatch, protected workflow edits, or dependency retirement. A1–C3 open;
D/E conditional; native subtraction zero and independent ten-page proof open.
RESUME HERE: hand third-witness-only normalization to URT/integration; require
an actual <=21-line replacement including changed helper costs and same-statement
native replay before any retirement. If no positive-net patch, retain baseline.
*/
function certificate(){
  const ok=(b,m)=>{if(!b)throw Error(m)};
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],scale=(a,s)=>[a[0]*s,a[1]*s],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const inner=(u,v)=>u.reduce((s,x,i)=>add(s,mul(conj(x),v[i])),[0,0]);
  let projection=0,wrongStar=0;
  const zs=[[-1,0],[0,1],[1,0],[1,1],[2,-1]];
  const vs=zs.flatMap(x=>zs.map(y=>[x,y]));
  for(const u of vs)for(const x of vs)for(const y of vs){
    const S=inner(u,u)[0];ok(S>0,"nonzero line");
    const Pnumer=u.map(z=>mul(z,inner(u,y)));
    const h=inner(x,Pnumer),p=mul(inner(x,u),conj(inner(y,u)));
    ok(eq(h,p),"projection conjugate identity");
    for(const N of [1,2,6]){
      ok(eq(scale(p,N**4),scale(h,N**4)),"N^4=N^3*N normalization");projection++;
      if(!eq(scale(mul(inner(x,u),inner(y,u)),N**4),scale(h,N**4)))wrongStar++;
    }
  }
  function v(n,p){let k=0;while(n%p===0){n/=p;k++}return k}
  let rational=0,nonunit=0,wrongDen=0,wrongConductor=0;
  for(const p of [2,3,5,7,11])for(let N=1;N<=36;N++)for(let Q=1;Q<=25;Q++)for(let k=1;k<=4;k++){
    if(Q%p===0){wrongConductor++;continue}
    for(const s0 of [-3,0,4])for(const s of [-2,1,5]){
      let va=-2,vb=3,vv=-1,vs=4,vr=2,vn=v(N,p),vq=v(Q,p);
      let target=va+2*vb+vv+vs-3*vn+s0-s+k*vq;
      let factor=(va+s0)+2*(vb-vr)+(vv+vs+2*vr-3*vn-s);
      ok(target===factor,"signed local exponent identity");
      rational++;if(vn>0){nonunit++;if(target+3*vn!==factor)wrongDen++}
    }
  }
  let cutoff=0,earlyCutoff=0,budget=0;
  for(let A=1;A<=8;A++)for(let B=1;B<=8;B++)for(let C=1;C<=8;C++){
    let M=Math.max(A,B,C);for(let i=M;i<=M+6;i++){ok(i>=A&&i>=B&&i>=C,"joint cutoff");cutoff++}
    if(Math.min(A,B,C)<M)earlyCutoff++;
  }
  for(let B=1;B<=8;B++)for(let X=0;X<=B;X++)for(let J=-8;J<=8;J++)for(let U=-8;U<=J;U++)for(let L=0;L<=4;L++){
    let total=(B-J)+2*X+3*B+(J-U)-3*L;
    ok(total<=6*B-U-3*L && 6*B-U-3*L<=6*B-U,"signed budget");budget++;
  }
  return {projection,wrongStar,rational,nonunit,wrongDen,wrongConductor,cutoff,earlyCutoff,budget};
}
console.log(JSON.stringify(certificate()));
