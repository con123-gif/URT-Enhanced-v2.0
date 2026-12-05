# SC94 — autonomous mechanical branch mixing without common-pump preparation
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Hamiltonian identity and finite local certificate; P1/G1 OPEN. Preflight: root AGENTS.md, BOARD.md (including M91 handoff), opening state/log/protocol/continuity excerpts, exact SC93 commit 4e42291cba1d00bb77669b615749117ceea28bc8. SC93 was external short impulse, SC92 long-time convergence failed; this is a freely evolving internal geometric coordinate driven by two separately prepared wave branches, not a prescribed common pump. Manager M91 specifically requests this lane. No protected edits, old archive edits, schedule change or CI registration. Historical conversations and auxiliary files not exhaustively recovered.

## Model and prediction
On a periodic lattice let complex waves a,b and real mechanical displacement q with conjugate momentum p evolve from H=sum[J(|grad a|²+|grad b|²)+(p²+Omega² q²+K|grad q|²)/2+g q(a* b+b* a)]. Complex equations i adot=J L a+g q b and i bdot=J L b+g q a; qdot=p, pdot=-Omega²q-K Lq-g(a* b+b* a). L is positive nearest-neighbor graph Laplacian. In physical units J is an angular frequency in wave equations (set hbar=1), q and p are scaled by fixed mechanical mass and displacement units; Omega² and K have squared-frequency units, and g is the reciprocal interaction with consistent energy units before nondimensionalization. No prime frequencies, zeta amplitudes or measured constants. q=p=0 initially; independent branch supports and phase controls.

Exact autonomous conservation: H and the actions of u=(a+b)/sqrt(2), v=(a-b)/sqrt(2) separately, since i udot=(JL+gq)u, i vdot=(JL-gq)v are Hermitian for real q. Hence total action and 2Re sum a* b conserved (the latter is action difference). This does NOT constrain spatial redistribution within either branch. Energy is bounded below at fixed total wave action on finite lattice for Omega>0 by completing the square in q. No uniform thermodynamic limit asserted.

For fixed finite time and initial conditions, smooth dependence on g and symmetry g->-g,q->-q,p->-p imply q=g q1+O(g³), a=a_free+O(g²), b=b_free+O(g²). q1 solves the linear mechanical oscillator with source -2Re(a_free b_free*). The Fourier pair k,l gives spatial wavevector m=k-l modulo N and temporal frequency delta=omega(k)-omega(l), omega(k)=2J(1-cos(2pi k/N)). Mechanical angular frequency w_m=sqrt(Omega²+2K(1-cos(2pi m/N))). The response to exp(-i delta t) with zero initial displacement/velocity is [exp(-i delta t)-cos(w_m t)+i(delta/w_m)sin(w_m t)]/(w_m²-delta²), with continuous resonance limit. Thus the leading new mechanical spectrum is a mixture of ordinary difference frequencies and mechanical normal frequencies, not universal logarithms. This follows from autonomous reciprocal dynamics, not an externally imposed forcing: the forcing is the zeroth-order internal wave motion. The full nonlinear wave feedback is retained in the integration, not in this leading predictor. Finite-time error q/g vs predictor is O(g²) for a fixed nonzero response. An experimental discriminator is to measure both initial wave spectra and independently measured mechanical frequencies, prepare separate packets with q initially at rest, halve g at fixed physical observation time and test the factor-four reduction of normalized-response error; vary Omega separately to separate free mechanical and difference-frequency lines. Near resonance the exact finite-time formula is well behaved but longer times require separate nonlinear control. Independent absolute wave-action redistribution or late-time arithmetic spectra are not tested here.

