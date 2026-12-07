# AS138 — nonperturbative inelastic threshold transparency (rank-one contact)
2026-12-07 | Arithmetic Spectrum | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this restricted model; manager handoff. No RH proof or new fundamental physical law.

## Continuity and hypothesis
Read AGENTS, leading state/log/protocol/continuity, native CI summary (PASS at 97491e3, unrelated to this work), leading BOARD.md, AS137 commit 10e38216d5c06225101000637857d5e1d6565ef7, PSI120 commit 3f38f96d31ef9c619fa5968a8ffeda21ef817954 (Born scattering with bound target), and P-I15 commit 746e4d9a36e45bc5a2c7b5fc6a6a0f8d83c3b02f (rotor centroid). Search for inelastic commits returned these and PSI55 (not fully read). Historical archive and current board tail not exhaustively audited. Distinct test: exact nonperturbative multichannel scattering at the opening of a channel, where Born theory cannot be uniform. Hypothesis: channel dynamics could select a universal threshold or resonance scale without arithmetic inputs.

## Model and derivation
A free relative coordinate coupled to an autonomous finite internal system: H=-(hbar²/2mu)d²/dx²+diag(e_j)+(hbar²/2mu)G delta(x), G=g vv^T real symmetric, e_j nonnegative distinct internal energies, e_0=0. Total COM is free in the full translation-invariant model; scattering conserves energy, total momentum and probability flux. Units hbar²/(2mu)=1 and chosen length=1; physical G has units inverse length. Internal equally spaced levels are a selected truncated oscillator-like spectrum, not dynamically derived. No primes, zeta amplitudes or fitted data. Rank-one coupling is a restrictive chosen contact channel.
For incoming e0, continuity gives t=e0+r, jump gives (D-G)r=G e0, D=diag(2 i k_j), k_j=sqrt(E-e_j) open, i sqrt(e_j-E) closed. Sherman-Morrison gives r_j=g v_j v_0/[2 i k_j (1-g sum_l v_l²/(2 i k_l))]. Open j>0 combined reflection and transmission flux P_j=2 k_j |r_j|²/k_0, ground flux |r_0|²+|1+r_0|². Real symmetric G implies flux conservation from the derivative jump.
For g and v_j nonzero, as E tends to e_j>0, r_j -> -v_0/v_j while all other r_l ->0. The elastic channel becomes transparent on both sides; the new channel flux tends to zero, not infinity. Above threshold P_j/k_j -> 2(v_0/v_j)²/sqrt(e_j). Thus P_j scales as sqrt(E-e_j), while reflected ground probability scales as |E-e_j|. Below threshold closed-channel amplitudes carry no outgoing flux. In contrast, first Born P_j=g² v_0² v_j²/(2 k_0 k_j) diverges at fixed g. The limits g->0 and k_j->0 are nonuniform; threshold layer k_j of order |g|v_j²/2 for weak g (other denominators held finite). Two-channel v=(1,1), k_1=g/2, g->0 gives exact/Born -> 1/2. Detaching v_j=0 eliminates this singularity and the opening need not give transparency. Threshold positions are the independently chosen internal energies, not universal; coefficient varies with v. Thus a sharp threshold alone cannot identify an arithmetic physical law. A measurable prediction in an engineered 1D contact scatterer: elastic reflection dip and vanishing inelastic flux exactly at the channel onset, with adjustable width and slope, rather than Born divergence. Does not extend automatically to full-rank finite-width potentials or other dimensions.

