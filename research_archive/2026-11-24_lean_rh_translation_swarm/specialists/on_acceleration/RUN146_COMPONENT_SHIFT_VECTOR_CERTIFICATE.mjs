// RUN146, 30 November 2026: manager 07:12 hE assignment.
// Pinned ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b, lines 76–128.
// Credit Alpöge, Sernau, Anthropic collaborators and Claude.
// Reproduce: node RUN146_COMPONENT_SHIFT_VECTOR_CERTIFICATE.mjs
// Finite exact ring regressions, not Lean replay or proof of Jacobi D.
// Ring (Z/k)[epsilon]/epsilon^2. All coefficient multiplications are exact modular.
// Expected output from actual execution: {"stats":{"models":12,"distribution":2226,"shiftVectors":279,"reindex":474,"coordinateChanges":474,"adaptiveSteps":309,"negative":3},"missingCongruence":{"zero":[0,0],"shift":[2,0]},"wrongSign":{"left":[1,0],"plus":[1,0],"minus":[3,0]},"zeroOnly":{"zero":[0,0],"joint":[1,0]}}
function certificate(){
 const stats={models:0,distribution:0,shiftVectors:0,reindex:0,coordinateChanges:0,adaptiveSteps:0,negative:0};
 const check=(b,msg)=>{if(!b)throw Error(msg)};
 const seq=n=>Array.from({length:n},(_,i)=>i), mod=(x,n)=>((x%n)+n)%n;
 const subs=m=>{let a=[];for(let s=m;;s=(s-1)&m){a.push(s);if(!s)return a}};
 const pop=m=>Math.round(Math.log2(subs(m).length));
 function model(k,M0,ps,seed,baseOverride,weightOverride){
  const ix=seq(ps.length), full=(1<<ps.length)-1, ids=m=>ix.filter(i=>m>>i&1);
  const R={zero:[0,0],add:(a,b)=>[mod(a[0]+b[0],k),mod(a[1]+b[1],k)],sc:(s,a)=>[mod(s*a[0],k),mod(s*a[1],k)],mul:(a,b)=>[mod(a[0]*b[0],k),mod(a[0]*b[1]+a[1]*b[0],k)]};
  const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1], sub=(a,b)=>R.add(a,R.sc(-1,b));
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  const units=seq(M0).filter(a=>gcd(a,M0)===1);
  const logs=ps.map(p=>{for(let g=2;g<p;g++){const l=new Map();let u=1;for(let j=0;!l.has(u);j++){l.set(u,j%k);u=u*g%p}if(l.size===p-1){check((p-1)%k===0,"character modulus");return l}}throw Error("primitive root")});
  const prod=m=>ids(m).reduce((a,i)=>a*ps[i],1);
  function* tuples(m,i=0,x=Array(ps.length).fill(0)){if(i===ps.length){yield x.slice();return}if(!(m>>i&1)){yield*tuples(m,i+1,x);return}for(let u=1;u<ps[i];u++){x[i]=u;yield*tuples(m,i+1,x)}x[i]=0;}
  const key=(a,x,m)=>`${a}:${ids(m).map(i=>x[i]).join(",")}`;
  const tables=Array.from({length:full+1},()=>new Map());
  const f=(a,x,m)=>{const v=tables[m].get(key(a,x,m));check(v!==undefined,"missing finite context");return v};
  const scale=(x,r)=>x.map((u,i)=>u*r%ps[i]);
  // Compatible marginals via inclusion-exclusion on supports plus zero-marginal noise.
  for(let m=0;m<=full;m++)for(let a=0;a<M0;a++)for(const x of tuples(m)){
   let v=R.zero;
   if(m===0)v=baseOverride?baseOverride(a):[mod(seed+a*a+3*a,k),mod(seed*3+a,k)];
   else{
    let noise=1;for(const i of ids(m))noise*=x[i]===1?1:x[i]===2?-1:0;
    v=R.sc(noise,[mod(seed+3*m+a,k),mod(seed+m+2*a+1,k)]);
    for(const t of subs(m))if(t&&ids(t).every(i=>x[i]===1)){
     let delta=R.zero;for(const u of subs(t)){const r=prod(u);delta=R.add(delta,R.sc((-1)**(pop(t)-pop(u)),f(a*r%M0,scale(x,r),m^t)))}
     v=R.add(v,R.sc((-1)**(pop(t)+1),delta));
    }
   }
   tables[m].set(key(a,x,m),v);
  }
  const weight=weightOverride||((a)=>[mod(a+seed,k),mod(a*a+1,k)]);
  const vector=(m,ds)=>ix.map(i=>(m>>i&1)?mod(ds[i]||0,k):0);
  function sum(m,ds,F=f){
   let v=R.zero;for(const a of units)for(const x of tuples(m)){
    let c=weight(a);for(const i of ids(m))c=R.sc(logs[i].get(x[i])-ds[i],c);
    v=R.add(v,R.mul(c,F(a,x,m)));
   }return v;
  }
  function* shifts(m,i=0,d=ix.map(()=>0)){if(i===ps.length){yield d.slice();return}for(let s=0;s<((m>>i&1)?k:1);s++){d[i]=s;yield*shifts(m,i+1,d)}}
  function distribution(){for(let m=0;m<=full;m++)for(const i of ids(full^m))for(let a=0;a<M0;a++)for(const x of tuples(m)){
   let v=f(a,x,m);for(let u=1;u<ps[i];u++){let y=x.slice();y[i]=u;v=R.add(v,f(a,y,m|(1<<i)))}
   check(eq(v,f(a*ps[i]%M0,scale(x,ps[i]),m)),"distribution");stats.distribution++;
  }}
  return {k,M0,ps,ix,full,ids,R,eq,sub,units,logs,tuples,vector,f,scale,sum,shifts,distribution};
 }
 function test(k,M0,ps,seed){
  const A=model(k,M0,ps,seed);const {ix,full,ids,R,eq,sub,logs,vector,f,scale,sum,shifts}=A;
  A.distribution();stats.models++;
  const z=ix.map(()=>0), cache=new Map();
  const val=(m,d)=>{const key=m+":"+vector(m,d).join(",");if(!cache.has(key))cache.set(key,sum(m,d));return cache.get(key)};
  for(let m=0;m<=full;m++)for(const d of shifts(m)){
   check(eq(val(m,d),val(m,z)),"arbitrary-vector invariance");stats.shiftVectors++;
   for(const i of ids(m)){
    const t=m^(1<<i), r=ps[i], shifted=vector(t,d).map((v,j)=>t>>j&1?mod(v+logs[j].get(r%ps[j]),k):0);
    const pull=sum(t,d,(a,x,s)=>f(a*r%M0,scale(x,r),s));
    check(eq(pull,val(t,shifted)),"positive translation");stats.reindex++;
    const residual=sub(pull,val(t,d));const d0=d.slice();d0[i]=0;
    check(eq(sub(val(m,d),val(m,d0)),R.sc(-d[i],residual)),"one-coordinate residual");stats.coordinateChanges++;
   }
   // Recompute local candidates after each coordinate change; exact contexts cached.
   let live=d.slice();
   while(ids(m).some(i=>live[i]!==0)){
    const options=ids(m).filter(i=>live[i]!==0).map(i=>{const t=m^(1<<i),r=ps[i];const v=vector(t,live),w=v.map((a,j)=>t>>j&1?mod(a+logs[j].get(r%ps[j]),k):0);return {i,cost:v.filter(Boolean).length+w.filter(Boolean).length,ok:eq(val(t,v),val(t,w))}});
    options.sort((a,b)=>a.cost-b.cost||a.i-b.i);const chosen=options.find(o=>o.ok);check(!!chosen,"no valid local route");const next=live.slice();next[chosen.i]=0;check(eq(val(m,live),val(m,next)),"adaptive edge");live=next;stats.adaptiveSteps++;
   }
  }
 }
 for(let seed=1;seed<=3;seed++){test(4,4,[5,13],seed);test(3,3,[7,13],seed);test(2,2,[3,5,7],seed);test(4,8,[17,41],seed)}
 const A=model(4,12,[5],1,a=>[a===1?1:0,0],a=>[a%3===1?1:3,0]);
 A.distribution();
 check(!A.eq(A.sum(1,[0]),A.sum(1,[1])),"missing congruence not detected");stats.negative++;
 // The first attempt used an even weight that annihilated the sign discrepancy.
 // Use a unit weight; this raw arbitrary-function probe need not satisfy D.
 const B=model(4,4,[5,13],1,undefined,a=>[a===1?1:0,0]), probe=(a,x)=>[a===1&&x[0]===1?1:0,0];
 const left=B.sum(1,[0,0],(a,x,m)=>probe(a*13%4,B.scale(x,13),m));
 const plus=B.sum(1,[3,0],probe),minus=B.sum(1,[1,0],probe);
 check(B.eq(left,plus)&&!B.eq(left,minus),"wrong sign not detected");stats.negative++;
 const C=model(4,4,[5,13],1,undefined,a=>[a===1?1:0,0]), delta=(a,x)=>[a===1&&x[0]===1&&x[1]===1?1:0,0];
 const zero=C.sum(3,[0,0],delta);
 for(let d=0;d<4;d++){check(C.eq(zero,C.sum(3,[d,0],delta))&&C.eq(zero,C.sum(3,[0,d],delta)),"axis probe")}
 check(!C.eq(zero,C.sum(3,[1,1],delta)),"zero-only not detected");stats.negative++;
 return {stats,missingCongruence:{zero:A.sum(1,[0]),shift:A.sum(1,[1])},wrongSign:{left,plus,minus},zeroOnly:{zero,joint:C.sum(3,[1,1],delta)}};
}
console.log(JSON.stringify(certificate(),null,2));
