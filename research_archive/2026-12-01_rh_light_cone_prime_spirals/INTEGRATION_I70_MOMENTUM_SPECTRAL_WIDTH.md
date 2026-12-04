# P-I70 — physical momentum spectrum width (4 December 2026)
Integration obligation ledger supplement, pending independent audit; not promoted into MANUSCRIPT. Manager handoff: audit I69 and this distinct momentum observable. Prior I69 certificate and OBLIGATIONS f1b44be5ee2c7b0fa229a4c16d5741637a84dc4b, MANUSCRIPT e8819c0b5c37dc440462b3e09d3590d4487f8f16, BOARD 35125ca1f8d38a18e0a9d7baf5b647ca22815a59 (M70 leaves I69 pending), CERTIFICATION 70b7107490f1094f0acfd00bfa9d8d34527a69fb, AUDIT e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f, AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd consulted. Historical and auxiliary records not exhaustively recovered. No new manager-accepted integration to promote; canonical documents left unchanged.

Native Hamiltonian as I67–69, unit inertia and J2: H=sum p_j²/2+sum V(u_j,u_(j+1)), u_j=theta_(j+1)-theta_j, V=3-2cos u-2cos v+cos(u+v)+delta(2-cos u-cos v)/2. delta=0 native, phi positive detuning control. Sextic control V=(u-v)^2/2+(u^6+v^6)/4. Physical frequency units sqrt(J2/I). For finite periodic canonical rotor equilibrium or free open chain with endpoint terms, Liouville generator skew adjoint by canonical invariance. For complex momentum Fourier component P=e* p with e_j=exp(ikj)/sqrt(N), normalized even spectral measure mu of stationary autocorrelation has moments M2=E|L P|²/E|P|²=E e* H_V e by canonical integration by parts; M4=E|L²P|²/E|P|²=E||H_V e||², since L²P=-e*H_V p and conditional momentum covariance=t I. H_V denotes physical angle Hessian, not total Hamiltonian. M4-M2²=E||H_V e-M2 e||²>=0. At k=0 total momentum conserved, both moments vanish. At k nonzero, finite temperature gives strict inequality for this native chain: full support, Hessian action nonconstant (compare local uniform or nearly uniform angle differences with variable curvature; for a periodic chain choose a local perturbation with compensating distant twist, N sufficiently large). Therefore a single undamped monochromatic momentum mode cannot account for the canonical spectral measure. Does not prove decay or linewidth in narrow sense: variance of omega² is not FWHM, tiny high-frequency weight can dominate M4. This is a discriminating observable distinct from I69 sin-strain second moment. Can be tested with equilibrium velocity autocorrelation using derivatives at zero lag or integrating the measured spectrum; independently calibrate temperature, inertia, J2, lattice spacing. No imposed primes, golden phase or fitted constants. Energy and momentum conserved in actual autonomous model; no dynamics simulated this run.

Bulk thermodynamic formulas use translation invariance and positive transfer kernel K, stationary p_i=g_i² and transition P_ij=K_ij g_j/(lambda g_i), g normalized. In compact rotor use periodic thermodynamic limit or open free bonds; finite ring winding constraint not ignored in finite-system claim. Let a=e^{ik}-1, b²=|a|², C=V Hessian in bond variables, H_V=B* C B. G_j=C_jj+C_(j,j-1)e^{-ik}+C_(j,j+1)e^{ik}. Then H_V e at j equals a e_j(e^{-ik}G_(j-1)-G_j), M2=b² E G_j, M4=b² E|e^{-ik}G_(j-1)-G_j|². Native C_jj=(4+delta)cos u_j-cos(u_(j-1)+u_j)-cos(u_j+u_(j+1)); offdiagonal=-cos adjacent sum. With A(u)=(4+delta)(cos u-1), c(u,v)=cos(u+v)-1, G0=b²+delta, central shared cosine cancels exactly in difference: D=(e^{-ik}-1)G0+e^{-ik}A(v)-A(w)-e^{-ik}(1+e^{-ik})c(u,v)+(1+e^{ik})c(w,z), for four consecutive bonds u,v,w,z. Given v,w outer bonds independent by Markov reversibility. Conditional mean D replaces outer c by conditional means m(v),m(w); conditional variance adds 2(1+cos k)[Var(c|v)+Var(c|w)]. Sextic G_j=b²+15u_j^4. M2 uses respective mean G. Homogeneous harmonic approximation has M4=M2² identically. Shuffling identical one-site marginals gives a nonstationary geometric Hessian comparator, NOT an equilibrium dynamical spectral measure: its values only compare algebraic Hessian moments. Uniform detuned and sextic equilibrium comparisons are genuine distinct Hamiltonians. Numerical quadrature uses cut=7 t^(1/3), 7 sqrt(t), 7 t^1/4 respectively (compact clipped to pi); cutoff not swept, so small-t asymptotic exponents not claimed. No trajectory, no measured linewidth, no CI or lab validation. Independent dense periodic Hessian action compared to local expression in random configurations; arbitrary bond arrays used for this algebra check only (not constrained canonical periodic configurations). The experiment compares normalized squared-frequency spectral moments, not eigenfrequency counts, not RH prime-energy threshold. No fundamental law or arithmetic spectrum established.

