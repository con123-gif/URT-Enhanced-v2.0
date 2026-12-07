# PCT140 — Broadband nonlinear reservoir frequency competition
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped model); broader P1/G1 OPEN. Manager handoff via this note. Prior PCT139 c7b5139e5beddf200a7b3bac70c75305831c381d tested engineered matched single reservoir modes; this run removes that calibration. AGENTS, leading research state/log/protocol/continuity, BOARD leading section, PCT139, latest unrelated Cathedral CI summary 47848964742 checked; historical archive inspection incomplete. No modifications to protected workflow, gates, board, registry or schedules.

Hypothesis: reciprocal coupling of multiple independently generated mechanical oscillators might spontaneously concentrate radiation in a universal spectral channel, with a critical total energy independent of material or initial phase. Four reservoir and seven radiating unit-mass coordinates, nondimensional units. Broadband velocity preparation only, exact same total initial energy E, reservoir share 1-frac. Frequencies generated separately from regular, generic power-law and seeded random profiles, no primes/zeta/critical-line or engineered frequency relation. Couplings positive weights independently generated from the stated seed. Potential V=sum_i k_i(q_i+g sum_j W_ij x_j²/k_i)²/2 + sum_j b_j x_j²/2, k_i=omega_i², b_j=nu_j². Null linear V uses g=0 interaction; generic quartic control adds sum_i,j (g W_ij q_i x_j)² to the linear potential. Damped reciprocal gradient dynamics Hdot=-2dq sum qdot²-2dx sum xdot²; integrate both radiation ledgers, no external drive. With positive damping and coercive potential, unique equilibrium is zero: q stationarity sets every squared bracket zero, then x stationarity forces each x=0. LaSalle gives decay to zero, so measured fractions describe finite-time energy partition, not a stable nonzero attractor. Exact scaling obstruction: q,x,velocities -> a times themselves, g -> g/a, E -> a² E; k,b,W,damping,time unchanged. Potential/kinetic/dissipation scale a², equations scale a; normalized energy fractions and actual velocity spectral peak frequencies invariant. Thus absolute critical energy cannot be universal across coupling magnitudes in this family; only a dimensionless combination such as g²E (with other constants fixed) can label a transition. This is a model symmetry, not an RH theorem. Radiation observable is dissipated channel power integrated in time; independent peak measurement FFT of sampled velocity of the highest-energy channel (ideal constant impedance makes velocity spectrum proportional to radiated energy spectrum). Effective channel number is inverse participation ratio of normalized radiated energy. No arithmetic spectrum comparison attempted because there is no independent frequency-to-arithmetic observable mapping. Results below. Numerical assertions: energy ledger <2e-4, exact scaling channel fraction residual <1e-11, step refinement <1e-3. Parameters, models, seeds, time horizon, finite sample frequency resolution and thresholds investigator selected, small model, no independent CI/lab, finite duration; FFT rectangular window and zero-padding can affect peak estimate, no frequency fitting. Random seeds also change coupling W, so not isolated frequency-disorder test. Quartic comparison is not matched effective nonlinear strength. No fundamental discovery; no notification warranted. Next: replace independent radiation channels by common waveguide with interference and explicitly matched coupling matrices, test whether broadband competition is robust under change of radiation topology. This is a separate model from native Cathedral operators.

