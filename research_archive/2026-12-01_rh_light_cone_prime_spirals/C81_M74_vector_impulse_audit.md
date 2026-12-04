# C81 — Independent M74 work and angular-impulse certification, 2026-12-04

Physical hypothesis: an original dimer inside an isolated, permanently confined trimer might retain its own oscillator through symmetry or conserved action. Test the actual M74 capture states and their differential-force impulse rather than count more captures.

Preflight: AGENTS, research state/log/protocol, continuity protocol (relevant excerpts), Cathedral CI 47419348069 PASS (unrelated), BOARD M74, C80 and integration 6fc0b76 read. Historical auxiliary search incomplete. User physical-discovery direction supersedes unrelated Cathedral queue. M74 assigned this lane independent replay; C80 already independently checked M73 but did not integrate the vector torque ledger or reproduce all four M74 guard states.

Derivation: equal masses m, a=q0-q1, u=da/dt, L=m a×u/2, e=m|u|²/4+V01. Central pair forces contribute no torque; external differential force F02-F12 gives dL/dt=a×(F02-F12)/2 and de/dt=u·(F02-F12)/2. Integrated vector torque, not the integral of its magnitude, is the correct check. If L is bounded or near zero this does not imply action stability. For an exactly isolated trimer with E3<-max(wij), the finite-range graph cannot disconnect; negative pair binding requires the stronger sufficient criterion E3<-(w02+w12), as PA73 already established. Neither guard proves an isolated radial action invariant. The original M74 controls switch off both outer forces at same q,v; not total-energy matched. No arithmetic inputs, no zeta or prime modes prescribed.

Independent JS velocity-Verlet capture replay of M74 (same preparations and guard; do not extrapolate to new materials), independent RK4 observation and trapezoidal work/torque integration over 120 dimensionless time units with two time steps, four Hann windows. Energy and both work/torque residuals checked, all full pair energies crossed zero, isolated controls retain energies. Peak search restricted to angular frequencies below ~22 (one deliberate difference from M74); lowest bin is drift, not a mode. Long-time trajectory enclosure not established, and numerical phase agreement not required by finite ledger assertions. Investigator-selected material laws, dimensionless units, staged preparations, windows and tolerances; control is force isolation, not matched energy. No laboratory validation or discovery claim. M74 strong-coupling model-specific negative persistence receipt supported. P1/G1 OPEN. Manager handoff: accept vector impulse ledger at numerical accuracy only, keep exact identity separate; follow M74 collision-map pivot, do not repeat capture sweeps. A possible distinct control later is identical harmonic cross springs, where sum of outer quadratic potentials separates exactly in Jacobi coordinates, versus symmetry-breaking unequal stiffness and anharmonic power-law controls; not evidence of an autonomous hierarchy.

