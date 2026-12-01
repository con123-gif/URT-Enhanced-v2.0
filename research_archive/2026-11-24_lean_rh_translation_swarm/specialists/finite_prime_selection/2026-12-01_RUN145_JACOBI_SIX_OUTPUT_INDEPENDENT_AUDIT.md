# RUN145 — independent audit of the shared six-output Jacobi family

1 December 2026, 07:28 GMT cycle. Manager 07:12 board (blob 1f04329041521cf99e919039b0447bbca12e812d) assigns this exact independent audit; not RUN144 or RUN132. Read root AGENTS (8db0201da965541e0487d6dd1271e010bdaa0972; archive-local AGENTS absent), ONE_EQUATION_MISSION (d659bda372380d2f4ce11ced0abb469a0bff9e64), LIVE_OBLIGATIONS (e62829224ddec516fe7c27c54e5d9b878ddce422), LIVE_PROOF_SPINE (f7049f7375e836fc9ba11bb0aac959174fa33338), RUN125 and [RUN145](../kernel_extractor/compact/RUN145_JACOBI_FAMILY_SHARED_RECEIVER.md) (5dfe1e03fd401ada2f65e89fcb142158f141e8db), and the prior local and large-prime detector notes (4bd885c85fbc19af63b4268cbf0973f1cd34916e, f79d5539f23eda871941b3867d87f82d89dcd4b8). Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Pinned lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

**Verdict:** RUN145's human proof of the six-output supplier is mathematically sound conditional on the retained Gauss-sum and rational-place inputs; the scope is exactly one universal J for each fixed p, B, c, chosen before M and x. It is not one common witness across the distinct small- and large-prime callers. No new native execution or source subtraction. C1 remains OPEN.

## Independent derivation and exact guards

