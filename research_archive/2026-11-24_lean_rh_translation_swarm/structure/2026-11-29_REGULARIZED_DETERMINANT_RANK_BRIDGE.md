# Structural alternative B4: regularized determinant controls row coverage

29 November 2026. HUMAN PROOF of a conditional rank criterion, not a proof of its arithmetic premise, new Lean verification, or RH. User hypothesis: find structure, not just smaller algebra; URT navigates, mathematics establishes the route. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the original proof. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Live spine read blob 49e51d47dbbcfb0a9fd415033d3bbc52e4f98a9d; retain current RUN131 route, RUN109/RUN119, all schedules and active queue. This is a distinct, bounded structural research candidate, not another canonical manuscript.

## Source and prior route
Actual pinned New/Filling/FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76, Data.ramifiedColumns_fill_rows at lines 22–43; New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444, Fits.exists_translate_finrank_comap_le at 301 onward; New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a, Data.projectedPoincare and Data.enough_forms at 121 and 173–178. Use their actual same-data maps. Reuse previous ramified-projector criterion e652114c9ad404800caa51918edffb6b0857f, clipped column-Fourier identity 4cc35babae8b96e3c322db07b44d2ee0d248d2a2, and original centered-moment and relaxed moment routes 5fb8da26fd75fcfe2b80b94932ab986477b6d787 and 4f655794e174b5eb9cc2cbfbaf75d6725c60e7fd. The earlier results do not prove the new determinant premise. Commit-message search for resolvent, determinant invariant, and clipped paths found no identical criterion; not an exhaustive literature novelty claim.

## 1. Determinant and trace give one exact lower-tail certificate

Fix actual D and its finite unitary representation rho on the good row space W, d=dim W>0, v=dim Column>0. Let A_s be the actual full-column ramified filling map in FillingTheorem and Q_s the orthogonal projector onto its image in W. Under the exact native coordinate identifications the Q_s are conjugates of Q_1 by rho(s); normalization by a nonzero scalar does not affect these images. Define M=mean_s Q_s. It is positive semidefinite, M<=I, and tr M<=v because each Q_s has rank at most v. For d>0 retain the original row positivity or the already derived first-moment positivity argument, not circular use of the alternative rank conclusion.

Set T=(d/v) M, with eigenvalues t_i>=0 and sum t_i<=d. Let J = d log 2 - log det(I+T). Define f(t)=log 2+(t-1)/2-log(1+t). Concavity of log gives f(t)>=0; sum f(t_i)=J+(tr T-d)/2<=J. For t<=1/2, f'(t)=1/2-1/(1+t)<=-1/6. Integrating on [t,1/2] shows f(t)>=f(1/2)+(1/2-t)/6 >= (1/2-t)/6. For t>=1/2 the positive part is zero and f(t)>=0. Hence for every PSD M with tr M<=v,
    tr[(v/(2d) I-M)_+] <= (6v/d) [d log 2 - log det(I+(d/v)M)].
Here positive part is spectral functional calculus. This is a deterministic statement, with no assumption of eigenvalue concentration or multiplicity-free symmetry.

New sufficient arithmetic target (DET), eta=b^-2:
    log det(I+(d/v) M) >= d(log 2-eta/12).
It gives weighted deficit <=eta*v/2. The determinant is always positive, even if M is singular; this is not a lower bound on det M itself.

## 2. Exact same-family rank and cost consequence

For any current span F, let P project orthogonally onto F-perp, r=dim F-perp. If Dminus=(v/(2d)I-M)_+, then M >= (v/(2d))I-Dminus. Trace against P gives
    max_s rank(P A_s) >= mean_s tr(P Q_s) = tr(P M)
       >= (v/(2d)) r - tr(Dminus) >= v(r/d-eta)/2.
Rank dominates the trace because P Q_s P is a positive contraction supported on range(P A_s). No commuting assumption for P and Dminus. When F is the full span of actual A_s, every P A_s=0; the same inequality gives r<=eta*d. The full raw projectedPoincare orbit spans a superset by the actual ramifying factorization, so it has rank at least (1-eta)d, stronger than the required (1-4eta)d. No surjectivity assumption on the ramifying operator.

