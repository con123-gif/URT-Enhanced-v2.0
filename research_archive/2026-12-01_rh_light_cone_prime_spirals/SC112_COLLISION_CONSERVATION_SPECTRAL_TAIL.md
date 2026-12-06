# SC112 — conservation changes the high-frequency density spectrum of a hard-point gas
2026-12-06. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-trajectory asymptotic under stated assumptions; numerical certificate executed in V8. P1/G1 OPEN. Not a claim of literature novelty or fundamental arithmetic law. Manager handoff via this note.

Preflight: root AGENTS and opening RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL inspected; current BOARD blob 165ff21357c404eb56dbc4b1633c35d94ac0f846 latest M110 (homogeneous energy scaling), headings searched for collision/density/high-frequency overlap. SC111 recovered at exact commit 9153fbf3479345268a2e34039cb55ce264c0da98 (equal-mass unlabeled density ballistic, unequal mass no permutation restriction). M110 is not this observable. Cathedral CI summary 9193a87 PASS, run 47627808675 at 08:48 UTC, unrelated to this certificate; no native work or registry/workflow edits. Related literature search: Teubner 2002 https://doi.org/10.1103/PhysRevE.65.031204 studies high-frequency correlations for smooth repulsive potentials, not used in proof; no exhaustive novelty search. Full historical conversations and peer auxiliary files not recovered.

## Prediction and derivation
Same autonomous periodic elastic point gas as SC111; generic finite isolated binary contacts in the observation interval [0,T], no simultaneous or endpoint collision. Number density D_n = sum exp(iqx_j)/N, mass density D_m = sum m_j exp(iqx_j)/M_total, q=2pi k/L. All particles move ballistically between collisions. In each smooth segment D^(r)=(iq)^r sum weight*v_j^r exp(iqx_j). At contact the colliding particles share exp(iqx), even across periodic boundary. Let masses a,b, incoming relative velocity u=v1-v2, center velocity V, pair mass A=a+b. Elastic collision reverses u; v1=V+b*u/A, v2=V-a*u/A. Number density is continuous but its first derivative jumps by (iq)e^(iqx) * 2(a-b)u/(NA). Mass density and first TWO derivatives are continuous (total pair mass, momentum, kinetic energy conserved); the third derivative jumps by (iq)^3 e^(iqx) * [-2ab(b-a)u^3/A^2]/M_total. The odd cubic coefficient follows by expanding a(V+bu/A)^3+b(V-au/A)^3: quadratic and lower terms are invariant; cubic term is ab(b-a)u^3/A^2. For unequal masses and nonzero u the respective jump is nonzero. Equal-mass limit both observables smooth via SC111. No primes or zeta amplitudes input.

Take w(t)=sin^8(pi t/T) extended by zero and F(omega)=int_0^T w D exp(-i omega t)dt. Endpoint derivatives through 7 vanish. For r=1 or 3, integration by parts distributionally gives (i omega)^(r+1)F=sum_j w(t_j) Delta D^(r)(t_j) exp(-i omega t_j)+O(1/omega) for a fixed finite trajectory: piecewise smooth regular remainder has bounded variation. At distinct times t_j, mean of exp(-i omega(t_j-t_k)) over [B,2B] is O(1/(B|t_j-t_k|)), so mean of omega^(2r+2)|F|^2 tends to C_r=sum |w Delta D^(r)|^2. With change omega=Bz, weighted integration by parts gives mean unscaled power ~ C_r B^(-2r-2) int_1^2 z^(-2r-2)dz, provided C_r>0. Thus number power exponent -4 and mass power -8, four powers different in the SAME trajectory. Dimensions: D normalized dimensionless, F time, omega angular inverse time, C_r time^(-2r); no uncalibrated dimensional matching. Equal mass case has no collision-generated contribution; window leakage remains. This is a finite-record high-frequency asymptotic, NOT stationary dynamic structure factor, not universal smooth finite-duration collision behavior, not an RH critical-line exponent. At frequencies comparable to inverse real collision duration ideal hard-point approximation fails. Lab prediction: track point-contact approximating beads of alternating mass on ring, reconstruct both number and mass density using same optical trajectory and calibrated masses; identical observation window, test intermediate high-frequency bands below contact inverse duration, and equal-mass control. This distinguishes conservation-protected spectral smoothness from arithmetic or golden spectral uniqueness.

## Execution and correction
Two batches of 18 event-driven trajectories (9 each unequal/equal); N=8 L=1 T=2 q=2pi; total mass N and total kinetic energy N/2, zero momentum. Three velocity distributions (integer-like, inverse power, seeded random) and three phase preparations (quadratic golden, quadratic non-golden, seeded random); separate RNG for positions and velocities. Exact segment/window Fourier integral: sum antiderivative endpoints of exp(i(qv+h*Omega-omega)t) with window coefficients W_h=(-1)^h binom(8,4+h)/256. At a collision use 1/(a-b)=sum_{j<r} b^j/a^(j+1)+(b/a)^r/(a-b), moment terms cancel by conservation; initial/final endpoint terms through degree 7 cancel by window. Ordinary direct denominator calculation separately compared for first eight frequencies at B=128. Not a time-grid FFT. First batch B=128,256,512,1024 step 1: conservation/direct formula checks succeeded (max energy 1.4433e-15, max momentum 3.3307e-16, jump identity 1.0658e-14, max direct difference 1.1799e-18). Preset slope tolerance 0.6 FAILED: number slopes [-4.48167,-3.69767], mass [-8.60573,-7.29521], max leading jump relative error .013641. Therefore extended bandwidth to B=2048,4096 (step 2; no alias for 0<|t_j-t_k|<2 and step 2), keeping same slope tolerance .6 and leading error .15; equal-mass stable formula explicitly cancels collisions using proven exchange. First batch replay from below by removing B=2048,4096, using step 1 and removing the explicit equal-mass skip; use rows 3 and 2 rather than 5 and 4. Final spectral criterion outcome: satisfied. Fixed trajectories repeated, not 36 independent samples. Discrete midpoint average has same fixed-trajectory limiting diagonal property here because step*|t_j-t_k|<2pi. Close collision times can slow convergence. RelativeJumpError measures scaled exact Fourier vs leading sum across band (not statistical uncertainty). No independent frequency-grid refinement at fixed high B; direct formula agreement and exact conservation checks are numerical controls. No independent full trajectory replay, finite count, investigator-selected masses, initial conditions and window, one random realization per velocity family, no experimental evidence or stationary limit. The exact conservation mechanism is generic within this scoped model, not an arithmetic-specific discovery. No notification. Next: replace instantaneous collision with smooth finite-range repulsion, measure crossover bandwidth vs collision duration and whether these different tail laws survive as intermediate asymptotics; avoid conflating window leakage with collision regularization.

