/*
30 November 2026, formal AUDIT lane: RUN141 A1 projector telescoping.
AGREE for the conditional human identity, PARTIAL for independent RH;
no native candidate accepted, no source deleted, no duplicate build.
Credit Alpöge, Sernau, Claude and collaborators. Existing accepted endpoints retained.
Manager board 5d27e8826a625d0f60ffe62ef18da255a385d610 (02:14 GMT),
mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine
faed1f369a408f5305cd1a2f896fc6f85e8b17d8, ledger c16c69d41c5db9dbbe3eba38f0b5dd0332138bae.
Pinned source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
grh-compact/src/New/TwistedHecke:
ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 (153–208, 232–246);
FrobeniusFactors.lean c6cb25c36279a298cf4de03a6b788786354e00f3 (25–60, 102–139);
ClassMeans.lean b0cc77bf52f463d3c62d755b43030f964d32f8cf (conjSubst, diagonal, exists_mean);
TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144.
RUN141 peer note blob 0f033843ef73d2389583744bc31e7181b567a12a.
Read current and pinned sprint/lightning directives, five linked URT checkpoints,
SWARM_PROTOCOL and AGENTS. No Lean environment or new native execution used.
Direct GitHub job lists: frozen 46167991747 and 46292558378 each pick/run/record
completed success. Orchestrator 46339195390 completed success (not a candidate Lean replay).

Independent source audit:
1. Let G be the original Levi subgroup, R(g)=letterRep(g), C_g substitution
   iota(g^-1) X iota(g) in EACH letter. Applying frobOperator_map to
   C_g(X) gives H(C_g(X))=R(g^-1) H(X) R(g), not the reverse.
   S is the native tensor dual, so Z(l composed simultaneously with C_g)
   =R(g^-1)Z(l)R(g). For class-invariant Delta this proves commutation
   and hence the required image condition in ALL frames, with B' on the right.
2. B=diag(b) and B'=diag(b') with BB'=p^(kfN)Id. Native diagonal relation
   B R(g^T)=R(g)^T B follows from ClassMean.exists_invariant_diagonal_form
   and tensoring; inverse transpose commutes with transpose on odd letters.
   With g=(u^-1)^T, B R(u^-1)=R((u^-1)^T)^T B.
   Thus y^T B R(u^-1)Z(l)R(u)B'F =
   (R((u^-1)^T)y)^T B Z(l) R(u)B'F.
   Levi is closed under inverse and transpose; the SAME all-frame excess
   condition on y transports to y'. No inverse of B or B' is required.
3. D0=N*n*k*(ell+2), S0=P^ell, q=S0^2 (N=2ell), f=o0*N.
   D0+n+k<S0 implies (D0+n+k)S0<q; since S0>=1, D=D0*S0<q,
   D+k<q, n<q, D0<=S0. Also ell<=N. Adjacent a+1=r entails k>=2.
   The degree bound and residue-field cardinality supply BOTH mean guards,
   plus the diagonal guard at n. No extra degree or invertibility assumption.
4. A_i=kappa True; K_i=kappa False (property row weight >tau);
   Delta_i=A_i-K_i, tau=theta-(2c+1). Both kill unequal row/column
   weights, and Delta kills L_i>tau on ALL degrees (also above D).
   Image: E>theta and L_i<=tau imply E-L_i>2c+1.
   Pairing: E>theta-(4c+2) pays via the all-frame test y'; otherwise
   E<=theta-(4c+2) and L_i>tau imply L_i-E>2c+1. Weakening the
   strict endpoint admits E=theta,L=tau or E=theta-(4c+2),L=tau;
   the coefficient lemma's strict inequality then does not apply.
   In pairing all j!=i remain invariant, balanced; the selected l_i
   need not be balanced. Use span linearity to expand K_i into
   conjugate terms, then pull the SAME u through ALL other forms.
   The coefficient theorem at h=1 now pays each surviving monomial.
5. Native multilinearity gives Z(A)-Z(Delta)=sum_i Z(Delta_<i,K_i,A_>i)
   by exact adjacent cancellation. The ideal (w^c) is an O-submodule,
   so the paired difference lies there, with either sign. Degree cutoff
   gives Z(A)=p^(k^2 f N)Id; combined with BB'=p^(kfN)Id, pairing
   multiplier is p^((k+k^2)fN), exactly the native exponent.
   This keeps the image, pairing and diagonal relation, ALL used by
   hasType_twisted_hecke: hZ' at 237–241, hZ at 242–246, hρ at end.
   Neither direct identity evaluation nor a pairing-only replacement suffices.

Navigation: rejected direct Z(A) (no image guarantee); retained native
subset proof as fallback; telescoping collapses formal outer terms to N,
but the class mean span and coefficient-filtration suppliers remain OPEN
for human reconstruction. No general O(N) proof-discovery or runtime claim.
Do not confuse fewer symbolic summands with fewer Lean source lines.
Conditional manuscript approval only; no second patch, no new native dispatch.
The following synthetic exact arithmetic tests exercise the algebra (not the
actual Lean module or actual coefficient filtration). B0 is normalized
2/multinomial at degree two; only the homogeneous matrix identity is tested,
not the native p-power construction. Matrix model includes even and odd
letters with nonorthogonal block Levi elements. Thresholds use doubled
integers. Executed twice in JS; reproduce: node this_file.mjs.
Actual output: {"orientation_cases":24,"wrong_missing_transpose":20,"wrong_missing_inverse":24,"telescope_cases":96,"strict_threshold_cases":266560,"weak_boundary_controls":238,"degree_cases":284}.
RESUME HERE: integration/URT may intake only a literal positive-net replacement
of ElementaryDivisors 197–206 retaining all three original outputs and exact
native key, then apply existing candidate-bound native signature/provenance and
terminal audit gates; if no smaller patch, retain original. Editor may use
the conditional telescoping explanation with the exact orientation above.
*/

