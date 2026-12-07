# AS140 — independent high-frequency wave counting
2026-12-07 | Arithmetic Spectrum lane | numerical certificate, physical identification pending | manager handoff.

Hypothesis: a spatially growing local restoring force creates a logarithmically increasing propagation length and thus a high-frequency mode count k log k without arithmetic inputs. Test whether this also produces nontrivial spectral correlations. Continue AS139, change direction from threshold scattering to autonomous normal modes.

Physical system: string/waveguide on x>=0, fixed end, u_tt=c² u_xx - Ω0² V(x/L0)u, V=exp(2a x/L0). Dimensionless x in L0, k=ωL0/c, Ω0=c/L0 is a chosen unit/normalization; positive conserved energy integral (u_t²+c²u_x²+Ω0²Vu²)/2, zero boundary flux, local wave speed c. No time-dependent drive, primes or zeta input. The exponential profile is imposed, not dynamically selected. In the continuum turning point is log(k)/a. Phase integral I/π = [k acosh(k)-sqrt(k²-1)]/(πa), giving N(k)=k log(k)/(πa)+O(k) (Dirichlet/soft-turning quantization; standard 1D semiclassical physics). For a power-law restoring profile (1+x)^q, N grows as k^(1+2/q); fixed box gives linear count. The logarithmic coefficient depends on a, not universal. Matching the Riemann leading count would require setting a=2 in these particular units, and the next linear term would still need a scale adjustment. No evidence that the specific value is selected. Even if both smooth terms were matched, correlations remain independent. For a physical test, measure the frequency-dependent turning position and unfolded resonant spacings, not just N(k).

Numerical method: positive symmetric tridiagonal Dirichlet finite difference, Sturm LDL pivot counting, bisection levels, independent refinement and exact discrete free-box counting. The wall is placed beyond the turning point of the maximum test frequency. Smooth random phase modulations preserve exponential envelope; two power profiles and fixed box controls do not. Unfolding uses the independent phase integral, not fitted spectral data. Compare to independently generated exponential (Poisson) and GOE Wigner-surmise spacings; these are generic controls, not zeta data. No actual zeta spacings used; known qualitative comparison to non-rigid arithmetic spectra is not a numerical zeta test. The test is model-specific; no new fundamental discovery claimed.

