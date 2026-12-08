# P-U143 — prime-marked return test on two locally coupled spiral waveguides
2026-12-08 | spiral physics | scoped executed model test, physical identification pending; P1/G1 OPEN. Manager handoff. No novelty claim and no discovery notification.

Preflight: checked AGENTS, opening RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, shared BOARD, U142 (0e56d660), AS154 conservative branching strings, X156 autonomous return memory, SC21 calibrated local/global metric-graph trace (b60e7db3), P-G1 nonlattice hyperbolic return (cd86b513). Commit searches spiral graph, prime return, metric graph, periodic orbit. SC21 already established exact trace/length weighting and finite-window leakage; AS154 already established finite-network counting/resource obstruction. This is a distinct geometry and prime-label control, not a new graph trace theorem. Full prior archive, historical chat and board tail not retrieved. Latest unrelated Cathedral CI PASS run 48045016213 at 11:20 UTC; not validation of this work. User physics lane supersedes Cathedral gate work. No protected files, schedules, gate or registry changes.

## Hypothesis and physical model
Could a pair of interacting spiral transmission paths produce prime-marked return times without inserting prime delays or zeta data? Build an ideal lossless network of equal-tension, equal-density strings with speed c, identical wave impedance. Two 8-node arms are rotated relative to one another by pi/3; each arm connects consecutive nodes, and one rung joins the two nodes at each radius. All lengths are Euclidean chord lengths in units of inner radius r0. Strings may cross without interacting except at specified joints (ideal isolated channels). Golden geometry r_j/r0=exp(b j pi/4), b=2 log(phi)/pi, giving radius factor phi per quarter turn. Controls: half/double pitch, endpoint-matched power profile r_j=(j+1)^a, and 8 seeded randomized radial and angular increments matched in total log radius and total rotation. Geometry is prescribed, not autonomous or a globally embedded three-dimensional golden tunnel; wave dynamics are autonomous after excitation. Each vertex has continuity and Kirchhoff force balance, conserving total energy sum integral (rho u_t^2+T u_x^2)/2 and allowing local finite-speed transmission. Flux-normalized scattering at degree d is C=2J/d-I, orthogonal. The propagation scale t_phys=r0 t/c is fixed independently of primes. No fitting. Golden chosen as target hypothesis, not derived.

Trace of U(k)^m sums closed directed walks of m edges with amplitude a equal to the product of local scattering coefficients and phase exp(ik L). The logarithmic secular determinant contributes tr(U^m)/m; differentiating with respect to k produces length weights L/m. Group all closed walks by their edge multiplicities, then equal lengths, and sum signed weights A. This is a global spectral trace proxy, not the energy measured at a single port. Compare to an absolute-path-weight control (removing cancellations before summing, not a physical coherent network). Gaussian smoothing F(t)=sum A exp[-(t-L)^2/(2 sigma^2)] with sigma=.025 and .05; F^2 is a squared trace proxy, not probability. Walk enumeration is exhaustive up to total length cutoff, not a fixed arbitrary number of steps. At queried times through log(252), excluded paths are beyond 6 sigma for the widest kernel (explicitly truncated at 6 sigma). Extend cutoff by .2 and check all retained peak weights agree. Test local scattering orthogonality. No independent numerical implementation or hardware measurement.

## Scoped exact physical obstruction
For any fixed finite nondispersive metric graph with E distinct edge lengths L_e, all closed ray travel lengths are integer nonnegative combinations of the L_e. Their rational linear span has dimension at most E. In contrast, {log p: p prime} is rationally independent by clearing denominators, exponentiating, and unique factorization. Thus no fixed finite graph, with one nonzero common calibration scale, can have exact closed-ray lengths at every prime logarithm (at most E distinct prime log lengths can lie in its span). This rules out exact identification of the full prime return-time support with geometric ray support in this class, not an approximate match at finite resolution, a dispersive/infinite graph, normal-mode frequencies, or RH. It is elementary and not asserted as a new theorem in graph theory. A finite graph can still have infinitely many normal frequencies, and a common scale does not affect the dimension argument.

