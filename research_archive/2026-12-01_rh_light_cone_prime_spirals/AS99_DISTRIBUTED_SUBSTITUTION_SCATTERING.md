# AS99 — distributed scattering from local substitution geometry — 2026-12-05
Manager handoff, arithmetic spectrum lane. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite mechanical-word diffraction identity and lossless transfer model; no physical law of RH inferred.

Hypothesis: local geometric growth may generate logarithmically spaced scattering features without entering phi, primes or zeta frequencies into the wave model. Prior AS98 (95c48f136a0ddfe1e97130a531dec71ee5bfd6ea) eliminated universal mean-force impedance feedback for a particular monochromatic transformer. Shared BOARD.md leading entries, AGENTS.md, leading research state/log/protocol, continuity and unrelated earlier CI summary b9c9e06 read. Auxiliary ledgers, full board and all historical archives not checked. Independent RH project per user direction; no Cathedral queue, registry, protected file or schedule changes. Known physical context: Fibonacci dielectric localization demonstrated in Gellermann et al., PRL 72, 633 (1994), https://doi.org/10.1103/PhysRevLett.72.633 ; scaling depends on structure and materials, not evidence for RH.

Model: normal-incidence electromagnetic wave in a finite stack of two lossless nondispersive nonmagnetic materials with equal optical thickness ell (physical thickness ell/n), external index one. With theta=omega*ell/c, layer transfer on real normalized (E,E'/k0) is [[cos(theta),sin(theta)/n],[-n*sin(theta),cos(theta)]]. Index n_j=exp(epsilon*(w_j-P/N)); w binary, P count of ones. Matrix ordering chosen as written; reversing incidence leaves power transmission/reflection unchanged for reciprocal lossless equal leads. Each layer determinant one. Product M=(a,b;e,d), D=a^2+b^2+e^2+d^2+2, T=4/D, R=((a-d)^2+(b+e)^2)/D, exactly R+T=1. These are dimensionless energy flux ratios. Weak-contrast expansion at fixed N gives R=epsilon^2 sin(theta)^2 |sum_j (w_j-P/N) exp(2ij theta)|^2 + O(epsilon^3); no uniform-in-N error assertion. Verified by explicit finite contrast transfer calculation. Physical frequency = c theta/ell; no absolute frequency selected.

Growth rule A->A^m B, B->A, m=1,2,3, initialized A, capped at N<=6000. No numerical golden ratio input. Word lengths satisfy L_(j+1)=m L_j+L_(j-1), hence asymptotic length ratio lambda=(m+sqrt(m^2+4))/2. Test frequencies determined BEFORE evaluating waves: h=earlier word lengths, l=distance of hP mod N to nearest multiple of N, theta=pi*l/N, l/N<0.2. These are predicted candidate diffraction locations, not a blind spectral search, not measured maxima and not RH zero frequencies. The rule is imposed, not derived from autonomous local material dynamics; the resulting golden/silver/other ratios therefore cannot establish universal selection.

Exact comparison: mechanical word v_j=floor((j+1)P/N)-floor(jP/N), gcd(P,N)=1. For l=hP mod N (or negative), the substitution r=jP mod N permutes residues and v_j is 1 on the P highest residues. The geometric sum gives S_l=|sum v_j exp(2pi i lj/N)|^2/N=sin^2(pi*l/N)/(N sin^2(pi*h/N)), l nonzero. Numerically the substitution word matches this mechanical-word diffraction at every tested frequency, not a proof of equality at untested frequencies or for arbitrary words. In the interior hierarchy where h/N and l/N small and h*l/N roughly constant, this implies S~q^4 (q=l/N) and weak reflected power ~q^6 at fixed N; finite endpoints and finite contrast need not follow exact powers. Falsifiable prediction: build stacks with the same index histogram and optical thickness but different local growth rules; the weak-reflection hierarchy locations should follow their respective length ratios and the low-frequency feature strengths should fall steeply. A cyclic mechanical placement with the same composition is a positive control; shuffled exact-count words and three power-law placement profiles are nulls. Prime-mask scattering is an external comparator only, with its own matched-count random controls, not a component of the substitution-generated stack. Same N per matched comparison; prime composition differs, and no comparison is made to zeta-zero spectra. All parameters/length cap and choice of growth rule are investigator-selected.

Results: log scale ratios follow the prescribed combinatorial growth family rather than one universal value. At most of the candidate locations the substitution signal is below the mean of the matched random controls; a geometric hierarchy of *locations* does not imply a strong observable hierarchy of resonances. No prime or zeta dynamics independently generated. No claim of novelty: quasiperiodic diffraction and transfer matrix scattering are established. Next: investigate independently generated local growth rules (e.g. competitive energetic relaxation with multiple stable spacing ratios) rather than choosing a substitution; require blind peak detection and compare energy-normalized structure factors and random controls.

Executed in JS sandbox. All programmed flux, determinant, mechanical identity, substitution comparison and weak-contrast error assertions passed. No independent CI/laboratory validation. No continuum material dispersion, absorption, 3D geometry, autonomous growth, full-band peak search, or formal statistical significance. Sixteen shuffles per family only. Finite precision on tiny reflected powers, and weak expansion not uniform in N. Results below are complete sampled measurements. Reproduce with Node by copying the code block and running it.

```js
function experiment(){
 const rng=(()=>{let s=995126;return()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return(s+.5)/4294967296}})();
 const sum=a=>a.reduce((s,v)=>s+v,0);
 function word(m){let a="A",b="B",lens=[1];while(a.length*m+b.length<=6000){[a,b]=[a.repeat(m)+b,a];lens.push(a.length)}return {a,lens}}
 function spec(w,l,eps){
  let N=w.length,p=sum(w)/N,th=Math.PI*l/N,c=Math.cos(th),s=Math.sin(th),a=1,b=0,d=1,e=0,X=0,Y=0;
  for(let j=0;j<N;j++){let z=w[j]-p,n=Math.exp(eps*z),x=s/n,y=-n*s;[a,b,e,d]=[a*c+b*y,a*x+b*c,e*c+d*y,e*x+d*c];X+=z*Math.cos(2*j*th);Y+=z*Math.sin(2*j*th)}
  let den=a*a+b*b+e*e+d*d+2,R=((a-d)**2+(b+e)**2)/den,T=4/den,S=(X*X+Y*Y)/N,born=eps*eps*s*s*N*S;
  return {R,T,S,born,flux:Math.abs(R+T-1),det:Math.abs(a*d-b*e-1)}
 }
 function shuffle(w){let v=w.slice();for(let j=v.length-1;j>0;j--){let k=Math.floor(rng()*(j+1));[v[j],v[k]]=[v[k],v[j]]}return v}
 function primeMask(N){let w=Array(N).fill(1);w[0]=w[1]=0;for(let i=2;i*i<N;i++)if(w[i])for(let j=i*i;j<N;j+=i)w[j]=0;return w}
 let rows=[];
 for(let m of [1,2,3]){
  let {a,lens}=word(m),w=Array.from(a,c=>+(c==="B")),N=w.length,P=sum(w);
  let ls=lens.slice(2,-2).map(h=>{let z=h*P%N;return {h,l:Math.min(z,N-z)}}).filter(x=>x.l>0&&x.l/N<.2).sort((a,b)=>b.l-a.l);
  let random=Array.from({length:16},()=>shuffle(w));
  let power=[.75,1.25,1.75].map(r=>{let v=Array(N).fill(0);for(let j=0;j<P;j++)v[Math.floor(j+(N-P)*(j/P)**r)]=1;if(sum(v)!==P)throw Error("count mismatch");return v});
  let mechanical=Array.from({length:N},(_,j)=>Math.floor((j+1)*P/N)-Math.floor(j*P/N)),prime=primeMask(N),prNull=Array.from({length:16},()=>shuffle(prime));
  for(let {h,l} of ls){
   let weak=spec(w,l,1e-5),refined=spec(w,l,5e-6),strong=spec(w,l,.05),mech=spec(mechanical,l,1e-5),p=spec(prime,l,1e-5),nulls=random.map(v=>spec(v,l,1e-5)),generic=power.map(v=>spec(v,l,1e-5)),pn=prNull.map(v=>spec(v,l,1e-5));
   let theory=(Math.sin(Math.PI*l/N)/Math.sin(Math.PI*h/N))**2/N,all=[weak,refined,strong,mech,p,...nulls,...generic,...pn];
   let row={m,N,P,h,l,q:l/N,weak,refined,strong,mech,p,mechanicalTheory:theory,shuffleMean:sum(nulls.map(x=>x.S))/16,shuffleMax:Math.max(...nulls.map(x=>x.S)),powerS:generic.map(x=>x.S),primeShuffleMean:sum(pn.map(x=>x.S))/16,maxFlux:Math.max(...all.map(x=>x.flux)),maxDet:Math.max(...all.map(x=>x.det))};
   if(row.maxFlux>1e-8||row.maxDet>1e-8||Math.abs(mech.S-theory)>1e-8||Math.abs(weak.S-mech.S)>1e-8)throw Error(JSON.stringify(row));
   rows.push(row)
  }
 }
 let summary=[1,2,3].map(m=>{let r=rows.filter(x=>x.m===m),first=r[0],a=r.filter(x=>x.l>=10),ratio=a.slice(1).map((x,i)=>a[i].q/x.q),slopes=a.slice(1).map((x,i)=>Math.log(a[i].weak.S/x.weak.S)/Math.log(a[i].q/x.q));return {m,N:first.N,P:first.P,ratios:ratio,slopes,S:first.weak.S,shuffle:first.shuffleMean,power:first.powerS,prime:first.p.S,primeShuffle:first.primeShuffleMean,strongReflection:first.strong.R,lastStrongReflection:r.at(-1).strong.R,aboveAllShuffles:r.filter(x=>x.weak.S>x.shuffleMax).length,aboveShuffleMean:r.filter(x=>x.weak.S>x.shuffleMean).length,points:r.length}});
 let stats={points:rows.length,scatteringEvaluations:rows.length*40,maxFlux:Math.max(...rows.map(x=>x.maxFlux)),maxDet:Math.max(...rows.map(x=>x.maxDet)),maxMechanicalAbs:Math.max(...rows.map(x=>Math.abs(x.mech.S-x.mechanicalTheory))),maxSubstitutionMechanicalAbs:Math.max(...rows.map(x=>Math.abs(x.weak.S-x.mech.S))),maxBornRel:Math.max(...rows.map(x=>Math.abs(x.weak.R-x.weak.born)/x.weak.born)),maxRefinedBornRel:Math.max(...rows.map(x=>Math.abs(x.refined.R-x.refined.born)/x.refined.born))};
 if(stats.maxBornRel>.01||stats.maxRefinedBornRel>.01)throw Error(JSON.stringify(stats));
 return {stats,summary,rows};
}
console.log(JSON.stringify(experiment(),null,2))
```

```json
{
  "stats": {
    "points": 24,
    "scatteringEvaluations": 960,
    "maxFlux": 2.6001423236721166e-13,
    "maxDet": 5.684341886080801e-13,
    "maxMechanicalAbs": 1.554312234475219e-14,
    "maxSubstitutionMechanicalAbs": 2.1316282072803006e-14,
    "maxBornRel": 0.0006741676720033815,
    "maxRefinedBornRel": 0.0008501412143928949
  },
  "summary": [
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "ratios": [
        1.6180371352785146,
        1.6180257510729612,
        1.6180555555555556,
        1.6179775280898878,
        1.6181818181818182,
        1.6176470588235292,
        1.6190476190476193,
        1.6153846153846152
      ],
      "slopes": [
        4.032241728738215,
        3.918940374984201,
        4.004617327090554,
        3.9882123055047707,
        4.000028306948335,
        3.9985372461920594,
        3.995587759860569,
        4.001550194770499
      ],
      "S": 9.21528264811051,
      "shuffle": 0.22799104889546523,
      "power": [
        0.02020904819447683,
        0.0031020175271591053,
        0.05458435911543113
      ],
      "prime": 0.014221246880344117,
      "primeShuffle": 0.12520662946205896,
      "strongReflection": 0.9992700397203012,
      "lastStrongReflection": 1.4286919690272805e-15,
      "aboveAllShuffles": 2,
      "aboveShuffleMean": 3,
      "points": 14
    },
    {
      "m": 2,
      "N": 3363,
      "P": 985,
      "ratios": [
        2.4142857142857146,
        2.413793103448276,
        2.4166666666666665
      ],
      "slopes": [
        4.005491510262855,
        3.996292296751219,
        3.995185410157209
      ],
      "S": 0.17188798370149103,
      "shuffle": 0.2361957059812006,
      "power": [
        0.0010609276531467987,
        0.0041801020169795235,
        0.0017971667839938765
      ],
      "prime": 0.00453832360031898,
      "primeShuffle": 0.1528622371126908,
      "strongReflection": 0.034617509609873455,
      "lastStrongReflection": 1.403146973773436e-13,
      "aboveAllShuffles": 0,
      "aboveShuffleMean": 0,
      "points": 6
    },
    {
      "m": 3,
      "N": 5116,
      "P": 1189,
      "ratios": [
        3.3030303030303028,
        3.3000000000000003
      ],
      "slopes": [
        4.0010486609947185,
        3.9991472601287823
      ],
      "S": 0.013721333410352688,
      "shuffle": 0.1666191732209961,
      "power": [
        0.00043614331806209283,
        0.0009041328898052958,
        0.010105406608227856
      ],
      "prime": 0.010869821973912107,
      "primeShuffle": 0.10699217137408144,
      "strongReflection": 0.0007824100004669615,
      "lastStrongReflection": 3.9941471105900983e-13,
      "aboveAllShuffles": 0,
      "aboveShuffleMean": 0,
      "points": 4
    }
  ],
  "rows": [
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 3,
      "l": 610,
      "q": 0.1458981104998804,
      "weak": {
        "R": 7.543252083084755e-7,
        "T": 0.9999992456746584,
        "S": 9.21528264811051,
        "born": 7.543255877319269e-7,
        "flux": 1.333377852574813e-13,
        "det": 2.666755705149626e-13
      },
      "refined": {
        "R": 1.8858137321983778e-7,
        "T": 0.9999998114185571,
        "S": 9.21528264811051,
        "born": 1.8858139693298172e-7,
        "flux": 6.972200594645983e-14,
        "det": 1.3922196728799463e-13
      },
      "strong": {
        "R": 0.9992700397203012,
        "T": 0.0007299602796989702,
        "S": 9.21528264811051,
        "born": 18.85813969329817,
        "flux": 2.220446049250313e-16,
        "det": 5.684341886080801e-13
      },
      "mech": {
        "R": 7.543252084162444e-7,
        "T": 0.9999992456746593,
        "S": 9.215282648110488,
        "born": 7.543255877319251e-7,
        "flux": 1.3233858453531866e-13,
        "det": 2.646771690706373e-13
      },
      "p": {
        "R": 1.1640934628111077e-9,
        "T": 0.9999999988357788,
        "S": 0.014221246880344117,
        "born": 1.1640934761231604e-9,
        "flux": 1.27675647831893e-13,
        "det": 2.5557334026871104e-13
      },
      "mechanicalTheory": 9.21528264811049,
      "shuffleMean": 0.22799104889546523,
      "shuffleMax": 0.5848036125036322,
      "powerS": [
        0.02020904819447683,
        0.0031020175271591053,
        0.05458435911543113
      ],
      "primeShuffleMean": 0.12520662946205896,
      "maxFlux": 1.3522516439934407e-13,
      "maxDet": 5.684341886080801e-13
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 5,
      "l": 377,
      "q": 0.09016981583353265,
      "weak": {
        "R": 4.323852200747449e-8,
        "T": 0.9999999567616299,
        "S": 1.3237823033665481,
        "born": 4.323852324642277e-8,
        "flux": 1.5187850976872141e-13,
        "det": 3.0397906414236786e-13
      },
      "refined": {
        "R": 1.0809630734770205e-8,
        "T": 0.9999999891905001,
        "S": 1.3237823033665481,
        "born": 1.0809630811605692e-8,
        "flux": 1.3078427230084344e-13,
        "det": 2.616795669041494e-13
      },
      "strong": {
        "R": 0.5957754707850802,
        "T": 0.4042245292149849,
        "S": 1.3237823033665481,
        "born": 1.080963081160569,
        "flux": 6.505906924303417e-14,
        "det": 3.232969447708456e-13
      },
      "mech": {
        "R": 4.323852200238191e-8,
        "T": 0.9999999567616259,
        "S": 1.3237823033665528,
        "born": 4.323852324642292e-8,
        "flux": 1.4788170688007085e-13,
        "det": 2.958744360626042e-13
      },
      "p": {
        "R": 8.641041149594871e-11,
        "T": 0.9999999999137432,
        "S": 0.0026455244936830075,
        "born": 8.641041055480855e-11,
        "flux": 1.5365486660812167e-13,
        "det": 3.0753177782116836e-13
      },
      "mechanicalTheory": 1.3237823033665683,
      "shuffleMean": 0.22851797701449345,
      "shuffleMax": 1.2021619869345948,
      "powerS": [
        0.030817559618080394,
        0.004747974383031247,
        0.01803056646284002
      ],
      "primeShuffleMean": 0.06427207860337225,
      "maxFlux": 1.56097357262297e-13,
      "maxDet": 3.232969447708456e-13
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 8,
      "l": 233,
      "q": 0.055728294666347766,
      "weak": {
        "R": 2.547444654058727e-9,
        "T": 0.999999997452389,
        "S": 0.20082377885782624,
        "born": 2.5474446588071374e-9,
        "flux": 1.6631140908884845e-13,
        "det": 3.3306690738754696e-13
      },
      "refined": {
        "R": 6.368611644183286e-10,
        "T": 0.9999999993629798,
        "S": 0.20082377885782624,
        "born": 6.368611647017844e-10,
        "flux": 1.5909495942878493e-13,
        "det": 3.184119634624949e-13
      },
      "strong": {
        "R": 0.060042299196549284,
        "T": 0.9399577008033057,
        "S": 0.20082377885782624,
        "born": 0.06368611647017844,
        "flux": 1.4510614931850796e-13,
        "det": 3.084199562408685e-13
      },
      "mech": {
        "R": 2.547444654424898e-9,
        "T": 0.9999999974523912,
        "S": 0.200823778857811,
        "born": 2.547444658806944e-9,
        "flux": 1.6409096303959814e-13,
        "det": 3.284039706841213e-13
      },
      "p": {
        "R": 8.930132786100407e-11,
        "T": 0.9999999999105236,
        "S": 0.007039929214843011,
        "born": 8.930132765517005e-11,
        "flux": 1.7508217098338719e-13,
        "det": 3.5016434196677437e-13
      },
      "mechanicalTheory": 0.20082377885782146,
      "shuffleMean": 0.1626102897785473,
      "shuffleMax": 0.4178210985183707,
      "powerS": [
        0.001201305833507028,
        0.0006600360075125147,
        0.00926308532998933
      ],
      "primeShuffleMean": 0.11668359420581548,
      "maxFlux": 1.7508217098338719e-13,
      "maxDet": 3.5016434196677437e-13
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 13,
      "l": 144,
      "q": 0.03444152116718489,
      "weak": {
        "R": 1.4253630397336325e-10,
        "T": 0.999999999857276,
        "S": 0.0292332047304564,
        "born": 1.425363039581153e-10,
        "flux": 1.8773871346411397e-13,
        "det": 3.7569947153315297e-13
      },
      "refined": {
        "R": 3.563407599872828e-11,
        "T": 0.9999999999641804,
        "S": 0.0292332047304564,
        "born": 3.563407598952882e-11,
        "flux": 1.8551826741486366e-13,
        "det": 3.710365348297273e-13
      },
      "strong": {
        "R": 0.0035500124928231733,
        "T": 0.9964499875069899,
        "S": 0.0292332047304564,
        "born": 0.003563407598952883,
        "flux": 1.8696155734687636e-13,
        "det": 3.750333377183779e-13
      },
      "mech": {
        "R": 1.4253630392156138e-10,
        "T": 0.9999999998572766,
        "S": 0.02923320473045928,
        "born": 1.4253630395812932e-10,
        "flux": 1.8707257964933888e-13,
        "det": 3.743672039036028e-13
      },
      "p": {
        "R": 5.702289365384922e-10,
        "T": 0.9999999994295827,
        "S": 0.11694998939454436,
        "born": 5.70228936236745e-10,
        "flux": 1.8829382497642655e-13,
        "det": 3.7636560534792807e-13
      },
      "mechanicalTheory": 0.029233204730458536,
      "shuffleMean": 0.23039224558653948,
      "shuffleMax": 0.673332183383432,
      "powerS": [
        0.000314815624140838,
        0.0031658568407433923,
        0.004066172018470132
      ],
      "primeShuffleMean": 0.10992841324157854,
      "maxFlux": 1.908473379330644e-13,
      "maxDet": 3.8191672047105385e-13
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 21,
      "l": 89,
      "q": 0.02128677349916288,
      "weak": {
        "R": 8.009434792788216e-12,
        "T": 0.9999999999921041,
        "S": 0.00428992589451906,
        "born": 8.009434794706726e-12,
        "flux": 1.13464793116691e-13,
        "det": 2.270406085358445e-13
      },
      "refined": {
        "R": 2.0023586961496908e-12,
        "T": 0.9999999999981102,
        "S": 0.00428992589451906,
        "born": 2.0023586986766815e-12,
        "flux": 1.1257661469699087e-13,
        "det": 2.2493118478905672e-13
      },
      "strong": {
        "R": 0.00019940919613538934,
        "T": 0.999800590803978,
        "S": 0.00428992589451906,
        "born": 0.00020023586986766815,
        "flux": 1.13464793116691e-13,
        "det": 2.26929586233382e-13
      },
      "mech": {
        "R": 8.009434787003834e-12,
        "T": 0.9999999999921045,
        "S": 0.004289925894519403,
        "born": 8.009434794707366e-12,
        "flux": 1.1390888232654106e-13,
        "det": 2.2792878695554464e-13
      },
      "p": {
        "R": 8.676728666731616e-11,
        "T": 0.9999999999133438,
        "S": 0.04647334544718519,
        "born": 8.676728670923586e-11,
        "flux": 1.1102230246251565e-13,
        "det": 2.220446049250313e-13
      },
      "mechanicalTheory": 0.0042899258945191966,
      "shuffleMean": 0.25473348761676895,
      "shuffleMax": 0.7289559998664251,
      "powerS": [
        0.001227239452406563,
        0.0026900933373220073,
        0.004504652159765284
      ],
      "primeShuffleMean": 0.13678154685596963,
      "maxFlux": 1.1746159600534156e-13,
      "maxDet": 2.348121697082206e-13
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 34,
      "l": 55,
      "q": 0.013154747668022004,
      "weak": {
        "R": 4.4651114506155937e-13,
        "T": 0.9999999999994009,
        "S": 0.000625654546135736,
        "born": 4.4651114368329674e-13,
        "flux": 1.525446435834965e-13,
        "det": 3.0531133177191805e-13
      },
      "refined": {
        "R": 1.1162778701116323e-13,
        "T": 0.9999999999997347,
        "S": 0.000625654546135736,
        "born": 1.1162778592082418e-13,
        "flux": 1.5376588891058418e-13,
        "det": 3.0753177782116836e-13
      },
      "strong": {
        "R": 0.000011208357063810067,
        "T": 0.9999887916427795,
        "S": 0.000625654546135736,
        "born": 0.000011162778592082421,
        "flux": 1.566524687746096e-13,
        "det": 3.133049375492192e-13
      },
      "mech": {
        "R": 4.465111428394201e-13,
        "T": 0.9999999999993985,
        "S": 0.0006256545461357167,
        "born": 4.4651114368328295e-13,
        "flux": 1.5498713423767185e-13,
        "det": 3.099742684753437e-13
      },
      "p": {
        "R": 3.536423929529037e-11,
        "T": 0.9999999999644849,
        "S": 0.049552620130443814,
        "born": 3.536423929723707e-11,
        "flux": 1.5087930904655877e-13,
        "det": 3.0175861809311755e-13
      },
      "mechanicalTheory": 0.0006256545461357287,
      "shuffleMean": 0.3937493814743192,
      "shuffleMax": 1.2617263427727596,
      "powerS": [
        0.0038797122598925814,
        0.005857885004121455,
        0.019578832072468775
      ],
      "primeShuffleMean": 0.13889134544112713,
      "maxFlux": 1.5776269179923474e-13,
      "maxDet": 3.1596947280831955e-13
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 55,
      "l": 34,
      "q": 0.008132025831140876,
      "weak": {
        "R": 2.4945257513546167e-14,
        "T": 1.000000000000163,
        "S": 0.0000914334401636524,
        "born": 2.494525717773568e-14,
        "flux": 1.8784973576657649e-13,
        "det": 3.760325384405405e-13
      },
      "refined": {
        "R": 6.236314541296944e-15,
        "T": 1.000000000000186,
        "S": 0.0000914334401636524,
        "born": 6.23631429443392e-15,
        "flux": 1.9229062786507711e-13,
        "det": 3.8469227803261674e-13
      },
      "strong": {
        "R": 6.230170731348866e-7,
        "T": 0.9999993769831157,
        "S": 0.0000914334401636524,
        "born": 6.23631429443392e-7,
        "flux": 1.887379141862766e-13,
        "det": 3.7758685067501574e-13
      },
      "mech": {
        "R": 2.4945257679937026e-14,
        "T": 1.0000000000001656,
        "S": 0.00009143344016365199,
        "born": 2.494525717773557e-14,
        "flux": 1.9051427102567686e-13,
        "det": 3.8113956435381624e-13
      },
      "p": {
        "R": 1.1488691779872505e-11,
        "T": 0.9999999999886995,
        "S": 0.04211023380027245,
        "born": 1.1488691774937288e-11,
        "flux": 1.8807178037150152e-13,
        "det": 3.7636560534792807e-13
      },
      "mechanicalTheory": 0.00009143344016364986,
      "shuffleMean": 0.33858463768240865,
      "shuffleMax": 0.9328991498139192,
      "powerS": [
        0.012739068915425245,
        0.008898649562802537,
        0.05171636887354374
      ],
      "primeShuffleMean": 0.07750499674159325,
      "maxFlux": 1.9229062786507711e-13,
      "maxDet": 3.8469227803261674e-13
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 89,
      "l": 21,
      "q": 0.005022721836881129,
      "weak": {
        "R": 1.38807180690364e-15,
        "T": 1.0000000000000702,
        "S": 0.000013334903425789913,
        "born": 1.3880720106812898e-15,
        "flux": 7.149836278586008e-14,
        "det": 1.4277468096679513e-13
      },
      "refined": {
        "R": 3.470179335727767e-16,
        "T": 1.0000000000000722,
        "S": 0.000013334903425789913,
        "born": 3.4701800267032245e-16,
        "flux": 7.260858581048524e-14,
        "det": 1.4488410471358293e-13
      },
      "strong": {
        "R": 3.495010041436794e-8,
        "T": 0.9999999650499721,
        "S": 0.000013334903425789913,
        "born": 3.470180026703225e-8,
        "flux": 7.260858581048524e-14,
        "det": 1.4477308241112041e-13
      },
      "mech": {
        "R": 1.3880719618426392e-15,
        "T": 1.000000000000073,
        "S": 0.000013334903425796629,
        "born": 1.388072010681989e-15,
        "flux": 7.438494264988549e-14,
        "det": 1.4854784069484595e-13
      },
      "p": {
        "R": 5.684500811086828e-12,
        "T": 0.9999999999943874,
        "S": 0.054609752671672486,
        "born": 5.684500800146297e-12,
        "flux": 7.194245199571014e-14,
        "det": 1.438849039914203e-13
      },
      "mechanicalTheory": 0.000013334903425791718,
      "shuffleMean": 0.3440296635328685,
      "shuffleMax": 1.133104112758287,
      "powerS": [
        0.02607994299932977,
        0.020708188986735473,
        0.11404362239324721
      ],
      "primeShuffleMean": 0.11404200415364589,
      "maxFlux": 7.549516567451064e-14,
      "maxDet": 1.509903313490213e-13
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 144,
      "l": 13,
      "q": 0.0031093039942597465,
      "weak": {
        "R": 7.806493016152662e-17,
        "T": 1.000000000000039,
        "S": 0.0000019568756841629418,
        "born": 7.806488174602266e-17,
        "flux": 3.907985046680551e-14,
        "det": 7.815970093361102e-14
      },
      "refined": {
        "R": 1.9516245284468736e-17,
        "T": 1.0000000000000349,
        "S": 0.0000019568756841629418,
        "born": 1.9516220436505665e-17,
        "flux": 3.4861002973229915e-14,
        "det": 6.94999613415348e-14
      },
      "strong": {
        "R": 1.9643173872835917e-9,
        "T": 0.9999999980357139,
        "S": 0.0000019568756841629418,
        "born": 1.9516220436505667e-9,
        "flux": 3.1308289294429414e-14,
        "det": 6.261657858885883e-14
      },
      "mech": {
        "R": 7.806482897795907e-17,
        "T": 1.0000000000000326,
        "S": 0.000001956875684164359,
        "born": 7.806488174607919e-17,
        "flux": 3.26405569239796e-14,
        "det": 6.52811138479592e-14
      },
      "p": {
        "R": 3.395927526595545e-12,
        "T": 0.9999999999966387,
        "S": 0.0851267288256676,
        "born": 3.3959275353988924e-12,
        "flux": 3.4638958368304884e-14,
        "det": 6.916689443414725e-14
      },
      "mechanicalTheory": 0.0000019568756841638057,
      "shuffleMean": 0.4292340756199393,
      "shuffleMax": 1.243821598886686,
      "powerS": [
        0.06220621210837737,
        0.047618806928836445,
        0.2678670543752569
      ],
      "primeShuffleMean": 0.16299309845700719,
      "maxFlux": 3.930189507173054e-14,
      "maxDet": 7.860379014346108e-14
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 233,
      "l": 8,
      "q": 0.0019134178426213825,
      "weak": {
        "R": 4.303462765128358e-18,
        "T": 1.0000000000001592,
        "S": 2.8485544805791644e-7,
        "born": 4.303470704579007e-18,
        "flux": 1.5920598173124745e-13,
        "det": 3.185229857649574e-13
      },
      "refined": {
        "R": 1.0758675719616044e-18,
        "T": 1.000000000000156,
        "S": 2.8485544805791644e-7,
        "born": 1.0758676761447518e-18,
        "flux": 1.56097357262297e-13,
        "det": 3.12194714524594e-13
      },
      "strong": {
        "R": 1.1006780049885342e-10,
        "T": 0.9999999998900901,
        "S": 2.8485544805791644e-7,
        "born": 1.0758676761447518e-10,
        "flux": 1.5787371410169726e-13,
        "det": 3.1608049511078207e-13
      },
      "mech": {
        "R": 4.303471217063733e-18,
        "T": 1.0000000000001543,
        "S": 2.848554480577928e-7,
        "born": 4.30347070457714e-18,
        "flux": 1.5432100042289676e-13,
        "det": 3.086420008457935e-13
      },
      "p": {
        "R": 1.1557408858453318e-12,
        "T": 0.9999999999990028,
        "S": 0.07650083112995748,
        "born": 1.155740878007646e-12,
        "flux": 1.5853984791647235e-13,
        "det": 3.170796958329447e-13
      },
      "mechanicalTheory": 2.848554480578566e-7,
      "shuffleMean": 0.16117879357347403,
      "shuffleMax": 0.8070384384613748,
      "powerS": [
        0.14213953123232204,
        0.10920192405585202,
        0.6275299772606043
      ],
      "primeShuffleMean": 0.11105794798684623,
      "maxFlux": 1.6187051699034782e-13,
      "maxDet": 3.2363001167823313e-13
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 377,
      "l": 5,
      "q": 0.001195886151638364,
      "weak": {
        "R": 2.550245210707329e-19,
        "T": 1.0000000000000115,
        "S": 4.321386330802367e-8,
        "born": 2.5502375556290824e-19,
        "flux": 1.1546319456101628e-14,
        "det": 2.3203661214665772e-14
      },
      "refined": {
        "R": 6.375698601414735e-20,
        "T": 1.0000000000000118,
        "S": 4.321386330802367e-8,
        "born": 6.375593889072706e-20,
        "flux": 1.176836406102666e-14,
        "det": 2.3314683517128287e-14
      },
      "strong": {
        "R": 6.7231984728316165e-12,
        "T": 0.9999999999932916,
        "S": 4.321386330802367e-8,
        "born": 6.375593889072705e-12,
        "flux": 1.4876988529977098e-14,
        "det": 2.9753977059954195e-14
      },
      "mech": {
        "R": 2.55023962895504e-19,
        "T": 1.0000000000000118,
        "S": 4.3213863308039266e-8,
        "born": 2.550237555630003e-19,
        "flux": 1.176836406102666e-14,
        "det": 2.3425705819590803e-14
      },
      "p": {
        "R": 5.330369030728685e-13,
        "T": 0.9999999999994773,
        "S": 0.09032328738549378,
        "born": 5.330369053016273e-13,
        "flux": 1.0436096431476471e-14,
        "det": 2.0650148258027912e-14
      },
      "mechanicalTheory": 4.32138633079882e-8,
      "shuffleMean": 0.2479182128273359,
      "shuffleMax": 0.7512206941744458,
      "powerS": [
        0.3146538866886628,
        0.22839541327135293,
        1.3836661645976764
      ],
      "primeShuffleMean": 0.10871525857416267,
      "maxFlux": 1.509903313490213e-14,
      "maxDet": 3.008704396734174e-14
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 610,
      "l": 3,
      "q": 0.0007175316909830184,
      "weak": {
        "R": 1.3188378603059953e-20,
        "T": 1.0000000000001175,
        "S": 6.207704059804355e-9,
        "born": 1.3188407457838666e-20,
        "flux": 1.1746159600534156e-13,
        "det": 2.3503421431314564e-13
      },
      "refined": {
        "R": 3.2972875773503432e-21,
        "T": 1.0000000000001155,
        "S": 6.207704059804355e-9,
        "born": 3.2971018644596666e-21,
        "flux": 1.1546319456101628e-13,
        "det": 2.3092638912203256e-13
      },
      "strong": {
        "R": 3.7079839678374823e-13,
        "T": 0.9999999999997509,
        "S": 6.207704059804355e-9,
        "born": 3.297101864459667e-13,
        "flux": 1.2168044349891716e-13,
        "det": 2.433608869978343e-13
      },
      "mech": {
        "R": 1.3187817472833843e-20,
        "T": 1.0000000000001203,
        "S": 6.207704059828833e-9,
        "born": 1.318840745789067e-20,
        "flux": 1.2034817586936697e-13,
        "det": 2.4069635173873394e-13
      },
      "p": {
        "R": 1.35496309105907e-13,
        "T": 0.9999999999999847,
        "S": 0.06377729793547322,
        "born": 1.3549630968707983e-13,
        "flux": 1.2012613126444194e-13,
        "det": 2.403632848313464e-13
      },
      "mechanicalTheory": 6.207704059836533e-9,
      "shuffleMean": 0.20429273979047274,
      "shuffleMax": 0.5049422143465548,
      "powerS": [
        0.7313574430763017,
        0.4969697449815698,
        3.1159268617900677
      ],
      "primeShuffleMean": 0.12256033250303754,
      "maxFlux": 1.2301271112846734e-13,
      "maxDet": 2.460254222569347e-13
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 987,
      "l": 2,
      "q": 0.00047835446065534564,
      "weak": {
        "R": 1.1179006482081776e-21,
        "T": 0.9999999999997808,
        "S": 1.1838068073303965e-9,
        "born": 1.1177896273816676e-21,
        "flux": 2.191580250610059e-13,
        "det": 4.383160501220118e-13
      },
      "refined": {
        "R": 2.7944999627623204e-22,
        "T": 0.9999999999997806,
        "S": 1.1838068073303965e-9,
        "born": 2.794474068454169e-22,
        "flux": 2.1938006966593093e-13,
        "det": 4.3853809472693683e-13
      },
      "strong": {
        "R": 3.696536968856551e-14,
        "T": 0.9999999999997451,
        "S": 1.1838068073303965e-9,
        "born": 2.7944740684541694e-14,
        "flux": 2.1793677973391823e-13,
        "det": 4.360956040727615e-13
      },
      "mech": {
        "R": 1.1176658745860956e-21,
        "T": 0.9999999999997786,
        "S": 1.1838068073279646e-9,
        "born": 1.1177896273793714e-21,
        "flux": 2.2137847111025621e-13,
        "det": 4.4275694222051243e-13
      },
      "p": {
        "R": 1.5033037402012842e-13,
        "T": 0.9999999999996303,
        "S": 0.15920895721153502,
        "born": 1.5033037473287394e-13,
        "flux": 2.1938006966593093e-13,
        "det": 4.3876013933186186e-13
      },
      "mechanicalTheory": 1.1838068073299507e-9,
      "shuffleMean": 0.26519564444199034,
      "shuffleMax": 0.6450347443368368,
      "powerS": [
        1.3886592970528706,
        0.8961148259655065,
        5.7070512278746595
      ],
      "primeShuffleMean": 0.0873868448336024,
      "maxFlux": 2.227107387398064e-13,
      "maxDet": 4.454214774796128e-13
    },
    {
      "m": 1,
      "N": 4181,
      "P": 1597,
      "h": 1597,
      "l": 1,
      "q": 0.00023917723032767282,
      "weak": {
        "R": 3.6671080119203385e-23,
        "T": 0.9999999999998723,
        "S": 1.554522784718555e-10,
        "born": 3.6695819254242274e-23,
        "flux": 1.27675647831893e-13,
        "det": 2.55351295663786e-13
      },
      "refined": {
        "R": 9.181753970646554e-24,
        "T": 0.9999999999998712,
        "S": 1.554522784718555e-10,
        "born": 9.173954813560569e-24,
        "flux": 1.2878587085651816e-13,
        "det": 2.575717417130363e-13
      },
      "strong": {
        "R": 1.4286919690272805e-15,
        "T": 0.9999999999998685,
        "S": 1.554522784718555e-10,
        "born": 9.17395481356057e-16,
        "flux": 1.3000711618360583e-13,
        "det": 2.5979218776228663e-13
      },
      "mech": {
        "R": 3.6689157816812704e-23,
        "T": 0.9999999999998743,
        "S": 1.5545227847304218e-10,
        "born": 3.6695819254522394e-23,
        "flux": 1.2567724638756772e-13,
        "det": 2.511324481702104e-13
      },
      "p": {
        "R": 8.917633972572658e-14,
        "T": 0.9999999999997842,
        "S": 0.37777232849787246,
        "born": 8.917633901597645e-14,
        "flux": 1.2667644710973036e-13,
        "det": 2.5357493882438575e-13
      },
      "mechanicalTheory": 1.5545227847240768e-10,
      "shuffleMean": 0.29293726466592085,
      "shuffleMax": 1.3472433285817076,
      "powerS": [
        3.922015430331432,
        2.3304100249927404,
        14.654036199551873
      ],
      "primeShuffleMean": 0.11657886405047553,
      "maxFlux": 1.3022916078853086e-13,
      "maxDet": 2.602362769721367e-13
    },
    {
      "m": 2,
      "N": 3363,
      "P": 985,
      "h": 7,
      "l": 169,
      "q": 0.05025275052036872,
      "weak": {
        "R": 1.4288303586395194e-9,
        "T": 0.999999998571306,
        "S": 0.17188798370149103,
        "born": 1.4288303600657154e-9,
        "flux": 1.3633538742396922e-13,
        "det": 2.724487302430134e-13
      },
      "refined": {
        "R": 3.5720758994488244e-10,
        "T": 0.9999999996429241,
        "S": 0.17188798370149103,
        "born": 3.5720759001642886e-10,
        "flux": 1.3167245072054357e-13,
        "det": 2.632338791386246e-13
      },
      "strong": {
        "R": 0.034617509609873455,
        "T": 0.9653824903902588,
        "S": 0.17188798370149103,
        "born": 0.035720759001642885,
        "flux": 1.3233858453531866e-13,
        "det": 2.738920201750261e-13
      },
      "mech": {
        "R": 1.428830358520523e-9,
        "T": 0.9999999985713073,
        "S": 0.17188798370149047,
        "born": 1.4288303600657109e-9,
        "flux": 1.376676550535194e-13,
        "det": 2.752242878045763e-13
      },
      "p": {
        "R": 3.772511852785396e-11,
        "T": 0.9999999999624114,
        "S": 0.00453832360031898,
        "born": 3.7725118442251256e-11,
        "flux": 1.3655743202889425e-13,
        "det": 2.7278179715040096e-13
      },
      "mechanicalTheory": 0.1718879837014902,
      "shuffleMean": 0.2361957059812006,
      "shuffleMax": 0.6356104928289337,
      "powerS": [
        0.0010609276531467987,
        0.0041801020169795235,
        0.0017971667839938765
      ],
      "primeShuffleMean": 0.1528622371126908,
      "maxFlux": 1.4077627952246985e-13,
      "maxDet": 2.8177460364986473e-13
    },
    {
      "m": 2,
      "N": 3363,
      "P": 985,
      "h": 17,
      "l": 70,
      "q": 0.020814748736247397,
      "weak": {
        "R": 7.230005377016478e-12,
        "T": 0.9999999999929037,
        "S": 0.0050348759049984185,
        "born": 7.230005374150752e-12,
        "flux": 1.3367085216486885e-13,
        "det": 2.672306820272752e-13
      },
      "refined": {
        "R": 1.8075013466642394e-12,
        "T": 0.9999999999983278,
        "S": 0.0050348759049984185,
        "born": 1.807501343537688e-12,
        "flux": 1.3522516439934407e-13,
        "det": 2.707833957060757e-13
      },
      "strong": {
        "R": 0.0001813900683099474,
        "T": 0.9998186099318247,
        "S": 0.0050348759049984185,
        "born": 0.00018075013435376878,
        "flux": 1.3455903058456897e-13,
        "det": 2.6911806116913795e-13
      },
      "mech": {
        "R": 7.230005378094343e-12,
        "T": 0.9999999999929021,
        "S": 0.005034875904998396,
        "born": 7.230005374150719e-12,
        "flux": 1.3211653993039363e-13,
        "det": 2.6423307986078726e-13
      },
      "p": {
        "R": 2.251532427203393e-11,
        "T": 0.9999999999776199,
        "S": 0.01567936090781744,
        "born": 2.2515324263350418e-11,
        "flux": 1.3522516439934407e-13,
        "det": 2.703393064962256e-13
      },
      "mechanicalTheory": 0.005034875904998306,
      "shuffleMean": 0.17923375969597985,
      "shuffleMax": 0.8756050777880829,
      "powerS": [
        0.0035016081282190493,
        0.0017526411772560693,
        0.01198685632361967
      ],
      "primeShuffleMean": 0.09452191855223685,
      "maxFlux": 1.389999226830696e-13,
      "maxDet": 2.7777780076121417e-13
    },
    {
      "m": 2,
      "N": 3363,
      "P": 985,
      "h": 41,
      "l": 29,
      "q": 0.008623253047873923,
      "weak": {
        "R": 3.6717252279331825e-14,
        "T": 0.9999999999999527,
        "S": 0.00014880157931895655,
        "born": 3.6717251795502057e-14,
        "flux": 1.0547118733938987e-14,
        "det": 2.1316282072803006e-14
      },
      "refined": {
        "R": 9.179313089513057e-15,
        "T": 0.9999999999999856,
        "S": 0.00014880157931895655,
        "born": 9.179312948875514e-15,
        "flux": 5.218048215738236e-15,
        "det": 1.0436096431476471e-14
      },
      "strong": {
        "R": 9.176718391105339e-7,
        "T": 0.9999990823281523,
        "S": 0.00014880157931895655,
        "born": 9.179312948875512e-7,
        "flux": 8.659739592076221e-15,
        "det": 1.7319479184152442e-14
      },
      "mech": {
        "R": 3.6717252226661305e-14,
        "T": 0.9999999999999516,
        "S": 0.00014880157931895923,
        "born": 3.671725179550271e-14,
        "flux": 1.1657341758564144e-14,
        "det": 2.353672812205332e-14
      },
      "p": {
        "R": 2.8605624361709337e-11,
        "T": 0.9999999999713862,
        "S": 0.11592812297342227,
        "born": 2.8605624354773282e-11,
        "flux": 8.104628079763643e-15,
        "det": 1.6431300764452317e-14
      },
      "mechanicalTheory": 0.0001488015793189582,
      "shuffleMean": 0.21704298551180978,
      "shuffleMax": 1.2011135847867864,
      "powerS": [
        0.007773162039656647,
        0.009575317848992288,
        0.0571067638110714
      ],
      "primeShuffleMean": 0.1504279291063745,
      "maxFlux": 1.2878587085651816e-14,
      "maxDet": 2.55351295663786e-14
    },
    {
      "m": 2,
      "N": 3363,
      "P": 985,
      "h": 99,
      "l": 12,
      "q": 0.003568242640499554,
      "weak": {
        "R": 1.8514104489074942e-16,
        "T": 1.0000000000001201,
        "S": 0.000004381124196118505,
        "born": 1.8514105885074377e-16,
        "flux": 1.2034817586936697e-13,
        "det": 2.4069635173873394e-13
      },
      "refined": {
        "R": 4.628525626979825e-17,
        "T": 1.000000000000123,
        "S": 0.000004381124196118505,
        "born": 4.628526471268594e-17,
        "flux": 1.2301271112846734e-13,
        "det": 2.4591439995447217e-13
      },
      "strong": {
        "R": 4.680510477244597e-9,
        "T": 0.9999999953196061,
        "S": 0.000004381124196118505,
        "born": 4.6285264712685945e-9,
        "flux": 1.1657341758564144e-13,
        "det": 2.333688797762079e-13
      },
      "mech": {
        "R": 1.851410774932312e-16,
        "T": 1.0000000000001206,
        "S": 0.00000438112419612162,
        "born": 1.8514105885087538e-16,
        "flux": 1.2079226507921703e-13,
        "det": 2.416955524608966e-13
      },
      "p": {
        "R": 1.2596593271584165e-12,
        "T": 0.99999999999886,
        "S": 0.029808212171889514,
        "born": 1.2596593287267715e-12,
        "flux": 1.1968204205459188e-13,
        "det": 2.395861287141088e-13
      },
      "mechanicalTheory": 0.000004381124196120073,
      "shuffleMean": 0.19333424942263636,
      "shuffleMax": 0.6792754190794212,
      "powerS": [
        0.040475405110577865,
        0.03928838373628087,
        0.2464823700726088
      ],
      "primeShuffleMean": 0.09611561457884886,
      "maxFlux": 1.2589929099249275e-13,
      "maxDet": 2.5202062658991053e-13
    },
    {
      "m": 2,
      "N": 3363,
      "P": 985,
      "h": 239,
      "l": 5,
      "q": 0.0014867677668748143,
      "weak": {
        "R": 9.708506425153803e-19,
        "T": 1.0000000000001041,
        "S": 1.323251357214898e-7,
        "born": 9.708498695157874e-19,
        "flux": 1.0413891970983968e-13,
        "det": 2.0816681711721685e-13
      },
      "refined": {
        "R": 2.427135848083343e-19,
        "T": 1.0000000000001037,
        "S": 1.323251357214898e-7,
        "born": 2.4271246737894684e-19,
        "flux": 1.0369483049998962e-13,
        "det": 2.0738966099997924e-13
      },
      "strong": {
        "R": 2.532165874923777e-11,
        "T": 0.9999999999747802,
        "S": 1.323251357214898e-7,
        "born": 2.427124673789468e-11,
        "flux": 1.0191847366058937e-13,
        "det": 2.0339285811132868e-13
      },
      "mech": {
        "R": 9.708500697114993e-19,
        "T": 1.0000000000001057,
        "S": 1.3232513572140896e-7,
        "born": 9.708498695151942e-19,
        "flux": 1.056932319443149e-13,
        "det": 2.113864638886298e-13
      },
      "p": {
        "R": 1.0762459185600421e-12,
        "T": 0.9999999999990297,
        "S": 0.1466904321387683,
        "born": 1.0762459159753527e-12,
        "flux": 1.0591527654923993e-13,
        "det": 2.1183055309847987e-13
      },
      "mechanicalTheory": 1.323251357215452e-7,
      "shuffleMean": 0.2760067464759678,
      "shuffleMax": 0.5665966409092651,
      "powerS": [
        0.18380762242958426,
        0.14924160820484597,
        1.0076987658892453
      ],
      "primeShuffleMean": 0.12397444950882996,
      "maxFlux": 1.0591527654923993e-13,
      "maxDet": 2.1194157540094238e-13
    },
    {
      "m": 2,
      "N": 3363,
      "P": 985,
      "h": 577,
      "l": 2,
      "q": 0.0005947071067499256,
      "weak": {
        "R": 4.624581402748194e-21,
        "T": 1.0000000000001221,
        "S": 3.939627538700801e-9,
        "born": 4.624742200756236e-21,
        "flux": 1.2212453270876722e-13,
        "det": 2.441380431150719e-13
      },
      "refined": {
        "R": 1.1559291781658293e-21,
        "T": 1.0000000000001208,
        "S": 3.939627538700801e-9,
        "born": 1.156185550189059e-21,
        "flux": 1.2079226507921703e-13,
        "det": 2.4158453015843406e-13
      },
      "strong": {
        "R": 1.403146973773436e-13,
        "T": 0.9999999999999787,
        "S": 3.939627538700801e-9,
        "born": 1.156185550189059e-13,
        "flux": 1.1901590823981678e-13,
        "det": 2.3780977187470853e-13
      },
      "mech": {
        "R": 4.6250618753992264e-21,
        "T": 1.00000000000012,
        "S": 3.93962753869844e-9,
        "born": 4.6247422007534655e-21,
        "flux": 1.199040866595169e-13,
        "det": 2.396971510165713e-13
      },
      "p": {
        "R": 1.6379250344831438e-13,
        "T": 0.9999999999999583,
        "S": 0.13952809392246454,
        "born": 1.637925052090332e-13,
        "flux": 1.2212453270876722e-13,
        "det": 2.4424906541753444e-13
      },
      "mechanicalTheory": 3.939627538696027e-9,
      "shuffleMean": 0.1958421302553777,
      "shuffleMax": 0.6534795583877089,
      "powerS": [
        0.8364314168826541,
        0.5657920250230767,
        3.7476589159238047
      ],
      "primeShuffleMean": 0.11844576275742567,
      "maxFlux": 1.2390088954816747e-13,
      "maxDet": 2.4724666758402236e-13
    },
    {
      "m": 3,
      "N": 5116,
      "P": 1189,
      "h": 13,
      "l": 109,
      "q": 0.021305707584050038,
      "weak": {
        "R": 3.1402907427319877e-11,
        "T": 0.9999999999685181,
        "S": 0.013721333410352688,
        "born": 3.140290743226072e-11,
        "flux": 7.904787935331115e-14,
        "det": 1.580957587066223e-13
      },
      "refined": {
        "R": 7.850726871542292e-12,
        "T": 0.9999999999920628,
        "S": 0.013721333410352688,
        "born": 7.85072685806518e-12,
        "flux": 8.64863736182997e-14,
        "det": 1.7319479184152442e-13
      },
      "strong": {
        "R": 0.0007824100004669615,
        "T": 0.9992175899994441,
        "S": 0.013721333410352688,
        "born": 0.0007850726858065181,
        "flux": 8.892886427247504e-14,
        "det": 1.780797731498751e-13
      },
      "mech": {
        "R": 3.140290743029244e-11,
        "T": 0.9999999999685163,
        "S": 0.013721333410352914,
        "born": 3.1402907432261234e-11,
        "flux": 8.08242361927114e-14,
        "det": 1.616484723854228e-13
      },
      "p": {
        "R": 2.4876883495992484e-11,
        "T": 0.9999999999750395,
        "S": 0.010869821973912107,
        "born": 2.487688353920274e-11,
        "flux": 8.359979375427429e-14,
        "det": 1.674216321134736e-13
      },
      "mechanicalTheory": 0.01372133341035293,
      "shuffleMean": 0.1666191732209961,
      "shuffleMax": 0.48622954033398263,
      "powerS": [
        0.00043614331806209283,
        0.0009041328898052958,
        0.010105406608227856
      ],
      "primeShuffleMean": 0.10699217137408144,
      "maxFlux": 8.903988657493755e-14,
      "maxDet": 1.7830181775480014e-13
    },
    {
      "m": 3,
      "N": 5116,
      "P": 1189,
      "h": 43,
      "l": 33,
      "q": 0.006450351837372948,
      "weak": {
        "R": 2.418463683410445e-14,
        "T": 0.9999999999999476,
        "S": 0.00011513355684955353,
        "born": 2.4184636442450103e-14,
        "flux": 2.8199664825478976e-14,
        "det": 5.684341886080802e-14
      },
      "refined": {
        "R": 6.046159424890715e-15,
        "T": 0.9999999999999618,
        "S": 0.00011513355684955353,
        "born": 6.046159110612526e-15,
        "flux": 3.219646771412954e-14,
        "det": 6.417089082333405e-14
      },
      "strong": {
        "R": 6.075204600428658e-7,
        "T": 0.9999993924795079,
        "S": 0.00011513355684955353,
        "born": 6.046159110612527e-7,
        "flux": 3.2085445411667024e-14,
        "det": 6.417089082333405e-14
      },
      "mech": {
        "R": 2.4184636611343904e-14,
        "T": 0.9999999999999512,
        "S": 0.00011513355684955834,
        "born": 2.4184636442451113e-14,
        "flux": 2.4646951146678475e-14,
        "det": 4.951594689828198e-14
      },
      "p": {
        "R": 4.474706574987991e-12,
        "T": 0.9999999999954954,
        "S": 0.021302320891778206,
        "born": 4.47470659506567e-12,
        "flux": 2.986499936241671e-14,
        "det": 5.995204332975845e-14
      },
      "mechanicalTheory": 0.00011513355684955538,
      "shuffleMean": 0.17675851043228707,
      "shuffleMax": 0.7624908106644628,
      "powerS": [
        0.006677408584226483,
        0.008531880767496145,
        0.06288175555787248
      ],
      "primeShuffleMean": 0.1409538375956543,
      "maxFlux": 3.6415315207705135e-14,
      "maxDet": 7.30526750203353e-14
    },
    {
      "m": 3,
      "N": 5116,
      "P": 1189,
      "h": 142,
      "l": 10,
      "q": 0.001954652071931196,
      "weak": {
        "R": 1.8747878662676287e-17,
        "T": 0.9999999999997611,
        "S": 9.718255653074768e-7,
        "born": 1.8747875911713903e-17,
        "flux": 2.389199948993337e-13,
        "det": 4.778399897986674e-13
      },
      "refined": {
        "R": 4.6869692154521446e-18,
        "T": 0.9999999999997609,
        "S": 9.718255653074768e-7,
        "born": 4.686968977928476e-18,
        "flux": 2.391420395042587e-13,
        "det": 4.782840790085174e-13
      },
      "strong": {
        "R": 4.744892964997761e-10,
        "T": 0.9999999995252709,
        "S": 9.718255653074768e-7,
        "born": 4.686968977928475e-10,
        "flux": 2.398081733190338e-13,
        "det": 4.798383912429927e-13
      },
      "mech": {
        "R": 1.874786543827245e-17,
        "T": 0.9999999999997615,
        "S": 9.718255653066205e-7,
        "born": 1.8747875911697383e-17,
        "flux": 2.384759056894836e-13,
        "det": 4.769518113789672e-13
      },
      "p": {
        "R": 1.0690689437723676e-12,
        "T": 0.9999999999986895,
        "S": 0.05541686624574802,
        "born": 1.0690689449629951e-12,
        "flux": 2.4147350785597155e-13,
        "det": 4.829470157119431e-13
      },
      "mechanicalTheory": 9.718255653072598e-7,
      "shuffleMean": 0.25179081911543655,
      "shuffleMax": 0.587164611036008,
      "powerS": [
        0.05823578098922327,
        0.0628504823468802,
        0.4540762026263391
      ],
      "primeShuffleMean": 0.0878724765670421,
      "maxFlux": 2.4713564528155985e-13,
      "maxDet": 4.942712905631197e-13
    },
    {
      "m": 3,
      "N": 5116,
      "P": 1189,
      "h": 469,
      "l": 3,
      "q": 0.0005863956215793589,
      "weak": {
        "R": 1.42763375941385e-20,
        "T": 1.0000000000002565,
        "S": 8.222550084874808e-9,
        "born": 1.427636869250099e-20,
        "flux": 2.5646151868841116e-13,
        "det": 5.127009927718973e-13
      },
      "refined": {
        "R": 3.568982789981155e-21,
        "T": 1.0000000000002538,
        "S": 8.222550084874808e-9,
        "born": 3.569092173125248e-21,
        "flux": 2.537969834293108e-13,
        "det": 5.077049891610841e-13
      },
      "strong": {
        "R": 3.9941471105900983e-13,
        "T": 0.9999999999998552,
        "S": 8.222550084874808e-9,
        "born": 3.569092173125248e-13,
        "flux": 2.546851618490109e-13,
        "det": 5.093703236980218e-13
      },
      "mech": {
        "R": 1.4276659409485578e-20,
        "T": 1.000000000000257,
        "S": 8.2225500848295e-9,
        "born": 1.4276368692422326e-20,
        "flux": 2.569056078982612e-13,
        "det": 5.138112157965224e-13
      },
      "p": {
        "R": 2.6706681730279115e-13,
        "T": 0.9999999999999909,
        "S": 0.15381854660183847,
        "born": 2.670668175158858e-13,
        "flux": 2.580158309228864e-13,
        "det": 5.159206395433102e-13
      },
      "mechanicalTheory": 8.22255008483935e-9,
      "shuffleMean": 0.17379069637920916,
      "shuffleMax": 0.6206630534587599,
      "powerS": [
        0.474611971568083,
        0.36913574682659445,
        2.595912447212478
      ],
      "primeShuffleMean": 0.10058427077177622,
      "maxFlux": 2.6001423236721166e-13,
      "maxDet": 5.203615316418109e-13
    }
  ]
}
```
