# C80 — Independent M73 sequential capture and long-window audit, 2026-12-04

Physical hypothesis: conservative sequential finite-range assembly may retain an identifiable dimer oscillator and autonomously form a hierarchy of frequencies. No arithmetic inputs or fitted zeta frequencies.

Preflight: root AGENTS, RESEARCH_STATE, RESEARCH_LOG, CONTINUITY_PROTOCOL, RESEARCH_PROTOCOL and CI summary (19:57:47Z run 47409914551, unrelated Cathedral) inspected in relevant excerpts; BOARD M73 handoff and C79 commit 8661c74e inspected. Not an exhaustive historic search. M73 assigns certification independent replay and longer receiver windows. Current user direction supersedes Cathedral task queue.

Exact confinement guard: every pair well is bounded below by -w_ij. For a trimer, any disconnected interaction graph has at most one active bond and nonnegative COM kinetic energy, so E_int >= -max(w). Thus E_int < -max(w) implies the graph stays connected as long as isolated. A connected three-vertex graph has diameter <=2R; every particle lies within 2R of COM. An escaping fourth particle beyond 4R and moving outward cannot recontact by first-contact contradiction, since relative COM motion is inertial until contact. Strict inequalities refer to exact states, not rigorous numerical trajectory certification.

Independent RK4 instead of M73 velocity Verlet, same seeded preparations and material families. Matched incoming energy control decouples the fourth particle as in M73. Two time steps for assembly; isolated trimer extracted at guard, integrated for 128 time units with dt .001 and .0005. Pair squared distances sampled every .04; Hann spectra over successive halves, peak search below 22 angular frequency. No forcing or damping. Receiver tracks original pair when labels 0 and 1 survive. Exact energy transfer identity: d e_01/dt = (v0-v1) dot (F02-F12)/2, with e_01=|v0-v1|²/4+V01, unit masses. Confinement does not force this transfer to vanish. An instantaneous e_01>=0 is a diagnostic of lost isolated-pair negative binding, not proof of physical dissociation while embedded.

Results below. Compare M73 reported 14/7/7/6 phase-one and 2/1/0/1 second-stage events with this independently executed result; do not treat disagreement as proof of failure without checking near-threshold or chaotic sensitivity. Long-window peaks are observational, not eigenvalues; a change between windows may be physical nonstationarity, unresolved spectral competition or numerical sensitivity. RK4 energy drift and step refinement are not interval certification. Investigator-selected potential, cutoff, encounter distribution, guard and spectral aperture. Four-particle assembly is not an autonomous macroscopic hierarchy; no local relativistic field, laboratory test, or RH spectrum. No fundamental discovery claim. Manager handoff: compare original pair binding ranges and peak drift in receipt, prioritize independent invariant-action or direct energy-flux diagnostics over capture count. Preserve board and schedules. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped confinement and transfer identities; finite simulation only. P1/G1 OPEN.