function run(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const mat=(n,f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j)));
 const tr=a=>mat(a.length,(i,j)=>a[j][i]);
 const mul=(a,b)=>mat(a.length,(i,j)=>a[i].reduce((s,x,k)=>s+x*b[k][j],0n));
 const eq=(a,b)=>a.every((r,i)=>r.every((x,j)=>x===b[i][j]));
 const kron=(a,b)=>mat(a.length*b.length,(i,j)=>a[Math.floor(i/b.length)][Math.floor(j/b.length)]*b[i%b.length][j%b.length]);
 const I=n=>mat(n,(i,j)=>i===j?1n:0n);
 const exps=[[2,0,0],[1,1,0],[1,0,1],[0,2,0],[0,1,1],[0,0,2]];
 const sym2=a=>mat(6,(i,j)=>{
  let cols=[];exps[j].forEach((v,k)=>{for(let l=0;l<v;l++)cols.push(k)});
  let s=0n;for(let b=0;b<3;b++)for(let c=0;c<3;c++){
   let e=[0,0,0];e[b]++;e[c]++;if(e.every((v,k)=>v===exps[i][k]))s+=a[b][cols[0]]*a[c][cols[1]];
  }return s;
 });
 const B0=mat(6,(i,j)=>i===j?(exps[i].includes(2)?2n:1n):0n), B=kron(B0,B0);
 const rho=(a,ai)=>kron(sym2(a),sym2(tr(ai)));
 let orientations=0,wrongTranspose=0,wrongInverse=0;
 for(let t of [-3n,-2n,-1n,1n,2n,3n])for(let v of [-2n,-1n,1n,2n]){
  let g=[[1n+t*v,t,0n],[v,1n,0n],[0n,0n,1n]],gi=[[1n,-t,0n],[-v,1n+t*v,0n],[0n,0n,1n]];
  assert(eq(mul(g,gi),I(3)),"inverse");
  let R=rho(g,gi),Ri=rho(gi,g),Rt=rho(tr(g),tr(gi)),Rit=rho(tr(gi),tr(g));
  assert(eq(mul(R,Ri),I(36)),"representation inverse");
  assert(eq(mul(B,Rt),mul(tr(R),B)),"diagonal relation");
  assert(eq(mul(B,Ri),mul(tr(Rit),B)),"inverse transpose row transport");
  orientations++;
  if(!eq(mul(B,Ri),mul(tr(Ri),B)))wrongTranspose++;
  if(!eq(mul(B,Ri),mul(tr(Rt),B)))wrongInverse++;
 }
 assert(wrongTranspose>0&&wrongInverse>0,"negative orientation controls");
 let telescopes=0;
 for(let n=1;n<=8;n++)for(let seed=0;seed<12;seed++){
  let A=Array.from({length:n},(_,i)=>[BigInt((i+seed)%7-3),BigInt((i*2+seed)%9-4)]);
  let K=Array.from({length:n},(_,i)=>[BigInt((i*3+seed)%5-2),BigInt((i+seed*2)%7-3)]);
  let D=A.map((a,i)=>a.map((x,j)=>x-K[i][j]));
  const Z=x=>{let s=0n;for(let m=0;m<2**n;m++){let term=BigInt((m*3+seed)%11-5);for(let i=0;i<n;i++)term*=x[i][(m>>i)&1];s+=term}return s};
  let sum=0n;for(let i=0;i<n;i++)sum+=Z(A.map((a,j)=>j<i?D[j]:j===i?K[j]:a));
  assert(Z(A)-Z(D)===sum,"telescoping");telescopes++;
 }
 let threshold=0,boundary=0;
 for(let c=0;c<=6;c++)for(let theta=-8;theta<=8;theta++){
  let gap=2*(2*c+1), tau=theta-gap, lower=theta-2*gap;
  for(let e=theta-40;e<=theta+40;e++)for(let l=tau-40;l<=tau+40;l++){
   if(e>theta&&l<=tau){assert(e-l>gap,"image strict");threshold++}
   if(e<=lower&&l>tau){assert(l-e>gap,"pairing strict");threshold++}
  }
  assert(theta-tau===gap&&tau-lower===gap,"weak endpoint fails");
  boundary+=2;
 }
 let degree=0;
 for(let p of [5n,7n,11n])for(let ell=1n;ell<=4n;ell++)for(let n=0n;n<=8n;n++)for(let k=2n;k<=8n;k++){
  let N=2n*ell,S=p**ell,q=S*S,M=N*n*k*(ell+2n),D=M*S;
  if(M+n+k<S){assert(D<q&&D+k<q&&n<q&&M<=S,"degree guard");degree++}
 }
 return {orientation_cases:orientations,wrong_missing_transpose:wrongTranspose,wrong_missing_inverse:wrongInverse,telescope_cases:telescopes,strict_threshold_cases:threshold,weak_boundary_controls:boundary,degree_cases:degree};
}
console.log(JSON.stringify(run()));
