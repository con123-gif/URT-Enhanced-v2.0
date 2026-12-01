# RUN174 — independent C2 deformation leading-degree audit
1 December 2026. ACCEPTED as conditional human argument at the original receiver; not a native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board c2dcd607840e640e9e25053b457826189900a02c (02:12), ledger 874edb0b4fdac904b7131bfd6368184643939c2b, spine 137620155b2b9b4e45639785c1cd7b5c89046c2a. Read sprint and lightning pinned directives and five checkpoints, swarm protocol, handoff, expansion and root AGENTS. Peer under audit: specialists/character_boxes/2026-12-01_C2_SAME_PARAMETER_DEFORMATION_PRIMITIVE_RECEIVER.md blob a0963b3548200e147f1e4abce3120d46988ae369. Board assigns this exact independent audit, not the other lane's proportional-orbit or doubling proof.

## Source and quantifier contract
Direct pinned reads (paths relative to grh-compact/src):
- Lib/Shimura/Deformation/DrinfeldLifting.lean f1c25ba3a3888e19dbf558aeb1b116c3ed5f6daa, finrank_le_of_placeTorsion:34–110. The family f is defined for ALL local k-algebras; hf for all k-algebra maps between them; hf₂ kills points reducing to zero in k[epsilon]; H separates using finite local algebras only. No finite-dimensional hypothesis on W is needed. Retain good place, algebraically closed k, same full lift, pullback and full structure.
- Lib/Shimura/CongruenceRelation/KernelReduction.lean f0243554a3555783bb3baf60ff804311727942d9:59–67 (good place), 74–87 (O_E-linear point transport), 112–118 (nonzero Z(1), scalar action and scaling of epsilon), 147–156 (one parameter before isogeny and test), 207–226 (same-parameter cardinal and singleton conclusions).
- Lib/Shimura/Deformation/TangentBound.lean e913ea6c0867b2412b82cee67db9bd64734af60e:60–81 (actual caller, natural tangent-log family constructed at 73 onward). Its remaining finite-test separation proof is retained; the audit does not prove the entire deformation theorem or global C2.

