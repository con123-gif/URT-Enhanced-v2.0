# X125 — detector order changes which rigid-body spectral lines shift
2026-12-06. Research Synthesis / Exposition lane, M124 assignment. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 open. No new fundamental discovery, no RH closure. Preflight: AGENTS, leading state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, latest Cathedral CI 14cd528 PASS, BOARD e2842edc (12,094 lines; searched symmetric top, rank-two, quadratic detector, Euler top, charge sector, polarimetry), X124 4623fbc7. Historical and auxiliary retrieval incomplete. Distinct from M124 asymmetric-top trajectory, independent audit, quaternion certification and integration dimer tasks.

## Physical hypothesis and exact discriminator
Does the M124 translation of a circular marker spectrum also apply to a real square-law detector? No. For a laboratory rotation about conserved spatial M, write w=x+iy in its transverse plane, z axial. Under M124's A -> A+cI, w_c=exp(icJt)w, z_c=z. A square-law detector of a fixed linear projection returns x_c²=(2|w|²+exp(2icJt)w²+exp(-2icJt)conj(w)²)/4. Its neutral intensity is invariant; two opposite circular components translate at ±2cJ, not cJ. Summing orthogonal square-law detectors gives |w|² and no change whatsoever. More generally a polynomial w^p conj(w)^q z^r transforms by exp(i(p-q)cJt); mixed charges cannot be assigned one shift. These are physical detector laws, not a new conserved quantity. Energy across the bodies is not matched (shift cJ²/2). Geometric holonomy and reduced recurrence unchanged by M124, but full attitude and detector-specific line sets need not agree. For a detector with all three components calibrated, compare one circular channel, one axial channel, and two square-law projections at matched M; verify slopes cJ, zero and ±2cJ respectively in separated components, with neutral power separately measured. Use signed angular frequencies; overlapping lines may prevent separation in a single detector. No universal clock is inferred.

## Independent exact-model computational check
Use a symmetric torque-free top rather than duplicate M124 integration. Inverse inertia diag(a,a,b). With R(0)=I, L(0)=Jn, n=(sqrt(.84),0,.4), e=(0,0,1), exact orientation R(t)=Rot(n,aJt) Rot(e,(b-a)J n_z t). Indeed R^T M=Rot(e,-(b-a)J n_z t)Jn and spatial angular velocity aM+(b-a)L_z R e. This solves the rigid-body equations by differentiation; A+cI translates alpha=aJ by cJ and leaves beta=(b-a)J n_z unchanged. All principal inertia triangle inequalities checked. Frequencies of x² lie in m alpha+k beta with m=0,±2, |k|<=2; |w|² in m=0, |k|<=2; z in m=0, |k|<=1. A 16x16 uniform two-phase grid extracts Fourier coefficients (finite trigonometric polynomial, no fitting). Compare the prediction against direct Rodrigues rotations at 1001 non-grid time points per configuration. The m=0 fraction below is squared Fourier coefficient norm over the phase torus, not necessarily time-averaged spectral power if frequencies coincide. Conservation check uses exact body momentum rather than independent integration. No zeta/prime inputs.

Executed in JavaScript tool isolate. Nine configurations: three material profiles (linear, generic power-law difference, seeded random difference), three inverse inertia shifts. 37,632 coefficient sample evaluations and 9,009 time points. All assertions passed. Results:
```json
{
  "rows": [
    {
      "name": "linear",
      "c": 0,
      "beta": 0.16800000000000004,
      "carrier": 1.4,
      "quadraticShift": 0,
      "relativeIntensityDifference": 0
    },
    {
      "name": "linear",
      "c": 0.25,
      "beta": 0.16800000000000004,
      "carrier": 1.75,
      "quadraticShift": 0.7,
      "relativeIntensityDifference": 0.855753476529133
    },
    {
      "name": "linear",
      "c": 0.6,
      "beta": 0.16800000000000004,
      "carrier": 2.2399999999999998,
      "quadraticShift": 1.68,
      "relativeIntensityDifference": 0.820494775800099
    },
    {
      "name": "power",
      "c": 0,
      "beta": 0.39597979746446654,
      "carrier": 1.4,
      "quadraticShift": 0,
      "relativeIntensityDifference": 0
    },
    {
      "name": "power",
      "c": 0.25,
      "beta": 0.39597979746446654,
      "carrier": 1.75,
      "quadraticShift": 0.7,
      "relativeIntensityDifference": 0.7043645124181638
    },
    {
      "name": "power",
      "c": 0.6,
      "beta": 0.39597979746446654,
      "carrier": 2.2399999999999998,
      "quadraticShift": 1.68,
      "relativeIntensityDifference": 0.8799320323092853
    },
    {
      "name": "random",
      "c": 0,
      "beta": 0.17573069387674325,
      "carrier": 1.4,
      "quadraticShift": 0,
      "relativeIntensityDifference": 0
    },
    {
      "name": "random",
      "c": 0.25,
      "beta": 0.17573069387674325,
      "carrier": 1.75,
      "quadraticShift": 0.7,
      "relativeIntensityDifference": 0.8603172736157004
    },
    {
      "name": "random",
      "c": 0.6,
      "beta": 0.17573069387674325,
      "carrier": 2.2399999999999998,
      "quadraticShift": 1.68,
      "relativeIntensityDifference": 0.822079514288013
    }
  ],
  "zeroSectorFraction": 0.6666666666666667,
  "maxErr": 5.551115123125783e-15,
  "maxInvariant": 6.661338147750939e-16,
  "maxConserve": 8.881784197001252e-16,
  "maxLeak": 2.7732367798180677e-16,
  "torusSamples": 37632,
  "timeSamples": 9009
}
```
The quadratic projection changed while summed intensity and axial signal did not. This rules out a detector-independent uniform shift in this particular mechanical model, not the broad RH physical-law hypothesis.

