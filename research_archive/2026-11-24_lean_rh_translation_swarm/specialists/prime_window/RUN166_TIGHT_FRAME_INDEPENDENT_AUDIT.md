# Prime-window RUN166 — independent tight-frame audit at the actual jet receiver
1 December 2026. **Accepted human reconstruction of the tight-frame existence supplier relative to the original period norm and cyclotomic/CM setup; not a new Lean replacement.** Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Board c2dcd607840e640e9e25053b457826189900a02c (02:12 GMT), mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 137620155b2b9b4e45639785c1cd7b5c89046c2a, ledger 874edb0b4fdac904b7131bfd6368184643939c2b. Audited theta RUN166 blob 3d3b67b6d42a166a6241ed9d46ef70d2788acbf5. Both pinned directives and five URT checkpoints fetched; no schedule or protected-file changes.

## Independent derivation and corrections in scope

Native Parameters.exists_isTightFrame (TightFrameExists:90–148) has Gram length m and multiplicities >= R, not m distinct vectors. Put N=N1, n=(d+1)/4, c=c0, c+bar c=1, c bar c=n. N>1 in actual Parameters (N0 multiple of 18480, towerDeg positive); N=1 is only an extension. Different:47 yields rad(N)|n, hence N|n^N. The map x -> nx^2+x on Z/N is injective by factoring the difference and using the unit 1+n(x+y); finite bijectivity yields unique 0<=z<N with nz²+z+1=Ne. Thus t=1-c+nz has t+bar t=1+2nz, t bar t=nNe, and t(c+nz)=nNe. This last identity pays the local denominator at the same t, not an extra chosen parameter.

**Division-free cyclotomic quotient witness.** For each l|N prime, N=l^a M with l∤M, r=N/l, k=l^(a-1), b=ζ^k, a_l=ζ^r, H(X)=(X^M-1)/Φ_M(X). Since every cyclotomic factor Φ_j of H (j|M, j<M) divides Φ_j(X^l), Q(X)=H(X^l)/H(X) is integral. Classical identities give X^N-1=(X^r-1)Φ_N(X)Q(X^k). Differentiation at ζ gives N=ζ(a_l-1)y Q(b), y=Φ_N'(ζ). Since b^l is primitive of order M (also M=1), differentiate X^M-1=Φ_M H there: M=b^l Φ'_M(b^l)H(b^l). Therefore the explicit integral witness
    V=ζ^(-1) H(b) b^l Φ'_M(b^l)
satisfies M=ζ Q(b)V. Cancelling the nonzero factor ζQ(b) in the characteristic-zero domain gives y(a_l-1)M=NV and V|M. This proves the exact existential at 71–85 without dividing by a residue-ring element or assuming y a unit.

**Gram calculation.** u_(jki)=ζ^j[1_(k=0)a_l^i+(tM/N)(a_l^i-a_l^k)] with 0<=j<r, 0<=k,i<l (use a separate index k here). For CM embeddings σ,τ the two primitive lth roots X=Φσ(a_l), Y=conj Φτ(a_l) have zero sums. Put S=Σ_i(XY)^i. The constant term summed over i,k is S; each linear term is S because ΣX^i=ΣY^i=0; the mixed term is 2l S-2(ΣX^i)(ΣY^i)=2l S. The quadratic term must stay. Multiplication by the j-sum turns S into the full N-root sum N δστ because σ,τ agree on K and ζ generates E/K. The Gram coefficient is c_l=N+M(1+2n(z+lMe)); the block union has C=Σ_l c_l. For every l|N, C≡M_l mod l; other blocks' M_h are divisible by l. Consequently gcd(C,N)=1.

**All large lengths.** e<=nN+1 and lM<=N imply c_l<=2N+2nN[(N-1)+N(nN+1)]<=2(n+1)^2N^4 for N>=2. There are at most N primes, so N(C+N)<=(2(n+1)^2+1)N^6<=(dN)^6 by n+2<=d. Let x=m-R(C+N). Native length assumption implies x>=(N-1)(C-1). Choose A in [0,N) with AC≡x mod N. Then x-AC>=-(N-1), and is a multiple of N, so B=(x-AC)/N is nonnegative. Assign multiplicities A+R to all modified blocks and B+R to root block. Exactly m=(A+R)C+(B+R)N. This does NOT assert |I|=m or that the unit witness has positive multiplicity when R=0.