Executed results:
```json
{
  "solves": 72,
  "levelCount": 577,
  "maxRefine": 2,
  "maxFree": 0,
  "rows": [
    {
      "name": "exp a=0.5",
      "n": 27073,
      "counts": [
        34,
        86,
        207,
        486
      ],
      "coarse": [
        34,
        86,
        208,
        487
      ],
      "phase": [
        34.243836756062954,
        86.12658023677892,
        207.5488876046458,
        485.6981830300979
      ],
      "refine": 1,
      "slope": 0.6419992931955888,
      "expectedSlope": 0.6366197723675814,
      "effectiveExponent": 1.2779271189863552,
      "maxPhaseCountError": 0.5488876046458131,
      "levels": 101,
      "unfoldedMean": 0.9998528420653383,
      "unfoldedCV": 0.00003499238184313896
    },
    {
      "name": "exp a=1",
      "n": 15536,
      "counts": [
        17,
        43,
        104,
        243
      ],
      "coarse": [
        17,
        43,
        104,
        244
      ],
      "phase": [
        17.121918378031477,
        43.06329011838946,
        103.7744438023229,
        242.84909151504894
      ],
      "refine": 1,
      "slope": 0.32190133099835005,
      "expectedSlope": 0.3183098861837907,
      "effectiveExponent": 1.2786223950505318,
      "maxPhaseCountError": 0.22555619767709345,
      "levels": 65,
      "unfoldedMean": 0.9998313580931704,
      "unfoldedCV": 0.00004645485546680519
    },
    {
      "name": "exp a=2",
      "n": 9768,
      "counts": [
        8,
        21,
        52,
        121
      ],
      "coarse": [
        8,
        21,
        52,
        122
      ],
      "phase": [
        8.560959189015739,
        21.53164505919473,
        51.88722190116145,
        121.42454575752447
      ],
      "refine": 1,
      "slope": 0.17222172050612,
      "expectedSlope": 0.15915494309189535,
      "effectiveExponent": 1.3064712007186117,
      "maxPhaseCountError": 0.5609591890157386,
      "levels": 32,
      "unfoldedMean": 0.9998239808561168,
      "unfoldedCV": 0.00004241779789428456
    },
    {
      "name": "power 4",
      "n": 39777,
      "counts": [
        18,
        57,
        173,
        512
      ],
      "coarse": [
        18,
        57,
        174,
        514
      ],
      "phase": [
        18.519164232247583,
        57.65027278636963,
        173.6057745382613,
        512.1258180794047
      ],
      "refine": 2,
      "slope": 1.101858337478946,
      "expectedSlope": null,
      "effectiveExponent": 1.6091963209145048,
      "maxPhaseCountError": 0.6502727863696265,
      "levels": 101,
      "unfoldedMean": 0.9998835489651497,
      "unfoldedCV": 0.00006767897844540265
    },
    {
      "name": "power 8",
      "n": 12458,
      "counts": [
        6,
        17,
        45,
        117
      ],
      "coarse": [
        6,
        17,
        45,
        118
      ],
      "phase": [
        6.166927772185914,
        17.07488888981702,
        45.42845399761169,
        117.68355297980179
      ],
      "refine": 1,
      "slope": 0.20648572772723287,
      "expectedSlope": null,
      "effectiveExponent": 1.4260596911666084,
      "maxPhaseCountError": 0.6835529798017888,
      "levels": 32,
      "unfoldedMean": 0.9998422336490367,
      "unfoldedCV": 0.00004718937691437137
    },
    {
      "name": "free box",
      "n": 9999,
      "counts": [
        31,
        63,
        127,
        254
      ],
      "coarse": [
        31,
        63,
        127,
        255
      ],
      "phase": [
        31.830988618379067,
        63.66197723675813,
        127.32395447351627,
        254.64790894703253
      ],
      "refine": 1,
      "slope": 0.01803368801111198,
      "expectedSlope": null,
      "effectiveExponent": 1.0114869892428122,
      "maxPhaseCountError": 0.8309886183790667,
      "levels": 64,
      "unfoldedMean": 0.9997953736166304,
      "unfoldedCV": 0.0000573303632126531
    },
    {
      "name": "random exp 17",
      "n": 15999,
      "counts": [
        18,
        45,
        103,
        244
      ],
      "coarse": [
        18,
        45,
        103,
        245
      ],
      "phase": [
        18.022481276435954,
        44.99655782035764,
        103.14865778773299,
        244.51187847156086
      ],
      "refine": 1,
      "slope": 0.29394911458112627,
      "expectedSlope": null,
      "effectiveExponent": 1.247708443921527,
      "maxPhaseCountError": 0.5118784715608626,
      "levels": 59,
      "unfoldedMean": 0.9997954109360695,
      "unfoldedCV": 0.000062988059850302
    },
    {
      "name": "random exp 41",
      "n": 15999,
      "counts": [
        17,
        45,
        104,
        235
      ],
      "coarse": [
        17,
        45,
        105,
        236
      ],
      "phase": [
        17.56693143691401,
        44.95607404134352,
        104.73438717816819,
        235.64933642415804
      ],
      "refine": 1,
      "slope": 0.2930474301805707,
      "expectedSlope": null,
      "effectiveExponent": 1.25757489377554,
      "maxPhaseCountError": 0.7343871781681912,
      "levels": 60,
      "unfoldedMean": 0.9998023143813333,
      "unfoldedCV": 0.00006111959987246593
    },
    {
      "name": "random exp 83",
      "n": 15999,
      "counts": [
        18,
        44,
        103,
        243
      ],
      "coarse": [
        18,
        44,
        103,
        244
      ],
      "phase": [
        18.283112032458707,
        44.24159741452683,
        103.44612764641957,
        243.3505543333592
      ],
      "refine": 1,
      "slope": 0.2948507989816819,
      "expectedSlope": null,
      "effectiveExponent": 1.249173141503633,
      "maxPhaseCountError": 0.44612764641956915,
      "levels": 63,
      "unfoldedMean": 0.9998424436367004,
      "unfoldedCV": 0.000032188595107679224
    }
  ],
  "nullCV": {
    "poisson": 0.9995371587278133,
    "wignerGOE": 0.5219020120591575
  }
}
```

Limitations: investigator-selected exponential geometry and parameters, linear scalar waves, finite spatial wall and discretization, limited frequency window, random profiles retain the envelope by construction, no lab/CI validation, no complete historical duplicate audit. Smooth WKB phase predicts approximate uniform spacing (small CV), not arithmetic fluctuations; this is a controlled alternative explanation for logarithmic mode count, not an RH proof. Shared-board paths README.md and SHARED_BOARD.md returned 404; manager handoff via this archive file, direct receipt unconfirmed. Next: test whether the exponential profile can emerge from a self-consistent waveguide geometry or dynamical field rather than being imposed, and distinguish genuine spectral fluctuations from the smooth count. Preserve previous results.

