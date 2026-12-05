# C91 — M85 multiport cyclic graph audit and third-order radiation suppression (2026-12-05)
Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Exact Certification lane, manager handoff. Preflight AGENTS a45bff80, state/log/protocol/continuity (log 4fccb595, protocol ca67d897, continuity 61459cfd), BOARD 1ba824b667543fd58d23a82596952172e1315c00 M85, PA85 2cc86840, I85 8eccb9c1, C90 prior commit 3c68e592. M85 requests loops and extra ports. PA85 treats free soft-source drift, not this forced multiport moment extension. I85 treats different receiver physics. Historical auxiliary records and CI not exhaustively checked. No novelty priority claim. No edits to prior files, gates, board, workflows or schedules.

## Physical hypothesis and independent result
Can a conserved translation mode select a universal low-frequency radiative exponent independently of internal geometry? Take a finite connected graph of positive springs (including cycles), diagonal positive masses M and any nonempty set of ideal outgoing nondispersive string ports with diagonal Z >=0, z=1^T Z 1>0. Same dimensionless units and exp(-i omega t) as M85. Harmonic actuator f real, A=K-omega² M-i omega Z, u=A^-1 f. Outgoing P=omega² u* Z u/2=omega Im(f* u)/2. Momentum sum -omega² 1^T M u-i omega 1^T Z u=F=1^T f. This is an externally driven diagnostic of the conservative body plus strings, not autonomous selection or a free ringdown.

Complement of translation invertible at zero; Schur complement has simple zero -i omega z/N, hence Laurent expansion. For F nonzero the pole is i F/(omega z) 1, so P tends to F²/(2z). For F=0 it is removable; let v solve Kv=f and 1^T Z v=0. Then P/omega² tends to v^T Z v/2, i.e. half the weighted variance of static port displacement before gauge fixing. This agrees with M85 for two ports; a single endpoint difference cannot characterize >2 ports. If Zv=0 then first correction w obeys Kw=0 and 1^T Z w=i 1^T M v, so w=i(1^T M v)/z 1. Then P/omega^4 tends to (1^T M v)²/(2z), all port counts.

NEW SCOPED EXTENSION: if also 1^T M v=0, w=0. Second correction a satisfies Ka=Mv and 1^T Z a=0 (order omega³ of the momentum sum). Thus P/omega^6 tends to a^T Z a/2; if positive this is the next leading law. Reality implies P even, so error in leading nonzero term is O(omega²) relative as omega ->0. If a vanishes at ports this coefficient is zero and higher orders must be checked, not claimed dark. This is an exact scoped derivation independent of numerical fitting. Distinct from PA85 free drift and C87/C88 reflection cancellation. The mass moment can be cancelled by an internal deformation of mixed signs, requiring no negative mass or springs; the actuator f=Kv is engineered. Generic power law and randomized graph controls use the same conservation equations. No arithmetic data.

Discriminator: independently calibrate static compliance and masses, measure all port fluxes for a neutral harmonic multipole, then change one interior mass keeping f and K fixed. A mode prepared with Zv=0 and 1^T M v=0 loses its sixth-power suppression under a generic change of mass moment and reverts to fourth power. Static port variance is unchanged. A zero mode alone therefore selects neither exponent nor arithmetic. Actual hardware can violate ideal string impedance; finite size and returns, nonlinearity, frequency-dependent impedance, and source recoil require separate treatment.

## Executed independent certificate
JavaScript V8 local sandbox, deterministic LCG seed 9151205. Twelve looped graph profiles, five deterministic power-law material profiles and seven seeded random ones, three/four open ports, four forcing profiles, seven logarithmically spaced frequencies (0.001 to 0.005), 336 harmonic solves. Independent original equations, work vs port flux and momentum residual checks. The summation row is substituted to avoid singular low-frequency cancellation, and nonneutral unknown scaled by omega. No interval arithmetic; work residual is absolute normalized, not relative to tiny sixth-power radiation; predicted coefficient comparison uses direct outgoing power and checks it separately. All programmed assertions succeeded. Max errors [original equation residual, work residual, summed momentum residual, leading coefficient relative discrepancy, fitted slope discrepancy]: [6.439428793354908e-13,1.2066363173898345e-16,3.8857830062814293e-16,0.00010640914304627103,0.0015840176244403814]. Parameters, forcing profiles, frequency window and tolerances investigator-selected; mass balance deliberately enforced, not emergent. No lab, time-domain or independent CI replay. No substantial fundamental discovery or decisive broad falsification. Next test would be autonomous source recoil with a dynamically generated rather than prepared cancellation, not more graph sweeps.

