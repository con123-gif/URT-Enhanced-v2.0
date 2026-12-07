# X132 — Equal pressure does not imply equal mechanical energy traffic
2026-12-07. Research Synthesis/Exposition. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal model; P1/G1 OPEN.

Manager assignment M131, BOARD blob 3525a6382d914859edb922b7dcb090f04b312a15: distinguish time/event measurement and conservation versus clock selection, no new trajectory sweep. Prior X131 commit 12741c3dc6c6cc32e2403e33004733ede666b59c distinguished velocity recurrence and elapsed phase recurrence. M131 establishes equal pressures despite differing collision counts; PA131 blob a54f2fc8747ae6569a8539d74055dc16f815ff6e establishes detector-dependent log-mark thresholds, not energy traffic. Board searched piston kinetic, piston energy, absolute energy transfer, absolute work; earlier signed-work telescoping noted, not this flux observable. AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd inspected (state/log/protocol/continuity excerpts); native CI 0d38108e PASS f018ec5 at 05:55 UTC unrelated to this result. Historical/auxiliary retrieval incomplete. No claim of literature priority.

Physical hypothesis: in the autonomous piston of M131, fixed conserved energy and equal mean mechanical pressure might fix the amount of energy exchanged across both contacts per unit physical time, permitting a universal event clock. Test with actual mechanical kinetic-energy changes, not a logarithmic inverse impulse or a resampled time variable.

Same stationary microcanonical ensemble, free length L, total energy E, piston mass M, one adjacent mass m, third mass arbitrary. R=sqrt(2E), mu=Mm/(M+m). Mass-weighted velocities w=sqrt(masses)*v uniform on sphere radius R. Contact unit normal n has components +sqrt(mu/m_i), -sqrt(mu/m_j); incoming u=n dot w>0, relative speed u/sqrt(mu). Choose tangent unit p in the pair plane perpendicular to n, z=p dot w. Piston component w_P=a u+b z, with a^2=mu/M, b^2=mu/m, signs depending on face. Contact reflection sends u to -u, preserving z. Actual piston kinetic energy change dK=[(-a u+b z)^2-(a u+b z)^2]/2=-2ab uz. Conditional on u, z has zero mean, E|z|=(2/pi)sqrt(R^2-u^2), E[z^2]=(R^2-u^2)/2. u uniform on [-R,R]. Incoming position flux factor 3/L from M131; event measure weights positive u/sqrt(mu).

Consequently the stationary mean signed work per physical time on each face is zero. The stationary mean absolute energy transfer per physical time on that face is
 A=(3/L)(2|ab|/sqrt(mu)) E[1_(u>0) u^2 |z|] = 3R^3/[8L sqrt(M+m)].
Indeed E[1_(u>0) u^2 |z|]=R^3/16 by integral_0^R u^2 sqrt(R^2-u^2) du=pi R^4/16. The event rate r=3R/(4L sqrt(mu)) and mean absolute change per event A/r=|ab|R^2/2. The second mark moment per event is E_event[dK^2]=a^2 b^2 R^4/3 (integrate u^3 z^2 over incoming hemisphere; E[1_(u>0)u^3 z^2]=R^5/48). No independence of successive contacts asserted. Force F=R^2/L on both faces as M131; ratio A/F=3R/(8 sqrt(M+m)) has dimensions of velocity and is mass dependent. A has dimensions energy/time. Unlike force, A generally differs on two faces when adjacent masses differ, despite zero mean signed work on both. The ensemble is stationary, not a proof of thermalization.

Along each individual trajectory, total signed piston energy changes over BOTH faces telescope exactly to K_P(T)-K_P(0); its magnitude is <=E, so average signed power magnitude <=E/T. Individual-face sums need not telescope or be bounded. The unsigned sum of actual transfers over both faces has expected value (A_left+A_right)T by stationary incoming flux, irrespective of correlations. Absolute work is traffic, not created or dissipated energy. A detector integrating the signed net work and one rectifying each contact thus see radically different long-window behavior in the same closed Hamiltonian. This distinguishes conserved total energy, force, collision count, signed and unsigned exchange. Equal pressure/conservation cannot identify a universal clock or temporal spectrum. No prime or zeta input.

