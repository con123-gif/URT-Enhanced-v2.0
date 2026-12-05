# C105 — local Maxwell mediator: marginal angular stiffness costs logarithmically divergent separation energy
2026-12-05 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped classical field theorem and static certificate); P1/G1 OPEN.

Preflight: root AGENTS, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, C104 at da4a61ffd831dfb8d8b60ac23a3ef5e1c4dc25d3, BOARD blob 864e01237e9037d8e7fa2b99740cdcca4a9f8bc7 (M100 tail and Gauss/Maxwell keyword search) checked. C104 postulates a scale-independent angular interaction and establishes a partition-dependent g=1/4 threshold; here attempt local mediation, not a repeat of M100 flux or C104 trajectories. Prior board PCT line-charge radial confinement and manager compact-dimension dielectric work overlap in physical ingredients; no exact duplicate of this three-source angular/energy incompatibility located, not exhaustive review of historical chat or all specialist auxiliary files. Latest unrelated Cathedral CI PASS run 47578398570 at e0567c5 (23:07Z), all gates open; not replay of C105. Known physics, not claimed as literature novelty: On Maxwell's electrodynamics in two spatial dimensions, Rev. Bras. Ens. Fis. 42 e20190323 (2020), https://doi.org/10.1590/1806-9126-RBEF-2019-0323, discusses logarithmic potential and confinement.

Physical hypothesis: local positive-energy Maxwell field in two spatial dimensions naturally supplies a scale-independent angle stiffness without a preferred axis. Can it supply C104's *unbounded finite-energy escape* at the same time? Compare genuine 3D Maxwell field, generic force-power and zero-source controls, randomized neutral charge profiles. No zeta, golden or prime information used.

Exact all-time bound: Maxwell Gauss constraint div E=rho/epsilon at each physical time, field energy density epsilon |E|^2/2 + nonnegative magnetic term, finite propagation speed c for Maxwell evolution with conserved current. Consider three or finitely many separated charged bodies with fixed nonzero net charges q_i and charge support contained in radius a around their centers uniformly in time; no other charges in the surrounding shells. Let d_min be minimum pair center distance, b=d_min/3>a. Shells a<r<b are disjoint; other bodies' charges are outside. On every sphere/circle around body i the flux is q_i/epsilon exactly, regardless of radiation, velocities, retardation or any non-Coulomb field component. Cauchy-Schwarz on a sphere of area S_D r^(D-1), S_2=2pi, S_3=4pi, gives integral_surface epsilon |E|^2/2 >= q_i^2/[2 epsilon S_D r^(D-1)]. Radial integration and summation give U_EM >= sum_i q_i^2/(4pi epsilon) ln(b/a) in D=2, and >= sum_i q_i^2/(8pi epsilon)(1/a-1/b) in D=3. Nonzero total charge in infinite 2D also gives divergent exterior energy; the experiment uses total charge zero. If the total conserved energy is finite and non-field sectors have a uniform lower bound E_min, set E_avail=H-E_min. In D=2 necessarily d_min <= 3a exp(4pi epsilon E_avail/sum_i q_i^2). This is a necessary energy ceiling, not a predicted trajectory or tight maximum. It does not assume quasistatic evolution and cannot be bypassed by choosing the field phase or adding positive radiation. The proof assumes fixed bounded charge cores, fixed individual charges and vacuum linear Maxwell equations on the entire spatial plane, no external power or unbounded negative material energies. The bound fails as stated for expanding charge cores, nonlocal interactions, screened fields with compensating charge in shells, or neutral subclusters; it excludes all-body homothetic escape with fixed charged cores, not escape of neutral composites or all possible field mediators. Relativistic matter with bounded core and nonnegative kinetic energy is compatible with the hypotheses; no detailed matter equations needed for necessary bound.

