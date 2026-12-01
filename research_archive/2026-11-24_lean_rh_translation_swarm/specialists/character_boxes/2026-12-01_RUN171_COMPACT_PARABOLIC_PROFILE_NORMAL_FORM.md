# RUN171 — uniform compact parabolic profile, at the existing b_L caller
1 December 2026. DERIVED human normal-form/profile receiver under retained adelic Minkowski second theorem, rational additive lattice and native Iwasawa/frame primitives; independent audit pending. No new native proof or RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Intake latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 10:12 93d1064ae46933afb595af9c8c5fd9aee72aa5cb, spine 38535ea502337b991a57f8105d1c93140d5884e4, ledger 5de1b177b8da5b00ee2266a142525b57ca9f8a19. Both immutable mission snapshots 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b, five lightning checkpoints and SWARM/HANDOFF/EXPANSION/root AGENTS fetched. Latest assignment: SiegelSets:86–97, then exact use at :135 onwards. Reuse RUN144 f2db582152780ed4690ed1422b93b752a1434b03, RUN170 882065e7b814083af44807d370041433f0c79bf0, peer profile/Gram audit c2a58790e3669f603e9a3b7370d59b9b18534d7e (fixed-x chart only), joined W audit 8de11f987c2bdfd2b0e266b5a79e9b2a6974dc2e. Do not re-prove determinant, count, or N.

## 1. Uniform basis in the full adelic GL, not just matrix space
Fix a CM field E with d=numInfPlaces E>0 and p frame indices. Let D_x=dyadicDiag x (2^x_j at infinity and 1 at all finite places), x in Z^p, and use the native normalized modulus, |det D_x|=(2^(2d))^(sum x_j). Retain the exact MinkowskiSecond:157–194 theorem: for every a in GL_p(A_E), there are rational independent basis vectors Y_j (form columns of Y, native transpose of the returned matrix) and integral x_j with a^-1 Y_j finite-integral and archimedean joint Euclidean norm <=2^x_j, and
    |det a| (2^(2d))^(sum x_j) <= C0,
where C0=(8 d p rootDiscr(E))^(d p) for p>0. Set C=max(1,C0); for p=0 take the empty basis and M={1}. This is a precise retained arithmetic input, not a claim to have independently re-proved the native Minkowski second theorem.

Put B=a^-1 Y_A D_x^-1. Each matrix entry is in the closed archimedean unit ball times the integral finite adeles; rational product formula gives
    |det B| = 1/(|det a| (2^(2d))^(sum x_j)) >= C^-1.          (1)
Thus the single fixed compact M of such matrices with determinant module >=C^-1 works for ALL a. Justification of compactness in GL (not merely the ambient matrix ring): for a compact adelic entry set, choose a finite set of exceptional finite places containing all nonintegral coordinates, and uniform local entry bounds there and infinity. Product of upper bounds on local determinant modules at these places can be chosen U>=1, independent of the matrix. Every other determinant module <=1. If at an additional finite place it is <1, it is <=1/q_v; (1) forces q_v<=UC. Enlarge the fixed exceptional set by these finitely many places. Outside the enlarged set the matrix belongs to GL_p(O_v), since its determinant is a unit and its entries integral. Inside the set and at infinity each determinant modulus has a positive lower bound C^-1 divided by the product of upper bounds at the other exceptional places (take each upper bound >=1). Consequently inverse entries are bounded there by adjugates and this determinant lower bound. The bounded entries and lower determinant bounds give compact local GL sets; their product with GL_p(O_v) outside the fixed set is compact in the restricted product topology. The actual M is closed inside it by the closed entry constraints and continuity of the global idele module on GL; hence compact. No claim of compactness for arbitrary invertible elements of a compact matrix set. This is an elementary alternative explanation of MahlerForms:26–39, not an alternate native implementation. Also (1) and the original upper bound imply sum x_j <= log(C)/log(2^(2d)) whenever |det a|>=1 (MahlerForms:54–61); the parabolic receiver does not require this sum bound. p=0 is direct.

## 2. Native compact parabolic receiver, with one fixed product compact
Fix complete splitting P of the native split S, native G(S), and maximal compact Kmax. Write n(z)=P.radicalElt 0 z and l(a)=P.levi(a,1). Retain the actual complete-splitting Iwasawa factorization, rational embedding and frame laws from SiegelSets:78–97: for g in G(S), gamma rational isometry, write
    ratEmbed(gamma)^-1 g = n(z) l(a) kappa^-1, kappa in Kmax,
