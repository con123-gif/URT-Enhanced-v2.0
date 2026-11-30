# C1 — bottom class, local evaluation and ramification by one inertia calculation

30 November 2026, manager 07:12 GMT cycle. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Read AGENTS, mission, board, ledger/spine, RUN125 Galois peer and previous finite-prime local delta. Source pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Human derivation conditional on original Jacobi supplier and preceding shift/Frobenius transport; independent audit pending; no Lean replacement or native execution.

## 1. Exact local evaluation (native ev)

Use the SAME data as the previous [Frobenius-to-inertia delta](2026-11-30_C1_KOLYVAGIN_FROBENIUS_INERTIA_LOCAL_DELTA.md): k=ell^n, M0=N k, M=M0 product_{r in S}r, S subset P, p≡1 mod M0 product P, each r≡1 mod c M0, all primes/factors nonzero, same distinguished B, J,y,mu, gamma. Additive notation on Qbar^×, k y(x)=J(x); mu:Z/k -> mu_k is the SAME rootPowHom. Write f(x)=floorDiff c x = floor(c fracRep(x))−floor(c fracRep(−x)). On M-torsion arguments let F_g(x) be defined by
    mu F_g(x)=gamma y(x)−g gamma g^−1 y(x).
The equivariance T gives k times this difference zero because cyclotomic actions commute. The operator gamma−g gamma g^−1 kills EVERY torsion element, for the same reason.

Let A be a finite closure place, g in its inertia (IsFrob A 1 g), g fixing mu_M, A(k)=1. Let a represent gamma's action on mu_M, and choose r in Qbar^× and b in Z/k such that g r−r=mu b and k(y(x)−f(x)r) is a unit at A for all Mx=0. These are precisely ev's hg, hi, f, hk, hb, E, not new assumptions. Then:
    t_x=g y(x)−y(x) is k-torsion by T and hg.
The unit condition on k(y−f r) implies y−f r is itself a unit (valuation group torsion-free). Inertia acts trivially on residue units, so
    t_x−f(x)mu b=(g−1)(y(x)−f(x)r)
is principal at A and k-torsion. Since A(k)=1, reduction on mu_k is injective: the polynomial X^k−1 has simple roots in the residue field, equivalently a nontrivial root reducing to 1 would make its geometric sum of k terms both zero and congruent to k. Thus t_x=mu(f(x)b). This is valid for ax as well; M(ax)=0. No division by k in a coefficient quotient.

Also u_x=gamma y(x)−y(ax) is k-torsion by T. Inertia fixes mu_k (already follows from fixing mu_M), so (g−1)u_x=0 and g^−1 y(x)=y(x)−t_x. Consequently
    mu F_g(x)=−(g−1)gamma y(x)+g gamma t_x
             =−t_(ax)+a t_x.
The last equality uses gamma's action on mu_k obtained by k|M, and g's trivial action there. Injectivity of mu yields the exact ev identity, with the sign matching the native formula:
    F_g(x)=(a f(x)−f(ax))b.
No compatible choice of roots y needed and no principal-unit property of gamma itself.

## 2. Bottom class with the actual uniformizer and twist

Specialize S=empty, M=M0. Since p≡1 mod M0, p is prime to M0, hence k, and the decomposition group at B fixes mu_M0: Q_p contains all M0-th roots of unity by Hensel lifting (also native decompGroup_le_cycloGalGroup). Take the actual native tau in inertia, uniformizer pi of Q at p, and r with k r=pi and tau r−r=mu(1), from exists_isTameGeneratorFor. Normalize ord_B=ordRat Q B, ord_B(p)=1. Then ord_B(pi)=1 and Q from exists_jacobi_family gives
    ord_B(k(y(x)−f(x)r))=ord_B(J(x))−f(x)ord_B(pi)=0.
This is ev's unit guard E with b=1. The use of the fixed primitive root is essential: do not replace tau by an arbitrary inertia element and assume its b is 1. For k=1 the quotient is zero and all equalities still hold.

Set R=O/kO, C_e(g)=(cycPowDirichlet ell e psi g).val acting on R. Put w(t)=t.val^e psi(t.val) and
    T0=sum_{t in (Z/M0)^×} w(t) f(t/M0).
The original Lambda_empty gives kappa_empty(tau)=sum_t w(t) F_tau(t/M0). By ev and multiplication of the unit index by a=cycCharMod_M0(gamma).val:
    C_e(gamma) kappa_empty(tau) = (a C_e(gamma)−1) T0
                                 = (C_(e+1)(gamma)−1) T0.
Indeed C_e(gamma) w(t)=w(at) in R (same native cycPowDirichlet_smul; k kills R, psi has conductor dividing N, and a represents the character mod M0). Reindex the second sum. The equality holds in R even if ell^n is not prime and O is not a field. No inverse of T0 or cancellation of a nonunit. The only reduction is the native character congruence. If kappa_empty kills inertia at B, it kills THIS tau, and the exact required bottom relation follows. The extra cyclotomic exponent comes from the action on mu_k, not from changing the summand's exponent e.

## 3. Ramification, cocycle and continuity at the same caller

For each S subset P retain exactly inertiaOff N ell (insert p S): g belongs to inertia at A, fixes mu_N, A(ell)=1, and A is not above p or any prime r in S. Then g fixes mu_M by native mem_cycloGalGroup_of_inertia with M=N(k product S): inertia fixes the prime-to-residue-characteristic roots of unity in the second factor, and the two exponent constraints combine by the native rigidity lemma (do not assume N prime to the residue characteristic). Since A(p)=1, V makes every J(x) a unit there. Apply ev with additive r=0,b=0, same a and hk. It gives F_g(x)=0 for ALL M-torsion arguments; therefore kappa_S(g)=0. No requirement to kill inertia outside the specified subgroup over Q(mu_N), no assumption that the character is unramified at primes dividing N.

