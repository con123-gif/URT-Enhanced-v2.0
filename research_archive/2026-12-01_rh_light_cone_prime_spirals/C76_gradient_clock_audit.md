# C76 — Independent M68 gradient Hessian and M69 native clock audit — 2026-12-04

Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated Cathedral CI summary 8949a3ed (16:03Z PASS, not this certificate), BOARD 6f69335a (M68/M69), C75 f73b6c959365c57c4f42476dd6a45e1e87e1a8b5. Separate physics-first lane; no Cathedral queue, gates, schedules or protected files changed. Historical archives and auxiliary reports not exhaustively searched.

Physical hypothesis: a local strain gradient might stabilize an expanding tensile ring, or its apparent instability could be an artifact of comparing fixed logarithmic strain over size-dependent native times. Independent null controls: no gradient, alternative soft power, fixed non-fitted irregular range coefficients, convex material. No prime or zeta inputs. M68 already found the negative Hessian; this run audits it and explicitly compares fixed native time versus fixed strain rather than repeating the same parameter sweep.

Audit: for bond r and perturbation z, L'=parallel z, L''=perpendicular z squared/L, angle'=cross(r,z)/L², angle''=-2 parallel*perpendicular/L². In a regular ring the angular sin(theta) times angle'' differences telescope. Gradient background differences vanish, leaving sum G_r (L'_(j+r)-L'_j)^2. Direct full-coordinate second derivative therefore equals M68's 2x2 block for nonexceptional real Fourier modes. Determinant = A D (u²-w²)², with u²-w²=d²-lambda, A=U''+4 sum G_r sin²(rk/2), D=T/L+B cos(theta) lambda/L². For positive D and nontranslation modes, negative A gives a negative eigenvalue. Since sin² x<=x², stabilizing l=2 requires sum r² G_r >= -U'' N²/(16 pi²). AGREE, restricted zero-wave regular sector; not a nonlinear breakup result or a universal no-go. Native time equations Ldot=d v, vdot=-d T, hddot=-K h independently give dz/dt=d v/L; transforming reproduces M68 exactly. At fixed physical time, fixed k and N→∞ the background tends to L=1 and the matrix tends to diagonal with tangent entry A*4sin²(k/2). Thus for the negative tangent entry and initial unit tangential displacement/zero velocity the limiting native-time gain is cosh(t sqrt(-A*4sin²(k/2))). Fixed strain instead increases available physical time proportional to N. Divergence of fixed-strain gain with N is not a divergence of local instantaneous growth rate. No unstable mode is selected by arithmetic.

M69 audit: physical sheet force computed directly from pair differences agrees with sorted-rank force. Euler identity per total mass sum x_i f_i/N=-p U; I''=4K-2pU. Under scaling x_b=b x(t b^(p/2-1)), both K and U scale b^p and frequencies scale b^(p/2-1). For cold uniform sheet the scalar a(t) solves a''=-sign(a) except crossing instants, period 4 sqrt(2). Direct midpoint Fourier quadrature independently checks coefficients 32/pi³ (-1)^m/(2m+1)^3; exact scalar energy .5 a'^2+|a|=1. The quadratic control is a single oscillator for arbitrary cold centered preparation. AGREE with M69 scoped exact identities; did not replay its 352751 crossing events or claim continuum convergence. Native sheet clock is not a finite-speed causal field.

Executed JS certificate below in local tool runtime. 72 directional second derivatives and full-potential finite differences, 35 configurations with five integrations each (native time at two refinements, strain time at two refinements, independent native time replay to the same endpoint), 48 pair force/virial configurations, 24 Fourier coefficient checks. All programmed assertions succeeded. Results JSON below. Fixed time .5 vs strain .2 not matched duration; convex material selected separately, no energy matching across constitutive laws. Random fixed gradient coefficients are an investigator-selected control, not autonomous disorder. Material parameters, boundary and initial modes selected by investigator. No laboratory/CI replay; no original full nonlinear trajectory or new physical law. M68 and M69 are independent scoped audits, no claim of literature novelty.

