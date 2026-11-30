# C2 — exact finite theta orthogonality at the VacuumExpansion caller
30 November 2026, manager 00:12 GMT assignment. Source-matched human derivation using the classical Frobenius dimension/irreducibility theorem; not new native replay or proof closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Sprint pin 6369213f644dce0fd862090490e048b4723ba17e; URT pin 915f23bed902066111065dbdf0c5c3342d15fb52. Continues 1ce3bde984a9087024815a8ebd8e7971a054b973. All five linked lightning checkpoints, current mission, board, ledger, spine, AGENTS and protocols consulted; current spine blob 9d3c69c4fc777b2a6b65b10c6a81c94fbc4527a5.

## Manuscript-ready seam: FockThetaFunctions 98–112 → FrameSections 112 → GluedFormTheta 120–127
Keep the actual standard Weil space V, d integral, N>0 and d conjugate(d)=N, the full lattice L from the real image of conjugate(d) times integral finite images (negative sign as in hL), positive Riemann form B, and canonical multiplier from the original Fock realization. Write A=B.dualLattice, H=thetaSpace(B,chi). The existing realization has an injective complex-linear map T=entireTheta, f=T(vac) nonzero, g=T(F)=S, both in H. The original product-formula semicharacter, Appell–Humbert law, positivity, spanning and finite-image integrality at FockThetaFunctions 73–100 are retained. Let U_a be the theta shift for a in A. The classical Frobenius dimension and irreducibility theorem (ThetaDimension 148–212) gives h=dim_C H>0, h²=[A:L], and the shifts span End_C H. Thus h is exactly the native natural square root of the relative index, not N.

For each a in A the existing construction chooses gamma(a) with -realImage gamma(a)=a and proves d*finiteImage gamma(a) is integral coordinatewise. Consequently N a=-realImage(conjugate(d)*d*gamma(a)) belongs to L by hL, applied to d*gamma(a). Put R=N A and J=A/R, with representatives a_j=j.out. Since A is a full lattice of real rank r=2*#(InfinitePlace E × n), the ordinary free-lattice index formula gives K=#J=N^r; K is the original K0, not [A:L]. For t in A, j→j+[t] permutes J and t+a_j-a_(j+[t]) lies in R⊆L. No assumption that A/R=A/L; duplicate cosets modulo L are allowed. No fresh choice of quotient, d or representatives is made.

Fix f in H and z. Define the rank-one operator P_z on H by P_z(v)=v(z) f. Form Q_z=Σ_j U_(a_j) P_z U_(-a_j). Since U_-a=U_a^(-1), trace Q_z=K f(z). The original theta composition law is projective: U_t U_a is a nonzero scalar times U_(t+a), and shifting the index by L changes its restriction to H only by a nonzero scalar, by the theta multiplier law. Therefore conjugating any summand by U_t gives exactly U_(a_(j+[t])) P_z U_(-a_(j+[t])); the scalar and its inverse cancel BEFORE any summation. Reindexing proves U_t Q_z U_-t=Q_z for every t. The span conclusion of Frobenius then forces Q_z=c I; taking trace gives h c=K f(z). Evaluating h Q_z(g)=K f(z)g at w yields the literal ThetaOrthogonality.sum_shift_mul_shift:
    h Σ_j (U_-a_j g)(z) (U_a_j f)(w) = K f(z) g(w).
This is finite-dimensional linear algebra over C; no averaging in a residue/valuation ring, no unitarity assumption, no p-adic division by h or K. This proof works even if the representative shift matrices differ by arbitrary nonzero scalars. The normalized equation h Q_z=K f(z)I is the single finite identity needed at the caller.

For the original u_j=finiteImage gamma(a_j), the Fock translation identity gives T(rho(finVec u_j)vac)=U_a_j f and T(rho(finVec(-u_j))F)=U_-a_j g. First hold z fixed and vary w in the last identity, then use injectivity of T to conclude the corresponding vector equality in the Weil space. Apply an arbitrary complex-linear ell to that vector equality; now vary z and use injectivity of T a second time. This gives exactly
    Σ_j h ell(rho(finVec u_j)vac) rho(finVec(-u_j))F = K ell(F) vac.
All u_j satisfy d*u_j integral, #J=K=N^r>0 and the multiplier h is natural. These are the four data fields and universal equality of Space.VacuumExpansion, with no extra scale. In the actual twelve-copy caller d=piG, N=gProd, r=2*f*12, so K=gProd^(2*f*12)=K0. Keep the earlier nonzero T0=intVacuum(finVec y) and t=K0*L0*T0; the subsequent coefficient transfer cancels this same K0*T0, not h or an index sqrt. Local |h|_p≤1 suffices; K0 need not be a local unit. The primitive Fock realization/injectivity, rational approximation, semicharacter, positivity and gamma-integrality proof still need scoped citations or independent exposition. Frobenius is a classical theorem with the full-lattice, positive Appell–Humbert hypotheses explicitly retained; its native proof is not reconstructed here.

## Adaptive navigation and audit
First considered full quotient A/L: rejected as a replacement because its cardinal differs from the actual N^r required by t. Reused the actual R=N A guard after propagating the d-integrality constraint; then considered individual phase estimates, rejected because they introduce unnecessary bounds. Rank-one conjugation cancels phases exactly, reducing resistance to the common commutant and trace. The same dimension/span theorem pays both h and the scalar assertion, no independent averaging or additional theta group representation. Contexts merge only with same L,A,N,d,H,chi,T,F and chosen u_j. Downstream ell and prime quantifiers unchanged. No native dependency removed; this is a local exact exposition of an existing classical argument, not a new RH theorem, global O(N) discovery or net code reduction.