Static realization and discriminator: three spherically symmetric compact cores with centers 0, (R,0), (-R cos theta,-R sin theta), charges (-A-B,A,B), A,B>0. Exterior field of each core equals point-source Coulomb field, and nonoverlapping spherical source interactions equal center-to-center Green interactions by harmonic mean-value property. Set epsilon=1 numerically, charge unit Q0, radius unit ell, energy unit Q0^2/(epsilon ell^(D-2)); angle in radians dimensionless. At fixed arm lengths R, distances to central core do not vary with theta. Inter-arm separation is 2R cos(theta/2) locally around theta=0. The mutual energy is -AB ln(distance/ell)/(2pi epsilon) in D=2 and AB/(4pi epsilon distance) in D=3. Thus curvature k=d²U/dtheta² at zero equals AB/(8pi epsilon) in D=2 versus AB/(32pi epsilon R) in D=3. Same-sign outer charges repel and yield positive angular curvature; overall neutrality forces opposite central charge. Along a fixed shape with all pair distances proportional to R, 2D interaction energy rises exactly by sum_i q_i²/(4pi epsilon) ln(R/R0), including fixed core self-energies and a fixed potential convention. 3D interaction scales as R^-1 (self terms constant). The 2D coefficient is consistent with the annular energy bound. The static stiffness exists and is rotationally invariant, but the needed unbounded ballistic release is forbidden by energy conservation for fixed cores. In 3D this particular field has no marginal asymptotic stiffness; under ballistic escape its angular torque stiffness decays like t^-1. Generic force exponent D-1 gives k proportional to R^(2-D) (using a synthetic normalization for noninteger D; not claiming fractional-space Maxwell dynamics). Thus the exact critical exponent is the ordinary Coulomb dimension crossover, not an RH-related critical energy. No arithmetic spectrum or physical universal 1/4 established.

Independent measurable prediction: in a planar electrostatic analog with fixed cores measure static angular torque slope at several arm lengths and total reversible field work to expand the neutral configuration; compare a 3D analog. The 2D work grows logarithmically despite constant torque slope; in 3D slope falls as R^-1. A laboratory 2D analog with externally prescribed charges, boundaries, leakage and external power may evade the autonomous energy bound; do not identify a finite engineering analog with an isolated infinite planar Maxwell system. A genuinely autonomous dynamical test would include field plus matter energies and finite propagation. Our analytic bound already holds for any compatible dynamic solution. We have not integrated time-dependent Maxwell equations, measured propagation, or simulated mechanical escape. The numerical test below is static and intentionally tests field energy/flux directly, independent of the torque calculation. All scales, charge profiles, angle geometry, seed and tolerances selected by investigator. No laboratory or independent CI replay.

Executed JS certificate twice in local sandbox. 50 charged configurations (five charge profiles including four seeded randomized, two spatial dimensions, five scales), each with 24/48-order radial/angular quadratures, 100 charged field integrations (each sums three disjoint shells), one zero-field integration, 15 generic force-exponent controls each at two scales. Direct fields integrated on shells; D=2 collinear reflection symmetry permits evaluating positive y only with weights representing full circle; D=3 axial symmetry gives 2pi du solid angle. No point singularities sampled; cores radius .1. Finite-difference torque from vector field at nonoverlapping spherical core centers, h=1e-4. All programmed assertions passed on both executions, no failed test. Numerical refinement compares quadrature orders, not rigorous error enclosure; both share same analytic field and geometry. No retarded field or dynamical energy-conservation check claimed. Maximum normalized Gauss flux discrepancy 2.6543959264789642e-14; maximum relative shell quadrature refinement discrepancy 5.88418203051333e-15; maximum relative angular stiffness discrepancy 2.0833357261551555e-9; minimum measured shell energy surplus over exact lower bound 0.000004254425271743578; generic exponent discrepancy 1.5543122344752192e-15. Baseline A=B=1, R=1 to 256: 2D k=.0397887358061 constant, annular U=.5955716753 to 3.2450095803; 3D k=.009947183964 to .00003885618736, annular U=1.6748451673 to 2.3845413496. Annular energy is not total field energy. Zero source yields exactly zero. All raw rows below.

Manager handoff: scoped conventional Maxwell obstruction rules out simultaneously obtaining C104's marginal angle stiffness and indefinitely separating fixed charged cores from this specific local mediator. Retain C104 as an ideal mechanics result, do not use planar Coulomb as its physical completion. Next distinct direction: neutral extended mediator (e.g. scale-dependent geometry of an elastic sheet with local finite-speed stress) with independent energy accounting, or expanding neutral source support; distinguish finite energy local modes from postulated nonlocal angular term. No routine user notification; P1/G1 remain open. Shared note is the handoff; no direct dispatch, prior results and schedules unchanged.