## Discriminating measurement
After constructing all networks and trace peaks, evaluate F(log n)^2 for odd n=11..251 and immediate even neighbors. Subtract linear interpolation in log time between the even neighbors; normalize by the mean even-neighbor interpolated intensity across all odd n. Average this residual for prime labels only. Null: 1000 stratified label permutations within fixed blocks of 20 integers, holding each block's prime count fixed (including final shorter block). Positive score excess would be suggestive only; report one-sided permutation rank and z relative to empirical null. Same permutations reused across models. Prime labels never enter lengths or scattering. Prime-power repetitions not separately tested. Scores at large n are limited by overlap of neighboring log times; the chosen bandwidths are not a precision test of the full explicit formula. Null exchangeability is a modeling choice, not a theorem about primes; multiple comparisons and chosen normalization make any isolated p exploratory. Geometry controls not all matched for total string length, only random and power controls match endpoint extent; no optimized phase or scale search.

## Executed certificate
Executed in V8 tool isolate. 12 geometries, two kernel widths, coherent and absolute controls, 1000 permutations for each of 48 combinations. Each geometry enumerated twice for cutoff cross-check. Source is directly executable with Node.js. The exact output below contains all measurements. No CI or lab validation. No zeta ordinates predicted. Manager: audit whether the finite-rank support argument was already recorded and whether any apparent finite-window selectivity survives independent band and scale controls. Do not count this as a new fundamental law. A physically relevant next step would require a genuinely dynamical or infinite geometry that supplies independent length scales, not another finite prescribed spiral sweep.

