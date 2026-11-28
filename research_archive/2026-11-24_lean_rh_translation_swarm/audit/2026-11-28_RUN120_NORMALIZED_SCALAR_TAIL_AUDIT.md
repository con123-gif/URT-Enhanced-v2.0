# RUN120 — exact common-normalization scalar tail audit
28 November 2026. Human derivation, exact finite regression and independent audit of actual RUN118 receipts. PARTIAL for human RH; AGREE on the local RUN118 native theorem. Credit Alpöge, Sernau, Claude and collaborators. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. Mission c894234c49cf82dac100631755fe71fc01127a7b, spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e; all five URT checkpoints read. RUN109 46167991747 retained.

## 1. Audit the actual replay, then change direction
RUN117 failed, status blob 7f8a5e60212deba04cb1bbd5d338a001fb357439, log blob 77d43f9b8e9cf286c6071b8a946d4a685006e901: unknown norm_apply_le_norm, sorryAx in gauge, integral and cap. Peer RUN118 replaced the name by norm_le_pi_norm and corrected its trailing-newline source guard. Actual run 46190387839 passed (status b20be07d8a3c6af89cbb9d6159083141992d394c, log c12596cf40704b201ac91d086ed58b357507ecc9). All five probes standard axioms only. Six-root comparison b0e76a674bb9760ade9940ea8f7554e132ffc520 has all 27 checks true, including old determinant absent from all five scalar roots but present in control (mask 1). Root audits 0747a2fe60e20ad581f828a7d349604cb10653db: six exits zero, no missing. Scalar cap root ffb5e2e5d86a625b41dc1502af02b3458f1b3411 has 123922 nodes, 4000691 edges, 145735 extra structural edges, both collectors agree, no sorryAx, no unsafe/partial nodes. Archive receipt 718415945c86eb5dc77d6d00bc9e8f0b8d055752 reports decompressed graph SHA256 verified. These are independently inspected published receipts, not a fresh graph extraction here. All under cathedral-research-state compute/rh-compact-urt-level-scalar-norm-repair2-20261128/outputs/run92. No terminal deletion follows.

Dynamic branches: direct full-lattice scalar replacement is blocked by RUN119's exact inequality J_N>4mfb (peer source 6c864ef9fb80a810baa77b0206fbcf08ec03343a, replay not yet available at inspection). Do not redo peer repair. Recompute at the actual common-family junction: the hybrid does NOT require J_N<=allowedLoss(N); it requires weighted tail rank times scalar cost, as already specified in integration/2026-11-28_URT_HYBRID_FAMILY_BUDGET_CERTIFICATE.md (59fae0d3). Therefore RUN119 does not invalidate that hybrid. Merge local cap and actual q-normalization contexts, and use the slack in the existing gauge supplier before multiplying by rank. This gives a stronger conditional local transport, not a new full family or a shortcut past A/B/C.

## 2. Exact scalar transport through the SAME normalization
Read compact New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a, New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547, New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473, New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48, and New/Seesaw/LiftCharacters.lean db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45.

Fix one native admissible D and the EXACT witness q in Data.short_forms, not an arbitrary rational with the same archimedean size. For each prime p, every place embedding and admissible coprime twist, write e_p=floor(allowedLoss(p)-1_nonsplit(p) gain(p)); its p-adic norm is p^(-e_p). Let phi be an integral ramified column (native integralRamified, no restriction on choice of short generator), and suppose a native gauge supplier gives
  GaugeLe 1 (p^C) (Bmu theta Psi (p^J phi))
with integer J>=0. The gauge is homogeneous, and Bmu, goodProjTranslate, and Theta are linear. Thus before projection
  gauge(q Bmu(p^j phi)) <= p^(C+J-j-e_p).
Consequently the least nonnegative INTEGER exponent justified by this particular upper bound is
  j_p = max(0, J + ceil(C) - e_p).
Proof: since p>1, the bound is <=1 iff j+e_p>=J+C, equivalent to j>=J+ceil(C)-e_p. This is a sufficient bound and optimal only relative to the stated gauge estimate, not necessarily the actual vector. The same seesaw witness S and goodProjTranslate_mem_integralForms in Data.short_forms then give integrality of Theta theta (p^j B_s phi), for every s, using that exact q. No new class representatives and no independent normalization. No division by a possibly zero vector; scalar p is nonzero and the bound holds even for zero. Retain all native coprime and good-datum premises.

