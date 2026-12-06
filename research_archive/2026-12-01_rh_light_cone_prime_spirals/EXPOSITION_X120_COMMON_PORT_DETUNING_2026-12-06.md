# X120 — common-port blindness with calibrated onsite detuning
2026-12-06 | Research synthesis / exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped identity and executed local finite-model certificate. P1/G1 OPEN.

Continuity: M119 BOARD tail (read lines 11670–11850) assigns exposition of exact common-port blindness for evolving rings and distinction between frozen multiplicity and actual trace. M118 and X119 (cba19945) concern accessible parity energy and frozen trace work. M117/X117 concern fixed junction rank. M119 already proves exact common-mode blindness in matched oscillators; do not rediscover that as a new result. This extension concerns onsite detuning of the physical medium with an unchanged common receiver, not Certification's nonuniform receiver or Manager's next multiport geometry. AGENTS a45bff80; leading state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd read. Full archived auxiliary/history search and independent current CI not completed; latest CI mentioned by manager predates this work. No changes to schedules, gates, queue or prior evidence.

Hypothesis: in an evolving conservative contact network, small calibrated onsite stiffness errors make internal motion visible to a common receiver, but that leakage is not a universal measure of fragmentation. Test physical symmetry-breaking sensitivity independently of arithmetic.

Use M119 Hamiltonian with onsite potential sum_i (1+eps*d_i)*q_i^2/2, d_i mean zero and max absolute value 1, |eps|<1. Unit oscillator mass and reference stiffness; dimensionless time sqrt(m/k0), energy k0*ell^2. Gate inertia profiles flat, sqrt(i+1) power-law, seeded random; all positive. Contact k=max(x,0)^2 and bistable potential (x^2-1)^2/4 unchanged; positive conserved total H and global finite dimensional solutions. No prime, zeta or golden input. Uniform common coordinate Q=mean(q), internal r=q-Q*1. All edge forces cancel in sum exactly, regardless of topology. Q''+Q=-eps*mean(d*q)=-eps*mean(d*r). Hence
Q_eps(t)-Q_0(t)=-eps*integral_0^t sin(t-s)*mean(d*q_eps(s)) ds
for matched Q(0),Q'(0). Positivity of H gives mean(q^2)<=2H/[n(1-|eps|)], and Cauchy-Schwarz gives
|Q_eps-Q_0|<=|eps|*t*rms(d)*sqrt(2H/[n(1-|eps|)]).
Exact bound for continuous time, independent of contact count. First-order prediction uses q_0 in integrand instead; for fixed finite t the locally Lipschitz dynamics on bounded energy sets imply q_eps-q_0=O(eps), so remainder O(eps^2). No claim uniform in time, no need to differentiate at contact transitions. This is a direct physical prediction: calibrate onsite detuning and differential displacement, measure common receiver leakage and separately image contact positions. It does not turn the common trace into a unique inverse topology observable. Even in perturbed model, receiver reports only the projection mean(d*r), convolved in time; no multiplicity can be inferred from this identity alone.

