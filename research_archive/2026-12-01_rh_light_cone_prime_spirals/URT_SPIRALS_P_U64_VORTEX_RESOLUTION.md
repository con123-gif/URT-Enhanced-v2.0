# P-U64 — vortex worldline resolution and seed control
2026-12-04. P1 OPEN; independent physics lane. Manager handoff from M71 board ac611aa6, U63 blob 815d05baa0ebcb2ca8a53277b1cbd32147c71409. Read AGENTS a45bff80, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd. No changes to Cathedral gates, existing records, schedules or other lanes.

Hypothesis: reciprocal screened waves generate longer-lived topological components than conventional wave dynamics, independently of arithmetic or golden input. Follow U63 exactly (same dimensionless Hamiltonian, physical box L=24, T=4, random smooth broadband phases and initial uniform density). Separate time refinement at fixed 48 grid, independent seed 29, and finer spatial grid at dt=.0125. Screen/local initial Hamiltonians matched at uniform density; free/repulsive energy not matched. No zeta or golden inputs. Space-time oriented face winding has exact lattice Bianchi identity by edge cancellation; dual connected components with branching excluded. Long1/long2 are shares of spatial vortex-face observations on simple components whose time spans exceed one/two units, not lifetimes of individual vortices. Added fraction on final-boundary components and fractions on closed long components (not an unbiased survival estimator). No new matching heuristic. Reuse U63 code with appended diagnostics. Numerical assertions for norm, energy, neutrality, Bianchi and graph accounting executed in JS sandbox, not registered CI.

