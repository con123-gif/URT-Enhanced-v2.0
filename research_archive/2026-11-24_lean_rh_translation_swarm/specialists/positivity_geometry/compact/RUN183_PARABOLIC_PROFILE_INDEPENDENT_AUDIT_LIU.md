# RUN183 — independent compact parabolic profile audit; Liu comparison
1 December 2026. **ACCEPT RUN171 (1)–(3) and the fixed compact shift, conditional on the stated primitive suppliers.** This is the manager's positivity assignment, not a new profile variant, native patch, proof of RH, or closure of W. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude; independent written comparison credit Baiying Liu. Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Intake mission d659bda372380d2f4ce11ced0abb469a0bff9e64, immutable directives c894234c49cf82dac100631755fe71fc01127a7b and 1bcc460bf4a9049ab7897dba26b610ab463236ec, board 11:13 GMT, ledger 2787b30c6781fb53890dbc071c92712865c866e9, spine 4a5d6bb91e22a400de64a2377af4780ef8bdd38c (direct count 13222 whitespace words). Five URT checkpoints, root AGENTS, SWARM/HANDOFF/EXPANSION fetched. RUN171 candidate blob c64bf436475ed46a6e4696d203dd8ff1c3a59c39. Historical baseline 46167991747 actual jobs 141049757839,141049807770,141054376890 directly reread, completed/success. No fresh Lean replay, full graph scan, rh_prune/scan/reduce/auto/frontier execution, new axiom audit, or dependency retirement.

## Scoped mathematical verdict
* MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e:117–165,161–194 returns rows Y_j; MahlerForms.lean e9813ececc420c3d83b2dce1f134a2eb8020b124:54–61 uses their transpose as columns. With column matrix Y, a^-1 Y_A D_x^-1=B has finite integral and archimedean unit-box entries. The product formula gives |det B|=(|det a| 2^(2f sum x))^-1>=1/C, C=max(1,(8fp rd(E))^(fp)). Compactness is in GL, not the ambient matrix ring: for any compact adelic entry set only finitely many exceptional finite places; outside them nonunit determinants cost at least q_v^-1; fixed upper bound U on product of exceptional and infinite factors means q_v<=UC. At those finitely many places uniform positive lower determinant bounds follow, so inverses are bounded by adjugates and the remaining matrices lie in GL_p(O_v). This is precisely the compactness conclusion of MahlerForms:26–39. Empty rank gives identity. Retain Minkowski theorem itself; character lane owns its primitive proof.
* SiegelSets.lean b66ffc7b1f8383e88184259475bd735150e8d0bb:78–97: write gamma^-1 g=n(z)l(a)kappa^-1 with c=0,u=1 from complete splitting. For fixed rational additive cover choose r with nu=r_A+Y_A^-1 z Y_A^-* in N. Put delta=gamma[n(r)l(Y^-1)]^-1. Since Y_A^-1 a=D_x^-1 B^-1, exact ordered multiplication gives l(D_x)n(nu)^-1 delta^-1 g=l(B^-1)kappa^-1 in (Kmax l(M))^-1, and delta^-1 gamma Q=QY_A^-1. Both agree with native ActsOnFrame in line 88. No commuting noncommuting factors; adjoint is the native conjugate transpose, and n(z) fixes Q. Retain Iwasawa/frame, rational cover and rational membership of both factors.
* ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8:92–96 gives **orthogonality**, not span directly; since L=L^perp and gamma P.k has full Lagrangian rank, it has span L. The same span for delta follows by invertibility of Y (SiegelSets:165–167). At g=1 write k'=l(D_x)n(nu)^-1 delta^-1. Then k'^-1 Q=delta Q D_x^-1. For the fixed native coordinate map S.x.1, the entries of S.x.1 delta_A Q are the corresponding rational frame entries embedded adelically (SiegelSets:142–148, mat_ratEmbed, kAdelic); full rank is required. For each column the compact set of scaled entries and product formula for a nonzero rational entry give 1<=C_f B_inf^(2f) 2^(2f x_j), where C_f bounds the finite module and B_inf bounds archimedean entry moduli. Hence a fixed integer d_j<=x_j, equivalently MahlerForms:14–24. This is not archimedean discreteness alone.
* With t=x-d>=0, take a NEW rational b via the same fixed additive compact cover for D_t nu D_t*. Exact identity: n(b)l(D_t)delta^-1=n(b+D_t nu D_t*)l(D_d)^-1 k'. Thus K=n(N)l(D_d)^-1 pr2(Omega) is independent of L and the same g_L enters SiegelSets:149–164. RUN171's shift notation L(D_t) means l(D_t), not the varying Lagrangian. Accept this receiver with the above clarifications. Shell injection, same-profile zero-term bound (ZeroTermHeight:174–194), strict rank m>2p and sums/integrals at SiegelSets:168–184 remain the existing separate receiver, owned by theta lane. Do not infer independent N or absolute W from this audit. No new native compilation.

