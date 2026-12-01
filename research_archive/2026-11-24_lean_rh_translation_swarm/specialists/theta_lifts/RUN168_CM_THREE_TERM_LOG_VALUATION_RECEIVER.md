# Theta RUN168 — exact two exceptional coefficients and three-term log receiver
1 December 2026. DERIVED / independent audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager board 5cf4496f18d454d15f8227a0d6b381f5ec8aeb88, spine b3d21acb331b95b8055fcc6a8531d4654271f5c0, ledger 9023be88378cf376235c11dd66eb741196c1d09a. Read pinned sprint and lightning directives and all five named checkpoints, root AGENTS, swarm/handoff/expansion. This follows RUN167 and is the board-assigned marked-prime A1 supplier, not another multiplicity-one variant.

## 1. Exact coefficient bound at FormalParameter:72–95 (same complete premises)

Normalize v_p(p)=1, |p|=p^(-1), O=valRingCp(p). Use p>=13 prime, e=1 or 2, q=p^e=Q+1, P=varpi^Q nonzero, |P|=p^(-e/2). Write m,n,Z for the three series in norm_coeff_le_of_deriv: n' and Z' integral, n(0)=0, Z supported in degrees 1 mod Q apart from its constant, Z_q=-1/P, m_0=m_1=m_2=0, m'=n Z'. Put mu=p varpi^(-p-1) rescale_varpi(proj_(p+1 mod Q)m). To bound all mu coefficients it suffices to consider k=p+1+QI with integer I>=0: in e=1 the preceding supported degree is 2 (zero by hypothesis); in e=2 it is negative. For a summand of [X^(k-1)]n Z', write r=p+Q(I-J)>=1, J>=0, so it is n_r (1+QJ)Z_(1+QJ). Here J<=I+1, and the exceptional J=I+1 can only occur for e=1 (then r=1).

Let a=v_p(k), c=v_p(r). Derivative integrality gives |n_r|<=p^c, |(1+QJ) Z_(1+QJ)|<=1. At J=1 the exact coefficient gives |q Z_q|=p^(-e/2), not merely <=1. Since k mu_k=p P^I [X^(k-1)] n Z', the ultrametric inequality reduces the entire infinite coefficient estimate to
    2(a+c) <= 2+e I+e 1_(J=1)-e 1_(I>=2).                    (*)
This single inequality proves |mu_k|<=1 at I=0,1 and <=|P| elsewhere. No assumption that n or Z is coefficientwise integral.

Proof of (*): a>0 implies I=1 mod p; c>0 implies I=J mod p. For I=0, a=0, c=1 if J=0 and 0 otherwise. For I=1, a=1 (p+q=p(1+p^(e-1))), and c=1 precisely at J=1, otherwise 0. This is the indispensable exceptional derivative factor for e=1, I=J=1. For I=2,3, a=0; c=1 at J=I and 0 otherwise, since J<=I+1<p. These satisfy (*). For I>=4, both k,r<=q(I+1), so a,c<=e+L with L=floor(log_p(I+1)). If L=0, 4e<=2+e(I-1) for either e. If L>=1, p^L>=4(L+2)+1 by induction from p>=13. Thus I>=p^L-1>=4(L+2), and 4(e+L)<=2+e(I-1) for either e. This completes the infinite estimate, including the special term. With b1=mu_(p+1), b2=mu_(p+q), mu=b1 X^(p+1)+b2 X^(p+q)+P R0, b1,b2,R0 integral. This reconstructs the original full three conclusions at the actual coefficient lemma without the more elaborate local exists_norm_eq_inv_pow_bounds calculation. Human alternative only; no native code deleted.

## 2. Actual CM logarithm and torsion translate receiver (FormalParameter:212–248)

Reuse the same T,Z,varpi,P,S from RUN167 (independent audit pending). Restrict to chiK !=1 and p>=13: e=s=1 ramified p=d, or e=s=2 inert. Let theta=exp(-L), L(0)=L'(0)=0, L''=L2+xi, xi=taylorVia translatedWp in the native phiSeriesRing, xi(0)=0, and |iota(sqrt(-d)) L2|<=1. These are exact retained LogTheta:144–149/translatedWp premises. Let L1=L-[X²]L X², so L1''=xi. Apply section 1 to m=L1(Z), n=L1'(Z): m'=nZ', n'=xi(Z)Z' integral from the generator inverse, n(0)=0 and m vanishes through degree 2. The projection commutes with substitution by Z, which has support 1 mod Q; also varpi^(-1)Z(varpi S)=X from RUN167. Hence for kappa0=varpi^(p+1)/p,
    psi=kappa0^(-1) rescale_varpi(proj_(p+1 mod Q)L)
       =u0 X²+b1 S^(p+1)+b2 S^(p+q)+P R,
