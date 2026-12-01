# RUN147 — shared covariance and exact twisted cocycle at the existing Kolyvagin receiver

1 December 2026. Source-matched human proof, independent audit pending. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64; 08:12 manager board 4fa3d63996292eb20243e28d92151590367b597d; ledger fdc9cdf394df93ed64cb9d6d20c7bafa07a29073; newest spine 4fa82ef615bfd42793719b54b4f68c21cc723a96, 13474 whitespace words. Root AGENTS, swarm/queue/expansion, both specified directive revisions and five URT checkpoints consulted. Manager requests D/roots first; RUN146 (7a791e5cba4fe77a1d89e8bf8b9d0816fe32ab05) already gives the torsion cancellation and all-shift induction, but is not yet independently audited. RUN145 six-output Jacobi conditional proof now independently accepted, finite-prime audit blob 12eadfdfacef617e9fe945401d3aaa390ee1ee55. Reuse both, do not reprove six outputs. Continue the next unpaid H at ComponentBound.lean:98–109, then the same cocycle receiver :143–150. Original graph path exists_jacobi_family -> exists_kolyvagin_cocycles -> exists_detecting_points_component -> exists_length_shaOdd_le from RUN143 retained; no new graph scan.

## One reindexing proves H

Source ComponentBound.lean blob 61d0f229eda03e81c8d89372f05f7444ca45b09b, :49–55,64–120,131–154,372–378,438–450. Fix k=ℓ^n, M₀=Nk, I⊆P, M=M₀∏_(q∈I)q, and R=O/(k), with original O-algebra, primes, nonzero N,k, hP,h2,h3 and same J,y,γ,μ. All labels of Λ are M-torsion. If k=1, R is zero and the sum/cocycle identities are automatic; no inverse in R needed otherwise.