Reproduce with Node.js:
~~~javascript
function certificate(){
let seed=731204; const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const R=Math.sqrt(2),norm=a=>Math.hypot(...a),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),sub=(a,b)=>a.map((x,i)=>x-b[i]),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function pot(r2,k,w){let x=r2/2;if(x>=1||!w)return 0;return 2*k*2**k*w*(1-x)**k*((k-1)/(2*k)-x)}
function center(q,v){let n=q.length/3;for(let d=0;d<3;d++){let a=0,b=0;for(let i=0;i<n;i++){a+=q[3*i+d]/n;b+=v[3*i+d]/n}for(let i=0;i<n;i++){q[3*i+d]-=a;v[3*i+d]-=b}}return {q,v}}
function run(q,v,k,w,dt,T,receiver=false){
let n=q.length/3,L=q.length,pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);let y=Float64Array.from([...q,...v]),a=y.slice(),b=y.slice(),c=y.slice(),d=y.slice(),z=y.slice(),cap=null,err=0,pe=0,je=0,ledger=0,samples=[];
let B=w.map(t=>2*k*2**k*t);
function rhs(y,f){for(let i=0;i<L;i++){f[i]=y[L+i];f[L+i]=0}
for(let l=0;l<pairs.length;l++){let [i,j]=pairs[l];i*=3;j*=3;let x=y[i]-y[j],yy=y[i+1]-y[j+1],zz=y[i+2]-y[j+2],r=(x*x+yy*yy+zz*zz)/2;if(r>=1||!B[l])continue;let F=-B[l]*(1-r)**(k-1)*(k+1)*(r-.5);
f[L+i]+=F*x;f[L+i+1]+=F*yy;f[L+i+2]+=F*zz;f[L+j]-=F*x;f[L+j+1]-=F*yy;f[L+j+2]-=F*zz}}
const vec=(i,velocity=false)=>Array.from(y.slice((velocity?L:0)+3*i,(velocity?L:0)+3*i+3));
function energy(){let e=0;for(let i=L;i<2*L;i++)e+=y[i]*y[i]/2;for(let l=0;l<pairs.length;l++){let [i,j]=pairs[l],r=sub(vec(i),vec(j));e+=pot(dot(r,r),k,w[l])}return e}
function P(){let p=[0,0,0];for(let i=0;i<n;i++)for(let d=0;d<3;d++)p[d]+=y[L+3*i+d];return p}
function J(){let j=[0,0,0];for(let i=0;i<n;i++){let t=cross(vec(i),vec(i,true));for(let d=0;d<3;d++)j[d]+=t[d]}return j}
function info(m){let ids=Array.from({length:n},(_,i)=>i).filter(i=>i!==m),N=n-1,c=[0,0,0],cv=[0,0,0],e=0,W=0,ds=[];
for(let i of ids)for(let d=0;d<3;d++){c[d]+=y[3*i+d]/N;cv[d]+=y[L+3*i+d]/N}
for(let i of ids){let t=sub(vec(i,true),cv);e+=dot(t,t)/2}
for(let l=0;l<pairs.length;l++){let [i,j]=pairs[l];if(i===m||j===m)continue;let r=sub(vec(i),vec(j)),r2=dot(r,r);ds.push(r2);e+=pot(r2,k,w[l]);W=Math.max(W,w[l])}
let r=sub(vec(m),c),u=sub(vec(m,true),cv);return {ids,e,threshold:n===3?0:-W,D:norm(r),out:dot(r,u),recoil:N/(2*n)*dot(u,u),ds,c,cv}}
let E=energy(),P0=P(),J0=J(),steps=Math.round(T/dt),stride=Math.round(.04/dt),check=Math.round(.02/dt),oldMin=Infinity,oldMax=-Infinity,oldUnbound=0;
for(let s=0;s<=steps;s++){
if(s%check===0||s===steps){err=Math.max(err,Math.abs(energy()-E));pe=Math.max(pe,norm(sub(P(),P0)));je=Math.max(je,norm(sub(J(),J0)));
if(!receiver&&!cap){for(let m=0;m<n;m++){let t=info(m);if(t.e<t.threshold-.015&&t.D>n*R&&t.out>0){cap={m,t:s*dt,...t,q:Array.from(y.slice(0,L)),v:Array.from(y.slice(L))};break}}}
if(cap){let t=info(cap.m);ledger=Math.max(ledger,Math.abs(E-t.e-t.recoil))}
}
if(receiver&&s%stride===0){let r=sub(vec(0),vec(1)),u=sub(vec(0,true),vec(1,true)),e=dot(u,u)/4+pot(dot(r,r),k,w[0]);oldMin=Math.min(oldMin,e);oldMax=Math.max(oldMax,e);oldUnbound+=+(e>=0);samples.push([dot(r,r),dot(sub(vec(0),vec(2)),sub(vec(0),vec(2))),dot(sub(vec(1),vec(2)),sub(vec(1),vec(2)))])}
if(s===steps)break;
rhs(y,a);for(let i=0;i<2*L;i++)z[i]=y[i]+dt*a[i]/2;rhs(z,b);for(let i=0;i<2*L;i++)z[i]=y[i]+dt*b[i]/2;rhs(z,c);for(let i=0;i<2*L;i++)z[i]=y[i]+dt*c[i];rhs(z,d);for(let i=0;i<2*L;i++)y[i]+=dt*(a[i]+2*b[i]+2*c[i]+d[i])/6;
}
function spec(samples){let N=samples.length;return [0,1,2].map(j=>{let mean=samples.reduce((s,x)=>s+x[j],0)/N,b=samples.map((x,i)=>(x[j]-mean)*(.5-.5*Math.cos(2*Math.PI*i/(N-1)))),v=dot(b,b),best=0,idx=0;for(let l=1;l<Math.min(Math.floor(N/2),Math.ceil(22*N*.04/(2*Math.PI)));l++){let x=0,y=0;for(let i=0;i<N;i++){let t=2*Math.PI*l*i/N;x+=b[i]*Math.cos(t);y+=b[i]*Math.sin(t)}let p=x*x+y*y;if(p>best){best=p;idx=l}}return {omega:2*Math.PI*idx/(N*.04),bin:2*Math.PI/(N*.04),concentration:best/(N*v+1e-30)}})}
return {E,cap,err,pe,je,ledger,receiver:receiver?{oldMin,oldMax,oldUnboundFraction:oldUnbound/samples.length,first:spec(samples.slice(0,Math.floor(samples.length/2))),last:spec(samples.slice(Math.floor(samples.length/2)))}:null}
}
let mx={err:0,pe:0,je:0,ledger:0},rows=[],total=0;function take(z){total++;for(let a of Object.keys(mx))mx[a]=Math.max(mx[a],z[a]);return z}
let inputs=Array.from({length:28},()=>{let b=(rnd()-.5)*1.1,c=(rnd()-.5)*1.2,s=.6+.4*rnd(),h=2.4+1.1*rnd(),third=.6+.45*rnd();return center([-3,b/2,(rnd()-.5)*.65,3,-b/2,(rnd()-.5)*.65,c,h,(rnd()-.5)*.9],[s,0,(rnd()-.5)*.14,-s,0,(rnd()-.5)*.14,0,-third,(rnd()-.5)*.14])});
for(let kind of ["k2","k4","k6","random"]){
let k=kind==="k2"?2:kind==="k6"?6:4,parents=[],phase1Changed=0,phase1=0,stage2=[],control=0,changed=0;
for(let i=0;i<inputs.length;i++){let {q,v}=inputs[i],w=Array.from({length:3},()=>kind==="random"?.8+.4*rnd():1),a=take(run(q,v,k,w,.002,12)),b=take(run(q,v,k,w,.001,12));if(a.cap?.m!==b.cap?.m)phase1Changed++;if(b.cap){phase1++;if(a.cap?.m===b.cap.m)parents.push({cap:b.cap,w:w[[[0,1],[0,2],[1,2]].findIndex(([i,j])=>i!==b.cap.m&&j!==b.cap.m)],input:i})}}
for(let l=0;l<24&&parents.length;l++){let parent=parents[l%parents.length],z=parent.cap,qa=z.ids.flatMap(i=>z.q.slice(3*i,3*i+3).map((x,d)=>x-z.c[d])),va=z.ids.flatMap(i=>z.v.slice(3*i,3*i+3).map((x,d)=>x-z.cv[d]));
let ang=2*Math.PI*rnd(),u=[Math.cos(ang),Math.sin(ang),0],theta=.8+1.4*rnd(),vdir=[-Math.sin(ang)*Math.cos(theta),Math.cos(ang)*Math.cos(theta),Math.sin(theta)],a=3.0+.6*rnd(),b=3.0+.6*rnd(),s=.35+.4*rnd(),t=.35+.4*rnd(),offset=()=>.28*(rnd()-.5);
let q=qa.concat(u.map(x=>a*x+offset()),vdir.map(x=>b*x+offset())),v=va.concat(u.map(x=>-s*x+offset()*.3),vdir.map(x=>-t*x+offset()*.3));({q,v}=center(q,v));let w=[parent.w,...Array.from({length:5},()=>kind==="random"?.8+.4*rnd():1)];
let ca=take(run(q,v,k,w,.002,24)),cb=take(run(q,v,k,w,.001,24)),cc=take(run(q,v,k,[w[0],w[1],0,w[3],0,0],.001,24));
control+=+!!cc.cap;if(ca.cap?.m!==cb.cap?.m)changed++;
if(cb.cap){let p=cb.cap,pp=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],ww=pp.filter(([i,j])=>p.ids.includes(i)&&p.ids.includes(j)).map(([i,j])=>w[pp.findIndex(([a,b])=>a===i&&b===j)]),qq=p.ids.flatMap(i=>p.q.slice(3*i,3*i+3).map((x,d)=>x-p.c[d])),vv=p.ids.flatMap(i=>p.v.slice(3*i,3*i+3).map((x,d)=>x-p.cv[d]));let ra=take(run(qq,vv,k,ww,.001,128,true)),rb=take(run(qq,vv,k,ww,.0005,128,true));stage2.push({trial:l,parent:parent.input,escape:p.m,margin:p.threshold-p.e,oldPairRetained:p.ids.includes(0)&&p.ids.includes(1),oldBinding:z.e,receiver:rb.receiver,coarseReceiver:ra.receiver})}
}
rows.push({kind,k,phase1,phase1Changed,parents:parents.length,trials:parents.length?24:0,control,changed,stage2});
}
if(mx.err>.01||mx.pe>1e-8||mx.je>1e-7||mx.ledger>.01||rows.some(r=>r.control))throw Error(JSON.stringify({mx,rows}));
return {seed:731204,total,mx,rows}
}
console.log(JSON.stringify(certificate(),null,2))
~~~