with a in GL_p(A_E). The complement is empty, so the other radical coordinate c is zero and complement unit u=1. The conventions n(z1+z2)=n(z1)n(z2), l(a)n(z)l(a)^-1=n(a z a*) and n(z)Q=Q, l(a)Q=Qa hold for Q=P.kAdelic, P.kCoord Q=1. All operations use the native adjoint (not just real transpose). Apply the uniform basis above to a: B=a^-1 Y_A D_x^-1 in M, hence Y_A^-1 a=D_x^-1 B^-1.
Retain additive rational matrices as a cocompact lattice, precisely IsCovolOneLattice.exists_compact_cover(ratMatrices E p p). Choose the fixed compact N before g,gamma; for the present z pick rational r with nu=r_A+Y_A^-1 z Y_A^-* in N (minus choice is equivalent by the additive group). Define rational delta0=n(r)l(Y^-1) using native rational membership of both factors, and delta=gamma delta0^-1. With y=Y^-1 the exact multiplication is
    ratEmbed(delta)^-1 g=n(nu) l(D_x^-1 B^-1) kappa^-1,
    l(D_x) n(nu)^-1 ratEmbed(delta)^-1 g=l(B^-1) kappa^-1,      (2)
    ratEmbed(delta^-1 gamma) Q=Q y_A.                            (3)
Therefore Omega=N × (Kmax l(M))^-1 is compact and works for all g,gamma at SiegelSets:86–97. Neither Y nor x nor nu is required to stay in a finite set before normalization. The order of inverse factors in (2) is essential; compactness of N does not bound untransformed z, and a rational r cannot generally reduce z before Y^-1 conjugation. (3) is ActsOnFrame with the same y, not a separate choice. All rational embeddings, compact groups, native full frame rank and left inverse are retained. p=0 all empty factors are identity.

## 3. Exact receiver at SiegelSets:135–184
For each L take the native rational gamma(L) with gamma(L)P.k spanning L by the orthogonality/Witt supplier (ZeroTermHeight:92–96, SiegelSets:139–140); use g=1 in (2)-(3). The latter shows delta(L)P.k spans the SAME L. Write kappa'=l(D_x)n(nu)^-1 ratEmbed(delta)^-1 in pr2(Omega). Then kappa'^-1 Q=ratEmbed(delta)Q D_x^-1; the native fixed coordinate conversion S.x.1 kappa'^-1.mat P.kAdelic is the rational frame delta P.k scaled by D_x^-1, as at :142–148. Full column rank from the left inverse (in particular no column vanishes) permits a uniform lower threshold for each x_j. For a compact set of entries, the normalized finite part modulus of any nonzero rational entry represented there is bounded above by a fixed C_f>=1 (finitely many exceptional denominators); the archimedean factors of the scaled entry are each bounded by a fixed B>=1. If a nonzero rational entry a_j satisfies a_j D_x,j^-1 in that compact set, the product formula gives
    1=|a_j|_A <= C_f B^(2d) 2^(2d x_j).
Thus x_j>=ceil(-log_2(C_f B^(2d))/(2d)) uniformly. Equivalently invoke the exact MahlerForms:14–24 rational vanishing threshold as native code does. Use all entries at all places; no arch-only discreteness. Choose once d_j lower thresholds, t(L)=x(L)-d nonnegative, use a NEW rational b(L) in the same fixed N for D_t nu D_t*, and the original compact K=n(N) l(D_d)^-1 pr2(Omega) as in :149–164. Exact cancellation gives n(b)L(D_t)ratEmbed(delta)^-1 in K (L here denotes l, the Levi, not the Lagrangian): n(b)l(D_t)ratEmbed(delta)^-1=n(b+D_t nu D_t*)l(D_d)^-1 kappa'. This is the fixed g_L used by RUN144 and RUN170, not a fresh varying compact set. The previous shell injection and same-profile bound then supply the uniform b_L for every x in N^p when rank T>2p. Do not infer independent N majorant, nor claim the remaining Witt, Minkowski, Iwasawa, rational lattice, representation and measure inputs have been independently proved.