Manager handoff / RESUME HERE: accept M68 exact gradient obstruction and M69 exact cold clock/scaling; use fixed-native-time comparisons to avoid interpreting larger duration as divergent microscopic instability. Do not repeat ring or gravitating sheet sweeps. Proceed with M69's competing finite-range local assembly and reservoir proposal, with independent physical clock receiver, not prescribed hierarchy. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities; P1/G1 OPEN. No substantial fundamental discovery or decisive broad falsification; no notification.

Reproduction: save following as c76.js, run node c76.js.

~~~javascript
function certificate(){
const pi=Math.PI, sin=Math.sin,cos=Math.cos,sq=x=>x*x, norm=a=>Math.hypot(...a), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let seed=761204;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
function material(L,p=1){return [8*(1-(1+L)**(-p)),8*p*(1+L)**(-p-1),-8*p*(p+1)*(1+L)**(-p-2)]}
function K(N,k,L,G,B,p=1,convex=false){const d=2*sin(pi/N),u=d*cos(k/2),w=2*cos(pi/N)*sin(k/2),lam=4*sq(sin(k/2));let [,T,Tp]=convex?[1.5*sq(L-1),3*(L-1),3]:material(L,p);
 const A=Tp+G.reduce((s,g,i)=>s+4*g*sq(sin((i+1)*k/2)),0),D=T/L+B*cos(2*pi/N)*lam/sq(L);
 return {A,D,a:[u,-w],b:[w,-u],m:[A*u*u+D*w*w,-u*w*(A+D),A*w*w+D*u*u]}}
function matvec(m,h){return [m[0]*h[0]+m[1]*h[1],m[1]*h[0]+m[2]*h[1]]}
function eigen(m){return (m[0]+m[2]-Math.hypot(m[0]-m[2],2*m[1]))/2}
let maxH=0,maxFD=0,count=0,fdcount=0;
for(let N of [12,24,48,96])for(let l of [2,3,Math.floor(N/4)])for(let L of [1,1.25])for(let set of [[[],0],[[2,.7],3],[[rng()*3,rng()*3,rng()*3],rng()*4]]){
 let [G,B]=set,k=2*pi*l/N,d=2*sin(pi/N),a0=rng()*2-1,b0=rng()*2-1,v=[a0,b0].map(x=>x/Math.hypot(a0,b0));
 let pos=[],h=[],lp=[],lpp=[],ap=[],app=[],T0=material(L)[1],Tp=material(L)[2];
 for(let j=0;j<N;j++){let th=2*pi*j/N,er=[cos(th),sin(th)],et=[-sin(th),cos(th)];pos.push(er.map(x=>x*L/d));h.push(er.map((x,i)=>Math.sqrt(2/N)*(v[0]*cos(k*j)*x-v[1]*sin(k*j)*et[i])))}
 for(let j=0;j<N;j++){let jj=(j+1)%N,r=pos[jj].map((x,i)=>x-pos[j][i]),z=h[jj].map((x,i)=>x-h[j][i]);let len=norm(r),parallel=dot(r,z)/len,perp=(r[0]*z[1]-r[1]*z[0])/len;lp.push(parallel);lpp.push(perp*perp/len);ap.push(perp/len);app.push(-2*parallel*perp/(len*len))}
 let total=0;for(let j=0;j<N;j++){let jj=(j+1)%N;total+=Tp*sq(lp[j])+T0*lpp[j]+B*(cos(2*pi/N)*sq(ap[jj]-ap[j])+sin(2*pi/N)*(app[jj]-app[j]));for(let r=1;r<=G.length;r++)total+=G[r-1]*sq(lp[(j+r)%N]-lp[j])}
 let m=K(N,k,L,G,B),pred=dot(v,matvec(m.m,v));maxH=Math.max(maxH,Math.abs(total-pred));count++;if(Math.abs(total-pred)>2e-12)throw Error("hessian");
 function energy(t){let q=pos.map((r,j)=>r.map((x,i)=>x+t*h[j][i])),bonds=q.map((r,j)=>q[(j+1)%N].map((x,i)=>x-r[i])),lens=bonds.map(norm),tang=bonds.map((r,j)=>r.map(x=>x/lens[j]));let e=0;for(let j=0;j<N;j++){e+=material(lens[j])[0]+B*(1-dot(tang[j],tang[(j+1)%N]));for(let r=1;r<=G.length;r++)e+=.5*G[r-1]*sq(lens[(j+r)%N]-lens[j])}return e}
 let step=.004,fd=(energy(step)+energy(-step)-2*energy(0))/sq(step);maxFD=Math.max(maxFD,Math.abs(fd-pred));fdcount++;if(Math.abs(fd-pred)>3e-5)throw Error("fd");
}
function integrate(rhs,y,end,n){let h=end/n,err=0;for(let i=0;i<n;i++){let a=rhs(y),b=rhs(y.map((x,j)=>x+h*a[j]/2)),c=rhs(y.map((x,j)=>x+h*b[j]/2)),d=rhs(y.map((x,j)=>x+h*c[j]));y=y.map((x,j)=>x+h*(a[j]+2*b[j]+2*c[j]+d[j])/6);if(!y.every(Number.isFinite))throw Error("finite")}return y}
let rows=[],maxref=0,maxE=0,maxCross=0,negative=0;
for(let [kind,G,B,p] of [["gradient",[2,.7],3,1],["no-gradient",[],0,1],["power",[2,.7],3,2],["random",[1.2,2.1,.3],1.7,1],["convex",[2,.7],3,1]])for(let N of [32,64,128,256,512,1024,2048]){
 let d=2*sin(pi/N),l=Math.max(2,Math.round(N*.3/(2*pi))),k=2*pi*l/N,cv=kind==="convex",mat=L=>cv?[1.5*sq(L-1),3*(L-1),3]:material(L,p),v0=4,E=8+mat(1)[0],m0=K(N,k,1,G,B,p,cv).m;
 let e=eigen(m0),x0=[m0[1],e-m0[0]];if(norm(x0)<1e-14)x0=[0,1];else x0=x0.map(x=>x/norm(x0));if(x0[1]<0)x0=x0.map(x=>-x);
 // y=[L,v,hx,hy,hdotx,hdoty,t]. Integrate native time, and independently z using exact dt/dz.
 let y0=[1,v0,...x0,0,0,0];
 const rhs=y=>{let [L,v,hx,hy,px,py]=y,force=matvec(K(N,k,L,G,B,p,cv).m,[hx,hy]);return [d*v,-d*mat(L)[1],px,py,-force[0],-force[1],1]};
 const rz=y=>rhs(y).map(x=>x*y[0]/(d*y[1]));
 let fixed=integrate(rhs,y0,.5,200),fixed2=integrate(rhs,y0,.5,400),z=integrate(rz,y0,.2,800),z2=integrate(rz,y0,.2,1600),native=integrate(rhs,y0,z2[6],Math.max(1600,Math.ceil(z2[6]*200)));
 for(let [a,b] of [[fixed,fixed2],[z,z2]])for(let j=0;j<a.length;j++)maxref=Math.max(maxref,Math.abs(a[j]-b[j])/Math.max(1,Math.abs(b[j])));
 for(let j=0;j<native.length;j++)maxCross=Math.max(maxCross,Math.abs(native[j]-z2[j])/Math.max(1,Math.abs(z2[j])));
 for(let y of [fixed2,z2,native])maxE=Math.max(maxE,Math.abs(.5*y[1]**2+mat(y[0])[0]-E));
 let ev=K(N,k,1,G,B,p,cv),bound=ev.A,det=ev.m[0]*ev.m[2]-sq(ev.m[1]),exact=ev.A*ev.D*sq(ev.a[0]*ev.b[1]-ev.a[1]*ev.b[0]);if(Math.abs(det-exact)>1e-12)throw Error("det");
 if(ev.A<0&&ev.D>0){negative++;if(e>=0)throw Error("sign")}
 rows.push({kind,N,l,k,negative:e<0,eigen:e,fixedGain:norm(fixed2.slice(2,4)),strainGain:norm(z2.slice(2,4)),time:z2[6]});
}
if(maxref>1e-6||maxCross>1e-6||maxE>1e-8)throw Error("integration "+[maxref,maxCross,maxE]);
// Independent M69 check: physical pair forces on randomly ordered positions,
// exact uniform waveform Fourier coefficients via midpoint quadrature, scaling.
let rankErr=0,virialErr=0,coeffErr=0,energyErr=0;
for(let N of [12,24,48,96])for(let p of [1,2,4])for(let q=0;q<4;q++){
 let x=Array.from({length:N},()=>2*rng()-1),mean=x.reduce((a,b)=>a+b)/N;x=x.map(z=>z-mean);let order=x.map((z,i)=>i).sort((i,j)=>x[i]-x[j]);let f=x.map(()=>0),U=0;
 for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){let d=x[i]-x[j],s=p*Math.sign(d)*Math.abs(d)**(p-1)/N;f[i]-=s;f[j]+=s;U+=Math.abs(d)**p/N**2}
 if(p===1)for(let i=0;i<N;i++)rankErr=Math.max(rankErr,Math.abs(f[order[i]]-(N-1-2*i)/N));
 virialErr=Math.max(virialErr,Math.abs(dot(x,f)/N+p*U));
}
let P=4*Math.sqrt(2),om=2*pi/P,ns=32768;
function wave(t){let q=((t%P)+P)%P,sg=q<P/2?1:-1,r=q%(P/2);return [sg*(r<=P/4?1-r*r/2:-1+(P/2-r)**2/2),sg*(r<=P/4?-r:-(P/2-r))]}
for(let n=1;n<=24;n++){let c=0;for(let j=0;j<ns;j++){let t=(j+.5)*P/ns,[a,v]=wave(t);c+=2*a*cos(n*om*t)/ns;energyErr=Math.max(energyErr,Math.abs(.5*v*v+Math.abs(a)-1))}let expected=n%2?32/pi**3*(-1)**((n-1)/2)/n**3:0;coeffErr=Math.max(coeffErr,Math.abs(c-expected))}
if(rankErr>1e-12||virialErr>1e-12||coeffErr>1e-10||energyErr>1e-12)throw Error("sheet");
return {count,fdcount,maxH,maxFD,integrations:rows.length*5,maxref,maxCross,maxE,negative,rows,rankErr,virialErr,coeffErr,energyErr,sheetConfigurations:48,coefficients:24};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Executed results:
~~~json
{
  "count": 72,
  "fdcount": 72,
  "maxH": 2.4868995751603507e-14,
  "maxFD": 0.00001955095744321511,
  "integrations": 175,
  "maxref": 5.274068617015329e-10,
  "maxCross": 3.392698653321038e-11,
  "maxE": 4.263256414560601e-14,
  "negative": 28,
  "rows": [
    {
      "kind": "gradient",
      "N": 32,
      "l": 2,
      "k": 0.39269908169872414,
      "negative": true,
      "eigen": -0.12037097876504371,
      "fixedGain": 1.0110674814224692,
      "strainGain": 1.0041246296925785,
      "time": 0.2860881497244722
    },
    {
      "kind": "gradient",
      "N": 64,
      "l": 3,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.11669922598766969,
      "fixedGain": 1.0129897491986057,
      "strainGain": 1.0167060699374815,
      "time": 0.571487088037898
    },
    {
      "kind": "gradient",
      "N": 128,
      "l": 6,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.13196026940482386,
      "fixedGain": 1.0155685033578343,
      "strainGain": 1.076194983711496,
      "time": 1.1426299336232395
    },
    {
      "kind": "gradient",
      "N": 256,
      "l": 12,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.13580315632109696,
      "fixedGain": 1.0165100769779094,
      "strainGain": 1.3253154008701036,
      "time": 2.285087791381397
    },
    {
      "kind": "gradient",
      "N": 512,
      "l": 24,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.13676546044720939,
      "fixedGain": 1.0168825080617787,
      "strainGain": 2.5136593668529374,
      "time": 4.570089550498989
    },
    {
      "kind": "gradient",
      "N": 1024,
      "l": 49,
      "k": 0.30066023442558565,
      "negative": true,
      "eigen": -0.14122416480389843,
      "fixedGain": 1.017567404423416,
      "strainGain": 11.915774424998396,
      "time": 9.140136085574616
    },
    {
      "kind": "gradient",
      "N": 2048,
      "l": 98,
      "k": 0.30066023442558565,
      "negative": true,
      "eigen": -0.14128433740186372,
      "fixedGain": 1.017643522767424,
      "strainGain": 267.76832572129007,
      "time": 18.28025066352611
    },
    {
      "kind": "no-gradient",
      "N": 32,
      "l": 2,
      "k": 0.39269908169872414,
      "negative": true,
      "eigen": -0.22762299156777474,
      "fixedGain": 1.0243112982397382,
      "strainGain": 1.0084792823893458,
      "time": 0.2860881497244722
    },
    {
      "kind": "no-gradient",
      "N": 64,
      "l": 3,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.15297756375995206,
      "fixedGain": 1.0175323334713378,
      "strainGain": 1.022645996969085,
      "time": 0.571487088037898
    },
    {
      "kind": "no-gradient",
      "N": 128,
      "l": 6,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.16742048189185413,
      "fixedGain": 1.0200249680671922,
      "strainGain": 1.099979012307263,
      "time": 1.1426299336232395
    },
    {
      "kind": "no-gradient",
      "N": 256,
      "l": 12,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.17103393185598142,
      "fixedGain": 1.0209409685615158,
      "strainGain": 1.428306033292473,
      "time": 2.285087791381397
    },
    {
      "kind": "no-gradient",
      "N": 512,
      "l": 24,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.1719374644277427,
      "fixedGain": 1.02130684723965,
      "strainGain": 3.0775100483698674,
      "time": 4.570089550498989
    },
    {
      "kind": "no-gradient",
      "N": 1024,
      "l": 49,
      "k": 0.30066023442558565,
      "negative": true,
      "eigen": -0.17936002790732167,
      "fixedGain": 1.0223660236220053,
      "strainGain": 18.92387141630548,
      "time": 9.140136085574616
    },
    {
      "kind": "no-gradient",
      "N": 2048,
      "l": 98,
      "k": 0.30066023442558565,
      "negative": true,
      "eigen": -0.17941650201522177,
      "fixedGain": 1.0224418221518716,
      "strainGain": 683.2444987319487,
      "time": 18.28025066352611
    },
    {
      "kind": "power",
      "N": 32,
      "l": 2,
      "k": 0.39269908169872414,
      "negative": true,
      "eigen": -0.25437914758585867,
      "fixedGain": 1.0228375230596278,
      "strainGain": 1.0085686317526936,
      "time": 0.2859579016952691
    },
    {
      "kind": "power",
      "N": 64,
      "l": 3,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.2016434239315836,
      "fixedGain": 1.0219088865051267,
      "strainGain": 1.0280708246513846,
      "time": 0.5712269057583994
    },
    {
      "kind": "power",
      "N": 128,
      "l": 6,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.21780421402489225,
      "fixedGain": 1.0253937109159985,
      "strainGain": 1.122919518416064,
      "time": 1.1421097257883213
    },
    {
      "kind": "power",
      "N": 256,
      "l": 12,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.2218546774495232,
      "fixedGain": 1.0268318822086127,
      "strainGain": 1.5301207959143819,
      "time": 2.284047454052944
    },
    {
      "kind": "power",
      "N": 512,
      "l": 24,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.2228679004700499,
      "fixedGain": 1.0274631335714939,
      "strainGain": 3.659436218174915,
      "time": 4.568008915010205
    },
    {
      "kind": "power",
      "N": 1024,
      "l": 49,
      "k": 0.30066023442558565,
      "negative": true,
      "eigen": -0.2309370794550597,
      "fixedGain": 1.028730200063403,
      "strainGain": 26.45080433236555,
      "time": 9.135974834180779
    },
    {
      "kind": "power",
      "N": 2048,
      "l": 98,
      "k": 0.30066023442558565,
      "negative": true,
      "eigen": -0.23100081387614066,
      "fixedGain": 1.0288756884088481,
      "strainGain": 1291.7380514420977,
      "time": 18.27192817053023
    },
    {
      "kind": "random",
      "N": 32,
      "l": 2,
      "k": 0.39269908169872414,
      "negative": true,
      "eigen": -0.01588702868988351,
      "fixedGain": 0.9988628844263657,
      "strainGain": 1.0000179522886938,
      "time": 0.2860881497244722
    },
    {
      "kind": "random",
      "N": 64,
      "l": 3,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.06768075765749806,
      "fixedGain": 1.006857508559206,
      "strainGain": 1.0086910889423366,
      "time": 0.571487088037898
    },
    {
      "kind": "random",
      "N": 128,
      "l": 6,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.07945302965709028,
      "fixedGain": 1.0089802493460303,
      "strainGain": 1.041293646647808,
      "time": 1.1426299336232395
    },
    {
      "kind": "random",
      "N": 256,
      "l": 12,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.08247561276770346,
      "fixedGain": 1.0098153190863346,
      "strainGain": 1.175077598995163,
      "time": 2.285087791381397
    },
    {
      "kind": "random",
      "N": 512,
      "l": 24,
      "k": 0.2945243112740431,
      "negative": true,
      "eigen": -0.08323586737071956,
      "fixedGain": 1.010161316566765,
      "strainGain": 1.7631244234546797,
      "time": 4.570089550498989
    },
    {
      "kind": "random",
      "N": 1024,
      "l": 49,
      "k": 0.30066023442558565,
      "negative": true,
      "eigen": -0.0831643558499291,
      "fixedGain": 1.0102763538313158,
      "strainGain": 5.009776500272912,
      "time": 9.140136085574616
    },
    {
      "kind": "random",
      "N": 2048,
      "l": 98,
      "k": 0.30066023442558565,
      "negative": true,
      "eigen": -0.08321090965130135,
      "fixedGain": 1.0103505445822651,
      "strainGain": 45.33420251653854,
      "time": 18.28025066352611
    },
    {
      "kind": "convex",
      "N": 32,
      "l": 2,
      "k": 0.39269908169872414,
      "negative": false,
      "eigen": 0.028627963409917745,
      "fixedGain": 0.9946719266939537,
      "strainGain": 0.9985182476548271,
      "time": 0.2827864131323652
    },
    {
      "kind": "convex",
      "N": 64,
      "l": 3,
      "k": 0.2945243112740431,
      "negative": false,
      "eigen": 0.015345659713849186,
      "fixedGain": 0.9969999032622598,
      "strainGain": 0.9960081848890792,
      "time": 0.5648915690263302
    },
    {
      "kind": "convex",
      "N": 128,
      "l": 6,
      "k": 0.2945243112740431,
      "negative": false,
      "eigen": 0.020278621675058672,
      "fixedGain": 0.9967090730971907,
      "strainGain": 0.9788507444145991,
      "time": 1.1294428684941313
    },
    {
      "kind": "convex",
      "N": 256,
      "l": 12,
      "k": 0.2945243112740431,
      "negative": false,
      "eigen": 0.0217389901247865,
      "fixedGain": 0.9968670015595851,
      "strainGain": 0.9103046085975163,
      "time": 2.2587156470466847
    },
    {
      "kind": "convex",
      "N": 512,
      "l": 24,
      "k": 0.2945243112740431,
      "negative": false,
      "eigen": 0.022120793961268898,
      "fixedGain": 0.9970214573505869,
      "strainGain": 0.6533922837513743,
      "time": 4.517346254725894
    },
    {
      "kind": "convex",
      "N": 1024,
      "l": 49,
      "k": 0.30066023442558565,
      "negative": false,
      "eigen": 0.024114022387309725,
      "fixedGain": 0.9968752533934417,
      "strainGain": 0.17407058229148434,
      "time": 9.034649990468415
    },
    {
      "kind": "convex",
      "N": 2048,
      "l": 98,
      "k": 0.30066023442558565,
      "negative": false,
      "eigen": 0.024139333946771646,
      "fixedGain": 0.9969278791040357,
      "strainGain": 0.6642625472029831,
      "time": 18.069278721532676
    }
  ],
  "rankErr": 1.4432899320127035e-15,
  "virialErr": 2.7755575615628914e-15,
  "coeffErr": 4.218847493575595e-15,
  "energyErr": 0,
  "sheetConfigurations": 48,
  "coefficients": 24
}
~~~
