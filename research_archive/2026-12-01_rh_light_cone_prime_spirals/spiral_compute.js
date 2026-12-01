function experiment(){
 const N=131072,L=new Float64Array(N+1),pr=new Uint8Array(N+1);pr.fill(1,2);
 for(let p=2;p<=N;p++)if(pr[p]){for(let q=p*p;q<=N;q+=p)pr[q]=0;for(let q=p;q<=N;q*=p)L[q]=Math.log(p);}
 let seed=20261201;function rng(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 function assert(b,msg){if(!b)throw Error(msg)}
 const rows=[];let maxerr=0;
 for(const X of [1024,4096,16384,65536]){
  const u=[],a=[];for(let n=X+1;n<=2*X;n++)if(L[n]){u.push(Math.log(n/X));a.push(L[n]/Math.sqrt(n))}
  const D=a.reduce((s,v)=>s+v*v,0), A=a.reduce((s,v)=>s+v,0);
  for(const c of [.25,1,4]){
   const H=c*X/Math.log(X), w=1/(2*H), pairs=[];let raw0=1,rawH=1,var0=0;
   for(let i=0;i<u.length;i++)for(let j=i+1;j<u.length;j++){const d=u[j]-u[i],k=1-H*d;if(k<=0)break;const b=2*a[i]*a[j]*k/D;pairs.push([i,j,b]);raw0+=b;rawH+=b*Math.cos(H*d);var0+=b*b/2}
   const cuts=[-w,w,Math.log(2)-w,Math.log(2)+w];for(const v of u)cuts.push(v-w,v+w);cuts.sort((x,y)=>x-y);
   const pref=[0];for(const v of a)pref.push(pref.at(-1)+v);
   let i=0,j=0,rawcheck=0,centered=0,cross=0,cont=0;
   // exact atomic piecewise-constant norm, 3-point Gauss-Legendre for smooth continuum on each segment
   for(let k=1;k<cuts.length;k++){const lo=cuts[k-1],hi=cuts[k];if(hi<=lo)continue;const mid=(lo+hi)/2,half=(hi-lo)/2;
    while(i<u.length&&u[i]<mid-w)i++;while(j<u.length&&u[j]<=mid+w)j++;
    const m=pref[j]-pref[i];rawcheck+=(hi-lo)*m*m;
    for(const [z,g] of [[-Math.sqrt(3/5),5/9],[0,8/9],[Math.sqrt(3/5),5/9]]){const v=mid+half*z,l=Math.max(0,v-w),r=Math.min(Math.log(2),v+w),q=r>l?2*Math.sqrt(X)*Math.exp(l/2)*Math.expm1((r-l)/2):0;centered+=half*g*(m-q)**2;cross+=half*g*m*q;cont+=half*g*q*q;}
   }
   const err=Math.abs(rawcheck*H/D-raw0);maxerr=Math.max(maxerr,err);assert(err<1e-8,"atomic Gram mismatch");
   assert(Math.abs(centered*H/D-(raw0-2*cross*H/D+cont*H/D))<1e-8,"centering identity");
   const scr=[];for(let r=0;r<128;r++){const phase=u.map(()=>2*Math.PI*rng());let e=1;for(const [i,j,b] of pairs)e+=b*Math.cos(phase[i]-phase[j]);assert(e>=-1e-10,"negative Gram");scr.push(e)}
   const mean=scr.reduce((s,v)=>s+v,0)/scr.length,sd=Math.sqrt(scr.reduce((s,v)=>s+(v-mean)**2,0)/(scr.length-1));
   rows.push({X,c,n:u.length,pairs:pairs.length,raw0,rawH,centered:centered*H/D,scrMean:mean,scrSD:sd,exactScrSD:Math.sqrt(var0),cross:cross*H/D,cont:cont*H/D});
  }
 }
 const psi=new Float64Array(N+1);for(let n=1;n<=N;n++)psi[n]=psi[n-1]+L[n];
 const W=x=>(psi[Math.floor(x)]-x)/Math.sqrt(x), phi=(1+Math.sqrt(5))/2;
 const dilation=[];for(const lambda of [4,phi**4,8]){let ss=0,ds=0,ww=0,old=null;for(let j=0;j<2048;j++){const x=1024*Math.exp(j*Math.log(16)/2047),v=(W(lambda*x)-Math.sqrt(lambda)*W(x))/Math.sqrt(1+lambda);ss+=v*v;ww+=W(x)**2;if(old!==null)ds+=(v-old)**2;old=v}dilation.push({lambda,rms:Math.sqrt(ss/2048),deltaRMS:Math.sqrt(ds/2047),baseRMS:Math.sqrt(ww/2048),logStep:Math.log(16)/2047})}
 return {rows,dilation,maxerr,seed:20261201,replicates:128};
}
console.log(JSON.stringify(experiment(),null,2));
