/*
SC7 — 2026-12-01 — conservative branching wave network (Spiral Computation lane).
Manager handoff P-M1 in BOARD.md, previous SC6 in SPIRAL_COMPUTATION.md (commit fd443322a3fb4752d08b1092e001447a26d789d6).
Read AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md latest physics handoff and own SC6. The latter establishes log-coordinate string half gap but not prime frequencies. No old Cathedral queue/gates/workflows modified. Prior full transcripts not retrieved; current instructions and board suffice for this bounded model test.

Model: finite connected metric graph of identical taut strings, tension tau and line mass mu, length ell0 L_e, c=sqrt(tau/mu), dimensionless k=omega ell0/c. On each edge u_tt=c^2 u_xx. At every trivalent junction impose common displacement and sum of outward derivatives zero. Energy E=(1/2)sum_e integral(mu u_t^2+tau u_x^2)dx is conserved: boundary flux sums to common u_t times Kirchhoff sum. Equal impedance yields local incoming-to-outgoing amplitudes S_ji=2/3-delta_(j,reverse i), including negative reflection. This follows by continuity and force balance, is orthogonal, no fitted constants. For directed bonds, U(k)=D(k)S, D_jj=exp(i k L_edge(j)), unitary for real k. This is a bond-return map; K(t)=|tr U(k)^t|^2/(2m) is its eigenphase form factor, NOT the form factor of physical eigenfrequencies. Eigenfrequencies solve det(I-U(k))=0 (with endpoint exceptions handled by direct graph boundary problem). No such root computation in this run.

Predeclared construction: 8-sided prism, trivalent, 16 vertices/24 edges. Lengths with mean one: all equal; two lengths with ratio phi or sqrt2; power family sqrt(1+(j+1)/25); independently uniform random [1,2) before normalization. Eight connected degree-preserving topology controls, exactly 120 accepted double-edge swaps, identical edge-index lengths and local rule. No prime or zeta data used to set geometry, scales or parameters. 96 pseudorandom k samples uniform on [0,200); common k samples across models. Independent uniform edge phases control retains time-reversal reciprocity at each k but is not the spectrum of a fixed physical medium. Report sample standard error of k-average (not certified sampling error; LCG not true randomness), and standard error of 8 topology realizations (not population inference). The same finite k window can leave residual correlations; not an infinite-frequency average.

Exact observable identities: tr U^2=(2/9)sum_e exp(2ik L_e). tr U^3=(48/27)sum_triangles exp(ik perimeter). For independent uniform phases E[K(2)]=(4/81)m/(2m)=2/81, as recorded in the analyticPhaseK2 metadata. K(t) receives signed contributions from closed directed walks with integer numerator product of factors -1 and 2, denominator 3^t. Histograms group identical edge multiplicity vectors, not necessarily distinct real lengths (generic lengths can coincide); two-length family groups by count of odd edges, equal family one group. No phase randomization premise in analytic identity.

Physical prediction: measure two- and three-traversal return traces with identical vertex impedance; at fixed edge lengths two-traversal trace is topology-invariant, three-traversal trace detects triangles. Golden ratio versus irrational sqrt2 is not distinguished by these exact local laws. A finite metric graph, even with irrational/nonlattice edge lengths, cannot generate all log-prime primitive travel lengths up to any single fixed nonzero scale: every return length belongs to the Q-span of its m edge lengths, dimension <=m. The logarithms of arbitrarily many distinct primes are Q-linearly independent by clearing denominators and unique factorization. This excludes exact identification of the prime-log length spectrum with classical closed-walk lengths on any fixed finite such network. Does NOT exclude an infinite/growing network, emergent nonlinear effective lengths, or a different quantum observable. Also ordinary finite compact graph frequency counting is linear at high frequency: Dirichlet/Neumann bracketing by decoupled intervals gives N(k)=k sum L_e/pi+O(m) (for fixed graph), unlike zeta zero density ~ k log k. These are model-specific elementary obstructions, not novel fundamental physics or RH evidence.

Actual local JS execution below, no laboratory or CI claims. Manager: compare candidate infinite/growing network with a fixed local branching law and finite energy normalization; determine whether nonlattice primitive length rank grows without explicitly inserting prime logs and whether measured two-return/three-return identities retain any arithmetic signature. No routine user report warranted for these negative controls.
RESUME HERE: implement an independently generated growing network with a fixed vertex law and controlled total optical length growth; distinguish physical eigenfrequency count from return-map eigenphase correlations. Preserve this finite-network negative control.
*/
function experiment(){
 const rng=(seed)=>()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 const n=16, m=24, B=48, half=8, ks=96, steps=[2,3,4,6,8,10];
 const base=[];for(let i=0;i<half;i++){base.push([i,(i+1)%half],[i+half,(i+1)%half+half],[i,i+half]);}
 const canon=(a,b)=>a<b?[a,b]:[b,a], key=(a,b)=>canon(a,b).join(",");
 function connected(e){let s=new Set([0]);for(let i=0;i<n;i++)for(let [a,b] of e){if(s.has(a)||s.has(b)){s.add(a);s.add(b);}}return s.size===n;}
 function shuffle(seed){let r=rng(seed),e=base.map(x=>canon(...x)),count=0;for(let z=0;z<4000&&count<120;z++){let i=Math.floor(r()*m),j=Math.floor(r()*m);if(i===j)continue;let [a,b]=e[i],[c,d]=e[j];if(new Set([a,b,c,d]).size!==4)continue;if(r()<.5)[c,d]=[d,c];let p=canon(a,d),q=canon(c,b),s=new Set(e.filter((_,k)=>k!==i&&k!==j).map(x=>key(...x)));if(s.has(key(...p))||s.has(key(...q)))continue;let old=[e[i],e[j]];e[i]=p;e[j]=q;if(!connected(e)){[e[i],e[j]]=old;continue;}count++;}if(count!==120)throw Error("swap count");return e;}
 function graph(e){
  let src=[],dst=[],out=Array.from({length:n},()=>[]);
  e.forEach(([a,b],i)=>{src.push(a,b);dst.push(b,a);out[a].push(2*i);out[b].push(2*i+1);});
  if(out.some(x=>x.length!==3)||!connected(e))throw Error("graph");
  let next=dst.map((v,i)=>out[v].map(j=>[j,j===(i^1)?-1:2]));
  let triangles=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++){
   let f=(x,y)=>e.findIndex(z=>key(...z)===key(x,y));
   let ids=[f(a,b),f(b,c),f(c,a)];if(ids.every(x=>x>=0))triangles.push(ids);
  }
  let maxOrth=0;for(let i=0;i<B;i++)for(let j=0;j<B;j++){let v=0;for(let [a,w] of next[i])for(let [b,z] of next[j])if(a===b)v+=w*z/9;maxOrth=Math.max(maxOrth,Math.abs(v-(i===j?1:0)));}
  if(maxOrth>1e-14)throw Error("vertex orthogonality");
  return {next,triangles,maxOrth};
 }
 const norm=a=>{let s=a.reduce((x,y)=>x+y,0)/m;return a.map(v=>v/s);};
 const pow=norm(Array.from({length:m},(_,j)=>Math.sqrt(1+(j+1)/(m+1))));
 const phi=(1+Math.sqrt(5))/2, two=r=>norm(Array.from({length:m},(_,j)=>j%2?r:1));
 const random=rng(7811), rnd=norm(Array.from({length:m},()=>1+random()));
 const kgen=rng(92817), kval=Array.from({length:ks},()=>200*kgen());
 const phasegen=rng(44103), phases=Array.from({length:ks},()=>Array.from({length:m},()=>2*Math.PI*phasegen()));
 function traces(g,phase){
  let cr=phase.map(Math.cos),ci=phase.map(Math.sin),trR=new Float64Array(11),trI=new Float64Array(11);
  let r=new Float64Array(B),im=new Float64Array(B),a=new Float64Array(B),b=new Float64Array(B);
  for(let start=0;start<B;start++){
   r.fill(0);im.fill(0);r[start]=1;
   for(let t=1;t<=10;t++){
    a.fill(0);b.fill(0);
    for(let i=0;i<B;i++){let x=r[i],y=im[i];if(x===0&&y===0)continue;for(let [j,w] of g.next[i]){let c=cr[j>>1],s=ci[j>>1];a[j]+=w*(c*x-s*y)/3;b[j]+=w*(s*x+c*y)/3;}}
    [r,a]=[a,r];[im,b]=[b,im];trR[t]+=r[start];trI[t]+=im[start];
   }
  }
  let e2r=0,e2i=0,e3r=0,e3i=0;for(let p of phase){e2r+=2*Math.cos(2*p)/9;e2i+=2*Math.sin(2*p)/9;}
  for(let ids of g.triangles){let p=ids.reduce((s,i)=>s+phase[i],0);e3r+=48*Math.cos(p)/27;e3i+=48*Math.sin(p)/27;}
  let err=Math.max(Math.abs(e2r-trR[2]),Math.abs(e2i-trI[2]),Math.abs(e3r-trR[3]),Math.abs(e3i-trI[3]),Math.abs(trR[1]),Math.abs(trI[1]));
  if(err>1e-11)throw Error("short orbit trace");
  return {K:steps.map(t=>(trR[t]**2+trI[t]**2)/B),err};
 }
 function stats(v){let mean=v.reduce((s,x)=>s+x,0)/v.length;return {mean,se:Math.sqrt(v.reduce((s,x)=>s+(x-mean)**2,0)/(v.length-1)/v.length)};}
 function run(label,e,l,scramble=false){
  const g=graph(e),raw=kval.map((k,i)=>traces(g,scramble?phases[i]:l.map(v=>v*k)));
  return {label,triangles:g.triangles.length,orth:g.maxOrth,traceError:Math.max(...raw.map(x=>x.err)),K:steps.map((_,i)=>stats(raw.map(x=>x.K[i])))};
 }
 function histogram(g,t,lengthType){
  let map=new Map(),paths=0,nonback=0,vis=new Int16Array(m);
  for(let start=0;start<B;start++){
   function rec(i,j,w,nb){
    if(j===t){if(i===start){paths++;if(nb)nonback++;let id=lengthType==="two"?String(vis.reduce((s,x,k)=>s+(k%2?x:0),0)):lengthType==="equal"?"all":Array.from(vis).join(",");map.set(id,(map.get(id)||0)+w);}return;}
    for(let [k,c] of g.next[i]){vis[k>>1]++;rec(k,j+1,w*c,nb&&k!==(i^1));vis[k>>1]--;}
   }rec(start,0,1,true);
  }
  return {t,paths,nonback,groups:map.size,nonzeroGroups:[...map.values()].filter(x=>x!==0).length,sumNumerator:[...map.values()].reduce((s,x)=>s+x,0)};
 }
 const results=[run("prism equal",base,Array(m).fill(1)),run("prism golden two lengths",base,two(phi)),run("prism sqrt2 two lengths",base,two(Math.sqrt(2))),run("prism power-law lengths",base,pow),run("prism uniform random lengths",base,rnd),run("prism independent edge phase control",base,pow,true)];
 for(let s=0;s<8;s++)results.push(run("degree preserving shuffle "+s,shuffle(7101+s*419),pow));
 const hist=[2,3,4,6,8].map(t=>({t,prism:histogram(graph(base),t,"generic"),two:histogram(graph(base),t,"two"),equal:histogram(graph(base),t,"equal"),shuffle0:histogram(graph(shuffle(7101)),t,"generic")}));
 for(let h of hist){if(h.prism.paths!==h.two.paths||h.prism.sumNumerator!==h.two.sumNumerator||h.prism.sumNumerator!==h.equal.sumNumerator)throw Error("grouping");}
 const nullStats=steps.map((_,i)=>stats(results.slice(6).map(x=>x.K[i].mean)));
 return {n,m,B,ks,steps,results,hist,nullStats,analyticPhaseK2:2/81};
}
console.log(JSON.stringify(experiment(),null,2));
/* Actual local output (analytic metadata corrected algebraically; numeric arrays unchanged):
{
  "n": 16,
  "m": 24,
  "B": 48,
  "ks": 96,
  "steps": [
    2,
    3,
    4,
    6,
    8,
    10
  ],
  "results": [
    {
      "label": "prism equal",
      "triangles": 0,
      "orth": 0,
      "traceError": 8.881784197001252e-15,
      "K": [
        {
          "mean": 0.5925925925925933,
          "se": 9.900148486108232e-17
        },
        {
          "mean": 0,
          "se": 0
        },
        {
          "mean": 10.750393740791539,
          "se": 1.345704338165467e-15
        },
        {
          "mean": 3.945288376320228,
          "se": 4.734546695404711e-16
        },
        {
          "mean": 5.02890999138664,
          "se": 7.99566148153398e-16
        },
        {
          "mean": 30.255886110349778,
          "se": 5.349547578535749e-15
        }
      ]
    },
    {
      "label": "prism golden two lengths",
      "triangles": 0,
      "orth": 0,
      "traceError": 4.440892098500626e-15,
      "K": [
        {
          "mean": 0.28987154785112973,
          "se": 0.02025268805803616
        },
        {
          "mean": 0,
          "se": 0
        },
        {
          "mean": 7.557626934632549,
          "se": 0.20202352161238615
        },
        {
          "mean": 1.345066615654898,
          "se": 0.13353501254381864
        },
        {
          "mean": 1.6332217421995328,
          "se": 0.16302761013178096
        },
        {
          "mean": 10.282910331894252,
          "se": 1.003814747550837
        }
      ]
    },
    {
      "label": "prism sqrt2 two lengths",
      "triangles": 0,
      "orth": 0,
      "traceError": 5.329070518200751e-15,
      "K": [
        {
          "mean": 0.30492847899722253,
          "se": 0.021090841152426983
        },
        {
          "mean": 0,
          "se": 0
        },
        {
          "mean": 7.719434949795628,
          "se": 0.21099108720515067
        },
        {
          "mean": 1.4822340725922933,
          "se": 0.14102966373730616
        },
        {
          "mean": 1.8090243656639655,
          "se": 0.1730953297706593
        },
        {
          "mean": 11.314159501150252,
          "se": 1.062680805272315
        }
      ]
    },
    {
      "label": "prism power-law lengths",
      "triangles": 0,
      "orth": 0,
      "traceError": 3.552713678800501e-15,
      "K": [
        {
          "mean": 0.01883630267960049,
          "se": 0.008607454290951827
        },
        {
          "mean": 0,
          "se": 0
        },
        {
          "mean": 0.5194947667877401,
          "se": 0.13458052082510624
        },
        {
          "mean": 0.7566810801666178,
          "se": 0.08241468377058857
        },
        {
          "mean": 0.5444459843737105,
          "se": 0.06990898447042959
        },
        {
          "mean": 1.3725822203048041,
          "se": 0.3110507021013316
        }
      ]
    },
    {
      "label": "prism uniform random lengths",
      "triangles": 0,
      "orth": 0,
      "traceError": 1.7763568394002505e-15,
      "K": [
        {
          "mean": 0.0317701891444504,
          "se": 0.006679890910828617
        },
        {
          "mean": 0,
          "se": 0
        },
        {
          "mean": 0.7660842922182933,
          "se": 0.1339774025585786
        },
        {
          "mean": 0.5930782735048247,
          "se": 0.061842136050293456
        },
        {
          "mean": 0.42787271005957206,
          "se": 0.05649544815137848
        },
        {
          "mean": 1.1492970571255061,
          "se": 0.2876636610274786
        }
      ]
    },
    {
      "label": "prism independent edge phase control",
      "triangles": 0,
      "orth": 0,
      "traceError": 9.992007221626409e-16,
      "K": [
        {
          "mean": 0.025068123889658882,
          "se": 0.0029211546347757333
        },
        {
          "mean": 0,
          "se": 0
        },
        {
          "mean": 0.49170765589799886,
          "se": 0.04568004256789907
        },
        {
          "mean": 0.4630064362337143,
          "se": 0.041743614447252386
        },
        {
          "mean": 0.43145166092051374,
          "se": 0.04500037322565865
        },
        {
          "mean": 0.8070459706978396,
          "se": 0.07630433733724129
        }
      ]
    },
    {
      "label": "degree preserving shuffle 0",
      "triangles": 3,
      "orth": 0,
      "traceError": 2.498001805406602e-13,
      "K": [
        {
          "mean": 0.01883630267960049,
          "se": 0.008607454290951827
        },
        {
          "mean": 0.19322302796664004,
          "se": 0.016219801373587108
        },
        {
          "mean": 0.2856925456109364,
          "se": 0.06020917767862941
        },
        {
          "mean": 0.3503685872075933,
          "se": 0.06676998337730518
        },
        {
          "mean": 0.3690857734796393,
          "se": 0.07108110465820316
        },
        {
          "mean": 0.3520822754648203,
          "se": 0.07870921633511664
        }
      ]
    },
    {
      "label": "degree preserving shuffle 1",
      "triangles": 1,
      "orth": 0,
      "traceError": 9.975353876257032e-14,
      "K": [
        {
          "mean": 0.01883630267960049,
          "se": 0.008607454290951827
        },
        {
          "mean": 0.06584362139917688,
          "se": 8.126186105124555e-18
        },
        {
          "mean": 0.14523409909740967,
          "se": 0.03558292571362514
        },
        {
          "mean": 0.300804625814925,
          "se": 0.07369036336633374
        },
        {
          "mean": 0.48572137106852065,
          "se": 0.17133059794239253
        },
        {
          "mean": 0.45815688084122597,
          "se": 0.05567341967461538
        }
      ]
    },
    {
      "label": "degree preserving shuffle 2",
      "triangles": 3,
      "orth": 0,
      "traceError": 2.611244553918368e-13,
      "K": [
        {
          "mean": 0.01883630267960049,
          "se": 0.008607454290951827
        },
        {
          "mean": 0.19488313635214752,
          "se": 0.014779222995877821
        },
        {
          "mean": 0.07114310692249937,
          "se": 0.02714651526364417
        },
        {
          "mean": 0.4283036127990501,
          "se": 0.10778994071329646
        },
        {
          "mean": 0.4323847840981195,
          "se": 0.12134368591678338
        },
        {
          "mean": 0.48953669251421433,
          "se": 0.08119469038617903
        }
      ]
    },
    {
      "label": "degree preserving shuffle 3",
      "triangles": 2,
      "orth": 0,
      "traceError": 1.504352198367087e-13,
      "K": [
        {
          "mean": 0.01883630267960049,
          "se": 0.008607454290951827
        },
        {
          "mean": 0.1283881358715996,
          "se": 0.009927363381104002
        },
        {
          "mean": 0.19848974452872456,
          "se": 0.04593419911300327
        },
        {
          "mean": 0.3497871260498134,
          "se": 0.07061679653927432
        },
        {
          "mean": 0.4455866786937257,
          "se": 0.08550988866440769
        },
        {
          "mean": 0.4688926398271771,
          "se": 0.1128284675325814
        }
      ]
    },
    {
      "label": "degree preserving shuffle 4",
      "triangles": 2,
      "orth": 0,
      "traceError": 1.8207657603852567e-13,
      "K": [
        {
          "mean": 0.01883630267960049,
          "se": 0.008607454290951827
        },
        {
          "mean": 0.15421302197283882,
          "se": 0.008950850682246842
        },
        {
          "mean": 0.21712588116622913,
          "se": 0.048105557176646385
        },
        {
          "mean": 0.2792860619074884,
          "se": 0.07219058079134215
        },
        {
          "mean": 0.41265073426682036,
          "se": 0.10707354108495871
        },
        {
          "mean": 0.32309920235603645,
          "se": 0.06152714317012523
        }
      ]
    },
    {
      "label": "degree preserving shuffle 5",
      "triangles": 1,
      "orth": 0,
      "traceError": 1.0075273948473296e-13,
      "K": [
        {
          "mean": 0.01883630267960049,
          "se": 0.008607454290951827
        },
        {
          "mean": 0.06584362139917688,
          "se": 8.244860501053114e-18
        },
        {
          "mean": 0.35726072818031346,
          "se": 0.07877158121276549
        },
        {
          "mean": 0.28528675143250665,
          "se": 0.060784566720518934
        },
        {
          "mean": 0.36624317080597785,
          "se": 0.07176225656699275
        },
        {
          "mean": 0.38408973407302033,
          "se": 0.07155666534734399
        }
      ]
    },
    {
      "label": "degree preserving shuffle 6",
      "triangles": 2,
      "orth": 0,
      "traceError": 2.2448709557920665e-13,
      "K": [
        {
          "mean": 0.01883630267960049,
          "se": 0.008607454290951827
        },
        {
          "mean": 0.14911249506735222,
          "se": 0.00954478854680078
        },
        {
          "mean": 0.08115829047401633,
          "se": 0.027662079366791003
        },
        {
          "mean": 0.4796896950164444,
          "se": 0.14320405043438786
        },
        {
          "mean": 0.3524073740044824,
          "se": 0.08142971662189499
        },
        {
          "mean": 0.5357748295686058,
          "se": 0.06595310966795521
        }
      ]
    },
    {
      "label": "degree preserving shuffle 7",
      "triangles": 0,
      "orth": 0,
      "traceError": 3.552713678800501e-15,
      "K": [
        {
          "mean": 0.01883630267960049,
          "se": 0.008607454290951827
        },
        {
          "mean": 0,
          "se": 0
        },
        {
          "mean": 0.13010492086365671,
          "se": 0.036018544840411636
        },
        {
          "mean": 0.4052156270411331,
          "se": 0.11159946711340198
        },
        {
          "mean": 0.38284842106503675,
          "se": 0.08265799422488004
        },
        {
          "mean": 0.4491856036969975,
          "se": 0.07046309959459744
        }
      ]
    }
  ],
  "hist": [
    {
      "t": 2,
      "prism": {
        "t": 2,
        "paths": 48,
        "nonback": 0,
        "groups": 24,
        "nonzeroGroups": 24,
        "sumNumerator": 48
      },
      "two": {
        "t": 2,
        "paths": 48,
        "nonback": 0,
        "groups": 2,
        "nonzeroGroups": 2,
        "sumNumerator": 48
      },
      "equal": {
        "t": 2,
        "paths": 48,
        "nonback": 0,
        "groups": 1,
        "nonzeroGroups": 1,
        "sumNumerator": 48
      },
      "shuffle0": {
        "t": 2,
        "paths": 48,
        "nonback": 0,
        "groups": 24,
        "nonzeroGroups": 24,
        "sumNumerator": 48
      }
    },
    {
      "t": 3,
      "prism": {
        "t": 3,
        "paths": 0,
        "nonback": 0,
        "groups": 0,
        "nonzeroGroups": 0,
        "sumNumerator": 0
      },
      "two": {
        "t": 3,
        "paths": 0,
        "nonback": 0,
        "groups": 0,
        "nonzeroGroups": 0,
        "sumNumerator": 0
      },
      "equal": {
        "t": 3,
        "paths": 0,
        "nonback": 0,
        "groups": 0,
        "nonzeroGroups": 0,
        "sumNumerator": 0
      },
      "shuffle0": {
        "t": 3,
        "paths": 18,
        "nonback": 18,
        "groups": 3,
        "nonzeroGroups": 3,
        "sumNumerator": 144
      }
    },
    {
      "t": 4,
      "prism": {
        "t": 4,
        "paths": 304,
        "nonback": 64,
        "groups": 80,
        "nonzeroGroups": 80,
        "sumNumerator": 1840
      },
      "two": {
        "t": 4,
        "paths": 304,
        "nonback": 64,
        "groups": 3,
        "nonzeroGroups": 3,
        "sumNumerator": 1840
      },
      "equal": {
        "t": 4,
        "paths": 304,
        "nonback": 64,
        "groups": 1,
        "nonzeroGroups": 1,
        "sumNumerator": 1840
      },
      "shuffle0": {
        "t": 4,
        "paths": 264,
        "nonback": 24,
        "groups": 75,
        "nonzeroGroups": 75,
        "sumNumerator": 1200
      }
    },
    {
      "t": 6,
      "prism": {
        "t": 6,
        "paths": 2256,
        "nonback": 96,
        "groups": 304,
        "nonzeroGroups": 304,
        "sumNumerator": 10032
      },
      "two": {
        "t": 6,
        "paths": 2256,
        "nonback": 96,
        "groups": 4,
        "nonzeroGroups": 4,
        "sumNumerator": 10032
      },
      "equal": {
        "t": 6,
        "paths": 2256,
        "nonback": 96,
        "groups": 1,
        "nonzeroGroups": 1,
        "sumNumerator": 10032
      },
      "shuffle0": {
        "t": 6,
        "paths": 1746,
        "nonback": 66,
        "groups": 252,
        "nonzeroGroups": 251,
        "sumNumerator": 11952
      }
    },
    {
      "t": 8,
      "prism": {
        "t": 8,
        "paths": 17744,
        "nonback": 352,
        "groups": 1218,
        "nonzeroGroups": 1162,
        "sumNumerator": 101936
      },
      "two": {
        "t": 8,
        "paths": 17744,
        "nonback": 352,
        "groups": 5,
        "nonzeroGroups": 5,
        "sumNumerator": 101936
      },
      "equal": {
        "t": 8,
        "paths": 17744,
        "nonback": 352,
        "groups": 1,
        "nonzeroGroups": 1,
        "sumNumerator": 101936
      },
      "shuffle0": {
        "t": 8,
        "paths": 12664,
        "nonback": 232,
        "groups": 896,
        "nonzeroGroups": 845,
        "sumNumerator": 114736
      }
    }
  ],
  "nullStats": [
    {
      "mean": 0.01883630267960049,
      "se": 0
    },
    {
      "mean": 0.11893838250361649,
      "se": 0.02439054831287148
    },
    {
      "mean": 0.1857761646054732,
      "se": 0.03519417122437149
    },
    {
      "mean": 0.3598427609086192,
      "se": 0.025646369241682787
    },
    {
      "mean": 0.4058660384352903,
      "se": 0.016374129433274535
    },
    {
      "mean": 0.4326022322927623,
      "se": 0.025690117275197096
    }
  ],
  "analyticPhaseK2": 0.024691358024691357
}
*/