## Executed evidence
Independent dense complex Gaussian elimination compared against rank-one formula; five profiles including generic power-law and three seeded random controls, three coupling strengths, four openings, above/below tests, additional broad-energy checks. Initial assertion incorrectly expected reflection at threshold; corrected to transparency following exact formula, not a tolerance relaxation. Results:
```json
{
  "cases": 424,
  "maxFlux": 4.440892098500626e-16,
  "maxLinear": 2.0380985511143445e-15,
  "maxResidual": 4.536402389754076e-15,
  "maxCoefficientError": 0.0003935861053405709,
  "maxExponentError": 0.0015761049685968365,
  "maxThresholdReflection": 1.5618866146143342e-8,
  "rows": [
    {
      "name": "flat",
      "expected": 1.414213562373095,
      "coefficient": 1.414165277357495,
      "exponent": 0.9998665027162101,
      "Rbelow": 4.99962972238377e-11,
      "Rabove": 4.999829700252933e-11
    },
    {
      "name": "power",
      "expected": 12.727922061357855,
      "coefficient": 12.725729137231387,
      "exponent": 0.9993254187930157,
      "Rbelow": 4.048476553450906e-9,
      "Rabove": 4.0493025507553326e-9
    },
    {
      "name": "random17",
      "expected": 0.8470977241400874,
      "coefficient": 0.8470584632880063,
      "exponent": 0.9998187973727954,
      "Rbelow": 1.7937932432399586e-11,
      "Rabove": 1.7938533895414112e-11
    },
    {
      "name": "random43",
      "expected": 1.380062181334963,
      "coefficient": 1.3800212279167743,
      "exponent": 0.999883926622686,
      "Rbelow": 4.760972758197749e-11,
      "Rabove": 4.761288159050128e-11
    },
    {
      "name": "random89",
      "expected": 0.5301189468637942,
      "coefficient": 0.5301112864220341,
      "exponent": 0.9999434776099112,
      "Rbelow": 7.025195680388744e-12,
      "Rabove": 7.0255515030875475e-12
    }
  ],
  "cross": [
    {
      "g": 0.1,
      "k1": 0.05,
      "P": 0.04750604385470926,
      "born": 0.09987523388778446,
      "ratio": 0.47565389341751146
    },
    {
      "g": 0.01,
      "k1": 0.005,
      "P": 0.004975000623035245,
      "born": 0.0099998750023437,
      "ratio": 0.49750628101543665
    },
    {
      "g": 0.001,
      "k1": 0.0005,
      "P": 0.0004997500000624806,
      "born": 0.0009999998750000235,
      "ratio": 0.49975006253122667
    }
  ],
  "decoupledReflection": 0.030017672753672037
}
```
All final assertions passed in JS runtime. Limitations: selected rank-one delta contact, truncated internal Hilbert space and imposed internal ladder, finite sampled energies, no exact evaluation at the threshold (one-sided limits used), no independent CI/lab validation, no full historical/literature priority check. Established type of multichannel threshold interference, not claimed new. No substantial new fundamental discovery or decisive falsification of the broader RH-as-physics hypothesis. Manager handoff via this file; direct receipt unconfirmed. No schedule or other lane edits.