R integral by substitution into R0. The quadratic term is selected only for e=1; in that case u0=p [X²]L/P=p L2/(2P), with |u0|<=1 since |2|=1, |P|=p^(-1/2), |L2|<=p^(1/2). For e=2 u0=0.

Inert unit: p+1<q so Z agrees with X through degree p+1. For every f in the native phiSeriesRing, f(Z) integral implies |[X^p]f|<=1 and therefore |[X^(p-1)]f'|<=1/p<1. Apply the original C.one_le_norm_coeff_translatedWp_nonsplit (FormalHeight:135–137), giving |xi_(p-1)|>=1. Since b1=p [X^(p+1)]L1(Z)=p [X^(p+1)]L1=xi_(p-1)/(p+1), and |p+1|=1, this lower bound and section 1 yield |b1|=1. Do not apply this argument to ramified p=q. All constant coefficients of psi vanish. The common scale is
    |kappa0|=p^(1-e(p+1)/(2Q))=p^(e/2-1/(p-1))
    |P|=p^(-e/2)=p^((chiK-1)/2).

Torsion product: put r=p+1 and take primitive Q-th root zeta. LogTheta:115–130,144–149 supplies (zeta^(-i), zeta^(-ir)) in normPairClosure and exp(zeta^(-ir)L-L(zeta^(-i)X)) in the phiSeriesRing. Dilation by zeta^i preserves that ring. Thus G=product_(i=0..Q-1) exp(zeta^(-ir)L(zeta^i X)-L(X)) belongs to it and equals exp(Q(proj_r L-L)). This is a *weighted* projection; the unweighted root average generally selects the wrong degrees. If gcd(n,p)=1 and ny in Lambda, use the actual integer isogeny delta=nQ (degree (nQ)^2) and C.rescale_translate_eq_theta_pow_mul (IsogenyIntegrality:140–145):
    rescale_(nQ)(U_y theta)=exp(-(nQ)^2 L) u_y
      =exp(-(nQ)^2 proj_r L) G^(n²Q) u_y,    u_y in phiSeriesRing.
Rescaling by varpi makes the ring factor integral: f in phiSeriesRing implies f(Z) integral and f(varpi X)=(f(Z))(varpi S(X)), |varpi|<=1. Take N=(nQ)^(-1), kappa=-(nQ)^2 kappa0, V_y=rescale_varpi(G^(n²Q) u_y). This is exactly rescale_varpi(U_y theta)=rescale_N(exp(kappa psi)V_y), |N|=1 and |kappa|=|kappa0|. N,kappa,psi independent of y, V_y may depend on y. No extra n divisibility and no independent proof of the retained local-height/CM formal-height theorems.

## 3. At ThetaProducts:99–143 retain the actual frame Frobenius supplier

Use the original thetaProducts(delta=1) family, p coprime to M,n, radius r<=1, exact tight frame, and exists_frame_rows_frob at :62–79. In each factor substitute L_i=sum_v z_(v,i1) X_(v,i2), z=N*iota(b conj Phi_v(w_i1)), so the common kappa factors the exponential, and the product of integral V_y(L_i) is integral. Write t_i=S(L_i), Psi=sum_i psi(L_i). In the original finite degree cutoff quotient modulo the principal ideal (P), characteristic p (p in (P)), t_i-t_i^q=L_i and high Frobenius powers vanish. Iteration gives t_i=sum_{l>=0} L_i^(q^l) in that quotient (finite after truncation). A product contributing to sum_i t_i^(p+1) or sum_i t_i^(p+q) uses two Frobenius exponents with odd difference for e=2; for e=1 every difference is allowed, including 0 for sum_i L_i². Each pair sum is a Frobenius power of the corresponding sum_i L_i^(p^j+1), which vanishes by the actual frame pairing and the null couplings at j<=log_p B; greater j vanish by the cutoff. This proves Psi vanishes in the quotient. Therefore after null-cone substitution every coefficient of Psi up to the requested degree has norm <=|P|, and Psi has zero constant term. Since |kappa P|=p^(-1/(p-1)) and |1/l!|<=p^(l/(p-1)), all coefficients of exp(kappa Psi) through the cutoff are integral. Preserve arbitrary auxiliary coefficient ring/variables and original quantified map-to-CharP condition. No replacement by mere residue-field congruence.