~~~javascript
function run(){
const phi=(1+Math.sqrt(5))/2,N=8,step=Math.PI/4,b=2*Math.log(phi)/Math.PI,R=Math.exp(b*step*(N-1)),Tmax=Math.log(252)+.30;
function rng(seed){let x=seed>>>0;return()=>((x=(Math.imul(x,1664525)+1013904223)>>>0)/4294967296)}
function geometry(kind,seed=1){
 let r=[],th=[],u=rng(seed);
 if(kind==="random"){let a=Array.from({length:N-1},()=>.7+.6*u()),d=Array.from({length:N-1},()=>.7+.6*u()),sa=a.reduce((x,y)=>x+y),sd=d.reduce((x,y)=>x+y);r=[1];th=[0];for(let j=0;j<N-1;j++){r.push(r[j]*Math.exp(Math.log(R)*a[j]/sa));th.push(th[j]+(N-1)*step*d[j]/sd);}}
 else for(let j=0;j<N;j++){th.push(j*step);r.push(kind==="power"?Math.pow(j+1,Math.log(R)/Math.log(N)):Math.exp(b*step*j*(kind==="slow"?.5:kind==="fast"?2:1)));}
 let pos=[];for(let j=0;j<N;j++)for(let k=0;k<2;k++)pos.push([r[j]*Math.cos(th[j]+k*Math.PI/3),r[j]*Math.sin(th[j]+k*Math.PI/3)]);
 let arcs=[],adj=Array.from({length:2*N},()=>[]),len=[];
 function edge(v,w){let l=Math.hypot(pos[v][0]-pos[w][0],pos[v][1]-pos[w][1]),i=arcs.length;len.push(l);arcs.push({v,w,l},{v:w,w:v,l});adj[v].push(i);adj[w].push(i+1);}
 for(let j=0;j<N;j++){edge(2*j,2*j+1);if(j<N-1){edge(2*j,2*j+2);edge(2*j+1,2*j+3);}}
 return {arcs,adj,len};
}
function trace(g,cap){
 const {arcs,adj,len}=g,minimum=Math.min(...len);let groups=new Map(),paths=0,maxSteps=0;
 // integer occupancy string gives exact grouping of path lengths, including reversed and rotated cycles.
 let multiplicity=new Uint8Array(len.length);
 for(let s=0;s<arcs.length;s++){
   const v=arcs[s];multiplicity[s>>1]++;
   function visit(i,m,L,a){
    if(L>cap)return;
    const d=adj[arcs[i].w].length;
    for(const j of adj[arcs[i].w]){
      const q=2/d-(j===(i^1)?1:0);if(q===0)continue;
      if(j===s){let key=multiplicity.join(",");let item=groups.get(key);if(!item){let exact=0;for(let k=0;k<len.length;k++)exact+=multiplicity[k]*len[k];item={L:exact,A:0,I:0};groups.set(key,item);}item.A+=a*q*item.L/m;item.I+=Math.abs(a*q)*item.L/m;paths++;maxSteps=Math.max(maxSteps,m);}
      let l=L+arcs[j].l;if(l<=cap){multiplicity[j>>1]++;visit(j,m+1,l,a*q);multiplicity[j>>1]--;}
    }
   }
   visit(s,1,v.l,1);multiplicity[s>>1]--;
 }
 if(maxSteps>Math.floor(cap/minimum+1e-9))throw Error("path length bound");
 // group different occupancy vectors that have the same length, e.g. symmetric arms
 let sorted=[...groups.values()].sort((a,b)=>a.L-b.L),peaks=[];
 for(let x of sorted){let p=peaks[peaks.length-1];if(p&&Math.abs(p.L-x.L)<1e-10){p.A+=x.A;p.I+=x.I}else peaks.push({...x});}
 return {minimum,paths,maxSteps,peaks};
}
function isprime(n){if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true;}
function score(peaks,sigma,mode,seed){
 const vals=Array.from({length:253},(_,n)=>{if(n<10)return 0;let v=0;for(let p of peaks){let d=(Math.log(n)-p.L)/sigma;if(Math.abs(d)<=6)v+=(mode==="coherent"?p.A:p.I)*Math.exp(-d*d/2);}return v*v;});
 let bins=Array.from({length:13},()=>[]),rows=[],normal=0;
 for(let n=11;n<=251;n+=2){
  let x=Math.log(n),lo=Math.log(n-1),hi=Math.log(n+1),f=(x-lo)/(hi-lo),near=vals[n-1]*(1-f)+vals[n+1]*f;
  normal+=near;
  let item={v:vals[n]-near,p:isprime(n)};rows.push(item);bins[Math.floor((n-11)/20)].push(item);
 }
 normal/=rows.length;if(normal<1e-20)throw Error("zero scale");
 const np=rows.filter(x=>x.p).length;
 let raw=rows.filter(x=>x.p).reduce((s,x)=>s+x.v,0)/np/normal;
 let u=rng(seed),nulls=[];
 for(let t=0;t<1000;t++){let sum=0;for(let bin of bins){let z=bin.map(x=>x.v),k=bin.filter(x=>x.p).length;for(let j=0;j<k;j++){let h=j+Math.floor(u()*(z.length-j));[z[j],z[h]]=[z[h],z[j]];sum+=z[j];}}nulls.push(sum/np/normal);}
 let mean=nulls.reduce((s,x)=>s+x,0)/nulls.length,sd=Math.sqrt(nulls.reduce((s,x)=>s+(x-mean)**2,0)/nulls.length);
 return {score:raw,mean,sd,z:(raw-mean)/sd,p:(1+nulls.filter(x=>x>=raw).length)/1001,np};
}
let results=[];
for(let [kind,seed] of [["golden",0],["slow",0],["fast",0],["power",0],...Array.from({length:8},(_,i)=>["random",i+1])]){
 let g=geometry(kind,seed),a=trace(g,Tmax),extended=trace(g,Tmax+.2);
 let old=extended.peaks.filter(x=>x.L<=Tmax-1e-10);
 if(old.length!==a.peaks.filter(x=>x.L<=Tmax-1e-10).length)throw Error("cutoff");
 let discrepancy=Math.max(0,...old.map((x,i)=>Math.abs(x.A-a.peaks[i].A)));
 if(discrepancy>1e-9)throw Error("cutoff amplitudes");
 let orth=0;for(let edges of g.adj){let d=edges.length;for(let i=0;i<d;i++)for(let j=0;j<d;j++){let v=0;for(let k=0;k<d;k++)v+=(2/d-(i===k?1:0))*(2/d-(j===k?1:0));orth=Math.max(orth,Math.abs(v-(i===j?1:0)));}}
 if(orth>1e-12)throw Error("unitarity");
 let scores={};for(let s of [.025,.05])for(let m of ["coherent","absolute"])scores[s+"_"+m]=score(a.peaks,s,m,12345);
 results.push({kind,seed,total:g.len.reduce((x,y)=>x+y),minimum:a.minimum,paths:a.paths,peakCount:a.peaks.length,maxSteps:a.maxSteps,orth,discrepancy,scores});
}
return {N,R,b,Tmax,results};
}
console.log(JSON.stringify(run(),null,2));
~~~

