# RUN116 — split-character bridge and direct finite trace replacement
28 November 2026. HUMAN derivation at the actual Moments caller; exact finite matrix regressions executed. Native replacement not compiled or audited. Credit Alpöge, Sernau, Claude and collaborators. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Preflight and scope
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, obligations ff05be6e277abc5f9b955c52e1577d8712f0a86e, manuscript 619ae01be98c32e053eef1c8bcd44ccddd0664e7 (opening B assembly), AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, SWARM, HANDOFF and EXPANSION read in relevant sections, five lightning checkpoints retrieved and relevant method sections reviewed. Baseline Actions run 46167991747 pick/run/record reread as success. Retain later joint terminal acceptance recorded in live ledger. RUN115 8df02214817ba39fe3f9f31e97311ba68792cd8f supplies bound (115.4); RUN112–113 supply finite trace and Fourier identities. No new terminal graph cut. Target only Filling.re_trace_besselS_le in New/Filling/Moments.lean blob ec2cb964ede0d5eeae41a077dc6dbfface9c0444 lines 38–100. B1–B4 and other floor consumers remain live.

## 1. Exact quotient and support
Use T as in Moments 44, the disjoint union of chosen places and their stars. Setup.lean blob 622e7ebe5c04b7ae87652e460762da7fb2e40727 lines 31–40, 72–92, 109–124: chosen places injective and star-disjoint, residue cardinality q_i (a prime), and g_dvd_iff identifies the congruence ideal. Write O_T=product of the local integer rings. Since integral adeles can be chosen with arbitrary T-components and integral components outside T, g_dvd_iff implies gO_T=product of maximal ideals at T. In particular the congruence is exactly first residue level, not a higher prime power. Equivalently test one local component at a time with all other components zero, using reduction at w and star w. The local quotient O_T/gO_T is the product of the indicated residue fields. These are ordinary local product/quotient arguments; their Lean adapters still need checking.

Let K=unitaryLevel O 1 and K_g=unitaryLevel O g for the SAME lattice Gram J. GlobalToLocal.lean blob 6b717f446ef9a78dc4ae91400a2394bba8d91610 lines 76–97, 231–243 establishes lifting local elements (including unipotents), integrality, reduction equality iff quotient difference in K_g and simple-root phase transport. Setup 303 gives reduction_surjective. Thus K/K_g identifies with GRes: surjectivity via the existing global lifts and injectivity via reduction_eq_iff. This reuses the exact native quotient rather than redoing the orthonormal-lattice/Haar construction.

TopFloor.lean IntegralPlace.phase and phase_eq (21–39), phase_mul_of_mem_unitaryLevel (52–56): phase on y in K is supported precisely on the image of U intersect K. Indeed u^-1 y in K_g implies u in K; conversely a lift with same residue suffices. Character is independent of lift by phase_eq. No support outside K is needed at this caller.

## 2. Split pair chart — exact inverse transpose
At a chosen pair w,star(w), identify the other completion with the first using star. The Gram at the two components is (J,J^t), where in the ordered blocks (1^r,m,1^r), r=shape.ϱ, m=shape.k+1, J has antidiagonal hyperbolic singleton pairs and an invertible middle block M. This is the splitGram identity in Lib/DiscreteSeries/Bruhat/FloorGroups.lean blob ec03810781f335ba1c19f6b818b015f6d4014bac lines 29–41 and unipotentBelow_eq_besselU 120–125. The standard lattice Gram is unimodular (GlobalToLocal 144–149, StandardLevel.lean ec149f4a38c54931f75c7e106ce94d1d6e65c5a4 IsLatticeLevel.integral_data); the middle matrix need NOT be diagonal or symmetric at a single component.

For the chosen matrix A the opposite component is forced by B^t J A=J:
    B=J^{-t} A^{-t} J^t.                            (116.1)
Conversely this formula gives the pair satisfying both unitary equations. If A integral invertible then B integral invertible; if A=1+X with X strictly block upper triangular then B is likewise, since inverse transpose reverses block triangularity and the hyperbolic reversal interchanges the singleton chains. Thus the integral unipotent maps onto exactly H=1+J_strict in the chosen residue component: lift all upper block entries arbitrarily into local integers, diagonal blocks identity, inverse given by finite nilpotent series, and use (116.1) at the opposite component. This is independent at each pair. The kernel is intersection with K_g; no nontrivial equations remain on chosen entries. Hence image(U intersect K)=product H_w. GlobalToLocal.exists_toPlaces_eq gives global lift if desired. Do not confuse H here with the source Bessel stabilizer besselH.