Reproduction (Node.js, executed in this session; not CI):
~~~javascript
function certificate(){
const R=Math.SQRT2, pairs=n=>{let p=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)p.push([i,j]);return p};
let seed=731204;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const norm=x=>Math.hypot(...x), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),sub=(a,b)=>a.map((x,i)=>x-b[i]),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],vec=(a,i)=>Array.from(a.slice(3*i,3*i+3));
function center(q,v){q=q.slice();v=v.slice();for(let d=0;d<3;d++){let a=0,b=0,n=q.length/3;for(let i=0;i<n;i++){a+=q[3*i+d];b+=v[3*i+d]}for(let i=0;i<n;i++){q[3*i+d]-=a/n;v[3*i+d]-=b/n}}return [q,v]}
function potential(r2,k,w){let x=r2/2;return x>=1?0:2*k*2**k*w*(1-x)**k*((k-1)/(2*k)-x)}
function model(n,k,w){let ps=pairs(n),B=w.map(x=>2*k*2**k*x);return {
 force(q,f){f.fill(0);for(let l=0;l<ps.length;l++){let [i,j]=ps[l];i*=3;j*=3;let a=q[i]-q[j],b=q[i+1]-q[j+1],c=q[i+2]-q[j+2],x=(a*a+b*b+c*c)/2;if(x>=1||!B[l])continue;let z=-B[l]*(1-x)**(k-1)*(k+1)*(x-.5);f[i]+=z*a;f[i+1]+=z*b;f[i+2]+=z*c;f[j]-=z*a;f[j+1]-=z*b;f[j+2]-=z*c}},
 energy(q,v){let e=dot(v,v)/2;for(let l=0;l<ps.length;l++){let [i,j]=ps[l],d=sub(vec(q,i),vec(q,j));e+=potential(dot(d,d),k,w[l])}return e}
}}
function capture(q0,v0,k,w,dt,T){let q=Float64Array.from(q0),v=Float64Array.from(v0),n=q.length/3,ps=pairs(n),m=model(n,k,w),f=q.slice();m.force(q,f);let E=m.energy(q,v),err=0;
for(let s=0;s<=Math.round(T/dt);s++){if(s%Math.round(.02/dt)===0){err=Math.max(err,Math.abs(m.energy(q,v)-E));for(let i=0;i<n;i++){let ids=Array.from({length:n},(_,j)=>j).filter(j=>j!==i),c=[0,0,0],cv=[0,0,0];for(let j of ids)for(let d=0;d<3;d++){c[d]+=q[3*j+d]/(n-1);cv[d]+=v[3*j+d]/(n-1)}
let e=0,W=0;for(let j of ids){let u=sub(vec(v,j),cv);e+=dot(u,u)/2}for(let l=0;l<ps.length;l++){let [j,h]=ps[l];if(j===i||h===i)continue;let d=sub(vec(q,j),vec(q,h));e+=potential(dot(d,d),k,w[l]);W=Math.max(W,w[l])}
let r=sub(vec(q,i),c),u=sub(vec(v,i),cv);if(e<(n===3?0:-W)-.015&&norm(r)>n*R&&dot(r,u)>0)return {i,e,q:ids.flatMap(j=>sub(vec(q,j),c)),v:ids.flatMap(j=>sub(vec(v,j),cv)),w:ps.map((p,l)=>({p,w:w[l]})).filter(x=>!x.p.includes(i)).map(x=>x.w),err}
}}if(s===Math.round(T/dt))break;for(let j=0;j<q.length;j++){v[j]+=dt*f[j]/2;q[j]+=dt*v[j]}m.force(q,f);for(let j=0;j<q.length;j++)v[j]+=dt*f[j]/2}
return {i:-1,err}}
let inputs=[];for(let i=0;i<28;i++){let b=(rand()-.5)*1.1,c=(rand()-.5)*1.2,s=.6+.4*rand(),h=2.4+1.1*rand(),third=.6+.45*rand();inputs.push(center([-3,b/2,(rand()-.5)*.65,3,-b/2,(rand()-.5)*.65,c,h,(rand()-.5)*.9],[s,0,(rand()-.5)*.14,-s,0,(rand()-.5)*.14,0,-third,(rand()-.5)*.14]))}
let caps=[],counts=[],runs=0,assemblyErr=0;function take(...args){runs++;let z=capture(...args);assemblyErr=Math.max(assemblyErr,z.err);return z}
for(let [kind,k] of [["k2",2],["k4",4],["k6",6],["random",4]]){let parents=[];for(let j=0;j<inputs.length;j++){let [q,v]=inputs[j],w=Array.from({length:3},()=>kind==="random"?.8+.4*rand():1),a=take(q,v,k,w,.002,12),b=take(q,v,k,w,.001,12);if(b.i>=0&&a.i===b.i)parents.push({j,...b})}
let ncap=0;for(let l=0;l<24&&parents.length;l++){let p=parents[l%parents.length],ang=2*Math.PI*rand(),u=[Math.cos(ang),Math.sin(ang),0],theta=.8+1.4*rand(),vd=[-Math.sin(ang)*Math.cos(theta),Math.cos(ang)*Math.cos(theta),Math.sin(theta)],a=3+.6*rand(),b=3+.6*rand(),s=.35+.4*rand(),t=.35+.4*rand(),off=()=>.28*(rand()-.5);
let [q,v]=center(p.q.concat(u.map(x=>a*x+off()),vd.map(x=>b*x+off())),p.v.concat(u.map(x=>-s*x+off()*.3),vd.map(x=>-t*x+off()*.3)));let w=[p.w[0],...Array.from({length:5},()=>kind==="random"?.8+.4*rand():1)];let z=take(q,v,k,w,.001,24);if(z.i>=2){caps.push({kind,k,l,parent:p.j,...z});ncap++}}
counts.push([kind,parents.length,ncap])}
function observe(c,dt,iso){let {k}=c,w=c.w.slice();if(iso)w[1]=w[2]=0;let m=model(3,k,w),ext=model(3,k,[0,w[1],w[2]]),N=9,y=Float64Array.from([...c.q,...c.v]),a=y.slice(),b=y.slice(),d=y.slice(),g=y.slice(),z=y.slice(),f=new Float64Array(N),fe=f.slice();
function rhs(y,r){let q=y.subarray(0,N),v=y.subarray(N);m.force(q,f);r.set(v,0);r.set(f,N)}
let E0=m.energy(y.subarray(0,N),y.subarray(N)),emin=Infinity,emax=-Infinity,maxE=0,maxW=0,maxJ=0,maxShort=0,work=0,torque=[0,0,0],prev=null,prevJ=null,e0,L0,samples=[];
for(let s=0;s<=Math.round(120/dt);s++){let q=y.subarray(0,N),v=y.subarray(N),x=sub(vec(q,0),vec(q,1)),u=sub(vec(v,0),vec(v,1)),e=dot(u,u)/4+potential(dot(x,x),k,w[0]),L=cross(x,u).map(t=>t/2);ext.force(q,fe);let F=sub(vec(fe,0),vec(fe,1)),pow=dot(u,F)/2,tau=cross(x,F).map(t=>t/2);
if(s===0){e0=e;L0=L}else{work+=dt*(pow+prev)/2;for(let j=0;j<3;j++)torque[j]+=dt*(tau[j]+prevJ[j])/2}
prev=pow;prevJ=tau;let wr=Math.abs(e-e0-work),jr=norm(L.map((x,j)=>x-L0[j]-torque[j]));maxW=Math.max(maxW,wr);maxJ=Math.max(maxJ,jr);if(s*dt<=10)maxShort=Math.max(maxShort,wr,jr);
if(s%Math.round(.02/dt)===0){maxE=Math.max(maxE,Math.abs(m.energy(q,v)-E0));emin=Math.min(emin,e);emax=Math.max(emax,e);samples.push(norm(x))}
if(s===Math.round(120/dt))break;
rhs(y,a);for(let i=0;i<2*N;i++)z[i]=y[i]+dt*a[i]/2;rhs(z,b);for(let i=0;i<2*N;i++)z[i]=y[i]+dt*b[i]/2;rhs(z,d);for(let i=0;i<2*N;i++)z[i]=y[i]+dt*d[i];rhs(z,g);for(let i=0;i<2*N;i++)y[i]+=dt*(a[i]+2*b[i]+2*d[i]+g[i])/6}
function peak(x){let n=x.length,mu=x.reduce((s,z)=>s+z,0)/n,h=x.map((z,i)=>(z-mu)*(.5-.5*Math.cos(2*Math.PI*i/(n-1)))),best=0,idx=0;for(let j=1;j<Math.ceil(n*.02*22/(2*Math.PI));j++){let a=0,b=0;for(let i=0;i<n;i++){let t=2*Math.PI*j*i/n;a+=h[i]*Math.cos(t);b+=h[i]*Math.sin(t)}if(a*a+b*b>best){best=a*a+b*b;idx=j}}return 2*Math.PI*idx/(n*.02)}
let peaks=Array.from({length:4},(_,j)=>peak(samples.slice(Math.floor(j*samples.length/4),Math.floor((j+1)*samples.length/4))));
return {dt,iso,e0,emin,emax,maxE,maxW,maxJ,maxShort,peaks}}
const records=caps.map(c=>({kind:c.kind,trial:c.l,parent:c.parent,e:c.e,w:c.w,obs:[false,true].flatMap(iso=>[.002,.001].map(dt=>observe(c,dt,iso)))}));
const expected=[-1.3189882294641713,-1.1500727223743288,-1.4188506404186576,-1.060062064945447];
let errors=records.map((r,i)=>Math.abs(r.e-expected[i]));if(records.length!==4||errors.some(x=>x>1e-7))throw Error("Capture mismatch "+JSON.stringify({counts,records,errors}));
if(records.some(r=>r.obs.some(o=>o.maxE>.002||o.maxW>.002||o.maxJ>.002||(!o.iso&&!(o.emin<0&&o.emax>0))||(o.iso&&o.emax-o.emin>.001))))throw Error("Ledger failed "+JSON.stringify(records));
return {counts,runs,assemblyErr,errors,records}
}
console.log(JSON.stringify(certificate(),null,2))
~~~