~~~json
{
  "N": 8,
  "R": 5.388361704057053,
  "b": 0.30634896253003313,
  "Tmax": 5.829429087511423,
  "results": [
    {
      "kind": "golden",
      "seed": 0,
      "total": 50.72254549255431,
      "minimum": 0.9050561025715629,
      "paths": 76,
      "peakCount": 16,
      "maxSteps": 6,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": 0.13853158065167048,
          "mean": -0.001636078938143503,
          "sd": 0.11014552658906299,
          "z": 1.272567882967769,
          "p": 0.14985014985014986,
          "np": 50
        },
        "0.025_absolute": {
          "score": 0.13853158065167048,
          "mean": -0.001636078938143503,
          "sd": 0.11014552658906299,
          "z": 1.272567882967769,
          "p": 0.14985014985014986,
          "np": 50
        },
        "0.05_coherent": {
          "score": 0.03894868450634184,
          "mean": -0.00236348005637734,
          "sd": 0.01971390397301372,
          "z": 2.095585157524924,
          "p": 0.016983016983016984,
          "np": 50
        },
        "0.05_absolute": {
          "score": 0.03894868450634184,
          "mean": -0.00236348005637734,
          "sd": 0.01971390397301372,
          "z": 2.095585157524924,
          "p": 0.016983016983016984,
          "np": 50
        }
      }
    },
    {
      "kind": "slow",
      "seed": 0,
      "total": 29.665279190203684,
      "minimum": 0.8228093139156882,
      "paths": 224,
      "peakCount": 37,
      "maxSteps": 6,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": 0.11091717062587272,
          "mean": -0.007475822546756735,
          "sd": 0.09951721055293423,
          "z": 1.1896735500806164,
          "p": 0.17582417582417584,
          "np": 50
        },
        "0.025_absolute": {
          "score": 0.11091667817580249,
          "mean": -0.0074762696575510525,
          "sd": 0.09951715728684916,
          "z": 1.1896737312551706,
          "p": 0.17582417582417584,
          "np": 50
        },
        "0.05_coherent": {
          "score": 0.0017768510326568972,
          "mean": -0.0002924853207714611,
          "sd": 0.021765664320028428,
          "z": 0.0950734295540976,
          "p": 0.4825174825174825,
          "np": 50
        },
        "0.05_absolute": {
          "score": 0.0015961883230779478,
          "mean": -0.00047369591114882923,
          "sd": 0.02150014817364346,
          "z": 0.09627302181871475,
          "p": 0.4825174825174825,
          "np": 50
        }
      }
    },
    {
      "kind": "fast",
      "seed": 0,
      "total": 179.01177338138143,
      "minimum": 0.9999999999999999,
      "paths": 16,
      "peakCount": 4,
      "maxSteps": 4,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": 0.07751931856066507,
          "mean": -0.002421564170353525,
          "sd": 0.041505405430359514,
          "z": 1.9260354621797067,
          "p": 0.03596403596403597,
          "np": 50
        },
        "0.025_absolute": {
          "score": 0.07751931856066507,
          "mean": -0.002421564170353525,
          "sd": 0.041505405430359514,
          "z": 1.9260354621797067,
          "p": 0.03596403596403597,
          "np": 50
        },
        "0.05_coherent": {
          "score": 0.007122567575966955,
          "mean": 0.001783055108966594,
          "sd": 0.007134627814678726,
          "z": 0.7483939745272895,
          "p": 0.2177822177822178,
          "np": 50
        },
        "0.05_absolute": {
          "score": 0.007122567575966955,
          "mean": 0.001783055108966594,
          "sd": 0.007134627814678726,
          "z": 0.7483939745272895,
          "p": 0.2177822177822178,
          "np": 50
        }
      }
    },
    {
      "kind": "power",
      "seed": 0,
      "total": 63.19435399108045,
      "minimum": 0.9999999999999999,
      "paths": 24,
      "peakCount": 6,
      "maxSteps": 4,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": 0.025008453749766388,
          "mean": 0.002513132907868478,
          "sd": 0.016598655609387836,
          "z": 1.3552495678731387,
          "p": 0.0899100899100899,
          "np": 50
        },
        "0.025_absolute": {
          "score": 0.025008453749766388,
          "mean": 0.002513132907868478,
          "sd": 0.016598655609387836,
          "z": 1.3552495678731387,
          "p": 0.0899100899100899,
          "np": 50
        },
        "0.05_coherent": {
          "score": 0.005229578069256121,
          "mean": 0.0006125799608449826,
          "sd": 0.0025958433672993346,
          "z": 1.7786119788940016,
          "p": 0.03896103896103896,
          "np": 50
        },
        "0.05_absolute": {
          "score": 0.005229578069256121,
          "mean": 0.0006125799608449826,
          "sd": 0.0025958433672993346,
          "z": 1.7786119788940016,
          "p": 0.03896103896103896,
          "np": 50
        }
      }
    },
    {
      "kind": "random",
      "seed": 1,
      "total": 50.5634573716183,
      "minimum": 0.8396168253636546,
      "paths": 122,
      "peakCount": 19,
      "maxSteps": 6,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": 0.10798691830477368,
          "mean": -0.043063362307080834,
          "sd": 0.18403756416198577,
          "z": 0.8207578778803192,
          "p": 0.24875124875124874,
          "np": 50
        },
        "0.025_absolute": {
          "score": 0.10798691830477368,
          "mean": -0.043063362307080834,
          "sd": 0.18403756416198577,
          "z": 0.8207578778803192,
          "p": 0.24875124875124874,
          "np": 50
        },
        "0.05_coherent": {
          "score": 0.0393251392083932,
          "mean": -0.005568443497274149,
          "sd": 0.02710318843099644,
          "z": 1.6563948857886037,
          "p": 0.061938061938061936,
          "np": 50
        },
        "0.05_absolute": {
          "score": 0.03932513552956568,
          "mean": -0.005568447043694612,
          "sd": 0.027103188088308222,
          "z": 1.6563949018464914,
          "p": 0.061938061938061936,
          "np": 50
        }
      }
    },
    {
      "kind": "random",
      "seed": 2,
      "total": 51.696912977940535,
      "minimum": 0.8517154253237974,
      "paths": 76,
      "peakCount": 16,
      "maxSteps": 6,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": 0.026612638818520128,
          "mean": -0.011632947657737255,
          "sd": 0.0446607160197412,
          "z": 0.8563585603811599,
          "p": 0.21178821178821178,
          "np": 50
        },
        "0.025_absolute": {
          "score": 0.026612638818520128,
          "mean": -0.011632947657737255,
          "sd": 0.0446607160197412,
          "z": 0.8563585603811599,
          "p": 0.21178821178821178,
          "np": 50
        },
        "0.05_coherent": {
          "score": 0.019115388887468384,
          "mean": -0.0036335417036734924,
          "sd": 0.03150328832829581,
          "z": 0.7221128903775136,
          "p": 0.2547452547452547,
          "np": 50
        },
        "0.05_absolute": {
          "score": 0.019115388887468384,
          "mean": -0.0036335417036734924,
          "sd": 0.03150328832829581,
          "z": 0.7221128903775136,
          "p": 0.2547452547452547,
          "np": 50
        }
      }
    },
    {
      "kind": "random",
      "seed": 3,
      "total": 50.927975699685604,
      "minimum": 0.8203433894004689,
      "paths": 134,
      "peakCount": 20,
      "maxSteps": 6,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": 0.24964876607377337,
          "mean": 0.0406706170758406,
          "sd": 0.15585924848070415,
          "z": 1.3408132724559165,
          "p": 0.12787212787212787,
          "np": 50
        },
        "0.025_absolute": {
          "score": 0.2496462917551698,
          "mean": 0.04067021444724539,
          "sd": 0.1558576253653341,
          "z": 1.3408139436109037,
          "p": 0.12787212787212787,
          "np": 50
        },
        "0.05_coherent": {
          "score": 0.02083980449753293,
          "mean": 0.002310692435171681,
          "sd": 0.024458804058199515,
          "z": 0.7575641073157702,
          "p": 0.3116883116883117,
          "np": 50
        },
        "0.05_absolute": {
          "score": 0.019825446047389512,
          "mean": 0.0022055049685609715,
          "sd": 0.02315399237490265,
          "z": 0.7609893271765675,
          "p": 0.3106893106893107,
          "np": 50
        }
      }
    },
    {
      "kind": "random",
      "seed": 4,
      "total": 52.49163862241644,
      "minimum": 0.7653302668969003,
      "paths": 76,
      "peakCount": 16,
      "maxSteps": 6,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": 0.33596117887985566,
          "mean": 0.07219153974935616,
          "sd": 0.23699605746183497,
          "z": 1.1129705783100465,
          "p": 0.16683316683316685,
          "np": 50
        },
        "0.025_absolute": {
          "score": 0.33596117887985566,
          "mean": 0.07219153974935616,
          "sd": 0.23699605746183497,
          "z": 1.1129705783100465,
          "p": 0.16683316683316685,
          "np": 50
        },
        "0.05_coherent": {
          "score": 0.016311632348735606,
          "mean": -0.0007161353466066628,
          "sd": 0.0383763547261664,
          "z": 0.4437046670233146,
          "p": 0.44255744255744256,
          "np": 50
        },
        "0.05_absolute": {
          "score": 0.016311632348735606,
          "mean": -0.0007161353466066628,
          "sd": 0.0383763547261664,
          "z": 0.4437046670233146,
          "p": 0.44255744255744256,
          "np": 50
        }
      }
    },
    {
      "kind": "random",
      "seed": 5,
      "total": 51.44002624191628,
      "minimum": 0.8042065361958673,
      "paths": 104,
      "peakCount": 18,
      "maxSteps": 6,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": -0.02863227067820254,
          "mean": -0.06346902773230383,
          "sd": 0.05564528061460071,
          "z": 0.6260505234106144,
          "p": 0.3156843156843157,
          "np": 50
        },
        "0.025_absolute": {
          "score": -0.02863227067820254,
          "mean": -0.06346902773230383,
          "sd": 0.05564528061460071,
          "z": 0.6260505234106144,
          "p": 0.3156843156843157,
          "np": 50
        },
        "0.05_coherent": {
          "score": 0.009931612348765828,
          "mean": -0.0022092899360541493,
          "sd": 0.03644768248233161,
          "z": 0.3331049180069379,
          "p": 0.35864135864135865,
          "np": 50
        },
        "0.05_absolute": {
          "score": 0.00992711668863432,
          "mean": -0.0022138622048786497,
          "sd": 0.0364441556615614,
          "z": 0.3331392557495405,
          "p": 0.35864135864135865,
          "np": 50
        }
      }
    },
    {
      "kind": "random",
      "seed": 6,
      "total": 51.121020824212735,
      "minimum": 0.6688557886796177,
      "paths": 104,
      "peakCount": 18,
      "maxSteps": 6,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": -0.024009835110308676,
          "mean": 0.07220421106344857,
          "sd": 0.170790606225131,
          "z": -0.5633450709047241,
          "p": 0.6373626373626373,
          "np": 50
        },
        "0.025_absolute": {
          "score": -0.024009835110308676,
          "mean": 0.07220421106344857,
          "sd": 0.170790606225131,
          "z": -0.5633450709047241,
          "p": 0.6373626373626373,
          "np": 50
        },
        "0.05_coherent": {
          "score": -0.04240293058418876,
          "mean": 0.00043814284237134394,
          "sd": 0.032459713896602044,
          "z": -1.3198228907077583,
          "p": 0.8941058941058941,
          "np": 50
        },
        "0.05_absolute": {
          "score": -0.04240311476030758,
          "mean": 0.00043773946646468446,
          "sd": 0.03245960350883199,
          "z": -1.3198206261242724,
          "p": 0.8941058941058941,
          "np": 50
        }
      }
    },
    {
      "kind": "random",
      "seed": 7,
      "total": 51.89041194993307,
      "minimum": 0.655847667953077,
      "paths": 116,
      "peakCount": 19,
      "maxSteps": 6,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": -0.0037391411115628662,
          "mean": -0.10904951717367263,
          "sd": 0.07613661108640675,
          "z": 1.3831765632777373,
          "p": 0.11588411588411589,
          "np": 50
        },
        "0.025_absolute": {
          "score": -0.0037381242285238615,
          "mean": -0.10885512532936074,
          "sd": 0.07600005461753144,
          "z": 1.383117441557586,
          "p": 0.11588411588411589,
          "np": 50
        },
        "0.05_coherent": {
          "score": -0.03443160992480946,
          "mean": -0.0003381855144366877,
          "sd": 0.017504490858890567,
          "z": -1.9476958618911588,
          "p": 0.977022977022977,
          "np": 50
        },
        "0.05_absolute": {
          "score": -0.031794641397787184,
          "mean": -0.000280311150205833,
          "sd": 0.016065739705760557,
          "z": -1.9615860100286278,
          "p": 0.977022977022977,
          "np": 50
        }
      }
    },
    {
      "kind": "random",
      "seed": 8,
      "total": 47.786584538275186,
      "minimum": 0.986720910040496,
      "paths": 112,
      "peakCount": 22,
      "maxSteps": 4,
      "orth": 5.551115123125783e-17,
      "discrepancy": 0,
      "scores": {
        "0.025_coherent": {
          "score": -0.08446958291823095,
          "mean": 0.008062734271341285,
          "sd": 0.05485376769605916,
          "z": -1.6868908203769566,
          "p": 0.9600399600399601,
          "np": 50
        },
        "0.025_absolute": {
          "score": -0.08446958291823095,
          "mean": 0.008062734271341285,
          "sd": 0.05485376769605916,
          "z": -1.6868908203769566,
          "p": 0.9600399600399601,
          "np": 50
        },
        "0.05_coherent": {
          "score": -0.0020669858978695638,
          "mean": -0.00009663018688456249,
          "sd": 0.009394803568596758,
          "z": -0.20972824994139827,
          "p": 0.5764235764235764,
          "np": 50
        },
        "0.05_absolute": {
          "score": -0.0020669858978695638,
          "mean": -0.00009663018688456249,
          "sd": 0.009394803568596758,
          "z": -0.20972824994139827,
          "p": 0.5764235764235764,
          "np": 50
        }
      }
    }
  ]
}
~~~