## Independent mathematical audit
1. Write F=O_E/w embedded in k, q=p^f, n=card D.Index and G(C)=A_x[w](C). The reduction map nu is additive in the stated theorem at KernelReduction:207, and O_E-linear by the actual construction at 215–216 and full-section/base-change linearity; hence F-linear. Even the fibre cardinal cancellation needs only additivity and F-vector space structures. The native torsion cardinal q^n is used at DrinfeldLifting:88. Taking B=k in the first parameter conclusion proves surjectivity: an empty fibre would give tau^0=1=0. Thus d=dim_F G(k) exists and N=|ker nu|=q^(n-d). KernelReduction:217–219 or the nonzero tangent and singleton property gives n-d>=1. Do not confuse q with the absolute norm of a chosen isogeny.
2. Use the representing finite k-algebra Gamma (DrinfeldLifting:45–52), localised at the zero augmentation (53–61). This B is finite local, by the Artinian decomposition of a finite-dimensional commutative algebra, with residue k. Its universal point u gives a bijection between zero-reducing points over an augmented local C and maps B→C (fac plus inj). Apply the actual parameter theorem to u. With tau in ker pi and tau^N=0, use the identity-isogeny receiver on B/(tau). This quotient is local and its universal point is zero. Injectivity of the representing map equates the quotient map with the constant augmentation map, proving ker pi=(tau). Iterating b=pi(b)+tau b' terminates by tau^N=0. Thus B=k[T]/(T^M), 1<=M<=N, with M the exact nilpotence index; the kernel of k[T]→B contains T^N and its monic generator must be a power of T. No reducedness of B, no assumed additive formal group, no new uniformity assumption.
3. The actual nonzero signature tangent Z(1) gives s:B→k[epsilon] at 62–65, with augmentation pi and s(T)=a epsilon, a≠0 (else s is constant by generation, killing Z(1)). Hence M>=2. For b in O_E let m_b:B→B represent multiplication by b on u. This preserves the augmentation. By naturality of point transport, s∘m_b represents bZ(1)=Z(bar b), which is exactly the point represented by sigma_barb∘s, where sigma_c scales epsilon by c (KernelReduction:115–116). Injectivity gives equality of these maps, whence the coefficient of T in m_b(T) is bar b. This checks the orientation of the scalar action, with no division except by a≠0 in k.
4. In R=B⊗_k B=k[T,U]/(T^M,U^M), the ideal (T,U) is nilpotent (its (2M−1)st power vanishes), with field quotient k. Every element with nonzero constant coefficient is a unit by geometric series. Thus R is local, so hf legitimately applies. Addition of the two copies of u reduces to zero and is represented by Delta:B→R. The identity element gives Delta(T)|_(U=0)=T and Delta(T)|_(T=0)=U, hence Delta(T)=T+U+TU h in R. This is not an equality with T+U alone.
5. For l in W, P_l=f_B(u)(l) has zero constant coefficient by reduction and additivity, and zero linear coefficient by hf₂ at s and a≠0. Naturality and semilinearity give P_l(Delta(T))=P_l(T)+P_l(U), P_l(m_b(T))=bar b P_l(T). If P_l≠0 let i>=2 be its lowest nonzero degree. Since i<M, all mixed monomials of total degree i survive R and the leading scalar is nonzero in k. Taking the degree-i parts proves (T+U)^i=T^i+U^i and c^i=c for each c in F. For i=p^r v with p not dividing v, the coefficient of X^(p^r) in (1+X)^i is v mod p; if v>1 it is a nonzero intermediate coefficient. Hence v=1. By cyclicity of F*, q−1 divides p^r−1; writing r=af+s, 0<=s<f, reduction mod p^f−1 gives p^s−1, so s=0 (f=1/q=2 included). Therefore i=q^j for 1<=j<n−d by i<M<=q^(n−d). Only the FIRST nonzero coefficient is constrained; an arbitrary higher coefficient need not have q-power degree.
6. The k-linear map W→Hom_F(G(k),k) ⊕ k^(n−d−1) consists of f_k(·)(l) and the coefficients of P_l at T^(q^j), 1<=j<n−d. If these coordinates vanish, the previous least-degree argument forces P_l=0. For each finite local k-algebra C its residue field is a finite extension of the algebraically closed k and hence canonically k via the structure map. Every point x is the constant lift of its reduction plus a point reducing to zero, represented by B→C. Naturality and additivity kill both f-values. The exact H implies l=0. The target has k-dimension d+(n−d−1)=n−1 (including empty coefficient range). This proves the original dimension implication; it does not prove H at TangentBound or retire the common parameter.

## Manuscript-ready receiver (use once at the deformation caller)
For the finite w-torsion functor G and residue field F_q, the full-section reduction is onto with zero-fibre cardinal q^(n−d), d=dim_Fq G(k). Its zero-local representing algebra is B=k[T]/(T^M), 2≤M≤q^(n−d): the same-parameter nilpotence and singleton test generate the augmentation ideal, and the nonzero signature tangent detects T modulo T². Addition on B⊗B gives T+U+TUh and multiplication by b acts to first order by its residue. For the natural semilinear tangent-killing family, a nonzero P_l=f_B(u)(l) has first degree i≥2; comparing degree i gives (T+U)^i=T^i+U^i and c^i=c for c∈F_q, hence i=q^j, 1≤j<n−d. Evaluation on G(k) and these n−d−1 coefficients is injective by finite-test separation: every finite local point decomposes into its residue lift and a point represented by B. Thus dim W≤d+(n−d−1)=n−1. Retain the actual tangent-log construction, finite-test separation and common-parameter geometry as original suppliers. See DrinfeldLifting:34–110 and TangentBound:73 onward.

