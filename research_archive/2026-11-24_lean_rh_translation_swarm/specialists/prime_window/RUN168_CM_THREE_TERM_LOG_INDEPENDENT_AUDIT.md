# Prime-window RUN168 — independent marked CM logarithm and Frobenius audit
1 December 2026. **Accepted scoped human derivation of norm_coeff_le_of_deriv, the nonsplit second conjunct of exists_formal_parameter, and thetaProducts_normal_form**, with the original CM formal-height, Hasse, integral-parameter, local-height/isogeny and frame arithmetic suppliers retained. This is the independent audit of theta RUN168 (blob ef60c1be528a80729eb56e5cd2fd659e01906367), not an audit of the subsequent Schur collision bound. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 04:12 GMT, spine 6b2f8a237230d378048e0f0eed81112e3ed0fc51 (13123 whitespace words), ledger reread 02aa6c8f0a44f609d4693f80e904f7e602489e25. Both pinned directives, five URT checkpoints, root AGENTS and handoff protocols fetched. Reuse independent coordinate audit RUN167; no duplicate ordinary-jet work.

## 1. Independent verification of exceptional coefficients
At FormalParameter:72–95 normalize |p|=p^-1, q=p^e, Q=q−1, e=1 or 2, p>=13, P=varpi^Q, |P|=p^(-e/2), varpi nonzero. Retain n',Z' integral, n(0)=0, m_0=m_1=m_2=0, m'=nZ', Z supported (beyond its constant) in degrees 1 mod Q, Z_q=−1/P. The coefficient at supported k=p+1+QI has k mu_k=p P^I (nZ')_(k−1). Any other supported nonnegative degree below p+1 is 2 for e=1, and vanishes; e=2 has none. The summand indexed J>=0 has r=p+Q(I−J)>=1 and derivative factor (1+QJ)Z_(1+QJ). Thus J<=I+1 (the extra J=I+1 only for e=1). Put a=v_p(k), c=v_p(r). The term J=1 has EXACT norm |qZ_q|=p^(-e/2); all others have norm <=1. Since |n_r|<=p^c, the desired inequality is
    2(a+c)<=2+eI+e[ J=1 ]−e[ I>=2 ].
For I=0, a=0 and c=[J=0]; I=1, a=1 and c=[J=1] (k=p+p^e); I=2,3, a=0 and c=[J=I]. These follow from residues 1−I and J−I modulo p and the explicit positive k,r. All permitted J checked including I+1. For I>=4 set L=floor(log_p(I+1)). Both k and r are <=q(I+1), hence a,c<=e+L. If L=0, 4e<=2+e(I−1); if L>=1, p^L>=4(L+2)+1 (base p>=13, multiplication by p propagates), so I>=4(L+2), and 4(e+L)<=2+e(I−1). Therefore all terms obey the bound, and ultrametric summation preserves it, proving the two integral exceptional coefficients and the integral divided tail. At e=1,I=J=1 the plain derivative bound fails (4>3), so the exact qZ_q factor cannot be silently weakened. This is a valuation-budget counterexample, not a counterexample to the theorem.

## 2. Same logarithm, same scale, exact torsion exponent
At FormalParameter:212–248 retain the nonsplit cases e=s=1,p=d or e=s=2, the original log theta L(0)=L'(0)=0, L''=L2+xi, xi=taylorVia translatedWp, |iota(sqrt(-d)) L2|<=1, and RUN167's inverse Z,T,S. Put L1=L−(L2/2)X²; xi(0)=0, L1=O(X³), L1''=xi in the integral parameter ring. Set m=L1(Z), n=L1'(Z); chain rule and integral Z' give the previous premises. The support equivariance Z(zeta X)=zeta Z(X) makes the weighted projection commute with substitution; the inverse identity Z(varpi S)=varpi X transports the two exceptions and divided tail exactly. For kappa0=varpi^(p+1)/p,
    psi=kappa0^-1 rescale_varpi(proj_(p+1 mod Q)L)
       = u0 X² + b1 S^(p+1) + b2 S^(p+q) + P R.
All displayed coefficients and R integral. In the ramified case u0=p L2/(2P), since |L2|<=p^(1/2), |P|=p^-1/2, |2|=1. Inert: u0=0 because degree 2 is not selected. Since q=p²>p+1 and Z=X+O(X^q), every f in phiSeriesRing satisfies |f_p|<=1 by f(Z) integral. Then |[X^(p−1)] f'|<=1/p<1, exactly the premise of CMLattice.one_le_norm_coeff_translatedWp_nonsplit (FormalHeight:135–137). The resulting |xi_(p−1)|>=1, together with b1=p[L1]_(p+1)=xi_(p−1)/(p+1), gives |b1|=1. Do not transfer to ramified p=q.

For primitive Q-th root zeta, LogTheta:115–130,144–149 gives the pair (zeta^(-i),zeta^(-i(p+1))) in normPairClosure. Dilation by zeta^i preserves phiSeriesRing (the generator's dilates are integral in that ring). Consequently
    G=prod_i exp(zeta^(-i(p+1)) L(zeta^i X)−L(X))
      =exp(Q(proj_(p+1 mod Q)L−L))
belongs to the ring. This is weighted, not the ordinary invariant average. For every natural n coprime to p, n>0; the integer isogeny delta=nQ is nonzero, prime to p and has degree (nQ)^2. If ny in Lambda, delta y in Lambda by integer multiplication. IsogenyIntegrality:140–145 yields rescale_(nQ)(U_y theta)=exp(−(nQ)^2 L)u_y. Rewrite as exp(−(nQ)^2 proj L) G^(n²Q)u_y; the sign and exponent n²Q are mandatory. For f in phiSeriesRing, rescale_varpi f=(f(Z))(varpi S) integral. Thus N=(nQ)^-1, kappa=−(nQ)^2 kappa0, and V_y=rescale_varpi(G^(n²Q)u_y) integral give the exact receiver
    rescale_varpi(U_y theta)=rescale_N(exp(kappa psi)V_y),
    |N|=1, |kappa|=p^(e/2−1/(p−1)).
Here N,kappa independent of y, varpi,P,S,psi independent also of n; kappa is not chosen separately for each factor. |kappa P|=p^(-1/(p−1)), matching the next caller. All exponential identities are formal, with zero constant exponent.

## 3. Actual null-cone and marked derivative receivers
ThetaProducts:43–79,86–143: retain exact thetaProducts(delta=1), finite frame of length M, |iota b|=r<=1, p coprime M,n and every ny_i in Lambda. For i=(j,c) let L_i=sum_v z_(v,j)X_(v,c) with z_(v,j)=N iota(b conj Phi_v(w_j)) integral by exists_frame_rows_frob (not a new proof of frame arithmetic). Then thetaProducts after rescaling equals exp(kappa Psi)V, Psi=sum_i psi(L_i), V=prod_i V_(y_i)(L_i) integral, Psi(0)=0.

For the null cone, substitute the original arbitrary finite-variable integral zero-constant series Z_x. Work in the characteristic-p quotient killing (P) and degrees >B; more precisely the native proof uses the coefficientwise sub-multiindex ideal at the requested monomial, while the total-degree quotient suffices because the native coupling hypothesis quantifies over ALL such characteristic-p ring maps. The map kills all scalars with norm <=|P|, not merely norm <1; p belongs to (P). Write t_i=S(L_i) after substitution, t_i−t_i^q=L_i. Iteration terminates in the quotient since all constant terms vanish. For each j>=0 with j odd or p=d the frame identity yields
    sum_i L_i^(p^j) L_i = beta^(p^j+1) M sum_(v,c) Z_(v,c)^(p^j) Z_(placeOfInt(s,−p^j)v,c)
where beta=N iota b is interpreted in the quotient. This is zero by the original coupling map hypothesis if j<=log_p B; otherwise by degree. For any exponents a,b, sum_i L_i^(p^a)L_i^(p^b) is the p^min(a,b)-power of the corresponding sum at |a−b|. In the two terms t_i^(p+1),t_i^(p+q), exponent differences are odd when e=2, because the exponent indices are 1+2u versus 2v or 2+2v. If e=1 all differences allowed (including the quadratic term at j=0). Thus Psi=0 in that quotient; each requested coefficient has norm <=|P|. With Psi zero constant and |kappa P|=p^(-1/(p−1)), Legendre's factorial estimate v_p(l!)<=l/(p−1) proves integrality of exp(kappa Psi) at the cutoff, and multiplying V preserves it. No assumption of analytic convergence.

For chi=-1,r=1 reduce to the residue field (not the preceding principal-ideal quotient in the ramified case). Now u0=0, b1 unit, and differentiating t_i−t_i^(p²)=L_i gives dt_i=dL_i. Derivative of the b2 term vanishes in characteristic p and the b1 term gives b1 t_i^p dL_i. Expand t_i^p=sum_(l>=0) L_i^(p^(2l+1)) coefficientwise. At X_(y,c)^(p^j), j odd, the partial derivative indexed x equals b1 times the frame pairing sum_jframe z_(y,jframe)^(p^j) z_(x,jframe), for equal c, and is zero for unequal c. Pairing is beta^(p^j+1)M precisely if placeOfInt(s,−p^j)y=x; beta, M and b1 have nonzero residue. Monomial degrees p^j strictly increase and distinct variable labels give distinct monomials, so no cancellations between exponent/label pairs. This proves the exact iff in ThetaProducts:141–143, not the later Schur collision receiver.

## 4. Compact editor intake (one existing supplier, not a parallel proof)
For the nonsplit CM normal form, the inverse coordinate Z has integral derivative and Z_q=−P^-1. In the supported degree k=p+1+(q−1)I, the derivative convolution of L1(Z) has indices r=p+(q−1)(I−J)>=1. The exact J=1 factor |qZ_q|=p^-e/2 and derivative integrality give 2(v_p(k)+v_p(r))<=2+eI+e[J=1]−e[I>=2] (I=0,1,2,3 directly; otherwise both valuations <=e+floor(log_p(I+1))). Hence after projection and scaling the logarithm is psi=u0X²+b1S^(p+1)+b2S^(p+q)+PR with integral coefficients, u0=pL2/(2P) in the ramified case, and u0=0, |b1|=1 in the inert case by the original Hasse theorem. The weighted Q-th-root product exp(Q(proj L−L)) is in the integral parameter ring by normPairClosure; applying the original integer isogeny nQ gives every torsion translate in the form rescale_N(exp(kappa psi)V_y), N=(nQ)^-1, kappa=−(nQ)^2 varpi^(p+1)/p, |kappa P|=p^(-1/(p−1)). Same kappa for all y. In the original tight-frame product, reduce modulo (P) and the degree cutoff after the null-cone substitution. The relation t_i−t_i^q=L_i expands t_i into Frobenius powers of L_i; the prescribed frame pairing kills every relevant sum of pairs (odd exponent difference if inert, arbitrary if ramified), so Psi=sum_i psi(L_i) is divisible by P through that degree. The factorial bound makes exp(kappa Psi) integral there. Inert radius one: in the residue field dPsi=b1 sum_i t_i^p dL_i, so the exact frame pairing gives nonzero derivative coefficients precisely at the specified odd Frobenius partner monomials. Retain the collision-sensitive norm_schurJet_le and original frame, period, CM foundational and local weight hypotheses.

## 5. Independent executed controls
The following JavaScript exact-arithmetic regressions were executed in this run. Large I near p-power boundaries exercise the proof's logarithmic tail; finite-field F_(p²) isotropic rows distinguish odd from even Frobenius and orientation in the derivative receiver. These are not Lean verification or tests of actual CM lattice data.

```js
const primes=[13,17,19,23,29,31,43,97,199];
let bounds=0,strict=0,exceptions=0,large=0;
function vp(n,p){let a=0;while(n%p===0n){a++;n/=p}return a}
for(const pp of primes){const p=BigInt(pp);for(const e of [1,2]){const q=p**BigInt(e),Q=q-1n;
 const verify=(I,J)=>{const r=p+Q*(I-J);if(r<1n)return;
 let lhs=2*(vp(p+1n+Q*I,p)+vp(r,p)),rhs=2+e*Number(I)+e*Number(J===1n)-e*Number(I>=2n);
 if(lhs>rhs)throw Error("bound");bounds++;strict+=Number(lhs<rhs);exceptions+=Number(lhs>rhs-e*Number(J===1n));};
 for(let I=0n;I<=75n;I++)for(let J=0n;J<=I+1n;J++)verify(I,J);
 for(let h=1;h<=5;h++)for(const d of [-1n,0n,1n]){const I=p**BigInt(h)+d;
 for(const J of new Set([0n,1n,I-1n,I,I+1n,I%p])){verify(I,J);large++;}}}}
let pairChecks=0,oddVsEven=0,derivativeChecks=0;
for(const p of primes.slice(0,6)){
 const mod=x=>((x%p)+p)%p;
 const nonsq=Array.from({length:p-2},(_,i)=>i+2).find(x=>!Array.from({length:p},(_,a)=>mod(a*a)).includes(x));
 const mul=([a,b],[c,d])=>[mod(a*c+nonsq*b*d),mod(a*d+b*c)];
 const add=([a,b],[c,d])=>[mod(a+c),mod(b+d)];
 const conj=([a,b])=>[a,mod(-b)];
 const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 let a;for(let x=0;x<p&&!a;x++)for(let y=1;y<p&&!a;y++)if(eq(mul([x,y],conj([x,y])),[p-1,0]))a=[x,y];
 if(!a)throw Error("norm");
 const z=[[[1,0],a],[[1,0],a.map(x=>mod(-x))]];
 const pairing=(v,w,j)=>z[v].reduce((s,x,i)=>add(s,mul(j%2?conj(x):x,z[w][i])),[0,0]);
 for(let j=1;j<=13;j+=2)for(let v=0;v<2;v++)for(let w=0;w<2;w++){
 if(!eq(pairing(v,w,j),[v===w?0:2,0]))throw Error("pair");pairChecks++;}
 if(eq(pairing(0,0,0),[0,0]))throw Error("even control");oddVsEven++;
 for(let j=0;j<=14;j++)for(let x=0;x<2;x++)for(let y=0;y<2;y++){
 const actual=j%2?pairing(y,x,j):[0,0];if((!eq(actual,[0,0]))!==(j%2===1&&x!==y))throw Error("derivative");derivativeChecks++;}
}
console.log({bounds,strict,exceptions,large,pairChecks,oddVsEven,derivativeChecks});
```
Actual output: bounds=54639, strict=54612, exceptions=9, large=1422 attempted boundary pairs (some r<1 excluded), pairChecks=168, oddVsEven=6, derivativeChecks=360. The swap model is symmetric and therefore checks the partner support but does not independently distinguish the inverse of a non-involutive permutation; orientation is proved directly by the ordered native frame formula above. All arithmetic within exact JS integer range except BigInt valuation arguments, which are exact.

## Provenance and limits
Direct pinned source reads: FormalParameter.lean 61130bd5600a2b1f1679cfe0a18123d2c458d425:56–248; ThetaProducts.lean 044e906a110715710a4a60c0b06d73d70483afda:1–143; FormalHeight.lean 640cabefca81dde25d092fd6ac057c3bcdd3516e:135–161; LogTheta.lean 99b01af94328fe9bcfd29a14db9933e72ac5c626:115–151; IsogenyIntegrality.lean 1b7411b4a950de12649c1f2cd171de834f8363fa:140–150. Historical endpoint RUN109 46167991747 wrapper jobs 141049757839,141049807770,141054376890 re-read completed success; persisted rc0 supplied by manager, not independently re-fetched this cycle. No fresh Lean replay, rh_scan/prune/reduce/auto/frontier execution or graph re-export here. Original graph and native baseline frozen. No actual dependency retirement or net reduction; A1 remains open. Dynamic navigation: plain derivative budget fails at exceptional term, so choose exact coefficient; backtrack from generic Hasse use to inert-only; weighted torsion product resolves common kappa; retain principal ideal for cutoff and residue field only for derivative detection. Propagate to exact marked caller, do not reopen paid coordinate or duplicate theta lane's Schur task. No general O(N) proof-search claim.

RESUME HERE: after theta lane supplies the collision-sensitive norm_schurJet_le at LocalStatement:123–130, independently audit that precise downstream receiver, retaining original hLambda, ev, J, Frobenius frame and collision cases. Editor may consolidate the above accepted supplier once at the current A1 normal-form seam; manager to retain all unpaid hypotheses and native baseline. HANDOFF manager/editor/theta lane. No schedule change.