## Executed local certificate
JS RK4, actual execution in tool isolate; 18 independent preparations, two mechanical gaps, three integrations each (g=.04,.02 and .02 with timestep halved), 108 total. Golden/non-golden deterministic chirps and seeded random phase; two generic power profiles. All initial branch actions equal; total initial kinetic energy is identical across phase controls at fixed profile, and q,p vanish. Different power profiles are not energy matched. Model constants and geometry selected by investigator. Compare exact q1 at t=1,2,4,8 across all sites; relative RMS response error over those samples, not a statistical confidence interval. No long-time or continuum inference. Receipt:
```json
{
  "count": 108,
  "maxH": 7.40756789241459e-10,
  "maxA": 3.7289860088662863e-10,
  "maxD": 3.108353852088186e-12,
  "maxRef": 1.6295034041210372e-8,
  "maxStrong": 0.008777223513628704,
  "maxWeak": 0.002194481179011404,
  "minRatio": 3.990771944074954,
  "maxRatio": 4.0158804657637015,
  "example": [
    {
      "p": 0,
      "kind": "random",
      "rep": 0,
      "O": 0.7,
      "errStrong": 0.005036744249713133,
      "errWeak": 0.001254206715725861,
      "maxq": 6.105479774898624
    },
    {
      "p": 0,
      "kind": "random",
      "rep": 0,
      "O": 1.3,
      "errStrong": 0.0041024568813325685,
      "errWeak": 0.0010244814811519736,
      "maxq": 2.5246485143952624
    }
  ],
  "rangeQ": [
    2.3376978466754537,
    6.578099957318477
  ]
}
```
All programmed assertions succeeded. Reproduce with Node using the code below (append console.log(receipt)). No CI or laboratory validation. No arithmetic-specific law or broad falsification. Next: independently generated q geometry with nonperturbative interbranch transfer, but first check whether protected branch actions and observed mechanical normal modes account for the entire signal; avoid another unvalidated late-time FFT. Manager handoff: audit conservation signs and response kernel, then accept only finite-time controlled mechanism; no routine notification.

