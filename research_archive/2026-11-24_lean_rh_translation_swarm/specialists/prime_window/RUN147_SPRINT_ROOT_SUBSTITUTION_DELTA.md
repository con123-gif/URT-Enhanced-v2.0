# RUN147 — root lemma: simultaneous Gauss substitutions at the actual A1 caller
30 November 2026, 07:15 GMT cycle. Human source-matched derivation, pending independent audit, not native replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207. Manager 07:12 board blob d7df1201eefa2a71d914173a955836ee761a124a assigns precisely RootLemma 112–134. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 3e0b0ddbb33da08a50a69986d154d6db8cbe2d4e, spine cf5592c3c8ff8679a514084b2f0b6e6708279ea0. Reuse RUN146 extraction and finite bad-score argument, not a parallel root theorem.

## Exact context and notation
RootLemma.lean blob 0b933c458f7ccf3ee856dfda11a145a846d667b7, 88–154; TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144, 23–46,55–61,77–82,108,128–129,147. R arbitrary commutative ring, W local, a != a', tau(a)=tau(a'), T.w²=p, P=p^o0>=5, q=P^N=card residue W, N nonzero, original alternating letters and iterated Frobenius congruence modulo p. Same f, alpha, l, c and h over ALL Levi translates. Write y_s=rootVar(a,a',s), x_s=rootVar(a',a,s), d_s=(s-i).val, B_s=P^d_s, g_s=c(y_s)-c(x_s) in [2/5,8/5], u=g_i/q>0. Use V for inner polynomial variable (not the source's extraction lemma V). Outer variables denoted Y_s,X_s. Set m(x_s)=q B_s, m(other)=0; e(y_i)=q, e(y_s)=B_s for s!=i, e(other)=0. The collapse pi sends y_i to x_i and fixes the rest. G(t,v) gives V weight t and outer variable z weight c(z)-t v(z); coefficients pay w-adic ceiling, additive and multiplicative as in RootLemma 36–68. No valuation field or cancellation of nonunits required here. Put L=l+c·alpha.

## 1. Exact substitution table, with both parity orientations
Let epsilon_s=-1 if parity(s)=parity(i), +1 otherwise. In the (a,a') coordinates, swap times transvection with parameter t_r=-r if i even and r otherwise is [[0,1],[1,t_r]]; its inverse transpose is [[-t_r,1],[1,0]]. By definition y_s=a' on even s and a on odd s; x_s is the other index. Hence, writing b_s=iota_s(r), polyAction(g(r)) sends Y_s -> X_s+epsilon_s b_s Y_s, X_s -> Y_s, fixes all remaining variables. Since tau(a)=tau(a'), both factors lie in the original Levi. This is precisely ag in the source, including epsilon_i=-1.

The source chi, eta and psi=chi-eta (here extended by algebra evaluation, not subtracting two algebra homomorphisms) have the following values:
- at i: chi(Y_i)=psi(Y_i)=X_i; chi(X_i)=psi(X_i)=X_i V^q; eta=0 on these variables;
- at s!=i: chi(Y_s)=Y_s, chi(X_s)=X_s V^(q B_s); eta(Y_s)=epsilon_s X_s, eta(X_s)=epsilon_s Y_s V^B_s;
- all other variables are fixed by chi=psi, eta=0.

## 2. A,D from two strict margins
At G(-u,m), each chi(z) has grade exactly c(z): this uses u q=g_i for Y_i. For nonzero eta at s!=i the excess of its grade over c(z) is, respectively,
    u q B_s - g_s >= (2/5)*5-8/5 = 2/5,
    g_s - u B_s >= 2/5-(8/5)/5 = 2/25.
Indeed 5<=B_s<=q/5. Both exceed 1/20. Zero eta imposes no constraint. Apply the native aeval_sub_mem_of_gaussFiltration (70–81) to f1=h(1), chi, psi and delta=-eta. Thus A: chi(f) in G(-u,m)_L (apply the same lemma with zero perturbation, or direct graded evaluation), D: psi(f)-chi(f) in G(-u,m)_(L+1/20). Here and below notation chi(f),psi(f) means the algebra maps induced by the variable substitutions. The perturbation lemma itself follows by replacing one variable at a time in each monomial: a difference has one factor at grade c+1/20, remaining factors at c; additive sums retain grade. This does not require division or a field.

## 3. l2 and S by exact cancellation before filtration
For all h>=0 and r in W, in R[V] put
    E_h(r) = iota_(i+h)(r) + V^(P^h) - (V+iota_i(r))^(P^h).
In R/(p), the prime-power Frobenius is additive, and iota_(i+h)(r)=iota_i(r)^(P^h) by the iterated source congruence. Thus every coefficient of E_h(r) is divisible by p=w², including h=0 (zero polynomial); each monomial V^j has nonnegative inner weight u j. Consequently Z E_h(r) has G(u,e) grade >= c(z)-u e(z)+2 for any outer variable Z=z. This is l2, also for h=N+d_s because i+h=s in ZMod N. It does not assume R is reduced or w is regular.

Set b=iota_i(r) and let S_r be Taylor V->V+b after psi after the above polyAction(g(r)). Exact substitution gives
    S_r(Y_i)=X_i[(V+b)^q-b],
    S_r(X_i)=X_i;
and, for s!=i,
    S_r(Y_s)=X_s[(V+b)^(qB_s)-b_s]
             -epsilon_s Y_s[(V+b)^B_s-b_s],
    S_r(X_s)=Y_s-epsilon_s X_s.
Others fixed. Here epsilon_s²=1 causes cancellation of the constant terms; no inversion of 2. Replace the two brackets by V^(qB_s)-E_(N+d_s)(r) and V^B_s-E_(d_s)(r). At i use V^q-E_N(r). Now in G(u,e):
- at i, main term X_i V^q has grade c(Y_i) exactly; its error grade c(X_i)+2 >= c(Y_i). S_r(X_i) has grade c(X_i).
- at s!=i, the main terms of S_r(Y_s) have grades c(X_s)+u q B_s >= c(Y_s)+2/5 and c(Y_s) respectively. Error grades c(X_s)+2 >= c(Y_s), c(Y_s)-u B_s+2 >= c(Y_s). For S_r(X_s), Y_s has grade c(Y_s)-u B_s >= c(X_s)+2/25, and X_s has grade c(X_s).
- all other variables have exactly their source grade.
Hence every S_r(z) has grade >=c(z). To obtain the actual source Taylor bound rather than a bound on the wrong input, use the original inverse translate as follows. h(g(r)) gives polyAction(g(r)^(-1))f in original filtration; since S_r = Taylor∘psi∘polyAction(g(r)), their composition applied to polyAction(g(r)^(-1))f equals Taylor∘psi(f). Thus for each r, Taylor∘psi(f) is in G(u,e)_L. This is exactly the Taylor bound used in RUN146. No assumption that f itself remains invariant under g(r).

## 4. Actual caller and remaining obligations
The original pi collapse preserves the adjusted outer weight at (-u,m) and (+u,e), including y_i. RUN146 extraction now applies: modulo w^(l+1), U=outer coefficient at pi(alpha) of psi(f), with M=m·alpha and E=e·alpha. A and D give deg U<=M and its coefficient at M equal to f_alpha mod w^(l+1), nonzero by h0. Each Taylor at iota_i(r) has vanishing coefficients below E by S. The local ring Stepanov argument gives qE<=M (unit differences of distinct residue representatives, pairwise comaximal monic factors); hence (E-M/q)/q<=0, the native excess conclusion. Keep the original coefficient extraction uniqueness (pi(alpha),m·alpha determines alpha; q nonzero natural), original hypotheses and original ElementaryDivisors threshold. This supplies the remaining human algebraic primitive of RUN146, pending independent audit of the combined derivation. It does not discharge A1 or authorize retirement.

Adaptive search: rejected expanding full multivariate polynomials or using any field valuation. First selected A,D via the two shared margins; after they paid, switched to S, where direct Taylor expansion was replaced by exact signed cancellation and l2 reused on two cyclic lengths. Backtracked from applying the composite to f directly; keep inverse translate as above. All source contexts retained; no independent variants, new native overlay or general O(N) claim.

## Executed exact finite regressions (not Lean)
The following JS executed in this run, reporting grades=28125, signs=76, frob=5294. Finite rational margin, 2x2 matrix sign and mod-p binomial checks only; no test of the full root theorem, arbitrary rings or Stepanov theorem.
```js
let grades=0, signs=0, frob=0;
for(const P of [5n,7n,8n,9n,11n])for(const N of [2,4,6]){const q=P**BigInt(N); for(let d=1;d<N;d++){const B=P**BigInt(d);for(let gi=40n;gi<=160n;gi+=5n)for(let gs=40n;gs<=160n;gs+=5n){if(gi*B*q-gs*q<5n*q||gs*q-gi*B<5n*q||200n*q-gs*q<0n||200n*q-gi*B<0n)throw Error("grade");grades++}}}
for(const ei of [false,true])for(const es of [false,true])for(let r=-9;r<=9;r++){let t=ei?-r:r,eps=ei===es?-1:1;let matrix=es?[[0,1],[1,t]]:[[-t,1],[1,0]];let y=es?1:0,x=1-y;if(matrix[x][y]!==1||matrix[y][y]!==eps*r||matrix[y][x]!==1||matrix[x][x]!==0)throw Error("sign");signs++}
for(const p of [2n,3n,5n,7n,11n])for(let h=0;h<=3;h++){let n=p**BigInt(h);if(n>400n)continue;for(let b=0n;b<p;b++){let choose=1n;for(let j=0n;j<=n;j++){let coeff=choose*b**(n-j);let expected=j===0n?b**n:j===n?1n:0n;if((coeff-expected)%p!==0n)throw Error("frob");frob++;if(j<n)choose=choose*(n-j)/(j+1n)}}}
console.log({grades,signs,frob});
```
Direct GitHub job-list reads this run: RUN109 46167991747 and RUN132 46292558378 each 3/3 completed success (pick, run, record). No new Lean compilation, no native scanners/pruners executed, no dependency subtraction. A1–C3 open; original 76149 vs alternate 81138 code lines inherited; zero accepted subtraction. Deadline outcome unchanged: canonical conditional draft exists, independent ten-page RH proof not achieved.

RESUME HERE: after audit of the combined RUN146/RUN147 root argument, reconstruct the distinct actual caller ElementaryDivisors.lean 85–112 (blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307): Hermite/Smith orientation, t_i | w^x, and the determinant threshold count via card_le_finrank_translatesIn, keeping the original valuation-pair and surjectivity hypotheses. HANDOFF editor/manager/audit: merge A,D,S at the existing root supplier; in particular verify inverse translate and both signs, not a separate manuscript.
