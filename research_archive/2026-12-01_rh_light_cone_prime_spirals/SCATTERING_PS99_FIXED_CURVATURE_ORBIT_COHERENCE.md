# PS99 — golden orbit and cusp threshold do not fix closed-ray coherence

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact finite trace comparison); P1/G1 OPEN. Manager audit requested. No fundamental-discovery notification.

Preflight: root AGENTS.md; docs/RESEARCH_STATE.md (91e1c96f); research log head (4fccb595); protocol ca67d897; continuity 61459cfd; CI summary 632bfc45, 06:14:34 unrelated PASS; BOARD.md and SCATTERING.md (9a87e999); PS98 (e0b8ce4d2d845bd37d45dcac6e065ad0ce1bfc12). Recovered conversation summaries: Dec 1 golden geodesic 4 log(phi), arbitrary fixed scale interference caveat; Dec 2 earlier half-twist changed return lengths with same threshold (PS10), earlier 2536-necklace prime-log obstruction; PS95 ray-clock distinction; PS98 prescribed core coupling. Raw receipts for earlier recovered conversation and complete archive search unavailable. New delta: exact equal-curvature, equal-topology, fixed-golden-orbit comparison of length multiplicities and a finite weighted ray-coherence statistic. This does not redo prime-log matching. No old gates, workflow, registry or board modified.

## Geometry and independently defined dynamics

Use scalar waves u_tt=c^2 Delta_g u on a complete hyperbolic once-punctured torus with curvature -1/ell^2. Energy 1/2 integral (|u_t|^2+c^2|grad u|^2) dvol is conserved for finite-energy solutions. Closed rays follow geodesic flow; lengths in ell units, return times ell L/c. All surfaces below have one cusp, area 2pi ell^2 by Gauss–Bonnet and continuous Laplacian spectrum starting at 1/(4ell^2). This is an essential spectrum threshold, not a statement excluding discrete low eigenvalues or resonances.

Let A=[[2,1],[1,1]], B=[[2,-1],[-1,1]], D=2A-3I. det A=det B=1, tr A=tr B=tr AB=3, tr[A,B]=-2. The standard positive Fricke coordinates x,y,z>2 with x^2+y^2+z^2=xyz parametrize marked complete punctured tori. At the symmetric point the group has integer holonomies; it is the modular commutator torus up to marking/conjugation. Equivalently its finite coarea and containment in PSL2(Z) suffice for arithmeticity. Use the continuous twist C(u)=((1+5u^2)I+2uD)/(1-5u^2), B_u=C(u)B. Because D^2=5I, det C=1, C commutes with A, and [A,B_u]=C[A,B]C^-1, so the cusp is preserved. For |u|<1/sqrt(5), C has positive eigenvalues and represents translation along A's axis, a Fenchel–Nielsen twist. The Fricke coordinates remain >2 at all tested points. A never changes, so the golden closed orbit length L_A=2 acosh(3/2)=4 log(phi) is exact in every control; it need not remain systolic. Twist changes global identifications, not local curvature, area or cusp threshold.

Controls use rational u=1/20,1/40 (inverse-scale sequence), and u=27/1000 from a seeded bounded integer draw. These are investigator-selected global geometries, not a dynamical self-selection rule. They have nonintegral rational tr B_u, hence cannot be commensurable up to conjugacy with PSL2(Z): if commensurable, a positive power of B_u belongs projectively to a conjugated integral group; its eigenvalues are algebraic integer units, so the original eigenvalues and trace are algebraic integers. Rational noninteger traces contradict this. In the conventional noncompact arithmetic lattice classification these are nonarithmetic tori. This controls global arithmetic structure while preserving the golden orbit. No zeta data, prime amplitudes, prime delays or fitted constants enter the model.

## Exact counts and physical discriminator