Initial execution failed in sextic quadrature from zero-weight rows (0/0), corrected by row normalization and using marginal rows only at zero-weight grid points. Final execution repeated all assertions. Source and full receipt retained. Next step: manager audit; if useful, test time-domain momentum structure factor with independent equilibrated realizations, physical duration scaling and size convergence; do not infer wave propagation or spectral peaks from moments alone. P1/G1 OPEN. No notification.

```javascript
function certificate(){
 const phi=(1+Math.sqrt(5))/2,dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
 function calc(kind,t,n){
  const sext=kind==="sextic",delta=kind==="golden"?phi:0;
  const V=sext?((u,v)=>(u-v)**2/2+(u**6+v**6)/4):((u,v)=>3-2*Math.cos(u)-2*Math.cos(v)+Math.cos(u+v)+delta*(2-Math.cos(u)-Math.cos(v))/2);
  const a=Math.min(sext?Infinity:Math.PI,7*t**(sext?.25:delta?.5:1/3)),x=Array.from({length:n},(_,i)=>(2*i+1-n)*a/n),K=x.map(u=>Float64Array.from(x,v=>Math.exp(-V(u,v)/t)));
  let g=x.map(u=>Math.exp(-.5*(u/(a/7))**2)),norm=Math.sqrt(dot(g,g));g=g.map(v=>v/norm);let lam=0,it=0;
  for(;it<5000;it++){let q=K.map(row=>dot(row,g));q=q.map((z,i)=>(z+q[n-1-i])/2);lam=Math.sqrt(dot(q,q));q=q.map(v=>v/lam);let err=Math.sqrt(q.reduce((s,v,i)=>s+(v-g[i])**2,0));g=q;if(err<1e-12)break}
  if(it===5000)throw Error("Perron");
  const res=Math.sqrt(K.reduce((s,row,i)=>s+(dot(row,g)/lam-g[i])**2,0)),p=g.map(z=>z*z),A=x.map(u=>sext?15*u**4:(4+delta)*(-2*Math.sin(u/2)**2)),c=(u,v)=>-2*Math.sin((u+v)/2)**2,output=[];
  for(const shuffled of [false,true]){
   // Conditional rows for zero-weight grid points may be arbitrary. Avoid underflow 0/0.
   const P=K.map((row,i)=>{if(shuffled||p[i]===0)return p;let q=row.map((z,j)=>z*g[j]),s=q.reduce((a,b)=>a+b,0);if(!(s>0))throw Error("weighted row underflow");return q.map(z=>z/s)});
   let m=x.map((u,i)=>P[i].reduce((s,z,j)=>s+z*c(u,x[j]),0)),v=x.map((u,i)=>P[i].reduce((s,z,j)=>s+z*(c(u,x[j])-m[i])**2,0)),eA=dot(p,A),ec=dot(p,m);
   for(let k of [t**(1/3),.5,Math.PI]){
    const ck=Math.cos(k),sk=Math.sin(k),c2=Math.cos(2*k),s2=Math.sin(2*k),b2=2*(1-ck),G0=b2+delta,m2=b2*(G0+eA-(sext?0:2*(1+ck)*ec));
    let m4=0,m4mean=0;
    for(let i=0;i<n;i++)for(let j=0;j<n;j++){
     const w=p[i]*P[i][j];if(w===0)continue;
     let re=(ck-1)*G0+ck*A[i]-A[j],im=-sk*(G0+A[i]),variance=0;
     if(!sext){re-=(ck+c2)*m[i];im+=(sk+s2)*m[i];re+=(1+ck)*m[j];im+=sk*m[j];variance=2*(1+ck)*(v[i]+v[j])}
     m4+=w*(re*re+im*im+variance)*b2;m4mean+=w*(re*re+im*im)*b2;
    }
    const ratio=m4/(m2*m2);if(!(m2>0&&ratio>=1-1e-7&&res<1e-9))throw Error("spectral check "+JSON.stringify({kind,t,n,k,ratio,res,m2}));
    output.push({shuffled,k,m2,m4,ratio,outerVarianceFraction:(m4-m4mean)/m4});
   }
  }
  return {res,output};
 }
 let rows=[],maxRef=0,maxRes=0;
 for(const kind of ["critical","golden","sextic"])for(const t of [1e-2,1e-3,1e-4,1e-5]){
  const a=calc(kind,t,241),b=calc(kind,t,361);maxRes=Math.max(maxRes,a.res,b.res);let err=0;
  for(let i=0;i<a.output.length;i++)for(const key of ["m2","m4","ratio"])err=Math.max(err,Math.abs(a.output[i][key]/b.output[i][key]-1));
  maxRef=Math.max(maxRef,err);rows.push({kind,t,refinement:err,output:b.output});
 }
 if(maxRef>.005)throw Error("refinement "+maxRef);
 let seed=701204,rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296),maxAction=0,maxHarm=0;
 for(let N of [8,17,32])for(let trial=0;trial<20;trial++)for(const kind of ["critical","golden","sextic"]){
  const sext=kind==="sextic",d=kind==="golden"?phi:0,u=Array.from({length:N},()=>.4*(rand()-.5)),k=2*Math.PI*(1+trial%(N-1))/N,ck=Math.cos(k),sk=Math.sin(k),b2=2*(1-ck),G0=b2+d,idx=j=>(j+N)%N;
  const C=(j,l)=>{if(l===j)return sext?2+15*u[j]**4:(4+d)*Math.cos(u[j])-Math.cos(u[idx(j-1)]+u[j])-Math.cos(u[j]+u[idx(j+1)]);if(l===idx(j-1))return sext?-1:-Math.cos(u[idx(j-1)]+u[j]);if(l===idx(j+1))return sext?-1:-Math.cos(u[j]+u[idx(j+1)]);return 0};
  for(let j=0;j<N;j++){
   let re=0,im=0;for(let l=0;l<N;l++){let h=C(idx(j-1),idx(l-1))-C(idx(j-1),l)-C(j,idx(l-1))+C(j,l);re+=h*Math.cos(k*(l-j));im+=h*Math.sin(k*(l-j))}
   const A=z=>sext?15*z**4:(4+d)*(-2*Math.sin(z/2)**2),c=(v,w)=>-2*Math.sin((v+w)/2)**2;
   let R=(ck-1)*G0+ck*A(u[idx(j-1)])-A(u[j]),I=-sk*(G0+A(u[idx(j-1)]));
   if(!sext){let m0=c(u[idx(j-2)],u[idx(j-1)]),m2=c(u[j],u[idx(j+1)]);R-=(ck+Math.cos(2*k))*m0;I+=(sk+Math.sin(2*k))*m0;R+=(1+ck)*m2;I+=sk*m2}
   let pr=(ck-1)*R-sk*I,pi=sk*R+(ck-1)*I;maxAction=Math.max(maxAction,Math.abs(pr-re),Math.abs(pi-im));
  }
  let h=b2*G0;if(h>0)maxHarm=Math.max(maxHarm,Math.abs(b2*((ck-1)**2+sk**2)*G0**2/(h*h)-1));
 }
 if(maxAction>1e-10||maxHarm>1e-10)throw Error("independent action "+[maxAction,maxHarm]);
 return {rows,maxRef,maxRes,maxAction,maxHarm,quadratures:24,actionCases:180};
}
console.log(JSON.stringify(certificate(),null,2));
```