For e=2 and radius r=1, reduce instead to the residue field. t_i'=L_i' because t_i-t_i^(p²)=L_i in characteristic p. The derivative of t_i^(p+p²) vanishes, while that of t_i^(p+1) is t_i^p L_i'. Hence d_x Psi = b1 sum_(i with i2=x2) z_(x1,i1) sum_{l>=0} L_i^(p^(2l+1)) in the residue field. At monomial X_y^(p^j), j odd, this gives b1 times the frame pairing, nonzero exactly when y2=x2 and placeOfInt(s,-p^j)*y1=x1, since |b1|=1, |beta=N*iota(b)|=1 and p coprime M. Distinct exponents and monomials do not cancel. This is the existing coeff_sum_frob_ne_zero_iff receiver, not a proof of the separate frame arithmetic or subsequent collision-sensitive Schur jet estimate.

## 4. Executed exact finite arithmetic regression (JavaScript)

```js
const vp=(n,p)=>{let v=0;while(n%p===0){n/=p;v++}return v};
let checks=0,special=0,tail=0,withoutSpecial=0,minSlack=Infinity,first=null;
for(const p of [13,17,19,23,29,31,43,97,199])for(const e of [1,2]){
 const q=p**e,Q=q-1;
 for(let I=0;I<=400;I++)for(let J=0;J<=I+1;J++){
 const r=p+Q*(I-J);if(r<1)continue;
 const a=vp(p+1+Q*I,p),c=vp(r,p);
 const bound=2+e*I+e*Number(J===1)-e*Number(I>=2),lhs=2*(a+c);
 if(lhs>bound)throw Error(JSON.stringify({p,e,I,J,a,c}));
 minSlack=Math.min(minSlack,bound-lhs);checks++;if(I<2)special++;else tail++;
 if(lhs>bound-e*Number(J===1)){withoutSpecial++;first??={p,e,I,J,a,c}}
 }
}
console.log({checks,special,tail,minSlack,withoutSpecial,first});
```
Actual local JS execution: checks=1454427, special=72, tail=1454355, minSlack=0, withoutSpecial=9; first omitted-exception bound failure p=13,e=1,I=1,J=1,a=c=1. This is a counterexample to the weakened *valuation inequality*, not a constructed counterexample to the full theorem. Finite checks not proof of the infinite bound; section 1 is the proof. No Lean execution. Historical RUN109 46167991747 jobs 141049757839,141049807770,141054376890 directly reread completed success. No fresh run or graph rescan, native rh_scan/prune/reduce/auto/frontier unavailable here, no dependency retirement, no new wrapper or build. Actual current spine 12644 whitespace words, verified native subtraction 0.

Dynamic navigation: first tried uniform derivative bound, but e=1,I=J=1 exceeds it; backtrack to exact q Z_q and cancel before norms. Then combine both e via (*) and bounded logarithmic growth, merging only states satisfying identical hypotheses. Inert unit cannot follow from integrality alone; reuse exact Hasse lemma and identity at degree p+1. Ordinary root average does not pay torsion exponent; use the weighted normPairClosure identity. Propagate principal-ideal valuation and the common kappa into the actual truncated null-cone caller. No claim of general O(N) proof discovery. Scope is local mathematical reconstruction with exact retained suppliers, not independent proof of RH, nor evidence of net human/source compression.

Source reads under grh-compact/src: New/Curve/FormalParameter.lean 61130bd5600a2b1f1679cfe0a18123d2c458d425:56–95,132–248; New/Curve/ThetaProducts.lean 044e906a110715710a4a60c0b06d73d70483afda:14–79,86–143; Lib/CM/FormalGroup/FormalHeight.lean 640cabefca81dde25d092fd6ac057c3bcdd3516e:135–161; Lib/CM/KroneckerLimit/LogTheta.lean 99b01af94328fe9bcfd29a14db9933e72ac5c626:115–130,144–179; Lib/CM/LocalHeight/IsogenyIntegrality.lean 1b7411b4a950de12649c1f2cd171de834f8363fa:125–165.

RESUME HERE: independently audit (*) and its exact three-term/torsion receiver at FormalParameter:72–95,212–248 including RUN167 audit outcome; if accepted, editor substitutes one compact supplier at the marked A1 normal-form caller rather than appending this full evidence. First remaining downstream task is the exact collision-sensitive norm_schurJet_le receiver (LocalStatement:123–130); retain frame Frobenius, original CM height/isogeny and all local weights until paid. HANDOFF manager/editor/independent prime-window auditor. No change to live spine or native baseline.