## Executed V8 JavaScript (Node replay)
~~~javascript
function experiment(){
 const M=4,N=7, h0=.025,T=250, dq=.008,dx=.045;
 function rng(s){return ()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296}}
 function material(kind,seed){let r=rng(seed),q=Array.from({length:M},(_,i)=>kind==="power"?.95*(i+1)**.46:kind==="regular"?1.1+.39*i:.9+1.45*r()),w=Array.from({length:N},(_,j)=>kind==="power"?.52*(j+1)**.49:kind==="regular"?.57+.16*j:.5+1.05*r()),W=Array.from({length:M},()=>Array.from({length:N},()=>.1+.9*r()));return {q,w,W,kind,seed}}
 function peak(v,h){let L=1;while(L<v.length)L*=2;let a=new Float64Array(L),b=new Float64Array(L);for(let i=0;i<v.length;i++)a[i]=v[i];for(let i=1,j=0;i<L;i++){let k=L>>1;for(;j&k;k>>=1)j^=k;j^=k;if(i<j){let t=a[i];a[i]=a[j];a[j]=t}}for(let l=2;l<=L;l*=2){for(let j=0;j<l/2;j++){let c=Math.cos(-2*Math.PI*j/l),s=Math.sin(-2*Math.PI*j/l);for(let i=j;i<L;i+=l){let k=i+l/2,ar=c*a[k]-s*b[k],br=s*a[k]+c*b[k];a[k]=a[i]-ar;b[k]=b[i]-br;a[i]+=ar;b[i]+=br}}}let best=1,total=0,p=0;for(let i=1;i<L/2;i++){let z=a[i]**2+b[i]**2;total+=z;if(z>p){p=z;best=i}}return {omega:2*Math.PI*best/(L*h),bin:2*Math.PI/(L*h),singleBin:p/total}}
 function run(s,E,g,prep=401,mode="cubic",h=h0,frac=.001){
 let r=rng(prep),u=Array.from({length:M},()=>2*r()-1),v=Array.from({length:N},()=>2*r()-1),uq=Math.hypot(...u),vx=Math.hypot(...v),n=M+N,D=2*n+N+1,z=new Float64Array(D),k=s.q.map(x=>x*x),b=s.w.map(x=>x*x);for(let i=0;i<M;i++)z[n+i]=u[i]/uq*Math.sqrt(2*E*(1-frac));for(let j=0;j<N;j++)z[n+M+j]=v[j]/vx*Math.sqrt(2*E*frac);
 function ev(z,out){out.fill(0);for(let i=0;i<n;i++)out[i]=z[n+i];for(let i=0;i<M;i++){let Q=z[i],f=k[i]*Q;for(let j=0;j<N;j++){let x=z[M+j],c=g*s.W[i][j];if(mode==="cubic")f+=c*x*x;else if(mode==="quartic")f+=2*c*c*Q*x*x;}out[n+i]=-f-2*dq*z[n+i];out[D-1]+=2*dq*z[n+i]**2;if(mode==="cubic"){for(let j=0;j<N;j++)out[n+M+j]-=2*g*s.W[i][j]*z[M+j]*f/k[i]}else if(mode==="quartic"){for(let j=0;j<N;j++)out[n+M+j]-=2*(g*s.W[i][j])**2*Q*Q*z[M+j]}}
 for(let j=0;j<N;j++){let a=M+j;out[n+a]-=b[j]*z[a]+2*dx*z[n+a];out[2*n+j]=2*dx*z[n+a]**2}}
 function H(z){let e=0;for(let i=0;i<n;i++)e+=z[n+i]**2/2;for(let j=0;j<N;j++)e+=b[j]*z[M+j]**2/2;for(let i=0;i<M;i++){let q=z[i];if(mode==="cubic")for(let j=0;j<N;j++)q+=g*s.W[i][j]*z[M+j]**2/k[i];e+=k[i]*q*q/2;if(mode==="quartic")for(let j=0;j<N;j++)e+=(g*s.W[i][j]*q*z[M+j])**2}return e}
 let A=new Float64Array(D),B=new Float64Array(D),C=new Float64Array(D),F=new Float64Array(D),tmp=new Float64Array(D),hist=Array.from({length:N},()=>[]),err=0,steps=Math.round(T/h);h=T/steps;let stride=Math.round(.1/h);
 for(let m=0;m<steps;m++){ev(z,A);for(let i=0;i<D;i++)tmp[i]=z[i]+h*A[i]/2;ev(tmp,B);for(let i=0;i<D;i++)tmp[i]=z[i]+h*B[i]/2;ev(tmp,C);for(let i=0;i<D;i++)tmp[i]=z[i]+h*C[i];ev(tmp,F);for(let i=0;i<D;i++)z[i]+=h*(A[i]+2*B[i]+2*C[i]+F[i])/6;
 if(m%stride===0){let ledger=H(z)+z[D-1];for(let j=0;j<N;j++){ledger+=z[2*n+j];hist[j].push(z[n+M+j])}err=Math.max(err,Math.abs(ledger-E)/E)}}
 let share=Array.from({length:N},(_,j)=>z[2*n+j]/E),total=share.reduce((a,b)=>a+b,0),winner=share.indexOf(Math.max(...share)),eff=total*total/share.reduce((a,b)=>a+b*b,0);
 err=Math.max(err,Math.abs(H(z)/E+z[D-1]/E+total-1));if(err>2e-4)throw Error("energy "+err);
 return {kind:s.kind,seed:s.seed,E,g,prep,mode,h,frac,q:s.q,w:s.w,share,total,winner,winnerBare:s.w[winner],effectiveChannels:eff,peak:peak(hist[winner],h*stride),reservoirLoss:z[D-1]/E,residual:H(z)/E,err}
 }
 let mats=[material("regular",811),material("power",811),...([811,812,813,814].map(s=>material("random",s)))],rows=[];
 for(let s of mats)for(let E of [.04,.2,1,4])rows.push(run(s,E,.5));
 for(let s of mats){rows.push(run(s,1,.5,401,"linear"),run(s,1,.5,401,"quartic"))}
 for(let p of [402,403,404])rows.push(run(mats[2],1,.5,p));
 let base=rows[10],scaled=run(mats[2],4,.25),ref=run(mats[2],1,.5,401,"cubic",h0/2);
 rows.push(scaled,ref);
 let sc=Math.max(...base.share.map((v,j)=>Math.abs(v-scaled.share[j]))),rf=Math.max(...base.share.map((v,j)=>Math.abs(v-ref.share[j])));if(sc>1e-11||rf>1e-3)throw Error("checks "+sc+" "+rf);
 let summary={n:rows.length,scaleErr:sc,refErr:rf,maxLedger:Math.max(...rows.map(r=>r.err)),cubic:rows.slice(0,24).map(r=>({kind:r.kind,seed:r.seed,E:r.E,total:r.total,winner:r.winner,bare:r.winnerBare,peak:r.peak.omega,eff:r.effectiveChannels})),controls:rows.slice(24,39).map(r=>({kind:r.kind,seed:r.seed,mode:r.mode,prep:r.prep,total:r.total,winner:r.winner,eff:r.effectiveChannels}))};return {summary,rows}
}
console.log(JSON.stringify(experiment(),null,2));
~~~
## Complete executed output
~~~json
{
  "summary": {
    "n": 41,
    "scaleErr": 0,
    "refErr": 4.607485075414086e-8,
    "maxLedger": 5.854778197811328e-7,
    "cubic": [
      {
        "kind": "regular",
        "seed": 811,
        "E": 0.04,
        "total": 0.0011513857235347705,
        "winner": 3,
        "bare": 1.0499999999999998,
        "peak": 1.043106935762236,
        "eff": 2.9524823076533573
      },
      {
        "kind": "regular",
        "seed": 811,
        "E": 0.2,
        "total": 0.0027042993400997243,
        "winner": 0,
        "bare": 0.57,
        "peak": 0.5522330836388308,
        "eff": 2.8052843394708833
      },
      {
        "kind": "regular",
        "seed": 811,
        "E": 1,
        "total": 0.1504713722468092,
        "winner": 0,
        "bare": 0.57,
        "peak": 0.5522330836388308,
        "eff": 1.1674141709439416
      },
      {
        "kind": "regular",
        "seed": 811,
        "E": 4,
        "total": 0.5168289765900935,
        "winner": 0,
        "bare": 0.57,
        "peak": 0.5368932757599744,
        "eff": 2.319960560981594
      },
      {
        "kind": "power",
        "seed": 811,
        "E": 0.04,
        "total": 0.00107145774760068,
        "winner": 3,
        "bare": 1.0256820126730937,
        "peak": 1.0277671278833795,
        "eff": 2.982604848041969
      },
      {
        "kind": "power",
        "seed": 811,
        "E": 0.2,
        "total": 0.00243911109802697,
        "winner": 0,
        "bare": 0.52,
        "peak": 0.4755340442445487,
        "eff": 2.432664787663302
      },
      {
        "kind": "power",
        "seed": 811,
        "E": 1,
        "total": 0.1463734574074677,
        "winner": 0,
        "bare": 0.52,
        "peak": 0.4755340442445487,
        "eff": 1.0634432062816563
      },
      {
        "kind": "power",
        "seed": 811,
        "E": 4,
        "total": 0.48358536193294205,
        "winner": 0,
        "bare": 0.52,
        "peak": 0.3067961575771282,
        "eff": 1.485518020493734
      },
      {
        "kind": "random",
        "seed": 811,
        "E": 0.04,
        "total": 0.0009805329260911978,
        "winner": 3,
        "bare": 1.1720919972169215,
        "peak": 1.165825398793087,
        "eff": 2.7345040603894613
      },
      {
        "kind": "random",
        "seed": 811,
        "E": 0.2,
        "total": 0.000993085190790001,
        "winner": 3,
        "bare": 1.1720919972169215,
        "peak": 1.165825398793087,
        "eff": 2.898589034183714
      },
      {
        "kind": "random",
        "seed": 811,
        "E": 1,
        "total": 0.120716003674184,
        "winner": 4,
        "bare": 0.5795388674130664,
        "peak": 0.5522330836388308,
        "eff": 1.296794247250124
      },
      {
        "kind": "random",
        "seed": 811,
        "E": 4,
        "total": 0.42663713437991785,
        "winner": 5,
        "bare": 0.6811521057155915,
        "peak": 0.7823302018216769,
        "eff": 2.1839189784347623
      },
      {
        "kind": "random",
        "seed": 812,
        "E": 0.04,
        "total": 0.0010869659027470326,
        "winner": 3,
        "bare": 1.0840526070911438,
        "peak": 1.0891263593988052,
        "eff": 2.926808649642972
      },
      {
        "kind": "random",
        "seed": 812,
        "E": 0.2,
        "total": 0.0016066006268463556,
        "winner": 2,
        "bare": 0.8630859471508302,
        "peak": 0.859029241215959,
        "eff": 2.6077357457189145
      },
      {
        "kind": "random",
        "seed": 812,
        "E": 1,
        "total": 0.04234204316427938,
        "winner": 2,
        "bare": 0.8630859471508302,
        "peak": 0.8436894333371027,
        "eff": 1.0935458817942023
      },
      {
        "kind": "random",
        "seed": 812,
        "E": 4,
        "total": 0.4713994562803678,
        "winner": 0,
        "bare": 1.0824126121937296,
        "peak": 1.1044661672776617,
        "eff": 2.904723152984232
      },
      {
        "kind": "random",
        "seed": 813,
        "E": 0.04,
        "total": 0.0010425921933192534,
        "winner": 3,
        "bare": 0.9960132169653662,
        "peak": 0.9970875121256667,
        "eff": 2.6842909665327364
      },
      {
        "kind": "random",
        "seed": 813,
        "E": 0.2,
        "total": 0.0012023873082390702,
        "winner": 3,
        "bare": 0.9960132169653662,
        "peak": 0.9817477042468103,
        "eff": 2.681390062174929
      },
      {
        "kind": "random",
        "seed": 813,
        "E": 1,
        "total": 0.004298413983544046,
        "winner": 3,
        "bare": 0.9960132169653662,
        "peak": 0.966407896367954,
        "eff": 1.9923188625510326
      },
      {
        "kind": "random",
        "seed": 813,
        "E": 4,
        "total": 0.2546383506713928,
        "winner": 3,
        "bare": 0.9960132169653662,
        "peak": 0.935728280610241,
        "eff": 3.090061710383369
      },
      {
        "kind": "random",
        "seed": 814,
        "E": 0.04,
        "total": 0.0011794482164431352,
        "winner": 3,
        "bare": 0.9079738268395886,
        "peak": 0.9050486648525282,
        "eff": 2.496670845444368
      },
      {
        "kind": "random",
        "seed": 814,
        "E": 0.2,
        "total": 0.0021894028124873595,
        "winner": 3,
        "bare": 0.9079738268395886,
        "peak": 0.8743690490948154,
        "eff": 2.5179034837073244
      },
      {
        "kind": "random",
        "seed": 814,
        "E": 1,
        "total": 0.2934306263839688,
        "winner": 6,
        "bare": 0.6358734086505138,
        "peak": 0.5675728915176872,
        "eff": 1.4824679520870745
      },
      {
        "kind": "random",
        "seed": 814,
        "E": 4,
        "total": 0.4019762323361791,
        "winner": 3,
        "bare": 0.9079738268395886,
        "peak": 0.9050486648525282,
        "eff": 2.1364559888361927
      }
    ],
    "controls": [
      {
        "kind": "regular",
        "seed": 811,
        "mode": "linear",
        "prep": 401,
        "total": 0.0010000000092436922,
        "winner": 3,
        "eff": 2.6429034394823567
      },
      {
        "kind": "regular",
        "seed": 811,
        "mode": "quartic",
        "prep": 401,
        "total": 0.0010247147428274384,
        "winner": 3,
        "eff": 2.6134609057538256
      },
      {
        "kind": "power",
        "seed": 811,
        "mode": "linear",
        "prep": 401,
        "total": 0.0010000000077325392,
        "winner": 3,
        "eff": 2.642903436137344
      },
      {
        "kind": "power",
        "seed": 811,
        "mode": "quartic",
        "prep": 401,
        "total": 0.0010064180114660274,
        "winner": 3,
        "eff": 2.6624169388756123
      },
      {
        "kind": "random",
        "seed": 811,
        "mode": "linear",
        "prep": 401,
        "total": 0.0010000000144176832,
        "winner": 3,
        "eff": 2.6429034406039817
      },
      {
        "kind": "random",
        "seed": 811,
        "mode": "quartic",
        "prep": 401,
        "total": 0.0010038105778735862,
        "winner": 3,
        "eff": 2.639353955554955
      },
      {
        "kind": "random",
        "seed": 812,
        "mode": "linear",
        "prep": 401,
        "total": 0.0010000000063554997,
        "winner": 3,
        "eff": 2.642903426723081
      },
      {
        "kind": "random",
        "seed": 812,
        "mode": "quartic",
        "prep": 401,
        "total": 0.0009891835268344461,
        "winner": 3,
        "eff": 2.631415716500173
      },
      {
        "kind": "random",
        "seed": 813,
        "mode": "linear",
        "prep": 401,
        "total": 0.0010000000091339595,
        "winner": 3,
        "eff": 2.6429034391705253
      },
      {
        "kind": "random",
        "seed": 813,
        "mode": "quartic",
        "prep": 401,
        "total": 0.0010032928411227624,
        "winner": 3,
        "eff": 2.6342677656284157
      },
      {
        "kind": "random",
        "seed": 814,
        "mode": "linear",
        "prep": 401,
        "total": 0.0010000000040820023,
        "winner": 3,
        "eff": 2.6429034333566435
      },
      {
        "kind": "random",
        "seed": 814,
        "mode": "quartic",
        "prep": 401,
        "total": 0.0008770561270548996,
        "winner": 3,
        "eff": 2.8542346922142485
      },
      {
        "kind": "random",
        "seed": 811,
        "mode": "cubic",
        "prep": 402,
        "total": 0.4819344847964498,
        "winner": 4,
        "eff": 1.4822519296184702
      },
      {
        "kind": "random",
        "seed": 811,
        "mode": "cubic",
        "prep": 403,
        "total": 0.1970915280190718,
        "winner": 4,
        "eff": 2.023227972953329
      },
      {
        "kind": "random",
        "seed": 811,
        "mode": "cubic",
        "prep": 404,
        "total": 0.002247243719384247,
        "winner": 4,
        "eff": 3.367282714699435
      }
    ]
  },
  "rows": [
    {
      "kind": "regular",
      "seed": 811,
      "E": 0.04,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.1,
        1.4900000000000002,
        1.8800000000000001,
        2.27
      ],
      "w": [
        0.57,
        0.73,
        0.8899999999999999,
        1.0499999999999998,
        1.21,
        1.37,
        1.5299999999999998
      ],
      "share": [
        0.0001070791291546536,
        0.0000049806410200795046,
        0.0002943713220701044,
        0.0005755782422587611,
        1.5245840468692977e-8,
        0.000033537761186326936,
        0.00013582338200437594
      ],
      "total": 0.0011513857235347705,
      "winner": 3,
      "winnerBare": 1.0499999999999998,
      "effectiveChannels": 2.9524823076533573,
      "peak": {
        "omega": 1.043106935762236,
        "bin": 0.015339807878856412,
        "singleBin": 0.10639768794169586
      },
      "reservoirLoss": 0.9805139164305169,
      "residual": 0.01833459827281091,
      "err": 9.957313740205365e-8
    },
    {
      "kind": "regular",
      "seed": 811,
      "E": 0.2,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.1,
        1.4900000000000002,
        1.8800000000000001,
        2.27
      ],
      "w": [
        0.57,
        0.73,
        0.8899999999999999,
        1.0499999999999998,
        1.21,
        1.37,
        1.5299999999999998
      ],
      "share": [
        0.0013863168450514284,
        0.000006630492931242028,
        0.000499083726468861,
        0.0006460248348676997,
        1.4952024599304373e-8,
        0.000034213093436621815,
        0.00013201539531927203
      ],
      "total": 0.0027042993400997243,
      "winner": 0,
      "winnerBare": 0.57,
      "effectiveChannels": 2.8052843394708833,
      "peak": {
        "omega": 0.5522330836388308,
        "bin": 0.015339807878856412,
        "singleBin": 0.3347388727783143
      },
      "reservoirLoss": 0.9790244886033084,
      "residual": 0.01827111254899847,
      "err": 9.950759338739346e-8
    },
    {
      "kind": "regular",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.1,
        1.4900000000000002,
        1.8800000000000001,
        2.27
      ],
      "w": [
        0.57,
        0.73,
        0.8899999999999999,
        1.0499999999999998,
        1.21,
        1.37,
        1.5299999999999998
      ],
      "share": [
        0.13890944361753527,
        0.00003961467212520262,
        0.009827148907034058,
        0.0015014899521667215,
        1.5154524618556672e-8,
        0.00003749206880754564,
        0.0001561678746157756
      ],
      "total": 0.1504713722468092,
      "winner": 0,
      "winnerBare": 0.57,
      "effectiveChannels": 1.1674141709439416,
      "peak": {
        "omega": 0.5522330836388308,
        "bin": 0.015339807878856412,
        "singleBin": 0.11915814516221364
      },
      "reservoirLoss": 0.8357737555906408,
      "residual": 0.013754772463153327,
      "err": 9.969939662735072e-8
    },
    {
      "kind": "regular",
      "seed": 811,
      "E": 4,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.1,
        1.4900000000000002,
        1.8800000000000001,
        2.27
      ],
      "w": [
        0.57,
        0.73,
        0.8899999999999999,
        1.0499999999999998,
        1.21,
        1.37,
        1.5299999999999998
      ],
      "share": [
        0.30605829363112946,
        0.004642936087550009,
        0.11714792006797356,
        0.08785497420060712,
        2.2163969250186113e-7,
        0.00005125992014612571,
        0.0010733710429947697
      ],
      "total": 0.5168289765900935,
      "winner": 0,
      "winnerBare": 0.57,
      "effectiveChannels": 2.319960560981594,
      "peak": {
        "omega": 0.5368932757599744,
        "bin": 0.015339807878856412,
        "singleBin": 0.09416715529285827
      },
      "reservoirLoss": 0.4785021746835037,
      "residual": 0.0046687066215160816,
      "err": 1.4210488674670785e-7
    },
    {
      "kind": "power",
      "seed": 811,
      "E": 0.04,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        0.95,
        1.3067647272327565,
        1.5747056381534532,
        1.797509528778632
      ],
      "w": [
        0.52,
        0.7303113353837586,
        0.8908257423893315,
        1.0256820126730937,
        1.1441913119321663,
        1.251115649074194,
        1.349277826023256
      ],
      "share": [
        0.00010687463286789152,
        0.000005859198858513729,
        0.00025128064853589544,
        0.0005395959497877098,
        1.5462098048678783e-8,
        0.00003361833305458796,
        0.00013421352239803284
      ],
      "total": 0.00107145774760068,
      "winner": 3,
      "winnerBare": 1.0256820126730937,
      "effectiveChannels": 2.982604848041969,
      "peak": {
        "omega": 1.0277671278833795,
        "bin": 0.015339807878856412,
        "singleBin": 0.10694952829955234
      },
      "reservoirLoss": 0.9806289694250221,
      "residual": 0.018299542909968165,
      "err": 2.991740910562868e-8
    },
    {
      "kind": "power",
      "seed": 811,
      "E": 0.2,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        0.95,
        1.3067647272327565,
        1.5747056381534532,
        1.797509528778632
      ],
      "w": [
        0.52,
        0.7303113353837586,
        0.8908257423893315,
        1.0256820126730937,
        1.1441913119321663,
        1.251115649074194,
        1.349277826023256
      ],
      "share": [
        0.0014378661717938163,
        0.000007189285028576081,
        0.0003352314642517419,
        0.0004987677382319732,
        1.5788504699932002e-8,
        0.000034700460791170584,
        0.0001253401894249922
      ],
      "total": 0.00243911109802697,
      "winner": 0,
      "winnerBare": 0.52,
      "effectiveChannels": 2.432664787663302,
      "peak": {
        "omega": 0.4755340442445487,
        "bin": 0.015339807878856412,
        "singleBin": 0.20537567066812257
      },
      "reservoirLoss": 0.9793043513334246,
      "residual": 0.018256507658527,
      "err": 2.9910021348555915e-8
    },
    {
      "kind": "power",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        0.95,
        1.3067647272327565,
        1.5747056381534532,
        1.797509528778632
      ],
      "w": [
        0.52,
        0.7303113353837586,
        0.8908257423893315,
        1.0256820126730937,
        1.1441913119321663,
        1.251115649074194,
        1.349277826023256
      ],
      "share": [
        0.1418897550990877,
        0.000011851010563914236,
        0.003743344072321905,
        0.0004948197531972435,
        1.5328492407548114e-8,
        0.00004161854188737471,
        0.0001920536019171745
      ],
      "total": 0.1463734574074677,
      "winner": 0,
      "winnerBare": 0.52,
      "effectiveChannels": 1.0634432062816563,
      "peak": {
        "omega": 0.4755340442445487,
        "bin": 0.015339807878856412,
        "singleBin": 0.10871159938762139
      },
      "reservoirLoss": 0.839647238747256,
      "residual": 0.01397927196137376,
      "err": 3.188390262920393e-8
    },
    {
      "kind": "power",
      "seed": 811,
      "E": 4,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        0.95,
        1.3067647272327565,
        1.5747056381534532,
        1.797509528778632
      ],
      "w": [
        0.52,
        0.7303113353837586,
        0.8908257423893315,
        1.0256820126730937,
        1.1441913119321663,
        1.251115649074194,
        1.349277826023256
      ],
      "share": [
        0.391827044334511,
        0.017917092516145896,
        0.05879762322734249,
        0.009024786499187337,
        1.8245955183463497e-7,
        0.00010307451110304381,
        0.005915558385100499
      ],
      "total": 0.48358536193294205,
      "winner": 0,
      "winnerBare": 0.52,
      "effectiveChannels": 1.485518020493734,
      "peak": {
        "omega": 0.3067961575771282,
        "bin": 0.015339807878856412,
        "singleBin": 0.052900095117517226
      },
      "reservoirLoss": 0.5112156455578741,
      "residual": 0.005198962088105129,
      "err": 3.042107876716216e-8
    },
    {
      "kind": "random",
      "seed": 811,
      "E": 0.04,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.698040837305598,
        2.1170146610704252,
        1.0710168099030852,
        1.8978024935699067
      ],
      "w": [
        1.4326230415375902,
        0.5160867290222086,
        1.460497063258663,
        1.1720919972169215,
        0.5795388674130664,
        0.6811521057155915,
        1.3066376163624227
      ],
      "share": [
        0.0000441148234256135,
        0.000006136656566379065,
        0.00022457357312083244,
        0.0005279497725896514,
        4.223113215124025e-8,
        0.000040598143083043243,
        0.0001371177261735268
      ],
      "total": 0.0009805329260911978,
      "winner": 3,
      "winnerBare": 1.1720919972169215,
      "effectiveChannels": 2.7345040603894613,
      "peak": {
        "omega": 1.165825398793087,
        "bin": 0.015339807878856412,
        "singleBin": 0.10877284822708132
      },
      "reservoirLoss": 0.9807794889962579,
      "residual": 0.01823966102234394,
      "err": 3.1705530689762895e-7
    },
    {
      "kind": "random",
      "seed": 811,
      "E": 0.2,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.698040837305598,
        2.1170146610704252,
        1.0710168099030852,
        1.8978024935699067
      ],
      "w": [
        1.4326230415375902,
        0.5160867290222086,
        1.460497063258663,
        1.1720919972169215,
        0.5795388674130664,
        0.6811521057155915,
        1.3066376163624227
      ],
      "share": [
        0.00004306415090075521,
        0.00000873864243975143,
        0.0002131962176975646,
        0.0005188197816400219,
        0.000004097852173589731,
        0.0000663941897583253,
        0.00013877435617999295
      ],
      "total": 0.000993085190790001,
      "winner": 3,
      "winnerBare": 1.1720919972169215,
      "effectiveChannels": 2.898589034183714,
      "peak": {
        "omega": 1.165825398793087,
        "bin": 0.015339807878856412,
        "singleBin": 0.11186880342576744
      },
      "reservoirLoss": 0.9807674165802716,
      "residual": 0.018239181168123928,
      "err": 3.170608144920095e-7
    },
    {
      "kind": "random",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.698040837305598,
        2.1170146610704252,
        1.0710168099030852,
        1.8978024935699067
      ],
      "w": [
        1.4326230415375902,
        0.5160867290222086,
        1.460497063258663,
        1.1720919972169215,
        0.5795388674130664,
        0.6811521057155915,
        1.3066376163624227
      ],
      "share": [
        0.00003886130872801039,
        0.000022670111874728653,
        0.00017604532903911656,
        0.0006392392354896719,
        0.10497828693877452,
        0.01470739093822641,
        0.0001535098120515459
      ],
      "total": 0.120716003674184,
      "winner": 4,
      "winnerBare": 0.5795388674130664,
      "effectiveChannels": 1.296794247250124,
      "peak": {
        "omega": 0.5522330836388308,
        "bin": 0.015339807878856412,
        "singleBin": 0.10058388253574338
      },
      "reservoirLoss": 0.8656725758289269,
      "residual": 0.01361112902414639,
      "err": 2.9147274271945633e-7
    },
    {
      "kind": "random",
      "seed": 811,
      "E": 4,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.698040837305598,
        2.1170146610704252,
        1.0710168099030852,
        1.8978024935699067
      ],
      "w": [
        1.4326230415375902,
        0.5160867290222086,
        1.460497063258663,
        1.1720919972169215,
        0.5795388674130664,
        0.6811521057155915,
        1.3066376163624227
      ],
      "share": [
        0.00003279670978073006,
        0.00027043050211789414,
        0.000369563650187609,
        0.031769412129953094,
        0.148348569256551,
        0.2456183635107437,
        0.00022799862058378866
      ],
      "total": 0.42663713437991785,
      "winner": 5,
      "winnerBare": 0.6811521057155915,
      "effectiveChannels": 2.1839189784347623,
      "peak": {
        "omega": 0.7823302018216769,
        "bin": 0.015339807878856412,
        "singleBin": 0.031020647998433577
      },
      "reservoirLoss": 0.5679636606358601,
      "residual": 0.005399015773177109,
      "err": 1.8921104483204942e-7
    },
    {
      "kind": "random",
      "seed": 812,
      "E": 0.04,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6986027883249335,
        2.2485351205570625,
        2.0638438047957606,
        1.9514762241393329
      ],
      "w": [
        1.0824126121937296,
        1.3011831394629554,
        0.8630859471508302,
        1.0840526070911438,
        1.1136897574993783,
        0.7414730239426717,
        0.7330495471251197
      ],
      "share": [
        0.000039910707362884164,
        0.000004998162074872045,
        0.0003534812654533082,
        0.0005029788707193996,
        1.3286069063987573e-8,
        0.00003403372152298641,
        0.0001515498895445182
      ],
      "total": 0.0010869659027470326,
      "winner": 3,
      "winnerBare": 1.0840526070911438,
      "effectiveChannels": 2.926808649642972,
      "peak": {
        "omega": 1.0891263593988052,
        "bin": 0.015339807878856412,
        "singleBin": 0.10922196103425907
      },
      "reservoirLoss": 0.9806420155141521,
      "residual": 0.018270433105281137,
      "err": 5.854778197811328e-7
    },
    {
      "kind": "random",
      "seed": 812,
      "E": 0.2,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6986027883249335,
        2.2485351205570625,
        2.0638438047957606,
        1.9514762241393329
      ],
      "w": [
        1.0824126121937296,
        1.3011831394629554,
        0.8630859471508302,
        1.0840526070911438,
        1.1136897574993783,
        0.7414730239426717,
        0.7330495471251197
      ],
      "share": [
        0.00004451687932352312,
        0.000004962201178479131,
        0.0008393601695326714,
        0.0004979594263853014,
        1.4363284830705847e-8,
        0.00003518681279961605,
        0.00018460077434193385
      ],
      "total": 0.0016066006268463556,
      "winner": 2,
      "winnerBare": 0.8630859471508302,
      "effectiveChannels": 2.6077357457189145,
      "peak": {
        "omega": 0.859029241215959,
        "bin": 0.015339807878856412,
        "singleBin": 0.2154010915808932
      },
      "reservoirLoss": 0.9801375652944374,
      "residual": 0.01825524866728429,
      "err": 5.854114318859516e-7
    },
    {
      "kind": "random",
      "seed": 812,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6986027883249335,
        2.2485351205570625,
        2.0638438047957606,
        1.9514762241393329
      ],
      "w": [
        1.0824126121937296,
        1.3011831394629554,
        0.8630859471508302,
        1.0840526070911438,
        1.1136897574993783,
        0.7414730239426717,
        0.7330495471251197
      ],
      "share": [
        0.0002821781219497396,
        0.000004978009364931058,
        0.04047444479227789,
        0.0008978575877122407,
        1.2195923247538568e-7,
        0.00003916508462403098,
        0.0006432976091180663
      ],
      "total": 0.04234204316427938,
      "winner": 2,
      "winnerBare": 0.8630859471508302,
      "effectiveChannels": 1.0935458817942023,
      "peak": {
        "omega": 0.8436894333371027,
        "bin": 0.015339807878856412,
        "singleBin": 0.32473411020286735
      },
      "reservoirLoss": 0.9416646450130688,
      "residual": 0.01599273246267018,
      "err": 5.793599816561468e-7
    },
    {
      "kind": "random",
      "seed": 812,
      "E": 4,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6986027883249335,
        2.2485351205570625,
        2.0638438047957606,
        1.9514762241393329
      ],
      "w": [
        1.0824126121937296,
        1.3011831394629554,
        0.8630859471508302,
        1.0840526070911438,
        1.1136897574993783,
        0.7414730239426717,
        0.7330495471251197
      ],
      "share": [
        0.23311930973476988,
        0.000021629659274235074,
        0.07231515075399421,
        0.04297861441331401,
        0.000073005813828386,
        0.00008767162587640278,
        0.12280407427931063
      ],
      "total": 0.4713994562803678,
      "winner": 0,
      "winnerBare": 1.0824126121937296,
      "effectiveChannels": 2.904723152984232,
      "peak": {
        "omega": 1.1044661672776617,
        "bin": 0.015339807878856412,
        "singleBin": 0.13153227411164983
      },
      "reservoirLoss": 0.5247265365319201,
      "residual": 0.0038736616816012585,
      "err": 3.455061108326163e-7
    },
    {
      "kind": "random",
      "seed": 813,
      "E": 0.04,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.699164739344269,
        0.9300555800436996,
        1.6066707996884362,
        2.0051499547087586
      ],
      "w": [
        0.7322021828498692,
        1.036279549903702,
        1.3156748310429975,
        0.9960132169653662,
        0.59784064758569,
        0.801793942169752,
        1.2094614778878168
      ],
      "share": [
        0.000056526567347417995,
        0.00000498361583080137,
        0.0002298068812272982,
        0.0005732509551177945,
        1.6258699905305962e-8,
        0.00004179842533848562,
        0.0001362094897575505
      ],
      "total": 0.0010425921933192534,
      "winner": 3,
      "winnerBare": 0.9960132169653662,
      "effectiveChannels": 2.6842909665327364,
      "peak": {
        "omega": 0.9970875121256667,
        "bin": 0.015339807878856412,
        "singleBin": 0.10404723852441904
      },
      "reservoirLoss": 0.9806661167075492,
      "residual": 0.01829123299108275,
      "err": 5.8108048817118174e-8
    },
    {
      "kind": "random",
      "seed": 813,
      "E": 0.2,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.699164739344269,
        0.9300555800436996,
        1.6066707996884362,
        2.0051499547087586
      ],
      "w": [
        0.7322021828498692,
        1.036279549903702,
        1.3156748310429975,
        0.9960132169653662,
        0.59784064758569,
        0.801793942169752,
        1.2094614778878168
      ],
      "share": [
        0.00009639481447210005,
        0.000004621678634525457,
        0.0002351187345809147,
        0.0006735002812100074,
        2.2044150535695198e-8,
        0.00006169038616004165,
        0.000131039369030945
      ],
      "total": 0.0012023873082390702,
      "winner": 3,
      "winnerBare": 0.9960132169653662,
      "effectiveChannels": 2.681390062174929,
      "peak": {
        "omega": 0.9817477042468103,
        "bin": 0.015339807878856412,
        "singleBin": 0.0999828349388191
      },
      "reservoirLoss": 0.9805092024739471,
      "residual": 0.01828835212537234,
      "err": 5.8092441412860296e-8
    },
    {
      "kind": "random",
      "seed": 813,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.699164739344269,
        0.9300555800436996,
        1.6066707996884362,
        2.0051499547087586
      ],
      "w": [
        0.7322021828498692,
        1.036279549903702,
        1.3156748310429975,
        0.9960132169653662,
        0.59784064758569,
        0.801793942169752,
        1.2094614778878168
      ],
      "share": [
        0.0007880908689971704,
        0.000006021571623222268,
        0.00027599836888385636,
        0.0029198924456969267,
        1.84449099600101e-7,
        0.00019427419587869315,
        0.00011395208336457689
      ],
      "total": 0.004298413983544046,
      "winner": 3,
      "winnerBare": 0.9960132169653662,
      "effectiveChannels": 1.9923188625510326,
      "peak": {
        "omega": 0.966407896367954,
        "bin": 0.015339807878856412,
        "singleBin": 0.0943444608346798
      },
      "reservoirLoss": 0.9774749574340953,
      "residual": 0.018226570881830818,
      "err": 5.7700529909610054e-8
    },
    {
      "kind": "random",
      "seed": 813,
      "E": 4,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.699164739344269,
        0.9300555800436996,
        1.6066707996884362,
        2.0051499547087586
      ],
      "w": [
        0.7322021828498692,
        1.036279549903702,
        1.3156748310429975,
        0.9960132169653662,
        0.59784064758569,
        0.801793942169752,
        1.2094614778878168
      ],
      "share": [
        0.04692688248947401,
        0.02053513057159698,
        0.0006816992783668414,
        0.11941055899094727,
        0.06396431463026861,
        0.0030008327657047636,
        0.00011893194503430495
      ],
      "total": 0.2546383506713928,
      "winner": 3,
      "winnerBare": 0.9960132169653662,
      "effectiveChannels": 3.090061710383369,
      "peak": {
        "omega": 0.935728280610241,
        "bin": 0.015339807878856412,
        "singleBin": 0.11352292242381797
      },
      "reservoirLoss": 0.7349982316725715,
      "residual": 0.010363370074655195,
      "err": 4.758138061333739e-8
    },
    {
      "kind": "random",
      "seed": 814,
      "E": 0.04,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6997266903636046,
        1.0615760395303369,
        1.1494977945811116,
        2.0588236852781847
      ],
      "w": [
        1.4319917535060087,
        0.7713759603444488,
        0.7182637149351649,
        0.9079738268395886,
        1.1319915376720018,
        0.8621148603968323,
        0.6358734086505138
      ],
      "share": [
        0.00004452187899351812,
        0.000006019372873503184,
        0.0002459555825316765,
        0.000684376198304531,
        1.531837935333688e-8,
        0.000041900298589801513,
        0.00015665956677075155
      ],
      "total": 0.0011794482164431352,
      "winner": 3,
      "winnerBare": 0.9079738268395886,
      "effectiveChannels": 2.496670845444368,
      "peak": {
        "omega": 0.9050486648525282,
        "bin": 0.015339807878856412,
        "singleBin": 0.10531416148591632
      },
      "reservoirLoss": 0.9805625065735363,
      "residual": 0.018258008303878522,
      "err": 3.690614214235666e-8
    },
    {
      "kind": "random",
      "seed": 814,
      "E": 0.2,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6997266903636046,
        1.0615760395303369,
        1.1494977945811116,
        2.0588236852781847
      ],
      "w": [
        1.4319917535060087,
        0.7713759603444488,
        0.7182637149351649,
        0.9079738268395886,
        1.1319915376720018,
        0.8621148603968323,
        0.6358734086505138
      ],
      "share": [
        0.00004474072336872261,
        0.000008318142485006184,
        0.00028627646940558436,
        0.0012233894296496538,
        1.5108190986785436e-8,
        0.00006163697610405164,
        0.0005650259632833539
      ],
      "total": 0.0021894028124873595,
      "winner": 3,
      "winnerBare": 0.9079738268395886,
      "effectiveChannels": 2.5179034837073244,
      "peak": {
        "omega": 0.8743690490948154,
        "bin": 0.015339807878856412,
        "singleBin": 0.12818476369239457
      },
      "reservoirLoss": 0.9795776922864298,
      "residual": 0.018232868075080573,
      "err": 3.6826002247636325e-8
    },
    {
      "kind": "random",
      "seed": 814,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6997266903636046,
        1.0615760395303369,
        1.1494977945811116,
        2.0588236852781847
      ],
      "w": [
        1.4319917535060087,
        0.7713759603444488,
        0.7182637149351649,
        0.9079738268395886,
        1.1319915376720018,
        0.8621148603968323,
        0.6358734086505138
      ],
      "share": [
        0.000046653648848286856,
        0.00004710799201085136,
        0.0005355833668478009,
        0.058983801481411476,
        1.1041259116066495e-8,
        0.00015005919553424252,
        0.233667409658057
      ],
      "total": 0.2934306263839688,
      "winner": 6,
      "winnerBare": 0.6358734086505138,
      "effectiveChannels": 1.4824679520870745,
      "peak": {
        "omega": 0.5675728915176872,
        "bin": 0.015339807878856412,
        "singleBin": 0.08202601867108406
      },
      "reservoirLoss": 0.696783046541295,
      "residual": 0.009786294061292306,
      "err": 3.3013443978546775e-8
    },
    {
      "kind": "random",
      "seed": 814,
      "E": 4,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6997266903636046,
        1.0615760395303369,
        1.1494977945811116,
        2.0588236852781847
      ],
      "w": [
        1.4319917535060087,
        0.7713759603444488,
        0.7182637149351649,
        0.9079738268395886,
        1.1319915376720018,
        0.8621148603968323,
        0.6358734086505138
      ],
      "share": [
        0.000060395214390102154,
        0.006921844888055453,
        0.0066381923946311925,
        0.2055251697719788,
        2.3387375966557125e-7,
        0.000348853890600911,
        0.18248154230276298
      ],
      "total": 0.4019762323361791,
      "winner": 3,
      "winnerBare": 0.9079738268395886,
      "effectiveChannels": 2.1364559888361927,
      "peak": {
        "omega": 0.9050486648525282,
        "bin": 0.015339807878856412,
        "singleBin": 0.1446473660452
      },
      "reservoirLoss": 0.5919750174385267,
      "residual": 0.00604872331296393,
      "err": 2.6912330364226023e-8
    },
    {
      "kind": "regular",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "linear",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.1,
        1.4900000000000002,
        1.8800000000000001,
        2.27
      ],
      "w": [
        0.57,
        0.73,
        0.8899999999999999,
        1.0499999999999998,
        1.21,
        1.37,
        1.5299999999999998
      ],
      "share": [
        0.00004448280948484618,
        0.000005040949098310759,
        0.0002282263337745477,
        0.0005516676750366105,
        1.5359495466671794e-8,
        0.0000333382216529128,
        0.00013722866070099756
      ],
      "total": 0.0010000000092436922,
      "winner": 3,
      "winnerBare": 1.0499999999999998,
      "effectiveChannels": 2.6429034394823567,
      "peak": {
        "omega": 1.043106935762236,
        "bin": 0.015339807878856412,
        "singleBin": 0.10600366503274954
      },
      "reservoirLoss": 0.9806620661296443,
      "residual": 0.018337834265812435,
      "err": 9.959529945202661e-8
    },
    {
      "kind": "regular",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "quartic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.1,
        1.4900000000000002,
        1.8800000000000001,
        2.27
      ],
      "w": [
        0.57,
        0.73,
        0.8899999999999999,
        1.0499999999999998,
        1.21,
        1.37,
        1.5299999999999998
      ],
      "share": [
        0.000042215469240414864,
        0.000004689411417229846,
        0.00022424210320733963,
        0.0005703174669898924,
        1.6977608141899786e-8,
        0.000029795831487011146,
        0.00015343748287740847
      ],
      "total": 0.0010247147428274384,
      "winner": 3,
      "winnerBare": 1.0499999999999998,
      "effectiveChannels": 2.6134609057538256,
      "peak": {
        "omega": 1.0891263593988052,
        "bin": 0.015339807878856412,
        "singleBin": 0.10599800256960118
      },
      "reservoirLoss": 0.9806379647527956,
      "residual": 0.018337220901941845,
      "err": 9.960243507745048e-8
    },
    {
      "kind": "power",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "linear",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        0.95,
        1.3067647272327565,
        1.5747056381534532,
        1.797509528778632
      ],
      "w": [
        0.52,
        0.7303113353837586,
        0.8908257423893315,
        1.0256820126730937,
        1.1441913119321663,
        1.251115649074194,
        1.349277826023256
      ],
      "share": [
        0.00004448280947427054,
        0.000005040949098335834,
        0.0002282263337780307,
        0.0005516676746940678,
        1.535949543365548e-8,
        0.00003333822150174718,
        0.00013722865969065346
      ],
      "total": 0.0010000000077325392,
      "winner": 3,
      "winnerBare": 1.0256820126730937,
      "effectiveChannels": 2.642903436137344,
      "peak": {
        "omega": 1.0277671278833795,
        "bin": 0.015339807878856412,
        "singleBin": 0.10827381258866058
      },
      "reservoirLoss": 0.9806989619568076,
      "residual": 0.018301008116778303,
      "err": 2.99186815322372e-8
    },
    {
      "kind": "power",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "quartic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        0.95,
        1.3067647272327565,
        1.5747056381534532,
        1.797509528778632
      ],
      "w": [
        0.52,
        0.7303113353837586,
        0.8908257423893315,
        1.0256820126730937,
        1.1441913119321663,
        1.251115649074194,
        1.349277826023256
      ],
      "share": [
        0.00004058508490748876,
        0.000004260550215814298,
        0.00022055275367256815,
        0.0005527800029461896,
        1.6586241290442278e-8,
        0.00003560199041808891,
        0.00015262104306458722
      ],
      "total": 0.0010064180114660274,
      "winner": 3,
      "winnerBare": 1.0256820126730937,
      "effectiveChannels": 2.6624169388756123,
      "peak": {
        "omega": 1.0737865515199487,
        "bin": 0.015339807878856412,
        "singleBin": 0.09969911923790406
      },
      "reservoirLoss": 0.9806928724866961,
      "residual": 0.01830067957897669,
      "err": 2.9922861077835705e-8
    },
    {
      "kind": "random",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "linear",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.698040837305598,
        2.1170146610704252,
        1.0710168099030852,
        1.8978024935699067
      ],
      "w": [
        1.4326230415375902,
        0.5160867290222086,
        1.460497063258663,
        1.1720919972169215,
        0.5795388674130664,
        0.6811521057155915,
        1.3066376163624227
      ],
      "share": [
        0.00004448281039054775,
        0.000005040949090619677,
        0.00022822633788523305,
        0.0005516676770085912,
        1.5359495285279202e-8,
        0.00003333822108487807,
        0.0001372286594625281
      ],
      "total": 0.0010000000144176832,
      "winner": 3,
      "winnerBare": 1.1720919972169215,
      "effectiveChannels": 2.6429034406039817,
      "peak": {
        "omega": 1.165825398793087,
        "bin": 0.015339807878856412,
        "singleBin": 0.1064318338414161
      },
      "reservoirLoss": 0.9807603144346556,
      "residual": 0.018239368511082783,
      "err": 3.170398439333866e-7
    },
    {
      "kind": "random",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "quartic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.698040837305598,
        2.1170146610704252,
        1.0710168099030852,
        1.8978024935699067
      ],
      "w": [
        1.4326230415375902,
        0.5160867290222086,
        1.460497063258663,
        1.1720919972169215,
        0.5795388674130664,
        0.6811521057155915,
        1.3066376163624227
      ],
      "share": [
        0.00004516478981843378,
        0.000004899083215983767,
        0.00022570580252994255,
        0.0005542498355719066,
        1.4152152441269438e-8,
        0.000029991406994273442,
        0.00014378550759060486
      ],
      "total": 0.0010038105778735862,
      "winner": 3,
      "winnerBare": 1.1720919972169215,
      "effectiveChannels": 2.639353955554955,
      "peak": {
        "omega": 1.1811652066719436,
        "bin": 0.015339807878856412,
        "singleBin": 0.10460724088786935
      },
      "reservoirLoss": 0.9807566280903942,
      "residual": 0.018239244274617396,
      "err": 3.1705711478480225e-7
    },
    {
      "kind": "random",
      "seed": 812,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "linear",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6986027883249335,
        2.2485351205570625,
        2.0638438047957606,
        1.9514762241393329
      ],
      "w": [
        1.0824126121937296,
        1.3011831394629554,
        0.8630859471508302,
        1.0840526070911438,
        1.1136897574993783,
        0.7414730239426717,
        0.7330495471251197
      ],
      "share": [
        0.000044482809835753916,
        0.0000050409491682994295,
        0.0002282263336699323,
        0.0005516676755462614,
        1.535949541949199e-8,
        0.00003333822110459207,
        0.00013722865753524108
      ],
      "total": 0.0010000000063554997,
      "winner": 3,
      "winnerBare": 1.0840526070911438,
      "effectiveChannels": 2.642903426723081,
      "peak": {
        "omega": 1.0891263593988052,
        "bin": 0.015339807878856412,
        "singleBin": 0.10715202772692
      },
      "reservoirLoss": 0.9807267694934586,
      "residual": 0.018272645054103837,
      "err": 5.854460820575724e-7
    },
    {
      "kind": "random",
      "seed": 812,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "quartic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6986027883249335,
        2.2485351205570625,
        2.0638438047957606,
        1.9514762241393329
      ],
      "w": [
        1.0824126121937296,
        1.3011831394629554,
        0.8630859471508302,
        1.0840526070911438,
        1.1136897574993783,
        0.7414730239426717,
        0.7330495471251197
      ],
      "share": [
        0.000043724082774496326,
        0.000004926468569699237,
        0.00022457162987063597,
        0.0005478829155775599,
        1.504253506800964e-8,
        0.00003313876317092274,
        0.00013492462433606375
      ],
      "total": 0.0009891835268344461,
      "winner": 3,
      "winnerBare": 1.0840526070911438,
      "effectiveChannels": 2.631415716500173,
      "peak": {
        "omega": 1.0891263593988052,
        "bin": 0.015339807878856412,
        "singleBin": 0.10774577506583202
      },
      "reservoirLoss": 0.980737495869977,
      "residual": 0.01827273513903339,
      "err": 5.854641551561457e-7
    },
    {
      "kind": "random",
      "seed": 813,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "linear",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.699164739344269,
        0.9300555800436996,
        1.6066707996884362,
        2.0051499547087586
      ],
      "w": [
        0.7322021828498692,
        1.036279549903702,
        1.3156748310429975,
        0.9960132169653662,
        0.59784064758569,
        0.801793942169752,
        1.2094614778878168
      ],
      "share": [
        0.00004448280954195184,
        0.000005040949125607895,
        0.0002282263365541309,
        0.0005516676743065171,
        1.535949528701807e-8,
        0.00003333822112943789,
        0.00013722865898102668
      ],
      "total": 0.0010000000091339595,
      "winner": 3,
      "winnerBare": 0.9960132169653662,
      "effectiveChannels": 2.6429034391705253,
      "peak": {
        "omega": 0.9970875121256667,
        "bin": 0.015339807878856412,
        "singleBin": 0.10844372771569086
      },
      "reservoirLoss": 0.9807080480551166,
      "residual": 0.018291893827258203,
      "err": 5.810849135201579e-8
    },
    {
      "kind": "random",
      "seed": 813,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "quartic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.699164739344269,
        0.9300555800436996,
        1.6066707996884362,
        2.0051499547087586
      ],
      "w": [
        0.7322021828498692,
        1.036279549903702,
        1.3156748310429975,
        0.9960132169653662,
        0.59784064758569,
        0.801793942169752,
        1.2094614778878168
      ],
      "share": [
        0.00004311089777585903,
        0.000005776007507360684,
        0.00023065039419634172,
        0.0005531127201012878,
        1.4623590731038878e-8,
        0.000028156144818710053,
        0.00014247205313247212
      ],
      "total": 0.0010032928411227624,
      "winner": 3,
      "winnerBare": 0.9960132169653662,
      "effectiveChannels": 2.6342677656284157,
      "peak": {
        "omega": 1.012427320004523,
        "bin": 0.015339807878856412,
        "singleBin": 0.10589914816080014
      },
      "reservoirLoss": 0.9807049769893414,
      "residual": 0.018291672056319857,
      "err": 5.811321590609708e-8
    },
    {
      "kind": "random",
      "seed": 814,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "linear",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6997266903636046,
        1.0615760395303369,
        1.1494977945811116,
        2.0588236852781847
      ],
      "w": [
        1.4319917535060087,
        0.7713759603444488,
        0.7182637149351649,
        0.9079738268395886,
        1.1319915376720018,
        0.8621148603968323,
        0.6358734086505138
      ],
      "share": [
        0.00004448281038932722,
        0.00000504094910076958,
        0.00022822633323321857,
        0.0005516676732897842,
        1.5359495427933384e-8,
        0.00003333822116001103,
        0.00013722865741346387
      ],
      "total": 0.0010000000040820023,
      "winner": 3,
      "winnerBare": 0.9079738268395886,
      "effectiveChannels": 2.6429034333566435,
      "peak": {
        "omega": 0.9050486648525282,
        "bin": 0.015339807878856412,
        "singleBin": 0.10804721256231915
      },
      "reservoirLoss": 0.9807386128531805,
      "residual": 0.018261350216123868,
      "err": 3.692661365573002e-8
    },
    {
      "kind": "random",
      "seed": 814,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "quartic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.6997266903636046,
        1.0615760395303369,
        1.1494977945811116,
        2.0588236852781847
      ],
      "w": [
        1.4319917535060087,
        0.7713759603444488,
        0.7182637149351649,
        0.9079738268395886,
        1.1319915376720018,
        0.8621148603968323,
        0.6358734086505138
      ],
      "share": [
        0.000047445115287927565,
        0.000004337191276694745,
        0.00022511679672313688,
        0.0004473226658560658,
        2.071430412637895e-8,
        0.00002750421891215512,
        0.00012530942469479305
      ],
      "total": 0.0008770561270548996,
      "winner": 3,
      "winnerBare": 0.9079738268395886,
      "effectiveChannels": 2.8542346922142485,
      "peak": {
        "omega": 0.966407896367954,
        "bin": 0.015339807878856412,
        "singleBin": 0.08247011251718864
      },
      "reservoirLoss": 0.9808590324980294,
      "residual": 0.018263874443057576,
      "err": 3.693185812725375e-8
    },
    {
      "kind": "random",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 402,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.698040837305598,
        2.1170146610704252,
        1.0710168099030852,
        1.8978024935699067
      ],
      "w": [
        1.4326230415375902,
        0.5160867290222086,
        1.460497063258663,
        1.1720919972169215,
        0.5795388674130664,
        0.6811521057155915,
        1.3066376163624227
      ],
      "share": [
        0.00004837059340695153,
        0.0004626878663847479,
        0.000017733545084352916,
        0.00022332430718426658,
        0.3836891042071454,
        0.09734971414481378,
        0.00014355013243031391
      ],
      "total": 0.4819344847964498,
      "winner": 4,
      "winnerBare": 0.5795388674130664,
      "effectiveChannels": 1.4822519296184702,
      "peak": {
        "omega": 0.5829126993965436,
        "bin": 0.015339807878856412,
        "singleBin": 0.10636773608222648
      },
      "reservoirLoss": 0.5110231180231073,
      "residual": 0.007042297100069875,
      "err": 1.0008037309994222e-7
    },
    {
      "kind": "random",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 403,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.698040837305598,
        2.1170146610704252,
        1.0710168099030852,
        1.8978024935699067
      ],
      "w": [
        1.4326230415375902,
        0.5160867290222086,
        1.460497063258663,
        1.1720919972169215,
        0.5795388674130664,
        0.6811521057155915,
        1.3066376163624227
      ],
      "share": [
        0.00031375352814139504,
        0.00014338599962148538,
        0.00032928388547037534,
        0.00039773468967590103,
        0.1006521602952841,
        0.09522766467905287,
        0.000027544941825656234
      ],
      "total": 0.1970915280190718,
      "winner": 4,
      "winnerBare": 0.5795388674130664,
      "effectiveChannels": 2.023227972953329,
      "peak": {
        "omega": 0.5368932757599744,
        "bin": 0.015339807878856412,
        "singleBin": 0.124606113909865
      },
      "reservoirLoss": 0.7910461364065391,
      "residual": 0.011862012412424306,
      "err": 3.231619647436901e-7
    },
    {
      "kind": "random",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 404,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.698040837305598,
        2.1170146610704252,
        1.0710168099030852,
        1.8978024935699067
      ],
      "w": [
        1.4326230415375902,
        0.5160867290222086,
        1.460497063258663,
        1.1720919972169215,
        0.5795388674130664,
        0.6811521057155915,
        1.3066376163624227
      ],
      "share": [
        0.0000312437428219501,
        0.0001025141129608712,
        4.956298172394605e-7,
        0.0006593435669047064,
        0.0009666016101227992,
        0.00022603050086930857,
        0.0002610145558873719
      ],
      "total": 0.002247243719384247,
      "winner": 4,
      "winnerBare": 0.5795388674130664,
      "effectiveChannels": 3.367282714699435,
      "peak": {
        "omega": 0.5829126993965436,
        "bin": 0.015339807878856412,
        "singleBin": 0.0891783348451112
      },
      "reservoirLoss": 0.979500350739081,
      "residual": 0.018251874753847878,
      "err": 5.307876868032579e-7
    },
    {
      "kind": "random",
      "seed": 811,
      "E": 4,
      "g": 0.25,
      "prep": 401,
      "mode": "cubic",
      "h": 0.025,
      "frac": 0.001,
      "q": [
        1.698040837305598,
        2.1170146610704252,
        1.0710168099030852,
        1.8978024935699067
      ],
      "w": [
        1.4326230415375902,
        0.5160867290222086,
        1.460497063258663,
        1.1720919972169215,
        0.5795388674130664,
        0.6811521057155915,
        1.3066376163624227
      ],
      "share": [
        0.00003886130872801039,
        0.000022670111874728653,
        0.00017604532903911656,
        0.0006392392354896719,
        0.10497828693877452,
        0.01470739093822641,
        0.0001535098120515459
      ],
      "total": 0.120716003674184,
      "winner": 4,
      "winnerBare": 0.5795388674130664,
      "effectiveChannels": 1.296794247250124,
      "peak": {
        "omega": 0.5522330836388308,
        "bin": 0.015339807878856412,
        "singleBin": 0.10058388253574338
      },
      "reservoirLoss": 0.8656725758289269,
      "residual": 0.01361112902414639,
      "err": 2.9147274271945633e-7
    },
    {
      "kind": "random",
      "seed": 811,
      "E": 1,
      "g": 0.5,
      "prep": 401,
      "mode": "cubic",
      "h": 0.0125,
      "frac": 0.001,
      "q": [
        1.698040837305598,
        2.1170146610704252,
        1.0710168099030852,
        1.8978024935699067
      ],
      "w": [
        1.4326230415375902,
        0.5160867290222086,
        1.460497063258663,
        1.1720919972169215,
        0.5795388674130664,
        0.6811521057155915,
        1.3066376163624227
      ],
      "share": [
        0.00003886130786747897,
        0.00002267010886211216,
        0.0001760453267532576,
        0.0006392396386628599,
        0.10497824086392377,
        0.014707349054050153,
        0.0001535098071437512
      ],
      "total": 0.12071591610726337,
      "winner": 4,
      "winnerBare": 0.5795388674130664,
      "effectiveChannels": 1.2967936243522205,
      "peak": {
        "omega": 0.5522330836388308,
        "bin": 0.015339807878856412,
        "singleBin": 0.10058389252621999
      },
      "reservoirLoss": 0.8656729311252638,
      "residual": 0.013611146409335466,
      "err": 6.358137349948834e-9
    }
  ]
}
~~~
