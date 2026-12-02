function experiment(){
 const N=64,T=160,ds=.2,steps=Math.round(T/ds),O=.4,G=1.5,phi=(1+Math.sqrt(5))/2,band=[2,3,4,5,6,7],qProbe=[3,17];
 const w=j=>2*Math.abs(Math.sin(Math.PI*j/N)), z=()=>new Float64Array(N), sum=a=>a.reduce((s,v)=>s+v,0);
 let seed=20261202;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const phases=Array.from({length:8},()=>band.map(()=>2*Math.PI*rand()));
 const speeds=[.5,1/phi,.7,1,phi,.4+1.1*rand(),.4+1.1*rand()];
 const rev=Array.from({length:N},(_,j)=>{let k=0;for(let i=0;i<6;i++)k=2*k+((j>>i)&1);return k});
 const cs=Array.from({length:N},(_,i)=>Math.cos(2*Math.PI*i/N)),sn=Array.from({length:N},(_,i)=>Math.sin(2*Math.PI*i/N));
 function fft(a){let R=Float64Array.from(rev,j=>a[j]),I=z();for(let m=2;m<=N;m*=2){let h=m/2;for(let j=0;j<N;j+=m)for(let l=0;l<h;l++){let i=j+l,k=i+h,b=l*N/m,c=cs[b],s=-sn[b],r=c*R[k]-s*I[k],v=c*I[k]+s*R[k];R[k]=R[i]-r;I[k]=I[i]-v;R[i]+=r;I[i]+=v;}}for(let j=0;j<N;j++){R[j]/=N;I[j]/=N;}return [R,I]}
 const mag=(a,j)=>a[0][j]**2+a[1][j]**2;
 const dot=(a,b,j)=>a[0][j]*b[0][j]+a[1][j]*b[1][j];
 const high=j=>Math.min(j,N-j)>14;
 function peak(a,dq,d){let best=-1,bestf=0,tot=0;for(let b=-50;b<=50;b++){let R=0,I=0;for(let j=0;j<a.length;j++){const ang=2*Math.PI*b*j/a.length,c=Math.cos(ang),s=Math.sin(ang),v=.5-.5*Math.cos(2*Math.PI*j/(a.length-1));R+=v*(a[j][0]*c+a[j][1]*s);I+=v*(a[j][1]*c-a[j][0]*s);}let P=R*R+I*I;tot+=P;if(P>best){best=P;bestf=b*2*Math.PI/(a.length*ds);}}return {peak:bestf,share:tot?best/tot:0,freeFrequency:Math.hypot(O,d*w(dq)),rms:Math.sqrt(sum(a.map(v=>v[0]**2+v[1]**2))/a.length)}}
 function run(d,e,g,phase,dt){
  let x=z(),p=z(),y=z(),r=z(),a=z(),b=z(),dx=z(),Y=z(),stress=z(),dp=z(),dy=z(),S=z(),U=z(),F=z();
  for(let i=0;i<N;i++)for(let j=0;j<band.length;j++){let k=band[j],u=2*Math.PI*k*i/N+phase[j];x[i]+=Math.cos(u);p[i]+=w(k)*Math.sin(u);}
  let L=0,C=0;for(let i=0;i<N;i++){let v=x[(i+1)%N]-x[i];L+=.5*(p[i]**2+v*v)/N;C+=.5*O*O*g*g*v**4/N;}
  let a2=2*e/(L+Math.sqrt(L*L+4*C*e));for(let i=0;i<N;i++){x[i]*=Math.sqrt(a2);p[i]*=Math.sqrt(a2);}
  function force(){for(let i=0;i<N;i++){let j=(i+1)%N,l=(i+N-1)%N;dx[i]=x[j]-x[i];Y[i]=y[i]+g*dx[i]**2;stress[i]=dx[i]+2*O*O*g*dx[i]*Y[i];b[i]=d*d*(y[j]+y[l]-2*y[i])-O*O*Y[i];}for(let i=0;i<N;i++)a[i]=stress[i]-stress[(i+N-1)%N];}
  let drift=0,mom=0,parseval=0,fluxSum=0,fluxErr=0,branchErr=0,fh=0,fb=0,oldh=0,oldb=0,h0=0,b0=0,windows=Array.from({length:3},()=>({n:0,h:0,hfree:0,ofree:0,part:0,fluxabs:0,probes:qProbe.map(()=>[])}));
  force();
  for(let j=0;j<=steps;j++){
   let H=0,A=0,B=0,Bfree=0,J=0;
   for(let i=0;i<N;i++){let k=(i+1)%N;dp[i]=p[k]-p[i];dy[i]=y[k]-y[i];S[i]=dx[i]*Y[i];U[i]=dx[i]*dp[i];A+=.5*(p[i]**2+dx[i]**2)/N;B+=.5*(r[i]**2+d*d*dy[i]**2+O*O*Y[i]**2)/N;Bfree+=.5*(r[i]**2+d*d*dy[i]**2+O*O*y[i]**2)/N;J+=2*O*O*g*Y[i]*U[i]/N;}
   for(let i=0;i<N;i++)F[i]=S[i]-S[(i+N-1)%N];H=A+B;
   const P=fft(p),R=fft(r),X=fft(dx),D=fft(dy),Z=fft(Y),Q=fft(y),V=fft(F),W=fft(U);
   let Es=0,hi=0,hfree=0,Js=0,Jhi=0,sq=0;
   for(let k=0;k<N;k++){let E=.5*(mag(P,k)+mag(R,k)+mag(X,k)+d*d*mag(D,k)+O*O*mag(Z,k));let free=.5*(mag(P,k)+mag(R,k)+mag(X,k)+d*d*mag(D,k)+O*O*mag(Q,k));let f=2*O*O*g*(dot(P,V,k)+dot(Z,W,k));Es+=E;sq+=E*E;Js+=f;if(high(k)){hi+=E;hfree+=free;Jhi+=f;}}
   drift=Math.max(drift,Math.abs(H/e-1));mom=Math.max(mom,Math.abs(sum(p)/N));parseval=Math.max(parseval,Math.abs(Es-H)/e);fluxSum=Math.max(fluxSum,Math.abs(Js)/e);
   if(j===0){h0=hi;b0=B;if(Math.abs(H/e-1)>1e-12||h0/e>1e-20)throw Error("initial support or energy");}
   else {fh+=ds*(oldh+Jhi)/2;fb+=ds*(oldb+J)/2;fluxErr=Math.max(fluxErr,Math.abs(hi-h0-fh)/e);branchErr=Math.max(branchErr,Math.abs(B-b0-fb)/e);}
   oldh=Jhi;oldb=J;
   let t=j*ds,idx=t<40?0:t>=60&&t<100?1:t>=120&&t<160?2:-1;
   if(idx>=0){let v=windows[idx];v.n++;v.h+=hi/e;v.hfree+=hfree/e;v.ofree+=Bfree/e;v.part+=H*H/sq;v.fluxabs+=Math.abs(Jhi)/e;for(let k=0;k<qProbe.length;k++){let q=qProbe[k];v.probes[k].push([Q[0][q],Q[1][q]])}}
   if(j===steps)break;
   for(let s=0;s<Math.round(ds/dt);s++){for(let i=0;i<N;i++){p[i]+=.5*dt*a[i];r[i]+=.5*dt*b[i];x[i]+=dt*p[i];y[i]+=dt*r[i];}force();for(let i=0;i<N;i++){p[i]+=.5*dt*a[i];r[i]+=.5*dt*b[i];}}
  }
  if(drift>.003||mom>1e-10||parseval>1e-12||fluxSum>1e-11||fluxErr>.02||branchErr>.02)throw Error(JSON.stringify({d,e,g,dt,drift,mom,parseval,fluxSum,fluxErr,branchErr}));
  return {d,e,g,dt,drift,mom,parseval,fluxSum,fluxErr,branchErr,windows:windows.map(v=>({high:v.h/v.n,highFree:v.hfree/v.n,opticalFree:v.ofree/v.n,participation:v.part/v.n,absFlux:v.fluxabs/v.n,probes:v.probes.map((a,k)=>peak(a,qProbe[k],d))}))};
 }
 function stats(a){let mean=sum(a)/a.length,se=a.length>1?Math.sqrt(sum(a.map(v=>(v-mean)**2))/(a.length-1)/a.length):null;return [mean,se]}
 const all=[],refined=[],coherent=[],zero=[];
 for(let e of [.001,.15])for(let d of speeds){let rows=phases.map(phase=>run(d,e,G,phase,.025));all.push({d,e,rows,stats:rows[0].windows.map((_,i)=>Object.fromEntries(["high","highFree","opticalFree","participation","absFlux"].map(k=>[k,stats(rows.map(r=>r.windows[i][k]))])))});if(e===.15){refined.push({coarse:rows[0],fine:run(d,e,G,phases[0],.0125)});coherent.push(run(d,e,G,band.map(()=>0),.025));}}
 for(let e of [.001,.15])zero.push(run(1/phi,e,0,phases[0],.025));
 return {N,T,ds,band,qProbe,speeds,all,refined,coherent,zero};
}
console.log(JSON.stringify(experiment(),null,2));