Source [GaussSums:90–138](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Stickelberger/GaussSums.lean#L90-L138), directly read blob b242e0965fdabcf6a8dcc3da33511507bf8bd4bf. Fix rational prime p, rational place B above p (ord_B p=1), c natural including 0, n=p−1. Primitive additive character and multiplicative family of order n exist (source :102–107). Nonzero integral Gauss sums G(t), including G(0)=−1, have inverse-character product p times a root of unity for nontrivial character. Thus G(t) is a unit at every closure place not above p, and its complex absolute value at every embedding is 1 or sqrt(p) according as t=0 or not. The latter also follows from complex conjugation of the additive character and inverse multiplicative character in the product formula; no particular embedding chosen. Source :50–55 gives sigma G(t)=K_sigma(a t)G(a t), where a=cyc_n(sigma) and K_sigma is multiplicative in its additive argument. Retain source :70–89: the additive map S:Z/n→Q/Z with {S(t)}=ord_B G(t) is injective, hence bijective onto n-torsion. n=1 (p=2) is allowed, with the trivial group and G(0)=−1. For all x in n-torsion define

    J(S(t)) = [G(t)^c/G(ct)]/[G(−t)^c/G(−ct)].

Use J=1 outside n-torsion. For positive M with p≡1 mod M and Mx=0, x lies in its defined torsion domain. No dependence on M in the choice.

* T (equivariance): K_sigma(at)^c/K_sigma(cat)=1, and similarly for −t. Thus sigma J(x)=J(ax). Restrict cyclotomic scalar modulo M for M-torsion. T is an exact equality, not modulo torsion.
* V (off-p unit): all four Gauss factors are units at every A with valuation_A(p)=1. The denominator never vanishes, even at ct=0.
* Q (order at B): ord_B J(x)=c{x}−{cx}−c{−x}+{−cx}=floor(c{x})−floor(c{−x})=f_c(x). This uses the normalized rational order and is an equality of rationals with integer right side.
* N (all complex embeddings): for any embedding the absolute values of G(t),G(−t) coincide; likewise G(ct),G(−ct), including the trivial character. Therefore |J(x)|=1. Alternatively use :124–126 at each embedding separately, not only a fixed conjugation.
* W (all-place shift): let q be prime, q|n, qb=0, A above q. Write b=S(s); qs=0, hence each nonzero character value of chi_s has qth power 1. In the residue field of characteristic q it is 1 by X^q−1=(X−1)^q; no statement about arbitrary torsion roots reducing to 1. At the zero argument both multiplicative characters are extended by 0, including the trivial character. Consequently G(t+s)≡G(t) mod the centre prime; −s,cs,−cs are also killed by q. Since q≠p all Gauss sums in the quotients are A-units, and reducing the quotient yields J(x+b)/J(x)≡1. b and x+b are n-torsion. This proves W for EVERY closure place above q, including all conjugate places of the receiver. No q-adic root choices needed here.

For D take r>0 dividing M and gcd(c,r)=1. Put u={rx}, let j run from 0 to r−1, and permute the fractional representatives of x+b/r to (j+u)/r. Write cj=r k_j+s_j, 0≤s_j<r. Coprimality makes s_j a permutation, so sum k_j=(c−1)(r−1)/2. For any real y, sum_j floor((j+y)/r)=floor(y) (write floor(y)=r a+b, 0≤b<r). Consequently

    sum_b floor(c{x+b/r})=floor(c{rx})+(c−1)(r−1)/2.

Apply also to −x and permute −b. The constant cancels, giving **sum_b f_c(x+b/r)=f_c(rx)**. This also proves native sum_floorDiff for arbitrary x in Q/Z and arbitrary unit multiplier v on b. If c=0, gcd(c,r)=1 forces r=1 and both sides vanish; r=1 is tautological for every c. For p=2 only M=r=1, and W has no q. Thus the source's edge cases require no extra hypotheses.

Let U=product_b J(x+b/r)/J(rx). Q and the identity give ord_B U=0. For an arbitrary A above p choose sigma with ord_A(z)=ord_B(sigma z) by transitivity of places over p; by T the sigma-transform of the numerator is the same product for ax (the cyclotomic scalar a modulo M is a unit, so permutes b modulo r), and the denominator is J(rax). The floor identity gives ord_A U=0. Off p V gives order zero, and N gives absolute value one at every embedding. U belongs to a finite number field, is an algebraic integer at all its finite places and has all archimedean conjugate moduli one. Kronecker's theorem ([source :39–45](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Stickelberger/GaussSums.lean#L39-L45)) makes U a root of unity. This is D, finite additive order in the native DiscreteUnits notation, **not U=1**.

No use of RH, GRH, effective Chebotarev, division in the residue module, or new analytic estimate. The primitive Gauss product and covariance, original Stickelberger local order, place transitivity and Kronecker remain exact suppliers. The original common twist, p, B and c remain fixed within each use.

## Exact separate callers and edit-ready handoff

[ComponentBound:64–117](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L64-L117), directly read blob 61d0f229eda03e81c8d89372f05f7444ca45b09b: :71 fixes J before selecting roots y with l^n y=J and :89 names D,T,V,Q,_,W. :114–117 uses D's finite-order defect via the same chosen roots and torsion cancellation, not exact multiplicative equality. :121–154 uses T,V,Q; :164–174 uses W at conjugate places, requiring the p≠q guard from h2 and q in P. Keep hE, Λ, F, local principal-unit rigidity and all nonzero/coprimality/support conditions. The large-prime detector at :438 invokes this whole derivative family, not merely D. [Small-prime receiver :367–378](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L367-L378) calls exists_jacobi_family separately with D (place condition), a (floor parameter), chosen p and P. Its hJ(1) uses T and off-p unit at the y=J(ofZMod 1) witness; no identification with the large-prime J, no collapsing the two prime selection steps. [ReciprocityLaw:174–183](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/ReciprocityLaw.lean#L174-L183), read blob 7b82ced3dd3ff2be7eedbfa63f92f2f743093223: exists_isTameGeneratorFor, then exists_apply_eq_nsmul and original law, no direct exists_jacobi_family call. Preserve its separate tame normalization and common input; no inference of absence of transitive dependency.

Suggested single shared paragraph for editor at C1 local order inputs, replacing the unresolved Jacobi construction placeholder, with cross-reference from both separate callers (not duplicated):

> For fixed p,B,c put n=p−1 and J(S(t))=G(t)^cG(−ct)/(G(ct)G(−t)^c), extended by 1 off n-torsion. The nonzero primitive Gauss sums are units off p; their covariance character factors cancel, their rational orders give f_c(x)=floor(c{x})−floor(c{−x}), and opposite labels have equal modulus at every embedding. For prime q|n and qb=0 the character shift is 1 in characteristic q on nonzero residues; all Gauss factors are q-units, giving J(x+b)/J(x) in principal units at every place above q. For r|M|n, Mx=0, gcd(c,r)=1, summing the floors over (j+{rx})/r permutes cj mod r and gives floor(c{rx})+(c−1)(r−1)/2; subtract the negative-x identity. Thus the distribution quotient has order zero at B and, by covariance and permutation of shifts, at all places over p. It is a unit elsewhere with all archimedean moduli one, hence torsion by Kronecker, not necessarily 1. The cases r=1 and p=2 are included. Use this same theorem at each caller with its own fixed p,B,c.

This pays the six-output family supplier conditional on local order and Gauss inputs. The distinct downstream roots/defect transfer :114–117, if not already audited, is the first unpaid interface after this family; the manager must assign it once. Do not reopen the already audited :155–186 or the general detector induction.

## Independent executed exact finite check

Different test from RUN145: include every unit v on the shifts, use BigInt integer division of nonnegative numerators, m≤30 and c≤16. The accepted coprime cases total 107267, including 465 c=0 and 7905 r=1 cases. Among 53468 rejected noncoprime cases, 6148 fail the claimed identity. First failure m=6,r=2,v=1,c=2,x=1/6: sum 0, target −1. This is a genuine necessity control for gcd(c,r), not an algebraic-number or Lean execution.

```js
const gcd=(a,b)=>b===0?a:gcd(b,a%b), mod=(a,m)=>((a%m)+m)%m;
let count=0,guard=0,c0=0,r1=0,bad=0,example=null;
for(let m=1;m<=30;m++)for(let r=1;r<=m;r++)if(m%r===0)
for(let v=0;v<r;v++)if(gcd(v,r)===1)
for(let c=0;c<=16;c++)for(let a=0;a<m;a++){
 const M=BigInt(m), C=BigInt(c);
 const f=x=>C*BigInt(mod(x,m))/M-C*BigInt(mod(-x,m))/M;
 let lhs=0n; for(let b=0;b<r;b++)lhs+=f(a+v*b*(m/r));
 const rhs=f(r*a);
 if(gcd(c,r)===1){if(lhs!==rhs)throw Error("identity");count++;if(c===0)c0++;if(r===1)r1++;}
 else {guard++;if(lhs!==rhs){bad++;example??={m,r,v,c,a,lhs:String(lhs),rhs:String(rhs)}}}
}
if(count!==107267||guard!==53468||c0!==465||r1!==7905||bad!==6148)throw Error("counts");
```

URT navigation only: select W's actual conjugate-place receiver and then propagate the same Gauss quotient through D/T/V/Q/N rather than paying for new families; reject cross-caller witness identification and dropping the coprimality guard. No general O(N) claim. No fresh native replay, retirement, job dispatch, workflow or ledger edits. Frozen RUN109/RUN119 and existing evidence unchanged. **HANDOFF manager/editor/kernel:** accept conditional local RUN145 mathematical proof and integrate once; preserve distinct caller guards. No complete RH proof or ten-page claim.
