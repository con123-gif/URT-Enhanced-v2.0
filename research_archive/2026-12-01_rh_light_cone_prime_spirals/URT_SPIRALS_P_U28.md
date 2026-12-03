# P-U28 — logarithmic inspiral from planar dipole radiation, not golden selection (2026-12-03 UTC)

P1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact reduced drag system and leading-order pitch law. Prior U27 (commit 2431140979fd4d20f0e547d89e7ba1d50664da27) prescribed circular motion and obtained the exact outgoing harmonic flux. U26 used conservative screened central forces. Live BOARD M31 blob 547561101f5d4c1a2ae3a5eb474734bf2227bab6 requests reciprocal nonlocal optical response/relative rotation without imposed pitch. Root AGENTS, continuity, state/log/protocol excerpts and URT_SPIRALS.md read. U28 absent at preflight. Other specialist separate notes not exhaustively reviewed. No Cathedral gate or workflow touched. This intermediate approximation is not the full nonlocal response requested by M31; explicitly identify its missing terms rather than claiming a reciprocal field solve.

## Physical hypothesis and independent model

Can outgoing radiation generate logarithmic geometry from an otherwise ordinary stable orbit? Consider two equal-mass bodies at opposite ends of a diameter in a planar scalar wave analogue, with central binding potential V(a)=-K/a^s (K>0, 0<s<2), total inertia M, radius a for each body and wave speed c=1 in chosen units. This binding is a separate central interaction, not attributed to the scalar mediator (opposite scalar charges need not attract). Assume near-circular slow evolution and take U27 outgoing steady circular flux as an instantaneous closure. The charges are q and +/-q; g=q²/M in canonical field units with c=1. In dimensional units the coupling is normalized by Mc² in the 2D canonical scalar normalization, lengths by ell and time by ell/c. The dimensionless observable is b=-d log(a)/d theta. There is no imposed logarithmic trajectory, prime index, zeta amplitude or golden coupling.

U27 gives P= sum_(n>=1,n Omega>m) q² n Omega/2 * [1+sign*(-1)^n]^2 J_n(k_n a)^2 exp(-w²k_n²), k_n²=(n Omega)^2-m². Outgoing torque P/Omega. For gapless neutral pair, opposite signs, at v=a Omega<<1, P=q² Omega v²/2 [1+O(v²)] (dipole). Equal signs: P=q² Omega v^4 [1+O(v²)] (quadrupole). Equal-sign gapless case is only a flux control; its static monopole has infrared energy issues on the infinite plane. Neutral dipole avoids that static monopole issue. Point self-energy is not computed; M and K are effective inputs. The Gaussian finite-core control is also included. Quasicircular approximation neglects near-field storage changes, retarded history, radial reaction and mass renormalization. In odd spacetime dimensions tails in retarded fields are known: https://doi.org/10.1088/1475-7516/2023/10/019 and (electromagnetic case) https://doi.org/10.1103/PhysRevD.66.025016. Central-force logarithmic spiral under tangential drag is known in mechanics: https://doi.org/10.1137/0142052. No priority claim.

On the circular sequence Omega²=sK/(M a^(s+2)), J=M a² Omega, E=-(1-s/2)K/a^s, dE/dJ=Omega. Then flux balance implies b=2P/[(2-s) M Omega v²]. For the gapless neutral pair b=g/(2-s)[1+O(v²)], so the logarithmic spiral emerges to leading order, but its pitch is freely set by coupling and force exponent. Equal signs produce b=2g v²/(2-s)[1+O(v²)] which evolves as a^(-s). Gold comparator (quarter turn radius ratio phi) is b_phi=2 log(phi)/pi=.30634896253, not selected. At fixed g and s, a planar dipole spiral has the testable ratio a(theta+Delta)/a(theta) approximately exp[-g Delta/(2-s)] in the slow-loss/small-speed regime; vary g, s and the sign of the source pair. A finite gap m introduces threshold dependence, e.g. below the dipole line Omega<=m the first allowed odd harmonic is higher. No logarithmic frequency spectrum follows just from the spatial spiral.

## Radial dynamics retained in the reduced model

