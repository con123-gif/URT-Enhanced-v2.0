# C112 — reciprocal cylindrical pair plasma feedback in physical time
2026-12-06 | Exact Certification | finite numerical experiment, physical identification pending. Manager handoff: no routine notification.

Preflight: AGENTS a45bff80, state 91e1c96f, Cathedral log 4fccb595, protocol/continuity and shared BOARD opening read; C110 a967b206 and C111 685f33a at e00bf1b27b3a65eec2ccf29a2f5f6e1d14411fc4. C110 excludes radial linear discrete modes; C111 treats prescribed-field quadratic recoil. This run tests reciprocal current feedback. Different axisymmetric m=0 initial-value problem in laboratory time, not an exact nonlinear continuation of C111's m=1 symmetry-ray calculation. No zeta/prime inputs. No changes to old files, schedules or workflows.

## Physical model
Use c=m=|q|=1, axial translational symmetry, radial rings of equal opposite charges with equal radial momentum p and zero axial canonical momentum. A is the axial vector potential; mechanical axial momentum is -q A. In-plane charge and current cancel exactly. Absorb epsilon0, pair factor and 2pi into ring weights w_j (energy per unit axial length). Radial Hamiltonian D_j=sqrt(1+p_j^2+A(r_j)^2). Equations r'_j=p_j/D_j, p'_j=-A A_r/D_j. Maxwell A_tt=(r A_r)_r/r - sum_j w_j delta(r-r_j) A(r_j)/(r D_j). Same interpolation shape and gradient in particle force and current deposit give the exact semidiscrete Hamiltonian E=1/2 sum_i vol_i A_t,i^2 + 1/2 sum_faces (i+1)(A_{i+1}-A_i)^2 + sum_j w_j D_j. Differentiate: discrete spatial flux terms cancel; field current work cancels particle energy derivative exactly. No external drive. Initial ring velocities .17r in units c, r in [.5,4]. Compact pulse 1<r<3. Outer boundary r=20 beyond continuum wave reach for t<=12; finite grid has no exact continuum causal cone. Regular axis zero radial flux. Cubic B-spline gather/deposit; finite-volume radial Laplacian; RK4. Ring weights positive. No claim this is a fully 3D finite-energy plasma or a continuum convergence proof.

Hypothesis: reciprocal redistribution could create strong new confinement. Control: freeze ring trajectories to ballistic r(t), current linearized with D=sqrt(1+p0^2); same initial field and profiles. Vacuum, smooth, shell, seeded random, generic power-law times compact envelope. Physical perturbation prediction: ring deviations O(eps^2), nonlinear field correction O(eps^3), so normalized field difference O(eps^2) on fixed smooth intervals. This does not exclude strong-field trapping. Normalized field difference is weighted L2 of A and A_t in nondimensional units; local ratio uses positive field energy r<4, not total energy nor an eigenmode diagnostic. Energy error normalized to initial field-plus-particle excess over ballistic baseline, not huge rest energy. Ring ordering sampled; not proof against all caustics. Vacuum test rings massless in field source (w=0), not absent in tracer computation.

## Executed result (V8 local, not CI)
60 simulations: 5 profiles x 2 grids x 3 amplitudes x 2 dynamics. Each pair reports nonlinear vs linear normalized field difference, sampled excess-energy drift, minimum adjacent-ring spacing ratio, local field-energy fractions at t=6,12 relative to initial field energy, and max ring displacement from ballistic. All coded assertions passed (energy drift <.002, sampled ring spacing ratio >.5, vacuum field exact equality, nonlinear normalized field difference ratio between .20 and .30 on amplitude halving). Mesh and time step changed together; no interval certificate. The fixed finite observation window and weak amplitude only test perturbative feedback, not long-term confinement. Material profiles, geometry, amplitude, time window, grid and tolerances investigator-selected. No arithmetic spectrum or RH physical law established. Independent CI replay outstanding. The material/field model is standard electrodynamics, not claimed novel. Next: quantify strong-field nonlinear trapping vs wave escape with convergence and energy conservation, or derive a scoped nonlinear obstruction before using any spectrum.