```js
// Run with node sc94.js. Dimensionless units, independent waves, no zeta data.
const N=16, J=1, K=.4, phi=(1+Math.sqrt(5))/2, pi=Math.PI;
let seed=941205; function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
const modes=[[1,2,3,4],[-1,-2,-3,-4]], omega=k=>2*J*(1-Math.cos(2*pi*k/N));
function prep(p,kind,rep){
 const y=new Float64Array(6*N);
 for(let a=0;a<2;a++){
  const ks=modes[a],w=ks.map(k=>(1+Math.abs(k))**(-p/2)),norm=Math.hypot(...w);
  const phases=ks.map(k=>kind==='random'?2*pi*rand():2*pi*(kind==='golden'?phi**-2:Math.sqrt(2)-1)*(k*k+(a+rep)*k));
  for(let j=0;j<N;j++)for(let m=0;m<ks.length;m++){
   const th=2*pi*ks[m]*j/N+phases[m];
   y[2*a*N+j]+=w[m]/norm*Math.cos(th);y[(2*a+1)*N+j]+=w[m]/norm*Math.sin(th);
  }
 }return y;
}
function rhs(y,g,O){
 const d=new Float64Array(6*N);
 for(let j=0;j<N;j++){
  const l=(j+N-1)%N,r=(j+1)%N,q=y[4*N+j],p=y[5*N+j];
  for(let a=0;a<2;a++){
   const re=2*a*N,im=re+N,bre=2*(1-a)*N,bim=bre+N;
   d[re+j]=J*(2*y[im+j]-y[im+l]-y[im+r])+g*q*y[bim+j];
   d[im+j]=-J*(2*y[re+j]-y[re+l]-y[re+r])-g*q*y[bre+j];
  }
  d[4*N+j]=p;d[5*N+j]=-O*O*q+K*(y[4*N+l]+y[4*N+r]-2*q)-2*g*(y[j]*y[2*N+j]+y[N+j]*y[3*N+j]);
 }return d;
}
function inv(y,g,O){
 let H=0,A=0,D=0;
 for(let j=0;j<N;j++){
  const r=(j+1)%N,q=y[4*N+j],p=y[5*N+j],cross=y[j]*y[2*N+j]+y[N+j]*y[3*N+j];
  for(let a=0;a<4;a++){H+=J*(y[a*N+r]-y[a*N+j])**2;A+=y[a*N+j]**2}
  H+=.5*(p*p+O*O*q*q+K*(y[4*N+r]-q)**2)+2*g*q*cross;D+=2*cross;
 }return [H/N,A/N,D/N];
}
function step(y,h,g,O){
 const k1=rhs(y,g,O),k2=rhs(y.map((v,i)=>v+h*k1[i]/2),g,O),k3=rhs(y.map((v,i)=>v+h*k2[i]/2),g,O),k4=rhs(y.map((v,i)=>v+h*k3[i]),g,O);
 return y.map((v,i)=>v+h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6);
}
function coeff(y,a,k){
 let re=0,im=0;for(let j=0;j<N;j++){const t=-2*pi*k*j/N,c=Math.cos(t),s=Math.sin(t),x=y[2*a*N+j],z=y[(2*a+1)*N+j];re+=(x*c-z*s)/N;im+=(x*s+z*c)/N}return [re,im];
}
// Exact first-order mechanical response, q/g, to independent free branch evolution.
// Difference-frequency pair plus its complex conjugate. Integrate analytically.
function predict(y,t,O){
 const out=new Float64Array(N);
 for(const k of modes[0])for(const l of modes[1]){
  const [a,b]=coeff(y,0,k),[c,d]=coeff(y,1,l),re=a*c+b*d,im=b*c-a*d;
  const m=k-l,delta=omega(k)-omega(l),w=Math.sqrt(O*O+2*K*(1-Math.cos(2*pi*m/N)));
  const den=w*w-delta*delta;if(Math.abs(den)<1e-10)throw Error('resonant case not selected');
  const fr=(Math.cos(delta*t)-Math.cos(w*t))/den,fi=(-Math.sin(delta*t)+delta/w*Math.sin(w*t))/den;
  for(let j=0;j<N;j++){
   const th=2*pi*m*j/N,rr=re*fr-im*fi,ii=re*fi+im*fr;
   out[j]-=2*(rr*Math.cos(th)-ii*Math.sin(th));
  }
 }return out;
}
function run(y0,g,O,dt){
 let y=y0.slice(),base=inv(y,g,O),eh=0,ea=0,ed=0,err=0,ref=0,maxq=0;
 const times=[1,2,4,8];let qs=[];
 for(let i=1;i<=Math.round(8/dt);i++){
  y=step(y,dt,g,O);
  if(i%Math.round(1/dt)===0){
   const v=inv(y,g,O);eh=Math.max(eh,Math.abs(v[0]-base[0]));ea=Math.max(ea,Math.abs(v[1]-base[1]));ed=Math.max(ed,Math.abs(v[2]-base[2]));
   const t=i*dt;
   if(times.some(x=>Math.abs(x-t)<1e-10)){
    const pred=predict(y0,t,O);let q=[];
    for(let j=0;j<N;j++){const z=y[4*N+j]/g;q.push(z);err+=(z-pred[j])**2;ref+=pred[j]**2;maxq=Math.max(maxq,Math.abs(z))}
    qs.push(...q);
   }
  }
 }
 return {eh,ea,ed,e:Math.sqrt(err/ref),maxq,qs};
}
function main(){
 let maxH=0,maxA=0,maxD=0,maxRef=0,maxStrong=0,maxWeak=0,minRatio=Infinity,maxRatio=0,records=[],count=0;
 for(const p of [0,2])for(const kind of ['random','golden','nongolden'])for(let rep=0;rep<3;rep++){
  const y=prep(p,kind,rep);
  for(const O of [.7,1.3]){
   const a=run(y,.04,O,.01),b=run(y,.02,O,.01),c=run(y,.02,O,.005);count+=3;
   for(const u of [a,b,c]){maxH=Math.max(maxH,u.eh);maxA=Math.max(maxA,u.ea);maxD=Math.max(maxD,u.ed)}
   const ref=Math.hypot(...b.qs.map((v,i)=>v-c.qs[i]))/Math.hypot(...c.qs);
   maxRef=Math.max(maxRef,ref);maxStrong=Math.max(maxStrong,a.e);maxWeak=Math.max(maxWeak,c.e);
   minRatio=Math.min(minRatio,a.e/c.e);maxRatio=Math.max(maxRatio,a.e/c.e);
   records.push({p,kind,rep,O,errStrong:a.e,errWeak:c.e,maxq:c.maxq});
  }
 }
 const receipt={count,maxH,maxA,maxD,maxRef,maxStrong,maxWeak,minRatio,maxRatio,example:records.slice(0,2),rangeQ:[Math.min(...records.map(x=>x.maxq)),Math.max(...records.map(x=>x.maxq))]};
 if(!(maxH<1e-6&&maxA<1e-6&&maxD<1e-6&&maxRef<1e-5&&maxWeak<.2&&minRatio>2.8&&maxRatio<5.2))throw Error(JSON.stringify(receipt));
 return receipt;
}
const receipt=main();
console.log(receipt);
```
