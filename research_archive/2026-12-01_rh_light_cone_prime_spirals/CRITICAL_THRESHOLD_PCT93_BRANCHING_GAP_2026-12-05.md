# PCT93 — branching growth is not a mechanical spectral threshold
2026-12-05. Independent RH-as-physics lane; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model. P1/G1 OPEN. Manager handoff: do not infer a universal energy gap from mean logarithmic volume growth; local bottlenecks can dominate. No claim of new fundamental physics.

Preflight: AGENTS.md a45bff80, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL leading excerpt, BOARD 68e3e899 head; PCT92 commit e17829a049f730cb93b6c128dc77694269e2303f actual code and receipt. PCT92 ordinary mixing explains tested recoil sidebands; retire that particular discriminator, not the broader hypothesis. Search branching, radial wave and return probability: PSI50 local contact branching, I91 gyroscopic branching, U38 scale-free radial stability, PSI51 coherent return; no duplicate found in returned excerpts, not exhaustive. External context: Keller et al., Graphs and Discrete Dirichlet Spaces, Example 9.18, https://www.math.uni-potsdam.de/fileadmin/user_upload/Prof-GraphTh/Keller/KellerLenzWojciechowski_GraphsAndDiscreteDirichletSpaces_wu_version.pdf (search excerpt only). Standard graph spectral theory, not a novelty claim.