```json
{
  "rows": [
    {
      "kind": "critical",
      "t": 0.01,
      "refinement": 2.731148640577885e-14,
      "output": [
        {
          "shuffled": false,
          "k": 0.2154434690031884,
          "m2": 0.0062215281175716395,
          "m4": 0.00021795667573782968,
          "ratio": 5.6308769771247205,
          "outerVarianceFraction": 0.6869542539778768
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.08003690176357134,
          "m4": 0.007491251558124322,
          "ratio": 1.1694289573628531,
          "outerVarianceFraction": 0.10051921530873426
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 15.855170902179443,
          "m4": 251.41275569079613,
          "ratio": 1.0001046649653198,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.2154434690031884,
          "m2": 0.0037582473302373524,
          "m4": 0.00023320301361642504,
          "ratio": 16.510622323834294,
          "outerVarianceFraction": 0.7116117654624652
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.0676483825841811,
          "m4": 0.005731807988536443,
          "ratio": 1.252497300561814,
          "outerVarianceFraction": 0.14560997351176938
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 15.855170902179443,
          "m4": 251.40390967056805,
          "ratio": 1.0000694760343836,
          "outerVarianceFraction": 0
        }
      ]
    },
    {
      "kind": "critical",
      "t": 0.001,
      "refinement": 6.505906924303417e-14,
      "output": [
        {
          "shuffled": false,
          "k": 0.10000000000000002,
          "m2": 0.0003047986395036857,
          "m4": 0.0000012983124438114995,
          "ratio": 13.975043594995055,
          "outerVarianceFraction": 0.6969057487616552
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.06456276977581878,
          "m4": 0.004216271049744957,
          "ratio": 1.0114961062174408,
          "outerVarianceFraction": 0.0049489743741522214
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 15.969970947607967,
          "m4": 255.04127924568198,
          "ratio": 1.0000051253857538,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.10000000000000002,
          "m2": 0.00017432838309705762,
          "m4": 0.0000020957578737879447,
          "ratio": 68.96121464801149,
          "outerVarianceFraction": 0.7574577922396288
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.06155390980459874,
          "m4": 0.003839241063675193,
          "ratio": 1.0132907879835042,
          "outerVarianceFraction": 0.009535525302411835
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 15.969970947607967,
          "m4": 255.04072886836036,
          "ratio": 1.00000296738159,
          "outerVarianceFraction": 0
        }
      ]
    },
    {
      "kind": "critical",
      "t": 0.0001,
      "refinement": 7.229106202544244e-12,
      "output": [
        {
          "shuffled": false,
          "k": 0.046415888336127795,
          "m2": 0.000014464305499016921,
          "m4": 6.973379023234771e-9,
          "ratio": 33.330981240691756,
          "outerVarianceFraction": 0.6854362552279704
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.06096941065513416,
          "m4": 0.003719355036385639,
          "ratio": 1.0005611648581945,
          "outerVarianceFraction": 0.00013720300131401107
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 15.993651836661817,
          "m4": 255.79696236353158,
          "ratio": 1.0000002474274547,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.046415888336127795,
          "m2": 0.00000805344695068012,
          "m4": 2.0058911326642823e-8,
          "ratio": 309.27424401299345,
          "outerVarianceFraction": 0.7679958885810863
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.06028496794915764,
          "m4": 0.0036365383291542368,
          "ratio": 1.0006221232720884,
          "outerVarianceFraction": 0.00045227125820426344
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 15.993651836661817,
          "m4": 255.79693307616023,
          "ratio": 1.0000001329328247,
          "outerVarianceFraction": 0
        }
      ]
    },
    {
      "kind": "critical",
      "t": 0.00001,
      "refinement": 1.0920253590285256e-10,
      "output": [
        {
          "shuffled": false,
          "k": 0.021544346900318843,
          "m2": 6.779071150610786e-7,
          "m4": 3.49083019531103e-11,
          "ratio": 75.9605918075842,
          "outerVarianceFraction": 0.6764177487486281
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.060168101303000966,
          "m4": 0.0036202926898693207,
          "ratio": 1.0000254890477243,
          "outerVarianceFraction": 0.0000032303002689968777
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 15.998644761071919,
          "m4": 255.9566371946631,
          "ratio": 1.0000000117351486,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.021544346900318843,
          "m2": 3.726324543116289e-7,
          "m4": 1.9684193700687358e-10,
          "ratio": 1417.6083939993828,
          "outerVarianceFraction": 0.7701346314003727
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.06001690763085154,
          "m4": 0.0036021324352821012,
          "ratio": 1.0000286598764636,
          "outerVarianceFraction": 0.000020843347322392384
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 15.998644761071919,
          "m4": 255.9566357451519,
          "ratio": 1.0000000060720362,
          "outerVarianceFraction": 0
        }
      ]
    },
    {
      "kind": "golden",
      "t": 0.01,
      "refinement": 4.04121180963557e-14,
      "output": [
        {
          "shuffled": false,
          "k": 0.2154434690031884,
          "m2": 0.07730583954032175,
          "m4": 0.005986423301682478,
          "ratio": 1.0017118715785451,
          "outerVarianceFraction": 0.0012945897874049941
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.457769252405162,
          "m4": 0.2096080148454162,
          "ratio": 1.0002640214174543,
          "outerVarianceFraction": 0.00018595043235536323
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 22.43495885062577,
          "m4": 503.32888094265707,
          "ratio": 1.000002984763892,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.2154434690031884,
          "m2": 0.07712489233169448,
          "m4": 0.005960958227276954,
          "ratio": 1.002136630471386,
          "outerVarianceFraction": 0.0010022334433284704
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.4568592189343282,
          "m4": 0.2087885064340601,
          "ratio": 1.0003265637974752,
          "outerVarianceFraction": 0.00014390764274965952
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 22.43495885062577,
          "m4": 503.3287584789112,
          "ratio": 1.0000027414555581,
          "outerVarianceFraction": 0
        }
      ]
    },
    {
      "kind": "golden",
      "t": 0.001,
      "refinement": 4.707345624410664e-14,
      "output": [
        {
          "shuffled": false,
          "k": 0.10000000000000002,
          "m2": 0.016274588809783424,
          "m4": 0.0002648843945731142,
          "ratio": 1.0000836421435866,
          "outerVarianceFraction": 0.00006458893156142281
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.4562639075196414,
          "m4": 0.20817730982006846,
          "ratio": 1.0000026732810832,
          "outerVarianceFraction": 0.0000018952719683208305
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 22.468410135582335,
          "m4": 504.82946915889994,
          "ratio": 1.0000000299866831,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.10000000000000002,
          "m2": 0.0162706059681637,
          "m4": 0.0002647601948678549,
          "ratio": 1.000104166599339,
          "outerVarianceFraction": 0.00004964537075309625
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.4561720566024182,
          "m4": 0.20809363118190788,
          "ratio": 1.0000032963973253,
          "outerVarianceFraction": 0.000001456676521521527
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 22.468410135582335,
          "m4": 504.8294679000999,
          "ratio": 1.0000000274931677,
          "outerVarianceFraction": 0
        }
      ]
    },
    {
      "kind": "golden",
      "t": 0.0001,
      "refinement": 3.042011087472929e-14,
      "output": [
        {
          "shuffled": false,
          "k": 0.046415888336127795,
          "m2": 0.0034901337122795343,
          "m4": 0.000012181081077883506,
          "ratio": 1.0000039198885753,
          "outerVarianceFraction": 0.000003037622986061593
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.45611214448475057,
          "m4": 0.2080382939149457,
          "ratio": 1.0000000267665523,
          "outerVarianceFraction": 1.8988792172362237e-8
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 22.47176329078758,
          "m4": 504.98014554867365,
          "ratio": 1.0000000002999827,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.046415888336127795,
          "m2": 0.0034900475992971003,
          "m4": 0.000012180491704124857,
          "ratio": 1.0000048814988012,
          "outerVarianceFraction": 0.0000023330435552463206
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.456102950801522,
          "m4": 0.20802990859384668,
          "ratio": 1.0000000329952137,
          "outerVarianceFraction": 1.4584208771817118e-8
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 22.47176329078758,
          "m4": 504.98014553604327,
          "ratio": 1.0000000002749712,
          "outerVarianceFraction": 0
        }
      ]
    },
    {
      "kind": "golden",
      "t": 0.00001,
      "refinement": 7.016609515630989e-14,
      "output": [
        {
          "shuffled": false,
          "k": 0.021544346900318843,
          "m2": 0.000751214916334456,
          "m4": 5.643239533958855e-7,
          "ratio": 1.0000001822933795,
          "outerVarianceFraction": 1.4135880737821753e-7
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.45609695574493236,
          "m4": 0.20802443309547694,
          "ratio": 1.0000000002676712,
          "outerVarianceFraction": 1.8992137098566325e-10
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 22.472098687754475,
          "m4": 504.99521943367614,
          "ratio": 1.0000000000029698,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.021544346900318843,
          "m2": 0.000751213059867101,
          "m4": 5.643211894274023e-7,
          "ratio": 1.0000002270206065,
          "outerVarianceFraction": 1.085620477298782e-7
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.4560960362905763,
          "m4": 0.20802359438860682,
          "ratio": 1.0000000003299245,
          "outerVarianceFraction": 1.4584914698654733e-10
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 22.472098687754475,
          "m4": 504.99521943354625,
          "ratio": 1.0000000000027127,
          "outerVarianceFraction": 0
        }
      ]
    },
    {
      "kind": "sextic",
      "t": 0.01,
      "refinement": 1.4654943925052066e-14,
      "output": [
        {
          "shuffled": false,
          "k": 0.2154434690031884,
          "m2": 0.0038261254825257946,
          "m4": 0.00033785311729258005,
          "ratio": 23.07860276939749,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.06888409811490499,
          "m4": 0.006678883943002169,
          "ratio": 1.4075568466343378,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 16.146057320585346,
          "m4": 260.79545342609833,
          "ratio": 1.000384688475912,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.2154434690031884,
          "m2": 0.0038261254825257946,
          "m4": 0.0007509711658852569,
          "ratio": 51.29852098930977,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.06888409811490499,
          "m4": 0.008644086404834612,
          "ratio": 1.821717985498435,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 16.146057320585346,
          "m4": 260.758868176384,
          "ratio": 1.0002443511994852,
          "outerVarianceFraction": 0
        }
      ]
    },
    {
      "kind": "sextic",
      "t": 0.001,
      "refinement": 3.064215547965432e-14,
      "output": [
        {
          "shuffled": false,
          "k": 0.10000000000000002,
          "m2": 0.0001364057446646921,
          "m4": 3.1031708124829515e-7,
          "ratio": 16.67786139173034,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.060840280288545705,
          "m4": 0.0037125931619551634,
          "ratio": 1.0029861779814684,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 16.014641111414953,
          "m4": 256.46993075847683,
          "ratio": 1.0000046821733597,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.10000000000000002,
          "m2": 0.0001364057446646921,
          "m4": 0.0000016608596933476705,
          "ratio": 89.26220769201173,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.060840280288545705,
          "m4": 0.0037417813141523517,
          "ratio": 1.0108715863571016,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 16.014641111414953,
          "m4": 256.46938737637254,
          "ratio": 1.0000025634663172,
          "outerVarianceFraction": 0
        }
      ]
    },
    {
      "kind": "sextic",
      "t": 0.0001,
      "refinement": 1.0658141036401503e-14,
      "output": [
        {
          "shuffled": false,
          "k": 0.046415888336127795,
          "m2": 0.00000542855193030051,
          "m4": 2.458854418666538e-10,
          "ratio": 8.343818007204547,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.06003375436131858,
          "m4": 0.003604122326886654,
          "ratio": 1.0000196068697482,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 16.001464460446243,
          "m4": 256.04687767890186,
          "ratio": 1.0000000499907613,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.046415888336127795,
          "m2": 0.00000542855193030051,
          "m4": 3.582349443587226e-9,
          "ratio": 121.56259259835397,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.06003375436131858,
          "m4": 0.003604455492635983,
          "ratio": 1.000112048871281,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 16.001464460446243,
          "m4": 256.04687147651003,
          "ratio": 1.0000000257671027,
          "outerVarianceFraction": 0
        }
      ]
    },
    {
      "kind": "sextic",
      "t": 0.00001,
      "refinement": 9.503674324173872e-7,
      "output": [
        {
          "shuffled": false,
          "k": 0.021544346900318843,
          "m2": 2.3242010819188275e-7,
          "m4": 2.04997947548185e-13,
          "ratio": 3.7949155419636607,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": false,
          "k": 0.5,
          "m2": 0.05995308060144124,
          "m4": 0.003594372437222045,
          "ratio": 1.0000001568060162,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": false,
          "k": 3.141592653589793,
          "m2": 16.0001464495301,
          "m4": 256.00468653712284,
          "ratio": 1.0000000005105851,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.021544346900318843,
          "m2": 2.3242010819188275e-7,
          "m4": 7.712265078958229e-12,
          "ratio": 142.76920799415734,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 0.5,
          "m2": 0.05995308060144124,
          "m4": 0.0035943759133364745,
          "ratio": 1.0000011239052904,
          "outerVarianceFraction": 0
        },
        {
          "shuffled": true,
          "k": 3.141592653589793,
          "m2": 16.0001464495301,
          "m4": 256.0046864724072,
          "ratio": 1.0000000002577942,
          "outerVarianceFraction": 0
        }
      ]
    }
  ],
  "maxRef": 9.503674324173872e-7,
  "maxRes": 9.843316594726289e-13,
  "maxAction": 9.237055564881302e-14,
  "maxHarm": 1.1102230246251565e-15,
  "quadratures": 24,
  "actionCases": 180
}
```