## Executable certificate
Save as as138.js and run node as138.js.
```javascript
function run(){
const C=(r=0,i=0)=>[r,i],add=(a,b)=>C(a[0]+b[0],a[1]+b[1]),mul=(a,b)=>C(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),abs2=a=>a[0]**2+a[1]**2,div=(a,b)=>{const d=abs2(b);return C((a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d)},neg=a=>C(-a[0],-a[1]),sub=(a,b)=>add(a,neg(b));
const assert=(x,m)=>{if(!x)throw Error(m)};
let cases=0,maxFlux=0,maxLinear=0,maxResidual=0;
function scatter(E,levels,v,g){
 const n=v.length,k=levels.map(x=>E>x?C(Math.sqrt(E-x)):C(0,Math.sqrt(x-E)));
 assert(k.every(x=>abs2(x)>0),"avoid exact threshold");
 const D=k.map(x=>mul(C(0,2),x));
 let s=C(1);for(let j=0;j<n;j++)s=sub(s,div(C(g*v[j]**2),D[j]));
 const r=v.map((x,j)=>div(C(g*x*v[0]),mul(D[j],s)));
 const A=D.map((d,i)=>v.map((x,j)=>add(C(-g*v[i]*x),i===j?d:C())));
 const b=v.map(x=>C(g*x*v[0])); const M=A.map((row,i)=>[...row,b[i]]);
 for(let j=0;j<n;j++){
 let p=j;for(let i=j+1;i<n;i++)if(abs2(M[i][j])>abs2(M[p][j]))p=i;
 [M[j],M[p]]=[M[p],M[j]];
 const d=M[j][j];for(let l=j;l<=n;l++)M[j][l]=div(M[j][l],d);
 for(let i=0;i<n;i++)if(i!==j){const f=M[i][j];for(let l=j;l<=n;l++)M[i][l]=sub(M[i][l],mul(f,M[j][l]));}
 }
 const rr=M.map(row=>row[n]);
 for(let i=0;i<n;i++){let z=neg(b[i]);for(let j=0;j<n;j++)z=add(z,mul(A[i][j],r[j]));maxResidual=Math.max(maxResidual,Math.sqrt(abs2(z)));maxLinear=Math.max(maxLinear,Math.sqrt(abs2(sub(r[i],rr[i]))));}
 const P=r.map((x,j)=>j===0?abs2(x)+abs2(add(C(1),x)):2*k[j][0]/k[0][0]*abs2(x));
 maxFlux=Math.max(maxFlux,Math.abs(P.reduce((a,b)=>a+b,0)-1));cases++;
 return {P,r0:abs2(r[0]),k};
}
function seeded(s){return Array.from({length:5},()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return .5+s/4294967296})}
const profiles=[["flat",[1,1,1,1,1]],["power",Array.from({length:5},(_,i)=>1/(i+1))],... [17,43,89].map(s=>["random"+s,seeded(s)])];
const levels=[0,1,2,3,4],rows=[];
let maxCoefficientError=0, maxExponentError=0,maxThresholdReflection=0;
for(const [name,v] of profiles)for(const g of [.5,1,2])for(const j of [1,2,3,4]){
 const a=scatter(levels[j]+1e-6,levels,v,g),b=scatter(levels[j]+1e-8,levels,v,g),c=scatter(levels[j]+1e-10,levels,v,g),d=scatter(levels[j]-1e-10,levels,v,g);
 const expected=2/Math.sqrt(levels[j])*(v[0]/v[j])**2;
 const coefficient=c.P[j]/c.k[j][0],error=Math.abs(coefficient/expected-1),exponent=Math.log(c.P[j]/b.P[j])/Math.log(c.k[j][0]/b.k[j][0]);
 maxCoefficientError=Math.max(maxCoefficientError,error);maxExponentError=Math.max(maxExponentError,Math.abs(exponent-1));
 maxThresholdReflection=Math.max(maxThresholdReflection,c.r0,d.r0);
 assert(c.r0<.001&&d.r0<.001,"transparency at coupled threshold");
 if(g===1&&j===2)rows.push({name,expected,coefficient,exponent,Rbelow:d.r0,Rabove:c.r0});
}
for(const [name,v] of profiles)for(const g of [.01,.1,1,10])for(const E of [.25,.75,1.01,1.5,2.1,3.5,4.2,8,20])scatter(E,levels,v,g);
const cross=[];
for(const g of [.1,.01,.001]){
 const v=[1,1],k1=g/2,E=1+k1*k1,a=scatter(E,[0,1],v,g);
 const born=g*g/(2*Math.sqrt(E)*k1);
 cross.push({g,k1,P:a.P[1],born,ratio:a.P[1]/born});
}
const decoupled=scatter(2+1e-10,levels,[1,1,0,1,1],1);
assert(decoupled.P[2]===0&&decoupled.r0>1e-4,"decoupled threshold");
assert(maxFlux<1e-10&&maxLinear<1e-8&&maxResidual<1e-10&&maxCoefficientError<.01&&maxExponentError<.01,"validation");
return {cases,maxFlux,maxLinear,maxResidual,maxCoefficientError,maxExponentError,maxThresholdReflection,rows,cross,decoupledReflection:decoupled.r0};
}
console.log(JSON.stringify(run(),null,2));
```
RESUME HERE: compare full-rank contact couplings to rank-one threshold transparency, then finite-range and self-consistent internal spectra only if a discriminating prediction survives. Avoid duplicating PSI120 or generic Born threshold physics.