## Results
```json
[
  {
    "N": 48,
    "dx": 0.5,
    "dt": 0.0125,
    "seed": 17,
    "mode": "screen",
    "e0": -104.39905161372143,
    "err": 0.000013324115373716497,
    "nerr": 7.105427357601002e-15,
    "meanPairs": 3.146875,
    "branches": 0,
    "active": 2205,
    "components": 10,
    "simple": 8,
    "simpleFrac": 1,
    "long1": 0.8838133068520357,
    "long2": 0.47368421052631576,
    "censored": 2,
    "censoredObs": 0.47368421052631576,
    "closedLong1": 0.41012909632572,
    "closedLong2": 0
  },
  {
    "N": 48,
    "dx": 0.5,
    "dt": 0.0125,
    "seed": 17,
    "mode": "local",
    "e0": -104.39905161372143,
    "err": 0.000011609043475117412,
    "nerr": 1.736882242969134e-14,
    "meanPairs": 14.365625,
    "branches": 0,
    "active": 9950,
    "components": 37,
    "simple": 36,
    "simpleFrac": 1,
    "long1": 0.8949314770502501,
    "long2": 0.70458994996737,
    "censored": 22,
    "censoredObs": 0.7354796606482489,
    "closedLong1": 0.22579943441374808,
    "closedLong2": 0.13530563410920166
  },
  {
    "N": 48,
    "dx": 0.5,
    "dt": 0.0125,
    "seed": 17,
    "mode": "free",
    "e0": 207.6009483862824,
    "err": 1.6370379866496403e-8,
    "nerr": 1.2434497875801753e-14,
    "meanPairs": 8.38125,
    "branches": 0,
    "active": 5778,
    "components": 21,
    "simple": 21,
    "simpleFrac": 1,
    "long1": 0.8687546607009694,
    "long2": 0.7494407158836689,
    "censored": 13,
    "censoredObs": 0.9123788217747949,
    "closedLong1": 0,
    "closedLong2": 0
  },
  {
    "N": 48,
    "dx": 0.5,
    "dt": 0.025,
    "seed": 29,
    "mode": "screen",
    "e0": -19.299734163542887,
    "err": 0.0001343665573326152,
    "nerr": 3.947459643111668e-15,
    "meanPairs": 4.63125,
    "branches": 1,
    "active": 1849,
    "components": 39,
    "simple": 35,
    "simpleFrac": 0.7395411605937922,
    "long1": 0.38461538461538464,
    "long2": 0.20512820512820512,
    "censored": 10,
    "censoredObs": 0.1902834008097166,
    "closedLong1": 0.2699055330634278,
    "closedLong2": 0.20512820512820512
  },
  {
    "N": 48,
    "dx": 0.5,
    "dt": 0.025,
    "seed": 29,
    "mode": "local",
    "e0": -19.299734163542887,
    "err": 0.0000537888209156555,
    "nerr": 8.68441121484567e-15,
    "meanPairs": 23.8125,
    "branches": 5,
    "active": 8765,
    "components": 52,
    "simple": 46,
    "simpleFrac": 0.5952755905511811,
    "long1": 0.5128608923884515,
    "long2": 0.46981627296587924,
    "censored": 24,
    "censoredObs": 0.5028871391076115,
    "closedLong1": 0.04146981627296588,
    "closedLong2": 0.027034120734908136
  },
  {
    "N": 48,
    "dx": 0.5,
    "dt": 0.025,
    "seed": 29,
    "mode": "repulsive",
    "e0": 628.7002658364604,
    "err": 0.0001304545374374935,
    "nerr": 4.342205607422835e-15,
    "meanPairs": 2.45625,
    "branches": 0,
    "active": 1006,
    "components": 26,
    "simple": 21,
    "simpleFrac": 1,
    "long1": 0.5623409669211196,
    "long2": 0,
    "censored": 0,
    "censoredObs": 0,
    "closedLong1": 0.5623409669211196,
    "closedLong2": 0
  },
  {
    "N": 48,
    "dx": 0.5,
    "dt": 0.025,
    "seed": 29,
    "mode": "free",
    "e0": 292.70026583645864,
    "err": 8.55226751836666e-7,
    "nerr": 6.118562446823085e-15,
    "meanPairs": 15.04375,
    "branches": 1,
    "active": 5346,
    "components": 33,
    "simple": 32,
    "simpleFrac": 0.9360199418363108,
    "long1": 0.8171998338180307,
    "long2": 0.6015787287079352,
    "censored": 21,
    "censoredObs": 0.7627752388865808,
    "closedLong1": 0.11798919817199834,
    "closedLong2": 0
  },
  {
    "N": 64,
    "dx": 0.375,
    "dt": 0.0125,
    "seed": 17,
    "mode": "screen",
    "e0": -101.39823476322293,
    "err": 0.00002773040957117069,
    "nerr": 4.736951571734001e-15,
    "meanPairs": 3.475,
    "branches": 0,
    "active": 2478,
    "components": 10,
    "simple": 9,
    "simpleFrac": 1,
    "long1": 0.9892086330935251,
    "long2": 0.41097122302158273,
    "censored": 1,
    "censoredObs": 0.22122302158273383,
    "closedLong1": 0.7679856115107914,
    "closedLong2": 0.18974820143884893
  },
  {
    "N": 64,
    "dx": 0.375,
    "dt": 0.0125,
    "seed": 17,
    "mode": "free",
    "e0": 210.60176523677757,
    "err": 6.168079143738699e-8,
    "nerr": 3.552713678800501e-15,
    "meanPairs": 8.559375,
    "branches": 0,
    "active": 6052,
    "components": 20,
    "simple": 20,
    "simpleFrac": 1,
    "long1": 0.8652792990142387,
    "long2": 0.7046367287331142,
    "censored": 13,
    "censoredObs": 0.8510405257393209,
    "closedLong1": 0.07301935012778386,
    "closedLong2": 0
  }
]
```
Compare U63 seed 17 at 48/.025: screen long1=.88142 long2=.47233; local .89307/.70216; free .86840/.74944. Evaluate whether ordering survives fixed-dx timestep refinement, another seed and spatial refinement. No inference of a physical law from torus neutrality. Finite-component diagnostics have limited inference: censoring, branching exclusion, temporal and spatial phase aliasing, chosen dimensions/parameters/phase distribution, short window and only two seeds, nonrelativistic matter. No direct golden tunnel or prime spectrum measurement in this run. No laboratory validation. No substantial discovery claimed. Independent audit pending. If persistence does not exceed generic controls robustly, retire this as a candidate arithmetic selector, not as a model of vortex physics. Next investigate physically generated discrete scale invariance through vortex collision/fragmentation rather than more persistence sweeps; insist on independent logarithmic spectral prediction and controls.