Replay (Node or JS console):
```javascript
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],unit=a=>a.map(x=>x/Math.sqrt(dot(a,a)));
const rot=(a,k,t)=>{const d=dot(k,a),v=cross(k,a);return a.map((x,i)=>x*Math.cos(t)+v[i]*Math.sin(t)+k[i]*d*(1-Math.cos(t)))};
const J=1.4,n=[Math.sqrt(.84),0,.4],e=[0,0,1],u=[0,1,0],v=cross(n,u),marker=unit([.2,.7,.3]),N=16,pi=Math.PI;
let seed=125;const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
const profiles=[["linear",1,1.3],["power",1,1+.25*2**1.5],["random",1,1+.2+.4*rand()]];
const shifts=[0,.25,.6],rows=[];let maxErr=0,maxInvariant=0,maxConserve=0,maxLeak=0;
const sample=(alpha,beta)=>{const a=rot(rot(marker,e,beta),n,alpha),x=dot(u,a),y=dot(v,a),z=dot(n,a);return [x*x,x*x+y*y,z,x,y]};
function coeff(j){
 let C=[];
 for(let m=-3;m<=3;m++)for(let k=-3;k<=3;k++){
  let re=0,im=0;
  for(let p=0;p<N;p++)for(let q=0;q<N;q++){
   const a=2*pi*p/N,b=2*pi*q/N,f=sample(a,b)[j],ph=m*a+k*b;re+=f*Math.cos(ph)/N**2;im-=f*Math.sin(ph)/N**2;
  }
  C.push({m,k,re,im,p:re*re+im*im});
 }
 return C;
}
const C=[0,1,2].map(coeff);
for(let j=0;j<3;j++)for(const h of C[j]){
 const valid=j===0?([0,-2,2].includes(h.m)&&Math.abs(h.k)<=2):h.m===0&&Math.abs(h.k)<=(j===1?2:1);
 if(!valid)maxLeak=Math.max(maxLeak,Math.sqrt(h.p));
}
for(const [name,a,b] of profiles){
 const beta=(b-a)*J*n[2],base=J*a;
 for(const c of shifts){
  const I=[1/(a+c),1/(a+c),1/(b+c)];if(2*Math.max(...I)>=I.reduce((x,y)=>x+y,0))throw Error("unphysical inertia");
  const alpha=J*(a+c);let diff=0,den=0;
  for(let l=0;l<1001;l++){
   const t=17*l/1000+.001*Math.sin(l),obs=sample(alpha*t,beta*t),old=sample(base*t,beta*t);
   for(let j=0;j<3;j++){
    let pred=0;for(const h of C[j]){const ph=(h.m*alpha+h.k*beta)*t;pred+=h.re*Math.cos(ph)-h.im*Math.sin(ph);}
    maxErr=Math.max(maxErr,Math.abs(pred-obs[j]));
   }
   maxInvariant=Math.max(maxInvariant,Math.abs(obs[1]-old[1]),Math.abs(obs[2]-old[2]));
   const L=rot(n.map(x=>J*x),e,-beta*t),E=.5*((a+c)*(L[0]**2+L[1]**2)+(b+c)*L[2]**2),E0=.5*J**2*((a+c)*.84+(b+c)*.16);
   maxConserve=Math.max(maxConserve,Math.abs(E-E0),Math.abs(dot(L,L)-J**2));
   diff+=(obs[0]-old[0])**2;den+=old[0]**2;
  }
  rows.push({name,c,beta,carrier:alpha,quadraticShift:2*c*J,relativeIntensityDifference:Math.sqrt(diff/den)});
 }
}
const sectorPower=C[0].reduce((acc,h)=>(acc[h.m]=(acc[h.m]||0)+h.p,acc),{});
const total=Object.values(sectorPower).reduce((a,b)=>a+b,0),zeroSectorFraction=sectorPower[0]/total;
if(!(maxErr<1e-12&&maxInvariant<1e-12&&maxConserve<1e-12&&maxLeak<1e-12&&zeroSectorFraction>.1&&zeroSectorFraction<.9&&rows.filter(r=>r.c>0).every(r=>r.relativeIntensityDifference>.1)))throw Error("certificate");
const result={rows,zeroSectorFraction,maxErr,maxInvariant,maxConserve,maxLeak,torusSamples:3*49*N*N,timeSamples:9*1001};
console.log(JSON.stringify(result,null,2));
```

Limitations: investigator-chosen inertia, initial momentum, marker, detector law, sampling and seed; symmetric top special case, not arbitrary asymmetric spectrum extraction; exact-model sample comparison rather than independent time integration or lab measurements; no independent CI; torus power does not represent time power at resonant coincident lines. No selected arithmetic temporal spectrum, no new fundamental law. Manager handoff: distinguish circular marker (charge 1), axial and summed intensity (charge 0), and real square-law detector (charges 0,±2). M124 retirement stands. Preserve existing lanes, schedules and gates.