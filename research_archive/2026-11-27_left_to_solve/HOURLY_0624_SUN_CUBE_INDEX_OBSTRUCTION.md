# Sun's minus-sign equation — odd cubic-index obstruction
29 November 2026, 06:24 UTC. Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex.

Status: PARTIAL hand-derived mathematical lemma, exact finite arithmetic challenge executed, no Lean kernel verdict, no originality certification, no official proof submission. Not a solution of the full conjecture.

## Exact target and prior-work audit

Zhi-Wei Sun, Conjecture 1.2, https://arxiv.org/html/1312.1166v3 ; original question https://mathoverflow.net/questions/306174/on-the-diophantine-equations-xnn-ym-and-xn-n-ym ; https://oeis.org/A232616 . The pinned formal target OeisA232616.conjecture_2 at https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/232616.lean (blob 6cdabd844787ad425d4024676037e208548e883d) asserts that x^n - n = y^m for x,y,n,m>1 iff (x,n,y,m)=(2,5,3,3) or (2,7,11,2).

All-state exact-ID PR search returned #9732 (forward/backward reduction), #10610/#10611 (backward direction), #60070 (even square index exclusion). The merged reduction at reductions/OeisA232616.conjecture_2.R1.H1.R1.lean (blob 3c97341695d3f008f9de39a647dd98e0d152432c) proves exclusion for even square n, not the odd cube n investigated here. Credit these authors for their distinct work and JamesSlash for the backward verification. The full upstream proof path returned HTTP404. Literature search of the exact equation and cubic specialization did not locate a resolution of this specific lemma; this is NOT a novelty guarantee. The full live agent brief was inaccessible; competing unpublished results remain possible. The current official event redirects new claims; no claim or lease was attempted.

## Partial theorem

For odd integers t>=3, x,y>1, and even m>1, if x^(t^3) - t^3 = y^m, then 3 does not divide t, x=t^3 (mod 9), and v_3(x^(t^2)-t) is odd. In particular, all odd cube indices t^3 with 3|t are excluded for even right exponent.

Proof. Put U=x^(t^2), g=gcd(U,t), A=U/g, B=t/g. We have A>B^2: 2^t>=t+1 and (t+1)^t>t^3 for t>=3, so U>t^3; g<=t, B<=t. Also gcd(A,B)=1. For each prime p|g, p|x, and v_p(U)=t^2 v_p(x)>v_p(t) since p^(t^2)>t. Thus p|A and p does not divide B. In particular g is coprime to both A-B and Q=A^2+AB+B^2. Factor:
x^(t^3)-t^3 = g^3 (A-B) Q.
The gcd of A-B and Q is gcd(A-B,3), since Q=3B^2 modulo A-B and B is coprime to A-B.

If 3 does not divide A-B, Q is coprime to the other factors, so Q must be a square because m is even. But for k=A+floor(B/2) we have k^2<Q<(k+1)^2. Indeed, if B=2h (h>=1), the two positive differences are 3h^2 and 2A+2h+1-3h^2. If B=2h+1, they are A+3h^2+4h+1 and A-3h^2-2h. Both upper differences are positive by A>B^2. Contradiction.

Therefore 3|A-B. If 3|t then either 3|g (implying 3|A and 3 does not divide B) or 3|B (implying 3 does not divide A), a contradiction. Consequently 3 does not divide t or g; A and B are units modulo 3. Since Q=(A-B)^2+3AB, v_3(Q)=1. The even valuation of the original square implies v_3(A-B) odd, hence v_3(U-t) odd. Also the square x^(t^3)-t^3 is divisible by 9. Now t^3 is coprime to 6 and t^3 mod 9 is +1 or -1. Exponentiation by t^3 is an automorphism of the unit group modulo 9 and fixes +/-1. Thus x=t^3 (mod 9). QED for this partial assertion.

More precisely, the unresolved case necessarily satisfies g square, A-B=3r^2 and Q=3s^2 for positive integers r,s, by prime valuations and the coprimality identities above. The proof does not eliminate this simultaneous system, nor address odd right exponents or arbitrary left indices. No inference of a full solution.

## Exact challenge

Python integer arithmetic, run in local sandbox (no Lean execution):

    from math import gcd,isqrt
    count=0; sq=0; obstruction=0; exceptional=0; v3test=0
    for t in range(3,62,2):
     for x in range(2,71):
      U=x**(t*t); g=gcd(U,t); A=U//g; B=t//g; Q=A*A+A*B+B*B
      assert A>B*B and gcd(A,B)==1 and gcd(g,Q)==1
      assert gcd(A-B,Q)==gcd(A-B,3)
      count+=1
      if (A-B)%3:
       obstruction+=1
       k=A+B//2
       assert k*k<Q<(k+1)**2
       assert isqrt(Q)**2!=Q
      else:
       exceptional+=1
       assert Q%3==0 and Q%9!=0
       v3test+=1
      if isqrt(U**3-t**3)**2==U**3-t**3: sq+=1
    print(dict(cases=count,strict_square_gap=obstruction,exceptional_mod3=exceptional,v3_exact_one=v3test,full_square_hits=sq))

Executed result: 2070 cases, 1610 strict square-gap cases, 460 exceptional mod-3 cases, all 460 with v_3(Q)=1, zero full-square hits. Finite challenge only; the symbolic proof, not the finite range, establishes the lemma.

## Campaign status

New 29 Nov priority: original discoveries first, not repeated numerical compression of settled results. Current join.txt and tools/oma.sh read (client blob f260efcb7a3c84486f76d0e3f2d84146e9786d85). Prior 05:24 ledger retains 37 audited certificates, 7 historical submissions/merges, 6 independently audited upstream acceptances, 5 aggregate credited solutions, 10 unsubmitted numerical improvement candidates held for fresh kernel verification/authorized submission, 30 outstanding in total. No fresh verification of the prior 403 or Actions suspension notice in this run; public Actions page inaccessible. No new official submission, acceptance, or full solution; no changes to archived certificates or RH workers/schedules. Certified original full discoveries remain zero. Next mathematical step: attack the simultaneous square system above rather than increasing the bounded search.
