# First-order CM torsion class and exact native tight-frame contraction
28 November 2026. Human derivation using the pinned compact tree 72fead102f663d5c7a407964a13dc0cf9d977207 and explicitly identified standard elliptic-curve good-reduction facts; no compact Lean replay, no actual numerical CM torsion values evaluated, no RH closure. Follows 8210bf998bb14edb9964d32e16651dcf34d4bb95. Credit native Alpöge–Sernau collaborators for CM and tight-frame machinery; no historical-priority claim.

## 1. Define the polar class without a chart ambiguity
Fix p>=5 with p not dividing dK and the evaluating embedding iota, as at the large chosen split primes. O is the valuation ring of C_p. Let U_u be the native degree-one twisted translation, C the CM curve, t its chosen point of order 2. For a torsion point u, use either of the two sections f=theta,sigma for which iota(U_u f)(0) is a unit. The preceding centered-jet note proves the existence of one such chart from the native torsion-value max property; alternatively use the identity-isogeny case of IntegralParameter.lean norm_translate_le_naiveHeight_pow twice with opposite shifts. Define
    ell(u) = [ iota((U_u f)'(0)/(U_u f)(0)) ] in C_p/O.
If both charts are units, their difference is the log derivative of sigma/theta at u. By the previous note the ratio R and its derivative are integral (R'^2=1+R^4+(a1²/4)R²); R is a unit in the overlap, so the difference is integral. Thus ell is well-defined. The twisted translation law (Appell-Humbert) makes the derivative ratio unchanged by a change of lattice representative, since a translation by a period acts as a nonzero constant on each section. At u=0 use theta even, ell(0)=0. The identities theta=U_t sigma/c and 2t in the lattice swap the charts under translation by t, up to constants of finite order or a unit normalization. They imply ell(u+t)=ell(u) for all u. This also follows by using compatible charts under the shift and the exact translation-composition law. Consequently ell(t)=0.

Sources reopened in compact tree: CurveTheta.lean cd276f383c2768ee6039051e407ecac800a7f0d7 (theta, theta_neg, phiThetaCube_spec), IntegralParameter.lean 9dc955b1e8a0650c27c8eda49f6e4adaf94680bd (norm_disc_eq_one, norm_a1_le_one, naiveHeight_spec and norm_translate_le_naiveHeight_pow), CanonicalMultiplier.lean (normalizedShift_normalizedShift), and SigmaFunction.lean 08de17d5fa2f0e4c4cbc61c22d99a85ec367294e (sigma_add_mul_sigma_sub).

## 2. Additivity via the sigma addition law
Use the usual elliptic group coordinates at u, X=wp(u)-wp(t), Y=(wp'(u)-a1 X)/2, rather than the shifted coordinates of the theta chart. They satisfy Y²+a1 XY=X³+X by CurveTheta.lean (replace z by u-t). A unit sigma chart is equivalent to affine reduction: off the origin theta²=X sigma², so at torsion u the max of twisted theta and sigma values is 1; sigma is a unit iff X is integral, then Y is integral by its monic equation. If sigma is nonunit, X has negative valuation or u is the origin, so reduction is infinity. Likewise a unit theta chart is equivalent to reduction not equal to the half-period t, by shifting by t. For this paragraph and the generic-point arguments below, use the standard facts: the cubic with unit discriminant gives a smooth elliptic model over O, reduction on points is a group homomorphism, and prime-to-p torsion reduces injectively. The cubic and unit discriminant are explicit native theorems (CurveTheta.lean and IntegralParameter.lean); the reduction-map group and prime-to-p injection facts are ordinary elliptic-curve good-reduction inputs, not yet matched to compact Lean callers in this note. They must be formalized or sourced before claiming Lean closure.

For torsion u,v with affine reductions and distinct reduced X coordinates, u+v and u-v have affine reductions as well. Differentiate the exact native identity
    sigma(u+v)sigma(u-v)=(wp(v)-wp(u))*sigma(u)^2*sigma(v)^2
using partial_u+partial_v, and divide by twice the identity. The log derivatives satisfy
    zeta_sigma(u+v)-zeta_sigma(u)-zeta_sigma(v)
        = (wp'(v)-wp'(u))/(2*(wp(v)-wp(u))).
The linear exponential corrections in U_u, U_v and U_(u+v) cancel since conjugation is additive. Both wp' differences are expressed in integral X,Y,a1 and the denominator is a unit (p odd). Thus ell(u+v)=ell(u)+ell(v) for such generic pairs.

For arbitrary torsion a, choose a'=a or a+t whose reduction is affine (t reduces to nonzero 2-torsion). The generic identity for (a',w), together with ell(a+t)=ell(a), proves ell(a+w)=ell(a)+ell(w) for every w outside a finite set of exceptional REDUCTIONS (infinity and the two points with X equal to X(a')). For any u,v, choose a prime-to-p torsion w avoiding the finitely many exceptions for pairs (v,w),(u,v+w),(u+v,w), using group compatibility of reduction and arbitrarily large prime-to-p torsion. Compare ell(u+v+w) in the two ways and cancel ell(w). This proves full additivity, including reductions at infinity and coincident points. No unproved polynomiality of the theta coefficients is assumed.

## 3. CM anti-linearity of the class
For nonzero alpha in O_K with iota(alpha) a unit, let N=alpha*bar(alpha), positive integer. The complex section f(z)=theta(alpha*z) has degree N by comp_mul_mem_sections; the identity-shift case of the native isogeny local-height inequality gives |iota f(z)|<=H(z)^N. Inspect the actual proof of IsogenyIntegrality.lean exists_eq_theta_pow_mul_of_norm_le (blob 1b7411b4a950de12649c1f2cd171de834f8363fa): before its final Taylor statement it constructs GLOBAL polynomials R0,R1 with integral iota coefficients (the k,q bounds and H_i bounds in the proof) such that off the theta divisor
    f(z)=theta(z)^N [R0(x(z))+yW(z)R1(x(z))].
This stronger global statement is present in its proof, not exported as this exact theorem; extract it with the same interpolation proof for formal verification. At torsion u for which U_u theta(0) and U_(alpha*u) theta(0) are both units, x(u),yW(u) and their first derivatives are integral by the native polynomial ODE. The bracket is a unit at u: its value is the ratio of the two integral twisted section values of unit norm, because the twist factor for f of degree N equals the factor for theta at alpha*u pulled back by alpha. Its logarithmic derivative is therefore integral. Differentiate f/theta^N to obtain
    iota(alpha)*ell(alpha*u) = N*ell(u).
The twist-linear terms agree because alpha*bar(alpha)=N. Division by the unit iota(alpha) yields ell(alpha*u)=iota(bar(alpha))*ell(u).

For arbitrary u, pick auxiliary prime-to-p torsion w so w,w+u,alpha*w,alpha*(w+u) are all in theta-unit charts. Existence follows from reduction compatibility, and taking w in ell^k-torsion for a fixed auxiliary prime ell not dividing p*N: alpha acts bijectively on that torsion, which reduces injectively. Exclude at most four individual reductions. Apply the generic relation at w and w+u and use additivity. For a nonunit alpha use alpha+1, whose iota image is a unit, and subtract the relation for 1 using additivity. Zero alpha trivial. Thus on torsion
    ell(alpha*u) = iota(bar(alpha))*ell(u).
All these are statements in C_p/O, where multiplication by integral scalars is well-defined. Do not divide by nonunits there. This is a human argument using the standard good-reduction facts specified above, not a Lean-verified declaration.

## 4. A single local scalar determines every first-order polar class
The actual cmCurve has lattice Omega0*O_K (FrameSections.lean latticeModule_cmCurve, blob 6bc331571971534045115e265473cfa148de9f14). Thus every torsion shift is Omega0*x modulo lattice for x in K. By additivity, p^h ell(Omega0/p^h)=0 in C_p/O. Choose any representative lambda_h, and c_h=p^h lambda_h in O. Compatibility p ell(Omega0/p^(h+1))=ell(Omega0/p^h) gives c_(h+1)-c_h in p^h O. Completeness yields a unique c_p in O with c_p=c_h modulo p^h O for all h. Any torsion coordinate x=a/(q p^h) with a in O_K and positive q coprime to p then satisfies
    ell(Omega0*x) = [c_p * iota(bar(x))].
Use anti-linearity for a, and divide by the p-adic unit q using q*ell(Omega0/(q p^h))=ell(Omega0/p^h). No assumption that c_p is a unit or zero. It is independent of torsion order, frame and congruence depth, but depends on curve and evaluating embedding. The formula is a congruence class, not an equality of uncentered complex derivatives.

## 5. Exact contraction at the ACTUAL compact vacuum frame
ConjugatesOfJets.lean norm_jetSeries_le (8b841d76bb938d8a18fd4341aa832a20b13dd9e0) uses M=p*(dK*N1)^6+1, a unit, and a repeated tight frame of length M² (TightFrameExists.lean 4f2e76afa45ba54fe9040704b505b2da1865f2b4; FrameSections.lean exists_finitePart_of_isTightFrame with delta=M, N=M², a=Omega0). For each rational approximation gamma_k of the finite translation in that actual proof, the torsion coordinate and the linear form coefficients, before iota, are
    u_(i,k)/Omega0 = -(1/M) sum_tau Phi_tau(gamma_k)*conj(Phi_tau(w_i)),
    l_(i,k),tau = (periodFactor/M) conj(Phi_tau(w_i)),
where sum over repeated i includes multiplicities. The first coordinate is in K by the Hermitian trace. The second is integral under iota by norm_periodFactor_mul_conj_le_one and p coprime M. For the multivariate polar vector of the previous centered-jet note, sum ell(u_(i,k))*iota(l_(i,k),tau). Substitute §4 and apply the actual IsTightFrame identity sum_i Phi_sigma(w_i) conj(Phi_tau(w_i))=M² delta_(sigma,tau). EXACTLY, in C_p/O,
    [Lambda_(tau,k)] = [-c_p * iota(periodFactor * conj(Phi_tau(gamma_k)))].
This contraction is algebraic, no URT fitting, and independent of the number of frame vectors. It holds for each rational approximation and each summand of the vacuum expansion, not just arbitrary abstract thetaProducts. For this argument use the actual concrete frame witnesses, not the abstract thetaProducts set (which loses the correlated torsion-coordinate information). The choices of charts of each translate change only integral first-order coefficients, which can be absorbed into V of the centered-jet note.

This is the important distinction: the frame does not automatically annihilate the phase. Opposite frame vectors change both the torsion argument and the linear form sign, so their contributions add. The actual phase is now reduced to one local constant times the *original translation coordinate*, rather than thousands of separately unknown torsion derivatives.

At chosen primes splitting completely in E, periodFactor is a unit by norm_iota_periodFactor_eq_one (p not dividing N1; retain the native prime guards). If c_p=0, all these phases are integral and the weight-dependent depth penalty is eliminated at that embedding, subject to the supplier replay and other coefficient costs. If c_p nonzero with finite v_p(c_p), then deep enough nonintegral translations can retain a phase loss (not a claim that any particular native coupled sum has such a loss). Need determine c_p or use the exact linear phase in the Fourier-coupled sum. Do not infer c_p=0 from tight frame symmetry. No proof of actual full-chain denominator cancellation.

## 6. Executed exact modular contraction test
Python run in this turn: 54 parameter sets p=11,23,43; h=1,3,7; dimensions 2,3,5; M=2,3. Construct each tight frame by concatenating M² random rational orthogonal Householder blocks over Z/p^h (denominator a unit), and verify W W^T=M² I. For random c,b,gamma, check that the full modular phase numerator -c*b/M² W W^T gamma equals -c*b gamma. All 180 coordinate checks passed. This validates the contraction arithmetic, NOT the good-reduction and CM first-derivative identities by numerical evaluation. No performance claim. Test code:
```python
import random,itertools
rng=random.Random(20261128)
def matmul(A,B,q):
 return [[sum(x*y for x,y in zip(row,col))%q for col in zip(*B)] for row in A]
def tr(A):return [list(x) for x in zip(*A)]
def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
tests=checks=0
for p,h,n,M in itertools.product([11,23,43],[1,3,7],[2,3,5],[2,3]):
 q=p**h;cols=[]
 for _ in range(M*M):
  while True:
   v=[rng.randrange(q) for _ in range(n)];ss=sum(x*x for x in v)%q
   if ss%p:break
  inv=pow(ss,-1,q)
  A=[[(int(i==j)-2*v[i]*v[j]*inv)%q for j in range(n)] for i in range(n)]
  assert matmul(A,tr(A),q)==eye(n);cols.extend(tr(A))
 W=tr(cols)
 assert matmul(W,tr(W),q)==[[(M*M*int(i==j))%q for j in range(n)] for i in range(n)]
 c=rng.randrange(q);b=rng.randrange(q);gamma=[rng.randrange(q) for _ in range(n)]
 Minv=pow(M,-1,q)
 lam=[(-c*Minv*sum(x*y for x,y in zip(w,gamma)))%q for w in cols]
 actual=[sum(b*Minv*wi*li for wi,li in zip(row,lam))%q for row in W]
 assert actual==[(-c*b*x)%q for x in gamma]
 checks+=n;tests+=1
print(tests,checks)
```

## 7. Next meaningful target
Evaluate or bound the SINGLE scalar c_p for the actual CM curve at each chosen orientation, or derive exact cancellation of the linear translation-dependent phase under the native graph/Fourier data. The centered higher-derivative factor is integral but its dependence on translation still matters in that coupled sum; no generic finite Fourier cancellation can be assumed. Retain native source pin; formalize the chart/elliptic good-reduction and extracted global polynomial lemmas before modifying callers. The separate full-chain mixed comparison with product Hecke factors, and proof endgame, remain unresolved.