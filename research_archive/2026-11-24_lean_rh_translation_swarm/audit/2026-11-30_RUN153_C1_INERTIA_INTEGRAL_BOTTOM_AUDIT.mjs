/*
RUN153 — FORMAL AUDIT, 30 November 2026. Manager 08:13 board
aa3980d6f0a8918fe4d39b0c7a9d4083d63579af; live spine
842763faa7d9a010adacc644c85cb5e3cfa9e311; ledger
9f29b598133c1956099b0faead5f725a5fa77962. Source pin 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

AGREE scoped finite-stabilizer bridge (translator 9ce6d07b) and
ev/bottom/cocycle/ramification (finite-prime 71ae2f4e).
PARTIAL full C1 and RH. No independent payment of LocalExtension.of_finite.

MANUSCRIPT DELTA 1: DecompositionLocal 169–171 -> LocalExtension 51–56.
For x fixed by I_A, first rewrite ord_K = ord_F for F=Omega^D_A by
the common uniformizer, not x in F (x need not be decomposition fixed).
In the local group D_A the stabilizer of x is open by the pro-Galois
action. Its fixed field k' is finite over F and contains x. Apply the
original of_finite with V=Stab_D(x): ord_k'=e ord_F, and I_A subset V
implies e=1. The DVR exponent n of x in k' is integral, including n<0,
so ord_K(x)=n. This is exactly the GaussSums 74–77 defect consumer.
Retain decompGroup_spec, the uniformizer bridge, the local valuation
identity, and both of_finite clauses (19–49). In particular no claim
that Omega^I is finite. If e>1, a uniformizer in k' has base order 1/e.
An inertia-fixed element need not be decomposition-fixed; do not use
that false stronger assertion. No native supplier removed.

MANUSCRIPT DELTA 2: ComponentBound 121–154. Same k=l^n, M=Nk product S,
mu=rootPowHom Omega k, J, y, gamma, A and x with Mx=0. In additive
notation let g be inertia fixing mu_M and assume A(k)=1. Write
f=floorDiff c, g r-r=mu b, k(y(x)-f(x)r) a unit at A. By torsion-free
valuation, y-f r is a unit; inertia defect of this unit is principal.
Equivariance T makes t_x=g y(x)-y(x) k-torsion; subtract f(x)mu b.
The difference is principal and k-torsion, hence zero: reduction of
mu_k is injective when residue characteristic does not divide k.
Indeed a nontrivial root z congruent to 1 has 1+z+...+z^(k-1)=0
but this reduces to k, a unit. Thus t_x=mu(b f(x)), also at ax.
Since gamma y(x)-y(ax) is k-torsion and g fixes mu_k, and g^-1 y=y-t_x,
mu F_g(x)=gamma y-g gamma g^-1 y = -t_ax + a t_x.
This matches native a*(f(x)b)-F_g(x)=f(ax)b; no root-choice
compatibility, no division by k, and no alternative mu. k=1 is trivial.

Bottom: choose actual tau,r,pi from exists_isTameGeneratorFor, with
k r=pi and tau r-r=mu(1); ord_Q,B(pi)=1, Q gives ord(J)=f, so the
ev unit guard follows at the same B. p≡1 mod Nk guarantees p∤k and
decomposition fixes mu_Nk; not an arbitrary tau with b=1. If kappa_empty
vanishes on inertia it vanishes at this tau. With C_e(g) the original
scalar mod kO, and w(t)=t^e psi(t), multiplication t->at on units mod Nk
gives C_e(gamma) w(t)=w(at) by cycPowDirichlet_smul and multiplicativity.
Consequently C_e(gamma) kappa_empty(tau)=(a C_e(gamma)-1) sum w(t)f(t/Nk).
Since a C_e(gamma)=C_(e+1)(gamma) in O/kO, the required bottom
annihilation follows without cancelling any scalar or assuming O/kO
is a field. The extra exponent is from mu, not the summand.

Off support: keep inertiaOff N l (insert p S), including fixing mu_N,
A(l)=1 and A not above p or S. The factor k product S is a unit at A.
Use mem_cycloGalGroup_of_inertia to fix mu_M; N itself need NOT be a unit.
V gives J(x) a unit at A, so choose r=0,b=0 in ev, giving F_g=0 on
all M-torsion arguments; then Lambda vanishes. Do not enlarge the
unramified domain to arbitrary inertia over Q.

Cocycle: the operator gamma-i gamma i^-1 kills ALL torsion by abelian
cyclotomic actions. From T, g^-1 y(ax)-y(x) is k-torsion. Therefore
mu(F_gi(ax)-F_g(ax))=g (gamma-i gamma i^-1)g^-1 y(ax)
=g mu F_i(x)=mu(a F_i(x)). Apply the original H reindex and hE for
arbitrary shifts, not merely the zero-shift case, to obtain the exact
e+1 twist cocycle. Local constancy: choose one finite normal extension
containing the finitely many y(x) in Lambda; all conjugations and gamma
restrictions are determined on this field by finite quotient data.
F_gamma=0 immediately. No inference of continuity from an infinite
pointwise intersection. Retain original D/W and all six Jacobi outputs.

ADAPTIVE ROUTE: direct full inertia field rejected (not finite); same
finite stabilizer contexts merged and bridge reused at GaussSums.
For ev, first establish the single local inertia defect then propagate
it to bottom and off-support. Reuse H and hE at cocycle rather than
reprove them. Reject arbitrary tau, e-only twist, cancellation in
O/kO and dropping N's separate root-fixing guard. Remaining dependencies
are unchanged; no actual root deletion or O(N) discovery assertion.

SOURCE AUDIT: fetched exact Git blobs and checked 37 anchors:
ClassField/Places/DecompositionLocal.lean 8d8afd07cba175e74c5d7f7b1794179509fc26ac
ClassField/Places/LocalExtension.lean a70d3ea615228f1efb4e604097eaf828c8208aab
ClassField/Places/LocalFrobenius.lean f20dc1011ac7fc3237acf289acdb7d07c2e63dc3
Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b
Cyclotomic/Stickelberger/GaussSums.lean b242e0965fdabcf6a8dcc3da33511507bf8bd4bf
ClassField/GreenbergWiles/SelmerBasic.lean 5d8e27cabe1e4c5c486f7acdfc939499d0b0564e
Peer notes: math/2026-11-30_RUN152_C1_INERTIA_FIXED_ORDER_INTEGRAL.md
blob 514f0cdddea456278c5f0896db14bf47d2be42fc; specialists/finite_prime_selection/
2026-11-30_C1_KOLYVAGIN_BOTTOM_RAMIFICATION_DELTA.md
blob 1543e09fbaf7f732bf4d7e2de28468dc0fe0278f.
EXECUTED exact finite regressions in JS: {"valuation":2328,"nonintegral_without_inertia":1956,"rigidity":360,"ramified_root_counterexamples":105,"ev":42287,"wrong_sign":30728,"missing_cyclotomic":24220,"cocycle":9504,"continuity_model":0}.
These are finite models of algebraic identities and countercontrols,
not local number-field or Lean certificates. Run: node thisfile.mjs.
No local lean/lake executable found. No native compilation dispatched.
Actual Actions job receipts rechecked: RUN109 46167991747,
RUN119 46232195227, RUN132 46292558378 each 3/3 completed success.
No new axioms, no claimed source subtraction, no proof completion.

RESUME HERE: editor intake both scoped deltas at the existing C1
callers; preserve of_finite 19–49 as the first unpaid local supplier
(assigned translator); retain separate reciprocity_mod_ell work.
Do not reopen hE or dispatch duplicate CI.
*/
function regress(){
 const mod=(x,k)=>((x%k)+k)%k, gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 const eq=(x,y,msg)=>{if(x!==y)throw Error(msg+":"+x+" != "+y)};
 const out={valuation:0,nonintegral_without_inertia:0,rigidity:0,ramified_root_counterexamples:0,ev:0,wrong_sign:0,missing_cyclotomic:0,cocycle:0,continuity_model:0};
 // ord_base = n/e for an element of the finite extension; multiplying by a
 // common denominator is exact. e=1 is essential, not an optional normalisation.
 for(let e=1;e<=24;e++)for(let n=-48;n<=48;n++){const d=gcd(n,e);eq((n/d)*e,(e/d)*n,"valuation scaling");out.valuation++;if(e===1)eq(n/d,n,"unramified exponent");else if(n%e!==0)out.nonintegral_without_inertia++}
 // A model of a p-primary principal-unit torsion kernel; not a field theorem.
 for(const p of [2,3,5,7])for(let h=1;h<=3;h++)for(let k=1;k<=30;k++){const m=p**h;let kernel=0;for(let t=0;t<m;t++)if(mod(k*t,m)===0)kernel++;eq(kernel,gcd(k,m),"cyclic root kernel");if(k%p!==0)eq(kernel,1,"prime-to-p rigidity");else if(kernel>1)out.ramified_root_counterexamples++;out.rigidity++}
 // Model on Z^2 x Z/k: inertia g(v0,v1,t)=(v0,v1,t+b*v0).
 // gamma swaps the valuation coordinates and acts by a on roots.
 // It can also have arbitrary root offsets on each coordinate.
 for(let k=1;k<=16;k++)for(let a=0;a<k;a++)if(gcd(a,k)===1)for(let b=0;b<k;b++)for(let v= -3;v<=3;v++)for(let w=-3;w<=3;w++){
  const t=mod(v+2*w,k),d=mod(b+2*a,k),j=mod(a-b,k);
  const g=x=>[x[0],x[1],mod(x[2]+b*x[0],k)],gi=x=>[x[0],x[1],mod(x[2]-b*x[0],k)];
  const gamma=x=>[x[1],x[0],mod(a*x[2]+d*x[0]+j*x[1],k)];
  const x=[v,w,t], lhs=gamma(x),rhs=g(gamma(gi(x))),actual=mod(lhs[2]-rhs[2],k),expected=mod((a*v-w)*b,k);
  eq(lhs[0],rhs[0],"valuation coordinate 0");eq(lhs[1],rhs[1],"valuation coordinate 1");eq(actual,expected,"ev");
  out.ev++;if(actual!==mod(-expected,k))out.wrong_sign++;if(actual!==mod((v-w)*b,k))out.missing_cyclotomic++;
 }
 // For commuting action on the valuation quotient and on mu_k, the difference
 // operator kills torsion. Test the actual noncommuting operators on the model.
 for(const k of [4,5,8,9,12]) {
  const units=Array.from({length:k},(_,a)=>a).filter(a=>gcd(a,k)===1);
  const maps=[];for(const a of units)for(const s of [0,1])for(const b of [0,1,k-1])maps.push({a,s,b,c:mod(2*b+1,k)});
  const app=(g,x)=>[x[g.s],x[1-g.s],mod(g.a*x[2]+g.b*x[0]+g.c*x[1],k)];
  const inv=(g,x)=>{const a=units.find(a=>mod(a*g.a,k)===1),v=x[g.s],w=x[1-g.s];return [v,w,mod(a*(x[2]-g.b*v-g.c*w),k)]};
  const gamma=maps[maps.length-1],F=(g,x)=>mod(app(gamma,x)[2]-app(g,app(gamma,inv(g,x)))[2],k);
  for(const g of maps)for(const i of maps)for(const x of [[1,2,0],[-2,3,1],[0,0,k-1]]){
   const gx=app(g,x);const y=[gx[0],gx[1],mod(gx[2]+1,k)]; // arbitrary root-choice error
   const giF=mod(app(gamma,y)[2]-app(g,app(i,app(gamma,inv(i,inv(g,y)))))[2],k);
   eq(mod(giF-F(g,y),k),mod(g.a*F(i,x),k),"transport cocycle");out.cocycle++;
  }
 }
 return out;
}
console.log(JSON.stringify(regress(),null,2));