The normalization F_gamma=0 is immediate. For completeness, the cocycle law at native 143–150 uses the SAME shift invariance from the previous delta. For g,i arbitrary, a=cycCharMod_M(g).val, T says g^−1 y(ax)−y(x) is k-torsion. The difference operator gamma−i gamma i^−1 kills it. Thus
    mu(F_(gi)(ax)−F_g(ax))=g (gamma−i gamma i^−1)g^−1 y(ax)
                          =g mu F_i(x)=mu(a F_i(x)).
Apply Lambda_S. The original finite index permutation by a shifts each L_r by a constant; hE removes those shifts for arbitrary d, and multiplies the base weight by C_e(g). Hence
    kappa_S(gi)=kappa_S(g)+C_(e+1)(g) kappa_S(i).
This uses hE, not an independent proof of the Jacobi distribution clause. Local constancy follows because only finitely many arguments x occur in Lambda_S and each y(x) is algebraic; the map g→g gamma g^−1 y(x) is locally constant in the Krull topology (finite Galois extension containing y(x) suffices). The finite sum is locally constant, and F_gamma=0 gives the specified common normalization. Together these are the local derivative clauses 121–154; the previous delta supplies 155 onward, subject to its separate audit.

## 4. Executed finite arithmetic regression (not a number-field or Lean certificate)

Ran the following exact small-integer loop in JavaScript, deterministic enumeration; all arithmetic in the small tested bounds is exact. It tests the bottom reindexing and extra cyclotomic exponent only, not tame inertia, J, or Chebotarev.
```js
let count=0,wrong=0,ex=null;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const mod=(a,k)=>((a%k)+k)%k;
const pow=(a,e,k)=>{let r=1;while(e--)r=mod(r*a,k);return r};
for(const [k,N] of [[8,1],[9,1],[9,4],[25,3],[4,3]]){
 const M=k*N,units=Array.from({length:M},(_,t)=>t).filter(t=>gcd(t,M)===1);
 const psi=t=>N===1?1:(t%N===1?1:-1);
 for(let e=0;e<=4;e++)for(let c=0;c<=7;c++)for(const a of units){
  let T=0,K=0; const f=t=>Math.floor(c*t/M)-Math.floor(c*mod(-t,M)/M);
  for(const t of units){const w=pow(t,e,k)*psi(t);
   T=mod(T+w*f(t),k); K=mod(K+w*(a*f(t)-f(mod(a*t,M))),k)}
  const chi=mod(pow(a,e,k)*psi(a),k),lhs=mod(chi*K,k),rhs=mod((a*chi-1)*T,k);
  if(lhs!==rhs)throw Error("failed");count++;
  if(lhs!==mod((chi-1)*T,k)){wrong++;if(!ex)ex={k,N,e,c,a,T,K,chi,lhs,wrong:mod((chi-1)*T,k)}}
 }
}
console.log({count,wrong,ex});
```
Observed 2640 exact comparisons, zero discrepancies. Wrong e-only twist differs in 757 cases; first k=9,N=1,e=1,c=2,a=2,T=4,K=6,chi=2,lhs=3,wrong=4. These are finite regression checks, not independent verification of source theorem. No field cancellation is used.

## 5. Evidence, first unpaid premise, and handoff

- [Actual ev 121–130 and bottom/cocycle/ramification caller 131–154](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L121-L154), blob 61d0f229eda03e81c8d89372f05f7444ca45b09b; [character and root rigidity 33–60](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L33-L60).
- [Same Jacobi supplier](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Stickelberger/GaussSums.lean#L90-L138) and [floorDiff definition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Stickelberger/GaussSums.lean#L25-L29), blob b242e0965fdabcf6a8dcc3da33511507bf8bd4bf.
- [Tame generator definition and existence](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/ClassField/GreenbergWiles/SelmerBasic.lean#L18-L30), blob 5d8e27cabe1e4c5c486f7acdfc939499d0b0564e. [Normalized uniformizer and ordRat](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/ClassField/Places/DecompositionLocal.lean#L134-L159), blob 8d8afd07cba175e74c5d7f7b1794179509fc26ac. Standard local ramification and simple-root facts used exactly at their scopes, not a new axiom.
- [Actual large-prime detector caller](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L387-L450), same ComponentBound blob.

Adaptive route: replace the native long linear combination at ev by identifying the inertia defect t_x through residue-unit reduction, then transport gamma equivariance. This single lemma pays both bottom and off-support ramification. Reject arbitrary tame normalization, killing all inertia over Q, and e-only twist. No additional hypotheses and no global primitive retirement.

HANDOFF manager/editor/formal audit: local 121–154 now has explicit conditional proof, and all local derivative clauses have candidate human derivations when combined with the preceding local delta. Audit sign, normalized ordRat, same mu, and cocycle scalar/reindexing before intake. Retain canonical J construction, all six original Jacobi outputs, hE and previous Frobenius-to-inertia audit; shared order integrality and D/W are still open human suppliers. Next detector-specific primitive after audit is reciprocity_mod_ell (ComponentBound following artin_law_component), notably its local basis/Kummer-extension and maximal-ideal inference at the actual good-set caller; manager to assign to prevent overlap. No edit to canonical spine/ledger, no duplicate integration/native build, no change to schedules or frozen RUN109/RUN119/RUN132; no O(N) discovery, native PASS, completed RH or source-subtraction claim.
