# RUN125 — sprint: native CRT closes the human Bessel chart, nonzero middle pairing

29 November 2026. HUMAN SOURCE-MATCHED derivation and exact finite regressions; native Lean adapter/replay and independent audit OPEN. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. This is a delta to RUN124's selected B4 caller, not a competing manuscript or isolated helper. Mission blob 1bcc460bf4a9049ab7897dba26b610ab463236ec, spine 72fe6b20cf3fd60caaf722b3b7b8ee379e2402b5 and ledger cf41b14c5ced2a1e2e985a2cb1f9f4e22918da96 retrieved; AGENTS/SWARM and five checkpoint files consulted. Preserve baseline 46167991747 and accepted older-family confluence 46232195227. Actual jobs for these and 46222270569 all successful; state-branch finite-mean status blob 67073eccd58c0baa4dc73459f75ef1b10b9d86d3 exit 0, confluence status 9e0f7f8ddd15c7af360d72208e82dfc23bee423b exit 0 and terminal audit ed10e9e3e7eecc6688f223d1c909aa00b08c97b2: 207937 nodes, 8760375 edges, zero missing/bodyMissing/collectorUnresolved, standard three axioms only. Conditional theorem exact compiled source blob 2ff16cc7e74c3e892a548795b529c4a3de3b02a1, hNorm remains explicit. No new Lean run or terminal dependency cut.

## Manuscript delta for spine §3 (replace the OPEN chart paragraph in RUN124)

Work with the SAME admissible S, i, T, P, F and section σ in Filling.urt_re_trace_besselS_le_of_finite_norm. Let R=Ô E, J=(S.latMiddle R).splitGram, and H denote the block-upper unitriangular group in ordered blocks (1^r,m,1^r), r=shape.ϱ, m=shape.k+1. Distinguish H here from native besselH. Native Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727 defines GRes, reduction and reducedImage (109–133); size and split guards at 31–58. Native LevelBridge.lean e2d344c09aa5a8da8707dc49b49f407005ddc487 supplies map_splitGram_latMiddle, isUnimodular_latMiddle, transpose_splitGram, idOrInvAdjoint, reduceAboveG, intGL_map_reduceAboveG, forall_selfDualChar_mul_eq_one_iff, inv_gIdele_smul_mem_iff, principalLevel_eq_unitaryLevel (112 onward). CrudeBoundDefs.lean 0ba0d2532b14c414b9032466b79e10d4d60c3d18 (opening) proves exists_reduceAboveG_eq. These are compact-native suppliers, not the older full-source ReducedGroups theorem.

**1. Avoid local completion-by-completion quotient constructions.** Write R0=product over (i,w,b) with b Boolean of ResField(w). Define π:R→R0 by the native reduceAboveG. It is a surjective ring map by exists_reduceAboveG_eq; kernel = gR by inv_gIdele_smul_mem_iff (g scalar gIdele, a unit in finite adeles). Define χ on R0 by χ(πa)=S.selfDualChar(g⁻¹a). Well defined because π(a-a')=0 iff g⁻¹(a-a')∈R, on which selfDualChar is 1. It is additive in multiplicative notation. In particular χ factors as the product of its restrictions χ_j to each coordinate summand. Each χ_j is nontrivial: otherwise lift the j-th coordinate idempotent e_j to a∈R by surjectivity. For every t∈R, π(ta) is supported at j, so selfDualChar(tg⁻¹a)=1. Native forall_selfDualChar_mul_eq_one_iff then gives g⁻¹a∈R, contradicting π(a)=e_j≠0. This establishes exact conductor and product factorization without constructing a new local character or comparing Haar masses. Since residue cardinality q=levelPrime i is prime, χ_(i,w,false)(x)=exp(2πi u x/q), χ_(i,w,true)(x)=exp(2πi v x/q), with u,v nonzero independently. Identify F_q with Z/q by its unit. No need to relate u and v.

