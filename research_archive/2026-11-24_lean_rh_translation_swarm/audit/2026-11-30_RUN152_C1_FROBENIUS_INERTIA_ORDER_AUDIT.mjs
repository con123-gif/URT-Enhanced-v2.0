/*
RUN152 formal audit — 30 November 2026. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Pinned lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
ComponentBound.lean 33–186 blob 61d0f229eda03e81c8d89372f05f7444ca45b09b; GaussSums.lean 65–138 blob b242e0965fdabcf6a8dcc3da33511507bf8bd4bf.
Peer local delta blob 4bd885c85fbc19af63b4268cbf0973f1cd34916e; RUN151 order map f02edb7e7309e719852716e5511145e79be6bab1.
Manager board d7df1201eefa2a71d914173a955836ee761a124a; ledger 3e0b0ddbb33da08a50a69986d154d6db8cbe2d4e.

AGREE scoped conditional Frobenius-to-inertia, ComponentBound 155–186.
Same q,A,phi,gamma,k=l^n,M and x with Mx=0, q coprime M, k divides M, q≡1 mod M0, g0 with L(g0)=1, tau in inertia at A acting by g0^-1 on mu_q and trivially on mu_M. Preserve hP,h2,h3,D,T,V,W and the named cyclotomic existence/rigidity inputs.
F^theta_g is defined via theta y - g theta g^-1 y; abelian cyclotomic action and T ensure k-torsion. V ensures every conjugate of y is a unit at A (k*y=J, conjugate places away from p).
By residue inertia and arithmetic Frobenius, tau^-1 y_u=y_(g0 u)-t_u, phi^-1 y(qx)=y0-phi^-1 i, tau^-1 t_u=t_u and q phi^-1 i=i on mu_k.
Thus H_theta=Σw mu F_tau^theta(x+u/q)-mu F_phi^theta(qx) ≡ theta C modulo U_A, where C=Σw(y_u-y_(g0 u)+t_u)+q y0-y(qx)-i.
The sign on i is negative; argument qx, not x.
Reindex with d_u=w(u)-w(g0^-1 u)=1+k b_u and Σd_u=0 as integers. EXACTLY C=Z+E, Z=Σ_{b mod q} y_b-y(qx)+Σw t_u-i, E=Σ b_u(J(x+u/q)-J(x)).
Zero term compulsory. D at qM (p≡1 mod qM, q coprime c) makes k times first term of Z torsion, hence Z torsion. W at every A' above q implies theta E in U_A. Set theta=1: H_1=0 hence Z in U_A. Every automorphism sends a root of unity to an integer power of itself, hence theta Z in U_A. No assumption U_A is Galois invariant; no division by k on arbitrary local units.
H_theta is k-torsion in U_A; q coprime k implies reduction injective on mu_k (if z≠1 reduces to 1, the geometric sum from z^k=1 reduces to the nonzero k, contradiction). Injectivity of mu gives desired pointwise identity. Reuse original hE for all shifts and Lambda1/U at caller; this is not a native hE rewrite. D and W retained.

AGREE scoped RUN151 order map, GaussSums 70–89. Inertia fixes mu_r since p coprime r; covariance K cancels in g(a+b)/(g(a)g(b)), and named inertia-fixed order integrality gives integer defect. Integral Gauss sums, reduction of p-th roots to one and nontrivial-character sum yield strict positive order. Inverse-character product (unit root factor has order zero) gives order <1. Trivial character gives -1 under primitive additive character, order zero. Unique [0,1) representative and primitive family yield trivial kernel. Keep inertia-fixed valuation integrality, covariance, product identity and Jacobi construction as named suppliers, not new axioms.

Adaptive route: reject division by k on local units; reindex into E+Z; pay remaining torsion obstruction using theta=1 and cyclic torsion, then prime-to-q rigidity. One-place W fails under conjugation (abstract control). Merge same q,A,phi,gamma contexts and propagate shared D/W dependencies; order map is a distinct caller sharing inertia rigidity. No global graph rescan or retirement.
First test attempt timed out on oversized enumeration; bounded rerun completed all assertions but its final console output was unavailable in that runtime. This version executed and returned counts directly: {"reindex":19023,"basis":20841,"local":2511,"badOrientation":16620,"badQx":1818,"missingZero":909,"principalRoots":886,"torsionConjugacy":378973,"primitiveKernel":19021,"nonprimitive":2169,"onePlace":1}.
Finite exact models only; not verification of local number-field primitives. Local command -v lean/lake empty. No native replay, no new scanner/pruner or general O(N) discovery claim. Manager gate prohibits duplicate builds. Job-list reads RUN109 46167991747, RUN119 46232195227, RUN132 46292558378: all nine jobs completed/success.
PARTIAL for full RH. No canonical edits or new assumptions.
RESUME HERE: editor integrate audited pointwise identity and weak order map at existing C1 callers, retaining hE and all hypotheses; ComponentBound 129–154 bottom-class/ramification and DecompositionLocal 169–171 inertia-fixed integrality stay OPEN.
Reproduce: node this-file.mjs.
*/
console.log(JSON.stringify((function audit(){
 const check=(v,m)=>{if(!v)throw Error(m)}, mod=(a,n)=>((a%n)+n)%n;
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 const pow=(a,b,n)=>{let x=1;while(b){if(b%2)x=x*a%n;a=a*a%n;b=Math.floor(b/2)}return x};
 let C={reindex:0,basis:0,local:0,badOrientation:0,badQx:0,missingZero:0,principalRoots:0,torsionConjugacy:0,primitiveKernel:0,nonprimitive:0,onePlace:0};
 for(const q of [2,3,5,7,11,13,17,19,23,29,31]){
  const U=Array.from({length:q-1},(_,i)=>i+1),a=U.find(x=>new Set(U.map((_,i)=>pow(x,i,q))).size===q-1),logs=new Map(U.map((_,i)=>[pow(a,i,q),i]));
  for(let k=1;k<q;k++)if((q-1)%k===0){
   for(const g of U.filter(g=>mod(logs.get(g),k)===mod(1,k))){
    const gi=U.find(x=>x*g%q===1);
    for(let seed=0;seed<3;seed++){
     const w=u=>mod(logs.get(u),k)+k*(mod(u*17+seed*13,7)-3);
     const d=U.map(u=>w(u)-w(gi*u%q));check(d.reduce((a,b)=>a+b,0)===0,"sum");
     const b=d.map(x=>{check(mod(x-1,k)===0,"weight");C.reindex++;return(x-1)/k});
     for(let j=0;j<=q;j++){const y=Array(q+1).fill(0);y[j]=1;const sum=f=>U.reduce((s,u)=>s+f(u),0);
       const lhs=sum(u=>w(u)*(y[u]-y[g*u%q]))+q*y[0]-y[q];
       const rhs=y.slice(0,q).reduce((s,v)=>s+v,0)-y[q]+k*sum(u=>b[u-1]*(y[u]-y[0]));
       check(lhs===rhs,"basis");C.basis++;
       if(lhs!==rhs-y[0])C.missingZero++;
       if(lhs!==rhs+y[q]-y[0])C.badQx++;
       if(lhs!==sum(u=>w(u)*(y[u]-y[gi*u%q]))+q*y[0]-y[q])C.badOrientation++;
     }
     for(let j=0;j<k;j++){const y=u=>mod(u*u+seed*u+j,k),t=u=>mod(3*u+j+seed,k),i=mod(j+2*seed,k),Y=mod(7*j+seed,k);
       const H=U.reduce((s,u)=>s+w(u)*(y(u)-(y(g*u%q)-t(u))),0)-(Y-q*(y(0)-i));
       const Z=U.reduce((s,u)=>s+w(u)*(y(u)-y(g*u%q)+t(u)),0)+q*y(0)-Y-i;
       check(mod(H-Z,k)===0,"local signs");C.local++;
     }
    }
   }
   for(let x=1;x<q*q;x++)if(x%q===1){check((pow(x,k,q*q)===1)===(x===1),"principal root");C.principalRoots++}
   for(const n of [k,q*k,q*q*k])for(let z=0;z<n;z+=k)if(mod(z*q*q,n)===0)for(let a=1;a<Math.min(n,32);a++)if(gcd(a,n)===1){check(mod(a*z*q*q,n)===0,"torsion");C.torsionConjugacy++}
  }
 }
 const E=[0,1],theta=[E[1],E[0]];check(E[0]===0&&theta[0]!==0,"one-place");C.onePlace++;
 for(let r=1;r<=45;r++)for(let u=0;u<r;u++)for(let t=0;t<r;t++){const v=mod(u*t,r);check(v>=0&&v<r,"interval");if(gcd(u,r)===1){check((v===0)===(t===0),"primitive");C.primitiveKernel++}else if(t!==0&&v===0)C.nonprimitive++}
 return C;
})()));
