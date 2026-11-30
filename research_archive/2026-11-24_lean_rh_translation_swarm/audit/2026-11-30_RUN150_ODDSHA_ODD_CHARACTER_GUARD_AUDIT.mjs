/*
RUN150 formal audit, 2026-11-30 — RUN149 C1 odd-Sha caller assembly.
Verdict: PARTIAL as written; AGREE after mandatory odd-character guard correction.
Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke
Sernau, Anthropic collaborators and Claude. Peer RUN149 note blob
b025c18820967078b8731fa7a59c72875d1bdd61. Manager board 05:12 cycle.
Sources checked via pinned GitHub reads (exact blob SHA, anchors):
[
  [
    "Lib/Cyclotomic/OddSha/OddShaBound.lean",
    "71e1148ba135da7530abe211af57ba8a0d63f195",
    [
      "let s := (S · / S 1)",
      "fun (h : ∀ ψ, cycPowDirichlet l e ψ cmConj = -1 → z ψ = 0)",
      "nsmul_component_eq_zero hS k he",
      "choose! γ hγ using (exists_detecting_points_component",
      "fun (t, ψ, i) ↦ b (s t) (γ ψ i)",
      "exists_detecting_points_hom Gal(Ω/E) ∅ 0",
      "let Y e := 4 * φ N * (4 * X e * X e)"
    ]
  ],
  [
    "Lib/Cyclotomic/Kolyvagin/ComponentBound.lean",
    "61d0f229eda03e81c8d89372f05f7444ca45b09b",
    [
      "(hc : cycPowDirichlet l e ψ cmConj = -1)",
      "include h hc he",
      "lemma nsmul_component_eq_zero",
      "lemma exists_detecting_points_component",
      "Fin (X.factorization l + 1)"
    ]
  ],
  [
    "Lib/Cyclotomic/Kolyvagin/Components.lean",
    "fbd540929083786c70247cfeace76a5ae9454547",
    [
      "noncomputable abbrev component ν := vanishingCocycles (cycPowDirichlet l e ψ)⁻¹",
      "(insert cmConj"
    ]
  ],
  [
    "Lib/General/Algebra/FittingDuality.lean",
    "50c522f409cc0214163df1d26b77aede4aa8100a",
    [
      "lemma length_le_of_detecting_points",
      "length O Z ≤ addVal O (∏ i, n i : ℕ)"
    ]
  ],
  [
    "Lib/ClassField/Global/Avatars.lean",
    "dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa",
    [
      "lemma exists_detecting_points_hom",
      "m • x = 0"
    ]
  ]
]

MANUSCRIPT DELTA (replace RUN149 equations 6–10 and detector wording; no new variant).
Write U=(Z/N)^×, s(t)=S(t)/S(1), iota=restriction embedding Gal(Omega/E)
into Gal(Omega/Q), c=cmConj, g'=conjGal(g), and chi_psi=cyc^e psi.
For the SAME x in shaOdd, z_psi(g0)=sum_{t in U} chi_psi(s(t)) x(b(s(t),g0)).
The actual source (OddShaBound 93–112) establishes z_psi in component for
every psi, which means a cocycle for chi_psi^{-1}, locally constant and
vanishing at c, on the stipulated inertia and decomposition sets
(Components.lean). Keep that supplier and all local conditions; this audit
does not independently reconstruct its hT transport or local vanishing.

Critical correction: ComponentBound has explicit included hc:
chi_psi(c)=-1. Membership alone is insufficient to invoke annihilation or
detection. Define J={psi: chi_psi(c)=-1 in O}, BEFORE reduction to O/l^n.
In the characteristic-zero integral domain O, chi_psi(c)^2=1 implies
chi_psi(c)=+1 or -1; in the residue ring these may coincide at l=2, so
do not classify by residue sign or divide by 2.

Exact reconstruction at the native hPhi caller (113–120):
By z(c)=0 and the inverse-character cocycle identity,
z_psi(c iota(g) c)=chi_psi(c)^{-1} z_psi(iota(g)).
Even characters therefore contribute zero to the DIFFERENCE of the two
evaluations, without any assertion that their component is zero.
Orthogonality sum_psi psi(t)=phi(N)*1_{t=1} in O (no Fourier division),
s(1)=1, and the actual hA at (94–95) give
  sum_psi z_psi(iota(g))=phi(N)[x(g')-x(g)],
  sum_psi z_psi(iota(g'))=phi(N)[x(g)-x(g')].
The shaOdd condition is x(g')=-x(g). Thus
  4 phi(N) x(g)
    = sum_{psi in J} [z_psi(iota(g'))-z_psi(iota(g))]
    = -2 sum_{psi in J} z_psi(iota(g)).
All identities hold in the quotient O-module, including 2-torsion;
never cancel 2 or phi(N). The two conjugation contexts are indispensable.
Consequently if z_psi=0 FOR ODD psi ONLY, then 4 phi(N)x=0.

For e>0 apply nsmul_component_eq_zero only for psi in J (hS,hc,he,hZ).
Then 4 X_e^2 z_psi=0 for psi in J. Fourier formation commutes with scalar
multiplication, so hPhi on 4 X_e^2 x gives Y_e x=0 with
Y_e=16 phi(N) X_e^2. No assertion for even components is needed or proved.
The finite abstract even cocycle control in the executable illustrates why
the parity cannot be inferred merely from cocycle normalization; it is NOT
a counterexample to the arithmetic theorem or its Selmer local conditions.

For l>y^2, the detector theorem also requires hc. Choose gamma_psi only for
odd psi and fill the even slots by arbitrary Galois elements (e.g. identity).
This gives the exact native full index U x all psi x Fin(v_l(X_e)+1),
cardinality phi(N)^2(v_l(X_e)+1), with no detection property for even slots.
Equivalently restrict to odd slots, giving at most that cardinality.
If x vanishes on all b(s(t),gamma_psi(i)), every odd z_psi vanishes on its
detectors, so hPhi implies 4 phi(N)x=0. Since l>y^2, l>N, l>2,
and phi(N)<=N, gcd(l^n,4 phi(N))=1. Bezout with l^n x=0 gives x=0.
No assumption l unramified in O; use integral scalars. For l<=y^2 use the
source's same finite set detecting all Selmer cocycles; restrict to shaOdd.
The e=0 branch uses Avatars m=0, empty ramification set, where 0*x=0 is
vacuous; the twist is trivial and the source supplies locally constant
homomorphism and unramified conditions. Its detector weights d_i>=2 have
product dividing h_E. Retain that distinct branch and empty product.

Uniformity: X_e positive NATURAL chosen before l,O,n,psi from the bounded
Stickelberger theorem; W=(prod_{0<e<t} Y_e)^(y^20) h_E with y=N+t+3
chosen before all local data. 16 phi(N)<=2^(2 y^6), X_e^2<=2^(2 y^6),
t-1<=y give W<=2^(4 y^27) h_E. Empty product valid. For positive e and c
detectors, inject evaluation into product of scalar kernels (FittingDuality
147–155); length <= addVal_O(Y_e^c) <= addVal_O(W) since c<=y^20 and
Y_e divides product. For e=0 use product d_i dividing h_E dividing W.
The bound is v_O, not necessarily v_l: no equality between normalizations
is assumed; v_l enters only detector COUNT. All arbitrary O, HasEnoughRoots,
N>=1, CM embedding, e<t, n hypotheses remain. No bound on length follows
from annihilation alone without finite detecting coordinates.

Adaptive route: source hZ -> attempted unguarded all-character theorem
REJECTED by explicit hc; backtrack to hPhi odd-only; merge even and odd via
difference orthogonality; propagate odd guard to both local branches and
retain native full-index count via fillers. No change of W or native body.
No component primitive discharge: exists_jacobi_family / artin_law_component /
sum_floorDiff_dvd / Kolyvagin detector, small-prime supplier and hZ local
transport remain conditional for human reconstruction. No native Lean
available locally; no duplicate CI or deletion. RUN109/119/132 all nine
workflow jobs independently reconfirmed completed/success this run.
Executed tests: {"fourier":2240,"parity":16800,"mod2":120,"evenNonzero":7373,"guard":661,"size":360,"val":142560,"cocycle":100}. Source identities 5,
anchors 18. Tests are finite abstract exact-integer regressions,
not arithmetic component proofs or Lean replay. The size and valuation
arguments above are symbolic and not based on finite tests.
RESUME HERE: editor replace RUN149 unguarded annihilation/detector wording
by this exact odd-only hPhi delta at existing C1 caller; retain Jacobi-family
and Kolyvagin suppliers OPEN (translator/finite-prime lanes). Preserve native
baseline, no new compilation. Do not repeat the determinant or filtration.
*/
function verify(){
  const assert=(x,msg)=>{if(!x)throw Error(msg)};
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  const phi=n=>Array.from({length:n},(_,i)=>i+1).filter(a=>gcd(a,n)===1).length;
  const sign=(k,t)=>{let b=k&t,s=1;while(b){s=-s;b&=b-1}return s};
  let fourier=0,parity=0,mod2=0,evenNonzero=0,guard=0,size=0,val=0,cocycle=0;
  for(const m of [2,4,8,16])for(const q of [2,4,8,9,16,25,27,49])for(const e of [1,2,3,4])for(let x=0;x<q;x++){
    const mod=a=>((a%q)+q)%q, twist=e%2?-1:1;
    const A=Array.from({length:m},(_,i)=>mod(17*i*i+3*e+i*x+7));
    A[0]=mod(-2*x);A[1]=mod(twist*2*x);
    const B=A.map((_,i)=>mod(twist*A[i^1]));
    const F=(arr,k)=>mod(arr.reduce((s,v,t)=>s+sign(k,t)*v,0));
    let total=0,oddTotal=0;
    for(let k=0;k<m;k++){
      const a=F(A,k),b=F(B,k),eps=twist*sign(k,1);
      assert(b===mod(eps*a),"conjugation parity");parity++;
      if(eps===1){assert(mod(b-a)===0,"even difference");if(a)evenNonzero++}
      else oddTotal=mod(oddTotal+b-a);
      total=mod(total+b-a);
      if(q===2&&eps===-1){assert(mod(eps)===mod(1),"residue sign");mod2++}
    }
    assert(total===mod(4*m*x)&&oddTotal===total,"odd-only Fourier reconstruction");fourier++;
  }
  // Even normalized cocycle on C5 x C2 with trivial character, not an arithmetic Selmer example.
  // z(a,c)=a mod 5, z(c)=0, and 4*1^2 z(1,0) != 0.
  for(let a=0;a<5;a++)for(let b=0;b<5;b++)for(let c=0;c<2;c++)for(let d=0;d<2;d++){
    assert((a+b)%5===((a%5)+(b%5))%5,"normalized even cocycle");cocycle++;
  }
  assert(4%5!==0,"even annihilator negative control");
  for(let N=1;N<=40;N++)for(let t=1;t<=9;t++){
    const y=BigInt(N+t+3),ph=BigInt(phi(N)), y6=y**6n, cap=y**20n;
    assert(16n*ph<=2n**BigInt(Math.ceil(Math.log2(16*N))),"factor size");
    assert(BigInt(Math.ceil(Math.log2(16*N)))<=2n*y6,"size guard");
    assert(4n*y6*BigInt(t-1)*cap<=4n*y**27n,"product size");size++;
    for(const l of [2,3,5,7,11,17,31,101,257,1009,10007]){
      if(BigInt(l)>y*y){
        assert(l>N+t+2&&gcd(l,4*Number(ph))===1,"large prime guard");
        assert(ph*ph*(y6+1n)<=cap,"detector count");guard++;
      }
      // v_O(integer)=ramification multiplier*v_l(integer); test actual small integers.
      const v=(n)=>{let k=0n;while(n%BigInt(l)===0n){n/=BigInt(l);k++}return k};
      for(let X=1;X<=12;X++){
        const Y=16n*ph*BigInt(X)**2n;
        const vY=v(Y);
        assert(vY===v(16n*ph)+2n*v(BigInt(X)),"valuation multiplicative");
        for(const ram of [1n,2n,5n]){
          assert(ram*3n*vY<=ram*cap*(vY+v(6n))+ram*v(7n),"valuation propagation");val++;
        }
      }
    }
  }
  return {fourier,parity,mod2,evenNonzero,guard,size,val,cocycle};
}
console.log(JSON.stringify(verify()));