## Liu v1 cross-check (not an imported RH premise)
Verified https://arxiv.org/abs/2611.38136, v1 submitted 27 Nov 2026 18:52:49 UTC, 603 printed pages, no newer arXiv version shown as of 1 Dec. Alternate https://hexagonmath.org/2611.01134v1 version 1 Nov 28. Read PDF https://arxiv.org/pdf/2611.38136, printed pp29–31 (screens), p151 (screen), p546 (screen); §47 p550 text. The proposition 5.3 cancellation is exactly valid under its own common-family inputs. Let L=f a B^4, B=log b, I0=10 f a B^3 log(1+2b^2), D>0, (1-4/b^2)D<=n<=D. Propositions 5.1 and 5.2 assert (on the SAME independent tuple, after fixing each translate/integral preimage) upper c=n(A-mR+L), index delta<=DI0, lower D(A-3L)<=c+2delta. Subtraction yields
    n mR <= (n-D)(A+L)+D(4L+2I0).
The additional sign is not an automatic consequence of the two bounds. Liu p30 supplies A>=0 for large x via the fixed-d PNT: S(kappa,tau)<=5 kappa B, log(M/Omega)>=19B, log(kappa!)>=0 for the positive integer weights; M>=b^20, log a<=2B and fixed d. Therefore (n-D)(A+L)<=0. For b>=3, B>=128, I0<=30L, n>=D/2, so mR<=128L<=f a B^5. More generally this cancellation is the same rank-deficit relation already in our mission: for lambda=n/D, lambda mR <= 4L+2I0-(1-lambda)(A+L). **Do not transfer Liu's positivity to native mainHeight by notation alone**: New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65:121–145 uses a crude bound and New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a:74–82; source scales and index constants are not identical. A proved native one-sided sign/height lemma is still necessary before replacing the native caller. Prop 5.1 relies on 22.1, 7.10, 16.2 (p31); Prop 5.2 relies on §45 (pp545–546), whose final product-formula inequality uses Prop 23.1 and the rank deficit. §46 Lemma 46.1 p546 requires a twist zero-free in the specified rectangle plus eventual one-sided bound; §47 Prop 47.1 uses fixed-modulus PNT [52, Cor.11.19] and positive weights. No unconditional RH assertion inferred.
Relevant common geometry: Liu §14.1 vicinity p151, eq (39) proof, uses real successive minima in dimension 2fl and the E-span dimension 2fi, then chooses vector i+1 at lambda_(2fi+1), giving product of selected lengths to power 2f <= product of all real minima. Reference [20] J.W.S. Cassels, An Introduction to the Geometry of Numbers, Springer 1997, Ch VIII §4.3 Theorem V. This is a short classical supplier route for the character lane's Minkowski task, conditional on matching the finite coefficient lattice covolume and dyadic rounding; not a replacement for that lane's work. Same product-formula structure (rational determinant times local index and real Jacobian) occurs in the compact-profile theorem and global covolume comparison, but their distinct matrices and hypotheses cannot be identified. No whole preprint theorem imported.