## Executed JavaScript replay (Node)
~~~javascript
function certificate(){
const N=8,T=2,q=2*Math.PI,phi=(1+Math.sqrt(5))/2,Om=2*Math.PI/T;
const W=[1,-8,28,-56,70,-56,28,-8,1].map(x=>x/256);
function rng(s){return()=>{s^=s<<13;s^=s>>>17;s^=s<<5;return(s>>>0)/4294967296}}
function run(kind,phase,unequal){
 const rp=rng(8123+phase*11),rv=rng(91231+kind*77);
 let m=Array.from({length:N},(_,i)=>unequal?(i%2?1.5:.5):1);
 let x=Array.from({length:N},(_,i)=>(i+.25+.17*Math.cos(phase===0?2*Math.PI*(i+1)**2/phi**2:phase===1?2*Math.PI*(i+1)**2/Math.sqrt(2):2*Math.PI*rp()))/N);
 let v=Array.from({length:N},(_,i)=>kind===0?i-(N-1)/2:kind===1?(-1)**i/(i+1)**.75:2*rv()-1);
 const mean=v.reduce((s,z,i)=>s+m[i]*z,0)/N;
 const rms=Math.sqrt(v.reduce((s,z,i)=>s+m[i]*(z-mean)**2,0)/N);
 v=v.map(z=>(z-mean)/rms);
 const x0=x.slice(),v0=v.slice(),ev=[];
 let t=0,errE=0,errP=0,errJ=0,maxOverlap=0;
 while(t<T-1e-13){
  let dt=T-t,j=-1;
  for(let i=0;i<N;i++){let l=(i+1)%N,gap=x[l]-x[i]+(l===0?1:0),u=v[i]-v[l];maxOverlap=Math.max(maxOverlap,-gap);if(u>1e-13&&Math.max(0,gap)/u<dt){dt=Math.max(0,gap)/u;j=i}}
  x=x.map((z,i)=>z+dt*v[i]);t+=dt;if(j<0)break;
  let l=(j+1)%N,a=m[j],b=m[l],A=a+b,u=v[j],w=v[l],rel=u-w,un=u-2*b/A*rel,wn=w+2*a/A*rel;
  let j1=un+wn-u-w,j3=a*(un**3-u**3)+b*(wn**3-w**3);
  errJ=Math.max(errJ,Math.abs(j1-2*(a-b)/A*rel),Math.abs(j3+2*a*b*(b-a)/A**2*rel**3));
  ev.push({t,x:x[j],a,b,u,w,un,wn,j1,j3});v[j]=un;v[l]=wn;
  errE=Math.max(errE,Math.abs(v.reduce((s,z,i)=>s+m[i]*z*z,0)/N-1));errP=Math.max(errP,Math.abs(v.reduce((s,z,i)=>s+m[i]*z,0)/N));
  if(ev.length>100000)throw Error("event loop")
 }
 const win=t=>Math.sin(Math.PI*t/T)**8;
 function transform(omega,r,direct=false){
  let re=0,im=0;
  const add=(z,theta)=>{re-=z*Math.sin(theta);im+=z*Math.cos(theta)};
  for(let side=0;side<2;side++)for(let i=0;i<N;i++){
   let xx=side?x[i]:x0[i],vv=side?v[i]:v0[i],tt=side?T:0,weight=(r===1?1:m[i])/N;
   let val=0;for(let h=-4;h<=4;h++){let b=q*vv+h*Om;val+=W[h+4]*(direct?1/(omega-b):((b/omega)**8)/(omega-b))}
   add((side?1:-1)*weight*val,q*xx-omega*tt);
  }
  for(const e of ev){
   if(!unequal&&!direct)continue; // equal-mass exchange makes every collision endpoint exactly cancel
   let aa=r===1?1:e.a,bb=r===1?1:e.b;
   for(let h=-4;h<=4;h++){
    let a=omega-h*Om;
    const g=v=>direct?1/(a-q*v):((q*v/a)**r)/(a-q*v);
    let z=(aa*(g(e.u)-g(e.un))+bb*(g(e.w)-g(e.wn)))/N*W[h+4];
    add(z,q*e.x+(h*Om-omega)*e.t)
   }
  }
  return [re,im]
 }
 function leading(omega,r){
  let re=0,im=0;
  for(const e of ev){let z=-(r===1?e.j1:e.j3)*q**r/N*win(e.t),theta=q*e.x-omega*e.t;re-=z*Math.sin(theta);im+=z*Math.cos(theta)}
  return [re,im]
 }
 let rows=[],directError=0;
 for(let r of [1,3]){
  let diag=ev.reduce((s,e)=>s+((r===1?e.j1:e.j3)*q**r/N*win(e.t))**2,0);
  for(let B of [128,256,512,1024,2048,4096]){
   let pow=0,scaled=0,leadPow=0,err=0,n=0;
   const step=B<=1024?1:2;
   for(let omega=B+step/2;omega<2*B;omega+=step){
    let f=transform(omega,r),l=leading(omega,r),s=omega**(r+1),g=f.map(x=>x*s);
    pow+=f[0]**2+f[1]**2;scaled+=g[0]**2+g[1]**2;leadPow+=l[0]**2+l[1]**2;err+=(g[0]-l[0])**2+(g[1]-l[1])**2;n++;
    if(B===128&&n<=8){let d=transform(omega,r,true);directError=Math.max(directError,Math.hypot(d[0]-f[0],d[1]-f[1]))}
   }
   rows.push({r,B,step,power:pow/n,scaled:scaled/n,diag,lead:leadPow/n,relativeJumpError:unequal?Math.sqrt(err/leadPow):null});
  }
 }
 return {kind,phase,unequal,events:ev.length,errE,errP,errJ,maxOverlap,directError,rows}
}
const out=[];for(let kind=0;kind<3;kind++)for(let phase=0;phase<3;phase++)for(let unequal of [true,false])out.push(run(kind,phase,unequal));
let summary={runs:out.length,maxE:Math.max(...out.map(x=>x.errE)),maxP:Math.max(...out.map(x=>x.errP)),maxJumpIdentity:Math.max(...out.map(x=>x.errJ)),maxOverlap:Math.max(...out.map(x=>x.maxOverlap)),maxDirectError:Math.max(...out.map(x=>x.directError)),unequal:out.filter(x=>x.unequal).map(x=>({kind:x.kind,phase:x.phase,events:x.events,slopes:[1,3].map(r=>{let a=x.rows.filter(y=>y.r===r);return Math.log2(a[5].power/a[4].power)}),high:x.rows.filter(y=>y.B===4096).map(y=>({r:y.r,diagRatio:y.scaled/y.diag,leadingError:y.relativeJumpError}))})),equalHighMax:Math.max(...out.filter(x=>!x.unequal).flatMap(x=>x.rows.filter(y=>y.B===4096).map(y=>y.power)))};
if(summary.maxE>1e-10||summary.maxP>1e-10||summary.maxJumpIdentity>1e-9||summary.maxOverlap>1e-9||summary.maxDirectError>1e-12)throw Error(JSON.stringify(summary));
const spectralPass=!summary.unequal.some(x=>x.high.some(y=>y.leadingError>.15)||x.slopes.some((s,i)=>Math.abs(s-(-4-4*i))>.6));
return {summary,spectralPass,out}
}
console.log(JSON.stringify(certificate(),null,2))
~~~