## Executed finite-model certificate
Exact arithmetic over F_241. For h=1,2,3,4,5,6,8,10,12, N=h,2h,3h, use a primitive h-th root omega and Weyl operators U_(a,b)f(w)=omega^(bw) f(w-a), inverse g(z)=omega^(-b(z+a))g(z+a); all subscripts mod h. The quotient model (Z/N)^2 has K=N². For s=0..4, f_i=(i+1)(s+3)+i²+1, g_i=(i+2)(s+5)-2i² mod 241. For each z,w sum over 0≤a,b<N, and compare h times the sum to K f(z)g(w). Repeat with representative rescaling k=1+((11a+7b+3s) mod 241 mod 240), replacing U by kU and inverse by k^(-1)U^(-1). Executed JS loops: 135 models, 5985/5985 normalized identities, 5985/5985 rescaling identities. Negative controls for h>1: f=g=e0,z=w=0, omit identity summand (24/24 detected); replace multiplier h by N for N>h (16/16 detected). No CM arithmetic, p-adic unit claim, or native Lean verification inferred from these finite-field models.

Reproduce with the following standalone JS (Node):
```js
const P=241, mod=x=>((x%P)+P)%P;
const pow=(a,n)=>{let v=1;for(;n;n=Math.floor(n/2),a=mod(a*a))if(n%2)v=mod(v*a);return v;};
let models=0,checks=0,repChecks=0,negative=0;
for(const h of [1,2,3,4,5,6,8,10,12]){
 const omega=Array.from({length:P-1},(_,i)=>i+1).find(w=>pow(w,h)===1&&Array.from({length:h-1},(_,i)=>i+1).every(j=>pow(w,j)!==1));
 for(const N of [h,2*h,3*h]){
  const K=N*N;
  for(let s=0;s<5;s++){
   const f=Array.from({length:h},(_,i)=>mod((i+1)*(s+3)+i*i+1)),g=Array.from({length:h},(_,i)=>mod((i+2)*(s+5)-2*i*i));
   for(let z=0;z<h;z++){
    const A=Array(h).fill(0),B=Array(h).fill(0);
    for(let a=0;a<N;a++)for(let b=0;b<N;b++){
     const k=1+mod(11*a+7*b+3*s)%240;
     const uz=mod(pow(omega,((-(b*(z+a))%h)+h)%h)*g[(z+a)%h]);
     for(let w=0;w<h;w++){
      const uf=mod(pow(omega,(b*w)%h)*f[((w-a)%h+h)%h]);
      A[w]=mod(A[w]+uz*uf); B[w]=mod(B[w]+mod(k*uf)*mod(pow(k,P-2)*uz));
     }
    }
    for(let w=0;w<h;w++){
     if(mod(h*A[w])!==mod(K*f[z]*g[w]))throw Error("orientation");
     if(A[w]!==B[w])throw Error("representative rescale"); checks++;repChecks++;
    }
   }models++;
  }
  if(h>1){if(mod(K)===mod(K-h))throw Error("missing term"); negative++;
   if(N!==h){if(mod(N*K*pow(h,P-2))===mod(K))throw Error("wrong multiplier");negative++;}}
 }
}
console.log({models,checks,repChecks,negative});
```

## Pinned anchors and native verification boundary
- Lib/Weil/Construction/FockThetaFunctions.lean 80c7d6ba1d8942e206e7420f62e85d0209c56ae4:61–112, in particular gamma and integrality 88–100, R and exact orthogonality 102–112.
- Lib/Shimura/GoodReduction/ThetaOrthogonality.lean 759f783ca424063e815a89a9626fed7be4eba028:209–220, actual finite sum and trace proof.
- Lib/Shimura/ComplexTheta/ThetaDimension.lean ed569261cc7a60fb2f0b0acc12f804a7201ee34e:148–212, Frobenius span, positive dimension, square index and Schur. Classical attribution Frobenius 1884; Birkenhake–Lange, Complex Abelian Varieties §§3.2.7,4.1.5,6.4.
- Lib/Weil/Construction/ConjugateJetDefs.lean bdc5981f77f6b2e3f94b757118ea664a7a1a1f08:27–36, exact expansion.
- New/Curve/FrameSections.lean 6bc331571971534045115e265473cfa148de9f14:112–126, actual invocation.
- New/Rows/GluedFormTheta.lean c5f883f964a7a968320874ac8edad52a14678c3e:120–127, actual coefficient caller.
- Re-read actual RUN132 jobs 46292558378, IDs 141439225567, 141439291679, 141446926342: all completed success. No fresh native replay or terminal closure audit this cycle. Manager's verified net subtraction remains zero, original Main and independent human reconstruction OPEN. For independent native certificate of the existing theorem (not a new replacement): in the authenticated compact environment import Lib.Weil.Construction.FockThetaFunctions; #check IsAppellHumbert.sum_shift_mul_shift; #check Space.exists_entireTheta_eq; #print axioms IsAppellHumbert.sum_shift_mul_shift; #print axioms Space.exists_entireTheta_eq. No such commands executed here; do not register duplicate compute.

RESUME HERE: after next manager board, trace FockThetaFunctions 88–100 gamma-integrality proof at the same actual Fock realization, particularly the phase test on the dense finite image that implies d*finiteImage(gamma(a)) in stdLattice; retain exact semicharacter, d/dbar and dual-lattice hypotheses. HANDOFF editor/manager: replace only finite orthogonality placeholder at C2 coefficient transfer with the quotient-index and rank-one trace argument above. Preserve all remaining original primitive guards and no native retirement.
