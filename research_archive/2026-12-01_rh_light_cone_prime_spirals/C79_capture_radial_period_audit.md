# C79 — independent M72 capture replay and radial action receiver, 2026-12-04

Physical hypothesis: finite-range autonomous capture may select a universal native oscillation spectrum; compare independent dynamics and radial period without inserting arithmetic frequencies.

Preflight: root AGENTS, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, CI summary (18:59:28Z, unrelated Cathedral run 47399144608), BOARD M72, PA72, C78 and CERTIFICATION tail inspected. Board explicitly assigns certification replay and radial quadrature. PA72 already checked escape inequalities, k6 marginal capture with RK4, and extended cluster dissociation bound. No exhaustive historic replay; independent RH physics directive supersedes Cathedral queue. Preserve all lanes and schedules.

Exact result: for two equal unit masses in an isolated pair, reduced mass 1/2, angular momentum ell=(r cross v_rel)/2, e=rdot^2/4 + ell^2/r^2 + V(r). Define U_eff=V+ell^2/r^2. Between simple turning radii r_- and r_+, the full radial period is T=integral_{r_-}^{r_+} dr/sqrt(e-U_eff(r)), so omega=2pi/T. For the M72 potential, V''(1)=4k(k+1)w, and ell=0 small-amplitude omega_0=sqrt(8k(k+1)w). Radial period is independent of COM recoil after isolation, but depends on internal energy, angular momentum, and material. For ell nonzero circular orbit, U_eff' vanishes and limiting radial angular frequency is sqrt(2 U_eff''); a strictly circular orbit has no radial signal unless perturbed. At zero ell and e approaching 0 from below, outer turning distance approaches R from below; V near R is -C(R-r)^k with C>0. By rescaling the integral near the outer root, period diverges logarithmically for k=2 and as |e|^(1/k-1/2) for k>2. Thus weak-binding softness and logarithmic clock are not a unique arithmetic signal: the local cutoff smoothness controls the divergence. This asymptotic is for zero ell, not the generally rotating captured pairs. For nonzero ell the outer zero-energy turning radius need not approach cutoff; do not apply the asymptotic indiscriminately.

Agree with M72 and PA72: if e<0 and spectator is outward with COM separation >2R, the exact state is permanently isolated by first-contact contradiction; a finite numerical error margin is not rigorous certification of an exact trajectory. No claim of interval integration.

Independent fixed-step RK4, not M72 Verlet; same LCG initial conditions for comparison, four material families, 32 preparations, both dt=.002 and .001 plus matched initial-energy decoupled spectator control. Radial crossing frequency compared to independently integrated effective radial quadrature using bisection of turning points and midpoint quadrature under r=m+h cos(theta). Two quadrature sizes per capture. Executed 384 trajectories and 36 quadratures. All assertions succeeded; receipt below. Refinement and energy drift are not rigorous state error bounds. The family, potential cutoff, encounter distribution and guard were investigator-selected; no hierarchy, no propagation field, no causal relativistic claim, no laboratory or CI replay. The sample was not designed to test zeta or primes; no inference about them. No new fundamental law or broad falsification.

Manager handoff: accept M72 capture and PA72 escape condition as exact scoped identities, and independently reproduce capture counts. Use measured Jacobi energy and angular momentum to predict radial frequencies before comparing spectra; weak-binding low frequencies may be cutoff-dependent rather than fundamental. Next sequential trimer growth should use PA72 strict weighted-cut energy guard, then compare spectral response to matched internal energy/angular momentum controls. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped derivation; numerical finite model only. P1/G1 OPEN. No notification.

