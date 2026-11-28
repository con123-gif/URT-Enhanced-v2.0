# RUN115 — uniform finite Bessel collision bound via two Krylov chains
28 November 2026. HUMAN PROOF of the uniform quantitative local estimate under the explicit split-character model of RUN113–114, including BOTH middle pairings. Actual exact regressions executed. Source-matched application conditional on auditing the finite character/reduction identification; no new Lean replay, no terminal deletion or RH completion. Credit Alpöge, Sernau, Claude and collaborators for upstream. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## 1. Preflight and target
Latest mission c894234c49cf82dac100631755fe71fc01127a7b (including mandatory lightning directive), spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, obligations ff05be6e277abc5f9b955c52e1577d8712f0a86e, human manuscript 619ae01be98c32e053eef1c8bcd44ccddd0664e7 (targeted opening and earlier B notes), AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, SWARM, HANDOFF, EXPANSION, current state/protocol opening excerpts and five linked lightning checkpoints read. Baseline 46167991747 pick/run/record all independently reread as success. Retain it and the ledger's later RUN111 joint terminal acceptance. No new graph cut. RUN114 460531c3991375ac1b1e43053b631db2f110703b solves individual finite orbit sums, but triangular inversion alone does not give the desired uniform bound. RUN112 367feb245a7b7c90f7bc4d639d614cca366ef2b8 gives actual trace reduction; RUN113 70309b13958adf632a059cb3cd0dce1e68eba341 gives exact additive Fourier duality. Reuse those and retain second-level support/phase transport. Target: New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444, re_trace_besselS_le, lines 38–100, particularly floorZeroForm estimate lines 50–72. Do not conflate this with other floor consumers or full B3/B4 closure.

## 2. The decisive new state: decorated opposite Krylov flags
Let q be any prime power, V over F_q of dimension n=m+2r, r>=1, m>=1. Let J be strictly upper block matrices for block sizes (1^r,m,1^r), H=1+J, d=dim J=r(2m+2r-1). Assume psi a nontrivial additive character and ell a linear functional supported on adjacent blocks with every adjacent component nonzero of rank one (RUN113 premises). With trace pairing ell(A)=tr(LA), take K=L+Jperp. Thus K prescribes strictly lower blocks and leaves diagonal/upper blocks free. By scaling the singleton basis vectors along their two chains, the successive singleton entries of L may be taken as 1. Write beta!=0 in the middle M for the lower block from the last first-chain column and alpha!=0 in M* for the lower block into the first last-chain row. Put c=alpha(beta); allow c=0 (requires m>=2). This is a change of basis, not a change in norm.

For Y any endomorphism of V, define the nonnegative density
    D(Y)=q^d Pr_{g uniform GL(V)}[g^(-1)Yg in K].
By RUN113's unitary additive Fourier transform and conjugation-equivariance, the required local squared counting norm of the centralized supported character on GL(V) is exactly E_{Y uniform Mat_n} D(Y)^2. In particular E D=1. No singular matrices are excluded on the dual side.

Count the GL-homogeneous decorated configurations of the prescribed lower blocks. They consist of:
* E_0=0<E_1<...<E_r with a specified nonzero vector in each E_i/E_(i-1);
* F_0=0<F_1<...<F_r in V*, each with a specified nonzero vector in F_j/F_(j-1), and F_r annihilates E_r (the F-chain is in reverse singleton order);
* a nonzero beta' in W=ann(F_r)/E_r and nonzero alpha' in W* with alpha'(beta')=c.

Each chain has dimensions i or j. GL acts transitively: choose representatives for the graded vectors, middle quotient basis realizing the nonzero vector/covector pair, and a compatible dual basis for the F-chain. GL_m is transitive on such pairs of fixed c: for c!=0 use a basis starting with beta' and other vectors in ker alpha'; for c=0 choose a second vector on which alpha'=1 and remaining basis in ker alpha'. Hence uniform g induces uniform configurations, numbering exactly
    T=prod_{k=m+1}^n(q^k-1) (q^m-1) (q^(m-1)-1_{c=0}).          (115.1)
Indeed choose the E graded vectors in V/E_(i-1), then the F graded vectors in ann(E_r)/F_(j-1), then beta' and alpha' in the m-dimensional quotient. All factors positive under the premises.

