// 30 November 2026. Independent exact finite ring regression, not Lean or number-field proof.
// Source: lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207 ComponentBound.lean 131–154.
// Credit Alpöge, Sernau, Anthropic collaborators and Claude.
function regression(){
 const out={character:0,permutation:0,arbitraryH:0,weightedPullback:0,bottom:0,nonunitB:0,nonunitT:0,wrongE:0,wrongInverse:0,invalidCancellation:0,examples:{}};
 const gcd=(a,b)=>b?gcd(b,a%b):a, mod=(a,k)=>((a%k)+k)%k;
 const cases=[[4,1],[8,3],[9,4],[9,5],[16,5],[25,3],[27,5],[49,4],[5,5],[2,5],[1,1]];
 const check=(b,tag,ctx)=>{if(!b)throw Error(tag+" "+JSON.stringify(ctx));};
 const first=(tag,ctx)=>{if(!out.examples[tag])out.examples[tag]=ctx;};
 for(const [k,N] of cases){
  const M=k*N,U=Array.from({length:M},(_,t)=>t).filter(t=>gcd(t,M)===1);
  const R=(x,y=0)=>[mod(x,k),mod(y,k)], zero=R(0),one=R(1);
  const add=([x,y],[z,w])=>R(x+z,y+w), neg=([x,y])=>R(-x,-y),sub=(a,b)=>add(a,neg(b));
  const mul=([x,y],[z,w])=>R(x*z-y*w,x*w+y*z);
  const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const pow=(a,e)=>{let r=one;while(e--)r=mul(r,a);return r};
  const nonunit=a=>gcd(mod(a[0]*a[0]+a[1]*a[1],k),k)!==1;
  const psi=t=>N===1?one:N===5?pow(R(0,1),[0,0,1,3,2][mod(t,5)]):R(mod(t,N)===1?1:-1);
  const sum=xs=>xs.reduce(add,zero);
  for(let e=0;e<=5;e++){
   const w=t=>mul(pow(R(t),e),psi(t));
   for(const a of U){
    const inv=U.find(t=>mod(a*t,M)===mod(1,M)), chi=w(a), twist=mul(R(a),chi);
    const ctx={k,N,e,a,inv};
    check(inv!==undefined&&new Set(U.map(t=>mod(a*t,M))).size===U.length,"permutation",ctx);out.permutation++;
    for(const t of U){check(eq(w(mod(a*t,M)),mul(chi,w(t))),"character",ctx);out.character++;}
    for(let seed=0;seed<3;seed++){
     const G=t=>R(t*t+seed*t+1,t*t*t+2*seed+3);
     const L=sum(U.map(t=>mul(w(t),G(t)))), Q=sum(U.map(t=>mul(w(t),G(mod(a*t,M)))));
     check(eq(mul(chi,Q),L),"arbitrary H",ctx);out.arbitraryH++;
    }
    for(let c=0;c<=8;c++){
     const f=t=>R(Math.floor(c*t/M)-Math.floor(c*mod(-t,M)/M));
     const T=sum(U.map(t=>mul(w(t),f(t)))), Q=sum(U.map(t=>mul(w(t),f(mod(a*t,M)))));
     const pulled=sum(U.map(t=>mul(w(mod(inv*t,M)),f(t))));
     check(eq(Q,pulled)&&eq(mul(chi,Q),T),"pullback",{...ctx,c});out.weightedPullback++;
     const wrongPull=sum(U.map(t=>mul(w(mod(a*t,M)),f(t))));
     if(!eq(Q,wrongPull)){out.wrongInverse++;first("missingInverse",{...ctx,c,Q,wrongPull});}
     for(const b0 of [...new Set([0,1,2,3,k>1?k-1:0])]){
      const b=R(b0),K=sum(U.map(t=>mul(w(t),mul(sub(mul(R(a),f(t)),f(mod(a*t,M))),b))));
      const lhs=mul(chi,K),rhs=mul(mul(sub(twist,one),T),b);
      check(eq(lhs,rhs),"bottom",{...ctx,c,b});out.bottom++;
      if(!eq(b,zero)&&nonunit(b))out.nonunitB++;
      if(!eq(T,zero)&&nonunit(T))out.nonunitT++;
      const wrong=mul(mul(sub(chi,one),T),b);
      if(!eq(lhs,wrong)){out.wrongE++;first("eOnly",{...ctx,c,b,T,K,chi,lhs,wrong});}
     }
    }
   }
  }
  for(let b0=1;b0<k;b0++)for(let x0=1;x0<k;x0++){
   const b=R(b0),x=R(x0);
   if(eq(mul(b,x),zero)){out.invalidCancellation++;first("nonunitCancellation",{k,N,b,x,product:zero});}
  }
 }
 for(const name of ["character","permutation","arbitraryH","weightedPullback","bottom","nonunitB","nonunitT","wrongE","wrongInverse","invalidCancellation"])check(out[name]>0,"coverage "+name,out);
 return out;
}
const result=regression();
const expected={"character":96414,"permutation":1794,"arbitraryH":5382,"weightedPullback":16146,"bottom":80352,"nonunitB":8100,"nonunitT":5028,"wrongE":16494,"wrongInverse":3036,"invalidCancellation":111,"examples":{"nonunitCancellation":{"k":4,"N":1,"b":[2,0],"x":[2,0],"product":[0,0]},"eOnly":{"k":9,"N":4,"e":0,"a":5,"inv":29,"c":2,"b":[1,0],"T":[5,0],"K":[2,0],"chi":[1,0],"lhs":[2,0],"wrong":[0,0]},"missingInverse":{"k":9,"N":4,"e":2,"a":5,"inv":29,"c":2,"Q":[8,0],"wrongPull":[5,0]}}};
if(JSON.stringify(result)!==JSON.stringify(expected))throw Error('regression receipt mismatch');
console.log(JSON.stringify(result,null,2));