Reproduce with Node.js:
~~~javascript
function certificate(){
 const R=Math.sqrt(2),pairs=[[0,1],[0,2],[1,2]];
 let seed=721204;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const inputs=Array.from({length:32},()=>{let b=(rnd()-.5)*1.3,c=(rnd()-.5)*1.4,s=.65+.45*rnd(),h=2.4+1.2*rnd(),third=.65+.5*rnd(),v=[s,0,-s,0,0,-third];for(let d=0;d<2;d++){let m=(v[d]+v[2+d]+v[4+d])/3;for(let i=0;i<3;i++)v[2*i+d]-=m}return {q:[-3,b/2,3,-b/2,c,h],v,w:[.7+.6*rnd(),.7+.6*rnd(),.7+.6*rnd()]}});
 function V(r2,k,w){let x=r2/2;return x>=1?0:2*k*2**k*w*(1-x)**k*((k-1)/(2*k)-x)}
 function run({q,v},k,w,dt){
  const y=Float64Array.from([...q,...v]),a=new Float64Array(12),b=a.slice(),c=a.slice(),d=a.slice(),z=a.slice();
  const B=w.map(t=>2*k*2**k*t);
  function rhs(y,f){for(let i=0;i<6;i++){f[i]=y[i+6];f[i+6]=0}
   for(let l=0;l<3;l++){let [i,j]=pairs[l];i*=2;j*=2;let dx=y[i]-y[j],dy=y[i+1]-y[j+1],x=(dx*dx+dy*dy)/2;if(x>=1||!B[l])continue;
    let F=-B[l]*(1-x)**(k-1)*(k+1)*(x-.5);
    f[6+i]+=F*dx;f[7+i]+=F*dy;f[6+j]-=F*dx;f[7+j]-=F*dy;
   }
  }
  function invariants(){let E=0,J=0,Px=0,Py=0;for(let i=0;i<6;i+=2){let vx=y[i+6],vy=y[i+7];E+=(vx*vx+vy*vy)/2;J+=y[i]*vy-y[i+1]*vx;Px+=vx;Py+=vy}
   for(let l=0;l<3;l++){let [i,j]=pairs[l],dx=y[2*i]-y[2*j],dy=y[2*i+1]-y[2*j+1];E+=V(dx*dx+dy*dy,k,w[l])}return [E,J,Px,Py]}
  function pair(l){let [i,j]=pairs[l],m=3-i-j,dx=y[2*i]-y[2*j],dy=y[2*i+1]-y[2*j+1],vx=y[6+2*i]-y[6+2*j],vy=y[7+2*i]-y[7+2*j],rx=y[2*m]-(y[2*i]+y[2*j])/2,ry=y[2*m+1]-(y[2*i+1]+y[2*j+1])/2,ux=y[6+2*m]-(y[6+2*i]+y[6+2*j])/2,uy=y[7+2*m]-(y[7+2*i]+y[7+2*j])/2;return {r:Math.hypot(dx,dy),e:(vx*vx+vy*vy)/4+V(dx*dx+dy*dy,k,w[l]),ell:(dx*vy-dy*vx)/2,D:Math.hypot(rx,ry),out:rx*ux+ry*uy,recoil:(ux*ux+uy*uy)/3,rad:dx*vx+dy*vy}}
  const start=invariants();let cap=null,prev=0,cross=[],err=[0,0,0,0],minE=Infinity,late=null;
  for(let n=0;n<=Math.round(24/dt);n++){
   if(n%10===0){let u=invariants();for(let j=0;j<4;j++)err[j]=Math.max(err[j],Math.abs(u[j]-start[j]));}
   if(!cap){for(let l=0;l<3;l++){if(!w[l])continue;let p=pair(l);minE=Math.min(minE,p.e);if(p.e<-.005&&p.D>2*R&&p.out>0){cap={...p,l,t:n*dt};prev=p.rad;break}}}
   else{late=pair(cap.l);if(prev<0&&late.rad>=0)cross.push((n-late.rad/(late.rad-prev))*dt);prev=late.rad}
   if(n===Math.round(24/dt))break;
   rhs(y,a);for(let i=0;i<12;i++)z[i]=y[i]+dt*a[i]/2;
   rhs(z,b);for(let i=0;i<12;i++)z[i]=y[i]+dt*b[i]/2;
   rhs(z,c);for(let i=0;i<12;i++)z[i]=y[i]+dt*c[i];
   rhs(z,d);for(let i=0;i<12;i++)y[i]+=dt*(a[i]+2*b[i]+2*c[i]+d[i])/6;
  }
  const omega=cross.length>=3?2*Math.PI*(cross.length-1)/(cross.at(-1)-cross[0]):null;
  return {start,err,cap,late,minE,omega,crossings:cross.length}
 }
 function quad(p,k,w,N){
  const F=r=>p.e-p.ell*p.ell/(r*r)-V(r*r,k,w);
  if(F(p.r)<-1e-10)throw Error("invalid radius");
  function root(a,b,sgn){for(let i=0;i<60;i++){let m=(a+b)/2;if(Math.sign(F(m))===sgn)a=m;else b=m}return (a+b)/2}
  const r1=root(1e-14,p.r,-1),r2=root(p.r,R,1),m=(r1+r2)/2,h=(r2-r1)/2;
  let sum=0;for(let i=0;i<N;i++){let t=Math.PI*(i+.5)/N,r=m+h*Math.cos(t),f=F(r);if(f<=0)throw Error("quadrature "+f);sum+=h*Math.sin(t)/Math.sqrt(f)}
  return 2*Math.PI/(sum*Math.PI/N);
 }
 const rows=[],details=[],max={E:0,J:0,P:0,ledger:0,drift:0,quad:0,frequency:0,ref:0,twoBodyNegative:0};
 for(const kind of ["k2","k4","k6","random"]){
  const k=kind==="k2"?2:kind==="k6"?6:4;
  let counts=[0,0,0],changed=0,range=[],bindings=[];
  for(let id=0;id<inputs.length;id++){let input=inputs[id],w=kind==="random"?input.w:[1,1,1];
   let a=run(input,k,w,.002),b=run(input,k,w,.001),c=run(input,k,[w[0],0,0],.001);
   for(let [j,o] of [a,b,c].entries()){counts[j]+=+!!o.cap;max.E=Math.max(max.E,o.err[0]);max.J=Math.max(max.J,o.err[1]);max.P=Math.max(max.P,o.err[2],o.err[3]);}
   max.twoBodyNegative=Math.min(max.twoBodyNegative,c.minE);
   if(a.cap?.l!==b.cap?.l)changed++;
   if(!b.cap)continue;
   let p=b.cap,omega=quad(p,k,w[p.l],512),omega2=quad(p,k,w[p.l],1024);
   max.quad=Math.max(max.quad,Math.abs(omega-omega2)/omega2);
   max.ledger=Math.max(max.ledger,Math.abs(b.start[0]-p.e-p.recoil));
   max.drift=Math.max(max.drift,Math.abs(p.e-b.late.e));
   if(b.omega===null)throw Error("insufficient periods");
   max.frequency=Math.max(max.frequency,Math.abs(b.omega-omega2)/omega2);
   if(a.omega)max.ref=Math.max(max.ref,Math.abs(a.omega-b.omega)/b.omega);
   let normalized=omega2/Math.sqrt(8*k*(k+1)*w[p.l]);range.push(normalized);bindings.push(p.e);
   details.push({kind,id,pair:p.l,e:p.e,ell:p.ell,t:p.t,omega:omega2,measured:b.omega,normalized,crossings:b.crossings});
  }
  rows.push({kind,counts,changed,normalized:[Math.min(...range),Math.max(...range)],binding:[Math.min(...bindings),Math.max(...bindings)]});
 }
 if(rows.some((r,i)=>r.counts[0]!==[7,4,1,6][i]||r.counts[1]!==[7,4,1,6][i]||r.counts[2]!==0||r.changed)||max.E>1e-4||max.J>1e-6||max.P>1e-8||max.ledger>1e-4||max.drift>1e-4||max.quad>1e-5||max.frequency>1e-4||max.ref>1e-4||max.twoBodyNegative<-.005)throw Error(JSON.stringify({max,rows,details}));
 return {integrations:384,quadratures:36,max,rows,details};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Receipt:
~~~json
{
  "integrations": 384,
  "quadratures": 36,
  "max": {
    "E": 0.00007310659366965844,
    "J": 4.060034232422627e-9,
    "P": 2.0539125955565396e-14,
    "ledger": 0.000007756499453837051,
    "drift": 1.3400936409169173e-8,
    "quad": 3.8437915543390415e-12,
    "frequency": 6.926870240184241e-8,
    "ref": 0.000008751074622726331,
    "twoBodyNegative": 0
  },
  "rows": [
    {
      "kind": "k2",
      "counts": [
        7,
        7,
        0
      ],
      "changed": 0,
      "normalized": [
        0.8964757958348423,
        1.0210242514217012
      ],
      "binding": [
        -0.9840504451197241,
        -0.11098286545620012
      ]
    },
    {
      "kind": "k4",
      "counts": [
        4,
        4,
        0
      ],
      "changed": 0,
      "normalized": [
        0.5613900833035035,
        0.8173128520428637
      ],
      "binding": [
        -0.28051552410069047,
        -0.061364803307916715
      ]
    },
    {
      "kind": "k6",
      "counts": [
        1,
        1,
        0
      ],
      "changed": 0,
      "normalized": [
        0.37570516980287,
        0.37570516980287
      ],
      "binding": [
        -0.009872618110287917,
        -0.009872618110287917
      ]
    },
    {
      "kind": "random",
      "counts": [
        6,
        6,
        0
      ],
      "changed": 0,
      "normalized": [
        0.5113794786310109,
        0.8580583806323209
      ],
      "binding": [
        -0.46052503343270956,
        -0.034724473651248894
      ]
    }
  ],
  "details": [
    {
      "kind": "k2",
      "id": 6,
      "pair": 0,
      "e": -0.9840504451197241,
      "ell": -0.07088054425979963,
      "t": 4.17,
      "omega": 6.922113372386522,
      "measured": 6.922113372677949,
      "normalized": 0.9991210047271167,
      "crossings": 22
    },
    {
      "kind": "k2",
      "id": 7,
      "pair": 0,
      "e": -0.19420769777238123,
      "ell": -0.44582736747251844,
      "t": 3.622,
      "omega": 6.2542411240914255,
      "measured": 6.254241124019506,
      "normalized": 0.902721949142753,
      "crossings": 20
    },
    {
      "kind": "k2",
      "id": 9,
      "pair": 0,
      "e": -0.8729303584876769,
      "ell": 0.04280495957994372,
      "t": 3.817,
      "omega": 6.8220877398561335,
      "measured": 6.822087739533348,
      "normalized": 0.9846835482602961,
      "crossings": 22
    },
    {
      "kind": "k2",
      "id": 19,
      "pair": 0,
      "e": -0.2347223620958928,
      "ell": 0.8658939254559315,
      "t": 4.204,
      "omega": 7.073863516889464,
      "measured": 7.073863516640085,
      "normalized": 1.0210242514217012,
      "crossings": 22
    },
    {
      "kind": "k2",
      "id": 20,
      "pair": 1,
      "e": -0.40811843627762834,
      "ell": 0.3805500752457248,
      "t": 3.222,
      "omega": 6.525265827666094,
      "measured": 6.5252658276142075,
      "normalized": 0.9418409955342214,
      "crossings": 22
    },
    {
      "kind": "k2",
      "id": 26,
      "pair": 2,
      "e": -0.11098286545620012,
      "ell": 0.8186873542231556,
      "t": 3.747,
      "omega": 6.8101784433852535,
      "measured": 6.810178443253301,
      "normalized": 0.9829645893794657,
      "crossings": 22
    },
    {
      "kind": "k2",
      "id": 30,
      "pair": 0,
      "e": -0.29681621578316597,
      "ell": -0.2524852787828355,
      "t": 4.0040000000000004,
      "omega": 6.210966504566762,
      "measured": 6.210966504490772,
      "normalized": 0.8964757958348423,
      "crossings": 19
    },
    {
      "kind": "k4",
      "id": 7,
      "pair": 0,
      "e": -0.09393363674092226,
      "ell": -0.3596156474824498,
      "t": 3.434,
      "omega": 8.754740910765042,
      "measured": 8.754740921519499,
      "normalized": 0.6921230400668615,
      "crossings": 29
    },
    {
      "kind": "k4",
      "id": 12,
      "pair": 2,
      "e": -0.061364803307916715,
      "ell": -0.022996121997455127,
      "t": 3.492,
      "omega": 7.101085276282939,
      "measured": 7.101085292423383,
      "normalized": 0.5613900833035035,
      "crossings": 24
    },
    {
      "kind": "k4",
      "id": 26,
      "pair": 2,
      "e": -0.1361880202196,
      "ell": -0.0059830839961103645,
      "t": 3.164,
      "omega": 8.371937896232078,
      "measured": 8.371937900836834,
      "normalized": 0.6618598045392939,
      "crossings": 28
    },
    {
      "kind": "k4",
      "id": 30,
      "pair": 0,
      "e": -0.28051552410069047,
      "ell": -0.40154687218785445,
      "t": 3.8360000000000003,
      "omega": 10.338280693534609,
      "measured": 10.338280695384226,
      "normalized": 0.8173128520428637,
      "crossings": 33
    },
    {
      "kind": "k6",
      "id": 26,
      "pair": 2,
      "e": -0.009872618110287917,
      "ell": -0.16642407956165275,
      "t": 3.105,
      "omega": 6.886789518431555,
      "measured": 6.8867899954705285,
      "normalized": 0.37570516980287,
      "crossings": 23
    },
    {
      "kind": "random",
      "id": 7,
      "pair": 0,
      "e": -0.12568432545022934,
      "ell": -0.37445588125499274,
      "t": 3.447,
      "omega": 8.514913570661351,
      "measured": 8.514913573977624,
      "normalized": 0.7602336426389997,
      "crossings": 28
    },
    {
      "kind": "random",
      "id": 12,
      "pair": 2,
      "e": -0.10658919340283912,
      "ell": -0.009888130496253034,
      "t": 3.491,
      "omega": 7.858533751854533,
      "measured": 7.858533767585954,
      "normalized": 0.6346923613826008,
      "crossings": 26
    },
    {
      "kind": "random",
      "id": 19,
      "pair": 0,
      "e": -0.034724473651248894,
      "ell": 0.06377608503125863,
      "t": 3.6350000000000002,
      "omega": 6.267742273837078,
      "measured": 6.267742302014744,
      "normalized": 0.5113794786310109,
      "crossings": 20
    },
    {
      "kind": "random",
      "id": 23,
      "pair": 2,
      "e": -0.2223129961378082,
      "ell": 0.0023132995937115985,
      "t": 4.056,
      "omega": 9.530644066598855,
      "measured": 9.530644068565193,
      "normalized": 0.7182489792652658,
      "crossings": 30
    },
    {
      "kind": "random",
      "id": 26,
      "pair": 2,
      "e": -0.1490582944607826,
      "ell": -0.006511863621018674,
      "t": 3.158,
      "omega": 8.506144098296579,
      "measured": 8.506144104017626,
      "normalized": 0.6757367591732171,
      "crossings": 28
    },
    {
      "kind": "random",
      "id": 30,
      "pair": 0,
      "e": -0.46052503343270956,
      "ell": -0.45113524381787795,
      "t": 3.8160000000000003,
      "omega": 12.008205970485799,
      "measured": 12.008205967060485,
      "normalized": 0.8580583806323209,
      "crossings": 39
    }
  ]
}
~~~