**Both alpha cases.** WeilDataOfE:198–219 defines α_w=y^-1 when c∈w and 1 otherwise; finiteImage integrality means α_w^-1 u is integral at every w. In the first case y u is integral by y(a_l-1)M=NV and (a_l-1)|(a_l^i-a_l^k). In the second, c^N t≡(-nz)^N t≡0 mod N O_E by t(c+nz)=nNe and N|n^N. Since c is a unit in the local ring at w, t/N is locally integral. This is NOT global divisibility of t by N (indeed coefficient -1 in the quadratic basis). Root powers are integral after α^-1 by inv_α_mem. This pays all-place integrality, not just the tested Gram.

**All-place unit witness in the specified p-adic embedding.** Retain norm_iota_periodFactor (TightFrameExists:36–43), which rests on original CM period identity and valuation invariance; not re-proved by scalar algebra. If the norm is 1, take root vector 1. Otherwise p|N by 52–55. The weight embeddings x↦ι(Φτ(bar x)) agree on K (Different:148 and TightFrameExists:33–37); hence c lies in every induced prime since the common period norm is not 1. Take modified block l=p, j=0,k=1,i=0. Then yu=-t V_p. Both t≡1 at the induced prime (c and n vanish) and V_p a unit (V_p|M_p, p∤M_p). This gives |ι(periodFactor conj Φτ(u))|=1 simultaneously for every τ. R=0 permits zero weight on the witness; the theorem quantifies i in the original finite family, not its positive-support subset. Do not infer unit witness survives repetition, and do not demand it at the jet caller.

## Single manuscript substitution at ConjugatesOfJets:59–64

Replace the words 'exact frame existence ... OPEN' ONLY for the local frame-construction supplier, preserving CM period norm, Fock/vacuum realization, derivative stability, all weights and local hypotheses:
With N=N₁, n=(d+1)/4, rad(N)|n, choose z mod N with nz²+z+1=Ne and t=1−c₀+nz. For l|N, N=l^a M_l, a_l=ζ^(N/l), the cyclotomic derivative identity y(a_l−1)M_l=NV_l, V_l|M_l, makes the modified root blocks u=ζ^j[1_(k=0)a_l^i+(tM_l/N)(a_l^i−a_l^k)] integral after α⁻¹ at c₀-primes; elsewhere t(c₀+nz)=nNe and N|n^N make t/N locally integral. Expanding the mixed term gives Gram c_l I, c_l=N+M_l(1+2n(z+lM_l e)); C=Σc_l is coprime to N since C≡M_l mod l. Combine repeated root blocks of length N and modified blocks of length C to achieve every m≥(dN)^6(R+1), with original weights ≥R. For the actual jet choose m=M_jet², R=0, M_jet=p(dN)^6+1, so p∤M_jet and repeat vectors to weight one. The same construction provides the native all-τ unit witness (root 1 or y u=−tV_p) before repetition. Retain the exact period norm theorem and separate CM realization.

This is one supplier at the existing caller, not a second proof path. At R=0, M_jet²≥(dN)^6; gcd(p,M_jet)=1 by construction. The native caller discards the separate witness, uses hw.repeat_vectors, and passes the identical M_jet to exists_finitePart_of_isTightFrame. No independent proof of that Fock theorem, of the marked collision norm, or of CM derivative stability follows.

