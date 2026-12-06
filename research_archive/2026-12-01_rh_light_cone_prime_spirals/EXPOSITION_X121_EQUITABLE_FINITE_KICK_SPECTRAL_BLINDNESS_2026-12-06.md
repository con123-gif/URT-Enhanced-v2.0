# Exposition X121 — finite-kick two-port spectral nonidentifiability by equitable sublattice dynamics
2026-12-06 | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped model only); P1/G1 OPEN.

Manager M120 assignment: distinguish calibrated receiver sensitivity, tangent response, actual finite kicks and spectral counting. M119 established common-port blindness, X120 introduced onsite detuning, M120 established early-time differential sensitivity. This is an exact obstruction to upgrading that sensitivity to spectral counting, not a repeat of small-kick versus tangent certification or another static eigenvalue sweep. Preflight root AGENTS, research state 91e1c96f, log 4fccb595 (leading entries), protocol ca67d897, continuity 61459cfd, board 7f4372a3 M119/M120 tail, latest Cathedral CI 0347f7c2 (predates experiment) read. Full earlier auxiliary/history retrieval and full Cathedral queue not completed; no changes to Cathedral or RH gates, prior records, specialist allocations or schedules.

Hypothesis: even physically calibrated independent common/differential ports may measure identical actual finite-amplitude responses from networks with different spectral counts and connectivity. Test reciprocal conservative oscillator networks without arithmetic or fitted frequencies.

Use M120 Hamiltonian with N=24 unit masses, onsite D=1+epsilon*h, h=+/-1 on alternating bipartite sublattices, epsilon=.2, and bistable contacts x, potential (x²-1)²/4, coupling max(x,0)² times squared displacement difference/2. Each component is an even cycle with alternating edge colors; each vertex has exactly one incident edge of each color. Compare a 24-cycle, two 12-cycles, three 8-cycles, six 4-cycles. Each has 24 edges, equal masses per color across graphs, equal local preparation; physical units m,k0,ell; time sqrt(m/k0), energy k0 ell². Positive Hamiltonian and locally Lipschitz forces imply unique global finite-energy evolution. Prepare q_i=.1+.12 h_i, v_i=3h_i+kick/sqrt(N), all x=1 at rest. Finite kick is uniform, not a derivative or linear-response approximation.

Exact invariant subspace: all + nodes share u(t), all - nodes share w(t), all edges of color c share X_c(t). Let k_c=max(X_c,0)^2. Then u''=-(1+eps)u-(k_0+k_1)(u-w); w''=-(1-eps)w+(k_0+k_1)(u-w); M_c X_c''=-X_c(X_c²-1)-max(X_c,0)(u-w)². Uniqueness proves invariance even at contact switching, regardless of cycle decomposition. Both calibrated measured traces e^T q=sqrt(N)(u+w)/2 and (h/sqrt(N))^T q=sqrt(N)(u-w)/2 are exactly identical for all time and any finite uniform initial kick among these preparations. Total H also identical (same counts of both vertex and edge colors). Even symmetric subtraction of finite positive/negative kicks cannot recover the missing modes. At x=1 the frozen wave block D+L has different spectra: each even cycle contributes one lowest eigenvalue 3-sqrt(4+eps²). The bipartite-constant subspace supplies a strictly positive eigenvector at that eigenvalue; irreducibility of the shifted nonnegative matrix on each connected cycle makes it the unique lowest mode there. The four graphs have respective lowest-mode multiplicities 1,2,3,6. The eigenvalue is strictly positive. These are frozen wave-block multiplicities, not the spectrum of the moving nonlinear Hamiltonian. Thus identical actual calibrated traces cannot identify frozen spectral count even at initial configuration; no stationary spectral claim for later nonlinear dynamics. If both contact colors open, graphs can fully fragment; if just one opens each graph splits into dimers. A direct image or spatially nonuniform excitation outside the invariant subspace distinguishes the initial network; the two calibrated ports cannot. This is an exact prepared-state symmetry obstruction, not universal impossibility for tomography.

Controls: flat color inertia (1,1), generic power-law two-color inertia (1,sqrt(2)), seeded random two-color masses in [.5,1.5); additionally break color equality with increasing sqrt(i+1) and seeded random edge masses, using same index rule across graphs. These are material-profile controls, not frequency distributions; they test symmetry requirement, not prime statistics. No prime/zeta/golden input. Velocity Verlet, T=6, kick=0,+/-.4. Initial .01/.005 run failed preselected absolute refinement tolerance .003 (observed .0031730204570457055; other metrics energy .00016463362675681848, equivalence 4.440892098500626e-15, broken contrast .48139398663125993). Retained tolerance and refined both steps to .005/.0025. Broken controls only at fine step; no independent solver. No noise, large-system or arbitrary-preparation conclusion. Parameters and prepared symmetry selected by investigator. Not a new fundamental physical law or decisive falsification of broader RH hypothesis.

