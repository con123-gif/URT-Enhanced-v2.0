# X73 — Cold shape acceleration measures relaxed dilation spectral variance in a controlled triangle (2026-12-04)

Research Synthesis / exposition lane; handoff to RH Light Cone Manager, not a second board. User's physics-first correction controls. Preflight: BOARD blob ac611aa6 (M71), X72 blob 433419dc, EXPOSITION 920416bc, OBLIGATIONS f1b44be5, AGENTS and current Cathedral state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd read (relevant sections); unrelated Cathedral CI summary a0f4831e reports PASS 17:41:28Z, run 47386158700. Folder AGENTS.md absent (404). M71 already derived equilibrium spectral variance and compared equal/unequal weights; X72 already distinguished transient negative curvature from stationary resonances. Neither is a new result here. Searched board for same-geometry, homothetic motion and shape-variance/acceleration; auxiliary files and external literature not exhaustively searched. No novelty or independent audit claim. M71 requests operational distinction between same-geometry dilation spectrum and temporal assembly.

## Physical hypothesis and prediction

Can initial shape drift in a deliberately prepared nonstationary cluster diagnose equilibrium breathing-mode spread, rather than treating that drifting cluster itself as a resonator? In M71's central-pair Hamiltonian take three identical unit masses in a plane, U=sum_e h_e V_p(r_e), V_p(r)=r^(-2p)-2r^(-p), p>0. Use rest length, mass and energy units as M71. All positive depths h_e independently chosen; no arithmetic inputs. Centered equilateral unit-side triangle q has norm 1; let d=q. Prepare x=r q from rest, r>0, r!=1. Let L_h be the weighted triangle Laplacian acting on the particle index, tensored with the planar identity; write L. Instantaneous acceleration is -V_p'(r)L q, since each edge has length r. At equilibrium x=q the Hessian is H, and H d=V_p''(1)L d=2p² L d (not H=2p² L on the entire space). Let S=sum h_e and D=((h1-h2)^2+(h2-h3)^2+(h3-h1)^2)/2. The two translation-free eigenvalues of L_h are S±sqrt(D), directly from trace and principal minors. The columns of q have equal norms and are orthogonal in that subspace; hence d^T L d=S and ||L d||²=S²+D.

It follows exactly that ||(I-dd^T)a||²/(d^T a)² = D/S² = (||H d||²-(d^T H d)²)/(d^T H d)². Left: ratio of squared initial shape to radial acceleration in cold release, independent of r and p for the stipulated identical radial force shape. Right: normalized variance of squared eigenfrequencies in the relaxed dilation spectral measure, whose weights are squared overlaps with d. In dimensional units both ratios are dimensionless; acceleration conversion and squared-frequency units cancel separately. At r=1 the left is 0/0, not a measurement. At positive finite r!=1 and p>0, V_p' is nonzero. The orthogonal displacement includes every direction orthogonal to d; at the initial state translation and rotation projections vanish (pair force balances). This is not a generic result for non-equilateral clusters, unequal masses, edge-dependent potential shapes, or arbitrary excitation.

Starting from rest, displacement x(t)-x(0)=a(0)t²/2+O(t⁴) by time reversal and smooth local dynamics. Therefore its projected ratio tends to D/S² with O(t²) correction; use short-time paired extrapolation (4 R(t)-R(2t))/3 to reduce the leading time error. It need not equal the stationary quantity at late time. Uniform controls have exactly zero shape acceleration and symmetry preserves equilateral shape on the collision-free trajectory. No implication of equilibration, mode decay, actual spectral linewidth, stable transient modes, or universal arithmetic hierarchy.

Independent physical measurement: calibrate identical masses, common force law and individual bond depths, prepare a triangle at several scales, image initial displacement projected onto the original dilation and orthogonal coordinates, then separately measure the small-amplitude relaxed dilation frequency weights. Compare normalized squared-frequency variance, not frequency variance. Total depth held fixed (3), so at given p every equilibrium second moment equals 6p² regardless of depth asymmetry. Same initial radial force projection and potential energy likewise at given r,p. Strong contrast in shape response despite matching scalar quantities. This is a bridge between two independent measurements within a known mechanical model; it is not evidence for RH as physics.

## Executed certificate

144 velocity-Verlet trajectories (72 configurations; three power exponents p=2,3,4, three initial scales .85,1.15,1.35, uniform and two deterministic asymmetric depth sets plus five seeded random normalized depth sets; two dt resolutions). Independently evaluate H d by finite difference of force at equilibrium, compare instantaneous acceleration and extrapolated displacement ratios. Monitor energy, linear and angular momentum at every step. All assertions passed twice in local JS; no CI claim. For native p=3,r=1.35, depth triples (1,1,1),(.5,1,1.5),(.2,.8,2) give predicted ratios 0,1/12,.28; extrapolation agrees; at t=.5 the last two are .06565,.20498, demonstrating that the early-time identification must not be applied unchanged during assembly. Late ratios may be ill-conditioned near a zero radial displacement; no late-time convergence assertion. Maximum absolute energy discrepancy 0.00001556896525728435, not relative or a rigorous global bound. Force/Hessian/early/refinement residuals in receipt. Investigator-selected parameters, deliberately prepared equilateral initial states (not spontaneous formation), small sample of random controls not ensemble statistics, finite difference checks not full independent spectral diagonalization, no laboratory data or independent audit. No prime statistics tested. Supporting conventional physics only; no user notification requested. No other owner files, schedules or physical gates modified.

Reproduce with Node.js:

~~~javascript
function experiment(){
  let seed=731204;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
  const dot=(x,y)=>x.reduce((s,z,i)=>s+z*y[i],0),norm=x=>Math.sqrt(dot(x,x)),sub=(x,y)=>x.map((z,i)=>z-y[i]),scale=(x,s)=>x.map(z=>s*z);
  const q=Array.from({length:6},(_,i)=> (i%2?Math.sin(2*Math.PI*(i>>1)/3):Math.cos(2*Math.PI*(i>>1)/3))/Math.sqrt(3));
  const d=scale(q,1/norm(q)),edges=[[0,1],[0,2],[1,2]],ts=[.005,.01,.1,.5];
  function force(x,p,h){
    let a=Array(6).fill(0),U=0;
    edges.forEach(([i,j],e)=>{let dx=x[2*i]-x[2*j],dy=x[2*i+1]-x[2*j+1],r=Math.hypot(dx,dy),b=r**(-p),v=2*p*h[e]*(b-b*b)/r;U+=h[e]*(b*b-2*b);
      for(let l=0;l<2;l++){let f=-v*(l?dy:dx)/r;a[2*i+l]+=f;a[2*j+l]-=f}});
    return {a,U};
  }
  function run(x,p,h,dt){
    let v=Array(6).fill(0),f=force(x,p,h),E=f.U,maxE=0,maxP=0,maxJ=0,frames=[],j=0; x=x.slice();
    for(let k=0;k<=Math.round(ts.at(-1)/dt);k++){
      if(k===Math.round(ts[j]/dt)){frames.push(x.slice());j++}
      maxE=Math.max(maxE,Math.abs(f.U+dot(v,v)/2-E));maxP=Math.max(maxP,Math.hypot(v[0]+v[2]+v[4],v[1]+v[3]+v[5]));maxJ=Math.max(maxJ,Math.abs(x[0]*v[1]-x[1]*v[0]+x[2]*v[3]-x[3]*v[2]+x[4]*v[5]-x[5]*v[4]));
      if(k===Math.round(ts.at(-1)/dt))break;
      for(let i=0;i<6;i++){v[i]+=dt*f.a[i]/2;x[i]+=dt*v[i]}f=force(x,p,h);for(let i=0;i<6;i++)v[i]+=dt*f.a[i]/2;
    }return {frames,maxE,maxP,maxJ};
  }
  const weights=[["uniform",[1,1,1]],["asymmetric",[.5,1,1.5]],["strong",[.2,.8,2]]];
  for(let j=0;j<5;j++){let h=Array.from({length:3},()=>.25+rnd()*1.5);weights.push(["random"+j,scale(h,3/h.reduce((s,z)=>s+z,0))])}
  let max={force:0,hessian:0,early:0,refinement:0,energy:0,momentum:0,angular:0},rows=[];
  function ratio(y){let rad=dot(d,y),perp=sub(y,scale(d,rad));return dot(perp,perp)/rad**2}
  for(let p of [2,3,4])for(let [kind,h] of weights){
    let S=h.reduce((s,z)=>s+z,0),D=((h[0]-h[1])**2+(h[1]-h[2])**2+(h[2]-h[0])**2)/2,pred=D/S**2;
    const ep=1e-5,Hd=scale(sub(force(q.map((z,i)=>z-ep*d[i]),p,h).a,force(q.map((z,i)=>z+ep*d[i]),p,h).a),1/(2*ep));
    let hess=ratio(Hd),m2=dot(d,Hd);
    max.hessian=Math.max(max.hessian,Math.abs(hess-pred),Math.abs(m2/(2*p*p*S)-1));
    for(let r of [.85,1.15,1.35]){
      let x=scale(q,r),f=force(x,p,h),instant=ratio(f.a);max.force=Math.max(max.force,Math.abs(instant-pred));
      let a=run(x,p,h,.00025),b=run(x,p,h,.000125);
      for(let v of [a,b]){max.energy=Math.max(max.energy,v.maxE);max.momentum=Math.max(max.momentum,v.maxP);max.angular=Math.max(max.angular,v.maxJ)}
      let A=a.frames.map(z=>ratio(sub(z,x))),B=b.frames.map(z=>ratio(sub(z,x))),extr=(4*B[0]-B[1])/3;
      // At late radial zero crossings the ratio is ill-conditioned; compare early-time ratios only.
      max.refinement=Math.max(max.refinement,...A.slice(0,2).map((z,i)=>Math.abs(z-B[i])));
      max.early=Math.max(max.early,Math.abs(extr-pred));
      rows.push({p,kind,h,r,pred,hess,instant,early:extr,atT:B,radialAtT:b.frames.map(z=>dot(d,sub(z,x)))});
    }
  }
  if(max.force>1e-12||max.hessian>1e-6||max.early>5e-5||max.refinement>5e-5||max.energy>0.002||max.momentum>1e-9||max.angular>1e-9)throw Error(JSON.stringify(max));
  return {seed:731204,ts,trajectories:rows.length*2,max,rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Executed receipt (complete numerical rows):
~~~json
{
  "seed": 731204,
  "ts": [
    0.005,
    0.01,
    0.1,
    0.5
  ],
  "trajectories": 144,
  "max": {
    "force": 9.43689570931383e-16,
    "hessian": 3.256557024045037e-9,
    "early": 0.000003857657580430551,
    "refinement": 5.658783187589833e-7,
    "energy": 0.00001556896525728435,
    "momentum": 1.6978246909626372e-14,
    "angular": 6.6058269965196814e-15
  },
  "rows": [
    {
      "p": 2,
      "kind": "uniform",
      "h": [
        1,
        1,
        1
      ],
      "r": 0.85,
      "pred": 0,
      "hess": 3.4225065913268924e-24,
      "instant": 5.260847503734885e-31,
      "early": 2.1420592751966325e-24,
      "atT": [
        1.8544092561010143e-24,
        9.914591988141593e-25,
        1.232258646631331e-28,
        1.96662656931967e-30
      ],
      "radialAtT": [
        0.0000937946655235999,
        0.00037496754970063747,
        0.03495114289746421,
        0.35754633172128936
      ]
    },
    {
      "p": 2,
      "kind": "uniform",
      "h": [
        1,
        1,
        1
      ],
      "r": 1.15,
      "pred": 0,
      "hess": 3.4225065913268924e-24,
      "instant": 1.0071689121018325e-31,
      "early": -4.41521927838855e-24,
      "atT": [
        1.6419808802623487e-24,
        1.9813581356215044e-23,
        1.0990794430776467e-27,
        8.432436310900323e-30
      ],
      "radialAtT": [
        -0.000024050656328236376,
        -0.00009619940372098047,
        -0.009576512071160963,
        -0.19704434910497143
      ]
    },
    {
      "p": 2,
      "kind": "uniform",
      "h": [
        1,
        1,
        1
      ],
      "r": 1.35,
      "pred": 0,
      "hess": 3.4225065913268924e-24,
      "instant": 5.596886759937956e-32,
      "early": -9.420967413472035e-25,
      "atT": [
        4.48635116109528e-25,
        4.620830688479723e-24,
        3.531278911784952e-27,
        1.6556877973261207e-28
      ],
      "radialAtT": [
        -0.000027514343894789355,
        -0.0001100580128256944,
        -0.011013972869947864,
        -0.27419410571042846
      ]
    },
    {
      "p": 2,
      "kind": "asymmetric",
      "h": [
        0.5,
        1,
        1.5
      ],
      "r": 0.85,
      "pred": 0.08333333333333333,
      "hess": 0.08333333333302498,
      "instant": 0.08333333333333368,
      "early": 0.08333332809743133,
      "atT": [
        0.08332183782018959,
        0.08328736698846438,
        0.07916588686685742,
        0.040796437476387025
      ],
      "radialAtT": [
        0.0000937931994744827,
        0.0003749441231994795,
        0.034762272508820614,
        0.34454408756149113
      ]
    },
    {
      "p": 2,
      "kind": "asymmetric",
      "h": [
        0.5,
        1,
        1.5
      ],
      "r": 1.15,
      "pred": 0.08333333333333333,
      "hess": 0.08333333333302498,
      "instant": 0.08333333333333322,
      "early": 0.08333333434057132,
      "atT": [
        0.08333226847508009,
        0.08332907087860643,
        0.08289301794107937,
        0.06021704706982773
      ],
      "radialAtT": [
        -0.00002405063397304715,
        -0.00009619904573050575,
        -0.009572744813344407,
        -0.19133553706898665
      ]
    },
    {
      "p": 2,
      "kind": "asymmetric",
      "h": [
        0.5,
        1,
        1.5
      ],
      "r": 1.35,
      "pred": 0.08333333333333333,
      "hess": 0.08333333333302498,
      "instant": 0.08333333333333333,
      "early": 0.08333333352188611,
      "atT": [
        0.08333318441585269,
        0.0833327370977524,
        0.08327000844490076,
        0.07750772210197979
      ],
      "radialAtT": [
        -0.000027514348318474007,
        -0.00011005808359319222,
        -0.011014627998218937,
        -0.2727198276819891
      ]
    },
    {
      "p": 2,
      "kind": "strong",
      "h": [
        0.2,
        0.8,
        2
      ],
      "r": 0.85,
      "pred": 0.28,
      "hess": 0.27999999999887526,
      "instant": 0.28000000000000064,
      "early": 0.27999997802811233,
      "atT": [
        0.2799655590874754,
        0.2798623022655647,
        0.2677011301989728,
        0.1572992475572779
      ],
      "radialAtT": [
        0.0000937897397906351,
        0.00037488884889457695,
        0.0343242253409793,
        0.3145678784600565
      ]
    },
    {
      "p": 2,
      "kind": "strong",
      "h": [
        0.2,
        0.8,
        2
      ],
      "r": 1.15,
      "pred": 0.28,
      "hess": 0.27999999999887526,
      "instant": 0.27999999999999997,
      "early": 0.28000000303397843,
      "atT": [
        0.2799970368306066,
        0.2799881382204912,
        0.2787659361196155,
        0.20510194628402886
      ],
      "radialAtT": [
        -0.000024050581214521544,
        -0.00009619820083486548,
        -0.009563813193221698,
        -0.17740613673213962
      ]
    },
    {
      "p": 2,
      "kind": "strong",
      "h": [
        0.2,
        0.8,
        2
      ],
      "r": 1.35,
      "pred": 0.28,
      "hess": 0.27999999999887526,
      "instant": 0.2800000000000001,
      "early": 0.2800000004538011,
      "atT": [
        0.27999971306440835,
        0.27999885089623006,
        0.2798737313642002,
        0.2611689010054281
      ],
      "radialAtT": [
        -0.00002751435875740455,
        -0.00011005825059588894,
        -0.011016165362841036,
        -0.26824055327497986
      ]
    },
    {
      "p": 2,
      "kind": "random0",
      "h": [
        1.469686123349743,
        0.7532957129238154,
        0.7770181637264414
      ],
      "r": 0.85,
      "pred": 0.0551981598395011,
      "hess": 0.05519815983900337,
      "instant": 0.055198159839501104,
      "early": 0.05519815280705596,
      "atT": [
        0.05518730247294318,
        0.05515475147060483,
        0.051331290297868794,
        0.021669170855755916
      ],
      "radialAtT": [
        0.00009379369447594382,
        0.0003749520344829808,
        0.03482747682446,
        0.34973648001821367
      ]
    },
    {
      "p": 2,
      "kind": "random0",
      "h": [
        1.469686123349743,
        0.7532957129238154,
        0.7770181637264414
      ],
      "r": 1.15,
      "pred": 0.0551981598395011,
      "hess": 0.05519815983900337,
      "instant": 0.05519815983950111,
      "early": 0.05519816068557871,
      "atT": [
        0.05519732076001426,
        0.05519480098332091,
        0.054849008567021865,
        0.03498556180004285
      ],
      "radialAtT": [
        -0.000024050641520891983,
        -0.00009619916659043755,
        -0.009574010146234109,
        -0.19309497531414405
      ]
    },
    {
      "p": 2,
      "kind": "random0",
      "h": [
        1.469686123349743,
        0.7532957129238154,
        0.7770181637264414
      ],
      "r": 1.35,
      "pred": 0.0551981598395011,
      "hess": 0.05519815983900337,
      "instant": 0.05519815983950113,
      "early": 0.055198159932691414,
      "atT": [
        0.05519813596993132,
        0.05519806408165104,
        0.055185426486390465,
        0.05090519111422798
      ],
      "radialAtT": [
        -0.00002751434682536147,
        -0.00011005805969877981,
        -0.011014405439253734,
        -0.2730994291315623
      ]
    },
    {
      "p": 2,
      "kind": "random1",
      "h": [
        0.6317507861658299,
        0.6225941530548046,
        1.7456550607793655
      ],
      "r": 0.85,
      "pred": 0.13900735441063067,
      "hess": 0.1390073544098757,
      "instant": 0.13900735441063125,
      "early": 0.13900733629051168,
      "atT": [
        0.1389804116229622,
        0.1388996376203138,
        0.1294292374578577,
        0.0555522695992219
      ],
      "radialAtT": [
        0.0000937922201483969,
        0.0003749284801640119,
        0.034641595031784524,
        0.33826059922364937
      ]
    },
    {
      "p": 2,
      "kind": "random1",
      "h": [
        0.6317507861658299,
        0.6225941530548046,
        1.7456550607793655
      ],
      "r": 1.15,
      "pred": 0.13900735441063067,
      "hess": 0.1390073544098757,
      "instant": 0.13900735441063058,
      "early": 0.1390073565030797,
      "atT": [
        0.13900535331996802,
        0.13899934377063305,
        0.13817203809398673,
        0.0874040430412315
      ],
      "radialAtT": [
        -0.000024050619037341754,
        -0.00009619880653598871,
        -0.009570201539327715,
        -0.1869781851393777
      ]
    },
    {
      "p": 2,
      "kind": "random1",
      "h": [
        0.6317507861658299,
        0.6225941530548046,
        1.7456550607793655
      ],
      "r": 1.35,
      "pred": 0.13900735441063067,
      "hess": 0.1390073544098757,
      "instant": 0.13900735441063075,
      "early": 0.13900735459986768,
      "atT": [
        0.13900735199471467,
        0.13900734417925567,
        0.13899850583289355,
        0.1282267487578336
      ],
      "radialAtT": [
        -0.000027514351273625775,
        -0.00011005813086688399,
        -0.011015060123388352,
        -0.27120147575896786
      ]
    },
    {
      "p": 2,
      "kind": "random2",
      "h": [
        1.2356650482522749,
        1.2463420180175964,
        0.5179929337301286
      ],
      "r": 0.85,
      "pred": 0.05809220279046951,
      "hess": 0.0580922027907696,
      "instant": 0.058092202790469276,
      "early": 0.05809220231710697,
      "atT": [
        0.05808652028027369,
        0.05806947416977384,
        0.05596409941381854,
        0.031683201907467755
      ],
      "radialAtT": [
        0.00009379364349775668,
        0.00037495121679297804,
        0.03481798394220762,
        0.3478358689777379
      ]
    },
    {
      "p": 2,
      "kind": "random2",
      "h": [
        1.2356650482522749,
        1.2463420180175964,
        0.5179929337301286
      ],
      "r": 1.15,
      "pred": 0.05809220279046951,
      "hess": 0.0580922027907696,
      "instant": 0.058092202790469526,
      "early": 0.05809220337070217,
      "atT": [
        0.058091535087135895,
        0.05808953023643706,
        0.05781835293365625,
        0.045716154348973935
      ],
      "radialAtT": [
        -0.000024050640744875305,
        -0.00009619915417100469,
        -0.009573893022098334,
        -0.19322036140361687
      ]
    },
    {
      "p": 2,
      "kind": "random2",
      "h": [
        1.2356650482522749,
        1.2463420180175964,
        0.5179929337301286
      ],
      "r": 1.35,
      "pred": 0.05809220279046951,
      "hess": 0.0580922027907696,
      "instant": 0.058092202790469456,
      "early": 0.05809220294950651,
      "atT": [
        0.058092030146194,
        0.05809151173625647,
        0.058021030598808795,
        0.05437581228630095
      ],
      "radialAtT": [
        -0.000027514346978562565,
        -0.00011005806215905383,
        -0.011014431062644837,
        -0.2733068858162056
      ]
    },
    {
      "p": 2,
      "kind": "random3",
      "h": [
        0.5972079833687045,
        1.8333682647571325,
        0.569423751874163
      ],
      "r": 0.85,
      "pred": 0.17368999646939037,
      "hess": 0.1736899964710387,
      "instant": 0.17368999646938976,
      "early": 0.17368997438394387,
      "atT": [
        0.1736570418782839,
        0.17355824436130396,
        0.16197048255583657,
        0.07058099448533171
      ],
      "radialAtT": [
        0.00009379161004022395,
        0.0003749187333789173,
        0.03456507161554204,
        0.33353582674685517
      ]
    },
    {
      "p": 2,
      "kind": "random3",
      "h": [
        0.5972079833687045,
        1.8333682647571325,
        0.569423751874163
      ],
      "r": 1.15,
      "pred": 0.17368999646939037,
      "hess": 0.1736899964710387,
      "instant": 0.17368999646939043,
      "early": 0.17368999902758675,
      "atT": [
        0.17368757277394611,
        0.1736802940130242,
        0.17267727625678425,
        0.10968721594787847
      ],
      "radialAtT": [
        -0.000024050609733432074,
        -0.00009619865753367963,
        -0.009568623200079557,
        -0.18443583950256165
      ]
    },
    {
      "p": 2,
      "kind": "random3",
      "h": [
        0.5972079833687045,
        1.8333682647571325,
        0.569423751874163
      ],
      "r": 1.35,
      "pred": 0.17368999646939037,
      "hess": 0.1736899964710387,
      "instant": 0.17368999646939018,
      "early": 0.17368999669019713,
      "atT": [
        0.17369001026056158,
        0.1736900509716549,
        0.17368585954665622,
        0.16035463855881754
      ],
      "radialAtT": [
        -0.000027514353114393656,
        -0.00011005816031720868,
        -0.011015330570660455,
        -0.27035594515541056
      ]
    },
    {
      "p": 2,
      "kind": "random4",
      "h": [
        0.8995207267827814,
        1.3021022898572805,
        0.7983769833599382
      ],
      "r": 0.85,
      "pred": 0.023668953120385236,
      "hess": 0.023668953120998926,
      "instant": 0.023668953120385007,
      "early": 0.02366895049967102,
      "atT": [
        0.023664528119182973,
        0.023651260977718837,
        0.02208540361208263,
        0.009559550492287742
      ],
      "radialAtT": [
        0.00009379424913244172,
        0.00037496089640057657,
        0.03489785897571032,
        0.3541123092290685
      ]
    },
    {
      "p": 2,
      "kind": "random4",
      "h": [
        0.8995207267827814,
        1.3021022898572805,
        0.7983769833599382
      ],
      "r": 1.15,
      "pred": 0.023668953120385236,
      "hess": 0.023668953120998926,
      "instant": 0.023668953120385285,
      "early": 0.0236689534793577,
      "atT": [
        0.023668595701326376,
        0.023667522367232404,
        0.023520592255392478,
        0.015444285512384037
      ],
      "radialAtT": [
        -0.000024050649978906562,
        -0.00009619930204085006,
        -0.009575440511463857,
        -0.19537402833543055
      ]
    },
    {
      "p": 2,
      "kind": "random4",
      "h": [
        0.8995207267827814,
        1.3021022898572805,
        0.7983769833599382
      ],
      "r": 1.35,
      "pred": 0.023668953120385236,
      "hess": 0.023668953120998926,
      "instant": 0.023668953120385198,
      "early": 0.023668953166648993,
      "atT": [
        0.023668932564933097,
        0.023668870759785413,
        0.02365941411714972,
        0.021869928196650335
      ],
      "radialAtT": [
        -0.000027514345151520864,
        -0.0001100580329251049,
        -0.011014158622858271,
        -0.27375166476204726
      ]
    },
    {
      "p": 3,
      "kind": "uniform",
      "h": [
        1,
        1,
        1
      ],
      "r": 0.85,
      "pred": 0,
      "hess": 6.0852645848929255e-24,
      "instant": 1.0738112671810352e-30,
      "early": 7.821229333125295e-26,
      "atT": [
        5.904721561665888e-26,
        1.5519824728766787e-27,
        1.3144080904420188e-28,
        3.7641271958223434e-29
      ],
      "radialAtT": [
        0.0002706608530696384,
        0.0010806200279362282,
        0.08795705268097634,
        0.5137344935999827
      ]
    },
    {
      "p": 3,
      "kind": "uniform",
      "h": [
        1,
        1,
        1
      ],
      "r": 1.15,
      "pred": 0,
      "hess": 6.0852645848929255e-24,
      "instant": 7.242709187288135e-32,
      "early": 4.025753947009266e-23,
      "atT": [
        3.4031097914258875e-23,
        1.53517732467575e-23,
        9.38358747045377e-27,
        1.1711295056033738e-30
      ],
      "radialAtT": [
        -0.00004405815147338233,
        -0.0001762266595801942,
        -0.017537427153062092,
        -0.23975328090207726
      ]
    },
    {
      "p": 3,
      "kind": "uniform",
      "h": [
        1,
        1,
        1
      ],
      "r": 1.35,
      "pred": 0,
      "hess": 6.0852645848929255e-24,
      "instant": 1.524857985991214e-31,
      "early": 1.8448676553855274e-23,
      "atT": [
        1.4438780253029847e-23,
        2.4090913505535712e-24,
        3.823967243449505e-27,
        2.049773680823538e-29
      ],
      "radialAtT": [
        -0.00004020820822152341,
        -0.00016083749280174073,
        -0.016144979869875734,
        -0.4114949727114161
      ]
    },
    {
      "p": 3,
      "kind": "asymmetric",
      "h": [
        0.5,
        1,
        1.5
      ],
      "r": 0.85,
      "pred": 0.08333333333333333,
      "hess": 0.08333333333292221,
      "instant": 0.0833333333333337,
      "early": 0.08333319465753648,
      "atT": [
        0.08329440210317483,
        0.08317802444008986,
        0.07210755032167386,
        0.02830363063218297
      ],
      "radialAtT": [
        0.00027064677968429703,
        0.0010803961666606856,
        0.08680342025698785,
        0.4942796822713016
      ]
    },
    {
      "p": 3,
      "kind": "asymmetric",
      "h": [
        0.5,
        1,
        1.5
      ],
      "r": 1.15,
      "pred": 0.08333333333333333,
      "hess": 0.08333333333292221,
      "instant": 0.08333333333333319,
      "early": 0.08333333549583799,
      "atT": [
        0.08333202148424379,
        0.08332807944946122,
        0.08275205296473369,
        0.015080722047218876
      ],
      "radialAtT": [
        -0.0000440581102274845,
        -0.0001762259982986257,
        -0.01752938051312272,
        -0.21641893857636707
      ]
    },
    {
      "p": 3,
      "kind": "asymmetric",
      "h": [
        0.5,
        1,
        1.5
      ],
      "r": 1.35,
      "pred": 0.08333333333333333,
      "hess": 0.08333333333292221,
      "instant": 0.08333333333333341,
      "early": 0.08333333331221776,
      "atT": [
        0.08333359020429033,
        0.08333436088050807,
        0.08343021974452122,
        0.06565143394184171
      ],
      "radialAtT": [
        -0.00004020824056276951,
        -0.00016083801045152333,
        -0.016150082757321802,
        -0.39892253829572794
      ]
    },
    {
      "p": 3,
      "kind": "strong",
      "h": [
        0.2,
        0.8,
        2
      ],
      "r": 0.85,
      "pred": 0.28,
      "hess": 0.27999999999850017,
      "instant": 0.28000000000000086,
      "early": 0.2799995161475677,
      "atT": [
        0.27988377753494,
        0.27953656169705693,
        0.2476340618023637,
        0.11719214841071632
      ],
      "radialAtT": [
        0.00027061357291270567,
        0.0010798682598700663,
        0.08417989768690431,
        0.4471123016169301
      ]
    },
    {
      "p": 3,
      "kind": "strong",
      "h": [
        0.2,
        0.8,
        2
      ],
      "r": 1.15,
      "pred": 0.28,
      "hess": 0.27999999999850017,
      "instant": 0.27999999999999986,
      "early": 0.28000000667174074,
      "atT": [
        0.2799964410635051,
        0.279985744238798,
        0.2783878987156921,
        0.09464560755704221
      ],
      "radialAtT": [
        -0.000044058012881550824,
        -0.0001762244374001783,
        -0.017510077581050207,
        -0.17148061851045626
      ]
    },
    {
      "p": 3,
      "kind": "strong",
      "h": [
        0.2,
        0.8,
        2
      ],
      "r": 1.35,
      "pred": 0.28,
      "hess": 0.27999999999850017,
      "instant": 0.28000000000000014,
      "early": 0.2799999997674263,
      "atT": [
        0.2800009691162191,
        0.2800038771625974,
        0.2803716605764669,
        0.2049816502829233
      ],
      "radialAtT": [
        -0.0000402083168873492,
        -0.000160839232103989,
        -0.016162121287516644,
        -0.358778867987557
      ]
    },
    {
      "p": 3,
      "kind": "random0",
      "h": [
        1.469686123349743,
        0.7532957129238154,
        0.7770181637264414
      ],
      "r": 0.85,
      "pred": 0.0551981598395011,
      "hess": 0.05519815983883749,
      "instant": 0.055198159839501104,
      "early": 0.055198008444277046,
      "atT": [
        0.055161689987217065,
        0.05505273461603714,
        0.045153505497037075,
        0.014528198772938712
      ],
      "radialAtT": [
        0.0002706515322077886,
        0.0010804718130856708,
        0.0872177698538647,
        0.502475195008372
      ]
    },
    {
      "p": 3,
      "kind": "random0",
      "h": [
        1.469686123349743,
        0.7532957129238154,
        0.7770181637264414
      ],
      "r": 1.15,
      "pred": 0.0551981598395011,
      "hess": 0.05519815983883749,
      "instant": 0.055198159839501076,
      "early": 0.05519816169603586,
      "atT": [
        0.05519719332223315,
        0.05519428820082502,
        0.05475889433833696,
        0.0001522830809767282
      ],
      "radialAtT": [
        -0.00004405812415231476,
        -0.00017622622151819447,
        -0.017532048000648778,
        -0.2245476253666684
      ]
    },
    {
      "p": 3,
      "kind": "random0",
      "h": [
        1.469686123349743,
        0.7532957129238154,
        0.7770181637264414
      ],
      "r": 1.35,
      "pred": 0.0551981598395011,
      "hess": 0.05519815983883749,
      "instant": 0.05519815983950111,
      "early": 0.05519815969609029,
      "atT": [
        0.05519854875051214,
        0.05519971591377768,
        0.05534949533846908,
        0.039243443949692106
      ],
      "radialAtT": [
        -0.000040208229643629266,
        -0.00016083783568141848,
        -0.016148359452491618,
        -0.40152333334171464
      ]
    },
    {
      "p": 3,
      "kind": "random1",
      "h": [
        0.6317507861658299,
        0.6225941530548046,
        1.7456550607793655
      ],
      "r": 0.85,
      "pred": 0.13900735441063067,
      "hess": 0.1390073544096241,
      "instant": 0.13900735441063142,
      "early": 0.1390069720778386,
      "atT": [
        0.13891699923760834,
        0.1386470807169175,
        0.1142016041259437,
        0.03755076390774211
      ],
      "radialAtT": [
        0.0002706373815818022,
        0.0010802468714371718,
        0.08612080104639111,
        0.48581638253215154
      ]
    },
    {
      "p": 3,
      "kind": "random1",
      "h": [
        0.6317507861658299,
        0.6225941530548046,
        1.7456550607793655
      ],
      "r": 1.15,
      "pred": 0.13900735441063067,
      "hess": 0.1390073544096241,
      "instant": 0.13900735441063058,
      "early": 0.1390073590076171,
      "atT": [
        0.13900508854397256,
        0.13899827715303892,
        0.13796632622737853,
        0.00009665034426953416
      ],
      "radialAtT": [
        -0.00004405808266817945,
        -0.00017622555632691158,
        -0.01752380544929657,
        -0.20362850364863488
      ]
    },
    {
      "p": 3,
      "kind": "random1",
      "h": [
        0.6317507861658299,
        0.6225941530548046,
        1.7456550607793655
      ],
      "r": 1.35,
      "pred": 0.13900735441063067,
      "hess": 0.1390073544096241,
      "instant": 0.13900735441063072,
      "early": 0.13900735399729858,
      "atT": [
        0.13900839068205717,
        0.13901150073633292,
        0.1394118483740671,
        0.09345597145888558
      ],
      "radialAtT": [
        -0.00004020826216950658,
        -0.00016083835628718878,
        -0.016153489788284205,
        -0.3837265751795419
      ]
    },
    {
      "p": 3,
      "kind": "random2",
      "h": [
        1.2356650482522749,
        1.2463420180175964,
        0.5179929337301286
      ],
      "r": 0.85,
      "pred": 0.05809220279046951,
      "hess": 0.05809220279086965,
      "instant": 0.058092202790469186,
      "early": 0.058092155509093774,
      "atT": [
        0.058072702861011884,
        0.058014344916766214,
        0.05202060469545155,
        0.022129912686675784
      ],
      "radialAtT": [
        0.0002706510412984887,
        0.0010804639015288605,
        0.08712875405261167,
        0.49898098629822274
      ]
    },
    {
      "p": 3,
      "kind": "random2",
      "h": [
        1.2356650482522749,
        1.2463420180175964,
        0.5179929337301286
      ],
      "r": 1.15,
      "pred": 0.05809220279046951,
      "hess": 0.05809220279086965,
      "instant": 0.058092202790469526,
      "early": 0.058092203989685565,
      "atT": [
        0.05809132324868698,
        0.058088681025691216,
        0.057713165938229255,
        0.015140077122266388
      ],
      "radialAtT": [
        -0.000044058122721576584,
        -0.00017622619864470792,
        -0.01753187149841409,
        -0.22259290795881004
      ]
    },
    {
      "p": 3,
      "kind": "random2",
      "h": [
        1.2356650482522749,
        1.2463420180175964,
        0.5179929337301286
      ],
      "r": 1.35,
      "pred": 0.05809220279046951,
      "hess": 0.05809220279086965,
      "instant": 0.058092202790469435,
      "early": 0.05809220288872832,
      "atT": [
        0.058092205709032986,
        0.05809221416994698,
        0.0580893650877572,
        0.0501428943877315
      ],
      "radialAtT": [
        -0.000040208230766826646,
        -0.00016083785365879357,
        -0.016148537690941524,
        -0.4046624663369901
      ]
    },
    {
      "p": 3,
      "kind": "random3",
      "h": [
        0.5972079833687045,
        1.8333682647571325,
        0.569423751874163
      ],
      "r": 0.85,
      "pred": 0.17368999646939037,
      "hess": 0.17368999647158817,
      "instant": 0.17368999646938943,
      "early": 0.17368952985119837,
      "atT": [
        0.1735795225282163,
        0.17324950055927,
        0.14331599616320023,
        0.047914903380691286
      ],
      "radialAtT": [
        0.0002706315259967387,
        0.001080153806198616,
        0.08567156498347533,
        0.47887383286209617
      ]
    },
    {
      "p": 3,
      "kind": "random3",
      "h": [
        0.5972079833687045,
        1.8333682647571325,
        0.569423751874163
      ],
      "r": 1.15,
      "pred": 0.17368999646939037,
      "hess": 0.17368999647158817,
      "instant": 0.1736899964693904,
      "early": 0.17369000211122584,
      "atT": [
        0.173687264095317,
        0.17367905004759057,
        0.1724305840628784,
        0.00024218642699211953
      ],
      "radialAtT": [
        -0.00004405806550071633,
        -0.00017622528103710904,
        -0.017520377276654654,
        -0.19547864328033243
      ]
    },
    {
      "p": 3,
      "kind": "random3",
      "h": [
        0.5972079833687045,
        1.8333682647571325,
        0.569423751874163
      ],
      "r": 1.35,
      "pred": 0.17368999646939037,
      "hess": 0.17368999647158817,
      "instant": 0.17368999646939004,
      "early": 0.17368999594415332,
      "atT": [
        0.17369128493845634,
        0.17369515192136545,
        0.17419323398949618,
        0.11519566818284144
      ],
      "radialAtT": [
        -0.00004020827562983505,
        -0.00016083857172922102,
        -0.0161556126090254,
        -0.37591224175445714
      ]
    },
    {
      "p": 3,
      "kind": "random4",
      "h": [
        0.8995207267827814,
        1.3021022898572805,
        0.7983769833599382
      ],
      "r": 0.85,
      "pred": 0.023668953120385236,
      "hess": 0.02366895312120351,
      "instant": 0.023668953120384903,
      "early": 0.023668893936040367,
      "atT": [
        0.023654061608505427,
        0.023609564625900612,
        0.01951981531187194,
        0.006409627497380139
      ],
      "radialAtT": [
        0.0002706568560882375,
        0.0010805564608436775,
        0.08763619326933525,
        0.5087663988966952
      ]
    },
    {
      "p": 3,
      "kind": "random4",
      "h": [
        0.8995207267827814,
        1.3021022898572805,
        0.7983769833599382
      ],
      "r": 1.15,
      "pred": 0.023668953120385236,
      "hess": 0.02366895312120351,
      "instant": 0.023668953120385288,
      "early": 0.02366895388234407,
      "atT": [
        0.02366853394331569,
        0.02366727412623055,
        0.02348017686558928,
        0.00041863632318150007
      ],
      "radialAtT": [
        -0.0000440581397582934,
        -0.00017622647174789585,
        -0.017535130152319747,
        -0.23300061687943796
      ]
    },
    {
      "p": 3,
      "kind": "random4",
      "h": [
        0.8995207267827814,
        1.3021022898572805,
        0.7983769833599382
      ],
      "r": 1.35,
      "pred": 0.023668953120385236,
      "hess": 0.02366895312120351,
      "instant": 0.02366895312038514,
      "early": 0.023668953073756483,
      "atT": [
        0.02366909805892766,
        0.023669533014441194,
        0.02372509009207047,
        0.017626173570527405
      ],
      "radialAtT": [
        -0.00004020821740784177,
        -0.00016083763982922264,
        -0.016146429144895034,
        -0.40758047932458796
      ]
    },
    {
      "p": 4,
      "kind": "uniform",
      "h": [
        1,
        1,
        1
      ],
      "r": 0.85,
      "pred": 0,
      "hess": 3.4226935583341e-24,
      "instant": 1.2837034535088093e-30,
      "early": 5.207212020855298e-27,
      "atT": [
        4.327079850787818e-27,
        1.6866833405853794e-27,
        1.3839555351177192e-29,
        4.906432011438423e-29
      ],
      "radialAtT": [
        0.0006181158218508548,
        0.0024605460878045398,
        0.1610278256489689,
        0.7442870598460638
      ]
    },
    {
      "p": 4,
      "kind": "uniform",
      "h": [
        1,
        1,
        1
      ],
      "r": 1.15,
      "pred": 0,
      "hess": 3.4226935583341e-24,
      "instant": 3.7764018896762456e-32,
      "early": 1.0162617857526527e-22,
      "atT": [
        7.693055385334064e-23,
        2.8436796875667637e-24,
        1.3496923733395393e-27,
        2.8774499733927483e-28
      ],
      "radialAtT": [
        -0.00006387409549291581,
        -0.00025549394685063574,
        -0.02549505958057679,
        -0.13993853028872666
      ]
    },
    {
      "p": 4,
      "kind": "uniform",
      "h": [
        1,
        1,
        1
      ],
      "r": 1.35,
      "pred": 0,
      "hess": 3.4226935583341e-24,
      "instant": 2.8625261030350975e-31,
      "early": 2.4426590057138714e-23,
      "atT": [
        1.8569977299662298e-23,
        1.0001390272330504e-24,
        2.4598228447389616e-29,
        4.181883549198793e-29
      ],
      "radialAtT": [
        -0.00004676225075497086,
        -0.0001870596194866531,
        -0.018846979317877918,
        -0.4701896996589192
      ]
    },
    {
      "p": 4,
      "kind": "asymmetric",
      "h": [
        0.5,
        1,
        1.5
      ],
      "r": 0.85,
      "pred": 0.08333333333333333,
      "hess": 0.08333333333302498,
      "instant": 0.08333333333333372,
      "early": 0.08333219277903836,
      "atT": [
        0.08323112023403256,
        0.08292790259901515,
        0.0634249663831926,
        0.03407843699631826
      ],
      "radialAtT": [
        0.0006180326248427872,
        0.002459236902793575,
        0.15776839588555922,
        0.7221777182694425
      ]
    },
    {
      "p": 4,
      "kind": "asymmetric",
      "h": [
        0.5,
        1,
        1.5
      ],
      "r": 1.15,
      "pred": 0.08333333333333333,
      "hess": 0.08333333333302498,
      "instant": 0.08333333333333334,
      "early": 0.08333333692169652,
      "atT": [
        0.08333234294749384,
        0.08332936102488579,
        0.0828067689652743,
        0.17674199978985625
      ],
      "radialAtT": [
        -0.00006387407866150306,
        -0.0002554936741186964,
        -0.025487450997444358,
        -0.13198946144060764
      ]
    },
    {
      "p": 4,
      "kind": "asymmetric",
      "h": [
        0.5,
        1,
        1.5
      ],
      "r": 1.35,
      "pred": 0.08333333333333333,
      "hess": 0.08333333333302498,
      "instant": 0.08333333333333345,
      "early": 0.08333333285873491,
      "atT": [
        0.08333416547570247,
        0.08333666332660511,
        0.08366426063781394,
        0.037328787951579886
      ],
      "radialAtT": [
        -0.00004676232443111873,
        -0.00018706079897953896,
        -0.0188589259743957,
        -0.42143682920226094
      ]
    },
    {
      "p": 4,
      "kind": "strong",
      "h": [
        0.2,
        0.8,
        2
      ],
      "r": 0.85,
      "pred": 0.28,
      "hess": 0.27999999999887515,
      "instant": 0.28000000000000097,
      "early": 0.2799961423424196,
      "atT": [
        0.27969573210923676,
        0.27879450140968814,
        0.2236623955856099,
        0.13479731152693747
      ],
      "radialAtT": [
        0.0006178363809027987,
        0.0024561534681520735,
        0.1503984718872679,
        0.6672268500172958
      ]
    },
    {
      "p": 4,
      "kind": "strong",
      "h": [
        0.2,
        0.8,
        2
      ],
      "r": 1.15,
      "pred": 0.28,
      "hess": 0.27999999999887515,
      "instant": 0.28,
      "early": 0.2800000111903917,
      "atT": [
        0.27999750739819834,
        0.2799899960216182,
        0.27857203445819423,
        0.6677621698912872
      ],
      "radialAtT": [
        -0.00006387403892599282,
        -0.00025549302963711966,
        -0.02546837034724474,
        -0.11000416522640862
      ]
    },
    {
      "p": 4,
      "kind": "strong",
      "h": [
        0.2,
        0.8,
        2
      ],
      "r": 1.35,
      "pred": 0.28,
      "hess": 0.27999999999887515,
      "instant": 0.28000000000000036,
      "early": 0.27999999830926486,
      "atT": [
        0.2800026878809653,
        0.2800107565960666,
        0.28107499577596295,
        0.12399440175082212
      ],
      "radialAtT": [
        -0.00004676249830730624,
        -0.00018706358264446214,
        -0.01888717668825548,
        -0.325389616942861
      ]
    },
    {
      "p": 4,
      "kind": "random0",
      "h": [
        1.469686123349743,
        0.7532957129238154,
        0.7770181637264414
      ],
      "r": 0.85,
      "pred": 0.0551981598395011,
      "hess": 0.055198159839003405,
      "instant": 0.055198159839501076,
      "early": 0.05519696150773016,
      "atT": [
        0.05510301567960924,
        0.05482117819524647,
        0.038132817027321804,
        0.019101601190458607
      ],
      "radialAtT": [
        0.0006180607303646415,
        0.0024596799365365143,
        0.15900061886243774,
        0.7315959244316788
      ]
    },
    {
      "p": 4,
      "kind": "random0",
      "h": [
        1.469686123349743,
        0.7532957129238154,
        0.7770181637264414
      ],
      "r": 1.15,
      "pred": 0.0551981598395011,
      "hess": 0.055198159839003405,
      "instant": 0.055198159839501125,
      "early": 0.05519816292417276,
      "atT": [
        0.05519757269005216,
        0.05519580198769036,
        0.05484305832744174,
        0.20622714631899916
      ],
      "radialAtT": [
        -0.00006387408434221586,
        -0.00025549376606414634,
        -0.025489849954289313,
        -0.14202872921018275
      ]
    },
    {
      "p": 4,
      "kind": "random0",
      "h": [
        1.469686123349743,
        0.7532957129238154,
        0.7770181637264414
      ],
      "r": 1.35,
      "pred": 0.0551981598395011,
      "hess": 0.055198159839003405,
      "instant": 0.055198159839501056,
      "early": 0.05519815923482634,
      "atT": [
        0.05519908854652655,
        0.055201876481627166,
        0.05557039710548108,
        0.008834361118578923
      ],
      "radialAtT": [
        -0.00004676229955629303,
        -0.0001870604007665791,
        -0.018854902000779213,
        -0.4313108136969758
      ]
    },
    {
      "p": 4,
      "kind": "random1",
      "h": [
        0.6317507861658299,
        0.6225941530548046,
        1.7456550607793655
      ],
      "r": 0.85,
      "pred": 0.13900735441063067,
      "hess": 0.1390073544098758,
      "instant": 0.13900735441063133,
      "early": 0.13900434231574846,
      "atT": [
        0.1387719266125228,
        0.13807467950284583,
        0.09689721823034565,
        0.04936887540367129
      ],
      "radialAtT": [
        0.0006179771074882185,
        0.002458366337288917,
        0.156018780032347,
        0.7127309320407219
      ]
    },
    {
      "p": 4,
      "kind": "random1",
      "h": [
        0.6317507861658299,
        0.6225941530548046,
        1.7456550607793655
      ],
      "r": 1.15,
      "pred": 0.13900735441063067,
      "hess": 0.1390073544098758,
      "instant": 0.13900735441063067,
      "early": 0.13900736210426506,
      "atT": [
        0.13900606680887215,
        0.1390021809226934,
        0.1381860085728782,
        0.3894108302418308
      ],
      "radialAtT": [
        -0.00006387406740784416,
        -0.00025549349136927944,
        -0.025481670805851633,
        -0.14101116058179558
      ]
    },
    {
      "p": 4,
      "kind": "random1",
      "h": [
        0.6317507861658299,
        0.6225941530548046,
        1.7456550607793655
      ],
      "r": 1.35,
      "pred": 0.13900735441063067,
      "hess": 0.1390073544098758,
      "instant": 0.13900735441063092,
      "early": 0.1390073528333731,
      "atT": [
        0.1390097284727116,
        0.13901685539072706,
        0.13996009722251337,
        0.017301837681236772
      ],
      "radialAtT": [
        -0.00004676237365390549,
        -0.00018706158702531072,
        -0.01886694496740922,
        -0.3796937138390324
      ]
    },
    {
      "p": 4,
      "kind": "random2",
      "h": [
        1.2356650482522749,
        1.2463420180175964,
        0.5179929337301286
      ],
      "r": 0.85,
      "pred": 0.05809220279046951,
      "hess": 0.05809220279076957,
      "instant": 0.05809220279046922,
      "early": 0.058091768254916964,
      "atT": [
        0.05804048746462573,
        0.05788664509375203,
        0.046692245593113225,
        0.02564804387121875
      ],
      "radialAtT": [
        0.0006180578069671053,
        0.00245963234236644,
        0.15863888529845804,
        0.7274905167901815
      ]
    },
    {
      "p": 4,
      "kind": "random2",
      "h": [
        1.2356650482522749,
        1.2463420180175964,
        0.5179929337301286
      ],
      "r": 1.15,
      "pred": 0.05809220279046951,
      "hess": 0.05809220279076957,
      "instant": 0.058092202790469484,
      "early": 0.05809220476332016,
      "atT": [
        0.05809141792328732,
        0.05808905740318882,
        0.05771432043172136,
        0.05695557477753355
      ],
      "radialAtT": [
        -0.00006387408376165491,
        -0.00025549375687256975,
        -0.025489943054630763,
        -0.12973939288604927
      ]
    },
    {
      "p": 4,
      "kind": "random2",
      "h": [
        1.2356650482522749,
        1.2463420180175964,
        0.5179929337301286
      ],
      "r": 1.35,
      "pred": 0.05809220279046951,
      "hess": 0.05809220279076957,
      "instant": 0.05809220279046945,
      "early": 0.05809220269385825,
      "atT": [
        0.058092493073752735,
        0.058093364213436194,
        0.058204985698440036,
        0.038062546350525944
      ],
      "radialAtT": [
        -0.00004676230211465308,
        -0.00018706044170759985,
        -0.018855297241363207,
        -0.44022050589230716
      ]
    },
    {
      "p": 4,
      "kind": "random3",
      "h": [
        0.5972079833687045,
        1.8333682647571325,
        0.569423751874163
      ],
      "r": 0.85,
      "pred": 0.17368999646939037,
      "hess": 0.17368999647103875,
      "instant": 0.17368999646938954,
      "early": 0.1736863205370868,
      "atT": [
        0.1734022315632178,
        0.1725499646416108,
        0.12203269261876831,
        0.06276476806138474
      ],
      "radialAtT": [
        0.0006179425074409984,
        0.002457823070445628,
        0.15479832751670963,
        0.704830337699786
      ]
    },
    {
      "p": 4,
      "kind": "random3",
      "h": [
        0.5972079833687045,
        1.8333682647571325,
        0.569423751874163
      ],
      "r": 1.15,
      "pred": 0.17368999646939037,
      "hess": 0.17368999647103875,
      "instant": 0.1736899964693903,
      "early": 0.17369000590661987,
      "atT": [
        0.1736884714882077,
        0.17368386823297122,
        0.17270191006497393,
        0.4365186675195252
      ],
      "radialAtT": [
        -0.00006387406039965758,
        -0.0002554933776473106,
        -0.02547822354425392,
        -0.13886809917140586
      ]
    },
    {
      "p": 4,
      "kind": "random3",
      "h": [
        0.5972079833687045,
        1.8333682647571325,
        0.569423751874163
      ],
      "r": 1.35,
      "pred": 0.17368999646939037,
      "hess": 0.17368999647103875,
      "instant": 0.17368999646939004,
      "early": 0.1736899945201751,
      "atT": [
        0.17369292072340897,
        0.1737016993331105,
        0.17486377793319216,
        0.02130097837252749
      ],
      "radialAtT": [
        -0.00004676240431719128,
        -0.0001870620779361167,
        -0.018871931734115527,
        -0.36097119419012924
      ]
    },
    {
      "p": 4,
      "kind": "random4",
      "h": [
        0.8995207267827814,
        1.3021022898572805,
        0.7983769833599382
      ],
      "r": 0.85,
      "pred": 0.023668953120385236,
      "hess": 0.023668953120998922,
      "instant": 0.02366895312038491,
      "early": 0.023668480218958055,
      "atT": [
        0.023630046073166173,
        0.023514743635790526,
        0.01655933625441101,
        0.008309662646496147
      ],
      "radialAtT": [
        0.0006180921955029729,
        0.002460174487494072,
        0.1601414957014203,
        0.738688911714218
      ]
    },
    {
      "p": 4,
      "kind": "random4",
      "h": [
        0.8995207267827814,
        1.3021022898572805,
        0.7983769833599382
      ],
      "r": 1.15,
      "pred": 0.023668953120385236,
      "hess": 0.023668953120998922,
      "instant": 0.023668953120385205,
      "early": 0.023668954388276833,
      "atT": [
        0.023668681537812302,
        0.023667862986418705,
        0.02351196901296372,
        0.0939164236716126
      ],
      "radialAtT": [
        -0.00006387409071199025,
        -0.0002554938693553799,
        -0.025492859459804847,
        -0.14065923851344134
      ]
    },
    {
      "p": 4,
      "kind": "random4",
      "h": [
        0.8995207267827814,
        1.3021022898572805,
        0.7983769833599382
      ],
      "r": 1.35,
      "pred": 0.023668953120385236,
      "hess": 0.023668953120998922,
      "instant": 0.023668953120385118,
      "early": 0.02366895288976621,
      "atT": [
        0.02366931838405429,
        0.02367041486691853,
        0.02381509109117009,
        0.0054358428938345894
      ],
      "radialAtT": [
        -0.000046762271681164325,
        -0.00018705995449764883,
        -0.018850374775645273,
        -0.45351489846225534
      ]
    }
  ]
}
~~~

RESUME HERE: manager may independently audit this ratio; do not treat it as independent confirmation of the broader hypothesis. For actual assembled geometries, check whether distinct material preparations matched in all independently measurable local force slopes and geometry still differ in spectral response; do not infer hierarchy from geometric distances alone. No priority claim.