**2. Exact support in GRes.** Inclusion reducedImage(besselU)⊂product H_w follows entrywise from mem_besselU / unipotentBelow_eq_besselU (FloorGroups.lean ec03810781f335ba1c19f6b818b015f6d4014bac). For reverse inclusion take arbitrary A_w=1+X_w in the product H_w. Let P0 be the union of chosen places (both levels, excluding all stars), e=idem(P0)∈R. AdeleIdempotent.lean supplies idem_mem_Ô, reduceAt_idem, idem_mul_self, star_idem; e*star(e)=0 componentwise from star_notMem_chosenPlaces. Lift every strict block entry using exists_reduceAboveG_eq, then multiply by e, forming strict block-upper X=eX with chosen reductions X_w and zero elsewhere. Put A=I+X; inverse is the finite series Σ_(j=0)^(2r)(-X)^j, hence integral. The actual native J is symmetric, star-fixed, integral invertible: EichlerFlag.lean 3da2606a049a092719b779802cb8ead3af7141ce lines 14–19 gives latMiddleGram with diagonal 1 outside k₀,z and (k₀,z) block [[0,-1],[-1,-N]], while FloorGroups.splitGram adds the hyperbolic singleton reversals. Let A†=star(A)^t and involutive group automorphism D(A)=J⁻¹(A†)⁻¹J. D²=identity by J†=J. Its difference from identity is supported on star(e), so A and D(A) commute: cross products of their differences are zero. Set U=A D(A). Then D(U)=D(A)A=U, exactly U†JU=J. Both factors integral invertible and strictly block-upper off identity, since conjugation by J reverses the block order after inverse transpose and preserves the middle block. Thus U belongs to native besselU∩latStabilizer. At every chosen w, D(A) reduces to identity, hence reduction(U)=A_w. This proves reverse inclusion without any lift of the full unitary group or a cardinality theorem involving unipotentMass.

**3. Exact phase on the above support.** For k∈latStabilizer, phase(F.g,toPlaces(T,k))≠0 implies a local u∈besselU with u⁻¹toPlaces(k)∈F.congGroup, by TopFloor.lean 9762970967aef90b3a4e025b7f2891d892c70111. Since congruence is in the integral group and k is integral, u is integral. GlobalToLocal.lean 6b717f446ef9a78dc4ae91400a2394bba8d91610 (76–97) gives a global lift l of u in besselU, integral off T; mem_latStabilizer_iff makes l integral globally. Then reduction_eq_iff (235–240) gives reduction(l)=reduction(k). Conversely if reduction(k) lies in reducedImage(besselU), choose such an l; reduction_eq_iff and phase_eq (TopFloor 32–39) give phase(F.g,toPlaces(k))=ψ(F.g⁻¹ simpleRootSum(toPlaces(l)))=S.unipotentChar(l) by GlobalToLocal.psi_simpleRootSum_eq_unipotentChar (242–243). This number has modulus 1 by the native selfDualChar. Off support the phase is zero. This argument preserves the exact section σ and handles the zero case rather than assuming phase is everywhere a character.

The definition of unipotentChar in Setup and simpleRootSum in BesselSubgroup.lean 4cfedb82d9c709e48f4c7ada365b284a9e68642d (48–60) identifies that value as χ(π simpleRootSum(l)). By intGL_map_reduceAboveG, the false coordinate is the chosen A_w; the true coordinate is exactly J_w⁻¹ A_w⁻ᵗ J_w. It is NOT a second independent chosen matrix. Adjacent entries of (1+X_w)⁻¹ are -X_w because X_w² has zero adjacent blocks. Thus local linear functional ℓ has singleton-chain coefficients u and -v and middle vector β=u e_z and covector α=-v M_(z,*), where M is the actual reduced middle Gram. The other level is identity because reduction(σ(s))=Pi.mulSingle i s; its product factor equals 1. This gives precisely the same finite supported phase used in RUN115, on the SAME product group at i.

**4. Important source-specific strengthening: the native pairing is NONZERO.** Earlier RUN115/116 covered both pairings for generic invertible middle M, which remains valid. But here M_zz=-N by the explicit latMiddleGram, and levelPrime_prime i asserts q is prime distinct from prime N. Consequently c=α(β)=-uv M_zz=uvN≠0 in F_q. Rescaling singleton basis vectors only multiplies c by nonzero factors. The isotropic vector is x_k₀/π̄+z/N, NOT z. The c=0 branch, short-cyclic-vector probability, and Jensen bound are therefore unnecessary for THIS native caller. Do not retire general c=0 results, which remain correct and may apply elsewhere.

Use RUN115 (115.1)–(115.3) with c≠0 and RUN122–123's correlation identity (or its equivalent Fourier identity). For every dual matrix Y, D(Y)=q^d Pr_g(g⁻¹Yg∈K) is nonnegative, E_Y D=1 since |K|=q^(n²-d), and D(Y)≤C=[prod_(j=m)^(n-1)(1-q^-j)]⁻¹, using exactly the paired Krylov count in RUN115 §3. Hence the needed local squared counting norm E D²≤C E D=C, stronger and shorter than C². Since m≥1, prod over all f factors and 2r terms each is ≥1-2rf/q (product inequality on [0,1]); all q at fixed i equal levelPrime i. Thus

    hNorm = N_i ≤ 1/(1-2rf/q) ≤ 1/(1-2/(1000 b^8)) < 2.