## 3. Character coefficients, including the middle pairing
GlobalToLocal 117–119 gives (forall t in O_T, psi(t a)=1) iff a in O_T. Write psi as product of its restrictions to individual coordinate summands (additive character on a finite direct product). For each coordinate, psi is trivial on integers, and the character psi_w(g^-1 x) on O_w/gO_w is nontrivial: if trivial, take a supported only there with coordinate g^-1 and use the annihilator identity, contradicting g^-1 not integral there. Both chosen and star coordinates have this property. Since q_i is prime, after identifying the two fields via star, each residue character is exp(2πi a x/q_i) with its own NONZERO coefficient; for arbitrary finite fields the analogous assertion uses trace. No equality of the two coefficients needed.

BesselSubgroup.lean blob 4cfedb82d9c709e48f4c7ada365b284a9e68642d 48–60: simpleRootSum is sum of adjacent first-chain entries ending at z. In block ordered coordinates let z be a fixed middle basis vector, e_r last first singleton and e_r* first last singleton. The chosen-component contribution is sum of first-chain adjacent entries of X, ending X_(e_r,z). By (116.1), using A^-1=1-X+X²-... and that X² has ZERO adjacent blocks, the opposite-component contribution is minus the sum of adjacent last-chain entries and minus
    M_(z,*) X_(middle,e_r*).                        (116.2)
Here M_(z,*) is the row of the chosen middle Gram, nonzero by invertibility. This is valid even for nondiagonal M; no basis simplification that changes the native z-coordinate. Accordingly the character on H has every singleton adjacent coefficient nonzero and the two terminal rank-one components nonzero. Trace pairing gives precisely RUN115's prescribed lower blocks, with beta proportional to the chosen z and alpha proportional to M_(z,*). Their pairing c may be zero or nonzero; RUN115 covers BOTH. No need to compute c, or to assume nonzero norm of z in the lattice basis (in fact the lattice chart can have a zero diagonal there).

Thus phase on K is the inflation of the product of supported adjacent characters on GRes. Restrict to Pi.mulSingle i: the other level is the identity, hence its supported character equals 1. The remaining product has exactly f chosen split pairs. This identifies RUN115's finite model at the actual source caller as a human quotient calculation; the native Lean construction of these identifications is outstanding.

## 4. Remove the measure detour at THIS caller
Let G_i=product over chosen places of level i of GL; a_i the supported character just identified; a_i^#(s)=|G_i|^-1 sum_{k in G_i} a_i(k s k^-1). For central projection x, write x_s=coeff(s). The native identity proved in Moments 75–100 identifies
    sum_s x_s sum_{c,j} amplitudeSum(besselS,c,(Pi.mulSingle i s)^-1,c,(j,j))/nu
    = D_c sum_s x_s a_i(s).
Precisely this is the source's integral-integrand equality: take y=1 in the equality at 63–64 and its proof 75–100, using the same lifts σ. The proof uses exact amplitude transport (86–87) and the empty terms case (88–100), both retained. Centrality alternatively gives equality for any conjugating k, since the coefficient is constant on conjugacy classes. Average the finite group directly:
    sum_s x_s a_i(s)=sum_s x_s a_i^#(s).
Self-adjoint idempotence gives sum_s |x_s|²=Re x_1 <= b^-8/2 (native 68–70). RUN115 gives sum_s |a_i^#(s)|²=N_total<2, now with the split-character bridge above. Therefore
    Re trace <= D_c sqrt[(b^-8/2) N_total] <= b^-4 D_c. (116.3)
This avoids constructing the integral in Moments 50–74, including floorZeroForm_le_main_term, solely for this trace bound. No division by Haar mass, no need to prove a bound on the integral outside K. Retain the native amplitude/empty terms proof and local quotient/phase construction. Other callers of floorZeroForm and the upstream native baseline are untouched. This is the intended human replacement argument; no old declaration has been deleted and no native proof-body replacement or graph absence is claimed.

## 5. Dynamic search and negative routes
First route: determine c from the native middle Gram. Obstruction: choosing a convenient diagonal middle form may change z and incorrectly lose the lattice character. Recomputed resistance after (116.2): both c branches already have RUN115 proof, so merged at the uniform bound with their original premises. Next route: compare exact Haar quotient normalizations to RUN115. Obstruction: unnecessary integration over nonintegral positions would keep the very geometric supplier targeted for removal. Recomputed after identifying the finite quotient: centrality gives a finite average, and existing Moments 75–100 provides the pointwise identity directly. Shared dependencies are the existing reduction_eq_iff, phase_eq, amplitude support and idempotent norm; no new global graph scan. Rejected: choosing same residue coefficient for w and star w; removing inverse transpose; replacing the middle Gram row with a unit coordinate; using unipotent Bessel subgroup with a nontrivial Levi; dropping second-level identity. No general O(N) proof-discovery claim.