A configuration is compatible with Y iff Y takes each first-chain graded vector to the next modulo the preceding span, with terminal image beta', and the dual action Y* does the same on the reverse F-chain with terminal image alpha'. The terminal images are in W and W*, respectively. These conditions precisely specify the strictly lower blocks of g^(-1)Yg: the first r columns and last r rows cover all those blocks, with overlapping cross blocks zero. The conditions are independent of the choices of representatives, because each preceding span maps into the next span. Thus compatibility is equivalent to g^(-1)Yg in K.

Crucial cancellation: each compatible configuration is determined uniquely by just its two starting vectors v in V and w in V*. Put v_i=Y^i v, w_j=wY^j. The spans of v_0,...,v_(r-1) and w_0,...,w_(r-1) are the E/F flags and the successive classes are their specified vectors. The classes of v_r and w_r are beta',alpha'. Existence of this configuration is EXACTLY
    v_0,...,v_r independent; w_0,...,w_r independent;
    wY^t v=0 for 0<=t<2r; wY^(2r)v=c.                       (115.2)
Indeed orthogonality of the two initial chains and the two terminal/initial cross pairings gives precisely the first 2r scalar equations (use i+j=t); the terminal middle pairing gives the last equation. Conversely these equations give the compatible decorated flags and quotient vector/covector pair; independence gives nonzero classes. The chain relation forces all remaining grades. In particular if P(Y) counts pairs satisfying (115.2),
    D(Y)=q^d P(Y)/T.                                          (115.3)
This reduces a full orbital count to two ordinary Krylov chains, not a rank-only cancellation or an assumption about Jordan-type sums.

## 3. Uniform bound, both paired and unpaired cases
Write l(v) for the dimension of the cyclic space generated by nonzero v (equivalently the first index l with Y^l v dependent on its predecessors; 1<=l<=n). For c!=0, (115.2) forces l>=2r+1: otherwise w vanishes on the whole cyclic space and the last pairing is zero. If l>=2r+1, the 2r+1 conditions on w are independent, giving exactly q^(n-2r-1) solutions before requiring dual independence. For c!=0 all those solutions have dual independence: pair a putative relation among w_0,...,w_r with v_(2r),v_(2r-1),...,v_r, obtaining a triangular matrix with diagonal c (or choose the largest nonzero index and pair with the complementary power). Thus for c!=0 P(Y) is EXACTLY q^(m-1) times the number of nonzero v with l>=2r+1.

For c=0, retain only an upper bound: if l>=2r+1 at most q^(m-1) solutions; if r+1<=l<=2r at most q^(n-l) solutions since w must annihilate the whole cyclic space; if l<=r, none. Omitting the w-independence constraint gives a legitimate upper bound. Define
    C=q^d(q^n-1)q^(m-1)/T
     = [prod_{k=m}^{n-1}(1-q^(-k)) (1-1_{c=0}q^(-(m-1)))]^(-1).
For fixed Y, D(Y)<= C E_{v uniform nonzero} h(l(v)), where h(l)=1 for l>=2r+1, h(l)=q^(2r+1-l) for r+1<=l<=2r if c=0, h(l)=0 otherwise. In the c!=0 case D<=C pointwise. In the c=0 case Jensen for the finite uniform v distribution gives
    E_Y D(Y)^2 <= C^2 E_{Y,v} h(l(v))^2.
For fixed v and uniform Y, expose Y successively on the independent vectors v_0,...,v_(l-1). Given the values on previous independent inputs, its value on the next independent input is uniform in V (uniform extension of a linear map). At step l, dependence therefore occurs with conditional probability q^(l-n). Hence Pr[l(v)=l] <= q^(l-n), with the exact preceding survival product prod_{i=1}^{l-1}(1-q^(i-n)). It follows that
    N_local := E_Y D(Y)^2
      <= C^2 [1+1_{c=0} sum_{l=r+1}^{2r} q^(4r+2-l-n)]
      <= C^2 [1+1_{c=0} r q^(r+1-m)].                         (115.4)
This resolves the uniform quantitative bound left open in RUN114, without computing any individual Jordan orbital sum. For c=0 the maximum exponent is at l=r+1. For r=0 the trivial J={0} model has norm 1; actual native r>=10^5. The large middle dimension is essential to the uniform bound, and no claim that the estimate is sharp at small m.

## 4. Exact scale comparison at the intended Moments caller
Assume the native split-character identification of RUN113. Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727 lines 31–58 gives q>=b^10, r=shape.ϱ<=b, m=shape.k+1>=r+2, f=numInfPlaces<=b/1000, b>=1000. Thus, using prod(1-x)>=1-sum x on [0,1],
    N_local <= (1+r/q)/(1-(2r+1)/q)^2.
