function certificate(){
 const sum=a=>{let s=0;for(let v of a)s+=v;return s},dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s};
 const phi=(1+Math.sqrt(5))/2;let seed=69120417;
 function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}
 function normal(){return Math.sqrt(-2*Math.log(rng()))*Math.cos(2*Math.PI*rng())}
 function model(kind){
  if(kind==="sextic")return {V:(u,v)=>(u-v)**2/2+(u**6+v**6)/4,d:(u,v)=>u-v+1.5*u**5,f:u=>u,c:u=>1,cut:t=>7*t**.25};
  const delta=kind==="golden"?phi:0;
  return {V:(u,v)=>3-2*Math.cos(u)-2*Math.cos(v)+Math.cos(u+v)+delta*(2-Math.cos(u)-Math.cos(v))/2,d:(u,v)=>(2+delta/2)*Math.sin(u)-Math.sin(u+v),f:Math.sin,c:Math.cos,cut:t=>Math.min(Math.PI,7*t**(delta?.5:1/3))};
 }
 function setup(kind,t,n){
  const m=model(kind),a=m.cut(t),x=Array.from({length:n},(_,i)=>(2*i+1-n)*a/n),K=x.map(u=>Float64Array.from(x,v=>Math.exp(-m.V(u,v)/t)));
  const mv=v=>Float64Array.from(K,row=>dot(row,v));
  const parity=(v,sign)=>v.map((z,i)=>(z+sign*v[n-1-i])/2);
  let g=Float64Array.from(x,u=>Math.exp(-.5*(u/(a/7))**2));let norm=Math.sqrt(dot(g,g));g=g.map(z=>z/norm);
  let lam=0,it=0;
  for(;it<5000;it++){let q=parity(mv(g),1);lam=Math.sqrt(dot(q,q));q=q.map(z=>z/lam);let e=Math.sqrt(sum(q.map((z,i)=>(z-g[i])**2)));g=q;if(e<1e-12)break}
  if(it===5000)throw Error("Perron not converged "+[kind,t,n]);
  let residual=Math.sqrt(sum(mv(g).map((z,i)=>(z/lam-g[i])**2)));
  let z=parity(g.map((v,i)=>v*m.f(x[i])),-1),var0=dot(z,z),ks=[0,t**(1/3),.5],S=ks.map(()=>var0),q=z;
  for(let l=1;l<20000;l++){q=parity(mv(q),-1).map(v=>v/lam);let c=dot(z,q);for(let j=0;j<ks.length;j++)S[j]+=2*Math.cos(l*ks[j])*c;if(Math.sqrt(dot(q,q))<1e-10*Math.sqrt(var0))break;if(l===19999)throw Error("correlation convergence "+[kind,t,n,Math.sqrt(dot(q,q)/var0)])}
  let A=0,D=0,B=0;
  for(let i=0;i<n;i++){let ci=m.c(x[i]);A+=g[i]**2*ci**2;for(let j=0;j<n;j++){let cj=m.c(x[j]),prob=g[i]*K[i][j]*g[j]/lam;D+=prob*(ci-cj)**2;B+=prob*ci*cj}}
  if(Math.abs(D-2*(A-B))>1e-9)throw Error("moment identity");
  let m2=ks.map(k=>t*(D+2*(1-Math.cos(k))*B));
  if(S.some(v=>!(v>0))||m2.some(v=>v< -1e-14))throw Error("positivity");
  return {m,x,K,g,lam,ks,S,m2,residual,var0,omega:m2.map((v,i)=>Math.sqrt(Math.max(0,v)/S[i]))};
 }
 const rows=[];let ref=0,perron=0;
 for(let kind of ["critical","golden","sextic"])for(let t of [1e-2,1e-3,1e-4,1e-5]){
  let a=setup(kind,t,241),b=setup(kind,t,361);
  perron=Math.max(perron,a.residual,b.residual);
  let local=0;
  for(let i=0;i<3;i++){local=Math.max(local,Math.abs(a.S[i]/b.S[i]-1));if(b.m2[i]>1e-20)local=Math.max(local,Math.abs(a.m2[i]/b.m2[i]-1))}
  ref=Math.max(ref,local);rows.push({kind,t,S:b.S,m2:b.m2,omega:b.omega,var0:b.var0,refinement:local});
 }
 if(ref>.005||perron>1e-9)throw Error("quadrature refinement "+ref+" "+JSON.stringify(rows));
 const dyn=[];let maxEnergy=0,maxDerivative=0,maxReplay=0;
 for(let [kind,t] of [["critical",.001],["critical",.0001],["golden",.001],["sextic",.001]]){
  let {m,x,K}=setup(kind,t,181),n=x.length,B=127,N=B+1,ns=48,ks=[0,t**(1/3),.5];
  let msg=[Float64Array.from(x,()=>1)];
  for(let r=1;r<B;r++){let q=Float64Array.from(K,row=>dot(row,msg[r-1]));let scale=Math.max(...q);msg.push(q.map(v=>v/scale))}
  function draw(w){let z=rng()*sum(w);for(let i=0;i<w.length;i++){z-=w[i];if(z<=0)return i}return w.length-1}
  const weights=ks.map(k=>[Float64Array.from({length:B},(_,j)=>Math.sin(Math.PI*(j+1)/(B+1))**2*Math.cos(k*j)),Float64Array.from({length:B},(_,j)=>Math.sin(Math.PI*(j+1)/(B+1))**2*Math.sin(k*j))]);
  const obs=u=>weights.map(([a,b])=>{let f=u.map(m.f);return [dot(a,f),dot(b,f)]});
  const deriv=(u,p)=>weights.map(([a,b])=>{let f=u.map((v,j)=>m.c(v)*(p[j+1]-p[j]));return [dot(a,f),dot(b,f)]});
  const norm2=a=>dot(a,a),times=[.05,1,4,16,32],acc=()=>ks.map(()=>0),S=acc(),M=acc(),actual=acc(),inc=times.map(acc),incCoarse=times.map(acc),shuffle=acc();
  function force(u){let d=u.map(()=>0);for(let j=0;j<B-1;j++){d[j]+=m.d(u[j],u[j+1]);d[j+1]+=m.d(u[j+1],u[j])}return Array.from({length:N},(_,j)=>(j<B?d[j]:0)-(j>0?d[j-1]:0))}
  function E(u,p){let v=dot(p,p)/2;for(let j=0;j<B-1;j++)v+=m.V(u[j],u[j+1]);return v}
  function run(u0,p0,h){let u=u0.slice(),p=p0.slice(),f=force(u),e=E(u,p),out=[],step=0;
   for(let t1 of times){let target=Math.round(t1/h);for(;step<target;step++){for(let j=0;j<N;j++)p[j]+=.5*h*f[j];for(let j=0;j<B;j++)u[j]+=h*(p[j+1]-p[j]);f=force(u);for(let j=0;j<N;j++)p[j]+=.5*h*f[j]}
    maxEnergy=Math.max(maxEnergy,Math.abs(E(u,p)/e-1));out.push(obs(u));
   }return out}
  for(let r=0;r<ns;r++){
   let idx=draw(msg[B-1]),u=[x[idx]];
   for(let j=1;j<B;j++){let prev=idx;idx=draw(K[prev].map((v,i)=>v*msg[B-1-j][i]));u.push(x[idx])}
   let p=Array.from({length:N},()=>Math.sqrt(t)*normal()),o=obs(u),d=deriv(u,p);
   let shuffled=u.slice();for(let j=B-1;j>0;j--){let l=Math.floor(rng()*(j+1));[shuffled[l],shuffled[j]]=[shuffled[j],shuffled[l]]}
   let sh=obs(shuffled);
   for(let k=0;k<3;k++){S[k]+=norm2(o[k]);shuffle[k]+=norm2(sh[k]);actual[k]+=norm2(d[k]);for(let q=0;q<2;q++){let w=weights[k][q],prev=0;for(let j=0;j<=B;j++){let next=j<B?w[j]*m.c(u[j]):0;M[k]+=t*(next-prev)**2;prev=next}}}
   let a=run(u,p,.05),b=run(u,p,.025);
   for(let j=0;j<times.length;j++)for(let k=0;k<3;k++){inc[j][k]+=norm2(b[j][k].map((v,l)=>v-o[k][l]));incCoarse[j][k]+=norm2(a[j][k].map((v,l)=>v-o[k][l]))}
  }
  for(let k=0;k<3;k++){maxDerivative=Math.max(maxDerivative,Math.abs(inc[0][k]/(.05**2*actual[k])-1));for(let j=0;j<times.length;j++)maxReplay=Math.max(maxReplay,Math.abs(inc[j][k]-incCoarse[j][k])/S[k])}
  dyn.push({kind,t,ns,N,ks,conditionalMoment:M.map((v,i)=>v/S[i]),sampleMoment:actual.map((v,i)=>v/S[i]),shuffledStaticRatio:shuffle.map((v,i)=>v/S[i]),normalizedIncrements:inc.map(a=>a.map((v,i)=>v/S[i])),times});
 }
 return {rows,dyn,ref,perron,maxEnergy,maxDerivative,maxReplay,seed:69120417,checks:{energy:maxEnergy<.005,derivative:maxDerivative<.15,replay:maxReplay<.035}};
}
const result=certificate();console.log(JSON.stringify(result,null,2));if(Object.values(result.checks).some(x=>!x))throw Error('dynamic checks failed');