## Reproduction
Save as u64.js, run node u64.js.
```js
function experiment(N,dx,dt0,seed0,modes){
const pi=Math.PI,twopi=2*pi,M=N*N,mu=1,h=.25;
function rng(seed){let x=seed>>>0;return()=>{x=(Math.imul(1664525,x)+1013904223)>>>0;return (x+.5)/4294967296}}
const xp=new Int32Array(M),yp=new Int32Array(M),xm=new Int32Array(M),ym=new Int32Array(M);
const groups=[[],[],[],[]];for(let y=0;y<N;y++)for(let x=0;x<N;x++){let j=y*N+x;xp[j]=y*N+(x+1)%N;xm[j]=y*N+(x+N-1)%N;yp[j]=((y+1)%N)*N+x;ym[j]=((y+N-1)%N)*N+x;groups[x%2].push(j,xp[j]);groups[2+y%2].push(j,yp[j]);}
function run(seed,mode,dt,phaseAmp=1){
const rand=rng(seed),A=new Float64Array(M),B=new Float64Array(M),U=new Float64Array(M),P=new Float64Array(M),rho=new Float64Array(M);
const K=mode==="screen"?1.5:0,g=mode==="local"?-1.25:mode==="free"?0:1,hh=mode==="free"?0:h;
const waves=[];for(let a=0;a<16;a++){let kx=Math.floor(rand()*9)-4,ky=Math.floor(rand()*9)-4;if(kx===0&&ky===0)kx=1;waves.push([kx,ky,twopi*rand(),(rand()-.5)*2]);}
let theta=new Float64Array(M),s2=0;for(let j=0;j<M;j++){let x=j%N,y=Math.floor(j/N);for(const [kx,ky,ph,w] of waves)theta[j]+=w*Math.cos(twopi*(kx*x+ky*y)/N+ph);s2+=theta[j]**2;}const scale=phaseAmp/Math.sqrt(s2/M);
for(let j=0;j<M;j++){A[j]=Math.cos(scale*theta[j]);B[j]=Math.sin(scale*theta[j]);U[j]=K/mu**2}
function hop(group,t){const c=Math.cos(t/dx**2),s=Math.sin(t/dx**2);for(let z=0;z<group.length;z+=2){const i=group[z],j=group[z+1],ar=(A[i]+A[j])/2,br=(B[i]+B[j])/2,ad=(A[i]-A[j])/2,bd=(B[i]-B[j])/2,dr=c*ad+s*bd,di=c*bd-s*ad;A[i]=ar+dr;A[j]=ar-dr;B[i]=br+di;B[j]=br-di;}}
function kinetic(t){for(let q=0;q<3;q++)hop(groups[q],t/2);hop(groups[3],t);for(let q=2;q>=0;q--)hop(groups[q],t/2);}
function kick(t){for(let j=0;j<M;j++){let d=A[j]**2+B[j]**2,c0=t*(g*d+hh*d*d-K*U[j]),c=Math.cos(c0),s=Math.sin(c0),a=A[j],b=B[j];A[j]=c*a+s*b;B[j]=c*b-s*a;P[j]+=t*((U[xp[j]]+U[xm[j]]+U[yp[j]]+U[ym[j]]-4*U[j])/dx**2-mu**2*U[j]+K*d);}}
function energy(){let e=0,n=0;for(let j=0;j<M;j++){let d=A[j]**2+B[j]**2;n+=d;e+=g*d*d/2+hh*d*d*d/3+(P[j]**2+mu**2*U[j]**2)/2-K*U[j]*d;for(const k of [xp[j],yp[j]])e+=((A[j]-A[k])**2+(B[j]-B[k])**2+(U[j]-U[k])**2)/(2*dx**2);}return [e*dx**2,n*dx**2];}

const par=[],data=[],oldNodes=new Int32Array(M).fill(-1);
const wrap=t=>t-twopi*Math.round(t/twopi);
function phase(){return Float64Array.from(A,(a,j)=>Math.atan2(B[j],a));}
function xy(f){return Int8Array.from(f,(v,j)=>{let x=xp[j],y=yp[j],z=yp[x];return Math.round((wrap(f[x]-v)+wrap(f[z]-f[x])+wrap(f[y]-f[z])+wrap(v-f[y]))/twopi);});}
let old=phase(),oldQ=xy(old),obs=0,branches=0,active=0,frames=0;
if(oldQ.some(v=>v!==0))throw Error("initial vortices");
function root(i){while(par[i]!==i){par[i]=par[par[i]];i=par[i];}return i;}
function join(i,j){if(i<0||j<0)throw Error("missing face");i=root(i);j=root(j);if(i===j)return;par[j]=i;let a=data[i],b=data[j];a.lo=Math.min(a.lo,b.lo);a.hi=Math.max(a.hi,b.hi);a.n+=b.n;a.b+=b.b;a.c+=b.c;}
function track(t,last){const f=phase(),q=xy(f),xt=new Int8Array(M),yt=new Int8Array(M),nodes=new Int32Array(M).fill(-1);let net=0;
for(let j=0;j<M;j++){let x=xp[j],y=yp[j];xt[j]=Math.round((wrap(old[x]-old[j])+wrap(f[x]-old[x])+wrap(f[j]-f[x])+wrap(old[j]-f[j]))/twopi);yt[j]=Math.round((wrap(old[y]-old[j])+wrap(f[y]-old[y])+wrap(f[j]-f[y])+wrap(old[j]-f[j]))/twopi);net+=q[j];}
if(net)throw Error("neutrality");
for(let j=0;j<M;j++){let a=q[j],b=-oldQ[j],c=yt[xp[j]],d=-yt[j],e=-xt[yp[j]],g=xt[j];if(a+b+c+d+e+g)throw Error("Bianchi");
let deg=Math.abs(a)+Math.abs(b)+Math.abs(c)+Math.abs(d)+Math.abs(e)+Math.abs(g);
if(deg){nodes[j]=par.length;par.push(par.length);data.push({lo:t-dt,hi:t,n:Math.abs(a),b:+(deg>2),c:last?Math.abs(a):0});active++;branches+=+(deg>2);obs+=Math.abs(a);}}
for(let j=0;j<M;j++){if(oldQ[j])join(nodes[j],oldNodes[j]);if(yt[j])join(nodes[j],nodes[xm[j]]);if(xt[j])join(nodes[j],nodes[ym[j]]);}
old=f;oldQ=q;oldNodes.set(nodes);frames++;}
const [e0,n0]=energy();let err=0,nerr=0,steps=Math.round(4/dt);
for(let i=1;i<=steps;i++){kinetic(dt/2);kick(dt/2);for(let j=0;j<M;j++)U[j]+=dt*P[j];kick(dt/2);kinetic(dt/2);track(i*dt,i===steps);if(i%10===0||i===steps){const [e,n]=energy();err=Math.max(err,Math.abs(e-e0)/Math.max(Math.abs(e0),n0));nerr=Math.max(nerr,Math.abs(n-n0)/n0);}}
if(err>.015||nerr>1e-9)throw Error("invariant");
let all=data.filter((v,i)=>par[i]===i),simple=all.filter(v=>!v.b&&v.n),sum=a=>a.reduce((s,v)=>s+v.n,0);
if(sum(all)!==obs||all.reduce((s,v)=>s+v.b,0)!==branches)throw Error("accounting");
return {N,dx,dt,seed,mode,e0,err,nerr,meanPairs:obs/(2*frames),branches,active,components:all.length,simple:simple.length,simpleFrac:obs?sum(simple)/obs:null,long1:obs?sum(simple.filter(v=>v.hi-v.lo>=1-1e-9))/obs:null,long2:obs?sum(simple.filter(v=>v.hi-v.lo>=2-1e-9))/obs:null,censored:simple.filter(v=>v.c).length,censoredObs:obs?sum(simple.filter(v=>v.c))/obs:null,closedLong1:obs?sum(simple.filter(v=>!v.c&&v.hi-v.lo>=1-1e-9))/obs:null,closedLong2:obs?sum(simple.filter(v=>!v.c&&v.hi-v.lo>=2-1e-9))/obs:null};}
return modes.map(mode=>run(seed0,mode,dt0));
}



console.log(JSON.stringify([...experiment(48,.5,.0125,17,["screen","local","free"]),...experiment(48,.5,.025,29,["screen","local","repulsive","free"]),...experiment(64,.375,.0125,17,["screen","free"])],null,2));
```