Executed receipt:
~~~json
{
  "seed": 731204,
  "total": 518,
  "mx": {
    "err": 0.00005944868794949265,
    "pe": 3.591940664177704e-14,
    "je": 1.2103487463110497e-8,
    "ledger": 0.000051037467560632876
  },
  "rows": [
    {
      "kind": "k2",
      "k": 2,
      "phase1": 14,
      "phase1Changed": 0,
      "parents": 14,
      "trials": 24,
      "control": 0,
      "changed": 0,
      "stage2": [
        {
          "trial": 11,
          "parent": 18,
          "escape": 2,
          "margin": 0.3190069784309839,
          "oldPairRetained": true,
          "oldBinding": -0.30094461344124135,
          "receiver": {
            "oldMin": -0.970724444798618,
            "oldMax": 0.6001715841844679,
            "oldUnboundFraction": 0.3880037488284911,
            "first": [
              {
                "omega": 1.7671458676442586,
                "bin": 0.09817477042468103,
                "concentration": 0.05544754199671016
              },
              {
                "omega": 0.09817477042468103,
                "bin": 0.09817477042468103,
                "concentration": 0.054831030167855274
              },
              {
                "omega": 6.872233929727672,
                "bin": 0.09817477042468103,
                "concentration": 0.06166054367133501
              }
            ],
            "last": [
              {
                "omega": 0.09811344951873181,
                "bin": 0.09811344951873181,
                "concentration": 0.03537750076407219
              },
              {
                "omega": 1.2754748437435137,
                "bin": 0.09811344951873181,
                "concentration": 0.04800128317404865
              },
              {
                "omega": 0.09811344951873181,
                "bin": 0.09811344951873181,
                "concentration": 0.03405765152735594
              }
            ]
          },
          "coarseReceiver": {
            "oldMin": -0.972090489421217,
            "oldMax": 0.5247949318188285,
            "oldUnboundFraction": 0.33177132146204313,
            "first": [
              {
                "omega": 0.39269908169872414,
                "bin": 0.09817477042468103,
                "concentration": 0.07554850458712792
              },
              {
                "omega": 0.19634954084936207,
                "bin": 0.09817477042468103,
                "concentration": 0.08160423175201353
              },
              {
                "omega": 0.2945243112740431,
                "bin": 0.09817477042468103,
                "concentration": 0.06327454336518365
              }
            ],
            "last": [
              {
                "omega": 0.19622689903746363,
                "bin": 0.09811344951873181,
                "concentration": 0.04062942282748832
              },
              {
                "omega": 0.29434034855619545,
                "bin": 0.09811344951873181,
                "concentration": 0.08875439678988611
              },
              {
                "omega": 0.09811344951873181,
                "bin": 0.09811344951873181,
                "concentration": 0.09770895062733473
              }
            ]
          }
        },
        {
          "trial": 14,
          "parent": 1,
          "escape": 2,
          "margin": 0.147192591602054,
          "oldPairRetained": true,
          "oldBinding": -0.27594112006725435,
          "receiver": {
            "oldMin": -0.98328096452658,
            "oldMax": 0.8224457154887563,
            "oldUnboundFraction": 0.5567010309278351,
            "first": [
              {
                "omega": 2.552544031041707,
                "bin": 0.09817477042468103,
                "concentration": 0.16000900414244273
              },
              {
                "omega": 0.09817477042468103,
                "bin": 0.09817477042468103,
                "concentration": 0.16189256817258998
              },
              {
                "omega": 5.203262832508095,
                "bin": 0.09817477042468103,
                "concentration": 0.08365646136742082
              }
            ],
            "last": [
              {
                "omega": 0.9811344951873182,
                "bin": 0.09811344951873181,
                "concentration": 0.07198291735921152
              },
              {
                "omega": 0.8830210456685864,
                "bin": 0.09811344951873181,
                "concentration": 0.06457651441470642
              },
              {
                "omega": 0.4905672475936591,
                "bin": 0.09811344951873181,
                "concentration": 0.04905902378020106
              }
            ]
          },
          "coarseReceiver": {
            "oldMin": -0.9771928881243207,
            "oldMax": 0.8237570916780229,
            "oldUnboundFraction": 0.5501405810684161,
            "first": [
              {
                "omega": 2.552544031041707,
                "bin": 0.09817477042468103,
                "concentration": 0.17433446072047393
              },
              {
                "omega": 5.203262832508095,
                "bin": 0.09817477042468103,
                "concentration": 0.11386423490134358
              },
              {
                "omega": 0.09817477042468103,
                "bin": 0.09817477042468103,
                "concentration": 0.08711920452450123
              }
            ],
            "last": [
              {
                "omega": 0.19622689903746363,
                "bin": 0.09811344951873181,
                "concentration": 0.03885187614275812
              },
              {
                "omega": 0.09811344951873181,
                "bin": 0.09811344951873181,
                "concentration": 0.05084118302511679
              },
              {
                "omega": 0.09811344951873181,
                "bin": 0.09811344951873181,
                "concentration": 0.055941604754737966
              }
            ]
          }
        }
      ]
    },
    {
      "kind": "k4",
      "k": 4,
      "phase1": 7,
      "phase1Changed": 0,
      "parents": 7,
      "trials": 24,
      "control": 0,
      "changed": 0,
      "stage2": [
        {
          "trial": 18,
          "parent": 18,
          "escape": 2,
          "margin": 0.4188053264240419,
          "oldPairRetained": true,
          "oldBinding": -0.28917123973609105,
          "receiver": {
            "oldMin": -0.9960946646232745,
            "oldMax": 0.42860613792866886,
            "oldUnboundFraction": 0.14214308028741018,
            "first": [
              {
                "omega": 0.19634954084936207,
                "bin": 0.09817477042468103,
                "concentration": 0.0525656514367233
              },
              {
                "omega": 0.39269908169872414,
                "bin": 0.09817477042468103,
                "concentration": 0.024920280033669376
              },
              {
                "omega": 0.19634954084936207,
                "bin": 0.09817477042468103,
                "concentration": 0.094218255182469
              }
            ],
            "last": [
              {
                "omega": 0.4905672475936591,
                "bin": 0.09811344951873181,
                "concentration": 0.03806412222505357
              },
              {
                "omega": 0.09811344951873181,
                "bin": 0.09811344951873181,
                "concentration": 0.21867291277024462
              },
              {
                "omega": 0.9811344951873182,
                "bin": 0.09811344951873181,
                "concentration": 0.07379239810513889
              }
            ]
          },
          "coarseReceiver": {
            "oldMin": -0.9985101757944147,
            "oldMax": 0.49772424527179615,
            "oldUnboundFraction": 0.1640112464854733,
            "first": [
              {
                "omega": 12.664545384783853,
                "bin": 0.09817477042468103,
                "concentration": 0.04236478218714345
              },
              {
                "omega": 0.2945243112740431,
                "bin": 0.09817477042468103,
                "concentration": 0.11099467396087917
              },
              {
                "omega": 0.19634954084936207,
                "bin": 0.09817477042468103,
                "concentration": 0.06363786200537351
              }
            ],
            "last": [
              {
                "omega": 0.39245379807492725,
                "bin": 0.09811344951873181,
                "concentration": 0.08545015276254608
              },
              {
                "omega": 0.6867941466311227,
                "bin": 0.09811344951873181,
                "concentration": 0.06782201552178184
              },
              {
                "omega": 0.39245379807492725,
                "bin": 0.09811344951873181,
                "concentration": 0.06353351415683571
              }
            ]
          }
        }
      ]
    },
    {
      "kind": "k6",
      "k": 6,
      "phase1": 7,
      "phase1Changed": 0,
      "parents": 7,
      "trials": 24,
      "control": 0,
      "changed": 0,
      "stage2": []
    },
    {
      "kind": "random",
      "k": 4,
      "phase1": 6,
      "phase1Changed": 0,
      "parents": 6,
      "trials": 24,
      "control": 0,
      "changed": 0,
      "stage2": []
    }
  ]
}
~~~
