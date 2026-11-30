# RUN155 — C1 crystalline localization and simultaneous denominator cancellation

30 November 2026, manager 17:12 cycle. Human source-matched delta, not native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read mission including pinned sprint 6369213f644dce0fd862090490e048b4723ba17e and lightning 915f23bed902066111065dbdf0c5c3342d15fb52, five linked URT checkpoints, current board f4335e6be305c5701cc6f5f55588cc44d882ff71, live spine 9093cd6ecb98b7e939daff973023add022038f5f, ledger c5944e5aec6ab38cf5d73010e571dbf909f47b31, AGENTS and swarm protocols. Root RESEARCH_LOG.md and RESEARCH_PROTOCOL.md returned 404, docs/RESEARCH_STATE.md available. Follow board's Galois assignment, without repeating RUN154 or its independent audit.

Pinned source:
- BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5, 169–175, 184–186, 205–220 (Bcris embedding, equivariance, fundamental_sequence_surjective).
- BdRPlus.lean f828ee87f4914572d457b364b38c6c6b0fbc8372, 19, 33–42, 77–81, 99–110, 121–152 (regularity, approximation, residue unit, faithful completion, factorization, localization).
- AmaxStructure.lean 1be9736d2c48bece6dd038c72d14b6f807cff9df, 141–155, 236–257 (rings, associated_p_frobEnd_xi, isUnit_smul_of_dvd_mu, locAction).
- ThetaKernel.lean ab5766dd9ea95412ad15247cef74b9b701250797, 113–119, 209–210, 232–234 (Frobenius, nonzero residue of tau, Artin–Schreier–Witt equation, Galois association).
- RUN154 source note blob 48533eaadf40b9376e782c01ffc4ef9e87fcc4ae, prior nonzero scalar; retain independent audit pending at intake.

## 1. Exact localization maps; no circular domain proof

Write A=Amax, S=Ainf, B^+=A[1/p], B=B^+[1/mu], C=BdRPlus and K=Frac(C)=BdR. Keep the original identities mu=xi*tau, phi(tau)=mu, phi(xi)=p times a unit of A, and theta(tau) nonzero. Reuse RUN154 for mu nonzero in B^+ (not assuming a domain there), and RUN153 plus the retained completion/domain results in BdRPlus 129–142 for the injection i:B^+ -> C and C a domain. The image of mu in C is therefore nonzero. Compose with C -> K, where it becomes a unit. The universal property of localization extends the injection B^+ -> K to j:B -> K. Explicitly a/mu^m maps to i(a)/i(mu)^m; equality of two fractions in K gives i(a*mu^n-b*mu^m)=0 and hence a*mu^n=b*mu^m in B^+, so the two fractions agree in B. In particular j is injective; this is the actual Away.lift and lift_injective_iff receiver at BdR 169–175. All original scalar maps agree by the uniqueness of localization lift, not by an assumption that B is a field. This argument retains the known B^+ domain for the earlier source localization instance; it does not use Bcris to prove mu nonzero.

The same identities resolve the actual denominator choices: xi and tau are both units in B because their product mu is a unit there. More explicitly xi^(-1)=tau/mu and tau^(-1)=xi/mu. In C, tau is a unit because theta(tau)!=0 and the original residue unit criterion holds; p is a unit since it was inverted in B^+. But xi is a nonunit of C. Consequently r=xi^k is a unit in B (and K) for every k>=0, and s=p^n*tau^m is a unit in BOTH B and C for m,n>=0. The images of its inverse agree in K by uniqueness of inverses. Never invert mu or xi in C. Since g(tau) is associated to tau in S and commutes with phi, g(mu) is associated to mu. Also phi(mu)=phi(xi)*mu, so phi(mu) is a unit in B. Hence Galois and Frobenius on B^+ extend to B by localization; equivariance of j for Galois follows by comparing the two ring maps on B^+ and using uniqueness on its localization. No Frobenius on K is required or asserted.

## 2. Actual BdR 205–220 surjectivity caller: exact two-denominator cancellation

For arbitrary a in B and beta in K, use the original DVR factorization to write beta=x/(xi^k*u), with x in C, k>=0, u a unit of C. Use the existing completion approximation to choose y in B^+ and x0 in C with x*u^(-1)-y=xi^k*x0. Put Y0=y/xi^k in B. In K this gives beta=Y0+x0. No lift of the denominator unit u to B^+ is needed.

Set a'=a-phi(Y0)+Y0. By the original localization at mu write a'=b/mu^m with b in B^+, m>=0. The actual BPlus.exists_Ainf_approx b 0 (m+1) supplies n>=0, e in S, w in A with
    p^n*b=e+p^n*mu^(m+1)*w.
Use the exact existing Ainf.exists_frobEnd_sub_xi_pow_mul_eq m e (ThetaKernel 209–210), an Artin–Schreier–Witt supplier, to choose c in S with
    phi(c)-xi^m*c=e.
Use Amax.exists_sub_mul_frobEnd_eq with u=phi(xi) divisible by p to choose d in A with
    d-phi(xi)*phi(d)=w.
These are two different equations on their original rings. Do not assume either surjectivity without its source foundation. In particular the second is the already reconstructed p-adic contraction, not an extra Frobenius-surjectivity axiom.