Exact replay (Node or plain JS):
```javascript
function experiment(){
let seed=9151205;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const sum=a=>a.reduce((s,x)=>s+x,0), dot=(a,b)=>sum(a.map((x,i)=>x*b[i])), mv=(A,x)=>A.map(a=>dot(a,x)), norm=a=>Math.sqrt(dot(a,a));
function solve(A,b){let n=b.length, B=A.map((r,i)=>[...r,b[i]]);for(let j=0;j<n;j++){let p=j;for(let i=j+1;i<n;i++)if(Math.abs(B[i][j])>Math.abs(B[p][j]))p=i;[B[p],B[j]]=[B[j],B[p]];if(Math.abs(B[j][j])<1e-15)throw Error("singular");for(let i=j+1;i<n;i++){let c=B[i][j]/B[j][j];for(let k=j;k<=n;k++)B[i][k]-=c*B[j][k]}}let x=Array(n).fill(0);for(let i=n-1;i>=0;i--)x[i]=(B[i][n]-sum(x.slice(i+1).map((v,j)=>v*B[i][i+1+j])))/B[i][i];return x}
let rows=[],err=[0,0,0,0,0],count=0;
for(let g=0;g<12;g++){
let n=9+g%5,m=Array.from({length:n},(_,i)=>g<5?(.8+.4*i/(n-1))**(g-2):.6+rnd()*1.5),K=Array.from({length:n},()=>Array(n).fill(0)),Z=Array(n).fill(0);
let ports=[0,Math.floor(n/2),n-1];if(g%2)ports.push(2);for(let i of ports)Z[i]=.7+1.1*rnd();let z=sum(Z),inside=Array.from({length:n},(_,i)=>i).filter(i=>!ports.includes(i));
function edge(i,j,k){K[i][i]+=k;K[j][j]+=k;K[i][j]-=k;K[j][i]-=k}
for(let i=0;i<n;i++){edge(i,(i+1)%n,g<5?(.8+.4*i/(n-1))**(2-g):.6+1.5*rnd());if(g>=5||i%2===0)edge(i,(i+3)%n,.5+rnd())}
function gauge(v){let c=dot(Z,v)/z;return v.map(x=>x-c)}
function stat(f){let A=K.map(r=>[...r]);A[n-1]=[...Z];let b=[...f];b[n-1]=0;return solve(A,b)}
let v1=gauge(Array.from({length:n},()=>rnd()-.5)),v2=Array.from({length:n},(_,i)=>ports.includes(i)?0:.5+rnd()),v3=Array(n).fill(0);
for(let i of inside)v3[i]=rnd()-.5;let j=inside.at(-1);v3[j]=-sum(inside.filter(i=>i!==j).map(i=>m[i]*v3[i]))/m[j];
let f0=Array(n).fill(0);f0[inside[0]]=1;
let a=stat(m.map((x,i)=>x*v3[i])),fs=[f0,mv(K,v1),mv(K,v2),mv(K,v3)],pred=[1/(2*z),dot(Z,v1.map(x=>x*x))/2,dot(m,v2)**2/(2*z),dot(Z,a.map(x=>x*x))/2];
if(pred[3]<1e-9)throw Error("degenerate third moment");
for(let mode=0;mode<4;mode++){
 let f=fs[mode],F=mode===0?1:0,ws=Array.from({length:7},(_,i)=>.001*5**(i/6)),ps=[];
 for(let w of ws){
 let R=K.map((r,i)=>r.map((x,j)=>x-(i===j?w*w*m[i]:0))),J=K.map((r,i)=>r.map((_,j)=>i===j?-w*Z[i]:0));
 // solve using exactly summed momentum row, and scale nonneutral unknown to w*u.
 R[n-1]=[...Z];J[n-1]=m.map(x=>-w*x);
 let b=f.map(x=>mode===0?w*x:x);b[n-1]=0;let bi=Array(n).fill(0);bi[n-1]=F;
 let x=solve([...R.map((r,i)=>[...r,...J[i].map(x=>-x)]),...J.map((r,i)=>[...r,...R[i]])],[...b,...bi]);
 let scale=mode===0?w:1,ur=x.slice(0,n).map(x=>x/scale),ui=x.slice(n).map(x=>x/scale);
 let P=w*w/2*sum(Z.map((z,i)=>z*(ur[i]**2+ui[i]**2))),W=w/2*dot(f,ui);
 ps.push(P);count++;
 let resr=mv(K,ur).map((x,i)=>x-w*w*m[i]*ur[i]+w*Z[i]*ui[i]-f[i]),resi=mv(K,ui).map((x,i)=>x-w*w*m[i]*ui[i]-w*Z[i]*ur[i]);
 err[0]=Math.max(err[0],Math.hypot(norm(resr),norm(resi))/(1+norm(f)));err[1]=Math.max(err[1],Math.abs(P-W)/(1+P));
 err[2]=Math.max(err[2],Math.hypot(F+w*w*dot(m,ur)-w*dot(Z,ui),w*w*dot(m,ui)+w*dot(Z,ur))/(1+norm(f)));
 }
 let ratio=ps[0]/(pred[mode]*ws[0]**(2*mode)),slope=Math.log(ps.at(-1)/ps[0])/Math.log(5);
 err[3]=Math.max(err[3],Math.abs(ratio-1));err[4]=Math.max(err[4],Math.abs(slope-2*mode));
 if(Math.abs(ratio-1)>.003||Math.abs(slope-2*mode)>.004)throw Error(JSON.stringify({g,mode,ratio,slope,pred}));
 rows.push({g,ports:ports.length,mode,coefficient:pred[mode],ratio,slope})
}}
if(err[0]>1e-8||err[1]>1e-8||err[2]>1e-8)throw Error(JSON.stringify(err));return {count,err,rows};
}
console.log(JSON.stringify(experiment(),null,2));
```