The denominator is positive. For t=(2r+1)/q<=1/2, -log(1-t)<=2t and log(1+r/q)<=r/q, so
    log N_local <= (9r+4)/q.
For the SAME residual level i, the supported character, conjugation average and counting norm factor over the f chosen split pairs; hence
    log N_total <= f(9r+4)/b^10 <= 13/(1000 b^8) < 1/2 < log 2.
Therefore N_total<2, the exact required numerical input to RUN112's trace argument. If x is the native self-adjoint central idempotent, sum |x(s)|²=Re x(1)<=b^-8/2. With the established amplitude support/identity transport, Cauchy–Schwarz gives Re trace <= columnDim sqrt(Re x(1) N_total) <= b^-4 columnDim. No changes to the second level, class, full amplitude, phase or scale parameters. This is a complete uniform proof in the explicit finite split model and the exact scale comparison. The original geometric floor estimate is a candidate to bypass at THIS caller, not elsewhere.

## 5. Native bridge and live dependencies (not yet retired)
Read FloorGroups.lean ec03810781f335ba1c19f6b818b015f6d4014bac, BesselSubgroup.lean 4cfedb82d9c709e48f4c7ada365b284a9e68642d (simpleRootSum), StandardLevel.lean ec149f4a38c54931f75c7e106ce94d1d6e65c5a4, Setup.lean and GlobalToLocal.lean 6b717f446ef9a78dc4ae91400a2394bba8d91610 lines 76–97, 118–119, 231–243. Important new anchor: the latter 118–119 states the self-dual character annihilator condition (for all r in O, charOnPlaces(r*a)=1) iff a in O. Together with Setup.g_dvd_iff and the star-disjoint chosen places, this is the correct source for the conductor-one residue character on each chosen and star-chosen coordinate, not an assumption that the two coefficients are equal. The inverse-transpose relation at the split pair sends the first simple-root chain at the opposite place to the reversed last chain with nonzero terminal functional because the middle Gram is invertible. The dual proof covers either c=0 or c!=0, so the middle pairing is no longer an obligation. The exact named finite reduction/character factorization, including conductor and product support, still requires source audit and native statement/bridge replay. Keep original floorZeroForm, B1–B4, and all root suppliers live; other floor callers continue to need it. No Lean executable in this run, no new native theorem or terminal dependency audit. The one-caller human quantitative gap is closed conditional on the explicit bridge, not the full RH proof.

## 6. Dynamic lightning search record
Initial branch: bound RUN114 flag inversion coefficients. Obstruction: rank cancellations cannot be squared and absolute values after triangular inversion lose the desired uniformity. Second branch: Mackey/P double-coset bound. Obstruction: counting relative-position cells without all character-consistency constraints incurs factorial many terms, not controlled by q>=b^10 alone. Retain these routes as archive evidence, no invalid cuts. Recomputed resistance after returning to the exact dual positive norm (RUN113): K prescribes only adjacent lower blocks, so replace full orbit counts by the two forced Krylov chains. This removes dependence on the number of Jordan types entirely. Paired case resolved by pointwise density, recomputed the unpaired residual (short cyclic vectors) and resolved by finite Jensen and exact sequential exposure. Both routes merge at (115.4) with their c-specific premises preserved. Shared caller transport reused without rescanning dependency graph; no new graph traversal benchmark or general O(N) proof-search claim.

## 7. Actual exact regressions
Executed Python stdlib /tmp/rh115.py SHA256 30a097da030bdd815e64de49259625126680620f26971f96d355b0fd47f62195. Exhaustive binary matrices:
* r=1,m=1,c=1: 512 matrices, dual/primal norm 32/21, bound 64/9.
* r=1,m=2,c=1: 65536 matrices, norm 352/315, bound 1024/441.
* r=1,m=2,c=0: 65536 matrices, norm 80/63, bound 8192/441.
Total 131584 matrix evaluations across three configurations (same n=4 matrices reused for the two distinct pairings). All exact dual collision sums agree with independently enumerated primal nilpotent sums using orbit sizes from centralizers. 18 direct GL basis conjugation comparisons (6 matrices each over 168, 20160, 20160 bases, respectively) agree exactly with (115.3). 48 seeded additional checks of paired formula at (r,m)=(2,1),(2,2),(2,4),(3,2), 12 matrices each, all agree with direct v,w enumeration. Two extra primal checks r=1,m=3,c=0 and c=1 give 3376/3255 and 3344/3255, respectively, both below the bounds. These are finite regressions, not native Lean tests.