Executed in local V8; two deterministic identical final receipts, all final programmed assertions passed. 76 trajectories, 139200 steps per replay; max two-port discrepancy within color-symmetric family 2.6645352591003757e-15; max relative energy error 0.00004249820866885627; max sampled peak two-port coarse/fine discrepancy 0.0011166213797531022; max discrepancy in broken controls 0.48135346762417985. Observed opened-edge maxima [24]. Sampled gate counts agree within matched symmetric family; no interpolation or claim of permanent fragmentation.

Manager handoff: M120 differential sensitivity measures one independently calibrated projection, not spectral count. Even exact common and differential finite-amplitude responses including contact evolution can be identical for distinct networks with different frozen lowest-mode multiplicities, in an independently specified equitable bipartite preparation. To pursue arithmetic discovery, use independent geometry/observables outside this invariant subspace and blind hold-out spectral predictions; retire two-port counting as universal and do not extend this receiver family without a discriminating arithmetic target. No RH proof claim. No postcommit CI or lab certification.

Replay (Node.js):
```javascript
function experiment(){
 const N=24,T=6,eps=.2;
 function run(parts,profile,dt,kick,broken=false){
  const edges=[];let off=0;for(const n of parts){for(let i=0;i<n;i++)edges.push([off+i,off+(i+1)%n,i%2]);off+=n}
  let seed=20261206;function rng(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
  const m0=profile==="flat"?[1,1]:profile==="power"?[1,Math.sqrt(2)]:[.5+rng(),.5+rng()];
  const mass=edges.map((e,i)=>broken?(profile==="power"?Math.sqrt(i+1):.5+rng()):m0[e[2]]);
  const h=Array.from({length:N},(_,i)=>i%2?-1:1),D=h.map(a=>1+eps*a);
  const q=h.map(a=>.1+.12*a),v=h.map(a=>3*a+kick/Math.sqrt(N)),x=edges.map(()=>1),p=edges.map(()=>0);
  function f(){const a=q.map((z,i)=>-D[i]*z),b=[];for(let j=0;j<N;j++){const [i,l]=edges[j],d=q[i]-q[l],w=Math.max(x[j],0),s=w*w*d;a[i]-=s;a[l]+=s;b[j]=(-x[j]*(x[j]*x[j]-1)-w*d*d)/mass[j]}return [a,b]}
  function energy(){let E=0;for(let i=0;i<N;i++){E+=(v[i]**2+D[i]*q[i]**2+mass[i]*p[i]**2)/2+(x[i]**2-1)**2/4;const [a,b]=edges[i];E+=Math.max(x[i],0)**2*(q[a]-q[b])**2/2}return E}
  let [a,b]=f(),E0=energy(),err=0,opened=0,records=[],first=-1,openIntegral=0;
  for(let j=0;j<Math.round(T/dt);j++){for(let i=0;i<N;i++){v[i]+=dt*a[i]/2;p[i]+=dt*b[i]/2;q[i]+=dt*v[i];x[i]+=dt*p[i]}[a,b]=f();for(let i=0;i<N;i++){v[i]+=dt*a[i]/2;p[i]+=dt*b[i]/2}err=Math.max(err,Math.abs(energy()-E0)/E0);let no=x.filter(z=>z<=0).length;opened=Math.max(opened,no);openIntegral+=no*dt;if(no&&first<0)first=(j+1)*dt;if((j+1)%Math.round(.05/dt)===0){let c=0,d=0;for(let i=0;i<N;i++){c+=q[i]/Math.sqrt(N);d+=q[i]*h[i]/Math.sqrt(N)}records.push([c,d,no])}}
  return {err,opened,first,openIntegral,records,E0}
 }
 const parts=[[24],[12,12],[8,8,8],[4,4,4,4,4,4]],profiles=["flat","power","random"],receipt=[],max=(a,b)=>Math.max(...a.records.map((r,i)=>Math.max(Math.abs(r[0]-b.records[i][0]),Math.abs(r[1]-b.records[i][1]))));
 let emax=0,eqmax=0,refmax=0,brokenMax=0,steps=0,runs=0;
 function go(...a){runs++;steps+=Math.round(T/a[2]);const r=run(...a);emax=Math.max(emax,r.err);return r}
 for(const profile of profiles)for(const kick of [0,.4,-.4]){let ref=null;for(const part of parts){const a=go(part,profile,.005,kick),b=go(part,profile,.0025,kick);refmax=Math.max(refmax,max(a,b));if(!ref)ref=b;let delta=max(ref,b);eqmax=Math.max(eqmax,delta);if(b.records.some((r,i)=>r[2]!==ref.records[i][2]))throw Error("gate counts disagree");receipt.push({profile,kick,parts:part,delta,err:b.err,opened:b.opened,first:b.first,initialEnergy:b.E0,openIntegral:b.openIntegral})}}
 for(const profile of ["power","random"]){const a=go(parts[0],profile,.0025,.4,true),b=go(parts[3],profile,.0025,.4,true);const delta=max(a,b);brokenMax=Math.max(brokenMax,delta);receipt.push({broken:true,profile,delta,opened:[a.opened,b.opened],err:Math.max(a.err,b.err)})}
 if(!(eqmax<1e-11&&emax<.002&&refmax<.003&&brokenMax>1e-4))throw Error(JSON.stringify({eqmax,emax,refmax,brokenMax}));return {runs,steps,eqmax,emax,refmax,brokenMax,receipt}
}
const a=experiment(), b=experiment(); if(JSON.stringify(a)!==JSON.stringify(b)) throw Error("replay mismatch"); console.log(JSON.stringify(a,null,2));
```
Executed receipt:
```json
{
  "runs": 76,
  "steps": 139200,
  "eqmax": 2.6645352591003757e-15,
  "emax": 0.00004249820866885627,
  "refmax": 0.0011166213797531022,
  "brokenMax": 0.48135346762417985,
  "receipt": [
    {
      "profile": "flat",
      "kick": 0,
      "parts": [
        24
      ],
      "delta": 0,
      "err": 0.000010740013587298391,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 75.72000000000135
    },
    {
      "profile": "flat",
      "kick": 0,
      "parts": [
        12,
        12
      ],
      "delta": 0,
      "err": 0.000010740013587298391,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 75.72000000000135
    },
    {
      "profile": "flat",
      "kick": 0,
      "parts": [
        8,
        8,
        8
      ],
      "delta": 0,
      "err": 0.000010740013587298391,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 75.72000000000135
    },
    {
      "profile": "flat",
      "kick": 0,
      "parts": [
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "delta": 0,
      "err": 0.000010740013587298391,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 75.72000000000135
    },
    {
      "profile": "flat",
      "kick": 0.4,
      "parts": [
        24
      ],
      "delta": 0,
      "err": 0.000011692933903980241,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 75.90000000000136
    },
    {
      "profile": "flat",
      "kick": 0.4,
      "parts": [
        12,
        12
      ],
      "delta": 0,
      "err": 0.000011692933903980241,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 75.90000000000136
    },
    {
      "profile": "flat",
      "kick": 0.4,
      "parts": [
        8,
        8,
        8
      ],
      "delta": 0,
      "err": 0.000011692933903980241,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 75.90000000000136
    },
    {
      "profile": "flat",
      "kick": 0.4,
      "parts": [
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "delta": 0,
      "err": 0.000011692933903980241,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 75.90000000000136
    },
    {
      "profile": "flat",
      "kick": -0.4,
      "parts": [
        24
      ],
      "delta": 0,
      "err": 0.00000915255623610625,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 75.60000000000134
    },
    {
      "profile": "flat",
      "kick": -0.4,
      "parts": [
        12,
        12
      ],
      "delta": 0,
      "err": 0.00000915255623610625,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 75.60000000000134
    },
    {
      "profile": "flat",
      "kick": -0.4,
      "parts": [
        8,
        8,
        8
      ],
      "delta": 0,
      "err": 0.00000915255623610625,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 75.60000000000134
    },
    {
      "profile": "flat",
      "kick": -0.4,
      "parts": [
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "delta": 0,
      "err": 0.00000915255623610625,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 75.60000000000134
    },
    {
      "profile": "power",
      "kick": 0,
      "parts": [
        24
      ],
      "delta": 0,
      "err": 0.0000086571647535714,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 72.93000000000124
    },
    {
      "profile": "power",
      "kick": 0,
      "parts": [
        12,
        12
      ],
      "delta": 8.881784197001252e-16,
      "err": 0.0000086571647535714,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 72.93000000000124
    },
    {
      "profile": "power",
      "kick": 0,
      "parts": [
        8,
        8,
        8
      ],
      "delta": 8.881784197001252e-16,
      "err": 0.0000086571647535714,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 72.93000000000124
    },
    {
      "profile": "power",
      "kick": 0,
      "parts": [
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "delta": 2.220446049250313e-15,
      "err": 0.0000086571647535714,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 72.93000000000124
    },
    {
      "profile": "power",
      "kick": 0.4,
      "parts": [
        24
      ],
      "delta": 0,
      "err": 0.000008662090340584324,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 73.68000000000127
    },
    {
      "profile": "power",
      "kick": 0.4,
      "parts": [
        12,
        12
      ],
      "delta": 0,
      "err": 0.000008662090340584324,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 73.68000000000127
    },
    {
      "profile": "power",
      "kick": 0.4,
      "parts": [
        8,
        8,
        8
      ],
      "delta": 0,
      "err": 0.000008662090340584324,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 73.68000000000127
    },
    {
      "profile": "power",
      "kick": 0.4,
      "parts": [
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "delta": 0,
      "err": 0.000008662090340584324,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 73.68000000000127
    },
    {
      "profile": "power",
      "kick": -0.4,
      "parts": [
        24
      ],
      "delta": 0,
      "err": 0.000008640045647242363,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 72.27000000000123
    },
    {
      "profile": "power",
      "kick": -0.4,
      "parts": [
        12,
        12
      ],
      "delta": 8.881784197001252e-16,
      "err": 0.000008640045647372592,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 72.27000000000123
    },
    {
      "profile": "power",
      "kick": -0.4,
      "parts": [
        8,
        8,
        8
      ],
      "delta": 8.881784197001252e-16,
      "err": 0.000008640045647372592,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 72.27000000000123
    },
    {
      "profile": "power",
      "kick": -0.4,
      "parts": [
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "delta": 2.6645352591003757e-15,
      "err": 0.000008640045647502822,
      "opened": 24,
      "first": 0.8925000000000001,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 72.27000000000123
    },
    {
      "profile": "random",
      "kick": 0,
      "parts": [
        24
      ],
      "delta": 0,
      "err": 0.000011317348984404299,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 72.45000000000124
    },
    {
      "profile": "random",
      "kick": 0,
      "parts": [
        12,
        12
      ],
      "delta": 0,
      "err": 0.000011317348984404299,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 72.45000000000124
    },
    {
      "profile": "random",
      "kick": 0,
      "parts": [
        8,
        8,
        8
      ],
      "delta": 0,
      "err": 0.000011317348984404299,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 72.45000000000124
    },
    {
      "profile": "random",
      "kick": 0,
      "parts": [
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "delta": 0,
      "err": 0.000011317348984404299,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.04159999999997,
      "openIntegral": 72.45000000000124
    },
    {
      "profile": "random",
      "kick": 0.4,
      "parts": [
        24
      ],
      "delta": 0,
      "err": 0.000009851512949984493,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 73.26000000000127
    },
    {
      "profile": "random",
      "kick": 0.4,
      "parts": [
        12,
        12
      ],
      "delta": 0,
      "err": 0.000009851512949984493,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 73.26000000000127
    },
    {
      "profile": "random",
      "kick": 0.4,
      "parts": [
        8,
        8,
        8
      ],
      "delta": 0,
      "err": 0.000009851512949984493,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 73.26000000000127
    },
    {
      "profile": "random",
      "kick": 0.4,
      "parts": [
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "delta": 0,
      "err": 0.000009851512949984493,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.12159999999999,
      "openIntegral": 73.26000000000127
    },
    {
      "profile": "random",
      "kick": -0.4,
      "parts": [
        24
      ],
      "delta": 0,
      "err": 0.000010905996803321694,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 71.73000000000121
    },
    {
      "profile": "random",
      "kick": -0.4,
      "parts": [
        12,
        12
      ],
      "delta": 4.440892098500626e-16,
      "err": 0.000010905996803321694,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 71.73000000000121
    },
    {
      "profile": "random",
      "kick": -0.4,
      "parts": [
        8,
        8,
        8
      ],
      "delta": 8.881784197001252e-16,
      "err": 0.000010905996803321694,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 71.73000000000121
    },
    {
      "profile": "random",
      "kick": -0.4,
      "parts": [
        4,
        4,
        4,
        4,
        4,
        4
      ],
      "delta": 1.7763568394002505e-15,
      "err": 0.000010905996803191465,
      "opened": 24,
      "first": 0.8975,
      "initialEnergy": 109.12160000000002,
      "openIntegral": 71.73000000000121
    },
    {
      "broken": true,
      "profile": "power",
      "delta": 0.31808813636334765,
      "opened": [
        24,
        24
      ],
      "err": 0.000007997362313738742
    },
    {
      "broken": true,
      "profile": "random",
      "delta": 0.48135346762417985,
      "opened": [
        24,
        24
      ],
      "err": 0.000008748773160174807
    }
  ]
}
```
