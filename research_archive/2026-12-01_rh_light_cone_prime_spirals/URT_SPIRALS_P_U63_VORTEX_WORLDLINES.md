# P-U63 — discrete space-time vortex components
2026-12-04. P1 OPEN. Manager handoff. Prior P-U62 commit 335611815c0a11deeea4f589a8159d08ca84c21a. AGENTS, continuity, research state/log/protocol and exact P-U62 note read; board listing unavailable. Separate physics lane, no Cathedral changes.
Hypothesis: reciprocal screened waves may support unusually persistent spontaneous winding compared to local static-response-matched, repulsive and free controls. Same Hamiltonian/initial broadband phase as U62, same physical box L=24, T=4, seed 17, two spatial/time resolutions. No arithmetic or golden input. Screen/local initial energy matched, other controls not.
Diagnostic: wrap phase increments on oriented edges. Oriented sum of integer face windings over a spacetime cube vanishes by cancellation. Construct dual graph joining pierced cubes across shared nonzero faces. Cubes of degree >2 are ambiguous; exclude all components containing them from simple metrics. Count every nonzero xy face at each step; long1/long2 is fraction of all observations in unbranched connected components spanning >=1/2 units, respectively. These are component spans, not single-vortex lifetimes; a loop can include several vortices. Censored components intersect final time. No continuum guarantee, no correction for censoring. Norm/energy/neutrality/Bianchi/accounting assertions executed.
## Executed results
```json
[
  {
    "N": 32,
    "dx": 0.75,
    "dt": 0.05,
    "seed": 17,
    "mode": "screen",
    "e0": -112.62083264826408,
    "err": 0.00024040055237387983,
    "nerr": 9.86864910777917e-16,
    "meanPairs": 2.35,
    "branches": 2,
    "active": 493,
    "components": 11,
    "simple": 8,
    "simpleFrac": 0.6648936170212766,
    "long1": 0.44148936170212766,
    "long2": 0.28191489361702127,
    "censored": 2
  },
  {
    "N": 32,
    "dx": 0.75,
    "dt": 0.05,
    "seed": 17,
    "mode": "local",
    "e0": -112.62083264826408,
    "err": 0.00004451616224132593,
    "nerr": 3.3553406966449175e-15,
    "meanPairs": 12.4625,
    "branches": 2,
    "active": 2426,
    "components": 24,
    "simple": 23,
    "simpleFrac": 0.8084252758274825,
    "long1": 0.7472417251755266,
    "long2": 0.4884653961885657,
    "censored": 18
  },
  {
    "N": 32,
    "dx": 0.75,
    "dt": 0.05,
    "seed": 17,
    "mode": "repulsive",
    "e0": 535.3791673517429,
    "err": 0.0002574846652640714,
    "nerr": 2.1711028037114174e-15,
    "meanPairs": 1,
    "branches": 0,
    "active": 218,
    "components": 6,
    "simple": 6,
    "simpleFrac": 1,
    "long1": 0.4875,
    "long2": 0.4875,
    "censored": 0
  },
  {
    "N": 32,
    "dx": 0.75,
    "dt": 0.05,
    "seed": 17,
    "mode": "free",
    "e0": 199.3791673517354,
    "err": 8.160249109520931e-7,
    "nerr": 1.3816108750890837e-15,
    "meanPairs": 7.2625,
    "branches": 1,
    "active": 1381,
    "components": 23,
    "simple": 21,
    "simpleFrac": 0.9862306368330465,
    "long1": 0.9001721170395869,
    "long2": 0.6506024096385542,
    "censored": 17
  },
  {
    "N": 48,
    "dx": 0.5,
    "dt": 0.025,
    "seed": 17,
    "mode": "screen",
    "e0": -104.39905161372143,
    "err": 0.00005328139026689666,
    "nerr": 3.947459643111668e-15,
    "meanPairs": 3.1625,
    "branches": 0,
    "active": 1203,
    "components": 10,
    "simple": 9,
    "simpleFrac": 1,
    "long1": 0.8814229249011858,
    "long2": 0.4723320158102767,
    "censored": 2
  },
  {
    "N": 48,
    "dx": 0.5,
    "dt": 0.025,
    "seed": 17,
    "mode": "local",
    "e0": -104.39905161372143,
    "err": 0.00004639395981355222,
    "nerr": 7.105427357601002e-15,
    "meanPairs": 14.4375,
    "branches": 0,
    "active": 5376,
    "components": 37,
    "simple": 36,
    "simpleFrac": 1,
    "long1": 0.893073593073593,
    "long2": 0.7021645021645022,
    "censored": 22
  },
  {
    "N": 48,
    "dx": 0.5,
    "dt": 0.025,
    "seed": 17,
    "mode": "repulsive",
    "e0": 543.6009483862729,
    "err": 0.000058599839484764336,
    "nerr": 4.144832625267251e-15,
    "meanPairs": 3.09375,
    "branches": 0,
    "active": 1174,
    "components": 18,
    "simple": 16,
    "simpleFrac": 1,
    "long1": 0.7595959595959596,
    "long2": 0.45252525252525255,
    "censored": 7
  },
  {
    "N": 48,
    "dx": 0.5,
    "dt": 0.025,
    "seed": 17,
    "mode": "free",
    "e0": 207.6009483862824,
    "err": 1.0186485654983812e-7,
    "nerr": 6.908054375445418e-15,
    "meanPairs": 8.40625,
    "branches": 0,
    "active": 3104,
    "components": 21,
    "simple": 21,
    "simpleFrac": 1,
    "long1": 0.8684014869888476,
    "long2": 0.7494423791821562,
    "censored": 13
  }
]
```
Limitations: one seed, simultaneous spatial/time refinement, short window, lattice phase aliasing, chosen parameters, nonrelativistic matter, no direct golden tunnel, no prime spectrum test, no empirical validation. Prior larger ensemble run timed out without results, reduced to this pilot. No substantial discovery. Independent audit pending. Next: repeat with fixed dx and varying dt then additional seeds, and retire if no robust distinction. No schedules changed.
## Executable certificate
Save as u63.js; node u63.js. Executed in JS sandbox, not CI registered.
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
return {N,dx,dt,seed,mode,e0,err,nerr,meanPairs:obs/(2*frames),branches,active,components:all.length,simple:simple.length,simpleFrac:obs?sum(simple)/obs:null,long1:obs?sum(simple.filter(v=>v.hi-v.lo>=1-1e-9))/obs:null,long2:obs?sum(simple.filter(v=>v.hi-v.lo>=2-1e-9))/obs:null,censored:simple.filter(v=>v.c).length};}
return modes.map(mode=>run(seed0,mode,dt0));
}


console.log(JSON.stringify([...experiment(32,.75,.05,17,["screen","local","repulsive","free"]),...experiment(48,.5,.025,17,["screen","local","repulsive","free"])],null,2));
```