Hypothesis: equal exponential layer growth might force equal nontrapping/critical energy threshold. Test identical masses m and springs k on a radially symmetric branching tree with fixed end layers. Each layer has N_j vertices and b_j children per vertex, N_(j+1)=b_j N_j. Radial displacement u_j obeys m u_j''=k[(u_(j-1)-u_j)+b_j(u_(j+1)-u_j)]. Conserved physical energy E=sum_j m N_j (u_j')²/2 + sum_edges k N_(j+1)(u_(j+1)-u_j)²/2. No damping or zeta inputs. Mass-normalize x_j=sqrt(N_j)u_j; dimensionless stiffness diagonal 1+b_j, offdiagonal -sqrt(b_j); omega²=(k/m)lambda. Thus for uniform b the infinite radial band starts at (sqrt(b)-1)². This is a frequency threshold, not a decay rate. Physical prediction: with identical microscopic masses/springs and equal average log branching, a long unbranched pipe yields a sub-band mechanical resonance. A sine trial supported on L consecutive b_j=1 layers gives lambda_min <= 2-2cos(pi/(L+1)), tends to zero. Periodic 1/4 blocks retain geometric mean 2 exactly, but by increasing block length one can make the radial threshold arbitrarily small while preserving that mean. A single infinite construction with unbounded sublinear block lengths and equal paired blocks likewise has asymptotic log growth log 2 and no positive bottom (disjoint supported trials). Equal exponential growth alone therefore cannot select a positive universal threshold. Normalization by sqrt(N_j) is fixed by kinetic energy, not a zeta critical-line derivation. No claim on full nonsymmetric tree modes needed.

Executed 25 finite radial spectra via Sturm count bisection and inverse iteration; uniform, paired periodic, randomized balanced, line and smooth power-law effective-area controls (noninteger latter represent effective masses and springs, not literal tree). Fixed boundaries, 256 interior layers, investigator-selected branching. Numerical residual and exact uniform/variational checks in code. No time-domain decay measurement, no laboratory validation, no independent CI replay, no prime/zeta spectrum. Full board tail, registry and auxiliary archive not exhaustively inspected. No Cathedral files or shared board edits. Next: distinguish local spectral gap from measurable return time using finite pulses and an open lead; stop if generic graph mechanics suffices.

## Executed JavaScript (V8)
```javascript
function experiment(){
 const N=256; let seed=931205;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 function run(name,b){
  const n=b.length,d=b.map(x=>1+x),a=b.slice(0,-1).map(Math.sqrt);
  function count(l){let p=d[0]-l,c=p<0?1:0;for(let j=1;j<n;j++){if(Math.abs(p)<1e-14)p=-1e-14;p=d[j]-l-a[j-1]**2/p;if(p<0)c++}return c}
  let lo=0,hi=10;for(let i=0;i<65;i++){let m=(lo+hi)/2;if(count(m)>0)hi=m;else lo=m}
  let gap=(lo+hi)/2,run=0,longest=0,begin=0;for(let i=0;i<n;i++){run=b[i]===1?run+1:0;if(run>longest){longest=run;begin=i-run+1}}
  const upper=longest?2-2*Math.cos(Math.PI/(longest+1)):null;
  if(gap<0||(upper!==null&&gap>upper+1e-10))throw Error("gap bound");
  // Inverse iteration using positive definite shifted tridiagonal system
  let v=Array(n).fill(1/Math.sqrt(n)),shift=gap-1e-7;
  for(let iter=0;iter<8;iter++){let p=Array(n),y=v.slice();p[0]=d[0]-shift;for(let i=1;i<n;i++){let m=-a[i-1]/p[i-1];p[i]=d[i]-shift+m*a[i-1];y[i]-=m*y[i-1]}y[n-1]/=p[n-1];for(let i=n-2;i>=0;i--)y[i]=(y[i]+a[i]*y[i+1])/p[i];let norm=Math.hypot(...y);v=y.map(x=>x/norm)}
  let resid=0;for(let i=0;i<n;i++)resid+=(d[i]*v[i]-(i?a[i-1]*v[i-1]:0)-(i<n-1?a[i]*v[i+1]:0)-gap*v[i])**2;resid=Math.sqrt(resid);
  if(resid>1e-6)throw Error("eigen residual "+name+" "+resid);
  return {name,growth:Math.exp(b.reduce((s,x)=>s+Math.log(x),0)/n),gap,omega:Math.sqrt(gap),belowUniform:count((Math.sqrt(2)-1)**2),longest,upper,pipeWeight:longest?v.slice(begin,begin+longest).reduce((s,x)=>s+x*x,0):null,resid};
 }
 const rows=[run("uniform binary",Array(N).fill(2))];
 for(const m of [1,2,4,8,16,32,64,128])rows.push(run("periodic block "+m,Array.from({length:N},(_,i)=>Math.floor(i/m)%2?4:1)));
 for(let k=0;k<12;k++){let b=Array.from({length:N},(_,i)=>i<N/2?1:4);for(let i=N-1;i>0;i--){let j=Math.floor(rand()*(i+1));[b[i],b[j]]=[b[j],b[i]]}rows.push(run("random balanced "+k,b))}
 for(const d of [1,2,3])rows.push(run("power law area "+d,Array.from({length:N},(_,i)=>((i+2)/(i+1))**d)));
 rows.push(run("line",Array(N).fill(1)));
 const exact=3-2*Math.sqrt(2)*Math.cos(Math.PI/(N+1));if(Math.abs(rows[0].gap-exact)>1e-10)throw Error("uniform");if(rows.slice(0,21).some(r=>Math.abs(r.growth-2)>1e-12))throw Error("growth");
 return {N,seed:931205,uniformExact:exact,rows};
}
console.log(JSON.stringify(experiment(),null,2));
```
## Numerical receipt
```json
{
  "N": 256,
  "seed": 931205,
  "uniformExact": 0.17178419646371834,
  "rows": [
    {
      "name": "uniform binary",
      "growth": 2.0000000000000027,
      "gap": 0.17178419646371812,
      "omega": 0.4144685711410675,
      "belowUniform": 0,
      "longest": 0,
      "upper": null,
      "pipeWeight": null,
      "resid": 4.065519949660836e-16
    },
    {
      "name": "periodic block 1",
      "growth": 2.0000000000000018,
      "gap": 0.14607669668496603,
      "omega": 0.38219981251299173,
      "belowUniform": 12,
      "longest": 1,
      "upper": 1.9999999999999998,
      "pipeWeight": 7.508441494542446e-7,
      "resid": 3.3456383517678403e-16
    },
    {
      "name": "periodic block 2",
      "growth": 2.0000000000000018,
      "gap": 0.12545286030767155,
      "omega": 0.3541932527698284,
      "belowUniform": 17,
      "longest": 2,
      "upper": 0.9999999999999998,
      "pipeWeight": 0.00000200788380075795,
      "resid": 3.4500093630440676e-16
    },
    {
      "name": "periodic block 4",
      "growth": 2.0000000000000018,
      "gap": 0.0773675301733493,
      "omega": 0.27815019355260084,
      "belowUniform": 31,
      "longest": 4,
      "upper": 0.3819660112501051,
      "pipeWeight": 0.0000017230283091276764,
      "resid": 2.835084936847815e-16
    },
    {
      "name": "periodic block 8",
      "growth": 2.0000000000000018,
      "gap": 0.028982017075104394,
      "omega": 0.17024105578591903,
      "belowUniform": 16,
      "longest": 8,
      "upper": 0.12061475842818314,
      "pipeWeight": 6.921462852877502e-8,
      "resid": 2.3887021311197303e-16
    },
    {
      "name": "periodic block 16",
      "growth": 2.0000000000000018,
      "gap": 0.00836618626145158,
      "omega": 0.09146685881482747,
      "belowUniform": 16,
      "longest": 16,
      "upper": 0.03405380063219643,
      "pipeWeight": 8.50454926379782e-12,
      "resid": 1.3302840598079452e-11
    },
    {
      "name": "periodic block 32",
      "growth": 2.0000000000000018,
      "gap": 0.002242601028507152,
      "omega": 0.04735610867150247,
      "belowUniform": 16,
      "longest": 32,
      "upper": 0.009056154853830822,
      "pipeWeight": 1.813890615705512e-20,
      "resid": 3.250806383031406e-13
    },
    {
      "name": "periodic block 64",
      "growth": 2.0000000000000018,
      "gap": 0.0005809882238018149,
      "omega": 0.024103697305637883,
      "belowUniform": 17,
      "longest": 64,
      "upper": 0.0023355463353467165,
      "pipeWeight": 2.948580764393066e-39,
      "resid": 1.542850971723412e-16
    },
    {
      "name": "periodic block 128",
      "growth": 2.0000000000000018,
      "gap": 0.0005900072544083867,
      "omega": 0.02429006493215666,
      "belowUniform": 17,
      "longest": 128,
      "upper": 0.0005930603097212828,
      "pipeWeight": 0.9999986479904356,
      "resid": 1.880349766657336e-16
    },
    {
      "name": "random balanced 0",
      "growth": 2.0000000000000018,
      "gap": 0.03359489319682318,
      "omega": 0.1832890973212078,
      "belowUniform": 16,
      "longest": 7,
      "upper": 0.15224093497742652,
      "pipeWeight": 0.9022700557879065,
      "resid": 3.101204659003557e-16
    },
    {
      "name": "random balanced 1",
      "growth": 2.0000000000000018,
      "gap": 0.032598185169347094,
      "omega": 0.1805496750740557,
      "belowUniform": 17,
      "longest": 7,
      "upper": 0.15224093497742652,
      "pipeWeight": 0.8416165970197954,
      "resid": 1.3730757735338815e-16
    },
    {
      "name": "random balanced 2",
      "growth": 2.0000000000000018,
      "gap": 0.041426065791033806,
      "omega": 0.20353394260180244,
      "belowUniform": 19,
      "longest": 5,
      "upper": 0.2679491924311226,
      "pipeWeight": 3.878460037636366e-15,
      "resid": 2.4575579978906406e-16
    },
    {
      "name": "random balanced 3",
      "growth": 2.0000000000000018,
      "gap": 0.023687899655608136,
      "omega": 0.15390873807425015,
      "belowUniform": 18,
      "longest": 8,
      "upper": 0.12061475842818314,
      "pipeWeight": 0.8474728310105858,
      "resid": 2.0627124184620541e-16
    },
    {
      "name": "random balanced 4",
      "growth": 2.0000000000000018,
      "gap": 0.02834435624541387,
      "omega": 0.16835782204998337,
      "belowUniform": 17,
      "longest": 7,
      "upper": 0.15224093497742652,
      "pipeWeight": 0.8226581700430163,
      "resid": 2.0445476376444595e-16
    },
    {
      "name": "random balanced 5",
      "growth": 2.0000000000000018,
      "gap": 0.027059572367269635,
      "omega": 0.16449794031315296,
      "belowUniform": 17,
      "longest": 8,
      "upper": 0.12061475842818314,
      "pipeWeight": 3.1480985350386747e-57,
      "resid": 2.340420502738738e-16
    },
    {
      "name": "random balanced 6",
      "growth": 2.0000000000000018,
      "gap": 0.04531875220806392,
      "omega": 0.21288201475949986,
      "belowUniform": 18,
      "longest": 6,
      "upper": 0.1980622641951617,
      "pipeWeight": 0.8396728947444729,
      "resid": 2.69450407415414e-16
    },
    {
      "name": "random balanced 7",
      "growth": 2.0000000000000018,
      "gap": 0.0331749922188006,
      "omega": 0.1821400346403849,
      "belowUniform": 20,
      "longest": 6,
      "upper": 0.1980622641951617,
      "pipeWeight": 0.0000032835961627246033,
      "resid": 1.920174224588468e-16
    },
    {
      "name": "random balanced 8",
      "growth": 2.0000000000000018,
      "gap": 0.017801207761736326,
      "omega": 0.1334211668429576,
      "belowUniform": 19,
      "longest": 8,
      "upper": 0.12061475842818314,
      "pipeWeight": 0.699417386730407,
      "resid": 2.4537403796662443e-16
    },
    {
      "name": "random balanced 9",
      "growth": 2.0000000000000018,
      "gap": 0.0392754221767615,
      "omega": 0.19818027696206678,
      "belowUniform": 17,
      "longest": 6,
      "upper": 0.1980622641951617,
      "pipeWeight": 0.6963225832857597,
      "resid": 3.0362971039093493e-16
    },
    {
      "name": "random balanced 10",
      "growth": 2.0000000000000018,
      "gap": 0.03428542066727369,
      "omega": 0.1851632270924054,
      "belowUniform": 19,
      "longest": 7,
      "upper": 0.15224093497742652,
      "pipeWeight": 0.8634222659019944,
      "resid": 2.285827772560806e-16
    },
    {
      "name": "random balanced 11",
      "growth": 2.0000000000000018,
      "gap": 0.03601310491980947,
      "omega": 0.18977119096377476,
      "belowUniform": 19,
      "longest": 6,
      "upper": 0.1980622641951617,
      "pipeWeight": 0.7859036177960323,
      "resid": 3.7063410576085064e-16
    },
    {
      "name": "power law area 1",
      "growth": 1.0219127113098234,
      "gap": 0.00010978511129411381,
      "omega": 0.0104778390565094,
      "belowUniform": 34,
      "longest": 0,
      "upper": null,
      "pipeWeight": null,
      "resid": 2.2511876109610105e-16
    },
    {
      "name": "power law area 2",
      "growth": 1.0443055895365942,
      "gap": 0.00015096793253621663,
      "omega": 0.012286900851566135,
      "belowUniform": 33,
      "longest": 0,
      "upper": null,
      "pipeWeight": null,
      "resid": 2.2669996451923145e-16
    },
    {
      "name": "power law area 3",
      "growth": 1.0671891564393445,
      "gap": 0.00022410048211107806,
      "omega": 0.01496998604244767,
      "belowUniform": 33,
      "longest": 0,
      "upper": null,
      "pipeWeight": null,
      "resid": 2.4894683103517435e-16
    },
    {
      "name": "line",
      "growth": 1,
      "gap": 0.00014942666053496814,
      "omega": 0.01222401981898623,
      "belowUniform": 34,
      "longest": 256,
      "upper": 0.0001494266605348571,
      "pipeWeight": 0.9999999999999997,
      "resid": 1.8916981261890324e-16
    }
  ]
}
```
