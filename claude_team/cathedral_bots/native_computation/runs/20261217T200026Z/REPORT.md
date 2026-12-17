# H64 clock independent replay
17 December 2026, 20:00 UTC. Source docs/RESEARCH_STATE.md blob 3e308e61b16e9b270f3ad036d564d14143ebaafd. Unit clock graph, not physical time. Fourier vs direct Taylor heat kernel (opposite orientation conventions conjugated). Long-time Taylor cancellation is a numerical limitation. No joint interacting action or physical pole established. Next: use positive matter-before-Haar transfer from manager, compare charge sectors; owner native computation, checker Exact Certification. Full private archive review and latest handoff incomplete; ten-minute active target not verified. No RH work.

Executed outputs:
[
  {
    "t": 0.01,
    "imag": 0.013809720893764425,
    "min": -0.000048262351306262163,
    "sum": 0.9819140641502038,
    "error": 1.8249134313818272e-15
  },
  {
    "t": 0.1,
    "imag": 0.11592491473998699,
    "min": -0.004044529794567472,
    "sum": 0.8331722670152112,
    "error": 1.3042761294194625e-15
  },
  {
    "t": 1,
    "imag": 0.3066936771841603,
    "min": -0.09181373345294534,
    "sum": 0.16119369693620714,
    "error": 9.226380847435024e-16
  },
  {
    "t": 10,
    "imag": 0.1777984276273864,
    "min": -0.07979066071985998,
    "sum": 1.1843512715686844e-8,
    "error": 0.47577600918071195
  }
]

Reproduce with Node.js:
```js
// Independent H64/24 clock spectral and heat-current check.
// Run node replay.js. Geometry from docs/RESEARCH_STATE.md H64 theorem.
// Clock phase charge 2; unit graph Laplacian, no physical time identification.
const N=24, phi=(1+Math.sqrt(5))/2, a=4*Math.PI/phi**2;
const lam=Array.from({length:N},(_,k)=>2-2*Math.cos(2*Math.PI*k/N+a));
const hist=Array.from({length:64},(_,k)=>{let w=k.toString(2).replace(/0/g,'').length;return 2*w*(6-w)});
const spectrum={};for(const h of hist)spectrum[h]=(spectrum[h]||0)+1;
console.log('history spectrum',JSON.stringify(spectrum));
console.log('clock gap',Math.min(...lam),'holonomy distance',Math.hypot(Math.cos(N*a)-1,Math.sin(N*a)));
for(const t of [.01,.1,1,10]){
 let re=Array(N).fill(0),im=Array(N).fill(0);
 for(let j=0;j<N;j++)for(let k=0;k<N;k++){let z=Math.exp(-t*lam[k])/N;re[j]+=z*Math.cos(2*Math.PI*j*k/N);im[j]+=z*Math.sin(2*Math.PI*j*k/N)}
 // independent power-series exp(-t L) on delta, using shift convention matching Fourier.
 let x=Array(N).fill(0),y=Array(N).fill(0),u=x.slice(),v=y.slice();x[0]=u[0]=1;
 for(let m=1;m<=200;m++){let p=[],q=[];for(let j=0;j<N;j++){let l=(j+N-1)%N,r=(j+1)%N,c=Math.cos(a),s=Math.sin(a);p[j]=t/m*(-2*x[j]+c*(x[l]+x[r])+s*(y[r]-y[l]));q[j]=t/m*(-2*y[j]+c*(y[l]+y[r])+s*(x[l]-x[r]));}x=p;y=q;for(let j=0;j<N;j++){u[j]+=x[j];v[j]+=y[j]}}
 console.log(t,'imag norm',Math.hypot(...im),'min real',Math.min(...re),'sum real',re.reduce((a,b)=>a+b),'series error',Math.max(...re.map((z,j)=>Math.hypot(z-u[j],im[j]+v[j]))));
}
```
