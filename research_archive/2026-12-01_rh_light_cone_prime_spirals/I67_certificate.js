// P-I67: run with node I67_certificate.js (also executed in JS tool runtime).
function experiment(){
 const pi=Math.PI,phi=(1+Math.sqrt(5))/2;let seed=671204;
 const rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
 const check=(b,msg)=>{if(!b)throw Error(msg)};
 const cases=[["critical",4],["uniform",5],["generic-helix",2],["golden-pitch-control",4*Math.cos(pi/phi**2)],["random-coupling-ratio",4*rand()]];
 function ground(N,j){let best=Infinity,q=0;for(let l=0;l<N;l++){const a=2*pi*l/N,e=-j*Math.cos(a)+Math.cos(2*a);if(e<best){best=e;q=a}}return [q,best]}
 function omega2(q,k,j){return 2*j*Math.cos(q)*(1-Math.cos(k))-2*Math.cos(2*q)*(1-Math.cos(2*k))}
 function energy(a,j){let e=0;for(let l=0;l<a.length;l++)e+=-j*Math.cos(a[(l+1)%a.length]-a[l])+Math.cos(a[(l+2)%a.length]-a[l]);return e}
 let counts=[],spec=0,fd=0,maxFD=0,groundTrials=0;
 for(const [label,j] of cases){
  for(const N of [32,64,128]){const [q,best]=ground(N,j),base=Array.from({length:N},(_,l)=>q*l);check(Math.abs(energy(base,j)/N-best)<1e-12,"ground");
   for(let r=0;r<20;r++){let a=base.map(x=>x+(rand()-.5)*2);check(energy(a,j)/N>=best-1e-11,"trial below Fourier bound");groundTrials++}
   for(const m of [1,2,3,Math.floor(N/4),N/2]){let v=base.map((_,l)=>Math.cos(2*pi*m*l/N)),norm=v.reduce((s,x)=>s+x*x,0),h=.001;
    let pred=omega2(q,2*pi*m/N,j),num=(energy(base.map((x,l)=>x+h*v[l]),j)+energy(base.map((x,l)=>x-h*v[l]),j)-2*energy(base,j))/(h*h*norm);
    maxFD=Math.max(maxFD,Math.abs(num-pred));check(pred>=-1e-10&&Math.abs(num-pred)<.0001,"Hessian");fd++}
  }
  const N=262144,[q]=ground(N,j),ws=[.002,.004,.008,.016],n=ws.map(()=>0);
  for(let m=1;m<N;m++){let a=omega2(q,2*pi*m/N,j);check(a>=-1e-10,"negative ground Hessian");for(let t=0;t<ws.length;t++)if(a<=ws[t]**2)n[t]++;spec++}
  const qinf=j<4?Math.acos(j/4):0,c2=j<4?4*Math.sin(qinf)**2:j-4;
  const ratios=n.map((x,i)=>x/N/(label==="critical"?Math.sqrt(ws[i])/pi:ws[i]/(pi*Math.sqrt(c2))));
  check(Math.abs(ratios[0]-1)<.04,"low frequency asymptotic");
  counts.push({label,j,q,ws,n,ratios});
 }
 function eig(A){let n=A.length;for(let it=0;it<100*n*n;it++){let p=0,q=1,b=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>b){b=Math.abs(A[i][j]);p=i;q=j}if(b<1e-12)return A.map((r,i)=>r[i]).sort((a,b)=>a-b);
 let t=.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),c=Math.cos(t),s=Math.sin(t),a=A[p][p],d=A[q][q],e=A[p][q];
 for(let i=0;i<n;i++)if(i!==p&&i!==q){let x=A[i][p],y=A[i][q];A[i][p]=A[p][i]=c*x-s*y;A[i][q]=A[q][i]=s*x+c*y}
 A[p][p]=c*c*a-2*c*s*e+s*s*d;A[q][q]=s*s*a+2*c*s*e+c*c*d;A[p][q]=A[q][p]=0;
 }throw Error("Jacobi iteration limit")}
 let randomChecks=0,maxBracket=0;
 for(const N of [16,32,64])for(const kind of ["flat","golden","power","random"]){let w=Array.from({length:N},(_,l)=>.5+(kind==="flat"?.5:kind==="golden"?((l+.5)/phi)%1:kind==="power"?rand()**2:rand()));let A=Array.from({length:N},()=>Array(N).fill(0));for(let j=0;j<N;j++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)A[(j+a)%N][(j+b)%N]+=w[j]*[1,-2,1][a]*[1,-2,1][b];
  let es=eig(A),base=Array.from({length:N},(_,m)=>4*(1-Math.cos(2*pi*m/N))**2).sort((a,b)=>a-b);for(let i=0;i<N;i++){let lo=Math.min(...w)*base[i],hi=Math.max(...w)*base[i];maxBracket=Math.max(maxBracket,lo-es[i],es[i]-hi);check(es[i]>=lo-1e-9&&es[i]<=hi+1e-9,"minmax");randomChecks++}
 }
 let traj=0,maxEnergy=0,maxMomentum=0,maxLinear=0;
 for(const [label,j] of cases)for(const N of [24,48])for(const m of [2,3]){
  let [q]=ground(N,j),base=Array.from({length:N},(_,l)=>q*l),mode=base.map((_,l)=>Math.cos(2*pi*m*l/N)),norm=mode.reduce((s,x)=>s+x*x,0),om=Math.sqrt(omega2(q,2*pi*m/N,j));check(om>0,"mode");
  function acc(a){return a.map((x,l)=>j*(Math.sin(a[(l+1)%N]-x)-Math.sin(x-a[(l+N-1)%N]))-(Math.sin(a[(l+2)%N]-x)-Math.sin(x-a[(l+N-2)%N])))}
  for(const steps of [2048,4096]){let amp=1e-4,dt=2*pi/(om*steps),a=base.map((x,l)=>x+amp*mode[l]),p=Array(N).fill(0),E=energy(a,j),ex=0;
   for(let t=0;t<=steps;t++){if(t%32===0){let e=energy(a,j)+p.reduce((s,x)=>s+x*x/2,0),pr=p.reduce((s,x)=>s+x,0),proj=a.reduce((s,x,l)=>s+(x-base[l])*mode[l],0)/norm/amp;
     maxEnergy=Math.max(maxEnergy,Math.abs(e-E));maxMomentum=Math.max(maxMomentum,Math.abs(pr));ex=Math.max(ex,Math.abs(proj-Math.cos(2*pi*t/steps)))}
    if(t===steps)break;let f=acc(a);p=p.map((x,l)=>x+dt*f[l]/2);a=a.map((x,l)=>x+dt*p[l]);f=acc(a);p=p.map((x,l)=>x+dt*f[l]/2);
   }
   check(ex<.01,"nonlinear response "+label+" "+N+" "+m+" "+ex);maxLinear=Math.max(maxLinear,ex);traj++;
  }
 }
 check(maxEnergy<1e-8&&maxMomentum<1e-9,"conservation");
 return {cases,counts,spec,fd,maxFD,groundTrials,randomChecks,maxBracket,traj,maxEnergy,maxMomentum,maxLinear};
}
console.log(JSON.stringify(experiment(),null,2));