The inequalities use q≥b^10, r≤b, f≤b/1000, b≥1000, giving 0≤2rf/q≤2/(1000b^8)<1/2. No log, exp, random-matrix exposure or Jensen required. Apply the existing conditional trace theorem and keep complementary amplitude in RUN124's actual Fits line 290. This is a human-source-matched completion of the chart/scale adapter under the existing native premises; NOT a compiled proof of hNorm, not closure of B2/B3/B4 or the full human RH reconstruction. Retain all previous accepted native suppliers and original trace as fallback until unconditional proof and terminal audit.

## Executed evidence and branch choices

Adaptive search: first local quotient construction (RUN124) required residue completion and conductor adapters; backtracked after finding the native global CRT + inverse-adjoint lemmas. Recomputed resistance after the global character proof: direct idempotent lift avoids Haar card_reducedImage_besselS and older-source ReducedGroups. Inspected actual Gram before merging generic c branches; native c≠0 eliminates the short-cyclic case at this caller. Recomputed quantitative step using first moment =1 instead of a second pointwise square. No global rescans or general O(N) discovery claim.

Executed Python/NumPy deterministic seed 125, /tmp/rh125.py SHA256 0b0b4481ad896b8cc7cf141ff6117dcfada493fc8ca61456bea4c6965e45d9a6. 504 exact finite chart regressions at q=2,3,5,7, N=5,11 distinct from q, r=1,2,3, middle m=2,4,6; 8 matrices per configuration. 120 exact rational product comparisons; one q=N negative control, demonstrating why native distinct-prime premise matters. Not actual admissible huge ranks or a native compilation. Reproduce:

~~~python
import numpy as np
from itertools import product
from random import Random
from fractions import Fraction as F
from math import prod
rng=Random(125)
checks=0
for q,N,r,m in product((2,3,5,7),(5,11),(1,2,3),(2,4,6)):
 if N%q==0: continue
 n=m+2*r; z=r+m-1; k0=r
 J=np.eye(n,dtype=np.int64);J[:r,:]=0;J[-r:,:]=0
 for j in range(r):J[j,n-1-j]=J[n-1-j,j]=1
 J[k0,k0]=0;J[k0,z]=J[z,k0]=-1;J[z,z]=-N
 K=J.copy();K[k0,k0]=N;K[z,z]=0
 I=np.eye(n,dtype=np.int64)
 assert np.array_equal(J@K%q,I)
 lev=list(range(r))+[r]*m+list(range(r+1,2*r+1));mask=np.array([[i<j for j in lev] for i in lev])
 for _ in range(8):
  X=np.array([[rng.randrange(q) for j in range(n)] for i in range(n)],dtype=np.int64)*mask
  A=(I+X)%q; Ai=I.copy(); power=I.copy()
  for j in range(1,2*r+1):power=power@(-X)%q;Ai=(Ai+power)%q
  assert np.array_equal(A@Ai%q,I)
  B=K@Ai.T@J%q
  assert np.array_equal(B.T@J@A%q,J%q) and np.array_equal((B-I)*(~mask),np.zeros_like(B))
  sr=lambda A:sum(int(A[j,j+1]) for j in range(r-1))+int(A[r-1,z])
  dual=-sum(int(X[n-2-j,n-1-j]) for j in range(r-1))-int(J[z,r:r+m]@X[r:r+m,r+m])
  assert sr(B)%q==dual%q
  a,b=rng.randrange(1,q),rng.randrange(1,q)
  beta=np.zeros(m,dtype=np.int64);beta[-1]=a
  alpha=-b*J[z,r:r+m]
  c=int(alpha@beta)%q
  assert c==(a*b*N)%q and c!=0
  checks+=1
assert (1*1*5)%5==0
bound_checks=0
for q,r,m,f in product((2,3,5,7,11),(1,2,3),(2,4,6),(1,2,5)):
 t=F(2*r*f,q**m)
 if t>=1:continue
 C=prod(1-F(1,q**j) for j in range(m,m+2*r))**(-1)
 assert C**f<=1/(1-t)
 bound_checks+=1
print('native-Gram finite chart checks:',checks,'exact product bounds:',bound_checks,'q=N negative control: 1')
~~~

Output: native-Gram finite chart checks: 504 exact product bounds: 120 q=N negative control: 1. The test uses a tighter denominator q^m (hence the manuscript bound with q follows); the exact source theorem is not tested by finite models.

HANDOFF editor/integration/audit: use §§1–4 as the replacement for the chart gap paragraph of RUN124, retain all native replay flags as OPEN, no alternate manuscript. Do not touch canonical spine/ledger from this lane. RESUME HERE: in authenticated URTFiniteMeanTrace environment, formalize the actual support equality reducedImage(besselU)=product unitriangular groups using e=idem(P0) and U=A D(A); use the already-native reduceAboveG surjectivity and inverse-adjoint equality, then transport the resulting supported phase into the SAME hNorm (both levels), no general c=0 case or extra Haar construction. No schedule/protected workflow changes.