For S⊆I, set w(b)=b^eψ(b) in R on units b mod M₀; independent of integer representatives since N and k divide M₀. Write x=b/M₀+Σ_(q∈S)u_q/q. Define Λ_(S,d)(F)=Σ_(b,u) w(b)∏_(q∈S)(L_q(u_q)−d_q) F(x) (use the native coefficient embedding ℤ/k→R). Let g have scalar a on μ_M₀, with a nonnegative integer representative; for each q∈S assume a is represented by a unit v_q mod q as in H. The scalar C_e(g) acts on R by a^eψ(a), by source :49–55. If G(x)=F(ax) on M-torsion, use b'=ab mod M₀ and u'_q=v_qu_q. Both changes are permutations; ax=b'/M₀+Σu'_q/q in Q/Z; C_e(g)w(b)=w(b') by multiplicativity and representative independence. Moreover
    L_q(u_q)−d_q = L_q(u'_q)−(d_q+L_q(v_q)).
Thus, exactly, with f_q=d_q+L_q(v_q),
    C_e(g) Λ_(S,d)(G)=Λ_(S,f)(F).                    (H)
The sign is PLUS in f. No invertibility of C_e in the coefficient ring needed to perform the reindexing. The full finite product proof simultaneously handles all q instead of inductively repeating identical reindexings. It does not assume hE for arbitrary F.

Specializations in :106–109: for a=1,g=1 all shifts remain unchanged, so Λ respects equality on M-torsion. For r∈I with r∉S, r≡1 mod M₀ and all q∈S distinct primes, apply H with g=1, a=r and v_q=r mod q. The base weight is unchanged, f_q=d_q+L_q(r). This is the exact U needed in RUN146 strong induction. Consequently the RUN146 exact D and all-shift hE use one H, rather than a separate scalar argument; retain gcd(c,r)=1 from hP and all original support conditions.

## Actual receiver: cocycle, not just an identity

Use additive notation on the multiplicative group of nonzero algebraic numbers. Let A_i=γ−iγi⁻¹, μ:ℤ/k≅μ_k, k y(x)=J(x). RUN146 proves A_i kills all torsion, and μF_i(x)=A_i y(x) on M-torsion. Choose a=cycCharMod_M(g) representative, so a is a unit at all relevant moduli and reduces to the original C_e scalar. Covariance of J gives k(g y(x)−y(ax))=0, hence A_i or any conjugate thereof kills this defect. The exact operator identity
    A_(gi)−A_g = g A_i g⁻¹
implies
    μ(F_(gi)(ax)−F_g(ax)) = g A_i y(x) = μ(a F_i(x)).
In particular it is legitimate to use H with G=a F_i and F=F_(gi)−F_g, with d=0 and f_q=L_q(a). Applying RUN146 hE to both F_(gi) and F_g separately, not arbitrary functions, yields
    κ_S(gi)−κ_S(g) = C_e(g) a κ_S(i)
                     = C_(e+1)(g) κ_S(i),
where κ_S(i)=Λ_(S,0)(F_i). This is the original twist e+1, not e, and the scalar a from the SAME g. F_γ=0 since A_γ=0. The finite set of labels in Λ involves finitely many algebraic y(x); a finite normal field containing them makes each g↦gγg⁻¹ y(x) locally constant (restriction of γ is defined on the same normal field). Thus κ_S is locally constant. This closes the local H/cocycle algebra conditional on the exact D/T/root premises and hE. It does not reprove the previously audited inertia/bottom (:121–142,151–154) or Frobenius-to-inertia (:155–186) arguments, nor retire their premises. The independent small-prime receiver :372 uses its own J, not this H; :438 uses the whole derivative-family theorem. All original three clauses remain required.

## Adaptive decisions / manuscript intake

First verify RUN146 root-defect reasoning against the newly accepted D contract: kE torsion implies E torsion because k>0; commutator acts trivially on every μ_h. Do not force D to be an exact equality for J. Then reuse the lower-cardinality shift state rather than requiring F pointwise invariant. H reduces to simultaneous bijective reindexing; after that success the remaining cocycle route costs only the operator identity and torsion defect, not another Kummer-root selection. Backtrack from using C_e alone (the action on μ_k contributes a) and from using f=d−L(a) (wrong orientation). Merge the exact U specialization into this H; do not append duplicate variants. Current spine :79 already correctly summarizes the cocycle, so editor should replace the H/hE placeholder with this proof and RUN146 together only after independent audit, preserving original local guards and links. No independent proof of deeper Selmer suppliers.

## Executed finite regression of H

Exact small integers in JS, k=3,N=4,M₀=12,q∈{13,37}, nontrivial Dirichlet sign character modulo 4, arbitrary nonlinear test functions (not assumed distribution), all subsets, shifts, e=0..3, three functions and twelve admissible candidate scalars. 2304 comparisons, 1368 nonzero RHS, zero failures. Negative controls: wrong sign f=d−L(a) fails 1056, omitted ψ(a) fails 798. Reproduce:

```js
const k=3,N=4,M0=N*k,qs=[13,37],mod=(x,n)=>((x%n)+n)%n,gcd=(a,b)=>b?gcd(b,a%b):a;
function log(q){for(let g=2;g<q;g++){let x=1,T={};for(let i=0;i<q-1;i++){T[x]=i%k;x=x*g%q;}if(Object.keys(T).length===q-1)return T;}throw Error("generator");}
const L=Object.fromEntries(qs.map(q=>[q,log(q)])), psi=a=>a%4===1?1:-1;
let checks=0,nonzero=0,badSign=0,badTwist=0;
for(let mask=0;mask<4;mask++){
 const S=qs.filter((q,i)=>mask>>i&1), M=S.reduce((a,q)=>a*q,M0);
 const lam=(d,e,a,seed)=>{
  let result=0;
  function walk(j,x,w){if(j===S.length){const y=mod(a*x,M);const f=mod(Math.floor((seed+2)*y/7)+Math.floor(y*y/11)+seed,k);result=mod(result+w*f,k);return;}
    const q=S[j];for(let u=1;u<q;u++)walk(j+1,x+u*(M/q),mod(w*(L[q][u]-d[j]),k));}
  for(let b=1;b<M0;b++)if(gcd(b,M0)===1)walk(0,b*(M/M0),mod(b**e*psi(b),k));
  return result;
 };
 for(const a of [1,5,7,11,17,19,23,29,41,47,55,71].filter(a=>gcd(a,M)===1))
 for(let e=0;e<=3;e++)for(let seed=1;seed<=3;seed++)for(let t=0;t<k**S.length;t++){
  const d=S.map((q,i)=>Math.floor(t/k**i)%k);
  const f=S.map((q,i)=>mod(d[i]+L[q][a%q],k));
  const wrong=S.map((q,i)=>mod(d[i]-L[q][a%q],k));
  const raw=lam(d,e,a,seed), lhs=mod(a**e*psi(a)*raw,k),rhs=lam(f,e,1,seed);
  if(lhs!==rhs)throw Error("H");checks++;if(rhs!==0)nonzero++;
  if(lhs!==lam(wrong,e,1,seed))badSign++;
  if(mod(a**e*raw,k)!==rhs)badTwist++;
 }
}
if(checks!==2304||nonzero!==1368||badSign!==1056||badTwist!==798)throw Error("counts");
```

This regression tests finite reindexing, not arithmetic-number construction or actual Lean. Historical RUN109 status b79fa2f7645c9a43ba4568bea712d13dbb1a847c directly reread, rc0 928.49s, job IDs 141049757839,141049807770,141054376890 completed success. No fresh native Lean execution, rh_scan/prune/reduce/auto/frontier, new CI dispatch, changed source or axiom audit; no native subtraction or retirement. A1–C3 OPEN, D/E conditional; ten-page target unmet. No general O(N) proof discovery claim.

## RESUME HERE

Manager/formal audit: jointly audit RUN146 exact D/hE and RUN147 H/cocycle at ComponentBound:84–120,143–150; editor integrate the single existing receiver only once and keep all local supplier guards. Kernel next: verify complete three-clause theorem assembly against previously audited bottom and Frobenius receivers without re-deriving them; if already paid by peer, take next manager-assigned root-reachable gap. HANDOFF manager/editor/formal audit. Preserve accepted baseline and separate prime callers.