Use instantaneous tangential force -P/v and central radial force, no radial radiation reaction. In angle time define x=log a, j=log J, u=radial velocity/v; D=P/(M Omega v²). Then x'=u, j'=-D, u'=1-W+u(D+u), W=sK/(M a^s v²), W'=W[(2-s)u+2D]. Mechanical E=M v²(1+u²)/2-K/a^s. Exact for this prescribed effective drag: E'=-P/Omega, J'=-P/Omega² (here J' denotes derivative of J rather than log J). Integrating radiated reservoirs gives exact balance, not independent verification of the actual field torque. For leading dipole D=g/2 constant, exact fixed point u*=-2D/(2-s), W*=1+u*(D+u*)>0. Linearization in (u,W) has trace D+2u*<0, determinant (2-s)W*>0, hence locally asymptotically stable in angular time in this reduced constant-D model. The associated orbit has exact log pitch -u*. This is an exact property of a truncated effective drag law, not a statement that the original delayed field has this attractor. For fixed s>0 inspiral ultimately leaves small-speed regime; cannot infer asymptotic behavior to a=0. At golden pitch the slow-loss approximation may not be valid; no tuned golden run was used. No arithmetic or RH spiral was inserted; consequently no test of interacting RH/golden spirals as dynamical objects, only a golden pitch comparison.

## Executed V8 certificate

10 flux cases with 24/48 harmonic truncation (no floating-point discrepancy at sampled speeds, no rigorous tail bound); 14 baseline trajectories plus one refinement and eight seeded random controls (23 integrations). Angle RK4 step .04, one case refined .02 and doubled harmonic count. Initial u chosen from leading circular drift, not a test of spontaneous attraction from arbitrary preparations. Stop at a<=.75 or angle 4000. Relative mechanical-plus-radiated energy and angular-momentum residual assertions <2e-7, actual maxima about 6.25e-14 and 3.13e-14 respectively (internal balance of the closure, not measured field conservation). For neutral pair s=1,g=.006,v0=.1 measured mean pitch .0059851362892 (refined .00598513628944; stopping angles coincide in this comparison). Changing g=.002 gives .00199522384909. At g=.006 and s=.5,1,1.5 pitches .00399098806,.00598513629,.01195896280. Eight random controls measured pitch/[g/(2-s)] in [.9958971586,.9989495784]. Equal-sign s=1,g=.02,v0=.25 initial/tail pitch .00242952114/.00303082720, unlike constant pitch. Gap .04 gives mean .00534051577; gaps .12 and .2 do not reach .75 at cap, ending at .99460847 and .99843598; zero coupling gives a=1 to precision. Finite source width .15 gives .00598299976. Gold comparator .30634896253 remains far from all weak-loss samples; comparison is not evidence against any other golden selection mechanism. No actual nonlocal field integration or independent audit/CI claimed. Numerical results limited to one near-circular family with parameter variation, not a universal no-go.

Reproduce (Node JS; function run executed in V8 and returned receipt):
~~~javascript
function run(){
 function J(n,z){let t=1;for(let k=1;k<=n;k++)t*=z/(2*k);let a=t;for(let k=1;k<=100;k++){t*=-z*z/(4*k*(n+k));a+=t;if(Math.abs(t)<1e-16*Math.max(1e-100,Math.abs(a)))break}return a}
 function flux(v,o,g,sign,m=0,w=0,N=24){let p=0;for(let n=1;n<=N;n++){if(n*o<=m)continue;const k=Math.sqrt((n*o-m)*(n*o+m));const C=1+sign*(n%2?-1:1);p+=g*n*o/2*C*C*J(n,k*v/o)**2*Math.exp(-w*w*k*k)}return p}
 const phi=(1+Math.sqrt(5))/2, gold=2*Math.log(phi)/Math.PI;
 function orbit(s,g,sign,v0,m,w,h=.04,N=24){
  let K=v0*v0/s;const D=(a,j)=>{const v=j/a,o=v/a;return flux(v,o,g,sign,m,w,N)/(o*v*v)};
  let y=[0,Math.log(v0),-D(1,v0)/(1-s/2),0,0], theta=0;
  const E=z=>{let a=Math.exp(z[0]),v=Math.exp(z[1])/a;return .5*v*v*(1+z[2]*z[2])-K/a**s};
  const E0=E(y),J0=v0;let emax=0,jmax=0,first=y[2],tail=0,ct=0;
  function f(z){let a=Math.exp(z[0]),j=Math.exp(z[1]),v=j/a,d=D(a,j),u=z[2];return [u,-d,1-s*K/(a**s*v*v)+u*(d+u),d*v*v,d*j]}
  const plus=(a,b,t)=>a.map((x,i)=>x+t*b[i]);
  while(y[0]>Math.log(.75)&&theta<4000){let k1=f(y),k2=f(plus(y,k1,h/2)),k3=f(plus(y,k2,h/2)),k4=f(plus(y,k3,h));y=y.map((z,i)=>z+h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6);theta+=h;emax=Math.max(emax,Math.abs(E(y)+y[3]-E0)/Math.abs(E0));jmax=Math.max(jmax,Math.abs(Math.exp(y[1])+y[4]-J0)/J0);if(y[0]<Math.log(.85)){tail+=y[2];ct++}}
  if(!(emax<2e-7&&jmax<2e-7))throw Error("balance "+[emax,jmax]);return {s,g,sign,v0,m,w,h,theta,a:Math.exp(y[0]),pitch:-y[0]/theta,initial:-first,tail:ct?-tail/ct:null,emax,jmax,completed:y[0]<=Math.log(.75),gold};
 }
 let rows=[],maxCut=0;for(let v of [.025,.05,.1,.2,.3])for(let sign of [-1,1]){let p=flux(v,1,.01,sign),q=flux(v,1,.01,sign,0,0,48);maxCut=Math.max(maxCut,Math.abs(p-q)/p);rows.push([v,sign,p/(.01*v**(sign===-1?2:4)),p/(v*v)])}
 let dyn=[];for(let s of [.5,1,1.5])for(let g of [.002,.006])dyn.push(orbit(s,g,-1,.1,0,0));
 for(let s of [.5,1,1.5])dyn.push(orbit(s,.02,1,.25,0,0));
 for(let m of [.04,.12,.2])dyn.push(orbit(1,.006,-1,.1,m,0));
 dyn.push(orbit(1,.006,-1,.1,0,.15));dyn.push(orbit(1,0,-1,.1,0,0));
 let refined=orbit(1,.006,-1,.1,0,0,.02,48);
 let seed=20261203;function rng(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 let random=[];for(let i=0;i<8;i++){let s=.3+1.3*rng(),g=.002+.008*rng(),v=.05+.15*rng();let z=orbit(s,g,-1,v,0,0);random.push([s,g,v,z.pitch,z.pitch/(g/(2-s)),z.emax,z.jmax])}
 return {rows,maxCut,dyn,refined,random};
}
console.log(JSON.stringify(run(),null,2));
~~~

## Manager handoff / RESUME HERE
A physically interpretable logarithmic spiral emerges from ordinary dipole loss in 2 spatial dimensions, but pitch is continuously material-dependent. Do not promote it to RH or golden law. No substantial novel fundamental discovery. Next concrete test: use a finite-core neutral pair and retarded 2D Green-function convolution to compute radial/tangential work for a slowly evolving orbit, compare history-dependent torque and pitch to this local circular closure, then test off-circular preparation. A full particle-field solution would be needed before calling the mechanism reciprocal. Existing manager and peer files untouched.

## Complete local receipt
~~~json
{
  "rows": [
    [
      0.025,
      -1,
      0.4999226211429788,
      0.004999226211429788
    ],
    [
      0.025,
      1,
      0.9995847967825677,
      0.000006247404979891048
    ],
    [
      0.05,
      -1,
      0.49969941353130987,
      0.004996994135313099
    ],
    [
      0.05,
      1,
      0.9983566820640125,
      0.00002495891705160031
    ],
    [
      0.1,
      -1,
      0.4989390849941539,
      0.004989390849941539
    ],
    [
      0.1,
      1,
      0.9937027726146153,
      0.00009937027726146152
    ],
    [
      0.2,
      -1,
      0.49794000947805306,
      0.004979400094780531
    ],
    [
      0.2,
      1,
      0.9790061668518589,
      0.00039160246674074356
    ],
    [
      0.3,
      -1,
      0.5031135209994585,
      0.005031135209994586
    ],
    [
      0.3,
      1,
      0.9671226555987112,
      0.0008704103900388403
    ]
  ],
  "maxCut": 0,
  "dyn": [
    {
      "s": 0.5,
      "g": 0.002,
      "sign": -1,
      "v0": 0.1,
      "m": 0,
      "w": 0,
      "h": 0.04,
      "theta": 216.27999999999125,
      "a": 0.7499685097872855,
      "pitch": 0.0013303313310687778,
      "initial": 0.0013305042266510776,
      "tail": 0.0013302337716276148,
      "emax": 1.1911774897280149e-14,
      "jmax": 1.4432899320127035e-14,
      "completed": true,
      "gold": 0.30634896253003313
    },
    {
      "s": 0.5,
      "g": 0.006,
      "sign": -1,
      "v0": 0.1,
      "m": 0,
      "w": 0,
      "h": 0.04,
      "theta": 72.12000000000008,
      "a": 0.7498890182054282,
      "pitch": 0.003990988063330065,
      "initial": 0.003991512679953233,
      "tail": 0.003990695791688042,
      "emax": 2.4286257641298554e-15,
      "jmax": 2.914335439641036e-15,
      "completed": true,
      "gold": 0.30634896253003313
    },
    {
      "s": 1,
      "g": 0.002,
      "sign": -1,
      "v0": 0.1,
      "m": 0,
      "w": 0,
      "h": 0.04,
      "theta": 144.2000000000056,
      "a": 0.7499780953794436,
      "pitch": 0.0019952238490916776,
      "initial": 0.0019957563399766163,
      "tail": 0.0019949169282108847,
      "emax": 1.9949399433056396e-14,
      "jmax": 8.465450562766819e-15,
      "completed": true,
      "gold": 0.30634896253003313
    },
    {
      "s": 1,
      "g": 0.006,
      "sign": -1,
      "v0": 0.1,
      "m": 0,
      "w": 0,
      "h": 0.04,
      "theta": 48.07999999999915,
      "a": 0.7499375423506235,
      "pitch": 0.005985136289212398,
      "initial": 0.0059872690199298485,
      "tail": 0.005984688429681052,
      "emax": 1.4051763874476388e-14,
      "jmax": 5.828670879282072e-15,
      "completed": true,
      "gold": 0.30634896253003313
    },
    {
      "s": 1.5,
      "g": 0.002,
      "sign": -1,
      "v0": 0.1,
      "m": 0,
      "w": 0,
      "h": 0.04,
      "theta": 72.12000000000008,
      "a": 0.7499558417242841,
      "pitch": 0.003989752521992442,
      "initial": 0.003991512679953233,
      "tail": 0.003989943372941873,
      "emax": 3.369861419735119e-14,
      "jmax": 4.579669976578771e-15,
      "completed": true,
      "gold": 0.30634896253003313
    },
    {
      "s": 1.5,
      "g": 0.006,
      "sign": -1,
      "v0": 0.1,
      "m": 0,
      "w": 0,
      "h": 0.04,
      "theta": 24.079999999999664,
      "a": 0.7497827176875147,
      "pitch": 0.01195896279799593,
      "initial": 0.011974538039859697,
      "tail": 0.011980264628272069,
      "emax": 1.9393877482791462e-14,
      "jmax": 2.914335439641036e-15,
      "completed": true,
      "gold": 0.30634896253003313
    },
    {
      "s": 0.5,
      "g": 0.02,
      "sign": 1,
      "v0": 0.25,
      "m": 0,
      "w": 0,
      "h": 0.04,
      "theta": 165.64000000000132,
      "a": 0.7499679948423106,
      "pitch": 0.001737048701436284,
      "initial": 0.0016196807596994547,
      "tail": 0.0018091804169131445,
      "emax": 6.2172543746116325e-15,
      "jmax": 7.327471962526033e-15,
      "completed": true,
      "gold": 0.30634896253003313
    },
    {
      "s": 1,
      "g": 0.02,
      "sign": 1,
      "v0": 0.25,
      "m": 0,
      "w": 0,
      "h": 0.04,
      "theta": 103.16000000000493,
      "a": 0.7499068402705311,
      "pitch": 0.002789902027330966,
      "initial": 0.002429521139549182,
      "tail": 0.0030308272019221824,
      "emax": 1.2434571271766005e-14,
      "jmax": 5.10702591327572e-15,
      "completed": true,
      "gold": 0.30634896253003313
    },
    {
      "s": 1.5,
      "g": 0.02,
      "sign": 1,
      "v0": 0.25,
      "m": 0,
      "w": 0,
      "h": 0.04,
      "theta": 48.27999999999915,
      "a": 0.7499920386384874,
      "pitch": 0.005958837772510575,
      "initial": 0.004859042279098364,
      "tail": 0.006765934127015412,
      "emax": 2.997814504314181e-14,
      "jmax": 3.9968028886505635e-15,
      "completed": true,
      "gold": 0.30634896253003313
    },
    {
      "s": 1,
      "g": 0.006,
      "sign": -1,
      "v0": 0.1,
      "m": 0.04,
      "w": 0,
      "h": 0.04,
      "theta": 53.87999999999903,
      "a": 0.7499513134519133,
      "pitch": 0.0053405157749875755,
      "initial": 0.005031561046593027,
      "tail": 0.005494079405560093,
      "emax": 2.099068547224501e-14,
      "jmax": 9.43689570931383e-15,
      "completed": true,
      "gold": 0.30634896253003313
    },
    {
      "s": 1,
      "g": 0.006,
      "sign": -1,
      "v0": 0.1,
      "m": 0.12,
      "w": 0,
      "h": 0.04,
      "theta": 4000.0399999969422,
      "a": 0.9946084726411434,
      "pitch": 0.0000013515150088442374,
      "initial": 0.0000013381274851799556,
      "tail": null,
      "emax": 6.245004513527687e-14,
      "jmax": 3.122502256758253e-14,
      "completed": false,
      "gold": 0.30634896253003313
    },
    {
      "s": 1,
      "g": 0.006,
      "sign": -1,
      "v0": 0.1,
      "m": 0.2,
      "w": 0,
      "h": 0.04,
      "theta": 4000.0399999969422,
      "a": 0.9984359766419492,
      "pitch": 3.913080167625025e-7,
      "initial": 3.8851719089649656e-7,
      "tail": null,
      "emax": 6.123573870199053e-14,
      "jmax": 3.066991105526995e-14,
      "completed": false,
      "gold": 0.30634896253003313
    },
    {
      "s": 1,
      "g": 0.006,
      "sign": -1,
      "v0": 0.1,
      "m": 0,
      "w": 0.15,
      "h": 0.04,
      "theta": 48.11999999999915,
      "a": 0.7498351111000265,
      "pitch": 0.005982999760793467,
      "initial": 0.005985917981580832,
      "tail": 0.0059820627737594894,
      "emax": 1.7694813481613438e-14,
      "jmax": 6.800116025829084e-15,
      "completed": true,
      "gold": 0.30634896253003313
    },
    {
      "s": 1,
      "g": 0,
      "sign": -1,
      "v0": 0.1,
      "m": 0,
      "w": 0,
      "h": 0.04,
      "theta": 4000.0399999969422,
      "a": 1.0000000000000002,
      "pitch": -6.547289777652308e-20,
      "initial": 0,
      "tail": null,
      "emax": 1.734723475976807e-16,
      "jmax": 1.3877787807814457e-16,
      "completed": false,
      "gold": 0.30634896253003313
    }
  ],
  "refined": {
    "s": 1,
    "g": 0.006,
    "sign": -1,
    "v0": 0.1,
    "m": 0,
    "w": 0,
    "h": 0.02,
    "theta": 48.08000000000192,
    "a": 0.749937542342244,
    "pitch": 0.005985136289444451,
    "initial": 0.0059872690199298485,
    "tail": 0.0059846895232629465,
    "emax": 2.2552213625702847e-14,
    "jmax": 9.298117831235686e-15,
    "completed": true,
    "gold": 0.30634896253003313
  },
  "random": [
    [
      0.9688073016237468,
      0.007419222349300981,
      0.06817838745191693,
      0.007184858358030492,
      0.9986186056772772,
      1.7531757713141752e-14,
      7.327840680210654e-15
    ],
    [
      1.303457848983817,
      0.006202880937606096,
      0.09277273569023237,
      0.008882864534377664,
      0.9974864312563559,
      2.2633649316569007e-14,
      5.086028583237845e-15
    ],
    [
      0.5018031596206128,
      0.008222497632727028,
      0.06426235132385046,
      0.00548249757448748,
      0.9989495783850574,
      1.8290655569607047e-15,
      2.1595518249678218e-15
    ],
    [
      0.5231452435487881,
      0.0041132702231407164,
      0.06887594532454386,
      0.0027818666745247265,
      0.9988191407828173,
      8.160585997276305e-15,
      9.470011974337996e-15
    ],
    [
      0.8919466132763774,
      0.009651398317888379,
      0.08138050506822765,
      0.00869405229444955,
      0.9981428360864507,
      1.3705897224195067e-14,
      6.991715026140037e-15
    ],
    [
      0.9119436921318993,
      0.0043448259346187115,
      0.18645059362752364,
      0.0039768160633682145,
      0.9958971586185532,
      3.5132124160724443e-15,
      1.6374918729507778e-15
    ],
    [
      1.251323097385466,
      0.009911162508651615,
      0.08118607082869858,
      0.013213792347922873,
      0.9981534575988323,
      1.9140723219179276e-14,
      4.9572031546617794e-15
    ],
    [
      1.4262882403330879,
      0.0022469464465975763,
      0.09542312399717048,
      0.003907271938416293,
      0.9976418720082797,
      2.3919077123274176e-14,
      3.781289774309581e-15
    ]
  ]
}
~~~