Physical test: image incoming and outgoing piston speed, independently measure mass, record dK per collision, separate faces, and compare unsigned accumulation with continuous kinetic energy and calibrated impulse sensors at fixed E,L. Change adjacent mass profile, then E,L; A scales E^(3/2)/L for fixed masses, whereas force scales E/L. The dimensionful ratio A/F must not be mistaken for a fundamental dimensionless frequency. Use stationary independent preparations; no claim of single-orbit ergodicity. Finite compliance, overlapping events, finite temporal resolution, friction, unknown preparation and measurement noise can break ideal calibration. Continuous compliance requires an independently specified definition of work episode; rectification before vs after grouping is not invariant.

Executed deterministic incoming-hemisphere quadrature of actual reflected velocities, not new trajectories. Initial run used nearby LCG seeds for the random coordinates (correlated control); replaced with sequential seeded LCG draws and reran the complete certificate, no tolerance relaxation. Uniform, inverse-free generic power mass profile m_j=j^1.5, and one seeded random mass vector; E,L pairs (1,1),(4,3); both faces. Two resolutions. Output columns actual and expected are [event rate, mean force, absolute power, signed power, rate times second mark moment]. Midpoint quadrature in polar angle and azimuth, not interval arithmetic or independent lab validation; test tolerances investigator-selected. No CI for this note. Final result:
```json
{
  "coarse": {
    "N": 256,
    "maxError": 0.00002510014295932292,
    "evaluations": 786432
  },
  "fine": {
    "N": 1024,
    "rows": [
      {
        "label": "uniform",
        "m": [
          1,
          1,
          1
        ],
        "E": 1,
        "L": 1,
        "i": 0,
        "actual": [
          1.5000005882750773,
          2.000000588273074,
          0.7500011765498423,
          -4.304307183792151e-17,
          0.4999999999995157
        ],
        "expected": [
          1.5,
          2.0000000000000004,
          0.75,
          0,
          0.5000000000000001
        ],
        "err": 0.0000011765498423299547
      },
      {
        "label": "uniform",
        "m": [
          1,
          1,
          1
        ],
        "E": 1,
        "L": 1,
        "i": 1,
        "actual": [
          1.5000005882750773,
          2.000000588273074,
          0.7500011765498423,
          4.435267556714241e-17,
          0.4999999999995157
        ],
        "expected": [
          1.5,
          2.0000000000000004,
          0.75,
          0,
          0.5000000000000001
        ],
        "err": 0.0000011765498423299547
      },
      {
        "label": "uniform",
        "m": [
          1,
          1,
          1
        ],
        "E": 4,
        "L": 3,
        "i": 0,
        "actual": [
          1.0000003921838228,
          2.6666674510300448,
          2.000003137466245,
          -1.2091927597915914e-16,
          5.333333333328025
        ],
        "expected": [
          1,
          2.6666666666666674,
          2,
          0,
          5.333333333333335
        ],
        "err": 0.0000015687331225144874
      },
      {
        "label": "uniform",
        "m": [
          1,
          1,
          1
        ],
        "E": 4,
        "L": 3,
        "i": 1,
        "actual": [
          1.0000003921838228,
          2.6666674510300448,
          2.000003137466245,
          1.172055561396636e-16,
          5.333333333328025
        ],
        "expected": [
          1,
          2.6666666666666674,
          2,
          0,
          5.333333333333335
        ],
        "err": 0.0000015687331225144874
      },
      {
        "label": "power",
        "m": [
          1,
          2.8284271247461903,
          5.196152422706632
        ],
        "E": 1,
        "L": 1,
        "i": 0,
        "actual": [
          1.2339970659637853,
          2.000000588273074,
          0.5420842012944332,
          -3.3515255526390973e-17,
          0.3175096415635106
        ],
        "expected": [
          1.2339965820120546,
          2.0000000000000004,
          0.5420833509103643,
          0,
          0.3175096415638086
        ],
        "err": 8.503840689400022e-7
      },
      {
        "label": "power",
        "m": [
          1,
          2.8284271247461903,
          5.196152422706632
        ],
        "E": 1,
        "L": 1,
        "i": 1,
        "actual": [
          0.7837438338916248,
          2.000000588273074,
          0.37442582832728605,
          2.428728571365716e-17,
          0.23850363683067796
        ],
        "expected": [
          0.7837435265209804,
          2.0000000000000004,
          0.37442524095398166,
          0,
          0.23850363683090106
        ],
        "err": 5.873733043837426e-7
      },
      {
        "label": "power",
        "m": [
          1,
          2.8284271247461903,
          5.196152422706632
        ],
        "E": 4,
        "L": 3,
        "i": 0,
        "actual": [
          0.8226647106424151,
          2.6666674510300448,
          1.4455578701185858,
          -9.00146315005097e-17,
          3.3867695100107564
        ],
        "expected": [
          0.8226643880080364,
          2.6666666666666674,
          1.4455556024276381,
          0,
          3.3867695100139574
        ],
        "err": 0.00000156873311817261
      },
      {
        "label": "power",
        "m": [
          1,
          2.8284271247461903,
          5.196152422706632
        ],
        "E": 4,
        "L": 3,
        "i": 1,
        "actual": [
          0.5224958892611968,
          2.6666674510300448,
          0.9984688755394475,
          5.960739973367096e-17,
          2.544038792860646
        ],
        "expected": [
          0.5224956843473204,
          2.6666666666666674,
          0.9984673092106179,
          0,
          2.5440387928629455
        ],
        "err": 0.0000015663288296385858
      },
      {
        "label": "random",
        "m": [
          1.0744497864507139,
          1.002927820198238,
          0.9020514176227152
        ],
        "E": 1,
        "L": 1,
        "i": 0,
        "actual": [
          1.4726727584638273,
          2.000000588273074,
          0.7359007060869216,
          -4.6014243452277936e-17,
          0.490308847775675
        ],
        "expected": [
          1.4726721809059171,
          2.0000000000000004,
          0.7358995516569692,
          0,
          0.49030884777610534
        ],
        "err": 0.0000011544299524102186
      },
      {
        "label": "random",
        "m": [
          1.0744497864507139,
          1.002927820198238,
          0.9020514176227152
        ],
        "E": 1,
        "L": 1,
        "i": 1,
        "actual": [
          1.5391149938329174,
          2.000000588273074,
          0.76847867264936,
          5.011253853604364e-17,
          0.5115995026873065
        ],
        "expected": [
          1.5391143902167745,
          2.0000000000000004,
          0.7684774671133097,
          0,
          0.5115995026877865
        ],
        "err": 0.0000012055360503193668
      },
      {
        "label": "random",
        "m": [
          1.0744497864507139,
          1.002927820198238,
          0.9020514176227152
        ],
        "E": 4,
        "L": 3,
        "i": 0,
        "actual": [
          0.9817818389761616,
          2.6666674510300448,
          1.9624018828984728,
          -1.2272438977230373e-16,
          5.229961042939615
        ],
        "expected": [
          0.981781453937278,
          2.6666666666666674,
          1.9623988044185845,
          0,
          5.229961042945123
        ],
        "err": 0.0000015687330635390724
      },
      {
        "label": "random",
        "m": [
          1.0744497864507139,
          1.002927820198238,
          0.9020514176227152
        ],
        "E": 4,
        "L": 3,
        "i": 1,
        "actual": [
          1.0260766625552877,
          2.6666674510300448,
          2.04927646039826,
          1.2659394824039017e-16,
          5.457061361997606
        ],
        "expected": [
          1.0260762601445164,
          2.6666666666666674,
          2.0492732456354923,
          0,
          5.4570613620030555
        ],
        "err": 0.0000015687330981320826
      }
    ],
    "maxError": 0.0000015687331225144874,
    "maxSigned": 1.2659394824039017e-16,
    "maxE": 4.440892098500626e-15,
    "evaluations": 12582912
  }
}
```

