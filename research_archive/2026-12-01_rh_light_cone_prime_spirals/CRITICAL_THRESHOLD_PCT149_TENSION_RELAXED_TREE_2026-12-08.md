# PCT149 — tension-relaxed branching geometry and independent wave spectrum
2026-12-08. OPEN / physical identification pending. Manager handoff: audit scope, compare other geometry lanes; do not promote as new fundamental physics. Preflight: AGENTS, leading state/log/protocol/continuity, BOARD, latest unrelated CI run 47952896652 passed. PCT148 (8ee20b48de8d35beb12db7186d996c6005e58c62) found imposed golden hierarchy not unique. This run does not prescribe lengths or a geometric ratio, but does prescribe balanced binary topology and terminal placements. No changes to Cathedral gates or schedules; historical archive not exhaustively inspected.
Hypothesis: local force equilibrium in a branching geometry might select a robust scale hierarchy, with a distinctive wave spectrum rather than simply a material-dependent ratio. Physical model: fixed root and terminal positions, nodes confined to parallel planes separated by h, static tension weights T_i=2^{a(D-depth_i)} (terminal load-count scaling), energy U=sum T_i L_i with L_i=sqrt(dx_i^2+dy_i^2+h^2). Tensions in reference force units, lengths in terminal radius units. This is convex in the free planar coordinates and strictly convex for positive h and fixed root: each edge Hessian positive definite and the connected graph has no free translation. Thus zero projected force is the unique minimum for each chosen topology and loads. Coordinate weighted-average updates are a majorization-minimization step: sqrt(z) <= sqrt(z0)+(z-z0)/(2 sqrt(z0)); minimize the tangent quadratic at one node, guaranteeing descent. Plane supports carry vertical reaction. No golden scale or zeta amplitudes in dynamics. Tension exponent and h are investigator-selected controls, not derived physical constants.
Wave model: ideal scalar lossless metric graph with each edge tension T and line mass T/c^2, c=1 in reference units, scalar junction displacement continuous and force balanced. Root fixed, leaves free. Linear finite element stiffness T/l, lumped mass T*l/2 per endpoint, normal modes from M^{-1/2} K M^{-1/2}. Can be realized as scalar transmission-line analog, not full vector mechanics of a curved string. Positive stiffness and mass imply conserved energy and stable frequencies; no amplitude-dependent threshold is possible here. Test regular, power-law angular and random terminals, shuffled connectivity, varied plane separation and tension exponents, depth and discretization. Equal length and pre-relaxation controls use identical topology and tension. Diagnostic: ratio of mean adjacent depth lengths, and CV of first eleven log-frequency gaps (zero for equally log-spaced nondegenerate modes; symmetry degeneracies increase CV). Compare phi only after construction. No claim this diagnostic uniquely captures prime statistics; no zeta frequency comparison, no fitted constants, no RH proof. Exact binary symmetry can yield degeneracies. Finite element spectra particularly high modes not converged; refinement included for one baseline. There are no laboratory measurements, independent CI or rigorous eigenvalue enclosures. The result is a controlled model test, not an identification of physical arithmetic.
Falsifiable prediction: altering plane spacing or load scaling at fixed topology and terminal radius shifts equilibrium ratios and the small-signal spectrum; the limiting geometry as h dominates radius has L_i/h -> 1 for all edges (all equilibrium projected nodes stay in convex hull by force balance). Thus no universal nonunit scale ratio follows from this physical minimization family. This is a narrow obstruction, not a falsification of RH-as-physics.
## Executed code
Save as pct149.js and run node pct149.js. Executed in JS sandbox. Asserts equilibrium, energy descent, eigensolver off-diagonal convergence and trace invariants.
~~~js
function experiment(){
 const phi=(1+Math.sqrt(5))/2;
 const sum=a=>a.reduce((s,x)=>s+x,0),avg=a=>sum(a)/a.length,cv=a=>Math.sqrt(avg(a.map(x=>(x-avg(a))**2)))/avg(a);
 function calc(D,a,h,kind,seed,shuffle=false,sub=1){
  let N=2**(D+1), first=2**D, x=Array(N).fill(0),y=x.slice(),state=seed>>>0,rand=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296};
  let angles=Array.from({length:first},(_,i)=>2*Math.PI*(kind==="random"?rand():kind==="power"?((i+.5)/first)**2:(i+.5)/first)).sort((u,v)=>u-v);
  if(shuffle)for(let i=angles.length-1;i>0;i--){let j=Math.floor(rand()*(i+1));[angles[i],angles[j]]=[angles[j],angles[i]]}
  for(let i=first;i<N;i++){x[i]=Math.cos(angles[i-first]);y[i]=Math.sin(angles[i-first])}
  for(let i=first-1;i>=2;i--){let d=Math.floor(Math.log2(i));x[i]=(x[2*i]+x[2*i+1])*.5*d/(d+1);y[i]=(y[2*i]+y[2*i+1])*.5*d/(d+1)}
  let w=Array.from({length:N},(_,i)=>i<2?0:2**(a*(D-Math.floor(Math.log2(i)))));
  const length=i=>Math.hypot(x[i]-x[i>>1],y[i]-y[i>>1],h),energy=()=>sum(w.slice(2).map((v,j)=>v*length(j+2)));
  let initial=energy(), L0=w.slice(2).map((v,j)=>length(j+2)),last=initial,iterations=0,grad=Infinity;
  for(let t=0;t<20000;t++){
   for(let i=2;i<first;i++){let j=i>>1, c=w[i]/length(i),b=w[2*i]/length(2*i),d=w[2*i+1]/length(2*i+1),z=c+b+d;x[i]=(c*x[j]+b*x[2*i]+d*x[2*i+1])/z;y[i]=(c*y[j]+b*y[2*i]+d*y[2*i+1])/z}
   iterations=t+1;
   if(t%20===0){grad=0;for(let i=2;i<first;i++){let j=i>>1,c=w[i]/length(i),b=w[2*i]/length(2*i),d=w[2*i+1]/length(2*i+1);grad=Math.max(grad,Math.hypot(c*(x[i]-x[j])+b*(x[i]-x[2*i])+d*(x[i]-x[2*i+1]),c*(y[i]-y[j])+b*(y[i]-y[2*i])+d*(y[i]-y[2*i+1])))}let e=energy();if(e>last+1e-10)throw Error("energy ascent");last=e;if(grad<1e-8)break}
  }
  let L=w.slice(2).map((v,j)=>length(j+2)),levels=Array.from({length:D},(_,j)=>avg(L.slice(2**(j+1)-2,2**(j+2)-2))),ratios=levels.slice(1).map((v,i)=>levels[i]/v);
  function modes(lens,parts){
   let n=N-2+(N-2)*(parts-1),K=Array.from({length:n},()=>new Float64Array(n)),M=new Float64Array(n),next=N-2;
   for(let i=2;i<N;i++){let u=(i>>1)-2,ell=lens[i-2]/parts,k=w[i]/ell,m=w[i]*ell/2;
    for(let j=1;j<=parts;j++){let v=j===parts?i-2:next++;if(u>=0){K[u][u]+=k;M[u]+=m;K[u][v]-=k;K[v][u]-=k}K[v][v]+=k;M[v]+=m;u=v}}
   for(let i=0;i<n;i++)for(let j=0;j<n;j++)K[i][j]/=Math.sqrt(M[i]*M[j]);
   let trace=sum(K.map((r,i)=>r[i])),fro=sum(K.map(r=>sum(Array.from(r,v=>v*v)))),scale=Math.max(...K.map((r,i)=>r[i])),off=0;
   for(let sweep=0;sweep<80;sweep++){
    off=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let v=K[p][q];off=Math.max(off,Math.abs(v));if(Math.abs(v)<scale*1e-13)continue;
     let tau=(K[q][q]-K[p][p])/(2*v),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;
     let pp=K[p][p],qq=K[q][q];K[p][p]=pp-t*v;K[q][q]=qq+t*v;K[p][q]=K[q][p]=0;
     for(let r=0;r<n;r++)if(r!==p&&r!==q){let rp=K[r][p],rq=K[r][q];K[r][p]=K[p][r]=c*rp-s*rq;K[r][q]=K[q][r]=s*rp+c*rq}
    }if(off<scale*1e-11)break;
   }
   let eig=K.map((r,i)=>r[i]).sort((u,v)=>u-v);if(eig[0]<=0||off/scale>1e-10)throw Error("eigen stability");
   let traceErr=Math.abs(sum(eig)-trace)/trace,froErr=Math.abs(sum(eig.map(v=>v*v))-fro)/fro;
   let f=eig.map(Math.sqrt),low=f.slice(0,Math.min(12,f.length)),gaps=low.slice(1).map((v,i)=>Math.log(v/low[i]));
   return {n,first12:low,logGapCV:cv(gaps),span:Math.log(low.at(-1)/low[0]),traceErr,froErr,off:off/scale}
  }
  let relaxed=modes(L,sub),unrelaxed=modes(L0,sub),equal=modes(L.map(()=>avg(L)),sub);
  if(grad>1e-7||energy()>initial+1e-9)throw Error("geometry equilibrium");
  return {D,a,h,kind,seed,shuffle,sub,iterations,grad,initial,final:energy(),levels,ratios,goldenDeviation:avg(ratios.map(r=>Math.abs(Math.log(r/phi)))),relaxed,unrelaxed,equal}
 }
 let rows=[];
 for(let a of [0,.3,.7,1])for(let kind of ["regular","power","random"])for(let seed of(kind==="random"?[149,150,151]:[149]))rows.push(calc(4,a,.04,kind,seed));
 for(let h of [.015,.12,.3])rows.push(calc(4,.7,h,"regular",149));
 rows.push(calc(4,.7,.04,"regular",149,true));
 rows.push(calc(5,.7,.04,"regular",149));
 rows.push(calc(4,.7,.04,"regular",149,false,2));
 rows.push(calc(4,.7,.04,"regular",149,false,4));
 const all=rows.flatMap(r=>[r.relaxed,r.unrelaxed,r.equal]),maxTrace=Math.max(...all.map(r=>r.traceErr)),maxFro=Math.max(...all.map(r=>r.froErr));
 if(maxTrace>1e-10||maxFro>1e-10)throw Error("eigen invariant");
 return {rows,maxTrace,maxFro,maxGrad:Math.max(...rows.map(r=>r.grad))}
}
console.log(JSON.stringify(experiment(),null,2));
~~~
## Complete measurements
~~~json
{
  "rows": [
    {
      "D": 4,
      "a": 0,
      "h": 0.04,
      "kind": "regular",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 141,
      "grad": 1.3006079440190961e-9,
      "initial": 9.73421393225243,
      "final": 8.43939767945695,
      "levels": [
        0.41292563767964763,
        0.5616026679789072,
        0.23724589491065312,
        0.21682303580605
      ],
      "ratios": [
        0.7352629558646547,
        2.367175491868498,
        1.0941913714503635
      ],
      "goldenDeviation": 0.5201402525544401,
      "relaxed": {
        "n": 30,
        "first12": [
          0.624869417414838,
          0.6248694174148396,
          0.9806153409708691,
          0.9806153409708697,
          2.3196613979633667,
          2.319661397963367,
          2.4429877663892703,
          2.4429877663892707,
          2.9004441853972436,
          2.9004441853972445,
          4.312626759375169,
          4.312626759375171
        ],
        "logGapCV": 1.530488147579831,
        "span": 1.931759758615153,
        "traceErr": 1.8907903862600367e-16,
        "froErr": 1.5849834506222265e-16,
        "off": 9.548799458963962e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.7500856044165294,
          0.7500856044165295,
          0.9812891663327352,
          0.981289166332737,
          1.7756042907187033,
          1.775604290718704,
          1.7756042907187042,
          1.7756042907187048,
          3.5395161215480995,
          3.5395161215480995,
          4.014038000691588,
          4.014038000691589
        ],
        "logGapCV": 1.6061249204198846,
        "span": 1.6773656571107247,
        "traceErr": 1.9601504828907378e-16,
        "froErr": 5.622579329774799e-16,
        "off": 9.536434151441773e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.7483472601660569,
          0.7483472601660569,
          1.2022325655115482,
          1.2022325655115482,
          2.153509940158506,
          2.153509940158506,
          2.1535099401585067,
          2.1535099401585067,
          3.9146803472126095,
          3.9146803472126095,
          5.027184223640334,
          5.027184223640334
        ],
        "logGapCV": 1.4086209499724816,
        "span": 1.9047481880542898,
        "traceErr": 1.4994753502366526e-16,
        "froErr": 7.886605471803029e-16,
        "off": 7.175910336853845e-14
      }
    },
    {
      "D": 4,
      "a": 0,
      "h": 0.04,
      "kind": "power",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 141,
      "grad": 1.380784107685597e-9,
      "initial": 9.83883829214928,
      "final": 8.140227695810474,
      "levels": [
        0.41113424182923153,
        0.47055600182930957,
        0.2421704533340131,
        0.21864822363516673
      ],
      "ratios": [
        0.8737201103182766,
        1.9430776766986357,
        1.1075802460581397
      ],
      "goldenDeviation": 0.39276749654837745,
      "relaxed": {
        "n": 30,
        "first12": [
          0.6848793072978372,
          0.6995901765456192,
          0.763660170674906,
          1.4981673083370284,
          1.8481719974650024,
          2.0181704784238153,
          2.6326375825327224,
          3.0558420867746263,
          3.18444211230669,
          3.2287709018587663,
          3.8016914212996804,
          4.15794231708589
        ],
        "logGapCV": 1.084554028007863,
        "span": 1.8035329665545123,
        "traceErr": 4.566753880190419e-16,
        "froErr": 1.0167443600841326e-15,
        "off": 9.325017265933878e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.7362465117075282,
          0.790597015462566,
          0.8673099654692196,
          1.1852268984211265,
          1.3434023635661811,
          1.604384206369587,
          1.9695528430762426,
          2.3256692271475305,
          3.1183212558953466,
          3.2832874656611897,
          3.555176378707289,
          3.5766048265182095
        ],
        "logGapCV": 0.6500886014080324,
        "span": 1.580604259887985,
        "traceErr": 1.8291949980835696e-16,
        "froErr": 0,
        "off": 9.45960134972378e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.7758505495029154,
          0.7758505495029154,
          1.2464170662901313,
          1.2464170662901313,
          2.232655826201883,
          2.232655826201883,
          2.2326558262018854,
          2.2326558262018854,
          4.058552840614674,
          4.058552840614674,
          5.2119435053430285,
          5.2119435053430285
        ],
        "logGapCV": 1.4086209499724809,
        "span": 1.9047481880542871,
        "traceErr": 1.395049226471199e-16,
        "froErr": 0,
        "off": 7.175910343569322e-14
      }
    },
    {
      "D": 4,
      "a": 0,
      "h": 0.04,
      "kind": "random",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 181,
      "grad": 2.626292291574548e-9,
      "initial": 9.74924551346913,
      "final": 7.677221117992528,
      "levels": [
        0.7362519134741514,
        0.23687497365210103,
        0.327815835516789,
        0.16466816951884428
      ],
      "ratios": [
        3.1081878432437815,
        0.7225855129258072,
        1.9907662572229812
      ],
      "goldenDeviation": 0.5554223905850357,
      "relaxed": {
        "n": 30,
        "first12": [
          0.5155364326113095,
          0.6436096397135487,
          0.9314319191634971,
          1.6515555547719503,
          1.6524696799818492,
          2.119354316927961,
          2.326977332566008,
          2.4459449808481377,
          3.5603536997988168,
          3.8291086776274676,
          4.111281866693519,
          6.149812590220495
        ],
        "logGapCV": 0.782229993340528,
        "span": 2.478968911922929,
        "traceErr": 1.8109503518268545e-16,
        "froErr": 0,
        "off": 9.074438586702498e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.7117475058799928,
          0.7877514208370057,
          0.9282680983027782,
          1.1333308215416202,
          1.4392587512891444,
          1.7704296568319233,
          1.9153154759693651,
          1.9735260151342529,
          2.5915668851543843,
          3.1052437793527354,
          3.203011425143917,
          3.6468151706241203
        ],
        "logGapCV": 0.5222169580382332,
        "span": 1.6338862877405194,
        "traceErr": 1.6668564028301398e-16,
        "froErr": 2.8989596032196567e-16,
        "off": 9.780917450022661e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.8226414263452709,
          0.8226414263452709,
          1.3215874035159758,
          1.3215874035159758,
          2.367305371609963,
          2.367305371609963,
          2.3673053716099646,
          2.3673053716099646,
          4.303320658650071,
          4.303320658650071,
          5.526271318636539,
          5.526271318636539
        ],
        "logGapCV": 1.4086209499724809,
        "span": 1.904748188054287,
        "traceErr": 2.4817299438866573e-16,
        "froErr": 1.8002766543983235e-16,
        "off": 7.175910343003944e-14
      }
    },
    {
      "D": 4,
      "a": 0,
      "h": 0.04,
      "kind": "random",
      "seed": 150,
      "shuffle": false,
      "sub": 1,
      "iterations": 181,
      "grad": 7.213292096343511e-9,
      "initial": 10.098197067564035,
      "final": 8.574636106209546,
      "levels": [
        0.5372885947912671,
        0.3962921528122753,
        0.2594654263626913,
        0.23994793090477382
      ],
      "ratios": [
        1.3557891343000734,
        1.5273408807010844,
        1.0813405449437414
      ],
      "goldenDeviation": 0.21250734993373355,
      "relaxed": {
        "n": 30,
        "first12": [
          0.5872098640462369,
          0.6100830080009874,
          0.9027964174655468,
          1.2903132652847535,
          1.4841731523968713,
          2.2096676535675654,
          2.3000205944687737,
          2.7121752342575776,
          2.9965723508865802,
          3.351573596385945,
          3.8720946103321356,
          4.128362955407484
        ],
        "logGapCV": 0.7432549324772427,
        "span": 1.9502539529371845,
        "traceErr": 1.6963615291447512e-16,
        "froErr": 6.976178951038508e-16,
        "off": 9.985860771744511e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.7233354903714846,
          0.754252170357657,
          0.9152150946013972,
          1.0576811364489895,
          1.3747736162640836,
          1.7940863751136722,
          1.8304329986595067,
          1.8872053902145725,
          3.0995117089336337,
          3.223155857152819,
          3.319293148562285,
          3.6418788533409936
        ],
        "logGapCV": 0.9639375330824317,
        "span": 1.6163818560195797,
        "traceErr": 1.9900279942228787e-16,
        "froErr": 4.28785132192258e-16,
        "off": 9.839142453206895e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.7365443912307588,
          0.7365443912307588,
          1.1832710563889917,
          1.1832710563889917,
          2.119544965704113,
          2.119544965704113,
          2.1195449657041143,
          2.1195449657041143,
          3.8529383438390847,
          3.8529383438390847,
          4.947895904348484,
          4.947895904348484
        ],
        "logGapCV": 1.4086209499724807,
        "span": 1.9047481880542891,
        "traceErr": 3.095835093564801e-16,
        "froErr": 5.602938321614493e-16,
        "off": 7.175910338210574e-14
      }
    },
    {
      "D": 4,
      "a": 0,
      "h": 0.04,
      "kind": "random",
      "seed": 151,
      "shuffle": false,
      "sub": 1,
      "iterations": 361,
      "grad": 4.429207080110015e-9,
      "initial": 10.38487127024981,
      "final": 8.492187302946405,
      "levels": [
        0.3674592703109202,
        0.5133498963857096,
        0.19851633558582135,
        0.25723365575594714
      ],
      "ratios": [
        0.7158066513659656,
        2.5859327640257663,
        0.7717354675166052
      ],
      "goldenDeviation": 0.6749189132990837,
      "relaxed": {
        "n": 30,
        "first12": [
          0.6358851670842652,
          0.7324154369627179,
          0.7744714742203955,
          1.3918715007169398,
          1.5362951571681351,
          2.218113611240732,
          2.269898569894031,
          2.4094091604687065,
          3.299465500493826,
          3.359814530008908,
          3.525380492979267,
          3.9117300381220645
        ],
        "logGapCV": 1.0451261668495166,
        "span": 1.8167170279743268,
        "traceErr": 0,
        "froErr": 2.007844307291899e-16,
        "off": 9.52060475982084e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.7175974013469754,
          0.7600503280888754,
          0.8672815766142687,
          1.1219512773207971,
          1.3969008172682083,
          1.722395070682683,
          1.767480621136624,
          1.7723530179843747,
          2.2936666035301574,
          2.5015814198086512,
          3.4785114408638216,
          3.6205253339590677
        ],
        "logGapCV": 0.7267525322551567,
        "span": 1.6184657247424616,
        "traceErr": 0,
        "froErr": 0,
        "off": 9.111325878614501e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.7436953408554865,
          0.7436953408554865,
          1.1947591782420433,
          1.1947591782420433,
          2.1401231677209362,
          2.1401231677209362,
          2.1401231677209362,
          2.1401231677209362,
          3.890345685924674,
          3.890345685924674,
          4.995933951724404,
          4.995933951724404
        ],
        "logGapCV": 1.4086209499724818,
        "span": 1.9047481880542942,
        "traceErr": 7.591464398754634e-16,
        "froErr": 4.0428959954468017e-16,
        "off": 7.175910337267842e-14
      }
    },
    {
      "D": 4,
      "a": 0.3,
      "h": 0.04,
      "kind": "regular",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 181,
      "grad": 2.781842201038387e-9,
      "initial": 11.435890368132167,
      "final": 10.62950878314548,
      "levels": [
        0.24137922804962691,
        0.5753755272840241,
        0.2561614626758006,
        0.23232817162504535
      ],
      "ratios": [
        0.41951597974460647,
        2.2461439799483913,
        1.102584593525833
      ],
      "goldenDeviation": 0.6871411305327692,
      "relaxed": {
        "n": 30,
        "first12": [
          0.835318459949326,
          0.8353184599493264,
          1.0755878936583756,
          1.075587893658377,
          2.4679603506119077,
          2.4679603506119077,
          2.498381862677285,
          2.4983818626772853,
          3.34754238820628,
          3.34754238820628,
          4.073101505624294,
          4.073101505624296
        ],
        "logGapCV": 1.687377026629415,
        "span": 1.5843469876236187,
        "traceErr": 1.9253816450717584e-16,
        "froErr": 0,
        "off": 8.952534242030503e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.8996167166798169,
          0.8996167166798175,
          1.1242595592515463,
          1.1242595592515472,
          1.9123441993752892,
          1.9123441993752894,
          1.9123441993752903,
          1.9123441993752903,
          3.580235005607612,
          3.580235005607612,
          4.02752115070775,
          4.027521150707751
        ],
        "logGapCV": 1.617996427621047,
        "span": 1.4989375643497003,
        "traceErr": 0,
        "froErr": 6.799951180778172e-16,
        "off": 8.775073479414578e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.9058984750896686,
          0.9058984750896686,
          1.362748411892627,
          1.362748411892627,
          2.2912567473034358,
          2.2912567473034358,
          2.2912567473034384,
          2.2912567473034384,
          3.858483208755718,
          3.858483208755718,
          4.961686850751304,
          4.961686850751304
        ],
        "logGapCV": 1.390975021029475,
        "span": 1.7005738114144149,
        "traceErr": 0,
        "froErr": 4.2139853335362335e-16,
        "off": 9.888335532251562e-14
      }
    },
    {
      "D": 4,
      "a": 0.3,
      "h": 0.04,
      "kind": "power",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 141,
      "grad": 1.7534328476902593e-9,
      "initial": 11.48367283361813,
      "final": 10.171111704268474,
      "levels": [
        0.3727533503383186,
        0.39011913779076457,
        0.26130332243959736,
        0.24006811530335614
      ],
      "ratios": [
        0.9554859380885848,
        1.4929742727666395,
        1.0884549250091287
      ],
      "goldenDeviation": 0.3345470767494401,
      "relaxed": {
        "n": 30,
        "first12": [
          0.8455049839487686,
          0.8871236163868313,
          0.9452256529015737,
          1.5139654293084204,
          2.0039536523499253,
          2.052010129974317,
          2.7984378818002273,
          3.114470780448005,
          3.2202445804705264,
          3.264995490420087,
          3.74055032031368,
          4.19000607078738
        ],
        "logGapCV": 0.9606300262434404,
        "span": 1.6005233987928928,
        "traceErr": 0,
        "froErr": 3.2989870163273335e-16,
        "off": 8.55381614316091e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.8637681007921045,
          0.9621371786143419,
          0.9941500976805646,
          1.3605446811913364,
          1.4465364241071859,
          1.727518567411108,
          2.1217709993831733,
          2.5069025452233666,
          3.1683534869207333,
          3.28328746566119,
          3.5766048265182095,
          3.577064410315632
        ],
        "logGapCV": 0.7244801832304274,
        "span": 1.4209934149778303,
        "traceErr": 1.8150909416729125e-16,
        "froErr": 6.997822206494189e-16,
        "off": 8.910191894756059e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.9403532278508986,
          0.9403532278508986,
          1.4145788994126232,
          1.4145788994126232,
          2.37840192627399,
          2.37840192627399,
          2.3784019262739906,
          2.3784019262739906,
          4.005235950532746,
          4.005235950532746,
          5.150398608660337,
          5.150398608660337
        ],
        "logGapCV": 1.3909750210294765,
        "span": 1.7005738114144153,
        "traceErr": 5.714355288341102e-16,
        "froErr": 7.259004259026571e-16,
        "off": 9.888335532246082e-14
      }
    },
    {
      "D": 4,
      "a": 0.3,
      "h": 0.04,
      "kind": "random",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 281,
      "grad": 5.498111048276739e-9,
      "initial": 11.418016926936048,
      "final": 9.924300326425724,
      "levels": [
        0.5463873100711043,
        0.25580344222340934,
        0.3496870508202049,
        0.1806304154829806
      ],
      "ratios": [
        2.1359654323725232,
        0.7315210603978963,
        1.9359256296077845
      ],
      "goldenDeviation": 0.41697391815139456,
      "relaxed": {
        "n": 30,
        "first12": [
          0.7420190308837985,
          0.8063872276026849,
          1.072401210112994,
          1.7433573145031043,
          1.7670290952389207,
          2.177707136374169,
          2.3171322912754384,
          2.4005212319501723,
          3.32825946612905,
          3.631600541528912,
          4.014908240216653,
          4.927212644789503
        ],
        "logGapCV": 0.8100872954655927,
        "span": 1.893153829763266,
        "traceErr": 0,
        "froErr": 2.0144929842196913e-16,
        "off": 9.085779108637443e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.8494378385424104,
          0.9503660948940761,
          1.0624556660001239,
          1.291066085007768,
          1.5452853958952253,
          1.903586197369531,
          2.0574599041488915,
          2.1207612708229795,
          2.5915668851543843,
          3.1422454947675513,
          3.203011425143917,
          3.691868604772805
        ],
        "logGapCV": 0.4912726616413078,
        "span": 1.4693132415518826,
        "traceErr": 0,
        "froErr": 2.9572824960772254e-16,
        "off": 9.666430190271084e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.9926428515715972,
          0.9926428515715972,
          1.4932384883657779,
          1.4932384883657779,
          2.510656209130735,
          2.510656209130735,
          2.510656209130736,
          2.510656209130736,
          4.227952558040545,
          4.227952558040545,
          5.436793547585507,
          5.436793547585507
        ],
        "logGapCV": 1.3909750210294758,
        "span": 1.7005738114144124,
        "traceErr": 1.0256359502528997e-15,
        "froErr": 1.94871261921235e-16,
        "off": 9.888335532275503e-14
      }
    },
    {
      "D": 4,
      "a": 0.3,
      "h": 0.04,
      "kind": "random",
      "seed": 150,
      "shuffle": false,
      "sub": 1,
      "iterations": 201,
      "grad": 6.17267627676029e-9,
      "initial": 11.774103410616508,
      "final": 10.682875639947135,
      "levels": [
        0.3929507455371473,
        0.3917254471554833,
        0.2760584599413845,
        0.25765062228687674
      ],
      "ratios": [
        1.003127951963707,
        1.418994539195279,
        1.0714449570939202
      ],
      "goldenDeviation": 0.34051856353279986,
      "relaxed": {
        "n": 30,
        "first12": [
          0.7484850103305096,
          0.8549731394199728,
          1.0275922339164565,
          1.430986017506921,
          1.4858104547959858,
          2.245902646714458,
          2.357094736430791,
          2.8436214792139833,
          3.00561710530898,
          3.368303053265618,
          3.857100406975803,
          4.089488585009327
        ],
        "logGapCV": 0.747581815535876,
        "span": 1.6981240234980244,
        "traceErr": 1.3959809183341132e-16,
        "froErr": 1.873000701308949e-16,
        "off": 8.65545794088714e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.8589168188912213,
          0.9124896336261383,
          1.0500044488418507,
          1.2110168233286975,
          1.4778644238452565,
          1.9310357646545853,
          1.9709194937268426,
          2.0316261846306767,
          3.166477261591761,
          3.223155857152819,
          3.3192931485622847,
          3.676829575389009
        ],
        "logGapCV": 0.9475896884932019,
        "span": 1.454134048929847,
        "traceErr": 0,
        "froErr": 0,
        "off": 8.822320728329647e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.8920363939024246,
          0.8920363939024246,
          1.3418956015138737,
          1.3418956015138737,
          2.256195879087707,
          2.256195879087707,
          2.2561958790877106,
          2.2561958790877106,
          3.7994406019182274,
          3.7994406019182274,
          4.8857629941138345,
          4.8857629941138345
        ],
        "logGapCV": 1.3909750210294738,
        "span": 1.7005738114144116,
        "traceErr": 3.1750760781729163e-16,
        "froErr": 7.470154605893883e-16,
        "off": 9.888335532258578e-14
      }
    },
    {
      "D": 4,
      "a": 0.3,
      "h": 0.04,
      "kind": "random",
      "seed": 151,
      "shuffle": false,
      "sub": 1,
      "iterations": 341,
      "grad": 5.563098500369171e-9,
      "initial": 11.978787481248586,
      "final": 10.456891264620724,
      "levels": [
        0.32668587089243245,
        0.4227391843697452,
        0.23421295180232743,
        0.272990350348094
      ],
      "ratios": [
        0.7727835104273169,
        1.8049351289783981,
        0.8579532261989447
      ],
      "goldenDeviation": 0.4942328354081691,
      "relaxed": {
        "n": 30,
        "first12": [
          0.8002563902555199,
          0.9003424276467129,
          1.0658474145001104,
          1.4697375094547003,
          1.665234048881152,
          1.7555352243003335,
          2.2775703837207573,
          2.44414900034806,
          2.6779227094813014,
          3.39150503489854,
          3.4849901652573076,
          3.9520086635534155
        ],
        "logGapCV": 0.6075350738281227,
        "span": 1.5970470869179696,
        "traceErr": 2.711907524044016e-16,
        "froErr": 6.684014985478161e-16,
        "off": 2.687791266262829e-12
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.8314007522598547,
          0.9226936426368432,
          1.000381330584393,
          1.2896978935103234,
          1.4920736639510632,
          1.7723530179843747,
          1.8539185059742311,
          1.9052305892479382,
          2.4717250828689505,
          2.5257505000506764,
          3.478511440863821,
          3.6205253339590686
        ],
        "logGapCV": 0.7512448731287714,
        "span": 1.4712624825400267,
        "traceErr": 1.7730757908996304e-16,
        "froErr": 1.552119688005623e-16,
        "off": 8.823902218220461e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.9021977346148143,
          0.9021977346148143,
          1.3571813661986403,
          1.3571813661986403,
          2.281896596231107,
          2.281896596231107,
          2.2818965962311077,
          2.2818965962311077,
          3.8427206863816976,
          3.8427206863816976,
          4.9414175646700835,
          4.9414175646700835
        ],
        "logGapCV": 1.3909750210294767,
        "span": 1.7005738114144133,
        "traceErr": 7.759894678196789e-16,
        "froErr": 5.711404793633564e-16,
        "off": 9.88833553225497e-14
      }
    },
    {
      "D": 4,
      "a": 0.7,
      "h": 0.04,
      "kind": "regular",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 161,
      "grad": 3.2018948807508333e-9,
      "initial": 14.998690878838488,
      "final": 14.45344488535435,
      "levels": [
        0.07294759344456551,
        0.3936023969386364,
        0.33931753118162633,
        0.3289564418719517
      ],
      "ratios": [
        0.18533320429940936,
        1.159982496536417,
        1.031496842714841
      ],
      "goldenDeviation": 0.9832731787788589,
      "relaxed": {
        "n": 30,
        "first12": [
          1.1976144414396968,
          1.1976144414396974,
          1.2932226839244756,
          1.2932226839244763,
          2.1286803648245938,
          2.128680364824595,
          2.129327646890501,
          2.129327646890502,
          3.7037071149065426,
          3.703707114906544,
          3.788579928485118,
          3.7885799284851194
        ],
        "logGapCV": 1.9115860878499897,
        "span": 1.1516596471258358,
        "traceErr": 1.751972037355123e-16,
        "froErr": 3.2548892549374024e-16,
        "off": 4.821827301421679e-12
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.1192708429574818,
          1.119270842957482,
          1.3288082389818645,
          1.3288082389818647,
          2.097345751835178,
          2.097345751835178,
          2.097345751835179,
          2.097345751835179,
          3.6426316225974738,
          3.642631622597474,
          4.045167063127849,
          4.045167063127849
        ],
        "logGapCV": 1.6394928422531514,
        "span": 1.2848454105824065,
        "traceErr": 0,
        "froErr": 1.142974989654388e-16,
        "off": 8.16785598454005e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          1.0224312091129888,
          1.0224312091129888,
          1.4247459993508027,
          1.4247459993508027,
          2.218481573696248,
          2.218481573696248,
          2.218481573696249,
          2.218481573696249,
          3.4146086447277577,
          3.4146086447277577,
          4.374691586451581,
          4.374691586451581
        ],
        "logGapCV": 1.3717111039979168,
        "span": 1.4536526932788696,
        "traceErr": 0,
        "froErr": 5.941136315235856e-16,
        "off": 5.5829687992192056e-14
      }
    },
    {
      "D": 4,
      "a": 0.7,
      "h": 0.04,
      "kind": "power",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 221,
      "grad": 9.354478546990502e-9,
      "initial": 14.909733993484469,
      "final": 13.991262930787936,
      "levels": [
        0.23976609784454553,
        0.26307304487389355,
        0.29721170584385526,
        0.33099206052351043
      ],
      "ratios": [
        0.9114050356602653,
        0.8851368896355079,
        0.897942099800742
      ],
      "goldenDeviation": 0.5886886693768916,
      "relaxed": {
        "n": 30,
        "first12": [
          1.1643323013365745,
          1.233463369647304,
          1.3126814138263982,
          1.4784871607633332,
          1.7398883783517254,
          1.9319875636811215,
          2.3048447313888714,
          2.6294043201694306,
          2.852176965470703,
          3.0732397728932597,
          3.2679396483234786,
          3.577046783397686
        ],
        "logGapCV": 0.3844022096785383,
        "span": 1.1223897483246856,
        "traceErr": 2.0521121540081583e-16,
        "froErr": 3.4190727388935077e-16,
        "off": 9.934445826110399e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.0447511349306673,
          1.1770488107546275,
          1.218967182323962,
          1.5859660451385194,
          1.612533026378759,
          1.8939689679546468,
          2.327875243085854,
          2.752687231982953,
          3.237844235631577,
          3.283287465661188,
          3.576604826518209,
          3.60611279018437
        ],
        "logGapCV": 0.7376824565585751,
        "span": 1.2388516941047032,
        "traceErr": 1.7925317955113297e-16,
        "froErr": 6.873709411023308e-16,
        "off": 8.159855568849769e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          1.0771611213896408,
          1.0771611213896408,
          1.501011495616933,
          1.501011495616933,
          2.3372350906405357,
          2.3372350906405357,
          2.3372350906405366,
          2.3372350906405366,
          3.5973898723735593,
          3.5973898723735593,
          4.6088652742556,
          4.6088652742556
        ],
        "logGapCV": 1.3717111039979168,
        "span": 1.4536526932788711,
        "traceErr": 7.136099500890386e-16,
        "froErr": 0,
        "off": 5.582968799216051e-14
      }
    },
    {
      "D": 4,
      "a": 0.7,
      "h": 0.04,
      "kind": "random",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 301,
      "grad": 6.8657053089743865e-9,
      "initial": 14.90742718533873,
      "final": 13.90968880946977,
      "levels": [
        0.17911248223012305,
        0.22826949136885505,
        0.46239454909769956,
        0.2471887675689145
      ],
      "ratios": [
        0.784653617774526,
        0.49366821432971497,
        1.8706131093468363
      ],
      "goldenDeviation": 0.6852941987746083,
      "relaxed": {
        "n": 30,
        "first12": [
          1.2181111415696588,
          1.2299822549835013,
          1.3541147020092077,
          1.515203226447344,
          1.6984791567794808,
          1.773460768606759,
          2.0631336054936487,
          2.1743630907757256,
          2.3310946692204544,
          2.6098809526667877,
          3.120426968683042,
          3.345337795161902
        ],
        "logGapCV": 0.5097463798422861,
        "span": 1.0102662592213376,
        "traceErr": 0,
        "froErr": 1.1259076089775606e-16,
        "off": 7.866658678145233e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.0462359953564762,
          1.1909598994663129,
          1.2565451233513043,
          1.514558587654619,
          1.6875795506983442,
          2.082130429900118,
          2.247956257360425,
          2.318353549491951,
          2.5915668851543843,
          3.190321290116542,
          3.203011425143918,
          3.7086172723327815
        ],
        "logGapCV": 0.5785933742140389,
        "span": 1.2654601471024567,
        "traceErr": 0,
        "froErr": 1.5163482110405438e-16,
        "off": 9.422409764545483e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          1.1109419013977193,
          1.1109419013977193,
          1.5480846196985159,
          1.5480846196985159,
          2.410532968605374,
          2.410532968605374,
          2.4105329686053754,
          2.4105329686053754,
          3.710207382650163,
          3.710207382650163,
          4.753403598954542,
          4.753403598954542
        ],
        "logGapCV": 1.3717111039979168,
        "span": 1.4536526932788696,
        "traceErr": 1.6771795192578624e-16,
        "froErr": 5.114718826655347e-16,
        "off": 5.582968799212969e-14
      }
    },
    {
      "D": 4,
      "a": 0.7,
      "h": 0.04,
      "kind": "random",
      "seed": 150,
      "shuffle": false,
      "sub": 1,
      "iterations": 281,
      "grad": 3.291255342186312e-9,
      "initial": 15.268639537738622,
      "final": 14.481517893036196,
      "levels": [
        0.1345488530562638,
        0.3122665679366923,
        0.33280994453064255,
        0.3566471449471792
      ],
      "ratios": [
        0.4308781882905304,
        0.9382729484753758,
        0.9331630695653906
      ],
      "goldenDeviation": 0.8061516752776687,
      "relaxed": {
        "n": 30,
        "first12": [
          1.1651677800242723,
          1.1998943656583227,
          1.302827362542942,
          1.4624945657770996,
          1.484142060505463,
          2.1920196075930782,
          2.249137716160291,
          2.308102404966907,
          2.475382944639261,
          2.875345755462709,
          3.2889267890228244,
          3.361932046625292
        ],
        "logGapCV": 1.0771263712733714,
        "span": 1.059650728758155,
        "traceErr": 1.1378795648638589e-16,
        "froErr": 8.555616268276854e-16,
        "off": 1.0291754493527978e-13
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.051842707393613,
          1.1475958502000567,
          1.2461514162066856,
          1.4302364600993644,
          1.6164644760634062,
          2.1151825255863814,
          2.1608121933447926,
          2.2266292933359098,
          3.223155857152819,
          3.263424204249315,
          3.3192931485622856,
          3.738686429890225
        ],
        "logGapCV": 0.9327363417245782,
        "span": 1.268190742329124,
        "traceErr": 1.9649182708691657e-16,
        "froErr": 2.1600070140251973e-16,
        "off": 6.199803483167591e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          1.0029019353620539,
          1.0029019353620539,
          1.3975321834980887,
          1.3975321834980887,
          2.176106758082293,
          2.176106758082293,
          2.1761067580822937,
          2.1761067580822937,
          3.349386822094773,
          3.349386822094773,
          4.29113139305545,
          4.29113139305545
        ],
        "logGapCV": 1.371711103997916,
        "span": 1.4536526932788705,
        "traceErr": 8.231998785315261e-16,
        "froErr": 5.134072732639281e-16,
        "off": 6.725776748039981e-14
      }
    },
    {
      "D": 4,
      "a": 0.7,
      "h": 0.04,
      "kind": "random",
      "seed": 151,
      "shuffle": false,
      "sub": 1,
      "iterations": 281,
      "grad": 5.263817568591746e-9,
      "initial": 15.287078511767897,
      "final": 14.145938952444862,
      "levels": [
        0.16833463567198345,
        0.3267709324949924,
        0.28691559336450567,
        0.34527659337715033
      ],
      "ratios": [
        0.515145684430065,
        1.138909630749324,
        0.8309731932830554
      ],
      "goldenDeviation": 0.7206758045652032,
      "relaxed": {
        "n": 30,
        "first12": [
          1.165047603430513,
          1.2209111537744577,
          1.3309374952331223,
          1.4182888549811115,
          1.4948956341561135,
          1.6231444306903264,
          2.0287570806121047,
          2.3044267434097425,
          2.668144843670537,
          3.1991685946671704,
          3.580786584151926,
          3.766624017674783
        ],
        "logGapCV": 0.519008084510763,
        "span": 1.1734171667482662,
        "traceErr": 2.785437078681964e-16,
        "froErr": 0,
        "off": 9.899783601258523e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.9881952368632754,
          1.1648858809311307,
          1.1929149225424627,
          1.531512234426142,
          1.6173729924050404,
          1.7723530179843754,
          2.0311525044803385,
          2.0918755491607843,
          2.5699505067943575,
          2.713051061417014,
          3.4785114408638216,
          3.620525333959069
        ],
        "logGapCV": 0.7052301271485478,
        "span": 1.2984941277819848,
        "traceErr": 3.47210502784509e-16,
        "froErr": 5.844679796693208e-16,
        "off": 9.921358733432938e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          1.0477820980353105,
          1.0477820980353105,
          1.4600721682413254,
          1.4600721682413254,
          2.273488188762103,
          2.273488188762103,
          2.273488188762103,
          2.273488188762103,
          3.499272887851554,
          3.499272887851554,
          4.483160811069412,
          4.483160811069412
        ],
        "logGapCV": 1.3717111039979175,
        "span": 1.4536526932788711,
        "traceErr": 0,
        "froErr": 2.1546761415438528e-16,
        "off": 5.582968799246148e-14
      }
    },
    {
      "D": 4,
      "a": 1,
      "h": 0.04,
      "kind": "regular",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 321,
      "grad": 3.406442517483573e-9,
      "initial": 19.278766554271005,
      "final": 16.94829813424733,
      "levels": [
        0.050393903636107455,
        0.08347813856034497,
        0.15489585120663368,
        0.770500739987372
      ],
      "ratios": [
        0.6036778551270466,
        0.5389307583776645,
        0.20103270920826413
      ],
      "goldenDeviation": 1.3902686273924558,
      "relaxed": {
        "n": 30,
        "first12": [
          1.4761780660003323,
          1.4761780660003323,
          1.5358447935194002,
          1.5358447935194002,
          1.6418986916509875,
          1.6418986916509877,
          1.6427606433189623,
          1.6427606433189623,
          1.8219418929651914,
          1.8219418929651916,
          1.8221616602514714,
          1.8221616602514716
        ],
        "logGapCV": 1.7761251428428146,
        "span": 0.21056716189039562,
        "traceErr": 2.5873325113056283e-16,
        "froErr": 1.8527599673803763e-16,
        "off": 9.058235367611529e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.2954063030535814,
          1.2954063030535825,
          1.4898768778197404,
          1.489876877819741,
          2.236086423365032,
          2.236086423365032,
          2.2360864233650326,
          2.236086423365033,
          3.6928655439318856,
          3.692865543931886,
          4.057778448755184,
          4.057778448755185
        ],
        "logGapCV": 1.659661430493995,
        "span": 1.1418112502716529,
        "traceErr": 0,
        "froErr": 3.4426766442700546e-16,
        "off": 9.633612224068765e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.8359891777240335,
          0.8359891777240335,
          1.1090756243494655,
          1.1090756243494655,
          1.6398517601762619,
          1.6398517601762619,
          1.6398517601762623,
          1.6398517601762623,
          2.38069575912438,
          2.38069575912438,
          3.0300509551589103,
          3.0300509551589103
        ],
        "logGapCV": 1.3610109652976408,
        "span": 1.287719047551411,
        "traceErr": 6.191278311566096e-16,
        "froErr": 2.631580072328887e-16,
        "off": 7.680839970756845e-12
      }
    },
    {
      "D": 4,
      "a": 1,
      "h": 0.04,
      "kind": "power",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 1221,
      "grad": 9.706952954314145e-9,
      "initial": 19.007829346148725,
      "final": 16.89823665670684,
      "levels": [
        0.06104574858775627,
        0.10806595332219124,
        0.17809342080999585,
        0.708934668324234
      ],
      "ratios": [
        0.5648934443372053,
        0.6067936301671949,
        0.2512127404221458
      ],
      "goldenDeviation": 1.2985917637691273,
      "relaxed": {
        "n": 30,
        "first12": [
          1.4200643218728761,
          1.4794952409183137,
          1.508474583543242,
          1.5213024359180718,
          1.5726930212090826,
          1.583826028966032,
          1.6307493062551426,
          1.6417444487573631,
          1.7043031531927881,
          1.7401687954474876,
          1.7831680735831288,
          1.993004134995187
        ],
        "logGapCV": 0.9043402558578549,
        "span": 0.3389409483068945,
        "traceErr": 4.92100681760331e-16,
        "froErr": 8.971824240811272e-16,
        "off": 9.854265949686578e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.1852602421033243,
          1.3223855249903433,
          1.428178288644896,
          1.690444544878437,
          1.8119854868416123,
          2.0186780640359596,
          2.482567760902068,
          2.9374479121298473,
          3.28328746566119,
          3.2900878828371902,
          3.576604826518208,
          3.627097409464224
        ],
        "logGapCV": 0.5912166923452016,
        "span": 1.1184703526340811,
        "traceErr": 0,
        "froErr": 1.6800222455314933e-16,
        "off": 9.421591101677735e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.8786495205471202,
          0.8786495205471202,
          1.1656715081386406,
          1.1656715081386406,
          1.7235330327719407,
          1.7235330327719407,
          1.723533032771942,
          1.723533032771942,
          2.5021821371157995,
          2.5021821371157995,
          3.1846737851702036,
          3.1846737851702036
        ],
        "logGapCV": 1.36101096529764,
        "span": 1.2877190475514124,
        "traceErr": 1.8682243578779077e-16,
        "froErr": 6.469604907264745e-16,
        "off": 7.680839970758346e-12
      }
    },
    {
      "D": 4,
      "a": 1,
      "h": 0.04,
      "kind": "random",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 1701,
      "grad": 9.107683640605184e-9,
      "initial": 19.10696703939094,
      "final": 16.888578407538404,
      "levels": [
        0.057289990914103084,
        0.08098669001044378,
        0.29924781111383614,
        0.6180116584327676
      ],
      "ratios": [
        0.7074000790341617,
        0.2706341934766428,
        0.4842106245579682
      ],
      "goldenDeviation": 1.2740056224702816,
      "relaxed": {
        "n": 30,
        "first12": [
          1.4048845086626298,
          1.4794229525341365,
          1.501055340527481,
          1.544544263118235,
          1.594858910596199,
          1.6046477615519674,
          1.644344554508834,
          1.6755457208849163,
          1.7473138703941056,
          1.752895682973221,
          2.348007247787413,
          2.417113320146209
        ],
        "logGapCV": 1.5820754465361733,
        "span": 0.542618886083471,
        "traceErr": 1.4306255512233084e-16,
        "froErr": 5.68814101131797e-16,
        "off": 9.860482763151814e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.1979660573175308,
          1.3849733429959135,
          1.4121132049975897,
          1.6889154087515437,
          1.793420829128362,
          2.2145356402939935,
          2.3893190357040766,
          2.4652096714883975,
          2.591566885154384,
          3.2030114251439175,
          3.2216517147751165,
          3.726321201802226
        ],
        "logGapCV": 0.7147712820306753,
        "span": 1.1347963074913927,
        "traceErr": 0,
        "froErr": 0,
        "off": 9.480875613830796e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.9201870350932819,
          0.9201870350932819,
          1.2207777775817805,
          1.2207777775817805,
          1.8050117984747616,
          1.8050117984747616,
          1.8050117984747627,
          1.8050117984747627,
          2.620470970703137,
          2.620470970703137,
          3.33522691310444,
          3.33522691310444
        ],
        "logGapCV": 1.3610109652976397,
        "span": 1.287719047551412,
        "traceErr": 1.7033667396535903e-16,
        "froErr": 0,
        "off": 7.680839970789645e-12
      }
    },
    {
      "D": 4,
      "a": 1,
      "h": 0.04,
      "kind": "random",
      "seed": 150,
      "shuffle": false,
      "sub": 1,
      "iterations": 881,
      "grad": 9.909103499041673e-9,
      "initial": 19.456439545518297,
      "final": 16.971065363362598,
      "levels": [
        0.053299021094905,
        0.07985806846097851,
        0.1662790180524124,
        0.7612554776018666
      ],
      "ratios": [
        0.6674218663446487,
        0.48026545619728545,
        0.21842735184806858
      ],
      "goldenDeviation": 1.3675621748864166,
      "relaxed": {
        "n": 30,
        "first12": [
          1.4372399368467739,
          1.4876864411503847,
          1.4928290484165165,
          1.5292943626590767,
          1.5590105273432677,
          1.6133169011801558,
          1.6366130759915376,
          1.679982548215561,
          1.6934440970719133,
          1.7094896133564075,
          1.7154504088224216,
          1.8068376415530512
        ],
        "logGapCV": 0.6971651321687327,
        "span": 0.22885359402710254,
        "traceErr": 0,
        "froErr": 4.3929664987600065e-16,
        "off": 9.220888932550916e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.200638127512875,
          1.3379410873742983,
          1.4040299889708596,
          1.6027471255096604,
          1.7196883356902952,
          2.2520696371307882,
          2.303068186921135,
          2.3725208369916757,
          3.2231558571528187,
          3.3192931485622847,
          3.338805038992812,
          3.794122995632346
        ],
        "logGapCV": 0.918031299311762,
        "span": 1.1506001010658329,
        "traceErr": 3.902495621422811e-16,
        "froErr": 2.1567594588082957e-16,
        "off": 8.04165131179122e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.8399200102771696,
          0.8399200102771696,
          1.1142905131114857,
          1.1142905131114857,
          1.647562365591956,
          1.647562365591956,
          1.6475623655919573,
          1.6475623655919573,
          2.391889823160664,
          2.391889823160664,
          3.0442982962125718,
          3.0442982962125718
        ],
        "logGapCV": 1.3610109652976392,
        "span": 1.2877190475514129,
        "traceErr": 0,
        "froErr": 0,
        "off": 7.680839970762928e-12
      }
    },
    {
      "D": 4,
      "a": 1,
      "h": 0.04,
      "kind": "random",
      "seed": 151,
      "shuffle": false,
      "sub": 1,
      "iterations": 2021,
      "grad": 8.731170488415313e-9,
      "initial": 19.223900010390015,
      "final": 16.983463766198337,
      "levels": [
        0.054252976786190524,
        0.09964339504448222,
        0.22313628208397607,
        0.6844338314727474
      ],
      "ratios": [
        0.5444713797835895,
        0.44655846245113107,
        0.32601585693658225
      ],
      "goldenDeviation": 1.3261898619115906,
      "relaxed": {
        "n": 30,
        "first12": [
          1.3750404572502886,
          1.459218795680758,
          1.475396275242946,
          1.4871769621859219,
          1.5276882762817534,
          1.5931337323608814,
          1.6088801712969492,
          1.6632111283342974,
          1.6664780251896334,
          1.752287662661764,
          1.8862645128362852,
          1.944582043150378
        ],
        "logGapCV": 0.7005343094401109,
        "span": 0.34656391199785835,
        "traceErr": 1.2336608290863275e-16,
        "froErr": 2.702331323581094e-16,
        "off": 9.23712104965163e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.1049887303700907,
          1.3457265468788537,
          1.360959599750338,
          1.709720109461389,
          1.723477085341835,
          1.7723530179843756,
          2.163359872501681,
          2.2319907717266716,
          2.612733149376896,
          2.894360617812229,
          3.4785114408638207,
          3.62052533395907
        ],
        "logGapCV": 0.766511027575494,
        "span": 1.1867839990293954,
        "traceErr": 1.703108742224695e-16,
        "froErr": 1.3659563874986566e-16,
        "off": 8.826478175715492e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.8838874217617446,
          0.8838874217617446,
          1.1726204360849393,
          1.1726204360849393,
          1.7338075455949602,
          1.7338075455949602,
          1.7338075455949609,
          1.7338075455949609,
          2.5170984177814364,
          2.5170984177814364,
          3.203658609377626,
          3.203658609377626
        ],
        "logGapCV": 1.3610109652976403,
        "span": 1.2877190475514115,
        "traceErr": 1.8461478358637226e-16,
        "froErr": 6.317607642241762e-16,
        "off": 7.680839970783297e-12
      }
    },
    {
      "D": 4,
      "a": 0.7,
      "h": 0.015,
      "kind": "regular",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 161,
      "grad": 8.201560371793565e-9,
      "initial": 14.88274921878638,
      "final": 14.260658190193215,
      "levels": [
        0.029226016133324123,
        0.42013748007843443,
        0.33526638974830153,
        0.3261210098547953
      ],
      "ratios": [
        0.06956298240249356,
        1.2531452389064384,
        1.0280429031468354
      ],
      "goldenDeviation": 1.2852815691570316,
      "relaxed": {
        "n": 30,
        "first12": [
          1.2294237588484442,
          1.2294237588484462,
          1.2676376096908897,
          1.2676376096908932,
          2.149972753904999,
          2.1499727539050006,
          2.1500160004985167,
          2.1500160004985185,
          3.729764919333564,
          3.7297649193335647,
          3.7594844051153085,
          3.7594844051153093
        ],
        "logGapCV": 2.034220326294853,
        "span": 1.117736250831926,
        "traceErr": 2.818456160613654e-16,
        "froErr": 6.933296574362852e-16,
        "off": 8.042651969166313e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.1293029789842814,
          1.1293029789842814,
          1.3365160324426226,
          1.336516032442624,
          2.1098539040044595,
          2.10985390400446,
          2.1098539040044604,
          2.1098539040044617,
          3.6723270497668064,
          3.672327049766807,
          4.067990352160706,
          4.067990352160707
        ],
        "logGapCV": 1.6472463209023627,
        "span": 1.281548496894207,
        "traceErr": 1.9137469750045062e-16,
        "froErr": 2.2176429539829259e-16,
        "off": 9.293556094013642e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          1.0286977971794395,
          1.0286977971794395,
          1.4334784169429862,
          1.4334784169429862,
          2.232078879834257,
          2.232078879834257,
          2.232078879834258,
          2.232078879834258,
          3.4355371390791896,
          3.4355371390791896,
          4.401504529802404,
          4.401504529802404
        ],
        "logGapCV": 1.3717111039979162,
        "span": 1.4536526932788696,
        "traceErr": 1.1736480345723672e-15,
        "froErr": 4.638148560851481e-16,
        "off": 5.582968799212339e-14
      }
    },
    {
      "D": 4,
      "a": 0.7,
      "h": 0.12,
      "kind": "regular",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 101,
      "grad": 1.2367329612467236e-9,
      "initial": 16.02012081933013,
      "final": 15.601348124721778,
      "levels": [
        0.18055305302057312,
        0.3573310045177885,
        0.35872258999520684,
        0.3512044454278862
      ],
      "ratios": [
        0.5052823593189908,
        0.996120719697533,
        1.0214067465978711
      ],
      "goldenDeviation": 0.7029931125153746,
      "relaxed": {
        "n": 30,
        "first12": [
          1.0753511735446246,
          1.075351173544626,
          1.2896275461677735,
          1.2896275461677749,
          2.008284748872644,
          2.0082847488726445,
          2.013674299447218,
          2.013674299447218,
          3.4469455405788936,
          3.446945540578895,
          3.669279664426495,
          3.669279664426497
        ],
        "logGapCV": 1.6769491014380202,
        "span": 1.2273480847802916,
        "traceErr": 0,
        "froErr": 1.3673732617873058e-16,
        "off": 8.71540439196641e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.0388864048781057,
          1.0388864048781075,
          1.2629541555852788,
          1.2629541555852801,
          1.990726331464133,
          1.9907263314641332,
          1.9907263314641335,
          1.990726331464134,
          3.3995294771323468,
          3.3995294771323477,
          3.849555043616918,
          3.849555043616919
        ],
        "logGapCV": 1.5835019722786854,
        "span": 1.3098081935989991,
        "traceErr": 0,
        "froErr": 2.9471687048586614e-16,
        "off": 9.773581760847603e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.964609822752251,
          0.964609822752251,
          1.3441725699013545,
          1.3441725699013545,
          2.0930201450313746,
          2.0930201450313746,
          2.093020145031376,
          2.093020145031376,
          3.2215028357914215,
          3.2215028357914215,
          4.127290362609116,
          4.127290362609116
        ],
        "logGapCV": 1.3717111039979166,
        "span": 1.4536526932788698,
        "traceErr": 5.561589027824241e-16,
        "froErr": 1.4997856115038751e-16,
        "off": 5.582968799220787e-14
      }
    },
    {
      "D": 4,
      "a": 0.7,
      "h": 0.3,
      "kind": "regular",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 61,
      "grad": 2.7287283547455703e-11,
      "initial": 20.89211643928749,
      "final": 20.57159879227406,
      "levels": [
        0.35446031063148,
        0.434258423084172,
        0.44570734579067905,
        0.4472437753068127
      ],
      "ratios": [
        0.8162427987327149,
        0.9743129144838374,
        0.9965646709893734
      ],
      "goldenDeviation": 0.5587142995962395,
      "relaxed": {
        "n": 30,
        "first12": [
          0.7898885088406127,
          0.789888508840613,
          1.0393930454554547,
          1.039393045455455,
          1.6028195496499964,
          1.6028195496499968,
          1.606570832872098,
          1.606570832872099,
          2.611226722301427,
          2.611226722301427,
          2.9620320747765243,
          2.9620320747765256
        ],
        "logGapCV": 1.4970797563598433,
        "span": 1.3217390160738272,
        "traceErr": 0,
        "froErr": 3.99160523103113e-16,
        "off": 8.751022636923299e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          0.7798485547332953,
          0.7798485547332961,
          1.008001546386423,
          1.0080015463864238,
          1.5817189174009965,
          1.5817189174009967,
          1.5817189174009973,
          1.5817189174009973,
          2.5782078026274133,
          2.5782078026274133,
          3.083675283776881,
          3.083675283776881
        ],
        "logGapCV": 1.4630640876786574,
        "span": 1.3747776983019622,
        "traceErr": 1.8334287213412245e-16,
        "froErr": 2.0456182194169514e-16,
        "off": 8.480311996439339e-14
      },
      "equal": {
        "n": 30,
        "first12": [
          0.7530418930935449,
          0.7530418930935449,
          1.049355120389344,
          1.049355120389344,
          1.6339579124337458,
          1.6339579124337458,
          1.6339579124337462,
          1.6339579124337462,
          2.514930427671651,
          2.514930427671651,
          3.2220515224881443,
          3.2220515224881443
        ],
        "logGapCV": 1.371711103997917,
        "span": 1.453652693278869,
        "traceErr": 1.8251307178162164e-16,
        "froErr": 4.037935275188414e-16,
        "off": 7.434234003005214e-14
      }
    },
    {
      "D": 4,
      "a": 0.7,
      "h": 0.04,
      "kind": "regular",
      "seed": 149,
      "shuffle": true,
      "sub": 1,
      "iterations": 141,
      "grad": 7.55786469578947e-10,
      "initial": 19.013679042050573,
      "final": 16.85110140851585,
      "levels": [
        0.04410007751907993,
        0.04358658388053873,
        0.14955702198888426,
        0.8793267210225267
      ],
      "ratios": [
        1.011781002153061,
        0.29143789640166995,
        0.17008128880124512
      ],
      "goldenDeviation": 1.4787768199399605,
      "relaxed": {
        "n": 30,
        "first12": [
          1.280281368451212,
          1.2821181702930802,
          1.3325491174396493,
          1.3497206710859986,
          1.395965500283783,
          1.408509543255466,
          1.410847026446585,
          1.4236406024656467,
          1.424938607630039,
          1.4334872227580278,
          1.48623319825386,
          1.5023427800023446
        ],
        "logGapCV": 0.9471745195279785,
        "span": 0.1599458701412864,
        "traceErr": 4.1592458528697066e-16,
        "froErr": 4.2712019953878457e-16,
        "off": 9.337286895143286e-14
      },
      "unrelaxed": {
        "n": 30,
        "first12": [
          1.0197253837528069,
          1.040989829441753,
          1.0993758622082728,
          1.128157509482337,
          1.2498886554282387,
          1.2551675195722598,
          1.2898948212593533,
          1.312798320460112,
          1.4130835473605534,
          1.4389468368785892,
          1.937369742751139,
          1.9373697427511398
        ],
        "logGapCV": 1.3905314674576346,
        "span": 0.6417978910056121,
        "traceErr": 1.4530746301692137e-16,
        "froErr": 6.349375462916292e-16,
        "off": 3.502051859969911e-12
      },
      "equal": {
        "n": 30,
        "first12": [
          0.6385588796942202,
          0.6385588796942202,
          0.8898243726182369,
          0.8898243726182369,
          1.3855515126056714,
          1.3855515126056714,
          1.3855515126056717,
          1.3855515126056717,
          2.1325920524894673,
          2.1325920524894673,
          2.7322113542247544,
          2.7322113542247544
        ],
        "logGapCV": 1.371711103997918,
        "span": 1.4536526932788694,
        "traceErr": 5.076452748488018e-16,
        "froErr": 1.952414920047173e-16,
        "off": 5.582968799230523e-14
      }
    },
    {
      "D": 5,
      "a": 0.7,
      "h": 0.04,
      "kind": "regular",
      "seed": 149,
      "shuffle": false,
      "sub": 1,
      "iterations": 201,
      "grad": 3.6925675692697777e-9,
      "initial": 26.712355778951654,
      "final": 25.24611683008339,
      "levels": [
        0.07306641933079669,
        0.40170559060394817,
        0.34681379831904113,
        0.185735878545476,
        0.16219226114450905
      ],
      "ratios": [
        0.18189047162859812,
        1.1582745339169318,
        1.8672418115174578,
        1.1451586976766432
      ],
      "goldenDeviation": 0.7521904868453864,
      "relaxed": {
        "n": 62,
        "first12": [
          1.1228126382793884,
          1.1228126382793895,
          1.2077621845049378,
          1.2077621845049409,
          1.941938636852244,
          1.9419386368522449,
          1.9424033239097829,
          1.9424033239097838,
          3.5556032472754464,
          3.5556032472754477,
          3.643812419946686,
          3.6438124199466873
        ],
        "logGapCV": 1.9336178894856582,
        "span": 1.1771936801783924,
        "traceErr": 0,
        "froErr": 6.119479973738856e-16,
        "off": 9.635215405688683e-14
      },
      "unrelaxed": {
        "n": 62,
        "first12": [
          1.084273734278264,
          1.0842737342782645,
          1.2529307910104615,
          1.2529307910104646,
          1.7906832931571104,
          1.7906832931571108,
          1.7906832931571137,
          1.7906832931571137,
          2.9841571797422106,
          2.9841571797422115,
          2.984157179742212,
          2.9841571797422124
        ],
        "logGapCV": 1.8418085129503792,
        "span": 1.0124069615946603,
        "traceErr": 2.0293255893800893e-16,
        "froErr": 3.8106321798126677e-16,
        "off": 9.909607436225448e-14
      },
      "equal": {
        "n": 62,
        "first12": [
          1.2333704995010573,
          1.2333704995010573,
          1.6149256413903457,
          1.6149256413903457,
          2.2503801002084383,
          2.2503801002084383,
          2.2503801002084383,
          2.2503801002084383,
          3.5040819826130236,
          3.5040819826130236,
          3.504081982613025,
          3.504081982613025
        ],
        "logGapCV": 1.6799244983253123,
        "span": 1.0441779044062762,
        "traceErr": 1.075337475640108e-15,
        "froErr": 8.847244121671372e-16,
        "off": 9.115803668989876e-14
      }
    },
    {
      "D": 4,
      "a": 0.7,
      "h": 0.04,
      "kind": "regular",
      "seed": 149,
      "shuffle": false,
      "sub": 2,
      "iterations": 161,
      "grad": 3.2018948807508333e-9,
      "initial": 14.998690878838488,
      "final": 14.45344488535435,
      "levels": [
        0.07294759344456551,
        0.3936023969386364,
        0.33931753118162633,
        0.3289564418719517
      ],
      "ratios": [
        0.18533320429940936,
        1.159982496536417,
        1.031496842714841
      ],
      "goldenDeviation": 0.9832731787788589,
      "relaxed": {
        "n": 60,
        "first12": [
          1.2045382213397526,
          1.2045382213397535,
          1.304911284205076,
          1.3049112842050774,
          2.165904447267363,
          2.1659044472673648,
          2.1665216788224617,
          2.1665216788224617,
          3.9200893279210205,
          3.9200893279210214,
          4.104360962691633,
          4.104360962691635
        ],
        "logGapCV": 1.87484366710996,
        "span": 1.2259537831826413,
        "traceErr": 1.1883428733521516e-16,
        "froErr": 1.4593317266903215e-15,
        "off": 2.5029983014546575e-13
      },
      "unrelaxed": {
        "n": 60,
        "first12": [
          1.1228967612201761,
          1.1228967612201801,
          1.3398801125148894,
          1.3398801125148947,
          2.1443274815849094,
          2.1443274815849094,
          2.144327481584912,
          2.144327481584912,
          3.797825299392015,
          3.7978252993920183,
          4.397001833641448,
          4.397001833641448
        ],
        "logGapCV": 1.595410328767208,
        "span": 1.3650111669268397,
        "traceErr": 5.52138066222147e-16,
        "froErr": 4.85719014318911e-16,
        "off": 2.527875466467098e-13
      },
      "equal": {
        "n": 60,
        "first12": [
          1.0259640982860456,
          1.0259640982860456,
          1.4344171482033166,
          1.4344171482033166,
          2.2563117689361705,
          2.2563117689361705,
          2.256311768936171,
          2.256311768936171,
          3.565896151682156,
          3.565896151682156,
          4.735132051859949,
          4.735132051859949
        ],
        "logGapCV": 1.3625342391440876,
        "span": 1.5293768604971423,
        "traceErr": 1.980131579054084e-16,
        "froErr": 4.414564667863731e-16,
        "off": 9.250472796292333e-14
      }
    },
    {
      "D": 4,
      "a": 0.7,
      "h": 0.04,
      "kind": "regular",
      "seed": 149,
      "shuffle": false,
      "sub": 4,
      "iterations": 161,
      "grad": 3.2018948807508333e-9,
      "initial": 14.998690878838488,
      "final": 14.45344488535435,
      "levels": [
        0.07294759344456551,
        0.3936023969386364,
        0.33931753118162633,
        0.3289564418719517
      ],
      "ratios": [
        0.18533320429940936,
        1.159982496536417,
        1.031496842714841
      ],
      "goldenDeviation": 0.9832731787788589,
      "relaxed": {
        "n": 120,
        "first12": [
          1.2062526411182521,
          1.2062526411182606,
          1.3078359850693402,
          1.307835985069348,
          2.1752863141080105,
          2.1752863141080208,
          2.1758952675797927,
          2.1758952675798025,
          3.9703989292412176,
          3.97039892924122,
          4.185246812479266,
          4.185246812479269
        ],
        "logGapCV": 1.8646664507293245,
        "span": 1.244047114508518,
        "traceErr": 8.189427406349398e-16,
        "froErr": 1.8817271998965638e-15,
        "off": 1.4172064957796764e-13
      },
      "unrelaxed": {
        "n": 120,
        "first12": [
          1.1237948739380794,
          1.1237948739380854,
          1.3426522284344427,
          1.3426522284344433,
          2.156103807890872,
          2.156103807890877,
          2.156103807890883,
          2.1561038078908905,
          3.835379726324008,
          3.83537972632401,
          4.486452445789642,
          4.486452445789646
        ],
        "logGapCV": 1.5857772900431415,
        "span": 1.3843510499786822,
        "traceErr": 2.6901527770850797e-15,
        "froErr": 5.550686122691212e-16,
        "off": 9.910612745186762e-14
      },
      "equal": {
        "n": 120,
        "first12": [
          1.026848462728279,
          1.026848462728279,
          1.436841065605623,
          1.436841065605623,
          2.265829199571657,
          2.265829199571657,
          2.2658291995716775,
          2.2658291995716775,
          3.604330606792874,
          3.604330606792874,
          4.827898773025215,
          4.827898773025215
        ],
        "logGapCV": 1.360901004724293,
        "span": 1.5479169696402522,
        "traceErr": 3.960263158108165e-16,
        "froErr": 0,
        "off": 9.595234577853769e-14
      }
    }
  ],
  "maxTrace": 2.6901527770850797e-15,
  "maxFro": 1.8817271998965638e-15,
  "maxGrad": 9.909103499041673e-9
}
~~~
## Resume here
Test a different topology-generation law (allow branch topology to change) or physically independent nonlinear transport feedback; do not treat a prescribed binary hierarchy as evidence of prime emergence. Manager to audit PCT149 and compare prior lanes.