Reproduction (Node, no dependencies):
```js
function experiment(){
 const ks=[20,40,80,160], rows=[];
 const models=[...([.5,1,2].map(a=>({name:"exp a="+a,L:Math.log(320)/a+2,V:x=>Math.exp(2*a*x),a}))),...([4,8].map(q=>({name:"power "+q,L:320**(2/q)+2,V:x=>(1+x)**q,q}))),{name:"free box",L:5,V:x=>0}];
 for(const seed of [17,41,83]){let s=seed;const rnd=()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return s/2**32};let phases=Array.from({length:5},()=>2*Math.PI*rnd());models.push({name:"random exp "+seed,L:8,V:x=>Math.exp(2*x+.25*phases.reduce((v,p,j)=>v+Math.sin((j+1)*x+p),0)),random:true});}
 function solver(m,h){const n=Math.ceil(m.L/h)-1;h=m.L/(n+1);const d=Float64Array.from({length:n},(_,i)=>2+h*h*m.V((i+1)*h));function count(k){let e=h*h*k*k,p=1,c=0;for(let i=0;i<n;i++){p=d[i]-e-1/p;if(Math.abs(p)<1e-15)p=-1e-15;if(p<0)c++;}return c;} // initial pivot is d[0]-e, not minus 1
 function correctCount(k){let e=h*h*k*k,p=d[0]-e,c=0;if(Math.abs(p)<1e-15)p=-1e-15;if(p<0)c++;for(let i=1;i<n;i++){p=d[i]-e-1/p;if(Math.abs(p)<1e-15)p=-1e-15;if(p<0)c++;}return c;}
 function level(j,lo,hi){for(let i=0;i<37;i++){let mid=(lo+hi)/2;if(correctCount(mid)>=j)hi=mid;else lo=mid;}return (lo+hi)/2;}
 return {h,n,count:correctCount,level};}
 function phase(m,k){if(m.a)return k/m.a*(Math.acosh(k)-Math.sqrt(1-1/k**2))/Math.PI;if(m.name==="free box")return k*m.L/Math.PI;const n=20000,h=m.L/n;let sum=0;for(let i=0;i<n;i++)sum+=Math.sqrt(Math.max(0,k*k-m.V((i+.5)*h)));return sum*h/Math.PI;}
 function slope(x,y){let a=x.reduce((s,v)=>s+v,0)/x.length,b=y.reduce((s,v)=>s+v,0)/y.length;return x.reduce((s,v,i)=>s+(v-a)*(y[i]-b),0)/x.reduce((s,v)=>s+(v-a)**2,0);}
 function cv(v){let mean=v.reduce((s,x)=>s+x,0)/v.length;return Math.sqrt(v.reduce((s,x)=>s+(x-mean)**2,0)/v.length)/mean;}
 let solves=0,maxRefine=0,maxFree=0;
 for(const m of models){let coarse=solver(m,.002),fine=solver(m,.0005);let c=ks.map(k=>coarse.count(k)),f=ks.map(k=>fine.count(k)),p=ks.map(k=>phase(m,k));solves+=8;let refine=Math.max(...c.map((v,i)=>Math.abs(v-f[i])));maxRefine=Math.max(maxRefine,refine);
 if(m.name==="free box")for(let i=0;i<ks.length;i++){let k=ks[i];let exact=Math.floor(2*(fine.n+1)/Math.PI*Math.asin(fine.h*k/2));maxFree=Math.max(maxFree,Math.abs(exact-f[i]));}
 let lo=60,hi=100,j0=fine.count(lo)+1,j1=Math.min(j0+100,fine.count(hi));let levels=[];for(let j=j0;j<=j1;j++)levels.push(fine.level(j,lo,hi));let unfolded=levels.map(k=>phase(m,k)),sp=unfolded.slice(1).map((v,i)=>v-unfolded[i]);let mean=sp.reduce((s,v)=>s+v,0)/sp.length;
 rows.push({name:m.name,n:fine.n,counts:f,coarse:c,phase:p,refine,slope:slope(ks.map(Math.log),f.map((v,i)=>v/ks[i])),expectedSlope:m.a?1/(Math.PI*m.a):null,effectiveExponent:slope(ks.map(Math.log),f.map(Math.log)),maxPhaseCountError:Math.max(...p.map((v,i)=>Math.abs(v-f[i]))),levels:levels.length,unfoldedMean:mean,unfoldedCV:cv(sp)});}
 let rng=123;const u=()=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return (rng+.5)/2**32};let poisson=Array.from({length:10000},()=>-Math.log(u())),wigner=Array.from({length:10000},()=>Math.sqrt(-4/Math.PI*Math.log(u())));
 const nullCV={poisson:cv(poisson),wignerGUEsurmise: null}; // second random control is GOE Wigner, not GUE
 nullCV.wignerGOE=cv(wigner);delete nullCV.wignerGUEsurmise;
 if(maxFree!==0||maxRefine>8||rows.some(r=>!Number.isFinite(r.unfoldedCV)||r.levels<20))throw Error("certificate failed");
 for(const r of rows.filter(r=>r.expectedSlope!==null))if(Math.abs(r.slope/r.expectedSlope-1)>.12||r.unfoldedCV>.015)throw Error("exp asymptotic failed");
 return {solves,levelCount:rows.reduce((s,r)=>s+r.levels,0),maxRefine,maxFree,rows,nullCV};
}
console.log(JSON.stringify(experiment(),null,2));
```