Core reproducible exact test (binary fields, no dependencies; uses the same arithmetic as executed script):
~~~python
from fractions import Fraction as F
from itertools import product
from math import prod
def dot(v,w):return (v&w).bit_count()&1
def apply(cols,v):
 z=0
 while v:
  b=v&-v;z^=cols[b.bit_length()-1];v^=b
 return z
def rank(vs):
 basis={}
 for x in vs:
  while x:
   i=x.bit_length()-1
   if i in basis:x^=basis[i]
   else:basis[i]=x;break
 return len(basis)
def tr(cols,n):return tuple(sum(((x>>j)&1)<<i for i,x in enumerate(cols)) for j in range(n))
def chain(cols,v,t):
 out=[v]
 for _ in range(t):out.append(apply(cols,out[-1]))
 return out
def configs(q,r,m,c):
 n=m+2*r
 return prod(q**k-1 for k in range(m+1,n+1))*(q**m-1)*(q**(m-1)-(c==0))
def d(r,m):return r*(2*m+2*r-1)
def paircount(cols,r,m,c):
 n=m+2*r;cnt=0;dual=tr(cols,n)
 goodw=[w for w in range(1,1<<n) if rank(chain(dual,w,r))==r+1]
 for v in range(1,1<<n):
  vs=chain(cols,v,2*r)
  if rank(vs[:r+1])<r+1:continue
  cnt+=sum(all(dot(w,x)==0 for x in vs[:2*r]) and dot(w,vs[2*r])==c for w in goodw)
 return cnt
def paired_formula(cols,r,m):
 n=m+2*r
 return sum(rank(chain(cols,v,2*r))==2*r+1 for v in range(1,1<<n))*2**(m-1)
def bound(q,r,m,c):
 n=m+2*r
 C=F(q**d(r,m)*(q**n-1)*q**(m-1),configs(q,r,m,c))
 return C*C*(1+(sum(F(q)**(4*r+2-l-n) for l in range(r+1,2*r+1)) if c==0 else 0))
def orbit_size(n,rs,q):
 mu=[a-b for a,b in zip(rs,rs[1:])];mult=[a-b for a,b in zip(mu,mu[1:]+[0])]
 gl=prod(q**n-q**i for i in range(n));cent=F(q**sum(x*x for x in mu))
 for a in mult:
  for j in range(1,a+1):cent*=1-F(1,q**j)
 ans=F(gl,1)/cent;assert ans.denominator==1;return ans.numerator
def primal(r,m,c):
 n=m+2*r;levels=list(range(r))+[r]*m+list(range(r+1,2*r+1))
 pos=[(i,j) for j in range(n) for i in range(n) if levels[i]<levels[j]]
 phase=[(i,i+1) for i in range(r-1)]+[(r-1,r),(r+(not c),r+m)]+[(i,i+1) for i in range(r+m,n-1)]
 counts={}
 for v in range(1<<len(pos)):
  cols=[0]*n
  for k,(i,j) in enumerate(pos):
   if v>>k&1:cols[j]|=1<<i
  sign=(-1)**sum((cols[j]>>i)&1 for i,j in phase)
  a=cols;rs=[n,rank(a)]
  while rs[-1]:a=[apply(cols,x) for x in a];rs.append(rank(a))
  key=tuple(rs);counts[key]=counts.get(key,0)+sign
 return sum(F(s*s,orbit_size(n,rs,2)) for rs,s in counts.items())
for r,m,c in [(1,1,1),(1,2,1),(1,2,0)]:
 n=m+2*r;T=configs(2,r,m,c);den=2**(n*n);s=0
 for cols in product(range(1<<n),repeat=n):
  pc=paircount(cols,r,m,c)
  if c:assert pc==paired_formula(cols,r,m)
  s+=pc*pc
 actual=F(2**(2*d(r,m))*s,T*T*den)
 assert actual==primal(r,m,c) and actual<=bound(2,r,m,c)
 print(r,m,c,den,actual,bound(2,r,m,c))
~~~

HANDOFF integration/audit: use (115.1)–(115.4) and exact scale comparison as candidate replacement of the finite trace's floor estimate. Do not retire any graph edge yet. Other lanes proceed independently.
RESUME HERE: establish the exact native statement H=product(1+J_w) with chi descending to the prescribed adjacent nontrivial residue characters, using Setup.g_dvd_iff and GlobalToLocal.118–119 conductor plus the star-pair unitary chart; then prepare an exact Moments caller replacement for shared native replay. No need to resolve the middle pairing value. Preserve schedule, baseline, original floor and prior notes.