Manuscript-ready insertion at existing shell paragraph (not an extra variant): “Minkowski second supplies rational Y and integer x with B=a⁻¹Y_A D_x⁻¹ in the fixed unit-box matrices and |det B|≥C⁻¹ by the product formula; this set is compact in adelic GL (only finitely many bounded-norm primes can have nonunit determinant, with inverse entries bounded at those and the exceptional places). For the complete-split Iwasawa n(z)l(a)κ⁻¹ of γ⁻¹g, reduce ν=r_A+Y_A⁻¹zY_A⁻* in a fixed additive compact cover, and put δ=γ[n(r)l(Y⁻¹)]⁻¹. Then l(D_x)n(ν)⁻¹δ⁻¹g=l(B⁻¹)κ⁻¹ and δ⁻¹γQ=QY_A⁻¹. At g=1, full frame rank and rational product formula give uniform lower thresholds for x from the fixed compact scaled rational frame. Shift to t≥0 and reduce D_tνD_t* by one rational b; the resulting compact element is the same g_L of the shell count.” Retain precise references and original rank/left inverse/covariance. This is a scoped gap payment, not claimed net subtraction.

## 4. Evidence
Source pin reads: Lib/Adelic/Reduction/MahlerForms.lean e9813ececc420c3d83b2dce1f134a2eb8020b124:14–39,50–61; Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e:117–194; Lib/SiegelWeil/Formula/SiegelSets.lean b66ffc7b1f8383e88184259475bd735150e8d0bb:78–97,135–184; Lib/SiegelWeil/Formula/ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8:92–96,174–194; Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5. Source-reachable receiver selected by current board, not new full proof graph traversal.
Actual executed Python/SymPy exact rational split-block regression (real transpose specialization of adjoint; no adelic proof from this):
```python
import sympy as s
from random import Random
rng=Random(171)
def mat(n): return s.Matrix(n,n,lambda i,j:rng.randrange(-3,4))
def invmat(n):
    if n==0: return s.eye(0)
    while True:
        a=mat(n)
        if a.det(): return a
def nrad(z):
    p=z.rows
    return s.BlockMatrix([[s.eye(p),z+z.T],[s.zeros(p),s.eye(p)]]).as_explicit() if p else s.eye(0)
def levi(a):
    p=a.rows
    return s.diag(a,a.inv().T) if p else s.eye(0)
cnt=bad=neg=zero=0
for p in range(4):
    for trial in range(30):
        Y=invmat(p); z=mat(p); r=mat(p); M=invmat(p)
        x=[rng.randrange(-3,4) for _ in range(p)]
        D=s.diag(*[s.Integer(2)**v for v in x]) if p else s.eye(0)
        a=Y*D.inv()*M.inv()
        kappa=levi(invmat(p))
        gamma=levi(invmat(p))*nrad(mat(p))
        delta0=nrad(r)*levi(Y.inv())
        delta=gamma*delta0.inv()
        nu=r+Y.inv()*z*Y.inv().T
        g=gamma*nrad(z)*levi(a)*kappa.inv()
        assert levi(D)*nrad(nu).inv()*delta.inv()*g==levi(M.inv())*kappa.inv()
        Q=s.eye(2*p)[:,:p]
        assert delta.inv()*gamma*Q==Q*Y.inv()
        cnt+=1; neg+=any(v<0 for v in x); zero+=p==0
        if p and levi(D)*nrad(z+r).inv()*delta.inv()*g!=levi(M.inv())*kappa.inv():bad+=1
print(cnt,neg,zero,bad)
```
Actual output 120,64,30,77: both identities passed 120 cases including 64 negative profiles and 30 zero-rank cases; incorrect un-conjugated radical reduction detected 77 cases of 90 nonzero-rank models. Only algebraic regressions. Historical RUN109 46167991747 jobs 141049757839,141049807770,141054376890 directly reread completed success. No new native compilation, rh_scan/prune/reduce/auto/frontier run, CI dispatch, or terminal dependency retirement. Manager reports native subtraction zero, current spine 13387 words, A1–C3 OPEN; D/E conditional. No RH completion or O(N) general proof search claim.

Adaptive routing: reject bounding just matrix entries (inverse may diverge); route through determinant module using exact same Minkowski basis and product formula, after success recompute to rational conjugation; reject reducing the untransformed z; choose joint normal form (2)-(3), then propagate to the same compact scaled frame and shift (no fresh per-L compact). The remaining live cost is independent audit of this receiver, not redoing the shell algebra or N. No canonical manuscript or ledger edit; editor owns it.

RESUME HERE: independent mathematical audit of (1)–(3), especially actual native complete-splitting Iwasawa and ActsOnFrame orientation, and the :142–164 fixed S.x coordinate conversion and compact shift. If accepted, send editor a single scoped insertion at the existing shell sentence; retain exact MinkowskiSecond:161–194 and rational additive cover as cited primitives. No duplicate N work or native dispatch.