For the simultaneous denominator s=p^n*tau^m and its image in C, choose
    Y=Y0+c/s-mu*d in B,
    X=c/s-mu*d-x0 in C.
Both fractions c/s exist in their stated rings by section 1. Since phi(s)=p^n*mu^m and phi(mu)=phi(xi)*mu, exact cancellation in B gives
    phi(Y)-Y
      = phi(Y0)-Y0 + (phi(c)-xi^m*c)/(p^n*mu^m)
                    + mu*(d-phi(xi)*phi(d))
      = phi(Y0)-Y0 + e/(p^n*mu^m)+mu*w
      = a.
In K, Y-beta=X by the same approximation x0 and the same inverse s. Thus the exact pair required by fundamental_sequence_surjective is constructed with no new scaling, no separate denominator choice for C, and no Frobenius on C or K. The argument includes k,m,n=0 and p=2; only p and the specified units are inverted. This is the human proof of the original two linear_combination calls, not a competing theorem.

## 3. Manuscript-ready delta at existing crystalline receiver

After faithful B^+ -> C and nonzero mu, extend to B=B^+[1/mu] -> Frac(C) injectively by localization. Because mu=xi*tau and theta(tau)!=0, xi and tau are units in B, whereas tau and p (not xi) are units in C. Write beta=Y0+x0 by the original DVR denominator and xi-adic approximation, with Y0 in B and x0 in C. Express a-phi(Y0)+Y0=b/mu^m, approximate p^n b=e+p^n mu^(m+1)w, and solve phi(c)-xi^m c=e in S and d-phi(xi)phi(d)=w in A using the original two suppliers. For s=p^n tau^m the one witness Y=Y0+c/s-mu d satisfies phi(Y)-Y=a by the displayed cancellation and Y-beta=c/s-mu d-x0 in C. Retain original Artin–Schreier–Witt, contraction, residue, regularity, approximation, DVR and Galois inputs. No assumption of a Frobenius action on the de Rham field.

## 4. Adaptive search, controls, and verification boundary

Initial candidate paths: (i) use a fraction field for B itself and extend arbitrary denominators, rejected (B is not asserted a field and the image of an arbitrary B^+ denominator need not be a unit in C); (ii) invert mu in C, rejected (theta(mu)=0); (iii) factor mu and reuse tau's nonzero residue, selected. Once the two localization inverses are established, recompute the outstanding equation: only one common denominator s, not two independently chosen units. The first Frobenius residual is e/(p^n mu^m), leaving exactly mu*w; merge this with the existing Amax contraction for d. Backtrack from attempting to divide by phi(xi) in A (it is p times a unit, not itself a unit there), and from requiring a Frobenius on the de Rham completion. Preserve the original Ainf Artin–Schreier–Witt supplier as the next unaudited local mathematical premise. No graph edge retired and no global O(N) proof-discovery assertion.

Executed local SymPy exact symbolic residual check, 216 identities over the rational function field in independent formal symbols; k,m,n independently 0..5. This checks the algebra after substituting the specified relations, not existence of period-ring elements or a native Lean theorem. Reproduce:
```python
import sympy as s
x,t,p,e,c,d,w,y,yf,b,a = s.symbols('xi tau p e c d w y yf b a', nonzero=True)
f=s.symbols('phi_xi', nonzero=True)
for k in range(6):
 for m in range(6):
  for n in range(6):
   mu=x*t; den=p**n*t**m
   a0=b/mu**m+yf/f**k-y/x**k
   fc=x**m*c+e
   fd=(d-w)/f
   Y=y/x**k+c/den-mu*d
   FY=yf/f**k+fc/(p**n*mu**m)-f*mu*fd
   assert s.cancel((FY-Y-a0).subs(e,p**n*b-p**n*mu**(m+1)*w))==0
print('216 exact symbolic residual identities passed')
```
Actual output: 216 exact symbolic residual identities passed. Symbolic substitution for fd divides by f only in the test field; the proof over A uses the equation directly, no inversion of f in A.

Direct GitHub Actions job lists this run: 46167991747, 46232195227, 46292558378, 46437806433, each pick/run/record completed success (12/12). Original cached comparator only, not a clean rebuild; per manager original 76149 code lines / alternative 81138 inherited, verified net subtraction zero. No lean/lake binaries in local container; no native rh_scan/rh_prune/rh_reduce/rh_auto/rh_auto_frontier execution, no new compilation or root graph. This local supplier is manager-assigned C1; exact new terminal reachability and independent audit are not claimed. No duplicate CI or new overlay; preserve frozen accepted baseline and all source/axiom evidence. A1–C3 and independent ten-page RH assembly remain OPEN, sprint deadline passed without completion.

RESUME HERE: subject to current manager board, audit the precise Artin–Schreier–Witt supplier Ainf.exists_frobEnd_sub_xi_pow_mul_eq (ThetaKernel 209–210) for every n>=0, including n=0 and p=2, tracing the actual artin_schreier_witt theorem rather than assuming additive surjectivity in the Witt ring. Do not repeat RUN144–155; verify first whether a peer already paid it.
HANDOFF TO: manager, editor and independent mathematical audit; incorporate section 3 once at the existing C1 crystalline receiver if accepted, preserve original native declarations and all primitive premises.
