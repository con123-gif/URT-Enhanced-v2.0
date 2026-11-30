/*
RUN157 — independent formal-audit lane, 2026-11-30.
AGREE (scoped human derivation); PARTIAL (full RH).
Manager board 42380ca8f0a600ee380a038363819fefc16078f7, ledger 0d0c6f6efaaea84b5cd3ccd7a1081a931d9647a8,
spine 52196933001c18c01653a08e90dac10ea0a9d020; peer RUN156 floorDiff blob 2f0463e7983de685c6d5a5eeb1f206f055889521.
Source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Direct source reads:
Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 330–360, 367–378, 384–451 blob 61d0f229eda03e81c8d89372f05f7444ca45b09b;
Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean 28–34 blob 8745d5ed91856758a39027c95fbc0b97087005be;
Lib/Cyclotomic/Stickelberger/GaussSums.lean 25–27 blob b242e0965fdabcf6a8dcc3da33511507bf8bd4bf.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

MANUSCRIPT-READY DELTA at sum_floorDiff_dvd, not a new theorem variant:
Keep N>0, prime l, PadicIntegerRing O l (its domain/characteristic-zero instances for h.2),
e>0, psi(-1)=-(-1)^e (from odd twisted character), a=1 mod N, gcd(l,a)=1,
X satisfying BOTH clauses of IsStickelbergerBound. Here B=(a^(e+1)-1)X in O,
S_n the floorDiff weighted unit sum in O/(l^n). n=0 is the zero ring.
For n>=1 let T_j be the full floor-weighted sum at N*l^j, U_n its unit part and q=l^e psi(l).
Nonunits of N contribute zero; remaining nonunits of N*l^n are exactly multiples l*s.
Equivalently partition into units and all l*s, disjoint, with complement zero (even when l|N).
Exact integer floor identity and multiplicative psi give T_n=U_n+q*T_(n-1).
The source h.2 gives ONE w before m; apply at m=l^n and l^(n-1), admissible by gcd.
q times the lower congruence is valid modulo l^n since e>=1. Hence (1-q)B=2w U_n.
For units u, fracRep(-u/M) is val(-u)/M, not the negative rational -u/M;
weight at val(-u) equals -weight(u) modulo l^n (because N and l^n both divide M).
Negation permutes units; therefore S_n=2U_n in the quotient, not necessarily in O.
Since q^n=0, G=sum_{j=0}^{n-1} q^j gives G(1-q)=1. Thus B=(wG)S_n.
No cancellation by a nonunit, no division by 2, no assumption l does not divide N.
Matches source W twice, one_sub_dvd_one_sub_pow and explicit use w*G. This is already
the native argument; no Lean subtraction inferred.

Actual caller 376 uses n=nu with original h, hc, he, same a,t,r chosen by h.1 and same place/section;
write B=S_n d, multiply Artin relation by d and original factor b, no cancellation.
Actual caller 450 invokes h transported by X.ordProj_mul_ordCompl_eq_self l; this rewrites X,
not an assertion that ordProj or ordCompl alone is a StickelbergerBound. Use n=m=v_l(X)+1
(not nu, not 1), same CRT a,t,R. The bottom cocycle relation and unit u are separate suppliers.
Keep X!=0, l>N+e+3 and original primitive-root and unit guards. The caller's final scalar
unit argument is not proved by this floor audit; retain detector induction and all premises.
No new hypotheses, no source removal.

Adaptive selection: h.2 at upper conductor alone leaves multiples of l; adjacent conductor
removes them at same witness; after merge propagate parity at same M, then geometric inverse
at same quotient to both callers. Backtrack from dropping e>0, representative confusion,
inverting arbitrary scalar, independently choosing w, and replacing X by one factor.
The abstract separate-w control shows the algebraic implication fails without common w;
no actual Dirichlet counterexample for separate w found in this finite grid. e=0 control
tests adjacent congruences only, not entire IsStickelbergerBound. Finite arithmetic checks
are not tests of Stickelberger, Chebotarev, or RH.
Executed exact BigInt checks in JS; counts and first controls below:
{
  "counts": {
    "characters": 224,
    "conductor": 2130,
    "parity": 1065,
    "representative": 734305,
    "inverse": 852,
    "witness": 5964,
    "sharedPrime": 1344,
    "ell2": 1050,
    "N1": 882,
    "zeroLevel": 40,
    "badParity": 87,
    "separateWitness": 0,
    "zeroExponent": 130,
    "abstractSeparateWitness": 1
  },
  "controls": {
    "parity": {
      "N": 1,
      "l": 3,
      "n": 1,
      "e": 0,
      "a": 2
    },
    "e0": {
      "N": 3,
      "l": 2,
      "n": 3,
      "e": 0,
      "a": 7,
      "B": "4",
      "S": "0",
      "w": "-1"
    }
  }
}
Direct job lists reread: RUN109 46167991747, RUN119 46232195227, RUN132 46292558378,
all 9 jobs completed/success. No local Lean/lake executable; no new native replay or duplicate
dispatch, no local rh_scan/rh_prune or kernel axiom check, no verified subtraction, no general O(N) claim.
RESUME HERE: editor incorporate this single delta at existing C1 sum_floorDiff_dvd caller,
then audit the translator's next detector primitive (ComponentBound 384–451) separately when available.
HANDOFF editor/manager/translator. A1–C3 and full independent proof remain OPEN.
Run certificate: node this-file.mjs.
*/
const gcd=(a,b)=>b===0?a:gcd(b,a%b);
const mod=(a,m)=>(a%m+m)%m;
const pow=(a,e)=>BigInt(a)**BigInt(e);
const chars=[[1,[1]],[3,[0,1,1]],[3,[0,1,-1]],[4,[0,1,0,-1]],[5,[0,1,-1,-1,1]],[6,[0,1,0,0,0,-1]],[8,[0,1,0,-1,0,-1,0,1]],[8,[0,1,0,1,0,-1,0,-1]]];
const counts={characters:0,conductor:0,parity:0,representative:0,inverse:0,witness:0,sharedPrime:0,ell2:0,N1:0,zeroLevel:0,badParity:0,separateWitness:0,zeroExponent:0,abstractSeparateWitness:0};
const controls={};const check=(b,s)=>{if(!b)throw Error(s)};
const rem=(a,m)=>mod(a,BigInt(m));
for(const [N,table] of chars){
 const psi=t=>BigInt(table[(t%N+N)%N]);
 for(let x=0;x<N;x++)for(let y=0;y<N;y++){check(psi(x*y)===psi(x)*psi(y),'character');counts.characters++}
 for(const l of [2,3,5,7,11])for(let n=1;n<=3;n++)for(let e=0;e<=4;e++)for(let a=1;a<=3*N+2;a++){
  if((a-1)%N||gcd(a,l)!==1)continue;
  const k=l**n,prev=k/l,M=N*k,M0=N*prev;
  let T=0n,T0=0n,U=0n,S=0n;
  const q=pow(l,e)*psi(l),odd=pow(-1,e)*psi(-1)===-1n;
  for(let t=0;t<M0;t++)T0+=(BigInt(a)*BigInt(t)/BigInt(M0))*pow(t,e)*psi(t);
  for(let t=0;t<M;t++){
   const f=BigInt(a)*BigInt(t)/BigInt(M),theta=pow(t,e)*psi(t);
   T+=f*theta;
   if(gcd(t,M)!==1)continue;
   const neg=(M-t)%M;
   U+=f*theta; S+=(f-BigInt(a)*BigInt(neg)/BigInt(M))*theta;
   check(rem(pow(neg,e)*psi(neg)-pow(-t,e)*psi(-t),k)===0n,'representative');counts.representative++;
  }
  check(T===U+q*T0,'conductor');counts.conductor++;
  if(odd){check(rem(S-2n*U,k)===0n,'parity');counts.parity++;}
  else if(rem(S-2n*U,k)!==0n){counts.badParity++;controls.parity??={N,l,n,e,a};}
  if(!odd)continue;
  if(e>0){
   let G=0n;for(let j=0;j<n;j++)G+=q**BigInt(j);
   check(rem(G*(1n-q)-1n,k)===0n,'inverse');counts.inverse++;
   for(let w=-3n;w<=3n;w++){
    const B=rem(2n*w*T,k);
    if(rem(B-2n*w*T0,prev)!==0n)continue;
    check(rem((1n-q)*B-w*S,k)===0n,'subtraction');
    check(rem(B-G*w*S,k)===0n,'explicit witness');counts.witness++;
    if(N%l===0)counts.sharedPrime++;if(l===2)counts.ell2++;if(N===1)counts.N1++;
   }
  }
  for(let w=-2n;w<=2n;w++){
   const B=rem(2n*w*T,k);
   const divisible=rem(B,Number(gcd(Number(rem(S,k)),k)))===0n;
   if(divisible)continue;
   if(e===0 && rem(B-2n*w*T0,prev)===0n){counts.zeroExponent++;controls.e0??={N,l,n,e,a,B:String(B),S:String(rem(S,k)),w:String(w)};}
   if(e>0)for(let v=-2n;v<=2n;v++)if(v!==w&&rem(B-2n*v*T0,prev)===0n){counts.separateWitness++;controls.shared??={N,l,n,e,a,B:String(B),S:String(rem(S,k)),w:String(w),v:String(v)};}
  }
 }
}
for(const [N] of chars)for(const l of [2,3,5,7,11]){check(rem(BigInt(N*l),1)===0n,'zero ring');counts.zeroLevel++}
// Abstract adjacent-congruence control only, not a claimed Dirichlet-character instance.
{const B=6n,T=3n,T0=1n,U=0n,q=3n,S=0n,w=1n,v=0n;
check(T===U+q*T0&&S===2n*U&&rem(B-2n*w*T,9)===0n&&rem(B-2n*v*T0,3)===0n&&rem((1n-q)*B-w*S,9)!==0n,'separate-w abstract countermodel');counts.abstractSeparateWitness++;}
for(const k of ['witness','sharedPrime','ell2','N1','badParity','zeroExponent'])check(counts[k]>0,'coverage '+k);

console.log(JSON.stringify({counts,controls},null,2));