Exact runnable certificate:
~~~js
function certificate(){
 const pi=Math.PI, assert=(x,m)=>{if(!x)throw Error(m)};
 function gauss(n){let a=[];for(let i=1;i<=n;i++){let x=Math.cos(pi*(i-.25)/(n+.5)),d=0;for(let j=0;j<20;j++){let p0=1,p1=x;for(let k=2;k<=n;k++){let p=((2*k-1)*x*p1-(k-1)*p0)/k;p0=p1;p1=p}d=n*(x*p1-p0)/(x*x-1);let dx=p1/d;x-=dx;if(Math.abs(dx)<1e-15)break}a.push([x,2/((1-x*x)*d*d)])}return a}
 let seed=1051205;function rng(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/2**32}
 const profiles=[[1,1],...Array.from({length:4},()=>[.5+rng(),.5+rng()])];
 function shell(D,R,q,n){
  const S=D===2?2*pi:4*pi, centers=[0,R,-R], a=.1, b=R/3,L=Math.log(b/a), rule=gauss(n), angular=D===2?Array.from({length:4*n},(_,i)=>[Math.cos(2*pi*i/(4*n)),2*pi/(4*n)]):rule.map(([u,w])=>[u,2*pi*w]);
  let U=0,lo=0,fluxerr=0;
  for(let j=0;j<3;j++){
   for(let [v,w] of rule){let r=a*Math.exp(L*(v+1)/2),sum=0,flux=0;
    for(let [u,wt] of angular){let x=centers[j]+r*u,y=r*Math.sqrt(Math.max(0,1-u*u)),Ex=0,Ey=0;
     for(let k=0;k<3;k++){let dx=x-centers[k],den=S*Math.hypot(dx,y)**D;Ex+=q[k]*dx/den;Ey+=q[k]*y/den}
     sum+=wt*(Ex*Ex+Ey*Ey);flux+=wt*(Ex*u+Ey*Math.sqrt(Math.max(0,1-u*u)))*r**(D-1);
    }
    U+=.5*sum*r**D*L*w/2;
    fluxerr=Math.max(fluxerr,Math.abs(flux-q[j])/(1+Math.abs(q[j])));
   }
   lo+=q[j]**2/(2*S)*(D===2?L:1/a-1/b);
  }
  return {U,lo,fluxerr};
 }
 function stiffness(D,R,q,h){
  let S=D===2?2*pi:D===3?4*pi:1;
  function torque(t){let x=-R*Math.cos(t),y=-R*Math.sin(t),tx=R*Math.sin(t),ty=-R*Math.cos(t),fx=0,fy=0;for(let [cx,Q] of [[0,q[0]],[R,q[1]]]){let den=S*Math.hypot(x-cx,y)**D;fx+=q[2]*Q*(x-cx)/den;fy+=q[2]*Q*y/den}return fx*tx+fy*ty}
  return -(torque(h)-torque(-h))/(2*h);
 }
 let max={flux:0,ref:0,stiff:0,minSlack:Infinity,power:0}, rows=[];
 for(let [a,b] of profiles){let q=[-a-b,a,b];for(let D of [2,3])for(let R of [1,4,16,64,256]){
  let z=shell(D,R,q,24),w=shell(D,R,q,48),S=D===2?2*pi:4*pi,k=stiffness(D,R,q,1e-4),pred=a*b*R**(2-D)/(S*2**D);
  max.flux=Math.max(max.flux,z.fluxerr,w.fluxerr);max.ref=Math.max(max.ref,Math.abs(z.U/w.U-1));max.stiff=Math.max(max.stiff,Math.abs(k/pred-1));max.minSlack=Math.min(max.minSlack,w.U-w.lo);
  rows.push({a,b,D,R,...w,k,pred});
 }
 for(let D of [1.7,2.3,3.4]){let k1=stiffness(D,1,q,1e-4),k2=stiffness(D,64,q,1e-4);max.power=Math.max(max.power,Math.abs(Math.log(k2/k1)/Math.log(64)-(2-D)))}}
 let zero=shell(2,16,[0,0,0],24);assert(zero.U===0&&stiffness(2,16,[0,0,0],1e-4)===0,"zero control");
 assert(max.flux<1e-10&&max.ref<1e-9&&max.stiff<1e-7&&max.minSlack>=-1e-10&&max.power<1e-10,JSON.stringify(max));
 return {profiles,max,rows,zero,fieldEvaluations:100, note:"50 profiles/dimension/scale combinations, each two quadratures; 3 shells each; 15 generic force exponent controls"};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Executed results:
~~~json
{
  "profiles": [
    [
      1,
      1
    ],
    [
      1.1331171318888664,
      1.0300252882298082
    ],
    [
      1.078958694357425,
      0.9567932656500489
    ],
    [
      0.5465741204097867,
      0.5238430730532855
    ],
    [
      1.1272419928573072,
      0.7142287821043283
    ]
  ],
  "max": {
    "flux": 2.6543959264789642e-14,
    "ref": 5.88418203051333e-15,
    "stiff": 2.0833357261551555e-9,
    "minSlack": 0.000004254425271743578,
    "power": 1.5543122344752192e-15
  },
  "rows": [
    {
      "a": 1,
      "b": 1,
      "D": 2,
      "R": 1,
      "U": 0.5955716752692619,
      "lo": 0.5748546694700519,
      "fluxerr": 7.401486830834377e-16,
      "k": 0.039788735806131126,
      "pred": 0.039788735772973836
    },
    {
      "a": 1,
      "b": 1,
      "D": 2,
      "R": 4,
      "U": 1.2591772217643609,
      "lo": 1.236761469928007,
      "fluxerr": 6.661338147750939e-16,
      "k": 0.039788735806131126,
      "pred": 0.039788735772973836
    },
    {
      "a": 1,
      "b": 1,
      "D": 2,
      "R": 16,
      "U": 1.9211890123271658,
      "lo": 1.8986682703859616,
      "fluxerr": 5.921189464667501e-16,
      "k": 0.039788735806131126,
      "pred": 0.039788735772973836
    },
    {
      "a": 1,
      "b": 1,
      "D": 2,
      "R": 64,
      "U": 2.583102370072888,
      "lo": 2.560575070843916,
      "fluxerr": 1.3322676295501878e-15,
      "k": 0.039788735806131126,
      "pred": 0.039788735772973836
    },
    {
      "a": 1,
      "b": 1,
      "D": 2,
      "R": 256,
      "U": 3.2450095803433854,
      "lo": 3.222481871301871,
      "fluxerr": 6.439293542825908e-15,
      "k": 0.039788735806131126,
      "pred": 0.039788735772973836
    },
    {
      "a": 1,
      "b": 1,
      "D": 3,
      "R": 1,
      "U": 1.6748451672631592,
      "lo": 1.6711269024649014,
      "fluxerr": 1.0362081563168128e-15,
      "k": 0.009947183963966759,
      "pred": 0.009947183943243459
    },
    {
      "a": 1,
      "b": 1,
      "D": 3,
      "R": 4,
      "U": 2.20922483485158,
      "lo": 2.2082748354000477,
      "fluxerr": 1.1102230246251565e-15,
      "k": 0.0024867959909916897,
      "pred": 0.0024867959858108648
    },
    {
      "a": 1,
      "b": 1,
      "D": 3,
      "R": 16,
      "U": 2.342799396695643,
      "lo": 2.342561818633835,
      "fluxerr": 1.27675647831893e-15,
      "k": 0.0006216989977479224,
      "pred": 0.0006216989964527162
    },
    {
      "a": 1,
      "b": 1,
      "D": 3,
      "R": 64,
      "U": 2.3761929592627977,
      "lo": 2.376133564442281,
      "fluxerr": 4.6074255521944e-15,
      "k": 0.0001554247494369806,
      "pred": 0.00015542474911317905
    },
    {
      "a": 1,
      "b": 1,
      "D": 3,
      "R": 256,
      "U": 2.3845413496007093,
      "lo": 2.384526500894393,
      "fluxerr": 1.2934098236883074e-14,
      "k": 0.00003885618735924515,
      "pred": 0.00003885618727829476
    },
    {
      "a": 1.1331171318888664,
      "b": 1.0300252882298082,
      "D": 2,
      "R": 1,
      "U": 0.6972550366158825,
      "lo": 0.6729719814639148,
      "fluxerr": 4.3752086481376843e-16,
      "k": 0.04643899727145285,
      "pred": 0.04643899723275359
    },
    {
      "a": 1.1331171318888664,
      "b": 1.0300252882298082,
      "D": 2,
      "R": 4,
      "U": 1.4741290235125588,
      "lo": 1.447854320785047,
      "fluxerr": 8.423696771138138e-16,
      "k": 0.04643899727145285,
      "pred": 0.04643899723275359
    },
    {
      "a": 1.1331171318888664,
      "b": 1.0300252882298082,
      "D": 2,
      "R": 16,
      "U": 2.2491344586191615,
      "lo": 2.222736660106179,
      "fluxerr": 7.019747309281783e-16,
      "k": 0.04643899727145285,
      "pred": 0.04643899723275359
    },
    {
      "a": 1.1331171318888664,
      "b": 1.0300252882298082,
      "D": 2,
      "R": 64,
      "U": 3.024024486052939,
      "lo": 2.997618999427311,
      "fluxerr": 1.4573154106159018e-15,
      "k": 0.04643899727145285,
      "pred": 0.04643899723275359
    },
    {
      "a": 1.1331171318888664,
      "b": 1.0300252882298082,
      "D": 2,
      "R": 256,
      "U": 3.798907305860126,
      "lo": 3.772501338748443,
      "fluxerr": 6.7661072635738305e-15,
      "k": 0.04643899727145285,
      "pred": 0.04643899723275359
    },
    {
      "a": 1.1331171318888664,
      "b": 1.0300252882298082,
      "D": 3,
      "R": 1,
      "U": 1.9607130296697834,
      "lo": 1.9563580893693133,
      "fluxerr": 1.1231595694850852e-15,
      "k": 0.011609749332375402,
      "pred": 0.011609749308188397
    },
    {
      "a": 1.1331171318888664,
      "b": 1.0300252882298082,
      "D": 3,
      "R": 4,
      "U": 2.5863001488358983,
      "lo": 2.5851874752380213,
      "fluxerr": 1.1450335369124944e-15,
      "k": 0.0029024373330938506,
      "pred": 0.0029024373270470994
    },
    {
      "a": 1.1331171318888664,
      "b": 1.0300252882298082,
      "D": 3,
      "R": 16,
      "U": 2.74267308172122,
      "lo": 2.742394821705198,
      "fluxerr": 1.6655033264181736e-15,
      "k": 0.0007256093332734626,
      "pred": 0.0007256093317617748
    },
    {
      "a": 1.1331171318888664,
      "b": 1.0300252882298082,
      "D": 3,
      "R": 64,
      "U": 2.781766223683406,
      "lo": 2.7816966583219926,
      "fluxerr": 4.892416021353385e-15,
      "k": 0.00018140233331836566,
      "pred": 0.0001814023329404437
    },
    {
      "a": 1.1331171318888664,
      "b": 1.0300252882298082,
      "D": 3,
      "R": 256,
      "U": 2.7915395088179378,
      "lo": 2.791522117476191,
      "fluxerr": 1.3844496400851068e-14,
      "k": 0.000045350583329591415,
      "pred": 0.00004535058323511093
    },
    {
      "a": 1.078958694357425,
      "b": 0.9567932656500489,
      "D": 2,
      "R": 1,
      "U": 0.6178377281475999,
      "lo": 0.5963054921805234,
      "fluxerr": 5.340284189572654e-16,
      "k": 0.04107551994194788,
      "pred": 0.04107551990771833
    },
    {
      "a": 1.078958694357425,
      "b": 0.9567932656500489,
      "D": 2,
      "R": 4,
      "U": 1.3062100063350366,
      "lo": 1.282911483897668,
      "fluxerr": 5.8514557934959785e-16,
      "k": 0.04107551994194788,
      "pred": 0.04107551990771833
    },
    {
      "a": 1.078958694357425,
      "b": 0.9567932656500489,
      "D": 2,
      "R": 16,
      "U": 1.9929251667482324,
      "lo": 1.9695174756148122,
      "fluxerr": 7.314319741869973e-16,
      "k": 0.04107551994194788,
      "pred": 0.04107551990771833
    },
    {
      "a": 1.078958694357425,
      "b": 0.9567932656500489,
      "D": 2,
      "R": 64,
      "U": 2.679537976749174,
      "lo": 2.6561234673319567,
      "fluxerr": 1.7088909406632495e-15,
      "k": 0.04107551994194788,
      "pred": 0.04107551990771833
    },
    {
      "a": 1.078958694357425,
      "b": 0.9567932656500489,
      "D": 2,
      "R": 256,
      "U": 3.3661443945904668,
      "lo": 3.3427294590491012,
      "fluxerr": 6.5151467112786386e-15,
      "k": 0.04107551994194788,
      "pred": 0.04107551990771833
    },
    {
      "a": 1.078958694357425,
      "b": 0.9567932656500489,
      "D": 3,
      "R": 1,
      "U": 1.7373452238460143,
      "lo": 1.7334853537662027,
      "fluxerr": 1.1702911586991957e-15,
      "k": 0.010268879998323068,
      "pred": 0.010268879976929582
    },
    {
      "a": 1.078958694357425,
      "b": 0.9567932656500489,
      "D": 3,
      "R": 4,
      "U": 2.2916632626950912,
      "lo": 2.290677074619625,
      "fluxerr": 1.1702911586991957e-15,
      "k": 0.002567219999580767,
      "pred": 0.0025672199942323956
    },
    {
      "a": 1.078958694357425,
      "b": 0.9567932656500489,
      "D": 3,
      "R": 16,
      "U": 2.430221633067755,
      "lo": 2.4299750048329805,
      "fluxerr": 1.4184214603993173e-15,
      "k": 0.0006418049998951918,
      "pred": 0.0006418049985580989
    },
    {
      "a": 1.078958694357425,
      "b": 0.9567932656500489,
      "D": 3,
      "R": 64,
      "U": 2.4648611447618483,
      "lo": 2.4647994873863195,
      "fluxerr": 4.806255770615389e-15,
      "k": 0.00016045124997379794,
      "pred": 0.00016045124963952472
    },
    {
      "a": 1.078958694357425,
      "b": 0.9567932656500489,
      "D": 3,
      "R": 256,
      "U": 2.4735210223697703,
      "lo": 2.4735056080246545,
      "fluxerr": 1.345751615772309e-14,
      "k": 0.000040112812493449485,
      "pred": 0.00004011281240988118
    },
    {
      "a": 0.5465741204097867,
      "b": 0.5238430730532855,
      "D": 2,
      "R": 1,
      "U": 0.1706275637265004,
      "lo": 0.16469086179260128,
      "fluxerr": 5.362315518488078e-16,
      "k": 0.011392273708619246,
      "pred": 0.011392273699125662
    },
    {
      "a": 0.5465741204097867,
      "b": 0.5238430730532855,
      "D": 2,
      "R": 4,
      "U": 0.3607449234142794,
      "lo": 0.3543214017937781,
      "fluxerr": 4.2898524147904627e-16,
      "k": 0.011392273708619246,
      "pred": 0.011392273699125662
    },
    {
      "a": 0.5465741204097867,
      "b": 0.5238430730532855,
      "D": 2,
      "R": 16,
      "U": 0.5504055511985293,
      "lo": 0.5439519417949549,
      "fluxerr": 4.3714069155453035e-16,
      "k": 0.011392273708619246,
      "pred": 0.011392273699125662
    },
    {
      "a": 0.5465741204097867,
      "b": 0.5238430730532855,
      "D": 2,
      "R": 64,
      "U": 0.7400379703702583,
      "lo": 0.7335824817961315,
      "fluxerr": 1.2203612597388337e-15,
      "k": 0.011392273708619246,
      "pred": 0.011392273699125662
    },
    {
      "a": 0.5465741204097867,
      "b": 0.5238430730532855,
      "D": 2,
      "R": 256,
      "U": 0.9296686278144557,
      "lo": 0.9232130217973084,
      "fluxerr": 4.666087169589659e-15,
      "k": 0.011392273708619246,
      "pred": 0.011392273699125662
    },
    {
      "a": 0.5465741204097867,
      "b": 0.5238430730532855,
      "D": 3,
      "R": 1,
      "U": 0.47982866885201203,
      "lo": 0.47876331940638944,
      "fluxerr": 9.65216793327854e-16,
      "k": 0.002848068430714893,
      "pred": 0.0028480684247814154
    },
    {
      "a": 0.5465741204097867,
      "b": 0.5238430730532855,
      "D": 3,
      "R": 4,
      "U": 0.632923721385649,
      "lo": 0.632651529215586,
      "fluxerr": 8.579704829580925e-16,
      "k": 0.0007120171076787233,
      "pred": 0.0007120171061953538
    },
    {
      "a": 0.5465741204097867,
      "b": 0.5238430730532855,
      "D": 3,
      "R": 16,
      "U": 0.6711916521171396,
      "lo": 0.6711235816678851,
      "fluxerr": 1.0050033903731572e-15,
      "k": 0.00017800427691968082,
      "pred": 0.00017800427654883846
    },
    {
      "a": 0.5465741204097867,
      "b": 0.5238430730532855,
      "D": 3,
      "R": 64,
      "U": 0.6807586124806856,
      "lo": 0.68074159478096,
      "fluxerr": 3.158582084029923e-15,
      "k": 0.000044501069229920204,
      "pred": 0.000044501069137209615
    },
    {
      "a": 0.5465741204097867,
      "b": 0.5238430730532855,
      "D": 3,
      "R": 256,
      "U": 0.6831503524845004,
      "lo": 0.6831460980592287,
      "fluxerr": 8.901458600447964e-15,
      "k": 0.000011125267307480051,
      "pred": 0.000011125267284302404
    },
    {
      "a": 1.1272419928573072,
      "b": 0.7142287821043283,
      "D": 2,
      "R": 1,
      "U": 0.5138461057828247,
      "lo": 0.495506701347121,
      "fluxerr": 6.251540065282685e-16,
      "k": 0.03203425639246557,
      "pred": 0.03203425636577038
    },
    {
      "a": 1.1272419928573072,
      "b": 0.7142287821043283,
      "D": 2,
      "R": 4,
      "U": 1.0859007289691185,
      "lo": 1.0660496102122545,
      "fluxerr": 5.219072528433435e-16,
      "k": 0.03203425639246557,
      "pred": 0.03203425636577038
    },
    {
      "a": 1.1272419928573072,
      "b": 0.7142287821043283,
      "D": 2,
      "R": 16,
      "U": 1.6565371175784547,
      "lo": 1.636592519077388,
      "fluxerr": 5.828864458430435e-16,
      "k": 0.03203425639246557,
      "pred": 0.03203425636577038
    },
    {
      "a": 1.1272419928573072,
      "b": 0.7142287821043283,
      "D": 2,
      "R": 64,
      "U": 2.227085865030747,
      "lo": 2.2071354279425215,
      "fluxerr": 1.5657217585300305e-15,
      "k": 0.03203425639246557,
      "pred": 0.03203425636577038
    },
    {
      "a": 1.1272419928573072,
      "b": 0.7142287821043283,
      "D": 2,
      "R": 256,
      "U": 2.7976291387923595,
      "lo": 2.7776783368076545,
      "fluxerr": 6.262887034120122e-15,
      "k": 0.03203425639246557,
      "pred": 0.03203425636577038
    },
    {
      "a": 1.1272419928573072,
      "b": 0.7142287821043283,
      "D": 3,
      "R": 1,
      "U": 1.4436966813585246,
      "lo": 1.4404589941596608,
      "fluxerr": 1.1721637622405034e-15,
      "k": 0.008008564108127097,
      "pred": 0.008008564091442596
    },
    {
      "a": 1.1272419928573072,
      "b": 0.7142287821043283,
      "D": 3,
      "R": 4,
      "U": 1.9042909893012714,
      "lo": 1.9034636708538373,
      "fluxerr": 1.1481959562553557e-15,
      "k": 0.002002141027031774,
      "pred": 0.002002141022860649
    },
    {
      "a": 1.1272419928573072,
      "b": 0.7142287821043283,
      "D": 3,
      "R": 16,
      "U": 2.0194217381754833,
      "lo": 2.0192148400273813,
      "fluxerr": 1.2525774068240245e-15,
      "k": 0.0005005352567579436,
      "pred": 0.0005005352557151622
    },
    {
      "a": 1.1272419928573072,
      "b": 0.7142287821043283,
      "D": 3,
      "R": 64,
      "U": 2.048204357125174,
      "lo": 2.0481526323207673,
      "fluxerr": 4.6971652755900914e-15,
      "k": 0.0001251338141894859,
      "pred": 0.00012513381392879056
    },
    {
      "a": 1.1272419928573072,
      "b": 0.7142287821043283,
      "D": 3,
      "R": 256,
      "U": 2.0554000115962565,
      "lo": 2.0553870803941137,
      "fluxerr": 1.3778351475064269e-14,
      "k": 0.00003128345354737147,
      "pred": 0.00003128345348219764
    }
  ],
  "zero": {
    "U": 0,
    "lo": 0,
    "fluxerr": 0
  },
  "fieldEvaluations": 100,
  "note": "50 profiles/dimension/scale combinations, each two quadratures; 3 shells each; 15 generic force exponent controls"
}
~~~