## Adaptive choice and independent negative control
Start from the actual shared deformation caller rather than rank-only congruence retirement. Considered reducing to G(k) only (rejected: connected infinitesimal points invisible), imposing an additive coordinate (rejected), and retaining only the first homogeneous coefficient (accepted after locality and signature scalar action). Once those premises were established, the finite-test decomposition removed the need to separately lift all tangent vectors or choose dual functionals in the HUMAN derivation. The q-power rule for every coefficient would be false: the following independently executed exact coordinate-change test in characteristic 2 demonstrates the obstruction. This is not a native PEL test. No new graph scan or source retirement; reuse RUN139's actual incidence and preserve all live nodes and hypotheses.

Run Python 3 (bitsets represent truncated univariate polynomials; sets represent bivariate monomials):
```python
M=8
mask=(1<<M)-1
def mul(a,b):
 c=0
 for j in range(M):
  if b>>j&1:c^=a<<j
 return c&mask
def ev(a,b):
 out=0
 for j in reversed(range(M)):out=mul(out,b)^((a>>j)&1)
 return out
t=(1<<1)|(1<<3)
inv=[a for a in range(1<<M) if ev(a,t)==2]
assert len(inv)==1
p=mul(inv[0],inv[0]); assert ev(p,t)==4
assert p==(1<<2)|(1<<6)
def bmul(a,b):
 c=set()
 for i,j in a:
  for h,k in b:
   if i+h<M and j+k<M:
    v=(i+h,j+k)
    if v in c:c.remove(v)
    else:c.add(v)
 return c
def bev(a,b):
 out=set()
 for j in reversed(range(M)):
  out=bmul(out,b)
  if a>>j&1:out^={(0,0)}
 return out
x={(1,0)}; y={(0,1)}
g=bev(t,bev(inv[0],x)^bev(inv[0],y))
assert g!=x^y
assert all(i and j for i,j in g^x^y)
assert bev(p,g)==bev(p,x)^bev(p,y)
assert bev(p,x^y)!=bev(p,x)^bev(p,y)
print([j for j in range(M) if inv[0]>>j&1])
print([j for j in range(M) if p>>j&1])
print(sorted(g))
```
Executed equivalent script with labelled stdout: inverse degrees [1,3,5]; primitive degrees [2,6]; transported law terms [(0,1),(1,0),(1,2),(1,6),(2,1),(2,3),(2,5),(3,2),(3,6),(5,2),(5,6),(6,1),(6,3),(6,5)]. In t=x+x³, primitive x²=t²+t⁶, whose degree 6 is not a power of 2. It vanishes on tangent, satisfies F_2-scaling and is primitive for the transported law but not for naive additive t. The peer correctly avoids the false stronger assertion.

## Verification boundary
Three pinned source blobs directly matched; original conditional mathematical implication independently accepted (not a Lean check). Direct historical job queries for 46167991747,46232195227,46292558378,46437806433 give 12/12 completed-success jobs; direct RUN109 persisted status b79fa2f7645c9a43ba4568bea712d13dbb1a847c rc0, 928.49s. No lean/lake available locally; no native replay, no new proof-term/axiom evidence, no source lines retired. No independently proved RH or general O(N) discovery. The canonical 12233-word count is the manager's latest recorded count, not a new edit. All A1–C3 remain OPEN, D/E conditional.

RESUME HERE / HANDOFF manager, editor: accept the scoped leading-degree receiver at DrinfeldLifting:34–110 and use the one paragraph only if integrating at its actual caller; retain full universal same-parameter theorem and all other geometric suppliers. Flag the separately pending independent audit of SharpData:253–278 common displacement cutoff from acceleration RUN164; request manager confirmation of the next lane assignment, without duplicating its ongoing SharpData:150–195 doubling identity proof. No new native job or schedule change.