Executed receipt:
~~~json
{
  "counts": [
    [
      "k2",
      14,
      2
    ],
    [
      "k4",
      7,
      1
    ],
    [
      "k6",
      7,
      0
    ],
    [
      "random",
      6,
      1
    ]
  ],
  "runs": 320,
  "assemblyErr": 0.0009132674594473089,
  "errors": [
    2.2426505097428162e-14,
    4.3942627314663696e-13,
    3.042011087472929e-14,
    7.316369732279782e-12
  ],
  "records": [
    {
      "kind": "k2",
      "trial": 11,
      "parent": 18,
      "e": -1.3189882294641937,
      "w": [
        1,
        1,
        1
      ],
      "obs": [
        {
          "dt": 0.002,
          "iso": false,
          "e0": -0.25022952133132415,
          "emin": -0.997652808529681,
          "emax": 0.5168462275834831,
          "maxE": 0.000013554422094497198,
          "maxW": 0.000020088828956099647,
          "maxJ": 0.00004152971725480065,
          "maxShort": 0.000013361611880952085,
          "peaks": [
            0.41887902047863906,
            6.702064327658225,
            6.492624817418905,
            0.8371999076854878
          ]
        },
        {
          "dt": 0.001,
          "iso": false,
          "e0": -0.25022952133132415,
          "emin": -0.9764198078434806,
          "emax": 0.541212102238738,
          "maxE": 0.00000601047087833706,
          "maxW": 0.00000822011520107413,
          "maxJ": 0.000006956404085600382,
          "maxShort": 0.0000033403579623447754,
          "peaks": [
            0.41887902047863906,
            0.41887902047863906,
            7.120943348136865,
            0.20929997692137195
          ]
        },
        {
          "dt": 0.002,
          "iso": true,
          "e0": -0.25022952133132415,
          "emin": -0.2502295242618716,
          "emax": -0.25022952128177767,
          "maxE": 2.9305483595365445e-9,
          "maxW": 2.9305474713581248e-9,
          "maxJ": 2.3231605299338465e-11,
          "maxShort": 3.325199560144654e-10,
          "peaks": [
            6.073745796940267,
            6.073745796940267,
            6.073745796940267,
            6.0696993307197875
          ]
        },
        {
          "dt": 0.001,
          "iso": true,
          "e0": -0.25022952133132415,
          "emin": -0.25022952142580723,
          "emax": -0.2502295213280622,
          "maxE": 9.44797573509959e-11,
          "maxW": 9.449357962765248e-11,
          "maxJ": 9.266576088341525e-13,
          "maxShort": 1.3628209671878722e-11,
          "peaks": [
            6.073745796940267,
            6.073745796940267,
            6.073745796940267,
            6.0696993307197875
          ]
        }
      ]
    },
    {
      "kind": "k2",
      "trial": 14,
      "parent": 1,
      "e": -1.1500727223747682,
      "w": [
        1,
        1,
        1
      ],
      "obs": [
        {
          "dt": 0.002,
          "iso": false,
          "e0": 0.08753052558139374,
          "emin": -0.9572605942248588,
          "emax": 0.8435932891682709,
          "maxE": 0.000023325946829411137,
          "maxW": 0.00003344081530787246,
          "maxJ": 0.000024425704286187693,
          "maxShort": 0.000014758451387826554,
          "peaks": [
            2.7227136331111543,
            2.5132741228718345,
            0.6283185307179586,
            6.4882992845625305
          ]
        },
        {
          "dt": 0.001,
          "iso": false,
          "e0": 0.08753052558139374,
          "emin": -0.8803343891399537,
          "emax": 0.8435719637766439,
          "maxE": 0.000008723302626911789,
          "maxW": 0.000011389720027565886,
          "maxJ": 0.000005359422488229283,
          "maxShort": 0.0000029998837096645303,
          "peaks": [
            2.7227136331111543,
            2.5132741228718345,
            1.4660765716752369,
            1.2557998615282318
          ]
        },
        {
          "dt": 0.002,
          "iso": true,
          "e0": 0.08753052558139374,
          "emin": 0.08753052558139374,
          "emax": 0.08753052558139374,
          "maxE": 0,
          "maxW": 0,
          "maxJ": 1.5464251760940324e-11,
          "maxShort": 8.29518242976647e-14,
          "peaks": [
            0.20943951023931953,
            0.20943951023931953,
            0.20943951023931953,
            0.20929997692137195
          ]
        },
        {
          "dt": 0.001,
          "iso": true,
          "e0": 0.08753052558139374,
          "emin": 0.08753052558139374,
          "emax": 0.08753052558139374,
          "maxE": 0,
          "maxW": 0,
          "maxJ": 8.856760064576096e-12,
          "maxShort": 2.970665814786573e-13,
          "peaks": [
            0.20943951023931953,
            0.20943951023931953,
            0.20943951023931953,
            0.20929997692137195
          ]
        }
      ]
    },
    {
      "kind": "k4",
      "trial": 18,
      "parent": 18,
      "e": -1.4188506404186272,
      "w": [
        1,
        1,
        1
      ],
      "obs": [
        {
          "dt": 0.002,
          "iso": false,
          "e0": -0.752396098882025,
          "emin": -0.9846037741835427,
          "emax": 0.4202476840264766,
          "maxE": 2.7387085843599834e-7,
          "maxW": 0.00007954621868988543,
          "maxJ": 0.00005086103441686414,
          "maxShort": 0.00005186316259266077,
          "peaks": [
            12.356931104119854,
            11.938052083641214,
            0.20943951023931953,
            0.20929997692137195
          ]
        },
        {
          "dt": 0.001,
          "iso": false,
          "e0": -0.752396098882025,
          "emin": -0.958579513492675,
          "emax": 0.495423004432369,
          "maxE": 8.209619206667185e-9,
          "maxW": 0.000019318849363347823,
          "maxJ": 0.000012907795162287855,
          "maxShort": 0.000012972130441490926,
          "peaks": [
            0.20943951023931953,
            0.20943951023931953,
            0.20943951023931953,
            11.092898776832714
          ]
        },
        {
          "dt": 0.002,
          "iso": true,
          "e0": -0.752396098882025,
          "emin": -0.7523961285223093,
          "emax": -0.7523960988077945,
          "maxE": 2.9640283782939036e-8,
          "maxW": 2.9640684573450926e-8,
          "maxJ": 8.595026855226659e-11,
          "maxShort": 2.774373619729431e-9,
          "peaks": [
            12.147491593880535,
            12.147491593880535,
            12.147491593880535,
            12.139398661439575
          ]
        },
        {
          "dt": 0.001,
          "iso": true,
          "e0": -0.752396098882025,
          "emin": -0.7523960998182859,
          "emax": -0.7523960988763756,
          "maxE": 9.36262734008153e-10,
          "maxW": 9.362907116283736e-10,
          "maxJ": 2.741767514319063e-12,
          "maxShort": 9.664946620802084e-11,
          "peaks": [
            12.147491593880535,
            12.147491593880535,
            12.147491593880535,
            12.139398661439575
          ]
        }
      ]
    },
    {
      "kind": "random",
      "trial": 18,
      "parent": 1,
      "e": -1.0600620649381307,
      "w": [
        0.9758158470503986,
        1.0317420898005367,
        0.8711053282022476
      ],
      "obs": [
        {
          "dt": 0.002,
          "iso": false,
          "e0": 0.04105965458207994,
          "emin": -0.9271274812517536,
          "emax": 0.7838001035336312,
          "maxE": 2.9512279642318617e-7,
          "maxW": 0.00010736784390363852,
          "maxJ": 0.0000702271941599534,
          "maxShort": 0.00010015410848029926,
          "peaks": [
            11.309733552923255,
            0.20943951023931953,
            1.6755160819145563,
            0.6278999307641159
          ]
        },
        {
          "dt": 0.001,
          "iso": false,
          "e0": 0.04105965458207994,
          "emin": -0.9321835767624054,
          "emax": 0.6830525844167399,
          "maxE": 8.523744376986997e-9,
          "maxW": 0.00002687561940861727,
          "maxJ": 0.00001616861187031444,
          "maxShort": 0.00002501782189312518,
          "peaks": [
            0.41887902047863906,
            0.6283185307179586,
            0.20943951023931953,
            0.20929997692137195
          ]
        },
        {
          "dt": 0.002,
          "iso": true,
          "e0": 0.04105965458207994,
          "emin": 0.04105954126901967,
          "emax": 0.04105965721707183,
          "maxE": 1.133130506092428e-7,
          "maxW": 1.1333248339795432e-7,
          "maxJ": 5.349021074837212e-10,
          "maxShort": 9.711820680990968e-9,
          "peaks": [
            9.42477796076938,
            9.42477796076938,
            9.42477796076938,
            9.418498961461738
          ]
        },
        {
          "dt": 0.001,
          "iso": true,
          "e0": 0.04105965458207994,
          "emin": 0.04105965103089515,
          "emax": 0.04105965475111861,
          "maxE": 3.5511814600042158e-9,
          "maxW": 3.552440563936443e-9,
          "maxJ": 1.68323160546362e-11,
          "maxShort": 3.127322845131175e-10,
          "peaks": [
            9.42477796076938,
            9.42477796076938,
            9.42477796076938,
            9.418498961461738
          ]
        }
      ]
    }
  ]
}
~~~