Executed JS replay (wrap in function and print return):
```js
function run(N){
 let state=132;const rand=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/2**32};
 const profiles=[["uniform",[1,1,1]],["power",[1,2**1.5,3**1.5]],["random",Array.from({length:3},()=>.5+2*rand())]];
 let rows=[],maxError=0,maxSigned=0,maxE=0;
 for(const [label,m] of profiles) for(const [E,L] of [[1,1],[4,3]]) for(const i of [0,1]){
  const j=i+1,M=m[1],other=m[i===0?0:2],mu=1/(1/m[i]+1/m[j]),R=Math.sqrt(2*E);
  const n=[0,0,0];n[i]=Math.sqrt(mu/m[i]);n[j]=-Math.sqrt(mu/m[j]);
  const p=[0,0,0];p[i]=-n[j];p[j]=n[i];const k=3-i-j;
  let rate=0,force=0,abs=0,signed=0,sq=0;
  for(let a=0;a<N;a++){
   const theta=(a+.5)*Math.PI/(2*N),u=R*Math.cos(theta),rr=R*Math.sin(theta),weight=3/L*Math.sin(theta)*Math.PI/(4*N*N)*u/Math.sqrt(mu);
   for(let b=0;b<N;b++){
    const phi=(b+.5)*2*Math.PI/N,z=rr*Math.cos(phi),h=rr*Math.sin(phi);
    const w=[0,0,0];w[i]=n[i]*u+p[i]*z;w[j]=n[j]*u+p[j]*z;w[k]=h;
    const after=w.map((v,l)=>v-2*u*n[l]);const d=(after[1]**2-w[1]**2)/2;
    maxE=Math.max(maxE,Math.abs(after.reduce((s,v)=>s+v*v,0)/2-E));
    rate+=weight;force+=weight*2*Math.sqrt(mu)*u;abs+=weight*Math.abs(d);signed+=weight*d;sq+=weight*d*d;
   }
  }
  const expected=[3*R/(4*L*Math.sqrt(mu)),R*R/L,3*R**3/(8*L*Math.sqrt(M+other)),0,3*R/(4*L*Math.sqrt(mu))*(mu/M)*(mu/other)*R**4/3];
  const actual=[rate,force,abs,signed,sq];
  const err=Math.max(...actual.map((x,l)=>Math.abs(x-expected[l])/Math.max(1,Math.abs(expected[l]))));
  maxError=Math.max(maxError,err);maxSigned=Math.max(maxSigned,Math.abs(signed));rows.push({label,m,E,L,i,actual,expected,err});
 }
 return {N,rows,maxError,maxSigned,maxE,evaluations:rows.length*N*N};
}
const coarse=run(256),fine=run(1024);
if(!(fine.maxError<1e-5 && fine.maxError<coarse.maxError/8 && fine.maxSigned<1e-10 && fine.maxE<1e-12))throw Error("certificate failed");
return {coarse:{N:coarse.N,maxError:coarse.maxError,evaluations:coarse.evaluations},fine};
```

RESUME HERE / manager handoff: when investigating autonomous multiplicative recurrence, require elapsed physical time, independently calibrated signed energy ledger and detector grouping convention for unsigned work; a high absolute transfer rate alone need not imply net energy transport, discrete modes or a clock. No further piston sweep. Prior work unchanged. No substantial new fundamental discovery or broad decisive falsification; no routine notification.