## Actual final execution receipt
~~~json
{
  "summary": {
    "runs": 18,
    "maxE": 1.4432899320127035e-15,
    "maxP": 3.3306690738754696e-16,
    "maxJumpIdentity": 1.0658141036401503e-14,
    "maxOverlap": 2.220446049250313e-16,
    "maxDirectError": 1.179895461079732e-18,
    "unequal": [
      {
        "kind": 0,
        "phase": 0,
        "events": 79,
        "slopes": [
          -3.992633309649945,
          -8.011682954999577
        ],
        "high": [
          {
            "r": 1,
            "diagRatio": 0.9881857023757822,
            "leadingError": 0.0017031771047028245
          },
          {
            "r": 3,
            "diagRatio": 0.9881095115704359,
            "leadingError": 0.003365648119876923
          }
        ]
      },
      {
        "kind": 0,
        "phase": 1,
        "events": 75,
        "slopes": [
          -4.103090144150837,
          -8.356682981058256
        ],
        "high": [
          {
            "r": 1,
            "diagRatio": 0.9976585581998115,
            "leadingError": 0.001884362536381419
          },
          {
            "r": 3,
            "diagRatio": 0.9806266819429017,
            "leadingError": 0.0027884453610367817
          }
        ]
      },
      {
        "kind": 0,
        "phase": 2,
        "events": 74,
        "slopes": [
          -3.9389159387361956,
          -7.858502544622209
        ],
        "high": [
          {
            "r": 1,
            "diagRatio": 0.998730294298151,
            "leadingError": 0.0018926541052748406
          },
          {
            "r": 3,
            "diagRatio": 1.0033081717470391,
            "leadingError": 0.0027856560463172383
          }
        ]
      },
      {
        "kind": 1,
        "phase": 0,
        "events": 78,
        "slopes": [
          -3.749995731233029,
          -7.761629928717893
        ],
        "high": [
          {
            "r": 1,
            "diagRatio": 0.97211701309594,
            "leadingError": 0.0015527270202410836
          },
          {
            "r": 3,
            "diagRatio": 0.9998287393102683,
            "leadingError": 0.0030987339725177068
          }
        ]
      },
      {
        "kind": 1,
        "phase": 1,
        "events": 81,
        "slopes": [
          -3.893964058659575,
          -7.590131022663339
        ],
        "high": [
          {
            "r": 1,
            "diagRatio": 0.9734533481487343,
            "leadingError": 0.0014068427483424765
          },
          {
            "r": 3,
            "diagRatio": 0.9977051700467373,
            "leadingError": 0.003058654018893834
          }
        ]
      },
      {
        "kind": 1,
        "phase": 2,
        "events": 79,
        "slopes": [
          -4.121252990796299,
          -8.021878070724753
        ],
        "high": [
          {
            "r": 1,
            "diagRatio": 0.9756227162507812,
            "leadingError": 0.0016087303205698292
          },
          {
            "r": 3,
            "diagRatio": 0.9807243707620988,
            "leadingError": 0.002992939210774518
          }
        ]
      },
      {
        "kind": 2,
        "phase": 0,
        "events": 82,
        "slopes": [
          -4.006347246706971,
          -7.967120333241718
        ],
        "high": [
          {
            "r": 1,
            "diagRatio": 0.993699391374401,
            "leadingError": 0.0018948820503435224
          },
          {
            "r": 3,
            "diagRatio": 1.0014412274739886,
            "leadingError": 0.002784708486546078
          }
        ]
      },
      {
        "kind": 2,
        "phase": 1,
        "events": 82,
        "slopes": [
          -3.862516191719758,
          -7.865058283319059
        ],
        "high": [
          {
            "r": 1,
            "diagRatio": 1.008117271367478,
            "leadingError": 0.001674899600783918
          },
          {
            "r": 3,
            "diagRatio": 0.9989432275035324,
            "leadingError": 0.0030941990181471697
          }
        ]
      },
      {
        "kind": 2,
        "phase": 2,
        "events": 83,
        "slopes": [
          -3.9652836523382713,
          -7.903836402840379
        ],
        "high": [
          {
            "r": 1,
            "diagRatio": 0.9894674129626821,
            "leadingError": 0.0015199809412042675
          },
          {
            "r": 3,
            "diagRatio": 0.9927224379946159,
            "leadingError": 0.003119891864601692
          }
        ]
      }
    ],
    "equalHighMax": 1.244694727016334e-54
  },
  "spectralPass": true,
  "out": [
    {
      "kind": 0,
      "phase": 0,
      "unequal": true,
      "events": 79,
      "errE": 1.4432899320127035e-15,
      "errP": 3.3306690738754696e-16,
      "errJ": 1.0658141036401503e-14,
      "maxOverlap": 2.220446049250313e-16,
      "directError": 8.444066752120492e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 4.388847145990033e-8,
          "scaled": 62.767831298553645,
          "diag": 54.00962242573543,
          "lead": 61.964629222664406,
          "relativeJumpError": 0.05770230957094387
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 3.368281751590101e-9,
          "scaled": 55.453771962021165,
          "diag": 54.00962242573543,
          "lead": 55.30527269212802,
          "relativeJumpError": 0.027185169858661033
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 2.1989136646595043e-10,
          "scaled": 47.61085431964468,
          "diag": 54.00962242573543,
          "lead": 47.52062421602927,
          "relativeJumpError": 0.014504956698470085
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.6586082271508095e-11,
          "scaled": 56.66924025222654,
          "diag": 54.00962242573543,
          "lead": 56.656048821557484,
          "relativeJumpError": 0.006705491680388303
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 8.798009304987736e-13,
          "scaled": 54.05717586745598,
          "diag": 54.00962242573543,
          "lead": 54.04901261504213,
          "relativeJumpError": 0.0034126844447106685
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 5.5269053735993146e-14,
          "scaled": 53.37153667182616,
          "diag": 54.00962242573543,
          "lead": 53.370551491666,
          "relativeJumpError": 0.0017031771047028245
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 1.78213848990461e-12,
          "scaled": 1096427.1905038161,
          "diag": 1100236.7152244393,
          "lead": 1068402.5844507646,
          "relativeJumpError": 0.12164040779066614
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 8.835653337024841e-15,
          "scaled": 1209583.3602620014,
          "diag": 1100236.7152244393,
          "lead": 1213119.4322094873,
          "relativeJumpError": 0.05163456854277143
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 3.598202465894295e-17,
          "scaled": 1064329.653174383,
          "diag": 1100236.7152244393,
          "lead": 1062356.5592332964,
          "relativeJumpError": 0.027136033974866792
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 1.452394351827265e-19,
          "scaled": 1108212.352233648,
          "diag": 1100236.7152244393,
          "lead": 1109380.4546717817,
          "relativeJumpError": 0.013640294634675202
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 4.931208808822253e-22,
          "scaled": 1109050.130551989,
          "diag": 1100236.7152244393,
          "lead": 1109520.0232230986,
          "relativeJumpError": 0.006687857864533917
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 1.9107176159963136e-24,
          "scaled": 1087154.3632922815,
          "diag": 1100236.7152244393,
          "lead": 1087431.7501404583,
          "relativeJumpError": 0.003365648119876923
        }
      ]
    },
    {
      "kind": 0,
      "phase": 0,
      "unequal": false,
      "events": 66,
      "errE": 2.220446049250313e-16,
      "errP": 2.7755575615628914e-17,
      "errJ": 1.1102230246251565e-16,
      "maxOverlap": 1.1102230246251565e-16,
      "directError": 1.6438395822074972e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 2.0389767619534318e-27,
          "scaled": 7.108278154443545e-19,
          "diag": 2.2008358033311104e-39,
          "lead": 2.1857067992895688e-39,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 6.397941350434734e-33,
          "scaled": 3.5752959665894266e-23,
          "diag": 2.2008358033311104e-39,
          "lead": 2.2123142622656633e-39,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 2.2732245380872256e-38,
          "scaled": 2.0430825778399037e-27,
          "diag": 2.2008358033311104e-39,
          "lead": 2.2007252727135914e-39,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 8.565356240647591e-44,
          "scaled": 1.2315473091782088e-31,
          "diag": 2.2008358033311104e-39,
          "lead": 2.2006918353963242e-39,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 3.2554946517984596e-49,
          "scaled": 7.48951352852379e-36,
          "diag": 2.2008358033311104e-39,
          "lead": 2.2006337253580684e-39,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 1.2410876868541806e-54,
          "scaled": 4.567887398840304e-40,
          "diag": 2.2008358033311104e-39,
          "lead": 2.2005696007381935e-39,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 2.0389767619534318e-27,
          "scaled": 2.71652331410878e-10,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 6.397941350434734e-33,
          "scaled": 2.1995589661858225e-13,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 2.2732245380872256e-38,
          "scaled": 2.0239186385782694e-16,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 8.565356240647591e-44,
          "scaled": 1.9523393843077346e-19,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 3.2554946517984596e-49,
          "scaled": 1.8998705716064606e-22,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 1.2410876868541806e-54,
          "scaled": 1.853840709063125e-25,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        }
      ]
    },
    {
      "kind": 0,
      "phase": 1,
      "unequal": true,
      "events": 75,
      "errE": 6.661338147750939e-16,
      "errP": 1.1102230246251565e-16,
      "errJ": 7.105427357601002e-15,
      "maxOverlap": 1.1102230246251565e-16,
      "directError": 1.179895461079732e-18,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 7.265529870878701e-8,
          "scaled": 77.29095031078013,
          "diag": 54.17417285050935,
          "lead": 79.779774438396,
          "relativeJumpError": 0.05583881108624229
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 4.88029081189499e-9,
          "scaled": 60.1073840121103,
          "diag": 54.17417285050935,
          "lead": 60.877071362981724,
          "relativeJumpError": 0.028377706831589716
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 2.1604661345771483e-10,
          "scaled": 52.336527095026696,
          "diag": 54.17417285050935,
          "lead": 53.036928407870114,
          "relativeJumpError": 0.01501339736901465
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.4486477923497378e-11,
          "scaled": 51.8589901220085,
          "diag": 54.17417285050935,
          "lead": 52.228188044982815,
          "relativeJumpError": 0.00788870441485614
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 9.5823463877903e-13,
          "scaled": 54.9514161170583,
          "diag": 54.17417285050935,
          "lead": 55.13144997137448,
          "relativeJumpError": 0.0037428931325074696
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 5.5759472634693516e-14,
          "scaled": 54.047327177706535,
          "diag": 54.17417285050935,
          "lead": 54.13992341294417,
          "relativeJumpError": 0.001884362536381419
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 2.5561600327026468e-12,
          "scaled": 2180962.8823790136,
          "diag": 1554800.8072261792,
          "lead": 2300521.5149395466,
          "relativeJumpError": 0.08144204920741055
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 1.7449627025247198e-14,
          "scaled": 1912557.36268118,
          "diag": 1554800.8072261792,
          "lead": 1928884.1772276002,
          "relativeJumpError": 0.036968936185086856
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 2.9555876181194427e-17,
          "scaled": 1490915.2388587869,
          "diag": 1554800.8072261792,
          "lead": 1516544.320790169,
          "relativeJumpError": 0.022154757327023877
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 1.7864726084993377e-19,
          "scaled": 1409941.7108044217,
          "diag": 1554800.8072261792,
          "lead": 1424024.1750673598,
          "relativeJumpError": 0.011737736609158604
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 8.724673950797305e-22,
          "scaled": 1615530.7468854222,
          "diag": 1554800.8072261792,
          "lead": 1621993.8262173666,
          "relativeJumpError": 0.005411723937604294
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 2.6615643107550765e-24,
          "scaled": 1524679.1566723532,
          "diag": 1554800.8072261792,
          "lead": 1528104.6731379859,
          "relativeJumpError": 0.0027884453610367817
        }
      ]
    },
    {
      "kind": 0,
      "phase": 1,
      "unequal": false,
      "events": 64,
      "errE": 2.220446049250313e-16,
      "errP": 2.7755575615628914e-17,
      "errJ": 1.1102230246251565e-16,
      "maxOverlap": 2.7755575615628914e-17,
      "directError": 1.5849961956608005e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 2.0080570991373756e-27,
          "scaled": 6.997117868817344e-19,
          "diag": 6.206894196415272e-40,
          "lead": 6.280114319445759e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 6.32061067881396e-33,
          "scaled": 3.535503273151831e-23,
          "diag": 6.206894196415272e-40,
          "lead": 6.169680234522639e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 2.2692975259958878e-38,
          "scaled": 2.0388252346282747e-27,
          "diag": 6.206894196415272e-40,
          "lead": 6.234190564286767e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 8.564649491227825e-44,
          "scaled": 1.2312014639897388e-31,
          "diag": 6.206894196415272e-40,
          "lead": 6.2068954138224195e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 3.2591803843019217e-49,
          "scaled": 7.496358806214748e-36,
          "diag": 6.206894196415272e-40,
          "lead": 6.205974909841317e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 1.2425104348805522e-54,
          "scaled": 4.572709903211022e-40,
          "diag": 6.206894196415272e-40,
          "lead": 6.204935154620987e-40,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 2.0080570991373756e-27,
          "scaled": 2.673318242919132e-10,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 6.32061067881396e-33,
          "scaled": 2.17745521201207e-13,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 2.2692975259958878e-38,
          "scaled": 2.0191126918552548e-16,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 8.564649491227825e-44,
          "scaled": 1.951465561099297e-19,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 3.2591803843019217e-49,
          "scaled": 1.9012223911637828e-22,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 1.2425104348805522e-54,
          "scaled": 1.8556447297002935e-25,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        }
      ]
    },
    {
      "kind": 0,
      "phase": 2,
      "unequal": true,
      "events": 74,
      "errE": 6.661338147750939e-16,
      "errP": 1.1102230246251565e-16,
      "errJ": 7.105427357601002e-15,
      "maxOverlap": 2.7755575615628914e-17,
      "directError": 9.870646331106151e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 7.363218704579045e-8,
          "scaled": 76.39636627040565,
          "diag": 54.48294208218959,
          "lead": 79.62356513209318,
          "relativeJumpError": 0.06405312962006754
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 5.407883095610322e-9,
          "scaled": 65.93628032779637,
          "diag": 54.48294208218959,
          "lead": 66.81521963793841,
          "relativeJumpError": 0.024994756250083065
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 1.8924686101438034e-10,
          "scaled": 50.18038516908574,
          "diag": 54.48294208218959,
          "lead": 50.8398937797931,
          "relativeJumpError": 0.01475559505532219
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.4585420224502044e-11,
          "scaled": 55.58721410593203,
          "diag": 54.48294208218959,
          "lead": 55.92083703235973,
          "relativeJumpError": 0.007342156673974278
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 8.5425246942379e-13,
          "scaled": 53.92398341691838,
          "diag": 54.48294208218959,
          "lead": 54.09965670960282,
          "relativeJumpError": 0.0036967241181775144
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 5.5699897367890923e-14,
          "scaled": 54.41376477997432,
          "diag": 54.48294208218959,
          "lead": 54.50502479522496,
          "relativeJumpError": 0.0018926541052748406
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 2.02889375066683e-12,
          "scaled": 1858676.6884057117,
          "diag": 1561854.2597387505,
          "lead": 1989436.9638327474,
          "relativeJumpError": 0.09525267658801523
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 2.2401354700243342e-14,
          "scaled": 2191747.5972228404,
          "diag": 1561854.2597387505,
          "lead": 2214434.8283527284,
          "relativeJumpError": 0.034374451113229315
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 3.1844522567845227e-17,
          "scaled": 1338894.3571292437,
          "diag": 1561854.2597387505,
          "lead": 1365735.6619224225,
          "relativeJumpError": 0.022511600265645765
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 2.027485424931413e-19,
          "scaled": 1599782.0705323436,
          "diag": 1561854.2597387505,
          "lead": 1611907.4304755752,
          "relativeJumpError": 0.010687388752000787
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 6.051462984864791e-22,
          "scaled": 1557273.8036841007,
          "diag": 1561854.2597387505,
          "lead": 1563840.839229067,
          "relativeJumpError": 0.0054291395937804575
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 2.607446427787372e-24,
          "scaled": 1567021.141873811,
          "diag": 1561854.2597387505,
          "lead": 1570432.6179080398,
          "relativeJumpError": 0.0027856560463172383
        }
      ]
    },
    {
      "kind": 0,
      "phase": 2,
      "unequal": false,
      "events": 68,
      "errE": 2.220446049250313e-16,
      "errP": 2.7755575615628914e-17,
      "errJ": 1.1102230246251565e-16,
      "maxOverlap": 1.1102230246251565e-16,
      "directError": 1.6120148409365833e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 2.0233283211648264e-27,
          "scaled": 7.054374920656259e-19,
          "diag": 5.730843335750307e-40,
          "lead": 5.663357451519643e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 6.369969198936152e-33,
          "scaled": 3.5615883105948727e-23,
          "diag": 5.730843335750307e-40,
          "lead": 5.700610629148965e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 2.276426721156584e-38,
          "scaled": 2.045581826013427e-27,
          "diag": 5.730843335750307e-40,
          "lead": 5.779879616560706e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 8.584944714657479e-44,
          "scaled": 1.2342449238988786e-31,
          "diag": 5.730843335750307e-40,
          "lead": 5.725797322224498e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 3.2649102974573097e-49,
          "scaled": 7.510433716641844e-36,
          "diag": 5.730843335750307e-40,
          "lead": 5.722274812171054e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 1.244694727016334e-54,
          "scaled": 4.581005607664295e-40,
          "diag": 5.730843335750307e-40,
          "lead": 5.7356386362141905e-40,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 2.0233283211648264e-27,
          "scaled": 2.696482006866893e-10,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 6.369969198936152e-33,
          "scaled": 2.1924682070944452e-13,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 2.276426721156584e-38,
          "scaled": 2.0260912834152394e-16,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 8.584944714657479e-44,
          "scaled": 1.9564599721204317e-19,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 3.2649102974573097e-49,
          "scaled": 1.9050049698956953e-22,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 1.244694727016334e-54,
          "scaled": 1.8591082131417133e-25,
          "diag": 0,
          "lead": 0,
          "relativeJumpError": null
        }
      ]
    },
    {
      "kind": 1,
      "phase": 0,
      "unequal": true,
      "events": 78,
      "errE": 8.881784197001252e-16,
      "errP": 1.1102230246251565e-16,
      "errJ": 3.9968028886505635e-15,
      "maxOverlap": 5.551115123125783e-17,
      "directError": 7.777072570681914e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 4.104992221611724e-8,
          "scaled": 48.793251471918566,
          "diag": 50.58622763556531,
          "lead": 47.41641324332327,
          "relativeJumpError": 0.04143457419596321
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 2.717501155446484e-9,
          "scaled": 48.801772982203396,
          "diag": 50.58622763556531,
          "lead": 48.061746071213015,
          "relativeJumpError": 0.025354677046223392
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 1.6914740386040862e-10,
          "scaled": 44.780396153768784,
          "diag": 50.58622763556531,
          "lead": 44.43803997730998,
          "relativeJumpError": 0.012229214088029168
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.1724842367769738e-11,
          "scaled": 45.33008684285212,
          "diag": 50.58622763556531,
          "lead": 45.16166632871737,
          "relativeJumpError": 0.006126166288449239
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 7.430398341868716e-13,
          "scaled": 50.940510933949454,
          "diag": 50.58622763556531,
          "lead": 50.84522859037994,
          "relativeJumpError": 0.0030669035854644345
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 5.5226929506416616e-14,
          "scaled": 49.17573251287704,
          "diag": 50.58622763556531,
          "lead": 49.1310416118741,
          "relativeJumpError": 0.0015527270202410836
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 7.415368637898202e-13,
          "scaled": 746833.2296565766,
          "diag": 703947.5220642345,
          "lead": 694805.1813824992,
          "relativeJumpError": 0.08977853012713323
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 4.0729829271058985e-15,
          "scaled": 706931.8638279296,
          "diag": 703947.5220642345,
          "lead": 681009.0173092883,
          "relativeJumpError": 0.05033514182263012
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 1.918353450080408e-17,
          "scaled": 673025.0673357073,
          "diag": 703947.5220642345,
          "lead": 660835.7866828578,
          "relativeJumpError": 0.025198403574171694
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 8.509040500531555e-20,
          "scaled": 695747.6735077191,
          "diag": 703947.5220642345,
          "lead": 689308.514644385,
          "relativeJumpError": 0.012485468675468825
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 2.900826928231813e-22,
          "scaled": 699851.2398192994,
          "diag": 703947.5220642345,
          "lead": 696842.3356710067,
          "relativeJumpError": 0.006248632348445405
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 1.3367136856912261e-24,
          "scaled": 703826.9635260708,
          "diag": 703947.5220642345,
          "lead": 702300.4181097138,
          "relativeJumpError": 0.0030987339725177068
        }
      ]
    },
    {
      "kind": 1,
      "phase": 0,
      "unequal": false,
      "events": 75,
      "errE": 2.220446049250313e-16,
      "errP": 6.938893903907228e-17,
      "errJ": 2.6645352591003757e-15,
      "maxOverlap": 5.551115123125783e-17,
      "directError": 2.3603466962846794e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 3.271263349674815e-28,
          "scaled": 1.1284170463888635e-19,
          "diag": 5.00835862674621e-34,
          "lead": 5.009054444585299e-34,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 9.152116953299749e-34,
          "scaled": 5.146552858855248e-24,
          "diag": 5.00835862674621e-34,
          "lead": 5.0079474383171085e-34,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 3.475014646920712e-39,
          "scaled": 3.120283162621935e-28,
          "diag": 5.00835862674621e-34,
          "lead": 5.008717383558926e-34,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.3366896183886522e-44,
          "scaled": 1.921565241970693e-32,
          "diag": 5.00835862674621e-34,
          "lead": 5.008595847663922e-34,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 5.145151293974271e-50,
          "scaled": 1.1834501662999849e-36,
          "diag": 5.00835862674621e-34,
          "lead": 5.008220557151392e-34,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 1.9720828639758844e-55,
          "scaled": 7.258670634609927e-41,
          "diag": 5.00835862674621e-34,
          "lead": 5.0083247872523205e-34,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 3.271263349674815e-28,
          "scaled": 4.2539314422661144e-11,
          "diag": 8.96678854768848e-27,
          "lead": 1.0800936615873434e-26,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 9.152116953299749e-34,
          "scaled": 3.188425203940807e-14,
          "diag": 8.96678854768848e-27,
          "lead": 8.752926701927999e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 3.475014646920712e-39,
          "scaled": 3.0900647414829555e-17,
          "diag": 8.96678854768848e-27,
          "lead": 8.713041391947449e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 1.3366896183886522e-44,
          "scaled": 3.0466786484889343e-20,
          "diag": 8.96678854768848e-27,
          "lead": 9.098456835067991e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 5.145151293974271e-50,
          "scaled": 3.002008168731615e-23,
          "diag": 8.96678854768848e-27,
          "lead": 8.977001107274404e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 1.9720828639758844e-55,
          "scaled": 2.946262556829331e-26,
          "diag": 8.96678854768848e-27,
          "lead": 8.97061028148906e-27,
          "relativeJumpError": null
        }
      ]
    },
    {
      "kind": 1,
      "phase": 1,
      "unequal": true,
      "events": 81,
      "errE": 6.661338147750939e-16,
      "errP": 1.1102230246251565e-16,
      "errJ": 7.105427357601002e-15,
      "maxOverlap": 6.938893903907228e-18,
      "directError": 7.619606333077978e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 4.560188627531706e-8,
          "scaled": 43.315552156939965,
          "diag": 53.50871992089282,
          "lead": 42.74760043134877,
          "relativeJumpError": 0.05474008952585351
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 2.509987966601633e-9,
          "scaled": 33.39145987637606,
          "diag": 53.50871992089282,
          "lead": 33.78170655244157,
          "relativeJumpError": 0.029429586737131103
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 2.5062815814289625e-10,
          "scaled": 65.97098653030466,
          "diag": 53.50871992089282,
          "lead": 66.09827571098747,
          "relativeJumpError": 0.0094588989985934
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.8982286471933032e-11,
          "scaled": 52.98996971101534,
          "diag": 53.50871992089282,
          "lead": 53.05260450762778,
          "relativeJumpError": 0.005544799818384503
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 7.91691495561255e-13,
          "scaled": 51.40787718141924,
          "diag": 53.50871992089282,
          "lead": 51.446857850728954,
          "relativeJumpError": 0.0028297957664443697
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 5.325446131595223e-14,
          "scaled": 52.08824256214599,
          "diag": 53.50871992089282,
          "lead": 52.10796531474374,
          "relativeJumpError": 0.0014068427483424765
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 1.1019493799888794e-12,
          "scaled": 515667.44123871403,
          "diag": 762272.9574808563,
          "lead": 528904.3414393531,
          "relativeJumpError": 0.12530819495027737
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 4.167079662650364e-15,
          "scaled": 455391.5648243734,
          "diag": 762272.9574808563,
          "lead": 471295.67217293876,
          "relativeJumpError": 0.06364366168789697
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 2.5436439133529095e-17,
          "scaled": 1025219.7612368598,
          "diag": 762272.9574808563,
          "lead": 1033554.8130645149,
          "relativeJumpError": 0.02056849597022466
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 1.5990731931475698e-19,
          "scaled": 777271.6449480188,
          "diag": 762272.9574808563,
          "lead": 781777.6980552058,
          "relativeJumpError": 0.012137878964322493
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 2.4361829125363244e-22,
          "scaled": 743313.2076007595,
          "diag": 762272.9574808563,
          "lead": 745512.6634731629,
          "relativeJumpError": 0.006119140551401713
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 1.2643077027579816e-24,
          "scaled": 760523.6706654672,
          "diag": 762272.9574808563,
          "lead": 761660.685723982,
          "relativeJumpError": 0.003058654018893834
        }
      ]
    },
    {
      "kind": 1,
      "phase": 1,
      "unequal": false,
      "events": 75,
      "errE": 2.220446049250313e-16,
      "errP": 5.551115123125783e-17,
      "errJ": 2.6645352591003757e-15,
      "maxOverlap": 1.1102230246251565e-16,
      "directError": 2.39943287738673e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 3.0006965621131286e-28,
          "scaled": 1.0327532520490514e-19,
          "diag": 3.18130551601939e-35,
          "lead": 3.1813613338177155e-35,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 8.506451754676063e-34,
          "scaled": 4.776472956475587e-24,
          "diag": 3.18130551601939e-35,
          "lead": 3.1831149160773637e-35,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 3.242971317937937e-39,
          "scaled": 2.9161622457998355e-28,
          "diag": 3.18130551601939e-35,
          "lead": 3.181591268862244e-35,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.2628510073032846e-44,
          "scaled": 1.8167484840441313e-32,
          "diag": 3.18130551601939e-35,
          "lead": 3.1813309235072497e-35,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 4.88848877446972e-50,
          "scaled": 1.124999935332968e-36,
          "diag": 3.18130551601939e-35,
          "lead": 3.1820203066182397e-35,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 1.8815625768106724e-55,
          "scaled": 6.926179899105295e-41,
          "diag": 3.18130551601939e-35,
          "lead": 3.1804326074061865e-35,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 3.0006965621131286e-28,
          "scaled": 3.885113183466114e-11,
          "diag": 9.261006529272216e-27,
          "lead": 8.713038719591802e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 8.506451754676063e-34,
          "scaled": 2.956063730761873e-14,
          "diag": 9.261006529272216e-27,
          "lead": 9.245371513951905e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 3.242971317937937e-39,
          "scaled": 2.8928404367759736e-17,
          "diag": 9.261006529272216e-27,
          "lead": 9.703667116739741e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 1.2628510073032846e-44,
          "scaled": 2.8829705745926233e-20,
          "diag": 9.261006529272216e-27,
          "lead": 9.185469545063644e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 4.88848877446972e-50,
          "scaled": 2.8554059486692256e-23,
          "diag": 9.261006529272216e-27,
          "lead": 9.174256614527265e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 1.8815625768106724e-55,
          "scaled": 2.8116749637365693e-26,
          "diag": 9.261006529272216e-27,
          "lead": 9.323404718214302e-27,
          "relativeJumpError": null
        }
      ]
    },
    {
      "kind": 1,
      "phase": 2,
      "unequal": true,
      "events": 79,
      "errE": 1.3322676295501878e-15,
      "errP": 1.3877787807814457e-16,
      "errJ": 1.0658141036401503e-14,
      "maxOverlap": 2.7755575615628914e-17,
      "directError": 9.01536464433513e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 5.392703029378834e-8,
          "scaled": 56.47420440331755,
          "diag": 51.30459718156642,
          "lead": 56.88999244519451,
          "relativeJumpError": 0.04920394306845205
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 3.5257110350017722e-9,
          "scaled": 44.54180480252227,
          "diag": 51.30459718156642,
          "lead": 44.76368257889353,
          "relativeJumpError": 0.02801209302009682
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 2.2649539270278386e-10,
          "scaled": 46.587746957373014,
          "diag": 51.30459718156642,
          "lead": 46.82241820333646,
          "relativeJumpError": 0.013312539708847835
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.3217772031113687e-11,
          "scaled": 47.66855855719603,
          "diag": 51.30459718156642,
          "lead": 47.80408506883816,
          "relativeJumpError": 0.006464669986288101
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 8.824989220979393e-13,
          "scaled": 55.394039961209536,
          "diag": 51.30459718156642,
          "lead": 55.489432440041476,
          "relativeJumpError": 0.003130935510900496
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 5.0709977009932766e-14,
          "scaled": 50.053930458432006,
          "diag": 51.30459718156642,
          "lead": 50.09513574056218,
          "relativeJumpError": 0.0016087303205698292
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 1.4216031429717716e-12,
          "scaled": 1131297.6822691376,
          "diag": 1144065.979549902,
          "lead": 1197594.9596058514,
          "relativeJumpError": 0.08914989253429784
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 9.310013021047037e-15,
          "scaled": 1041443.1044813626,
          "diag": 1144065.979549902,
          "lead": 1080625.1473950983,
          "relativeJumpError": 0.049414475742314855
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 3.3187807623856194e-17,
          "scaled": 1091298.8939084657,
          "diag": 1144065.979549902,
          "lead": 1117145.419371174,
          "relativeJumpError": 0.022970893105202825
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 1.3106735562280946e-19,
          "scaled": 1128440.7383303659,
          "diag": 1144065.979549902,
          "lead": 1142301.4431866107,
          "relativeJumpError": 0.011985883149853136
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 5.014129877483726e-22,
          "scaled": 1165925.9271811482,
          "diag": 1144065.979549902,
          "lead": 1173131.178169595,
          "relativeJumpError": 0.005922270498449711
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 1.929166261723805e-24,
          "scaled": 1122013.3879044019,
          "diag": 1144065.979549902,
          "lead": 1125521.0291756506,
          "relativeJumpError": 0.002992939210774518
        }
      ]
    },
    {
      "kind": 1,
      "phase": 2,
      "unequal": false,
      "events": 75,
      "errE": 2.220446049250313e-16,
      "errP": 5.551115123125783e-17,
      "errJ": 2.6645352591003757e-15,
      "maxOverlap": 2.220446049250313e-16,
      "directError": 2.3591291399750323e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 3.374904267989502e-28,
          "scaled": 1.1648427939742024e-19,
          "diag": 3.600676076253708e-35,
          "lead": 3.5971874917121386e-35,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 9.542828452161999e-34,
          "scaled": 5.36302009960752e-24,
          "diag": 3.600676076253708e-35,
          "lead": 3.60561894911946e-35,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 3.620041193119609e-39,
          "scaled": 3.252192080817177e-28,
          "diag": 3.600676076253708e-35,
          "lead": 3.6017142671441736e-35,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.3976192488294334e-44,
          "scaled": 2.0097044140471775e-32,
          "diag": 3.600676076253708e-35,
          "lead": 3.5990207332465016e-35,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 5.389837179073831e-50,
          "scaled": 1.2399655748031675e-36,
          "diag": 3.600676076253708e-35,
          "lead": 3.600948947745669e-35,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 2.0690604319721004e-55,
          "scaled": 7.615749296377483e-41,
          "diag": 3.600676076253708e-35,
          "lead": 3.6005838503276527e-35,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 3.374904267989502e-28,
          "scaled": 4.394456442011678e-11,
          "diag": 9.202872252253597e-27,
          "lead": 8.825321284764402e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 9.542828452161999e-34,
          "scaled": 3.320838488980276e-14,
          "diag": 9.202872252253597e-27,
          "lead": 8.946220156689974e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 3.620041193119609e-39,
          "scaled": 3.222586817015754e-17,
          "diag": 9.202872252253597e-27,
          "lead": 9.472645732513289e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 1.3976192488294334e-44,
          "scaled": 3.1874247442330076e-20,
          "diag": 9.202872252253597e-27,
          "lead": 9.068867438135654e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 5.389837179073831e-50,
          "scaled": 3.146029538321931e-23,
          "diag": 9.202872252253597e-27,
          "lead": 9.22470349609701e-27,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 2.0690604319721004e-55,
          "scaled": 3.091286906981095e-26,
          "diag": 9.202872252253597e-27,
          "lead": 9.236956215979005e-27,
          "relativeJumpError": null
        }
      ]
    },
    {
      "kind": 2,
      "phase": 0,
      "unequal": true,
      "events": 82,
      "errE": 1.3322676295501878e-15,
      "errP": 2.220446049250313e-16,
      "errJ": 7.105427357601002e-15,
      "maxOverlap": 1.1102230246251565e-16,
      "directError": 1.075015294613133e-18,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 3.688703171186959e-8,
          "scaled": 55.01490310004988,
          "diag": 47.81757916233712,
          "lead": 53.42896240896414,
          "relativeJumpError": 0.06403954161316916
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 3.365259537437838e-9,
          "scaled": 50.1100614785718,
          "diag": 47.81757916233712,
          "lead": 49.47944465546199,
          "relativeJumpError": 0.03215926887776576
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 2.2662901973292235e-10,
          "scaled": 46.49698189268458,
          "diag": 47.81757916233712,
          "lead": 46.19837157314806,
          "relativeJumpError": 0.015756096743206487
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.3447337770672377e-11,
          "scaled": 51.25896497066419,
          "diag": 47.81757916233712,
          "lead": 51.130192411295305,
          "relativeJumpError": 0.007688526883084349
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 7.717093922377698e-13,
          "scaled": 48.37017021576945,
          "diag": 47.81757916233712,
          "lead": 48.31793129243426,
          "relativeJumpError": 0.003777676687388142
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 4.802010348503874e-14,
          "scaled": 47.516299310611636,
          "diag": 47.81757916233712,
          "lead": 47.49181569140593,
          "relativeJumpError": 0.0018948820503435224
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 2.2950626251569054e-12,
          "scaled": 2024696.5998216432,
          "diag": 1662246.1587322692,
          "lead": 1866803.8624464227,
          "relativeJumpError": 0.09169338557049855
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 8.136345246970828e-15,
          "scaled": 1684704.376006286,
          "diag": 1662246.1587322692,
          "lead": 1617085.719523677,
          "relativeJumpError": 0.04934205901726068
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 5.523025414066466e-17,
          "scaled": 1635807.0897387534,
          "diag": 1662246.1587322692,
          "lead": 1602815.032049439,
          "relativeJumpError": 0.023521632145374054
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 2.1154323302055592e-19,
          "scaled": 1737014.4792342682,
          "diag": 1662246.1587322692,
          "lead": 1720026.319610281,
          "relativeJumpError": 0.01134171642744717
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 7.1450875765277e-22,
          "scaled": 1676888.7621342053,
          "diag": 1662246.1587322692,
          "lead": 1669280.1914777604,
          "relativeJumpError": 0.005589907099376559
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 2.8553894915485034e-24,
          "scaled": 1664641.833564766,
          "diag": 1662246.1587322692,
          "lead": 1660891.5524402808,
          "relativeJumpError": 0.002784708486546078
        }
      ]
    },
    {
      "kind": 2,
      "phase": 0,
      "unequal": false,
      "events": 62,
      "errE": 5.551115123125783e-16,
      "errP": 5.551115123125783e-17,
      "errJ": 5.329070518200751e-15,
      "maxOverlap": 1.1102230246251565e-16,
      "directError": 4.835960490083306e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 6.8315071099726e-28,
          "scaled": 2.35334821859532e-19,
          "diag": 5.198083735855778e-42,
          "lead": 2.8183785730390105e-42,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 1.95422283123757e-33,
          "scaled": 1.0955542396221386e-23,
          "diag": 5.198083735855778e-42,
          "lead": 5.27430956607525e-42,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 6.945655259907268e-39,
          "scaled": 6.231165185955357e-28,
          "diag": 5.198083735855778e-42,
          "lead": 5.0802885535997804e-42,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 2.5822283048348485e-44,
          "scaled": 3.7100501315331954e-32,
          "diag": 5.198083735855778e-42,
          "lead": 5.1369468157782964e-42,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 9.772480954028094e-50,
          "scaled": 2.247033574689203e-36,
          "diag": 5.198083735855778e-42,
          "lead": 5.0573079308836794e-42,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 3.7148819440179364e-55,
          "scaled": 1.3670305698173317e-40,
          "diag": 5.198083735855778e-42,
          "lead": 5.264085442190306e-42,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 6.8315071099726e-28,
          "scaled": 8.881889111843449e-11,
          "diag": 1.0052077075423179e-28,
          "lead": 1.0049949321287558e-28,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 1.95422283123757e-33,
          "scaled": 6.757490414914873e-14,
          "diag": 1.0052077075423179e-28,
          "lead": 1.0054119230507151e-28,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 6.945655259907268e-39,
          "scaled": 6.15999549363241e-17,
          "diag": 1.0052077075423179e-28,
          "lead": 1.005205167339764e-28,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 2.5822283048348485e-44,
          "scaled": 5.876526345989998e-20,
          "diag": 1.0052077075423179e-28,
          "lead": 1.0052004230866928e-28,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 9.772480954028094e-50,
          "scaled": 5.696804826008626e-23,
          "diag": 1.0052077075423179e-28,
          "lead": 1.0051956223573286e-28,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 3.7148819440179364e-55,
          "scaled": 5.546878279165565e-26,
          "diag": 1.0052077075423179e-28,
          "lead": 1.0052041798677519e-28,
          "relativeJumpError": null
        }
      ]
    },
    {
      "kind": 2,
      "phase": 1,
      "unequal": true,
      "events": 82,
      "errE": 8.881784197001252e-16,
      "errP": 1.457167719820518e-16,
      "errJ": 7.105427357601002e-15,
      "maxOverlap": 5.551115123125783e-17,
      "directError": 1.0263156942388632e-18,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 5.343770563037535e-8,
          "scaled": 43.23809702218959,
          "diag": 56.80899913759189,
          "lead": 41.98252505562945,
          "relativeJumpError": 0.04960825054406708
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 2.060577837742725e-9,
          "scaled": 45.86346809306953,
          "diag": 56.80899913759189,
          "lead": 45.87502810688624,
          "relativeJumpError": 0.026329747626922466
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 3.045557058376774e-10,
          "scaled": 74.50878893492265,
          "diag": 56.80899913759189,
          "lead": 74.91250176042463,
          "relativeJumpError": 0.011866424790900018
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.5543364579133748e-11,
          "scaled": 60.07927170247784,
          "diag": 56.80899913759189,
          "lead": 60.35363850395042,
          "relativeJumpError": 0.006605224824516898
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 8.85539646389812e-13,
          "scaled": 53.710627248744345,
          "diag": 56.80899913759189,
          "lead": 53.7859188658515,
          "relativeJumpError": 0.003327733493113782
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 6.088001871418965e-14,
          "scaled": 57.27013319970654,
          "diag": 56.80899913759189,
          "lead": 57.32447854829781,
          "relativeJumpError": 0.001674899600783918
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 4.008311928955654e-12,
          "scaled": 1721301.7333364235,
          "diag": 1290804.0788436697,
          "lead": 1652989.4025282506,
          "relativeJumpError": 0.07739317463184964
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 4.87051083355606e-15,
          "scaled": 1054907.3605561731,
          "diag": 1290804.0788436697,
          "lead": 1050434.451935543,
          "relativeJumpError": 0.04971635058228589
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 4.946293364336345e-17,
          "scaled": 1495753.7905659007,
          "diag": 1290804.0788436697,
          "lead": 1497284.2573301734,
          "relativeJumpError": 0.02378399349692248
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 1.4156359132011696e-19,
          "scaled": 1343506.61293955,
          "diag": 1290804.0788436697,
          "lead": 1347400.740690748,
          "relativeJumpError": 0.012344485513313958
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 5.43484542445755e-22,
          "scaled": 1250051.9668908939,
          "diag": 1290804.0788436697,
          "lead": 1250640.24840837,
          "relativeJumpError": 0.00614680408672152
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 2.331142035231202e-24,
          "scaled": 1289439.9925948195,
          "diag": 1290804.0788436697,
          "lead": 1290183.1393732207,
          "relativeJumpError": 0.0030941990181471697
        }
      ]
    },
    {
      "kind": 2,
      "phase": 1,
      "unequal": false,
      "events": 62,
      "errE": 5.551115123125783e-16,
      "errP": 5.551115123125783e-17,
      "errJ": 5.329070518200751e-15,
      "maxOverlap": 2.220446049250313e-16,
      "directError": 4.674633829018031e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 7.686133108056394e-28,
          "scaled": 2.658232510229044e-19,
          "diag": 1.3996261687407686e-41,
          "lead": 1.4806770438505277e-41,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 2.3313170082697105e-33,
          "scaled": 1.3059830724511186e-23,
          "diag": 1.3996261687407686e-41,
          "lead": 1.3296165046998292e-41,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 8.381748440248313e-39,
          "scaled": 7.5281526124174995e-28,
          "diag": 1.3996261687407686e-41,
          "lead": 1.419788272208901e-41,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 3.1519389515039573e-44,
          "scaled": 4.5313000149501657e-32,
          "diag": 1.3996261687407686e-41,
          "lead": 1.4043517030169172e-41,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 1.1984109301232693e-49,
          "scaled": 2.7569446110652263e-36,
          "diag": 1.3996261687407686e-41,
          "lead": 1.397271943112745e-41,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 4.5706045543373995e-55,
          "scaled": 1.682265594371828e-40,
          "diag": 1.3996261687407686e-41,
          "lead": 1.4007955112891264e-41,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 7.686133108056394e-28,
          "scaled": 1.0082185719480253e-10,
          "diag": 1.1330782651337458e-28,
          "lead": 1.1334108929560008e-28,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 2.3313170082697105e-33,
          "scaled": 8.053808971845214e-14,
          "diag": 1.1330782651337458e-28,
          "lead": 1.1330492391102263e-28,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 8.381748440248313e-39,
          "scaled": 7.45255637483176e-17,
          "diag": 1.1330782651337458e-28,
          "lead": 1.1330330298694212e-28,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 3.1519389515039573e-44,
          "scaled": 7.182473700886286e-20,
          "diag": 1.1330782651337458e-28,
          "lead": 1.1330794766330188e-28,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 1.1984109301232693e-49,
          "scaled": 6.993443497579278e-23,
          "diag": 1.1330782651337458e-28,
          "lead": 1.133073833367381e-28,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 4.5706045543373995e-55,
          "scaled": 6.827535155431467e-26,
          "diag": 1.1330782651337458e-28,
          "lead": 1.133085086696514e-28,
          "relativeJumpError": null
        }
      ]
    },
    {
      "kind": 2,
      "phase": 2,
      "unequal": true,
      "events": 83,
      "errE": 3.3306690738754696e-16,
      "errP": 1.3877787807814457e-16,
      "errJ": 8.881784197001252e-15,
      "maxOverlap": 1.1102230246251565e-16,
      "directError": 7.047314121155779e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 7.109739919515535e-8,
          "scaled": 63.30541303756969,
          "diag": 56.770902923796555,
          "lead": 63.53204261934528,
          "relativeJumpError": 0.037472784675418695
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 4.029925292607237e-9,
          "scaled": 59.979452348012984,
          "diag": 56.770902923796555,
          "lead": 60.51511193159994,
          "relativeJumpError": 0.022745304562456284
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 3.226262187733497e-10,
          "scaled": 62.523217827416325,
          "diag": 56.770902923796555,
          "lead": 62.81181490297092,
          "relativeJumpError": 0.012242787969123203
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 1.4440517349321759e-11,
          "scaled": 55.08176580381815,
          "diag": 56.770902923796555,
          "lead": 55.239026895053826,
          "relativeJumpError": 0.006181677060341954
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 9.427131050858666e-13,
          "scaled": 56.34709851593402,
          "diag": 56.770902923796555,
          "lead": 56.42707970207612,
          "relativeJumpError": 0.0030378524388617193
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 6.035457884814867e-14,
          "scaled": 56.17295844756455,
          "diag": 56.770902923796555,
          "lead": 56.216752463470456,
          "relativeJumpError": 0.0015199809412042675
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 2.5423365140939745e-12,
          "scaled": 1425227.1196416183,
          "diag": 1078638.8644021063,
          "lead": 1426592.2327166207,
          "relativeJumpError": 0.08465342096378144
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 8.324631895386892e-15,
          "scaled": 989548.9121929888,
          "diag": 1078638.8644021063,
          "lead": 992700.155378322,
          "relativeJumpError": 0.05421863718178126
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 4.506986653836303e-17,
          "scaled": 1164182.6460383744,
          "diag": 1078638.8644021063,
          "lead": 1168463.858114001,
          "relativeJumpError": 0.02491835117443131
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 1.1569191668966643e-19,
          "scaled": 1071744.1506633982,
          "diag": 1078638.8644021063,
          "lead": 1074616.4015172448,
          "relativeJumpError": 0.012548077790633879
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 4.744306166726317e-22,
          "scaled": 1068410.5619367799,
          "diag": 1078638.8644021063,
          "lead": 1069762.892312515,
          "relativeJumpError": 0.006260851840403648
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 1.9809835524650396e-24,
          "scaled": 1070789.0031850028,
          "diag": 1078638.8644021063,
          "lead": 1071571.9172675516,
          "relativeJumpError": 0.003119891864601692
        }
      ]
    },
    {
      "kind": 2,
      "phase": 2,
      "unequal": false,
      "events": 62,
      "errE": 2.220446049250313e-16,
      "errP": 5.204170427930421e-17,
      "errJ": 5.329070518200751e-15,
      "maxOverlap": 1.1102230246251565e-16,
      "directError": 3.7329735455457043e-19,
      "rows": [
        {
          "r": 1,
          "B": 128,
          "step": 1,
          "power": 7.242058286764947e-28,
          "scaled": 2.50150564369898e-19,
          "diag": 2.1194267421259833e-40,
          "lead": 2.126941910329679e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 256,
          "step": 1,
          "power": 2.1799974429388415e-33,
          "scaled": 1.2225098766983627e-23,
          "diag": 2.1194267421259833e-40,
          "lead": 2.1420916422256728e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 512,
          "step": 1,
          "power": 7.909474193132408e-39,
          "scaled": 7.101117004464807e-28,
          "diag": 2.1194267421259833e-40,
          "lead": 2.1336032954340265e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 1024,
          "step": 1,
          "power": 2.977536543070185e-44,
          "scaled": 4.279723921659302e-32,
          "diag": 2.1194267421259833e-40,
          "lead": 2.0963706838882528e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 2048,
          "step": 2,
          "power": 1.133385283447303e-49,
          "scaled": 2.6068122192962134e-36,
          "diag": 2.1194267421259833e-40,
          "lead": 2.1251022939619873e-40,
          "relativeJumpError": null
        },
        {
          "r": 1,
          "B": 4096,
          "step": 2,
          "power": 4.322861630840436e-55,
          "scaled": 1.5909456673686484e-40,
          "diag": 2.1194267421259833e-40,
          "lead": 2.1239088422103963e-40,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 128,
          "step": 1,
          "power": 7.242058286764947e-28,
          "scaled": 9.475673741590732e-11,
          "diag": 1.2394831417939717e-35,
          "lead": 1.3292392143537456e-35,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 256,
          "step": 1,
          "power": 2.1799974429388415e-33,
          "scaled": 7.547459939641974e-14,
          "diag": 1.2394831417939717e-35,
          "lead": 1.2330088810219066e-35,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 512,
          "step": 1,
          "power": 7.909474193132408e-39,
          "scaled": 7.027341165331262e-17,
          "diag": 1.2394831417939717e-35,
          "lead": 1.2534842026402063e-35,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 1024,
          "step": 1,
          "power": 2.977536543070185e-44,
          "scaled": 6.782557283724261e-20,
          "diag": 1.2394831417939717e-35,
          "lead": 1.2336973856555224e-35,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 2048,
          "step": 2,
          "power": 1.133385283447303e-49,
          "scaled": 6.611342286061866e-23,
          "diag": 1.2394831417939717e-35,
          "lead": 1.2392900249191865e-35,
          "relativeJumpError": null
        },
        {
          "r": 3,
          "B": 4096,
          "step": 2,
          "power": 4.322861630840436e-55,
          "scaled": 6.456416411328935e-26,
          "diag": 1.2394831417939717e-35,
          "lead": 1.2412031632743284e-35,
          "relativeJumpError": null
        }
      ]
    }
  ]
}
~~~