## 6. Actual test
Executed Python/NumPy in the local sandbox, deterministic seed 116. 540 exact modular matrix cases q=2,3,5; r=1,2,3; m=1,2,4; 20 random invertible middle blocks and upper-unitriangular pairs per configuration. Checked both product transport and the unitary identity, upper-block support, exact opposite simple-root formula, additivity with independent nonzero phase coefficients, nonzero row and both middle pairing possibilities. Naive identity-middle formula disagreed in 276 cases; both c=0 and c!=0 occurred for every tested q. These are finite algebra regression tests, not a Lean run or proof of native types.

Reproduction (exact modular arithmetic, NumPy int64 safe at these dimensions):
~~~python
import random
from itertools import product
import numpy as np
rng=random.Random(116)
def inv(a,q):
 n=len(a); b=np.concatenate([a.copy(),np.eye(n,dtype=np.int64)],axis=1)%q
 for j in range(n):
  k=next((k for k in range(j,n) if b[k,j]),None)
  if k is None: raise ValueError
  b[[j,k]]=b[[k,j]]; b[j]=b[j]*pow(int(b[j,j]),-1,q)%q
  for k in range(n):
   if k!=j:b[k]=(b[k]-b[k,j]*b[j])%q
 return b[:,n:]
def rand(n,q):return np.array([[rng.randrange(q) for _ in range(n)] for _ in range(n)],dtype=np.int64)
count=0; controls=0; pairs=set()
for q,r,m in product((2,3,5),(1,2,3),(1,2,4)):
 n=2*r+m; lev=list(range(r))+[r]*m+list(range(r+1,2*r+1))
 mask=np.array([[i<j for j in lev] for i in lev]); I=np.eye(n,dtype=np.int64)
 for _ in range(20):
  while True:
   M=rand(m,q)
   try:inv(M,q);break
   except ValueError:pass
  J=np.zeros((n,n),dtype=np.int64);J[r:r+m,r:r+m]=M
  for a in range(r):J[a,n-1-a]=J[n-1-a,a]=1
  A=I+rand(n,q)*mask; C=I+rand(n,q)*mask
  def opposite(A):return inv(J,q).T@inv(A,q).T@J.T%q
  B=opposite(A); D=opposite(C)
  assert np.array_equal(B.T@J@A%q,J) and np.array_equal(opposite(A@C%q),B@D%q)
  assert np.array_equal((B-I)*(~mask),np.zeros_like(B))
  s=lambda A:sum(int(A[a,a+1]) for a in range(r))%q
  dual=(-sum(int(A[n-2-a,n-1-a]) for a in range(r-1))-int(M[0]@A[r:r+m,r+m]))%q
  assert s(B)==dual
  u,v=rng.randrange(1,q),rng.randrange(1,q)
  ell=lambda A:(u*s(A)+v*s(opposite(A)))%q
  assert ell(A@C%q)==(ell(A)+ell(C))%q
  assert ell(A)==(u*s(A)+v*dual)%q
  assert np.any(M[0]);pairs.add((q,int(M[0,0]!=0)))
  if dual!=(-sum(int(A[n-2-a,n-1-a]) for a in range(r-1))-int(A[r,r+m]))%q:controls+=1
  count+=1
print('exact cases',count,'naive middle identity mismatches',controls,'pairing cases',sorted(pairs))
assert controls>0
~~~
Output: exact cases 540 naive middle identity mismatches 276 pairing cases [(2, 0), (2, 1), (3, 0), (3, 1), (5, 0), (5, 1)].

HANDOFF integration/audit: prefer the finite-average route (116.3) at re_trace_besselS_le; it is an explicit human replacement with native adapters still to implement and check. No graph edge retired. Preserve all previous proofs, protected workflows and schedule.
RESUME HERE: implement the native pointwise trace identity as a separate theorem by extracting Moments 75–100 at y=1, with full original input types and guards; then connect it to the finite quotient norm supplier (115.4). This isolates a small first replay obligation without requiring a fresh full build or a claimed proof of the unformalized finite estimate.