## Independent exact regression (actually executed Python/SymPy 1.14.0)
Different from peer's full Gram enumeration: independently check polynomial quotient/product, explicit V, separate bilinear coefficients, modular quadratic local denominator and coin threshold. Small inputs are model cases, not asserted Parameters instances. Run with Python + SymPy.
```python
from sympy import Poly, cyclotomic_poly, symbols, factorint
from math import gcd, prod
X = symbols('X')
P = lambda a: Poly(a, X, domain='ZZ')
def phi(n): return P(cyclotomic_poly(n, X))
def at(f, k): return P(f.as_expr().subs(X, X**k))
counts = dict(cyclotomic=0, gram_pairs=0, local=0, coin=0, nonintegral_t=0)
for N in range(2, 81):
    for l,a in factorint(N).items():
        M=N//l**a; r=N//l; k=l**(a-1)
        H=P(X**M-1).exquo(phi(M)); Q=at(H,l).exquo(H)
        assert P(X**N-1)==P(X**r-1)*phi(N)*at(Q,k)
        F=phi(N); V=P(X**(N-1))*at(H,k)*P(X**(k*l))*at(phi(M).diff(),k*l)
        assert (P(X)*at(Q,k)*V-P(M)).rem(F).is_zero
        assert (F.diff()*P(X**r-1)*M-N*V).rem(F).is_zero
        counts['cyclotomic']+=1
    for n in [prod(factorint(N)), 2*prod(factorint(N))]:
        z, = [z for z in range(N) if (n*z*z+z+1)%N==0]
        e=(n*z*z+z+1)//N
        def mul(u,v):
            a,b=u; c,d=v
            return ((a*c-n*b*d)%N,(a*d+b*c+b*d)%N)
        t=(1+n*z,-1); c=(0,1); q=(1,0)
        for _ in range(N): q=mul(q,c)
        assert mul(t,(n*z,1))==(0,0) and mul(t,q)==(0,0)
        counts['local']+=1
        assert t[1]%N!=0; counts['nonintegral_t']+=1
        C=sum(N+(N//l**a)*(1+2*n*(z+l*(N//l**a)*e)) for l,a in factorint(N).items())
        assert gcd(C,N)==1 and N*(C+N)<=(n+2)**6*N**6
        for x in range((N-1)*(C-1),(N-1)*(C-1)+N):
            A=(x*pow(C,-1,N))%N
            assert x>=A*C and (x-A*C)%N==0
            counts['coin']+=1
for l in [2,3,5,7,11,13,17,19,23,29,31]:
    for a in range(1,l):
        for b in range(1,l):
            S=[0]*l; L=[0]*l; R=[0]*l; Q=[0]*l
            for i in range(l):
                S[(a+b)*i%l]+=1
                L[(a+b)*i%l]+=1; L[a*i%l]-=1
                R[(a+b)*i%l]+=1; R[b*i%l]-=1
                for k in range(l):
                    Q[(a+b)*i%l]+=1; Q[(a*i+b*k)%l]-=1
                    Q[(a*k+b*i)%l]-=1; Q[(a+b)*k%l]+=1
            for v,m in [(L,1),(R,1),(Q,2*l)]:
                assert len(set(v[i]-m*S[i] for i in range(l)))==1
            counts['gram_pairs']+=1
assert len({(x*x+x)%4 for x in range(4)})<4
print(counts)
```
Actual output: {'cyclotomic': 133, 'gram_pairs': 3049, 'local': 158, 'coin': 6478, 'nonintegral_t': 158}. Last count is the negative control against global divisibility t/N; additionally n=1,N=4 breaks bijectivity without rad(N)|n. The local checks are ring identities mod N, not tests in every p-adic completion. Symbolic reasoning above, rather than finite tests, proves those local cases.

## Source and adaptive navigation receipts
Direct pinned reads: TightFrameExists 4f2e76afa45ba54fe9040704b505b2da1865f2b4:25–148; Different 44f64349db3642e89b752cc92979999edac5c185:21–52,148,288–302; WeilDataOfE 8baa0621fbd228428a1226da1a8e98aa1251740d:198–219; ConjugatesOfJets 8b841d76bb938d8a18fd4341aa832a20b13dd9e0:55–72; PeriodDefs 7dcfa329642087071f8bc9f1976e004eb7fb20ef:44–51. Root-only frame rejected (Gram length multiple N); modified blocks chosen, resistance recomputed to local integrality and unit witness; reject treating scalar Gram as integrality or removing quadratic cross term; merge local denominators through t(c+nz); replace quotient witness by division-free expression; propagate same M to actual jet receiver, backtrack from positive-support witness (not required by native caller). No formal graph rescan or native rh_scan/prune/reduce/auto/frontier: Lean executable absent locally; no candidate native replacement or replay requested, integration owns dispatch. Historical baseline 46167991747 jobs 141049757839,141049807770,141054376890 directly read completed success, not a new build. No proof of O(N) general search, no native retirement. Board reports matched 76144 lines and zero accepted net subtraction; direct spine 12233 whitespace words, A1–C3 OPEN, D/E conditional. No manuscript edits; editor owns.

**RESUME HERE:** Editor integrate the accepted tight-frame supplier once at ConjugatesOfJets:59–64 (remove only its OPEN flag). Next prime-window task: independently audit the exact CM formal parameter/derivative supplier after theta lane delivers its source-linked result; if not yet available follow manager board rather than duplicate. Preserve every separate CM/Fock and marked guard. HANDOFF TO editor/manager/theta.