Numerical test: unchanged uniform receiver; n=8,16; q_i=.1, velocities alternating or contiguous block +/-3 (same local initial powers, Q=.1, Q'=0, identical total H since mean d=0). Initially every x=1, gate velocity zero. d_i proportional to cos(2*pi*i/n)+.5*(-1)^i after mean removal. eps=0,.005,.01,.02; dt=.01,.005; T=6. Gate inertia controls above. Velocity Verlet full dynamics. Mean discrete recurrence is exact with forcing -eps*mean(d*q_j) and same initial position; first-step half acceleration included. Compare independent scalar recurrence driven by actual differential projection (algebraic consistency, not an independent solver), and separately by unperturbed differential projection (first-order prediction). Compare numerical displacement difference with continuum bound (not claiming the discrete bound itself is a theorem). Record maximum opened edges, not full time histories or frozen eigenspectra.

96 trajectories and 86,400 steps per replay, 72 perturbed/base comparisons per replay, two resolutions. Multiple deterministic V8 executions identical; assertions passed. Maximum exact-discrete-ledger discrepancy 9.62840918106167e-14; maximum relative energy discrepancy 0.0001653040181231352; maximum sampled ratio to continuum upper bound 0.16469700138731375; maximum absolute signal peak refinement discrepancy 0.000001926923092816779; maximum fine-grid Taylor remainder ratio on doubling eps 4.340528512799202 (not a universal scaling certificate). Across fine runs peak common displacement leakage ranged 0.003476972656600061 to 0.025718566944554794. At n=8 flat inertia, eps=.02 alternating opened all 8, leakage .014638; contiguous block opened at most 6, leakage .021258. Larger leakage need not mean more open edges. This is a conventional symmetry-breaking measurement effect, not an arithmetic spectrum or novel fundamental physical law. No substantial discovery or decisive broader falsification.

Limitations: investigator-selected constitutive form, detuning profile and amplitudes, sizes, seeds, observation window and tolerances; controls vary gate inertia not frequency distributions; same numerical integrator for all, continuum bound compared at finite sample times, no measurement noise or physical laboratory, no inverse uniqueness theorem, no CI or independent solver validation. No long-time or large-system claim.

Manager handoff: exact uniform-force cancellation survives topology changes; onsite detuning introduces a calibrated differential source in common-channel dynamics, with leakage bounded linearly in detuning at finite time regardless of fragmentation. Distinguish measured temporal leakage from frozen degeneracies and avoid equating leakage with contact count. Preserve M119 and X119, no arithmetic claim. Resume only upon distinct board assignment.

Executed receipt (fine comparisons):
```json
{
  "maxLedger": 9.62840918106167e-14,
  "maxEnergy": 0.0001653040181231352,
  "maxBound": 0.16469700138731375,
  "maxRef": 0.000001926923092816779,
  "maxTaylorRatio": 4.340528512799202,
  "out": [
    {
      "n": 8,
      "kind": "flat",
      "pattern": "alt",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.003661800046169769,
      "taylor": 0.0000014383883634987854,
      "ledger": 1.5118548774006868e-14,
      "en": 0.000052169613338256114,
      "bound": 0.16469455038998662,
      "opened": 8
    },
    {
      "n": 8,
      "kind": "flat",
      "pattern": "alt",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.007322021085643615,
      "taylor": 0.000005870251786022421,
      "ledger": 2.9510790512665697e-14,
      "en": 0.000052325485069612486,
      "bound": 0.16425355814942907,
      "opened": 8
    },
    {
      "n": 8,
      "kind": "flat",
      "pattern": "alt",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.014637993177903222,
      "taylor": 0.000025095658669734358,
      "ledger": 4.997608230028483e-14,
      "en": 0.000052911438702347584,
      "bound": 0.16337005965374168,
      "opened": 8
    },
    {
      "n": 8,
      "kind": "flat",
      "pattern": "block",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.005354130240809718,
      "taylor": 0.000013434662571974385,
      "ledger": 1.9757673687219313e-14,
      "en": 0.000033227675961347774,
      "bound": 0.1377840983202176,
      "opened": 6
    },
    {
      "n": 8,
      "kind": "flat",
      "pattern": "block",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.01068165366011073,
      "taylor": 0.000053476146652655515,
      "ledger": 3.0117401628171336e-14,
      "en": 0.00003310167240668643,
      "bound": 0.13724405078416008,
      "opened": 6
    },
    {
      "n": 8,
      "kind": "flat",
      "pattern": "block",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.021258389492650714,
      "taylor": 0.0002118701208760551,
      "ledger": 5.3278020016589434e-14,
      "en": 0.00003161175868630685,
      "bound": 0.13616625349133757,
      "opened": 6
    },
    {
      "n": 8,
      "kind": "power",
      "pattern": "alt",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.005827996434321428,
      "taylor": 0.0000015956800548817254,
      "ledger": 2.047667591043023e-14,
      "en": 0.000033233236336199165,
      "bound": 0.13939230053332838,
      "opened": 8
    },
    {
      "n": 8,
      "kind": "power",
      "pattern": "alt",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.011658228937269609,
      "taylor": 0.000006159963925993,
      "ledger": 3.928801728392273e-14,
      "en": 0.00003323254530499848,
      "bound": 0.13901835542836116,
      "opened": 8
    },
    {
      "n": 8,
      "kind": "power",
      "pattern": "alt",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.023322306871608946,
      "taylor": 0.00002299034198044599,
      "ledger": 9.371670106617103e-14,
      "en": 0.000033231190085497914,
      "bound": 0.1382688353875132,
      "opened": 8
    },
    {
      "n": 8,
      "kind": "power",
      "pattern": "block",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.0061701314284374476,
      "taylor": 0.000020654166495076565,
      "ledger": 1.2350038526565132e-14,
      "en": 0.000015780925713461813,
      "bound": 0.13015175367776638,
      "opened": 2
    },
    {
      "n": 8,
      "kind": "power",
      "pattern": "block",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.012299070411261534,
      "taylor": 0.00008250077860351424,
      "ledger": 2.2468355301286103e-14,
      "en": 0.000015515602370439488,
      "bound": 0.12965402126588504,
      "opened": 2
    },
    {
      "n": 8,
      "kind": "power",
      "pattern": "block",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.024434326703385967,
      "taylor": 0.00032881567634412967,
      "ledger": 4.028418224000241e-14,
      "en": 0.000015709381297294104,
      "bound": 0.1286611919331528,
      "opened": 2
    },
    {
      "n": 8,
      "kind": "random",
      "pattern": "alt",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.004373133884820683,
      "taylor": 0.0000031469147059267656,
      "ledger": 1.0480765560982874e-14,
      "en": 0.000034487332574376774,
      "bound": 0.1560910547187894,
      "opened": 8
    },
    {
      "n": 8,
      "kind": "random",
      "pattern": "alt",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.00874068098495278,
      "taylor": 0.000013137023573475508,
      "ledger": 2.5124867464310086e-14,
      "en": 0.00003448792648992121,
      "bound": 0.1556747950566717,
      "opened": 8
    },
    {
      "n": 8,
      "kind": "random",
      "pattern": "alt",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.01745523772555494,
      "taylor": 0.00005702162539398571,
      "ledger": 6.567836552395789e-14,
      "en": 0.000034487477401479355,
      "bound": 0.15484068836697723,
      "opened": 8
    },
    {
      "n": 8,
      "kind": "random",
      "pattern": "block",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.006466660260836282,
      "taylor": 0.000012210154104316459,
      "ledger": 1.2636999736567733e-14,
      "en": 0.000015691081057785598,
      "bound": 0.13258358778900362,
      "opened": 4
    },
    {
      "n": 8,
      "kind": "random",
      "pattern": "block",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.012908770645581463,
      "taylor": 0.00004897018429973407,
      "ledger": 2.631976667860636e-14,
      "en": 0.000016570116618910426,
      "bound": 0.13206813885736315,
      "opened": 4
    },
    {
      "n": 8,
      "kind": "random",
      "pattern": "block",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.025718566944554794,
      "taylor": 0.0001969147152076009,
      "ledger": 5.517082016931463e-14,
      "en": 0.000017476635110111736,
      "bound": 0.13103950129321043,
      "opened": 4
    },
    {
      "n": 16,
      "kind": "flat",
      "pattern": "alt",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.003661796906830189,
      "taylor": 0.000001943696964417079,
      "ledger": 1.5332028181769264e-14,
      "en": 0.00005217434619303506,
      "bound": 0.16469443034008258,
      "opened": 16
    },
    {
      "n": 16,
      "kind": "flat",
      "pattern": "alt",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.007322008464976132,
      "taylor": 0.000007754584633730757,
      "ledger": 2.6223814786341393e-14,
      "en": 0.000052344568887921565,
      "bound": 0.1642533179961303,
      "opened": 16
    },
    {
      "n": 16,
      "kind": "flat",
      "pattern": "alt",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.014637942250408015,
      "taylor": 0.00003173857938622293,
      "ledger": 4.397914324383301e-14,
      "en": 0.00005298907230572868,
      "bound": 0.16336957935866153,
      "opened": 16
    },
    {
      "n": 16,
      "kind": "flat",
      "pattern": "block",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.003476972656600061,
      "taylor": 0.000008169022891670909,
      "ledger": 4.244434664846253e-15,
      "en": 0.000016783348263312555,
      "bound": 0.07415625392219728,
      "opened": 6
    },
    {
      "n": 16,
      "kind": "flat",
      "pattern": "block",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.006937542336874644,
      "taylor": 0.00003274102210881931,
      "ledger": 1.2447562511980204e-14,
      "en": 0.000016602245384756278,
      "bound": 0.07385155296142903,
      "opened": 6
    },
    {
      "n": 16,
      "kind": "flat",
      "pattern": "block",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.013809059269433877,
      "taylor": 0.00013150744853305044,
      "ledger": 2.2807168480187823e-14,
      "en": 0.000015723507528025566,
      "bound": 0.0732436442269741,
      "opened": 6
    },
    {
      "n": 16,
      "kind": "power",
      "pattern": "alt",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.006276003018725031,
      "taylor": 0.0000018487524556351671,
      "ledger": 2.799063064662377e-14,
      "en": 0.000032523173803515776,
      "bound": 0.14116365054277977,
      "opened": 16
    },
    {
      "n": 16,
      "kind": "power",
      "pattern": "alt",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.012554202709538366,
      "taylor": 0.00000715094057936877,
      "ledger": 4.799459440985032e-14,
      "en": 0.0000325223414987148,
      "bound": 0.14083562774949865,
      "opened": 16
    },
    {
      "n": 16,
      "kind": "power",
      "pattern": "alt",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.025114765283155045,
      "taylor": 0.000026754209118188405,
      "ledger": 9.62840918106167e-14,
      "en": 0.00003252069968937247,
      "bound": 0.14016257690598816,
      "opened": 16
    },
    {
      "n": 16,
      "kind": "power",
      "pattern": "block",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.003556378459441664,
      "taylor": 0.000006208279745678396,
      "ledger": 8.440351282473779e-15,
      "en": 0.000007156023917173482,
      "bound": 0.07160211435580491,
      "opened": 3
    },
    {
      "n": 16,
      "kind": "power",
      "pattern": "block",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.007103717314345018,
      "taylor": 0.00002472140519209191,
      "ledger": 1.7795877618742573e-14,
      "en": 0.000007471734293648809,
      "bound": 0.07131916536468853,
      "opened": 3
    },
    {
      "n": 16,
      "kind": "power",
      "pattern": "block",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.014170493243387955,
      "taylor": 0.00009799955071664425,
      "ledger": 2.865025924836395e-14,
      "en": 0.000008596598719696095,
      "bound": 0.07075459536546143,
      "opened": 3
    },
    {
      "n": 16,
      "kind": "random",
      "pattern": "alt",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.004310574588644776,
      "taylor": 0.0000025779195533619757,
      "ledger": 1.4676194287632782e-14,
      "en": 0.00003434372408176156,
      "bound": 0.15647616749502907,
      "opened": 16
    },
    {
      "n": 16,
      "kind": "random",
      "pattern": "alt",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.008616350894064033,
      "taylor": 0.0000107451459964358,
      "ledger": 2.5202930020729042e-14,
      "en": 0.000034343484667304635,
      "bound": 0.15605707070948918,
      "opened": 16
    },
    {
      "n": 16,
      "kind": "random",
      "pattern": "alt",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.017210531507995237,
      "taylor": 0.000046477667228626146,
      "ledger": 5.2095480707059494e-14,
      "en": 0.00003434303717856969,
      "bound": 0.15521732888083892,
      "opened": 16
    },
    {
      "n": 16,
      "kind": "random",
      "pattern": "block",
      "eps": 0.005,
      "dt": 0.005,
      "signal": 0.0036799600030954227,
      "taylor": 0.000007613162134777023,
      "ledger": 6.8191708790105166e-15,
      "en": 0.0000076794429761136,
      "bound": 0.07159161178190335,
      "opened": 4
    },
    {
      "n": 16,
      "kind": "random",
      "pattern": "block",
      "eps": 0.01,
      "dt": 0.005,
      "signal": 0.007344146205730595,
      "taylor": 0.00003100012472980439,
      "ledger": 1.58305443406781e-14,
      "en": 0.000007862745639185238,
      "bound": 0.07129891841919006,
      "opened": 4
    },
    {
      "n": 16,
      "kind": "random",
      "pattern": "block",
      "eps": 0.02,
      "dt": 0.005,
      "signal": 0.014622063141703237,
      "taylor": 0.00012822951921756184,
      "ledger": 2.4008959842757228e-14,
      "en": 0.000009100530568221386,
      "bound": 0.07071526231849604,
      "opened": 4
    }
  ]
}
```

Replay (Node or V8):
```javascript
function cert(){
const out=[];let maxLedger=0,maxEnergy=0,maxBound=0,maxRef=0,maxTaylorRatio=0;
function run(n,kind,pattern,eps,dt){
 let seed=120+n;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const a=Array.from({length:n},(_,i)=>kind==='flat'?1:kind==='power'?Math.sqrt(i+1):.5+1.5*rand());
 let d=Array.from({length:n},(_,i)=>Math.cos(2*Math.PI*i/n)+.5*(-1)**i);
 const mean=z=>z.reduce((s,v)=>s+v,0)/n, dm=mean(d);d=d.map(v=>v-dm);const dn=Math.max(...d.map(Math.abs));d=d.map(v=>v/dn);
 let q=Array(n).fill(.1),v=q.map((_,i)=>3*(pattern==='alt'?(-1)**i:i<n/2?1:-1)),x=Array(n).fill(1),p=Array(n).fill(0);
 function force(){const b=q.map((z,i)=>z-q[(i+1)%n]),w=x.map(z=>Math.max(z,0)),f=b.map((z,i)=>w[i]**2*z);return [q.map((z,i)=>-(1+eps*d[i])*z-f[i]+f[(i+n-1)%n]),x.map((z,i)=>(-z*(z*z-1)-w[i]*b[i]**2)/a[i])]}
 function energy(){return n*mean(q.map((z,i)=>(v[i]**2+(1+eps*d[i])*z*z+a[i]*p[i]**2+w2(i)*(z-q[(i+1)%n])**2)/2+(x[i]**2-1)**2/4))}
 function w2(i){return Math.max(x[i],0)**2}
 const E=energy(),obs=()=>mean(q.map((z,i)=>z*d[i]));let [f,g]=force(),tr=[[mean(q),obs()]],en=0,opened=0;
 for(let j=0;j<Math.round(6/dt);j++){for(let i=0;i<n;i++){v[i]+=dt*f[i]/2;p[i]+=dt*g[i]/2;q[i]+=dt*v[i];x[i]+=dt*p[i]}[f,g]=force();for(let i=0;i<n;i++){v[i]+=dt*f[i]/2;p[i]+=dt*g[i]/2}tr.push([mean(q),obs()]);en=Math.max(en,Math.abs(energy()-E)/E);opened=Math.max(opened,x.filter(z=>z<=0).length)}
 return {tr,en,opened,E,dRms:Math.sqrt(mean(d.map(z=>z*z)))};
}
function compare(n,kind,pattern,eps,dt,base){
 const z=run(n,kind,pattern,eps,dt), tr=z.tr,b=base.tr;
 let prev=0,cur=-dt*dt*tr[0][1]/2,prev0=0,cur0=-dt*dt*b[0][1]/2,ledger=0,taylor=0,signal=0,bound=0;
 for(let j=1;j<tr.length;j++){
 const delta=tr[j][0]-b[j][0];ledger=Math.max(ledger,Math.abs(delta-eps*cur));taylor=Math.max(taylor,Math.abs(delta-eps*cur0));signal=Math.max(signal,Math.abs(delta));
 const lim=Math.abs(eps)*j*dt*z.dRms*Math.sqrt(2*z.E/(n*(1-Math.abs(eps))));bound=Math.max(bound,Math.abs(delta)/lim);
 const next=(2-dt*dt)*cur-prev-dt*dt*tr[j][1],next0=(2-dt*dt)*cur0-prev0-dt*dt*b[j][1];prev=cur;cur=next;prev0=cur0;cur0=next0;
 }
 if(ledger>1e-10||z.en>0.001||bound>1.001)throw Error('ledger, energy or bound');
 maxLedger=Math.max(maxLedger,ledger);maxEnergy=Math.max(maxEnergy,z.en,base.en);maxBound=Math.max(maxBound,bound);
 return {n,kind,pattern,eps,dt,signal,taylor,ledger,en:z.en,bound,opened:z.opened};
}
for(const n of [8,16])for(const kind of ['flat','power','random'])for(const pattern of ['alt','block']){
 let rows=[];
 for(const dt of [.01,.005]){
 const b=run(n,kind,pattern,0,dt);
 for(const eps of [.005,.01,.02])rows.push(compare(n,kind,pattern,eps,dt,b));
 }
 for(let i=0;i<3;i++){maxRef=Math.max(maxRef,Math.abs(rows[i].signal-rows[i+3].signal));out.push(rows[i+3]);}
 for(let i=3;i<5;i++)maxTaylorRatio=Math.max(maxTaylorRatio,rows[i+1].taylor/rows[i].taylor);
}
if(maxRef>1e-4||maxTaylorRatio>5)throw Error('refinement or perturbative scaling');
return {maxLedger,maxEnergy,maxBound,maxRef,maxTaylorRatio,out};
}
const a=cert(),b=cert();if(JSON.stringify(a)!==JSON.stringify(b))throw Error("replay");console.log(JSON.stringify(a,null,2));
```