Results:
```json
{
  "weights": [
    1.6432618749095127,
    1.8264357158914208,
    1.7640961265424266,
    1.4591349919792265
  ],
  "rows": [
    {
      "name": "vacuum",
      "h": 0.1,
      "pairs": [
        {
          "eps": 0.16,
          "delta": 0,
          "ee": 0.000006294133011170787,
          "gap": 1.00320198993907,
          "local": [
            0.38762895185644836,
            0.000008604213636769509
          ],
          "linearLocal": [
            0.38762895185644836,
            0.000008604213636769509
          ],
          "maxshift": 0.16116767919013375,
          "fieldRatio": 0.9999937058669889
        },
        {
          "eps": 0.08,
          "delta": 0,
          "ee": 0.000006294133011170787,
          "gap": 1.00334978975578,
          "local": [
            0.38762895185644836,
            0.000008604213636769509
          ],
          "linearLocal": [
            0.38762895185644836,
            0.000008604213636769509
          ],
          "maxshift": 0.040564539980434855,
          "fieldRatio": 0.9999937058669889
        },
        {
          "eps": 0.04,
          "delta": 0,
          "ee": 0.000006294133011170787,
          "gap": 1.0033874025460356,
          "local": [
            0.38762895185644836,
            0.000008604213636769509
          ],
          "linearLocal": [
            0.38762895185644836,
            0.000008604213636769509
          ],
          "maxshift": 0.010158698383864184,
          "fieldRatio": 0.9999937058669889
        }
      ]
    },
    {
      "name": "vacuum",
      "h": 0.05,
      "pairs": [
        {
          "eps": 0.16,
          "delta": 0,
          "ee": 2.1769372745410035e-7,
          "gap": 1.0015969143003591,
          "local": [
            0.3160800896727304,
            0.000008259105586271233
          ],
          "linearLocal": [
            0.3160800896727304,
            0.000008259105586271233
          ],
          "maxshift": 0.17136776104590257,
          "fieldRatio": 0.9999997823062725
        },
        {
          "eps": 0.08,
          "delta": 0,
          "ee": 2.1769372745410035e-7,
          "gap": 1.0016738298270358,
          "local": [
            0.3160800896727304,
            0.000008259105586271233
          ],
          "linearLocal": [
            0.3160800896727304,
            0.000008259105586271233
          ],
          "maxshift": 0.04315482239339641,
          "fieldRatio": 0.9999997823062725
        },
        {
          "eps": 0.04,
          "delta": 0,
          "ee": 2.1769372745410035e-7,
          "gap": 1.0016934321248563,
          "local": [
            0.3160800896727304,
            0.000008259105586271233
          ],
          "linearLocal": [
            0.3160800896727304,
            0.000008259105586271233
          ],
          "maxshift": 0.010808358522715666,
          "fieldRatio": 0.9999997823062725
        }
      ]
    },
    {
      "name": "smooth",
      "h": 0.1,
      "pairs": [
        {
          "eps": 0.16,
          "delta": 0.009906671296880814,
          "ee": 0.000005812829911198261,
          "gap": 1.0032020525078824,
          "local": [
            0.5376511395518203,
            0.003391992307313601
          ],
          "linearLocal": [
            0.5381425133450565,
            0.003625816844846222
          ],
          "maxshift": 0.2867513897616014,
          "fieldRatio": 1.306441950082448
        },
        {
          "eps": 0.08,
          "delta": 0.0024824317314632847,
          "ee": 0.000005814653798036209,
          "gap": 1.0033498059305392,
          "local": [
            0.5380066717785631,
            0.0035598899353312384
          ],
          "linearLocal": [
            0.5381425133450565,
            0.003625816844846222
          ],
          "maxshift": 0.07237883659867217,
          "fieldRatio": 1.3081163715675739
        },
        {
          "eps": 0.04,
          "delta": 0.0006204413194126169,
          "ee": 0.000005813652599823495,
          "gap": 1.0033874066238893,
          "local": [
            0.538107709622513,
            0.003608852548770097
          ],
          "linearLocal": [
            0.5381425133450565,
            0.003625816844846222
          ],
          "maxshift": 0.01813845757945609,
          "fieldRatio": 1.308533013051413
        }
      ]
    },
    {
      "name": "smooth",
      "h": 0.05,
      "pairs": [
        {
          "eps": 0.16,
          "delta": 0.009873441327711086,
          "ee": 2.0430664725204103e-7,
          "gap": 1.0015969229961765,
          "local": [
            0.4503474967652156,
            0.0033624217744773802
          ],
          "linearLocal": [
            0.4506048024259992,
            0.003595815005780018
          ],
          "maxshift": 0.30147671952639965,
          "fieldRatio": 1.3100252772444152
        },
        {
          "eps": 0.08,
          "delta": 0.002551334727964167,
          "ee": 2.0418659123353503e-7,
          "gap": 1.001673832080673,
          "local": [
            0.4505305751148886,
            0.003530186929109666
          ],
          "linearLocal": [
            0.4506048024259992,
            0.003595815005780018
          ],
          "maxshift": 0.07614473033265012,
          "fieldRatio": 1.3117279238088042
        },
        {
          "eps": 0.04,
          "delta": 0.000640873046108426,
          "ee": 2.0425300902708952e-7,
          "gap": 1.0016934326933882,
          "local": [
            0.450585589569126,
            0.003578914960801047
          ],
          "linearLocal": [
            0.4506048024259992,
            0.003595815005780018
          ],
          "maxshift": 0.019083872704473537,
          "fieldRatio": 1.312151423565613
        }
      ]
    },
    {
      "name": "shell",
      "h": 0.1,
      "pairs": [
        {
          "eps": 0.16,
          "delta": 0.008085788730545843,
          "ee": 0.000005458106146658152,
          "gap": 1.00320198993907,
          "local": [
            0.44429614376233834,
            0.01084910466312501
          ],
          "linearLocal": [
            0.444259509874347,
            0.010842144584537968
          ],
          "maxshift": 0.19446235004599455,
          "fieldRatio": 0.7638645859831251
        },
        {
          "eps": 0.08,
          "delta": 0.002026879375585849,
          "ee": 0.000005461044188207028,
          "gap": 1.00334978975578,
          "local": [
            0.44426878215364113,
            0.010844071881252542
          ],
          "linearLocal": [
            0.444259509874347,
            0.010842144584537968
          ],
          "maxshift": 0.048875737257642715,
          "fieldRatio": 0.7647827164298608
        },
        {
          "eps": 0.04,
          "delta": 0.0005071187469689361,
          "ee": 0.000005455912424253848,
          "gap": 1.0033874025460356,
          "local": [
            0.4442618350894908,
            0.010842638190503299
          ],
          "linearLocal": [
            0.444259509874347,
            0.010842144584537968
          ],
          "maxshift": 0.012234601697957537,
          "fieldRatio": 0.7650104754781554
        }
      ]
    },
    {
      "name": "shell",
      "h": 0.05,
      "pairs": [
        {
          "eps": 0.16,
          "delta": 0.00798337074821735,
          "ee": 1.9189222630161166e-7,
          "gap": 1.0015969143003591,
          "local": [
            0.3696558048136225,
            0.010373014235708621
          ],
          "linearLocal": [
            0.36963651459045027,
            0.01037274701483515
          ],
          "maxshift": 0.20400958785908485,
          "fieldRatio": 0.7657231103446838
        },
        {
          "eps": 0.08,
          "delta": 0.0019972444754881237,
          "ee": 1.922146297057134e-7,
          "gap": 1.0016738298270358,
          "local": [
            0.36964144969237644,
            0.010372999965976314
          ],
          "linearLocal": [
            0.36963651459045027,
            0.01037274701483515
          ],
          "maxshift": 0.05129878692637857,
          "fieldRatio": 0.7665997588675854
        },
        {
          "eps": 0.04,
          "delta": 0.000499338957712165,
          "ee": 1.931527709062808e-7,
          "gap": 1.0016934321248563,
          "local": [
            0.3696377554537016,
            0.010372821596196262
          ],
          "linearLocal": [
            0.36963651459045027,
            0.01037274701483515
          ],
          "maxshift": 0.012841646159640119,
          "fieldRatio": 0.7668172115300274
        }
      ]
    },
    {
      "name": "random",
      "h": 0.1,
      "pairs": [
        {
          "eps": 0.16,
          "delta": 0.004117399022844652,
          "ee": 0.000005795427872764211,
          "gap": 1.0032020312527825,
          "local": [
            0.437802043453277,
            0.008246393583626282
          ],
          "linearLocal": [
            0.43794043793543763,
            0.008049817874648209
          ],
          "maxshift": 0.20876693295290005,
          "fieldRatio": 1.1565235327078838
        },
        {
          "eps": 0.08,
          "delta": 0.001039896071404321,
          "ee": 0.000005799173662987534,
          "gap": 1.0033498004686372,
          "local": [
            0.437896999371315,
            0.008097813625200708
          ],
          "linearLocal": [
            0.43794043793543763,
            0.008049817874648209
          ],
          "maxshift": 0.05256940626860018,
          "fieldRatio": 1.157465740061337
        },
        {
          "eps": 0.04,
          "delta": 0.0002604687938960426,
          "ee": 0.000005799601941991781,
          "gap": 1.003387405248927,
          "local": [
            0.4379289976182465,
            0.008061742871181884
          ],
          "linearLocal": [
            0.43794043793543763,
            0.008049817874648209
          ],
          "maxshift": 0.013166471513932354,
          "fieldRatio": 1.1577015626567861
        }
      ]
    },
    {
      "name": "random",
      "h": 0.05,
      "pairs": [
        {
          "eps": 0.16,
          "delta": 0.004165187693536549,
          "ee": 2.029120720976185e-7,
          "gap": 1.0015969201581356,
          "local": [
            0.36267474076322703,
            0.008213698368178911
          ],
          "linearLocal": [
            0.36261265512827057,
            0.008011050499632601
          ],
          "maxshift": 0.22045855361798217,
          "fieldRatio": 1.1579087504515069
        },
        {
          "eps": 0.08,
          "delta": 0.0010759678669937218,
          "ee": 2.0289817307789465e-7,
          "gap": 1.0016738313509723,
          "local": [
            0.36262111689688176,
            0.008060591149740799
          ],
          "linearLocal": [
            0.36261265512827057,
            0.008011050499632601
          ],
          "maxshift": 0.055541542714348635,
          "fieldRatio": 1.1588747375745025
        },
        {
          "eps": 0.04,
          "delta": 0.00027052965510038647,
          "ee": 2.0306022195073728e-7,
          "gap": 1.0016934325096774,
          "local": [
            0.36261429676303725,
            0.008023352851025197
          ],
          "linearLocal": [
            0.36261265512827057,
            0.008011050499632601
          ],
          "maxshift": 0.013911912951161565,
          "fieldRatio": 1.1591165044004998
        }
      ]
    },
    {
      "name": "power",
      "h": 0.1,
      "pairs": [
        {
          "eps": 0.16,
          "delta": 0.001177405301326975,
          "ee": 0.000006146364173085258,
          "gap": 1.0032020029615198,
          "local": [
            0.4075745428365791,
            0.00026323267931847264
          ],
          "linearLocal": [
            0.40778878535032165,
            0.0002747490016049997
          ],
          "maxshift": 0.1805147713201647,
          "fieldRatio": 1.0733146116288936
        },
        {
          "eps": 0.08,
          "delta": 0.00029719384220345705,
          "ee": 0.000006147338111354133,
          "gap": 1.0033497931286863,
          "local": [
            0.4077313636891814,
            0.0002718071038139525
          ],
          "linearLocal": [
            0.40778878535032165,
            0.0002747490016049997
          ],
          "maxshift": 0.045458323895998465,
          "fieldRatio": 1.0735823927490347
        },
        {
          "eps": 0.04,
          "delta": 0.0000744808343841427,
          "ee": 0.000006147293258565341,
          "gap": 1.0033874033967907,
          "local": [
            0.4077741828119974,
            0.0002740094201368911
          ],
          "linearLocal": [
            0.40778878535032165,
            0.0002747490016049997
          ],
          "maxshift": 0.01138597375571182,
          "fieldRatio": 1.073649779132135
        }
      ]
    },
    {
      "name": "power",
      "h": 0.05,
      "pairs": [
        {
          "eps": 0.16,
          "delta": 0.0011984011680550575,
          "ee": 2.1289213804606345e-7,
          "gap": 1.001596916090687,
          "local": [
            0.33165150193148674,
            0.00025849310119023164
          ],
          "linearLocal": [
            0.3318049954207215,
            0.00027032412384203977
          ],
          "maxshift": 0.19144471901454185,
          "fieldRatio": 1.073852868992725
        },
        {
          "eps": 0.08,
          "delta": 0.0003026264507776144,
          "ee": 2.1284611355897013e-7,
          "gap": 1.0016738302920682,
          "local": [
            0.33176319907468005,
            0.00026730644312440515
          ],
          "linearLocal": [
            0.3318049954207215,
            0.00027032412384203977
          ],
          "maxshift": 0.04823472407960594,
          "fieldRatio": 1.0741281190025485
        },
        {
          "eps": 0.04,
          "delta": 0.00007584179715601148,
          "ee": 2.128580692595715e-7,
          "gap": 1.001693432242238,
          "local": [
            0.3317943241587959,
            0.0002695657573720441
          ],
          "linearLocal": [
            0.3318049954207215,
            0.00027032412384203977
          ],
          "maxshift": 0.01208210901539375,
          "fieldRatio": 1.0741974011287267
        }
      ]
    }
  ]
}
```
Replay (Node.js):
```javascript
function run(){
 const ck=(b,m)=>{if(!b)throw Error(m)};
 const bump=(r,a,b)=>r>a&&r<b?Math.sin(Math.PI*(r-a)/(b-a))**4:0;
 let seed=1121206;const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
 const weights=Array.from({length:4},()=>.5+1.5*rand());
 const profiles=[["vacuum",r=>0],["smooth",r=>3*bump(r,.5,4)],["shell",r=>8*bump(r,2.2,4)],["random",r=>weights.reduce((s,w,j)=>s+w*bump(r,.5+j*.65,1.8+j*.65),0)],["power",r=>3*bump(r,.5,4)/(1+r*r)]];
 function sim(h,profile,eps,linear){
  const n=Math.round(20/h),dt=.2*h,steps=Math.round(12/dt),dr=h/2, np=Math.round(3.5/dr),N=2*n+2*np;
  const x0=Float64Array.from({length:np},(_,j)=>.5+(j+.5)*3.5/np), p0=Float64Array.from(x0,r=>.17*r/Math.sqrt(1-(.17*r)**2)),w=Float64Array.from(x0,r=>profile(r)*r*3.5/np);
  const vol=Float64Array.from({length:n},(_,i)=>(i+.5)*h*h);
  let y=new Float64Array(N);
  for(let i=0;i<n;i++){const r=(i+.5)*h;y[i]=eps*bump(r,1,3);}
  y.set(x0,2*n);y.set(p0,2*n+np);
  const tmp=new Float64Array(N), ks=Array.from({length:4},()=>new Float64Array(N));
  function shape(r,a){
    const z=r/h-.5,i=Math.floor(z),u=z-i;
    ck(i>=1&&i+2<n,"particle shape range");
    const s=[(1-u)**3/6,(4-6*u*u+3*u**3)/6,(1+3*u+3*u*u-3*u**3)/6,u**3/6];
    const d=[-.5*(1-u)**2,(-12*u+9*u*u)/6,(3+6*u-9*u*u)/6,.5*u*u];
    let A=0,G=0;for(let k=0;k<4;k++){A+=s[k]*a[i+k-1];G+=d[k]*a[i+k-1]/h;}
    return {i,s,A,G};
  }
  function rhs(t,y,k){
    for(let i=0;i<n;i++){k[i]=y[n+i];let flux=(i+1<n?(i+1)*(y[i+1]-y[i]):0)-(i>0?i*(y[i]-y[i-1]):0);k[n+i]=flux/vol[i];}
    for(let j=0;j<np;j++){
      const p=linear?p0[j]:y[2*n+np+j], r=linear?x0[j]+t*p/Math.sqrt(1+p*p):y[2*n+j];
      const {i,s,A,G}=shape(r,y),D=Math.sqrt(1+p*p+(linear?0:A*A));
      k[2*n+j]=p/D;k[2*n+np+j]=linear?0:-A*G/D;
      for(let a=0;a<4;a++){const l=i+a-1;k[n+l]-=w[j]*s[a]*A/(D*vol[l]);}
    }
  }
  function field(y,limit=n){let s=0;for(let i=0;i<limit;i++){s+=.5*vol[i]*y[n+i]**2;if(i+1<n)s+=.5*(i+1)*(y[i+1]-y[i])**2;}return s}
  function energy(y){let s=field(y);for(let j=0;j<np;j++){const p=y[2*n+np+j],A=shape(y[2*n+j],y).A;const D=Math.sqrt(1+p*p+A*A),D0=Math.sqrt(1+p0[j]**2);s+=w[j]*(p*p-p0[j]**2+A*A)/(D+D0);}return s}
  const E0=energy(y), f0=field(y);let ee=0,gap=Infinity,local=[];
  for(let l=0;l<steps;l++){
    const t=l*dt;rhs(t,y,ks[0]);for(let i=0;i<N;i++)tmp[i]=y[i]+dt/2*ks[0][i];
    rhs(t+dt/2,tmp,ks[1]);for(let i=0;i<N;i++)tmp[i]=y[i]+dt/2*ks[1][i];
    rhs(t+dt/2,tmp,ks[2]);for(let i=0;i<N;i++)tmp[i]=y[i]+dt*ks[2][i];
    rhs(t+dt,tmp,ks[3]);for(let i=0;i<N;i++)y[i]+=dt/6*(ks[0][i]+2*ks[1][i]+2*ks[2][i]+ks[3][i]);
    if(l%50===0||l===steps-1){if(!linear)ee=Math.max(ee,Math.abs(energy(y)-E0)/E0);for(let j=1;j<np;j++)gap=Math.min(gap,(y[2*n+j]-y[2*n+j-1])/(x0[j]-x0[j-1]));}
    if((l+1)===steps/2||l===steps-1)local.push(field(y,Math.round(4/h))/f0);
  }
  let maxshift=0;for(let j=0;j<np;j++)maxshift=Math.max(maxshift,Math.abs(y[2*n+j]-x0[j]-12*p0[j]/Math.sqrt(1+p0[j]**2)));
  return {h,eps,linear,ee,gap,local,maxshift,fieldRatio:field(y)/f0,A:Array.from(y.slice(0,n)),B:Array.from(y.slice(n,2*n))};
 }
 let rows=[];
 for(const [name,f] of profiles)for(const h of [.1,.05]){
  const pairs=[];
  for(const eps of [.16,.08,.04]){
   const a=sim(h,f,eps,false),b=sim(h,f,eps,true);
   let d=0,norm=0;for(let i=0;i<a.A.length;i++){const r=(i+.5)*h;d+=r*h*((a.A[i]-b.A[i])**2+(a.B[i]-b.B[i])**2);norm+=r*h*(b.A[i]**2+b.B[i]**2);}
   const delta=Math.sqrt(d/norm);
   ck(a.ee<.002,"energy "+name+" "+a.ee);ck(a.gap>.5,"shell ordering");
   pairs.push({eps,delta,ee:a.ee,gap:a.gap,local:a.local,linearLocal:b.local,maxshift:a.maxshift,fieldRatio:a.fieldRatio});
  }
  if(name==="vacuum")ck(pairs.every(x=>x.delta===0),"vacuum field");else for(let i=1;i<3;i++)ck(pairs[i].delta/pairs[i-1].delta>.20&&pairs[i].delta/pairs[i-1].delta<.30,"cubic feedback "+name);
  rows.push({name,h,pairs});
 }
 return {weights,rows};
}
console.log(JSON.stringify(run(),null,2));
```