## Exact algebraic regressions independently executed
Python/SymPy, seed 183, Gaussian rational matrices ranks 0,1,2, eight trials each. Use Hermitian upper radical n(Z)=[[I,Z+Z*],[0,I]] and l(A)=diag(A,A^-*), not real transpose. The following reproduces the executed check:
```python
import sympy as s
from random import Random
r=Random(183); I=s.I
def m(n): return s.Matrix(n,n,lambda i,j:r.randrange(-2,3)+I*r.randrange(-2,3))
def inv(n):
    while True:
        A=m(n)
        if A.det()!=0:return A
def rad(Z):
    n=Z.rows
    return s.BlockMatrix([[s.eye(n),Z+Z.H],[s.zeros(n),s.eye(n)]]).as_explicit() if n else s.eye(0)
def lev(A):return s.diag(A,A.inv().H) if A.rows else s.eye(0)
def eq(A,B):return all(s.expand_complex(x).simplify()==0 for x in A-B)
counts=[0]*6
for n in range(3):
 for _ in range(8):
  Y=inv(n); B=inv(n); z=m(n); rr=m(n); bb=m(n); G=lev(inv(n))*rad(m(n)); K=lev(inv(n))
  x=[r.randrange(-3,4) for j in range(n)]; d=[v-r.randrange(0,4) for v in x]; t=[v-w for v,w in zip(x,d)]
  diag=lambda x:s.diag(*[s.Integer(2)**v for v in x]) if x else s.eye(0)
  D=diag(x); T=diag(t); H=diag(d); a=Y*D.inv()*B.inv()
  nu=rr+Y.inv()*z*Y.inv().H; delta=G*(rad(rr)*lev(Y.inv())).inv()
  g=G*rad(z)*lev(a)*K.inv(); Q=s.eye(2*n)[:,:n]; k=lev(B.inv())*K.inv()
  assert eq(lev(D)*rad(nu).inv()*delta.inv()*g,k)
  assert eq(delta.inv()*G*Q,Q*Y.inv())
  kp=lev(D)*rad(nu).inv()*delta.inv()
  assert eq(kp.inv()*Q,delta*Q*D.inv())
  assert eq(rad(bb)*lev(T)*delta.inv(),rad(bb+T*nu*T.H)*lev(H.inv())*kp)
  counts[0]+=1;counts[1]+=n==0;counts[2]+=any(v<0 for v in x)
  if n:
   counts[3]+=not eq(lev(D)*rad(rr+z).inv()*delta.inv()*g,k)
   counts[4]+=not eq(kp.inv()*Q,delta*Q*D)
   counts[5]+=not eq(rad(bb)*lev(T)*delta.inv(),rad(bb+T*nu*T.H)*kp*lev(H.inv()))
print(counts)
```
Actual output [24,8,6,13,14,14]. Four identities in each case; 8 empty-rank, 6 negative-profile trials. Wrong un-conjugated radical, wrong frame scaling, wrong shift order detected in 13,14,14 of 16 nonzero-rank cases. Finite algebra only, not adelic compactness or Lean verification.

Adaptive routing: reject ambient matrix compactness alone; use determinant lower bound then recompute to common compact, reject untransformed radical and reversed inverse, merge frame and normal form with same Y; after success propagate to compact shifted frame, reject inverse dyadic sign and commuting Levi through k'. The remaining work is the separate b_L receiver and primitive Minkowski supplier, not re-testing this normal form. Liu confirms exact cancellation junction but does not remove their premises. No fresh full dependency graph or O(N) general search claim. Current A1–C3 OPEN, D/E conditional; 13222 intake words; verified native net subtraction zero.

RESUME HERE: send this accepted scoped normal form to editor/theta; retain primitive Minkowski, rational additive cover, Iwasawa/frame, Witt and rank guards. Manager coordinate one next distinct unpaid supplier after the theta final assembly; do not reopen RUN171 or import Liu A>=0 as native without matching mainHeight. No spine/ledger edit, no dispatch or schedule change.