For eta'=1/(4x)>=eta (native scale), while r>4eta'd, the gain is at least 3vr/(8d). The potential 5d log(1+r/(eta'd)) drops by at least (15/8)vr/(r+eta'd)>v. Therefore the same greedy prefix reaches r<=d/x at total |t_set|v<=5d log(1+4x). Extend a basis of that prefix by actual full-orbit generators, preserving the same q and spanning short S, to rank N>=(1-4eta)d with tail k<=d/x. All short and index witnesses and the paired height remain exactly those in the existing spine. Thus DET suffices for the current B4 selection output, not the full IsSpread statement or the whole RH proof. No new first-moment assumption is needed beyond d,v positivity and the actual ramified-map identifications; DET itself is the outstanding arithmetic input. The full A and C quantitative suppliers remain open.

## 3. Same determinant in column Fourier blocks

Write B: C^c -> W for an isometry onto im A_1 (c=rank A_1<=v); c may be zero. This is a rank-only orthonormal coordinate choice, not a replacement of the global short family or its integral basis. Q_1=BB*. The existing Fourier block identity applies to K(g)=B* rho(g) B. For an irrep pi of degree n_pi let F_pi have c-by-c blocks (n_pi/|G|)sum_g conj(pi(g)_ij) K(g). Schur orthogonality gives F_pi=J_pi*J_pi and M on that isotypic sector is I_(n_pi) tensor (J_pi J_pi*/n_pi), with J_pi the concatenated component maps. By Sylvester's determinant identity det(I+UV)=det(I+VU),
    log det(I+(d/v)M)
      = sum_pi n_pi log det(I+(d/(v*n_pi)) F_pi).
Zero eigenvalues and absent irreps contribute log 1=0; retain all multiplicities. This expresses the single structural rank certificate entirely through regularized column-side determinants. It uses a projector on the actual ramified range rather than merely the unramified amplitude map. Extracting that projector/Gram inverse in the native arithmetic context and proving the logdet lower bound uniformly are hard OPEN steps. Do not infer the bound from group symmetry, full volume factorization, or product formula alone. The regularized positive determinant here is different from the signed relative height determinant in C; the resemblance is an opportunity, not an equality of those operators.

## 4. Strict separation from the old sharp moment, executed checks

For an abstract cyclic group of order d=2^24, let W=C^d be its distinct characters and choose a rank-one unit column with squared coordinates 2/d, (1-1/(d-1))/d repeated d-1 times. Its averaged projection has normalized T spectrum 2, 1-1/(d-1) repeated d-1 times. For b=1000, eta=10^-6, J/d=[log(2/3)-(d-1)log(1-1/(2(d-1)))]/d <=1/d < eta/12 (use -log(1-u)<=u/(1-u)). Yet the relative second moment excess tr(T²)/d-1 = 1/(d-1)>9 b^-4. Thus DET need not imply the old sharp moment bound. This is an abstract separation, not a claim that actual D has this spectrum, nor a proof that DET is globally easier than all previous sufficient criteria.

Executed Python numerical regression, seed 20261129, 7000 abstract nonnegative spectra of sizes 2,3,4,8,16,32,64, including zero eigenvalues and trace <=d: every deficit<=6J check passed (tolerance 1e-10). Cyclic example evaluated J/d=5.634719094182057e-9, eta/12=8.333333333333333e-8; moment excess=5.960464832810452e-8 versus old 9e-12. Reproduction:
```python
import math, random
r=random.Random(20261129)
checks=0
for d in (2,3,4,8,16,32,64):
 for _ in range(1000):
  t=[r.expovariate(1) if r.random()>.15 else 0 for _ in range(d)]
  s=sum(t)
  t=[x*d/s*r.uniform(0,1) for x in t] if s else t
  gap=d*math.log(2)-sum(math.log1p(x) for x in t)
  deficit=sum(max(0,.5-x) for x in t)
  assert deficit<=6*gap+1e-10
  checks+=1
print(checks)
```
The calculus argument, not these numerical models, proves the abstract implication. No actual arithmetic spectra computed, no fresh Lean or graph retirement. No O(N) proof discovery claim.

RESUME HERE: manager/integration may compare DET with existing CLIP and exact second-moment suppliers; seek a direct uniform lower bound for the regularized determinant of the actual ramified column-Fourier blocks. If it cannot be obtained more directly than native moments, park this branch rather than duplicate the existing B4 proof. Retain all original guards and current rank replay. User structural conjecture is not yet established.