At N, put M=mfb, J=(varrho+2)fa. The N branch of allowedLoss has K=4M (retain N not in nonsplitPrimes as in the native level-prime branch). Data.gaugeLe_Bmu_at_N bounds the lift of N^J phi by N^(3M), not N^(4M), using the verified RUN118 Fourier cap and scalar stability of ramifiedColumns. Thus e_N=4M, C=3M, and
  j_N = max(0,J-M) = J-M
using the admissible scale x>=8 and m=2varrho+2, a=xb. The last equality follows since J>4M. The bound at N becomes
  j_N/(4M) = ((varrho+2)/(8(varrho+1))) x - 1/4 <= (x-1)/4.
So the normalized scalar tail can recover the unused M units of p-adic budget at N; no need to pay them twice. This is not a proof that the scalar method replaces the full-column determinant allowance. It is a scalar cap on normalized rows; multiplication by the actual tail rank is still required.

For p in native small nonsplit primes, use Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul with J=jetCeil(p), C=loss(p)-gain(p). The same formula gives j_p=max(0,jetCeil(p)+ceil(loss(p)-gain(p))-floor(3loss(p)-gain(p))). Native loss>=1 makes the recovered slack >=1: floor(3loss-gain)-ceil(loss-gain) >2loss-2>=0. The integer is then at least 1. Hence this tightened cap never exceeds the previous all-small-nonsplit cap. Other primes use the existing zero-loss integral gauge. For every prime, preserve the original q and original twist/good-data scope. This removes no native hypothesis of the prefix, and the actual short-column spanning premise is untouched.

In particular, the previous peer bound sum J_p log p <= x B still suffices for the hybrid tail, since the new j_p<=J_p at every prime. The weighted cap is improved by at least M log N, when the finite set includes N. No assertion of an actual index reduction or global graph deletion. This identifies the next exact proof interface (normalization transport) rather than reopening verified arithmetic or imposing a false uniform per-column condition.

## 3. Executed exact bounded integer checks
Executed the following JavaScript in the connector environment, using bounded safe integers; ceil is taken on small rational numerators/denominators. 244944 floor/ceiling cap checks, 169099 strict minimality controls (one less exponent rejected), 38750 native-scale level checks, zero failures. These are arithmetic regression checks, NOT Lean or actual evaluations of automorphic forms.

```js
let checks=0,neg=0,level=0;
for(let den=1;den<=9;den++)for(let C=-40;C<=40;C++)
for(let e=-8;e<=12;e++)for(let J=0;J<=15;J++){
  const j=Math.max(0,J+Math.ceil(C/den)-e);
  if((e+j-J)*den<C)throw Error("insufficient");
  if(j>0){if((e+j-1-J)*den>=C)throw Error("not minimal");neg++}
  checks++;
}
for(let rho=0;rho<=30;rho++)for(let f=1;f<=5;f++)
for(let b=1;b<=10;b++)for(let x=8;x<=32;x++){
  let M=(2*rho+2)*f*b,J=(rho+2)*f*x*b,j=J-M;
  if(j<0||4*M+j!==3*M+J||j*4*M>0&&4*j>x*4*M)throw Error("level");
  level++;
}
console.log({checks,neg,level});
```
The final level test checks the weaker j<=x M; the sharper ratio above follows exactly from rho>=0, not from finite enumeration. No native executable locally, no rh_scan/rh_prune/rh_auto execution on the new human argument. All prior root graphs and mathematical premises retained.

RESUME HERE / HANDOFF TO INTEGRATION AND MATH: extend the actual Data.short_forms proof to return its existing q valuation equation and the scalar-tail gauge transport on the SAME B_s, using accepted RUN118 at N and the existing local small-nonsplit gauge. Then instantiate the already-prepared nested-family join and audit its complete terminal dependencies. Do not replace the determinant prefix with the uniform scalar; no new RH closure. Preserve the original checked endpoint and all alternate branches.