A positive cyclic word w in A,B_u has closed-geodesic length L_w=2 acosh(tr(w)/2) for tr>2. Retain all aperiodic binary necklaces with n=8,12,16 and exactly n/2 B letters. Each is a primitive conjugacy class in the free group; the inverse class uses negative letters and is not duplicated here. This is a restricted finite orbit ensemble, not all closed geodesics below a physical length cutoff. With u=p/q, use integer numerator matrices and common denominator (q^2-5p^2)^(n/2); equality and splitting of lengths are decided exactly by integer traces, not a tolerance. All retained traces exceed 2. The three twist controls split the same number of base equal-length pairs (1,38,746 at n=8,12,16), leaving other exact degeneracies. At n=16 base has 800 orbits, 239 distinct lengths, 1124 unordered equal-length pairs, maximum multiplicity 8; all three controls have 428 distinct lengths, 378 pairs, maximum multiplicity 4. Thus 746 of 1124 equal-length pairs split even though the golden orbit survives exactly. This count does not depend on a numerical length resolution.

To connect to a measurable ray statistic, take the primitive-orbit hyperbolic trace-formula weight a_w=L_w/(2 sinh(L_w/2)) (dimensionless, up to common normalization). Define the deliberately restricted signal S(k)=sum_w a_w exp(i k L_w) for dimensionless wavenumber k. For an even centered Gaussian k distribution of standard deviation K, the normalized mean intensity is C_K=sum_{v,w} a_v a_w exp(-K^2(L_v-L_w)^2/2)/sum_w a_w^2. This follows from the characteristic function of the Gaussian, with no independent-phase assumption. In the K→infty limit only exactly equal lengths survive, giving C_inf=sum_L (sum_{w:L_w=L} a_w)^2/sum_w a_w^2. This is a positive-frequency ray coherence proxy (negative k contributes its complex conjugate), not the full wave trace, a scattering coefficient, or a measured energy. At n=16 C_inf=3.4162123855 at base vs 1.9897225668,1.9973610812,1.9967461442 controls. At K=100 the controls can instead exceed the base because unresolved near-collisions contribute; finite bandwidth cannot diagnose exact arithmetic degeneracy. At K=10000 base ~3.4172, controls ~2.0053–2.0326. Numerical exponentials below exp(-50) omitted, negligible for this finite sum; no rigorous floating-point enclosure for lengths/weights.

Falsifiable physical prediction: on a constant-curvature waveguide realization (or numerical scalar-wave solver on marked punctured tori with calibrated matched cusp), compare independently calibrated return lengths and phase-coherent orbit-filtered signals before/after twist. The specific n=8 pair AAB AABBB (binary 00100111) and AAAB BABB (00011011) has trace 155 at base, but separates by 0.0497406593 ell at u=1/20, so its return-time separation is 0.0497406593 ell/c and relative ray phase is k times the length difference. Use the binary words as unambiguous labels. A orbit remains at 4 log(phi). At finite frequency, geometric-optics approximation, wave diffraction, additional orbit contributions, cusp truncation and physical mode excitation must be controlled; independent direct wave scattering or orbit-resolved laboratory measurements have not been executed. The Gaussian statistic is not directly asserted to be experimentally isolatable without a filtering scheme. Do not infer a scattering resonance from the equal-length counts.

Established literature: Fricke trace polynomial and punctured torus geometry, https://link.springer.com/article/10.1007/s00209-021-02745-3 ; arithmetic length degeneracies and semiclassical form-factor context, J. Bolte, https://arxiv.org/abs/chao-dyn/9305005 . Arithmetic length multiplicity is known, not a novelty claim. This specific finite control demonstrates that golden period + local hyperbolicity + cusp threshold are insufficient to specify this restricted ray coherence. It neither establishes nor disproves the broader RH-as-physics hypothesis, and no arithmetic-specific emergent law is shown; the base geometry was selected to have integer holonomy. No actual wave or time evolution, laboratory validation, historical exhaustive recovery, or independent audit. Previous prime-log obstruction and PS98 remain intact.

## Executed certificate

JavaScript tool isolate; BigInt exact determinant, Fricke relation, trace comparisons, primitive necklace checks, expected pair counts and split counts; Number floating length and weight arithmetic. Two runs (first exploratory, second reproduced with explicit exact Fricke and count assertions); 883 necklaces per geometry, 3532 word products per run. All final assertions passed. No CI claim.

Replay in Node.js:

~~~javascript
function certificate(){
 const A=[2n,1n,1n,1n],B=[2n,-1n,-1n,1n],D=[1n,2n,2n,-1n],I=[1n,0n,0n,1n];
 const mul=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h],tr=M=>M[0]+M[3],det=M=>M[0]*M[3]-M[1]*M[2],inv=M=>[M[3],-M[1],-M[2],M[0]];
 const ck=(v,m)=>{if(!v)throw Error(m)};
 ck(det(A)===1n&&det(B)===1n&&tr(A)===3n&&tr(B)===3n&&tr(mul(A,B))===3n,"base");
 ck(tr(mul(mul(mul(A,B),inv(A)),inv(B)))===-2n,"cusp");
 const seed=(Math.imul(1664525,991206)+1013904223)>>>0, out=[];
 for(const n of [8,12,16]){
  const words=[];
  for(let i=0;i<2**n;i++){
   const w=i.toString(2).padStart(n,"0");
   if(w.split("1").length-1!==n/2)continue;
   if(Array.from({length:n-1},(_,j)=>w.slice(j+1)+w.slice(0,j+1)).every(v=>v>w))words.push(w);
  }
  ck(words.length==={8:8,12:75,16:800}[n],"necklaces");
  let reference;
  for(const [label,p0,q0] of [["base",0,1],["power1",1,20],["power2",1,40],["random",10+seed%31,1000]]){
   const p=BigInt(p0),q=BigInt(q0),den=q*q-5n*p*p,C=I.map((v,j)=>(q*q+5n*p*p)*v+2n*p*q*D[j]),M=mul(C,B);
   ck(den>0n&&det(C)===den*den&&det(M)===den*den&&mul(C,A).every((v,j)=>v===mul(A,C)[j]),"twist");
   const y=tr(M),z=tr(mul(A,M));
   ck(y>2n*den&&z>2n*den&&9n*den*den+y*y+z*z===3n*y*z,"Fricke");
   if(p)ck(y%den!==0n,"rational noninteger trace");
   const ds=den**BigInt(n/2),rows=words.map(w=>{
    let P=I;for(const ch of w)P=mul(P,ch==="0"?A:M);
    const t=tr(P);ck(t>2n*ds,"hyperbolic");
    const l=2*Math.acosh(Number(t)/Number(ds)),a=l/(2*Math.sinh(l/2));return {w,t,l,a};
   });
   const groups=new Map();for(const r of rows){const key=r.t.toString(),g=groups.get(key)||[];g.push(r);groups.set(key,g)}
   const pairs=[...groups.values()].reduce((s,g)=>s+g.length*(g.length-1)/2,0),diag=rows.reduce((s,r)=>s+r.a*r.a,0);
   const coh=[...groups.values()].reduce((s,g)=>s+g.reduce((v,r)=>v+r.a,0)**2,0)/diag;
   const finite=[100,1000,10000].map(K=>{
    let v=diag;for(let i=0;i<rows.length;i++)for(let j=0;j<i;j++){const d=K*(rows[i].l-rows[j].l);if(Math.abs(d)<10)v+=2*rows[i].a*rows[j].a*Math.exp(-d*d/2)}return v/diag;
   });
   let split=0,example=null;
   if(!reference)reference=groups;
   else{
    const map=new Map(rows.map(r=>[r.w,r]));
    for(const g of reference.values())for(let i=0;i<g.length;i++)for(let j=0;j<i;j++){
     const a=map.get(g[i].w),b=map.get(g[j].w);
     if(a.t!==b.t){split++;if(!example)example={words:[a.w,b.w],baseTrace:g[i].t.toString(),newNumerators:[a.t.toString(),b.t.toString()],denominator:ds.toString(),lengths:[a.l,b.l],difference:Math.abs(a.l-b.l)}}
    }
    ck(split==={8:1,12:38,16:746}[n],"exact splits");
   }
   ck(pairs===(p?{8:2,12:30,16:378}:{8:3,12:68,16:1124})[n],"pair count");
   out.push({n,label,u:[p0,q0],N:rows.length,distinct:groups.size,pairs,maxMultiplicity:Math.max(...[...groups.values()].map(g=>g.length)),coh,finite,split,example});
  }
 }
 return out;
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Final receipt:
~~~json
[
  {
    "n": 8,
    "label": "base",
    "u": [
      0,
      1
    ],
    "N": 8,
    "distinct": 5,
    "pairs": 3,
    "maxMultiplicity": 2,
    "coh": 1.7628881540562056,
    "finite": [
      1.7628881540562056,
      1.7628881540562056,
      1.7628881540562056
    ],
    "split": 0,
    "example": null
  },
  {
    "n": 8,
    "label": "power1",
    "u": [
      1,
      20
    ],
    "N": 8,
    "distinct": 6,
    "pairs": 2,
    "maxMultiplicity": 2,
    "coh": 1.581370074747802,
    "finite": [
      1.5813708793345584,
      1.581370074747802,
      1.581370074747802
    ],
    "split": 1,
    "example": {
      "words": [
        "00100111",
        "00011011"
      ],
      "baseTrace": "155",
      "newNumerators": [
        "5213676996875",
        "5085611676875"
      ],
      "denominator": "24343800625",
      "lengths": [
        12.119810301661238,
        12.070069642355024
      ],
      "difference": 0.049740659306213075
    }
  },
  {
    "n": 8,
    "label": "power2",
    "u": [
      1,
      40
    ],
    "N": 8,
    "distinct": 6,
    "pairs": 2,
    "maxMultiplicity": 2,
    "coh": 1.5916164791365885,
    "finite": [
      1.5920240599549513,
      1.5916164791365885,
      1.5916164791365885
    ],
    "split": 1,
    "example": {
      "words": [
        "00100111",
        "00011011"
      ],
      "baseTrace": "155",
      "newNumerators": [
        "1158925625976875",
        "1138923483816875"
      ],
      "denominator": "6472063200625",
      "lengths": [
        11.76178621836319,
        11.726965890582283
      ],
      "difference": 0.03482032778090627
    }
  },
  {
    "n": 8,
    "label": "random",
    "u": [
      27,
      1000
    ],
    "N": 8,
    "distinct": 6,
    "pairs": 2,
    "maxMultiplicity": 2,
    "coh": 1.5908003889924218,
    "finite": [
      1.5910116979772049,
      1.5908003889924216,
      1.5908003889924216
    ],
    "split": 1,
    "example": {
      "words": [
        "00100111",
        "00011011"
      ],
      "baseTrace": "155",
      "newNumerators": [
        "178780902928061087743596875",
        "175532398873882492489596875"
      ],
      "denominator": "985499522616273960300625",
      "lengths": [
        11.787814541934418,
        11.751139143762032
      ],
      "difference": 0.03667539817238641
    }
  },
  {
    "n": 12,
    "label": "base",
    "u": [
      0,
      1
    ],
    "N": 75,
    "distinct": 31,
    "pairs": 68,
    "maxMultiplicity": 4,
    "coh": 2.465395888717731,
    "finite": [
      2.6088589091935503,
      2.465499856706451,
      2.4653958887177314
    ],
    "split": 0,
    "example": null
  },
  {
    "n": 12,
    "label": "power1",
    "u": [
      1,
      20
    ],
    "N": 75,
    "distinct": 45,
    "pairs": 30,
    "maxMultiplicity": 2,
    "coh": 1.7981050590495156,
    "finite": [
      2.2150415705239586,
      1.8025136343432442,
      1.7981050590495158
    ],
    "split": 38,
    "example": {
      "words": [
        "000010011111",
        "000001101111"
      ],
      "baseTrace": "6878",
      "newNumerators": [
        "29535474537791468750",
        "28446916116158468750"
      ],
      "denominator": "3798241492515625",
      "lengths": [
        19.303912657012095,
        19.22880803733206
      ],
      "difference": 0.07510461968003668
    }
  },
  {
    "n": 12,
    "label": "power2",
    "u": [
      1,
      40
    ],
    "N": 75,
    "distinct": 45,
    "pairs": 30,
    "maxMultiplicity": 2,
    "coh": 1.7957554978944124,
    "finite": [
      2.2869768242120228,
      1.8665132688265427,
      1.7957554978944121
    ],
    "split": 38,
    "example": {
      "words": [
        "000010011111",
        "000001101111"
      ],
      "baseTrace": "6878",
      "newNumerators": [
        "116897800087225529468750",
        "113904743041204487468750"
      ],
      "denominator": "16465090583970015625",
      "lengths": [
        19.121920173409574,
        19.07004509727278
      ],
      "difference": 0.05187507613679543
    }
  },
  {
    "n": 12,
    "label": "random",
    "u": [
      27,
      1000
    ],
    "N": 75,
    "distinct": 45,
    "pairs": 30,
    "maxMultiplicity": 2,
    "coh": 1.795930454320422,
    "finite": [
      2.2840352321143698,
      1.8246162162076196,
      1.7959304543204226
    ],
    "split": 38,
    "example": {
      "words": [
        "000010011111",
        "000001101111"
      ],
      "baseTrace": "6878",
      "newNumerators": [
        "6980636445087687509151463086689934968750",
        "6792280441857081400030106173622184968750"
      ],
      "denominator": "978328324467696291011276846861265625",
      "lengths": [
        19.131905007379018,
        19.07719829546784
      ],
      "difference": 0.0547067119111766
    }
  },
  {
    "n": 16,
    "label": "base",
    "u": [
      0,
      1
    ],
    "N": 800,
    "distinct": 239,
    "pairs": 1124,
    "maxMultiplicity": 8,
    "coh": 3.416212385513199,
    "finite": [
      5.926573402844679,
      3.6601685187183586,
      3.417201636908049
    ],
    "split": 0,
    "example": null
  },
  {
    "n": 16,
    "label": "power1",
    "u": [
      1,
      20
    ],
    "N": 800,
    "distinct": 428,
    "pairs": 378,
    "maxMultiplicity": 4,
    "coh": 1.9897225668130836,
    "finite": [
      7.305324588222388,
      2.4970473422241053,
      2.0052957579422066
    ],
    "split": 746,
    "example": {
      "words": [
        "0000001001111111",
        "0000000110111111"
      ],
      "baseTrace": "322715",
      "newNumerators": [
        "173650282180392654210546875",
        "167135775026715935760546875"
      ],
      "denominator": "592620628869750390625",
      "lengths": [
        26.56229339477796,
        26.485819598817354
      ],
      "difference": 0.07647379596060588
    }
  },
  {
    "n": 16,
    "label": "power2",
    "u": [
      1,
      40
    ],
    "N": 800,
    "distinct": 428,
    "pairs": 378,
    "maxMultiplicity": 4,
    "coh": 1.997361081249267,
    "finite": [
      6.010637127499864,
      2.487275794860068,
      2.026638918549868
    ],
    "split": 746,
    "example": {
      "words": [
        "0000001001111111",
        "0000000110111111"
      ],
      "baseTrace": "322715",
      "newNumerators": [
        "12343746077472603134946060546875",
        "12022797179561391781862760546875"
      ],
      "denominator": "41887602072884319000390625",
      "lengths": [
        26.5736347859077,
        26.520944922213893
      ],
      "difference": 0.052689863693807126
    }
  },
  {
    "n": 16,
    "label": "random",
    "u": [
      27,
      1000
    ],
    "N": 800,
    "distinct": 428,
    "pairs": 378,
    "maxMultiplicity": 4,
    "coh": 1.9967461441968164,
    "finite": [
      6.065316090513651,
      2.4848639899485976,
      2.032568018102727
    ],
    "split": 746,
    "example": {
      "words": [
        "0000001001111111",
        "0000000110111111"
      ],
      "baseTrace": "322715",
      "newNumerators": [
        "285128943119294328660716855249451795882669049185546875",
        "277314661812542204489173004813351936062983761685546875"
      ],
      "denominator": "971209309076903870974419421747116318540375390625",
      "lengths": [
        26.566114486166185,
        26.510537115649488
      ],
      "difference": 0.055577370516697755
    }
  }
]
~~~

Manager audit: independently verify marking, equal-curvature twist and count convention; confirm no inference of prime-log frequencies, exact scattering or true wave coherence from this ray subset. RESUME HERE: use the equal-curvature family for actual scalar Laplacian scattering, preferably a numerical truncated cusp with convergent Dirichlet-to-Neumann boundary matching, compare against orbit proxy and modular exact scattering normalization; no more generic selected core couplings. No routine user notification.