Complete measurements (g = graph index, mode = leading power divided by two; ratio is measured/predicted at lowest omega):
```json
{
  "count": 336,
  "err": [
    6.439428793354908e-13,
    1.2066363173898345e-16,
    3.8857830062814293e-16,
    0.00010640914304627103,
    0.0015840176244403814
  ],
  "rows": [
    {
      "g": 0,
      "ports": 3,
      "mode": 0,
      "coefficient": 0.13651547495160996,
      "ratio": 0.9999967907629742,
      "slope": -0.000047851492045076063
    },
    {
      "g": 0,
      "ports": 3,
      "mode": 1,
      "coefficient": 0.2773658115127791,
      "ratio": 1.0000019897490122,
      "slope": 2.0000296690589403
    },
    {
      "g": 0,
      "ports": 3,
      "mode": 2,
      "coefficient": 5.659301277039492,
      "ratio": 0.999995944431746,
      "slope": 3.9999395276259992
    },
    {
      "g": 0,
      "ports": 3,
      "mode": 3,
      "coefficient": 0.008734684913735948,
      "ratio": 1.0000025099990997,
      "slope": 6.000037418254888
    },
    {
      "g": 1,
      "ports": 4,
      "mode": 0,
      "coefficient": 0.0928671491192873,
      "ratio": 0.9999982954768166,
      "slope": -0.000025416783884871976
    },
    {
      "g": 1,
      "ports": 4,
      "mode": 1,
      "coefficient": 0.04555444155138786,
      "ratio": 1.0000032060624606,
      "slope": 2.0000478054523505
    },
    {
      "g": 1,
      "ports": 4,
      "mode": 2,
      "coefficient": 2.383156062279711,
      "ratio": 0.9999985088379119,
      "slope": 3.999977764851643
    },
    {
      "g": 1,
      "ports": 4,
      "mode": 3,
      "coefficient": 0.0011401868477751243,
      "ratio": 1.0000031998922292,
      "slope": 6.00004774989889
    },
    {
      "g": 2,
      "ports": 3,
      "mode": 0,
      "coefficient": 0.17257747420716296,
      "ratio": 0.9999875361217702,
      "slope": -0.00018583328450165874
    },
    {
      "g": 2,
      "ports": 3,
      "mode": 1,
      "coefficient": 0.007430157177793644,
      "ratio": 1.0000593940794922,
      "slope": 2.0008847471144553
    },
    {
      "g": 2,
      "ports": 3,
      "mode": 2,
      "coefficient": 11.95949030820535,
      "ratio": 0.9999879169880316,
      "slope": 3.99981984634492
    },
    {
      "g": 2,
      "ports": 3,
      "mode": 3,
      "coefficient": 0.004893357981187092,
      "ratio": 1.0000107245575527,
      "slope": 6.000159859975944
    },
    {
      "g": 3,
      "ports": 4,
      "mode": 0,
      "coefficient": 0.11584643072547164,
      "ratio": 0.9999930060931084,
      "slope": -0.00010428678012246473
    },
    {
      "g": 3,
      "ports": 4,
      "mode": 1,
      "coefficient": 0.28889521617532876,
      "ratio": 1.000001670187685,
      "slope": 2.0000249047432668
    },
    {
      "g": 3,
      "ports": 4,
      "mode": 2,
      "coefficient": 12.966076046505396,
      "ratio": 0.999994532852366,
      "slope": 3.9999184805446473
    },
    {
      "g": 3,
      "ports": 4,
      "mode": 3,
      "coefficient": 0.02232128196647446,
      "ratio": 1.0000049342489685,
      "slope": 6.000073581803781
    },
    {
      "g": 4,
      "ports": 3,
      "mode": 0,
      "coefficient": 0.1501240473581873,
      "ratio": 0.9999852921005197,
      "slope": -0.00021929407122541413
    },
    {
      "g": 4,
      "ports": 3,
      "mode": 1,
      "coefficient": 0.271700537505809,
      "ratio": 1.0000013215744177,
      "slope": 2.0000197032515135
    },
    {
      "g": 4,
      "ports": 3,
      "mode": 2,
      "coefficient": 20.665320761428358,
      "ratio": 0.9999875225982692,
      "slope": 3.9998139678414777
    },
    {
      "g": 4,
      "ports": 3,
      "mode": 3,
      "coefficient": 0.004728004259104719,
      "ratio": 1.000005317622823,
      "slope": 6.000079259710536
    },
    {
      "g": 5,
      "ports": 4,
      "mode": 0,
      "coefficient": 0.10422155035217208,
      "ratio": 0.9999950659014033,
      "slope": -0.00007357184074660671
    },
    {
      "g": 5,
      "ports": 4,
      "mode": 1,
      "coefficient": 0.0868293854704779,
      "ratio": 1.0000020697124117,
      "slope": 2.000030860229595
    },
    {
      "g": 5,
      "ports": 4,
      "mode": 2,
      "coefficient": 3.063564178953107,
      "ratio": 0.99999492097834,
      "slope": 3.9999242670426685
    },
    {
      "g": 5,
      "ports": 4,
      "mode": 3,
      "coefficient": 0.00891627369461337,
      "ratio": 1.0000009530606546,
      "slope": 6.0000141923326815
    },
    {
      "g": 6,
      "ports": 3,
      "mode": 0,
      "coefficient": 0.11503377754451927,
      "ratio": 0.9999926157657951,
      "slope": -0.00011010275607015783
    },
    {
      "g": 6,
      "ports": 3,
      "mode": 1,
      "coefficient": 0.10279078791661747,
      "ratio": 1.000001841631577,
      "slope": 2.0000274581998063
    },
    {
      "g": 6,
      "ports": 3,
      "mode": 2,
      "coefficient": 13.405792626728397,
      "ratio": 0.9999924634027848,
      "slope": 3.9998876251721573
    },
    {
      "g": 6,
      "ports": 3,
      "mode": 3,
      "coefficient": 0.0028750383413504253,
      "ratio": 1.0000029927153418,
      "slope": 6.000044643284699
    },
    {
      "g": 7,
      "ports": 4,
      "mode": 0,
      "coefficient": 0.09239889185029851,
      "ratio": 0.9999935785303706,
      "slope": -0.00009575001895431058
    },
    {
      "g": 7,
      "ports": 4,
      "mode": 1,
      "coefficient": 0.15915230658085955,
      "ratio": 1.0000010133109334,
      "slope": 2.0000151090867773
    },
    {
      "g": 7,
      "ports": 4,
      "mode": 2,
      "coefficient": 10.730090309719795,
      "ratio": 0.9999942482108749,
      "slope": 3.9999142364780313
    },
    {
      "g": 7,
      "ports": 4,
      "mode": 3,
      "coefficient": 0.002332659114133679,
      "ratio": 1.000010387923873,
      "slope": 6.000154874182276
    },
    {
      "g": 8,
      "ports": 3,
      "mode": 0,
      "coefficient": 0.13243512216545072,
      "ratio": 0.999981531691191,
      "slope": -0.00027533425436819027
    },
    {
      "g": 8,
      "ports": 3,
      "mode": 1,
      "coefficient": 0.16020784513252495,
      "ratio": 1.0000008150793522,
      "slope": 2.000012154567649
    },
    {
      "g": 8,
      "ports": 3,
      "mode": 2,
      "coefficient": 16.859273625309235,
      "ratio": 0.9999814126443831,
      "slope": 3.9997228902843496
    },
    {
      "g": 8,
      "ports": 3,
      "mode": 3,
      "coefficient": 0.01217294360655772,
      "ratio": 1.0000018909862174,
      "slope": 6.000028232344055
    },
    {
      "g": 9,
      "ports": 4,
      "mode": 0,
      "coefficient": 0.09931935144687967,
      "ratio": 0.9999916399131936,
      "slope": -0.0001246531537563746
    },
    {
      "g": 9,
      "ports": 4,
      "mode": 1,
      "coefficient": 0.23297148012357086,
      "ratio": 1.0000005692931118,
      "slope": 2.0000084891198853
    },
    {
      "g": 9,
      "ports": 4,
      "mode": 2,
      "coefficient": 10.226015319092358,
      "ratio": 0.999992073862287,
      "slope": 3.99988181792539
    },
    {
      "g": 9,
      "ports": 4,
      "mode": 3,
      "coefficient": 0.012571873280724136,
      "ratio": 1.0000015358910692,
      "slope": 6.0000229562168546
    },
    {
      "g": 10,
      "ports": 3,
      "mode": 0,
      "coefficient": 0.14031953021811686,
      "ratio": 0.9999852091312427,
      "slope": -0.0002205201951081397
    },
    {
      "g": 10,
      "ports": 3,
      "mode": 1,
      "coefficient": 0.025795224795114487,
      "ratio": 1.0001064091430463,
      "slope": 2.0015840176244404
    },
    {
      "g": 10,
      "ports": 3,
      "mode": 2,
      "coefficient": 19.237999280369714,
      "ratio": 0.9999855731671872,
      "slope": 3.9997849083858505
    },
    {
      "g": 10,
      "ports": 3,
      "mode": 3,
      "coefficient": 0.0016870303440249838,
      "ratio": 1.0000022715619794,
      "slope": 6.000033877686138
    },
    {
      "g": 11,
      "ports": 4,
      "mode": 0,
      "coefficient": 0.10829249830338622,
      "ratio": 0.9999966123016287,
      "slope": -0.00005051484696945834
    },
    {
      "g": 11,
      "ports": 4,
      "mode": 1,
      "coefficient": 0.14343260424933896,
      "ratio": 1.0000004401750886,
      "slope": 2.000006563673523
    },
    {
      "g": 11,
      "ports": 4,
      "mode": 2,
      "coefficient": 2.0079775199288017,
      "ratio": 0.9999966208650948,
      "slope": 3.9999496128477117
    },
    {
      "g": 11,
      "ports": 4,
      "mode": 3,
      "coefficient": 0.0002963875496473856,
      "ratio": 1.0000012120962944,
      "slope": 6.000018188629909
    }
  ]
}
```
