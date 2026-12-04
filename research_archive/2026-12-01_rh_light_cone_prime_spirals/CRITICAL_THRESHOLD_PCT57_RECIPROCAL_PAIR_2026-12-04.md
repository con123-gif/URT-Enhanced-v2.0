# PCT57 — reciprocal pair dressing at a finite-wavelength threshold

2026-12-04. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped variational asymptotics; numerical evidence local, independent audit pending. P1/G1 OPEN. No broad falsification or fundamental discovery.

Preflight: AGENTS, research state/log/protocol/continuity headers, BOARD P-M57, latest Cathedral PASS run 47257927278 at 2529a20 (unrelated). PCT56 bf1e597ee18b7515b14bd5d4a4a17ec72c0e200e gives the single-source exact recoil completion. PCT47 static condensate-mediated attraction/repulsion and PCT48 fixed-separation radiation symmetry already studied; PCT49–54 exclude passive nodal or sonic-locking arithmetic selection. BOARD and main threshold/arithmetic/log-time/spiral notes searched for overlap. Manager assigns continuum footprint lane, not chiral/Peierls or inverse-square scale anomaly (already studied). Full auxiliary archives not exhaustively searched. Prior work preserved. This is a distinct *relative-coordinate force* at the finite-wave-number moving dressing singularity, not another bare threshold sweep. No priority claim.

Physical hypothesis: could two freely moving sources independently choose a relative separation that cancels radiation at the emergent minimum phase velocity? Model a pair with total mass M, centre X, separation d, relative mass M/4 (equal individual masses), relative momentum p_d and elastic energy U(d)=K(d-d0)^2/2+j cos(hd), all independently selected. Couple them linearly to the PCT56 real scalar field, with equal source magnitude A and relative sign t=+1 or -1, Gaussian spatial width s. The squared Fourier coupling is the single-source value times S(k,d)=2+2t cos(kd). The microscopic Hamiltonian contains p_X²/(2M)+2p_d²/M+U(d) and the wave energy and linear coupling as in PCT56. Translation symmetry conserves P=p_X+field momentum; time independence conserves H. The source phases move with X±d/2, so opposite reciprocal forces follow from the same H. In units with field mass density absorbed, g has inverse time units, c velocity, b length^(2m)/time², s,d,d0 length, h inverse length, K energy/length², j energy. The effective high-k dispersion is not relativistically causal; no claim of actual causal cone.

For V below v*=min omega(k)/k, D=omega²-V²k²>0. Minimize H−VP over field coordinates, field momenta, p_X and p_d at fixed d by exact completion (PCT56); equality has p_d=0, p_X=MV and a co-moving dressed field. In the continuum the minimum is
F(V,d)=U(d)−MV²/2−A²/(2pi) integral_0^infty exp(−s²k²) S(k,d)/D dk.
P(V,d)=−F_V=MV+VA²/pi integral_0^infty k² exp(−s²k²)S/D² dk. For fixed d, P_V>0. Where the matching P exists the exact constrained energy minimum at fixed d is E(P,d)=F(V,d)+VP. A strict local d minimum of F at fixed V also gives a local minimum of H−VP modulo centre translation and thus an energy-stability criterion against relative displacements at that V's matching P. This is a static variational criterion, not an asymptotic attractor or full dynamical stability theorem.

Let eps=v*²−V², k0=(g²/((m−1)b))^(1/(2m)), a=2m(m−1)b k0^(2m−4) for omega²=g²+c²k²+b k^(2m), m=2 or 3, b>0. Define B=A² exp(−s²k0²)/(2 k0² sqrt(a))>0. Scaling k−k0=sqrt(eps/a)y yields sqrt(eps) F(V,d)→−B S(k0,d), uniformly with two d derivatives on compact d intervals. Proof: smooth numerators and their first two d derivatives have uniform local continuity and Gaussian-integrable tails; D/k²=eps+a(k−k0)²+O((k−k0)^3), bounded below by eps+a(k−k0)²/2 on a small fixed neighborhood; scaled dominated convergence there, and uniform boundedness away from that neighborhood. Thus a fixed bounded elastic force cannot stabilize a dark spacing in the moving Routhian near the threshold. For each interior bright antinode (S=4, S_dd=−2k0²) a nearby relative equilibrium exists with positive curvature, and each interior dark node (S=0, S_dd=+2k0²) has a nearby stationary spacing with negative curvature, by derivative sign change and uniform curvature on small neighborhoods. At the nominated spacings F_dark−F_bright~4B/sqrt(eps). Bright selects an ordinary material wavelength, not an arithmetic or golden ratio. The dark Routhian saddle is NOT automatically unstable at fixed P because the constrained curvature includes +F_dV²/P_V. No claim that every autonomous preparation reaches a bright state.

At fixed d with S0>0, F~−B S0 eps^(−1/2), P~v* B S0 eps^(−3/2), hence E−v*P~−(3/2)(B S0)^(2/3)(P/v*)^(1/3). At an exact interior dark node d>0 the squared coupling vanishes quadratically at k0; F has a finite limit, P=O(eps^−1/2) and indeed diverges with positive coefficient by rescaling the nonzero quadratic numerator. Then E−v*P tends to the finite F limit. Consequently at sufficiently large fixed P every nominated bright spacing beats any fixed nominated dark spacing, and beats a fixed partial spacing S0=2. This is an exact asymptotic comparison, not a finite-P universal ordering or a theorem about the global minimizer on an unbounded separation domain. The non-dispersive b=0 control has v*=c at infinite k and D>=g² for V<=c; Gaussian form factor makes F and all its first two d derivatives finite by dominated convergence. No finite-k divergent bright selection. A=0 control has no wave forces. These control laws distinguish the mechanism from generic power dispersion and no interaction.

Falsifiable prediction: independently measure dispersion, widths, coupling strength, spring potential and relative force in a co-translating dressed preparation. Near the subcritical phase-velocity minimum the relative stiffness of bright equilibria diverges as 2B k0²/sqrt(v*²−V²); at the dark Routhian saddle the curvature changes sign. Test fixed-momentum energy differences separately. The external velocity-controlled force measurement is a diagnostic, not the autonomous trajectory. A finite apparatus, nonlinear backreaction or losses will regularize the large dressing; no lab data. No zeta amplitudes, primes, half threshold or golden ratio inserted or obtained.

Executed V8 certificate: two dispersion powers, six seeded random material/elastic parameter sets plus two baselines, both source signs (16 configurations). 64 velocity-deficit triplets (192 evaluations), 32 relative stationary searches, 48 matched-momentum triplets, 32 high-momentum bright evaluations, plus refinements and zero coupling. Initial assertion of complete three-way ordering at P=1000 failed in one randomized case; do not suppress this counterexample. Original raw asymptotic coefficient error at P=1000 reached 284.6%; retain and add P=1e6,1e9 to resolve asymptotic, not change the theoretical limit. Replaced cancellation-prone 2±2cos by squared sin/cos for dark integrals. Finite high-P comparisons are diagnostic, not physically calibrated. Quadrature finite cutoff and Simpson refinement, not rigorous error enclosure. Stationary computation only, no reciprocal time integration or conservation ledger numerically executed; H and P conservation analytic. Investigator chose constitutive law, controls, d spring, sign and sampled scales. No new arithmetic mechanism. Recommend not repeating passive source scans absent new physical premise. Manager independent audit requested. No routine user notification.

## Exact executed code
```javascript
function experiment(){
 const pi=Math.PI,sq=x=>x*x,check=(v,m)=>{if(!v)throw Error(m)};
 let seed=571204;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const base={g:1.1,c:.8,b:.03,m:2,s:.5,A:.4,M:1.3,K:.16,d0:1.8,j:.03,h:1.4};
 function crit(p){let k=(p.g*p.g/((p.m-1)*p.b))**(1/(2*p.m));return {k,v:Math.sqrt(p.c*p.c+p.g*p.g/k**2+p.b*k**(2*p.m-2)),a:2*p.m*(p.m-1)*p.b*k**(2*p.m-4)}}
 function U(p,d){return .5*p.K*sq(d-p.d0)+p.j*Math.cos(p.h*d)}
 function integrals(p,e,d,sign,n=80){let {k:k0,v,a}=crit(p),V=Math.sqrt(Math.max(0,v*v-e)),w=Math.sqrt(e/a),Kmax=Math.max(12/p.s,2*k0+2),knots=[0,k0,Kmax];for(let q=w;q<Kmax+k0;q*=2){if(k0-q>0)knots.push(k0-q);if(k0+q<Kmax)knots.push(k0+q)}knots.sort((a,b)=>a-b);let F=0,P=0,C=0,G=0;
 for(let j=1;j<knots.length;j++){let l=knots[j-1],r=knots[j],h=(r-l)/n;for(let i=0;i<=n;i++){let k=l+i*h,z=k*k-k0*k0,D=p.b*z*z*(p.m===3?k*k+2*k0*k0:1)+e*k*k,S=4*sq(sign===1?Math.cos(k*d/2):Math.sin(k*d/2)),sdd=-2*sign*k*k*Math.cos(k*d),sd=-2*sign*k*Math.sin(k*d),weight=(i===0||i===n?1:i%2?4:2)*h/3*Math.exp(-sq(p.s*k));F+=weight*S/D;P+=weight*k*k*S/(D*D);C+=weight*sdd/D;G+=weight*sd/D}}
 let coef=p.A*p.A/(2*pi);return {V,F:U(p,d)-p.M*V*V/2-coef*F,P:p.M*V+2*coef*V*P,Fdd:p.K-p.j*p.h*p.h*Math.cos(p.h*d)-coef*C,Fd:p.K*(d-p.d0)-p.j*p.h*Math.sin(p.h*d)-coef*G}}
 function fixedP(p,P,d,sign,n=80){let v=crit(p).v,lo=Math.log(1e-15),hi=Math.log(v*v);check(integrals(p,Math.exp(lo),d,sign,n).P>P,'bracket');for(let i=0;i<55;i++){let x=(lo+hi)/2;if(integrals(p,Math.exp(x),d,sign,n).P>P)lo=x;else hi=x}let e=Math.exp((lo+hi)/2),r=integrals(p,e,d,sign,n);check(Math.abs(r.P-P)<1e-5*Math.max(1,P),'momentum match');return {e,E:r.F+r.V*P,deltaE:r.F-e*P/(v+r.V)}}
 function stationary(p,e,d,sign,bright){let k=crit(p).k,lo=d-.2/k,hi=d+.2/k;let l=integrals(p,e,lo,sign).Fd,r=integrals(p,e,hi,sign).Fd;check(bright?l<0&&r>0:l>0&&r<0,'stationary bracket');for(let i=0;i<35;i++){let x=(lo+hi)/2,fd=integrals(p,e,x,sign).Fd;if((fd<0)===bright)lo=x;else hi=x}let x=(lo+hi)/2,z=integrals(p,e,x,sign);check(Math.abs(z.Fd)<1e-6&&((z.Fdd>0)===bright),'stationary');return {d:x,shift:k*(x-d),...z}}
 let cases=[base,{...base,m:3,b:.005}];for(let i=0;i<6;i++)cases.push({...base,m:i%2?3:2,b:.01+.025*rnd(),s:.3+.35*rnd(),g:.7+.6*rnd(),c:.65+.5*rnd(),K:.05+.4*rnd(),d0:.8+2*rnd(),j:.02+.08*rnd(),h:.8+1.3*rnd()});
 let rows=[],maxF=0,maxC=0,maxE=0,maxHigh=0,maxShift=0,maxRef=0,order=0,allBright=0;
 for(let p of cases){let {k,v,a}=crit(p),B=p.A*p.A*Math.exp(-sq(p.s*k))/(2*k*k*Math.sqrt(a));for(let sign of [-1,1]){let bright=(sign===-1?pi:2*pi)/k,dark=(sign===-1?2*pi:pi)/k,partial=(sign===-1?pi/2:3*pi/2)/k;
 let fixed=[];for(let e of [1e-3,1e-4,1e-5,1e-6]){let b=integrals(p,e,bright,sign),d=integrals(p,e,dark,sign),z=integrals(p,e,partial,sign);let forceRatio=(d.F-b.F)*Math.sqrt(e)/(4*B),brightCurv=b.Fdd*Math.sqrt(e)/(2*B*k*k),darkCurv=-d.Fdd*Math.sqrt(e)/(2*B*k*k);fixed.push({e,forceRatio,brightCurv,darkCurv,partial:z.F});if(e===1e-6){maxF=Math.max(maxF,Math.abs(forceRatio-1));maxC=Math.max(maxC,Math.abs(brightCurv-1),Math.abs(darkCurv-1));let rr=integrals(p,e,bright,sign,160),err=Math.abs(rr.F-b.F)/Math.max(1,Math.abs(b.F));maxRef=Math.max(maxRef,err);check(err<1e-5,'quadrature')}}
 let bs=stationary(p,1e-7,bright,sign,true),ds=stationary(p,1e-7,dark,sign,false);maxShift=Math.max(maxShift,Math.abs(bs.shift),Math.abs(ds.shift));
 let mom=[];for(let P of [10,100,1000]){let b=fixedP(p,P,bright,sign),z=fixedP(p,P,partial,sign),d=fixedP(p,P,dark,sign);let pred=-1.5*(4*B)**(2/3)*(P/v)**(1/3),ratio=b.deltaE/pred;mom.push({P,b,z,d,ratio,brightAdvantage:d.E-b.E,ordered:b.E<z.E&&z.E<d.E});if(P===1000){order+=Number(b.E<z.E&&z.E<d.E);allBright+=Number(b.E<d.E&&b.E<z.E);maxE=Math.max(maxE,Math.abs(ratio-1));let rr=fixedP(p,P,bright,sign,160),err=Math.abs(rr.deltaE-b.deltaE)/Math.max(1,Math.abs(b.deltaE));maxRef=Math.max(maxRef,err);check(err<1e-5,'energy refinement')}}
 let high=[];for(let P of [1e6,1e9]){let b=fixedP(p,P,bright,sign),pred=-1.5*(4*B)**(2/3)*(P/v)**(1/3),ratio=b.deltaE/pred;high.push({P,b,ratio});if(P===1e9){maxHigh=Math.max(maxHigh,Math.abs(ratio-1));let rr=fixedP(p,P,bright,sign,160),err=Math.abs(rr.deltaE-b.deltaE)/Math.max(1,Math.abs(b.deltaE));maxRef=Math.max(maxRef,err);check(err<1e-5,'high P refinement')}}
 rows.push({p,sign,k,v,B,bright,dark,partial,fixed,bs,ds,mom,high})
 }}
 check(maxF<.08&&maxC<.08&&maxHigh<.04,'asymptotic '+JSON.stringify({maxF,maxC,maxHigh}));
 let control={...base,A:0,j:0};let e=1e-6,d=control.d0,zero=integrals(control,e,d,-1);check(Math.abs(zero.Fdd-control.K)<1e-12&&Math.abs(zero.P-control.M*zero.V)<1e-12,'zero coupling');
 return {summary:{cases:rows.length,maxF,maxC,maxE,maxHigh,maxShift,maxRef,order,allBright,zero,first:rows[0],last:rows.map(r=>({sign:r.sign,B:r.B,advantage:r.mom[2].brightAdvantage,ordered:r.mom[2].ordered,highRatio:r.high[1].ratio,bs:r.bs.shift,ds:r.ds.shift}))},rows}
}
console.log(JSON.stringify(experiment(),null,2));
```

## Numerical receipt
```json
{
  "summary": {
    "cases": 16,
    "maxF": 0.07456255772835196,
    "maxC": 0.04469077607057115,
    "maxE": 2.8459713491031047,
    "maxHigh": 0.028512129951347998,
    "maxShift": 0.03368137473589673,
    "maxRef": 1.0541872252091847e-9,
    "order": 15,
    "allBright": 16,
    "zero": {
      "V": 1.0104702754980739,
      "F": -0.6636826154823497,
      "P": 1.3136113581474962,
      "Fdd": 0.16,
      "Fd": 0
    },
    "first": {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "m": 2,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "K": 0.16,
        "d0": 1.8,
        "j": 0.03,
        "h": 1.4
      },
      "sign": -1,
      "k": 2.5200898716287647,
      "v": 1.0104707703170603,
      "B": 0.007432453607579981,
      "bright": 1.246619292810912,
      "dark": 2.493238585621824,
      "partial": 0.623309646405456,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.8266376909356401,
          "brightCurv": 0.960413840362206,
          "darkCurv": 0.7253959941365062,
          "partial": -0.9902580918694066
        },
        {
          "e": 0.0001,
          "forceRatio": 0.9432280787041666,
          "brightCurv": 0.9858669173894664,
          "darkCurv": 0.9078891252216961,
          "partial": -2.0069750709842404
        },
        {
          "e": 0.00001,
          "forceRatio": 0.9818440960068889,
          "brightCurv": 0.9953587686834721,
          "darkCurv": 0.9702982377353785,
          "partial": -5.2211437097967215
        },
        {
          "e": 0.000001,
          "forceRatio": 0.9942380272651414,
          "brightCurv": 0.9985147657399533,
          "darkCurv": 0.9905485152946845,
          "partial": -15.38532973380636
        }
      ],
      "bs": {
        "d": 1.2475381544002007,
        "shift": 0.0023156137845947986,
        "V": 1.0104707208351726,
        "F": -94.67806259359591,
        "P": 949982266.4814268,
        "Fdd": 298.39306749830587,
        "Fd": 2.4869378778547e-10
      },
      "ds": {
        "d": 2.4941163367079797,
        "shift": 0.0022120116220316465,
        "V": 1.0104707208351726,
        "F": -0.8353904823591405,
        "P": 2390.052021738899,
        "Fdd": -297.63985276350616,
        "Fd": 5.995104135347873e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.023297797579024535,
            "E": 9.156407612243726,
            "deltaE": -0.9483000909268795
          },
          "z": {
            "e": 0.014235257643908608,
            "E": 9.396838912215607,
            "deltaE": -0.7078687909549951
          },
          "d": {
            "e": 0.0015559417348923101,
            "E": 9.276648385524002,
            "deltaE": -0.8280593176466018
          },
          "ratio": 3.0683223672692854,
          "brightAdvantage": 0.12024077328027616,
          "ordered": false
        },
        {
          "P": 100,
          "b": {
            "e": 0.0045531316574769255,
            "E": 99.72574167443337,
            "deltaE": -1.3213353572726754
          },
          "z": {
            "e": 0.002843605667977399,
            "E": 100.10825161958037,
            "deltaE": -0.9388254121256498
          },
          "d": {
            "e": 0.000015147337263196577,
            "E": 100.21219934118568,
            "deltaE": -0.8348776905203544
          },
          "ratio": 1.9844260375494036,
          "brightAdvantage": 0.4864576667523153,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0009687568181523264,
            "E": 1008.375632924519,
            "deltaE": -2.095137392541533
          },
          "z": {
            "e": 0.0006089682990624733,
            "E": 1009.04667242884,
            "deltaE": -1.4240978882203819
          },
          "d": {
            "e": 1.51366059293548e-7,
            "E": 1009.6352183193977,
            "deltaE": -0.8355519976625541
          },
          "ratio": 1.4604982300965355,
          "brightAdvantage": 1.2595853948787408,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.00000966389725904437,
            "E": 1010455.7612210886,
            "deltaE": -15.009095971904271
          },
          "ratio": 1.0462682867649065
        },
        {
          "P": 1000000000,
          "b": {
            "e": 9.663713600398815e-8,
            "E": 1010470626.1994429,
            "deltaE": -144.11761737392018
          },
          "ratio": 1.0046287458265946
        }
      ]
    },
    "last": [
      {
        "sign": -1,
        "B": 0.007432453607579981,
        "advantage": 1.2595853948787408,
        "ordered": true,
        "highRatio": 1.0046287458265946,
        "bs": 0.0023156137845947986,
        "ds": 0.0022120116220316465
      },
      {
        "sign": 1,
        "B": 0.007432453607579981,
        "advantage": 1.2860170697107378,
        "ordered": true,
        "highRatio": 1.0043339344685518,
        "bs": 0.0000904462125587324,
        "ds": 0.00012154896394330336
      },
      {
        "sign": -1,
        "B": 0.008621980886068128,
        "advantage": 1.5106042981431074,
        "ordered": true,
        "highRatio": 1.0042368234672507,
        "bs": 0.001712246617534453,
        "ds": 0.002427327755139161
      },
      {
        "sign": 1,
        "B": 0.008621980886068128,
        "advantage": 1.3893671219634598,
        "ordered": true,
        "highRatio": 1.0035741334903656,
        "bs": -0.000787737296196019,
        "ds": 0.00005388798308576924
      },
      {
        "sign": -1,
        "B": 0.0037276485181389324,
        "advantage": 1.0345321399358909,
        "ordered": true,
        "highRatio": 1.0101453062691759,
        "bs": 0.0022069489175931783,
        "ds": 0.008578996470894789
      },
      {
        "sign": 1,
        "B": 0.0037276485181389324,
        "advantage": 0.5428260752742062,
        "ordered": true,
        "highRatio": 1.0070627651387534,
        "bs": -0.005513920582597665,
        "ds": 0.0012898163928192932
      },
      {
        "sign": -1,
        "B": 0.016735431481692042,
        "advantage": 2.30581669782714,
        "ordered": true,
        "highRatio": 1.0028205391210034,
        "bs": 0.0015291437215641096,
        "ds": 0.001853600883623322
      },
      {
        "sign": 1,
        "B": 0.016735431481692042,
        "advantage": 2.103271880234388,
        "ordered": true,
        "highRatio": 1.0021133037625023,
        "bs": -0.0011543203669136487,
        "ds": -0.0008194859663487955
      },
      {
        "sign": -1,
        "B": 0.0005658905229398396,
        "advantage": 0.09152859251844347,
        "ordered": false,
        "highRatio": 1.0227417776218604,
        "bs": 0.03368137473589673,
        "ds": 0.009158548765117047
      },
      {
        "sign": 1,
        "B": 0.0005658905229398396,
        "advantage": 0.36306472032015336,
        "ordered": true,
        "highRatio": 1.028512129951348,
        "bs": -0.002536859171232363,
        "ds": -0.019684340112144625
      },
      {
        "sign": -1,
        "B": 0.00971243736640913,
        "advantage": 2.091253795476291,
        "ordered": true,
        "highRatio": 1.0042523775385601,
        "bs": 0.001209191669476464,
        "ds": 0.006190274580150143
      },
      {
        "sign": 1,
        "B": 0.00971243736640913,
        "advantage": 1.0943020448750076,
        "ordered": true,
        "highRatio": 1.0011061503025813,
        "bs": -0.005102127365535611,
        "ds": -0.00008679871098108132
      },
      {
        "sign": -1,
        "B": 0.01317930054560408,
        "advantage": 1.6769952771048793,
        "ordered": true,
        "highRatio": 1.0033345021891888,
        "bs": 0.0016480741498516541,
        "ds": 0.001269207469886565
      },
      {
        "sign": 1,
        "B": 0.01317930054560408,
        "advantage": 1.7977340261718382,
        "ordered": true,
        "highRatio": 1.0030323002609491,
        "bs": 0.0005261973186868282,
        "ds": 0.00017167316400503485
      },
      {
        "sign": -1,
        "B": 0.020420179691305926,
        "advantage": 3.5708206823737783,
        "ordered": true,
        "highRatio": 1.0020637662451803,
        "bs": -0.000958830892341584,
        "ds": 0.004050815716618476
      },
      {
        "sign": 1,
        "B": 0.020420179691305926,
        "advantage": 1.4824119676945884,
        "ordered": true,
        "highRatio": 0.997978911295248,
        "bs": -0.0034378654847385557,
        "ds": 0.0015808906347951966
      }
    ]
  },
  "rows": [
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "m": 2,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "K": 0.16,
        "d0": 1.8,
        "j": 0.03,
        "h": 1.4
      },
      "sign": -1,
      "k": 2.5200898716287647,
      "v": 1.0104707703170603,
      "B": 0.007432453607579981,
      "bright": 1.246619292810912,
      "dark": 2.493238585621824,
      "partial": 0.623309646405456,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.8266376909356401,
          "brightCurv": 0.960413840362206,
          "darkCurv": 0.7253959941365062,
          "partial": -0.9902580918694066
        },
        {
          "e": 0.0001,
          "forceRatio": 0.9432280787041666,
          "brightCurv": 0.9858669173894664,
          "darkCurv": 0.9078891252216961,
          "partial": -2.0069750709842404
        },
        {
          "e": 0.00001,
          "forceRatio": 0.9818440960068889,
          "brightCurv": 0.9953587686834721,
          "darkCurv": 0.9702982377353785,
          "partial": -5.2211437097967215
        },
        {
          "e": 0.000001,
          "forceRatio": 0.9942380272651414,
          "brightCurv": 0.9985147657399533,
          "darkCurv": 0.9905485152946845,
          "partial": -15.38532973380636
        }
      ],
      "bs": {
        "d": 1.2475381544002007,
        "shift": 0.0023156137845947986,
        "V": 1.0104707208351726,
        "F": -94.67806259359591,
        "P": 949982266.4814268,
        "Fdd": 298.39306749830587,
        "Fd": 2.4869378778547e-10
      },
      "ds": {
        "d": 2.4941163367079797,
        "shift": 0.0022120116220316465,
        "V": 1.0104707208351726,
        "F": -0.8353904823591405,
        "P": 2390.052021738899,
        "Fdd": -297.63985276350616,
        "Fd": 5.995104135347873e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.023297797579024535,
            "E": 9.156407612243726,
            "deltaE": -0.9483000909268795
          },
          "z": {
            "e": 0.014235257643908608,
            "E": 9.396838912215607,
            "deltaE": -0.7078687909549951
          },
          "d": {
            "e": 0.0015559417348923101,
            "E": 9.276648385524002,
            "deltaE": -0.8280593176466018
          },
          "ratio": 3.0683223672692854,
          "brightAdvantage": 0.12024077328027616,
          "ordered": false
        },
        {
          "P": 100,
          "b": {
            "e": 0.0045531316574769255,
            "E": 99.72574167443337,
            "deltaE": -1.3213353572726754
          },
          "z": {
            "e": 0.002843605667977399,
            "E": 100.10825161958037,
            "deltaE": -0.9388254121256498
          },
          "d": {
            "e": 0.000015147337263196577,
            "E": 100.21219934118568,
            "deltaE": -0.8348776905203544
          },
          "ratio": 1.9844260375494036,
          "brightAdvantage": 0.4864576667523153,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0009687568181523264,
            "E": 1008.375632924519,
            "deltaE": -2.095137392541533
          },
          "z": {
            "e": 0.0006089682990624733,
            "E": 1009.04667242884,
            "deltaE": -1.4240978882203819
          },
          "d": {
            "e": 1.51366059293548e-7,
            "E": 1009.6352183193977,
            "deltaE": -0.8355519976625541
          },
          "ratio": 1.4604982300965355,
          "brightAdvantage": 1.2595853948787408,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.00000966389725904437,
            "E": 1010455.7612210886,
            "deltaE": -15.009095971904271
          },
          "ratio": 1.0462682867649065
        },
        {
          "P": 1000000000,
          "b": {
            "e": 9.663713600398815e-8,
            "E": 1010470626.1994429,
            "deltaE": -144.11761737392018
          },
          "ratio": 1.0046287458265946
        }
      ]
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "m": 2,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "K": 0.16,
        "d0": 1.8,
        "j": 0.03,
        "h": 1.4
      },
      "sign": 1,
      "k": 2.5200898716287647,
      "v": 1.0104707703170603,
      "B": 0.007432453607579981,
      "bright": 2.493238585621824,
      "dark": 1.246619292810912,
      "partial": 1.8699289392163683,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.845861410424452,
          "brightCurv": 0.8696048285720844,
          "darkCurv": 0.846385469648254,
          "partial": -1.1698549804843243
        },
        {
          "e": 0.0001,
          "forceRatio": 0.9493071525726482,
          "brightCurv": 0.9534919627751509,
          "darkCurv": 0.9498079804560534,
          "partial": -2.1822680464324833
        },
        {
          "e": 0.00001,
          "forceRatio": 0.9837664679557666,
          "brightCurv": 0.9847191211789361,
          "darkCurv": 0.9839559316120768,
          "partial": -5.394956163776353
        },
        {
          "e": 0.000001,
          "forceRatio": 0.9948459346519868,
          "brightCurv": 0.9951087990500301,
          "darkCurv": 0.9949088720466122,
          "partial": -15.558661242952176
        }
      ],
      "bs": {
        "d": 2.493274475696054,
        "shift": 0.0000904462125587324,
        "V": 1.0104707208351726,
        "F": -94.6356466116144,
        "P": 949982615.3908488,
        "Fdd": 298.0707973685451,
        "Fd": -6.04948452442855e-10
      },
      "ds": {
        "d": 1.2466675248066483,
        "shift": 0.00012154896394330336,
        "V": 1.0104707208351726,
        "F": -0.7751416136308549,
        "P": 312.2500935123266,
        "Fdd": -298.05316760801304,
        "Fd": -1.6831247506843283e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.02145935144520629,
            "E": 9.166081865238459,
            "deltaE": -0.9386258379321466
          },
          "z": {
            "e": 0.013248505445469199,
            "E": 9.20468221651329,
            "deltaE": -0.9000254866573112
          },
          "d": {
            "e": 0.00012311374194452773,
            "E": 9.330069286457569,
            "deltaE": -0.7746384167130348
          },
          "ratio": 3.037020327825898,
          "brightAdvantage": 0.16398742121910992,
          "ordered": true
        },
        {
          "P": 100,
          "b": {
            "e": 0.004452438895742914,
            "E": 99.75114122369911,
            "deltaE": -1.295935808006938
          },
          "z": {
            "e": 0.0027847959211453974,
            "E": 99.92489966250706,
            "deltaE": -1.1221773691989736
          },
          "d": {
            "e": 9.698096443390222e-7,
            "E": 100.27195196700355,
            "deltaE": -0.7751250647024787
          },
          "ratio": 1.9462801371710285,
          "brightAdvantage": 0.5208107433044376,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.000963427991985773,
            "E": 1008.4095854744005,
            "deltaE": -2.061184842659938
          },
          "z": {
            "e": 0.0006057469307820748,
            "E": 1008.8684046236856,
            "deltaE": -1.602365693374837
          },
          "d": {
            "e": 9.48329098924716e-9,
            "E": 1009.6956025441112,
            "deltaE": -0.775167772949087
          },
          "ratio": 1.4368302648423903,
          "brightAdvantage": 1.2860170697107378,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.000009663300292703983,
            "E": 1010455.8027106464,
            "deltaE": -14.967606413924525
          },
          "ratio": 1.0433760933358445
        },
        {
          "P": 1000000000,
          "b": {
            "e": 9.663707561127045e-8,
            "E": 1010470626.2417347,
            "deltaE": -144.0753256211982
          },
          "ratio": 1.0043339344685518
        }
      ]
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.005,
        "m": 3,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "K": 0.16,
        "d0": 1.8,
        "j": 0.03,
        "h": 1.4
      },
      "sign": -1,
      "k": 2.2239800905693157,
      "v": 1.0034723289378424,
      "B": 0.008621980886068128,
      "bright": 1.4125992705202581,
      "dark": 2.8251985410405163,
      "partial": 0.7062996352601291,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.9366624952298855,
          "brightCurv": 0.9970954033064506,
          "darkCurv": 0.7745725168692814,
          "partial": -1.0767616661425778
        },
        {
          "e": 0.0001,
          "forceRatio": 0.9790878406004988,
          "brightCurv": 0.9983113736266375,
          "darkCurv": 0.9259577003555233,
          "partial": -2.256456599963499
        },
        {
          "e": 0.00001,
          "forceRatio": 0.9932988315173434,
          "brightCurv": 0.9993861243781775,
          "darkCurv": 0.976294229755698,
          "partial": -5.985146706819236
        },
        {
          "e": 0.000001,
          "forceRatio": 0.9978721002990085,
          "brightCurv": 0.999797793712732,
          "darkCurv": 0.9924738930062976,
          "partial": -17.776097803320848
        }
      ],
      "bs": {
        "d": 1.4133691724743247,
        "shift": 0.001712246617534453,
        "V": 1.0034722791108568,
        "F": -109.73304532602586,
        "P": 1094390273.8091323,
        "Fdd": 269.69341270087494,
        "Fd": -5.144046993921236e-10
      },
      "ds": {
        "d": 2.8262899751614565,
        "shift": 0.002427327755139161,
        "V": 1.0034722791108568,
        "F": -0.7458977030157431,
        "P": 2347.172017862292,
        "Fdd": -269.06787324358095,
        "Fd": -6.391337181721468e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.025471988900960238,
            "E": 9.045710991832511,
            "deltaE": -0.9890122975459116
          },
          "z": {
            "e": 0.015709556850032967,
            "E": 9.296588345610992,
            "deltaE": -0.7381349437674313
          },
          "d": {
            "e": 0.0006641424719033165,
            "E": 9.291581527791266,
            "deltaE": -0.7431417615871561
          },
          "ratio": 2.891795216645419,
          "brightAdvantage": 0.24587053595875474,
          "ordered": false
        },
        {
          "P": 100,
          "b": {
            "e": 0.004997365441692154,
            "E": 98.9463396090712,
            "deltaE": -1.400893284713036
          },
          "z": {
            "e": 0.003129137778176333,
            "E": 99.3528557694068,
            "deltaE": -0.9943771243774222
          },
          "d": {
            "e": 0.0000055228928591450795,
            "E": 99.60137403718304,
            "deltaE": -0.7458588566012105
          },
          "ratio": 1.9012427169864177,
          "brightAdvantage": 0.6550344281118328,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0010642806882612524,
            "E": 1001.2156203026493,
            "deltaE": -2.2567086351932057
          },
          "z": {
            "e": 0.0006694469015311459,
            "E": 1001.9405634854597,
            "deltaE": -1.5317654523826405
          },
          "d": {
            "e": 5.42561716465751e-8,
            "E": 1002.7262246007924,
            "deltaE": -0.7461043370501205
          },
          "ratio": 1.4215910066324513,
          "brightAdvantage": 1.5106042981431074,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.000010619935334711366,
            "E": 1003455.7820950113,
            "deltaE": -16.546842831031086
          },
          "ratio": 1.0423517945523597
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.0619768077597791e-7,
            "E": 1003472169.5199859,
            "deltaE": -159.4178565230244
          },
          "ratio": 1.0042368234672507
        }
      ]
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.005,
        "m": 3,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "K": 0.16,
        "d0": 1.8,
        "j": 0.03,
        "h": 1.4
      },
      "sign": 1,
      "k": 2.2239800905693157,
      "v": 1.0034723289378424,
      "B": 0.008621980886068128,
      "bright": 2.8251985410405163,
      "dark": 1.4125992705202581,
      "partial": 2.1188989057803873,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.8205014730580281,
          "brightCurv": 0.9231650464796198,
          "darkCurv": 0.8611960372024134,
          "partial": -1.231983228957781
        },
        {
          "e": 0.0001,
          "forceRatio": 0.9423545000608596,
          "brightCurv": 0.9729467840409913,
          "darkCurv": 0.9553362206804533,
          "partial": -2.408794910750334
        },
        {
          "e": 0.00001,
          "forceRatio": 0.9816827293001569,
          "brightCurv": 0.9911534827167318,
          "darkCurv": 0.9857961877677739,
          "partial": -6.136512168682925
        },
        {
          "e": 0.000001,
          "forceRatio": 0.9941987662450441,
          "brightCurv": 0.9971728013748443,
          "darkCurv": 0.9955002784181135,
          "partial": -17.927149215438018
        }
      ],
      "bs": {
        "d": 2.824844339445126,
        "shift": -0.000787737296196019,
        "V": 1.0034722791108568,
        "F": -109.62778171534127,
        "P": 1094390353.4920425,
        "Fdd": 269.46905009748673,
        "Fd": 6.43300246405687e-10
      },
      "ds": {
        "d": 1.412623500945393,
        "shift": 0.00005388798308576924,
        "V": 1.0034722791108568,
        "F": -0.7675429647736635,
        "P": 186.09398941174996,
        "Fdd": -269.32711365259104,
        "Fd": 4.6516347718128515e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.02406256074932211,
            "E": 9.127994505816462,
            "deltaE": -0.9067287835619607
          },
          "z": {
            "e": 0.014943426897173278,
            "E": 9.131824617924899,
            "deltaE": -0.9028986714535241
          },
          "d": {
            "e": 0.00004522689778964744,
            "E": 9.267356807445662,
            "deltaE": -0.7673664819327622
          },
          "ratio": 2.651204606459887,
          "brightAdvantage": 0.13936230162920005,
          "ordered": true
        },
        {
          "P": 100,
          "b": {
            "e": 0.0049268699396010016,
            "E": 99.04025084016425,
            "deltaE": -1.306982053619995
          },
          "z": {
            "e": 0.0030865795697074486,
            "E": 99.19473659825981,
            "deltaE": -1.1524962955244327
          },
          "d": {
            "e": 3.4777620716864115e-7,
            "E": 99.5796885439654,
            "deltaE": -0.7675443498188377
          },
          "ratio": 1.7737897224526855,
          "brightAdvantage": 0.5394377038011555,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0010607478624255502,
            "E": 1001.3154020603399,
            "deltaE": -2.1569268775024644
          },
          "z": {
            "e": 0.0006671962198331484,
            "E": 1001.7860837257874,
            "deltaE": -1.6862452120548386
          },
          "d": {
            "e": 3.3935186418499115e-9,
            "E": 1002.7047691823034,
            "deltaE": -0.7675597555389676
          },
          "ratio": 1.3587344875643652,
          "brightAdvantage": 1.3893671219634598,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.000010619558789663729,
            "E": 1003455.8867857548,
            "deltaE": -16.442152087438537
          },
          "ratio": 1.0357569059944005
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.0619764288591068e-7,
            "E": 1003472169.6251848,
            "deltaE": -159.3126576165657
          },
          "ratio": 1.0035741334903656
        }
      ]
    },
    {
      "p": {
        "g": 1.2541163976769893,
        "c": 0.9320700621232391,
        "b": 0.025189113951055334,
        "m": 2,
        "s": 0.5212151157902554,
        "A": 0.4,
        "M": 1.3,
        "K": 0.28055173670873046,
        "d0": 0.9198614435270429,
        "j": 0.05365691186860204,
        "h": 1.9393447428010404
      },
      "sign": -1,
      "k": 2.811031423082184,
      "v": 1.125539071716044,
      "B": 0.0037276485181389324,
      "bright": 1.1175942850703398,
      "dark": 2.2351885701406795,
      "partial": 0.5587971425351699,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 1.3528652344448746,
          "brightCurv": 1.1287244816199151,
          "darkCurv": 0.6083217201597334,
          "partial": -1.0164900733611832
        },
        {
          "e": 0.0001,
          "forceRatio": 1.110657133835315,
          "brightCurv": 1.0396261202153256,
          "darkCurv": 0.8715058513916515,
          "partial": -1.5271596755679662
        },
        {
          "e": 0.00001,
          "forceRatio": 1.0349052658352962,
          "brightCurv": 1.0124169123301714,
          "darkCurv": 0.9588662006228971,
          "partial": -3.1393653570297237
        },
        {
          "e": 0.000001,
          "forceRatio": 1.011029447041933,
          "brightCurv": 1.0039149759892805,
          "darkCurv": 0.9869410520958202,
          "partial": -8.237130170580969
        }
      ],
      "bs": {
        "d": 1.118379387968682,
        "shift": 0.0022069489175931783,
        "V": 1.1255390272928851,
        "F": -48.03775830584783,
        "P": 530707648.53302145,
        "Fdd": 186.52339609902057,
        "Fd": -2.618636037177158e-10
      },
      "ds": {
        "d": 2.238240473580979,
        "shift": 0.008578996470894789,
        "V": 1.1255390272928851,
        "F": -0.7209827615615934,
        "P": 10417.130987349605,
        "Fdd": -185.51822317799179,
        "Fd": 3.826014505214914e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.016478406167684017,
            "E": 10.202864663675031,
            "deltaE": -1.0525260534854093
          },
          "z": {
            "e": 0.009945837789882223,
            "E": 10.362261175834607,
            "deltaE": -0.8931295413258321
          },
          "d": {
            "e": 0.000558460889094844,
            "E": 10.535670870173307,
            "deltaE": -0.7197198469871324
          },
          "ratio": 5.592403381076813,
          "brightAdvantage": 0.33280620649827597,
          "ordered": true
        },
        {
          "P": 100,
          "b": {
            "e": 0.003112862919993983,
            "E": 111.27030855212634,
            "deltaE": -1.2835986194780742
          },
          "z": {
            "e": 0.0019389843632889572,
            "E": 111.5184741172873,
            "deltaE": -1.0354330543171173
          },
          "d": {
            "e": 0.000004434950171557715,
            "E": 111.83219655314211,
            "deltaE": -0.7217106184623109
          },
          "ratio": 3.1656401301440362,
          "brightAdvantage": 0.5618880010157739,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0006582139084291875,
            "E": 1123.7826535790343,
            "deltaE": -1.7564181370097574
          },
          "z": {
            "e": 0.0004135160618091439,
            "E": 1124.2074642655848,
            "deltaE": -1.331607450459367
          },
          "d": {
            "e": 4.338665074052401e-8,
            "E": 1124.8171857189702,
            "deltaE": -0.7218859970737724
          },
          "ratio": 2.010605568934291,
          "brightAdvantage": 1.0345321399358909,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.000006555199874749296,
            "E": 1125529.4499693585,
            "deltaE": -9.621746685470335
          },
          "ratio": 1.101419819179096
        },
        {
          "P": 1000000000,
          "b": {
            "e": 6.554966890272746e-8,
            "E": 1125538983.472106,
            "deltaE": -88.24393826218633
          },
          "ratio": 1.0101453062691759
        }
      ]
    },
    {
      "p": {
        "g": 1.2541163976769893,
        "c": 0.9320700621232391,
        "b": 0.025189113951055334,
        "m": 2,
        "s": 0.5212151157902554,
        "A": 0.4,
        "M": 1.3,
        "K": 0.28055173670873046,
        "d0": 0.9198614435270429,
        "j": 0.05365691186860204,
        "h": 1.9393447428010404
      },
      "sign": 1,
      "k": 2.811031423082184,
      "v": 1.125539071716044,
      "B": 0.0037276485181389324,
      "bright": 2.2351885701406795,
      "dark": 1.1175942850703398,
      "partial": 1.6763914276055096,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.3027639886263582,
          "brightCurv": 0.9893922395791768,
          "darkCurv": 0.7058053924025021,
          "partial": -1.0604128012396574
        },
        {
          "e": 0.0001,
          "forceRatio": 0.778585962778629,
          "brightCurv": 0.9920109304425383,
          "darkCurv": 0.9058873614262274,
          "partial": -1.5683773483034074
        },
        {
          "e": 0.00001,
          "forceRatio": 0.9298951412534431,
          "brightCurv": 0.9969732525648415,
          "darkCurv": 0.9701250034084298,
          "partial": -3.179654915947325
        },
        {
          "e": 0.000001,
          "forceRatio": 0.9778223299362594,
          "brightCurv": 0.9989915600009087,
          "darkCurv": 0.9905411001103704,
          "partial": -8.277118490495198
        }
      ],
      "bs": {
        "d": 2.2332270408111525,
        "shift": -0.005513920582597665,
        "V": 1.1255390272928851,
        "F": -47.76878382712684,
        "P": 530703762.6446919,
        "Fdd": 186.2295952259064,
        "Fd": -8.962536268697363e-11
      },
      "ds": {
        "d": 1.1180531260431685,
        "shift": 0.0012898163928192932,
        "V": 1.1255390272928851,
        "F": -0.9476897698139138,
        "P": 386.2517957995451,
        "Fdd": -185.73531709831826,
        "Fd": 2.4931311876086326e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.015360722509371108,
            "E": 10.45714045030621,
            "deltaE": -0.7982502668542284
          },
          "z": {
            "e": 0.00926982278314167,
            "E": 10.311846386191206,
            "deltaE": -0.9435443309692368
          },
          "d": {
            "e": 0.00003800318964847476,
            "E": 10.307809169522798,
            "deltaE": -0.9475815476376432
          },
          "ratio": 4.2413558092155474,
          "brightAdvantage": -0.14933128078341262,
          "ordered": false
        },
        {
          "P": 100,
          "b": {
            "e": 0.0030614131420835375,
            "E": 111.53240922524813,
            "deltaE": -1.0214979463562772
          },
          "z": {
            "e": 0.001902692930912296,
            "E": 111.47316658259811,
            "deltaE": -1.0807405890063015
          },
          "d": {
            "e": 2.7918991880795145e-7,
            "E": 111.60619537573936,
            "deltaE": -0.9477117958650552
          },
          "ratio": 2.5192414846628677,
          "brightAdvantage": 0.07378615049123027,
          "ordered": false
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0006556968753465489,
            "E": 1124.0485228402988,
            "deltaE": -1.4905488757454837
          },
          "z": {
            "e": 0.0004116061217196469,
            "E": 1124.1649145538809,
            "deltaE": -1.374157162163098
          },
          "d": {
            "e": 2.7135906542991427e-9,
            "E": 1124.591348915573,
            "deltaE": -0.9477228004711041
          },
          "ratio": 1.7062599202287605,
          "brightAdvantage": 0.5428260752742062,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.0000065549350958457595,
            "E": 1125529.718934549,
            "deltaE": -9.352781495031692
          },
          "ratio": 1.0706308573510162
        },
        {
          "P": 1000000000,
          "b": {
            "e": 6.55496422860556e-8,
            "E": 1125538983.7413893,
            "deltaE": -87.97465465762421
          },
          "ratio": 1.0070627651387534
        }
      ]
    },
    {
      "p": {
        "g": 1.1211777962278573,
        "c": 0.7440891318023205,
        "b": 0.025671139740152282,
        "m": 3,
        "s": 0.43688746823463587,
        "A": 0.4,
        "M": 1.3,
        "K": 0.3141177951358259,
        "d0": 2.636878248490393,
        "j": 0.02954817669466138,
        "h": 2.062594434712082
      },
      "sign": -1,
      "k": 1.704036808914972,
      "v": 1.0968244120293924,
      "B": 0.016735431481692042,
      "bright": 1.8436178356911024,
      "dark": 3.6872356713822048,
      "partial": 0.9218089178455512,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.960527129777981,
          "brightCurv": 1.0764338036511558,
          "darkCurv": 0.7924061471383467,
          "partial": -1.3607349689510049
        },
        {
          "e": 0.0001,
          "forceRatio": 0.9867353892842701,
          "brightCurv": 1.0236460344706233,
          "darkCurv": 0.9326846802629132,
          "partial": -3.649546163398734
        },
        {
          "e": 0.00001,
          "forceRatio": 0.9957249707070625,
          "brightCurv": 1.0074234231610628,
          "darkCurv": 0.9785385670468083,
          "partial": -10.8867999037071
        },
        {
          "e": 0.000001,
          "forceRatio": 0.998640008317272,
          "brightCurv": 1.0023420280118722,
          "darkCurv": 0.993195602678043,
          "partial": -33.773209688499925
        }
      ],
      "bs": {
        "d": 1.8445152011198092,
        "shift": 0.0015291437215641096,
        "V": 1.0968243664432433,
        "F": -212.36480212302126,
        "P": 2321847777.799402,
        "Fdd": 307.5710055843139,
        "Fd": -3.366142087291024e-10
      },
      "ds": {
        "d": 3.688323441830546,
        "shift": 0.001853600883623322,
        "V": 1.0968243664432433,
        "F": -0.7673845845463968,
        "P": 2876.60872490298,
        "Fdd": -306.6813844026027,
        "Fd": 9.623778440825959e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.04120626672154324,
            "E": 9.798994129565102,
            "deltaE": -1.1692499907288232
          },
          "z": {
            "e": 0.025925243980414913,
            "E": 10.353164686087776,
            "deltaE": -0.6150794342061467
          },
          "d": {
            "e": 0.0009283188082871933,
            "E": 10.204470242024506,
            "deltaE": -0.7637738782694186
          },
          "ratio": 2.263239678734793,
          "brightAdvantage": 0.40547611245940374,
          "ordered": false
        },
        {
          "P": 100,
          "b": {
            "e": 0.008196682641651756,
            "E": 107.89771986021167,
            "deltaE": -1.7847213427275583
          },
          "z": {
            "e": 0.005159222133129468,
            "E": 108.68067259107653,
            "deltaE": -1.0017686118627225
          },
          "d": {
            "e": 0.000007913822134210863,
            "E": 108.91515248352579,
            "deltaE": -0.7672887194134341
          },
          "ratio": 1.603467852297177,
          "brightAdvantage": 1.0174326233141215,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0017542488020232947,
            "E": 1093.750984344903,
            "deltaE": -3.073427684489457
          },
          "z": {
            "e": 0.0011048426162241938,
            "E": 1095.0114147231648,
            "deltaE": -1.8129973062275857
          },
          "d": {
            "e": 7.79649051266976e-8,
            "E": 1096.05680104273,
            "deltaE": -0.7676109866622419
          },
          "ratio": 1.2816796996349338,
          "brightAdvantage": 2.30581669782714,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.000017534274454449505,
            "E": 1096799.7559802288,
            "deltaE": -24.656049163588733
          },
          "ratio": 1.0282056690532484
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.7534335964262867e-7,
            "E": 1096824171.5561752,
            "deltaE": -240.47321716861234
          },
          "ratio": 1.0028205391210034
        }
      ]
    },
    {
      "p": {
        "g": 1.1211777962278573,
        "c": 0.7440891318023205,
        "b": 0.025671139740152282,
        "m": 3,
        "s": 0.43688746823463587,
        "A": 0.4,
        "M": 1.3,
        "K": 0.3141177951358259,
        "d0": 2.636878248490393,
        "j": 0.02954817669466138,
        "h": 2.062594434712082
      },
      "sign": 1,
      "k": 1.704036808914972,
      "v": 1.0968244120293924,
      "B": 0.016735431481692042,
      "bright": 3.6872356713822048,
      "dark": 1.8436178356911024,
      "partial": 2.7654267535366532,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.8612855266273468,
          "brightCurv": 0.9766782025132037,
          "darkCurv": 0.8074553746332375,
          "partial": -1.7943883823489775
        },
        {
          "e": 0.0001,
          "forceRatio": 0.9553524388240168,
          "brightCurv": 0.9909566206734352,
          "darkCurv": 0.9385875867555684,
          "partial": -4.081076897280289
        },
        {
          "e": 0.00001,
          "forceRatio": 0.9858008103919965,
          "brightCurv": 0.9969657725842942,
          "darkCurv": 0.980525580259271,
          "partial": -11.317625118444347
        },
        {
          "e": 0.000001,
          "forceRatio": 0.9955017132712428,
          "brightCurv": 0.9990227967190952,
          "darkCurv": 0.9938361832403667,
          "partial": -34.203808237372975
        }
      ],
      "bs": {
        "d": 3.686558267959418,
        "shift": -0.0011543203669136487,
        "V": 1.0968243664432433,
        "F": -212.1951364223091,
        "P": 2321847699.6279693,
        "Fdd": 307.2482002474607,
        "Fd": -6.709438560292824e-10
      },
      "ds": {
        "d": 1.843136927085102,
        "shift": -0.0008194859663487955,
        "V": 1.0968243664432433,
        "F": -0.808001083313013,
        "P": 611.923149436688,
        "Fdd": -306.7446819499203,
        "Fd": -5.416140036462735e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.03932715292037798,
            "E": 9.938611395616796,
            "deltaE": -1.0296327246771273
          },
          "z": {
            "e": 0.02513088236786137,
            "E": 9.909736139616898,
            "deltaE": -1.0585079806770261
          },
          "d": {
            "e": 0.00006519818562239793,
            "E": 10.160444132346594,
            "deltaE": -0.8077999879473301
          },
          "ratio": 1.9929917943044433,
          "brightAdvantage": 0.22183273672979809,
          "ordered": false
        },
        {
          "P": 100,
          "b": {
            "e": 0.008096224382909804,
            "E": 108.05200963852617,
            "deltaE": -1.6304315644130607
          },
          "z": {
            "e": 0.0051159186481667535,
            "E": 108.24348682593191,
            "deltaE": -1.4389543770073243
          },
          "d": {
            "e": 5.000078285623697e-7,
            "E": 108.87440696036482,
            "deltaE": -0.8080342425744214
          },
          "ratio": 1.4648475010174304,
          "brightAdvantage": 0.8223973218386504,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0017490089049179253,
            "E": 1093.9130856443485,
            "deltaE": -2.911326385043869
          },
          "z": {
            "e": 0.0011025615563803144,
            "E": 1094.5776106128121,
            "deltaE": -2.2468014165802126
          },
          "d": {
            "e": 4.878058947580216e-9,
            "E": 1096.0163575245829,
            "deltaE": -0.8080545048094832
          },
          "ratio": 1.2140802744614192,
          "brightAdvantage": 2.103271880234388,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.000017533696604067164,
            "E": 1096799.9248583405,
            "deltaE": -24.487171051674007
          },
          "ratio": 1.0211631201477993
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.7534330129298633e-7,
            "E": 1096824171.725768,
            "deltaE": -240.30362434983817
          },
          "ratio": 1.0021133037625023
        }
      ]
    },
    {
      "p": {
        "g": 1.2284178155940024,
        "c": 0.821785325743258,
        "b": 0.010160144100664183,
        "m": 2,
        "s": 0.576652003196068,
        "A": 0.4,
        "M": 1.3,
        "K": 0.11989342635497452,
        "d0": 2.0496535154059528,
        "j": 0.09959468157961965,
        "h": 2.03892850605771
      },
      "sign": -1,
      "k": 3.490985832189621,
      "v": 0.9607154156086629,
      "B": 0.0005658905229398396,
      "bright": 0.8999156125532939,
      "dark": 1.7998312251065878,
      "partial": 0.44995780627664694,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": -1.3895331093076921,
          "brightCurv": 1.517370420567397,
          "darkCurv": -0.4041827871602144,
          "partial": -0.4335832059573616
        },
        {
          "e": 0.0001,
          "forceRatio": 0.25093231398084853,
          "brightCurv": 1.1678279385585215,
          "darkCurv": 0.5537628266502197,
          "partial": -0.5124240714465643
        },
        {
          "e": 0.00001,
          "forceRatio": 0.7639377280665891,
          "brightCurv": 1.053552507402728,
          "darkCurv": 0.858721394071669,
          "partial": -0.7574979243720645
        },
        {
          "e": 0.000001,
          "forceRatio": 0.925437442271648,
          "brightCurv": 1.0169848959251668,
          "darkCurv": 0.9553092239294289,
          "partial": -1.5314788052101493
        }
      ],
      "bs": {
        "d": 0.9095637109286376,
        "shift": 0.03368137473589673,
        "V": 0.960715363564113,
        "F": -7.756025832886566,
        "P": 68749046.12158112,
        "Fdd": 43.83882372229498,
        "Fd": 1.9291068742433026e-11
      },
      "ds": {
        "d": 1.8024547100490553,
        "shift": 0.009158548765117047,
        "V": 0.960715363564113,
        "F": -0.7645387255220549,
        "P": 1578.0411565970674,
        "Fdd": -43.001302751053224,
        "Fd": 2.8267235774315225e-11
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.004483812080835453,
            "E": 8.965046305906167,
            "deltaE": -0.6421078501804629
          },
          "z": {
            "e": 0.0026200691479749336,
            "E": 9.175373365661095,
            "deltaE": -0.43178079042553236
          },
          "d": {
            "e": 0.00002913116470798863,
            "E": 8.842574951283169,
            "deltaE": -0.7645792048034606
          },
          "ratio": 11.372432439450423,
          "brightAdvantage": -0.12247135462299852,
          "ordered": false
        },
        {
          "P": 100,
          "b": {
            "e": 0.0008084185660872846,
            "E": 95.35808523020434,
            "deltaE": -0.7134563306619638
          },
          "z": {
            "e": 0.0005006342115812505,
            "E": 95.5964215505851,
            "deltaE": -0.4751200102811879
          },
          "d": {
            "e": 1.955187070774649e-7,
            "E": 95.30685045778226,
            "deltaE": -0.7646911030840251
          },
          "ratio": 5.865154389021341,
          "brightAdvantage": -0.05123477242207741,
          "ordered": false
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0001690809924960088,
            "E": 959.8591869197315,
            "deltaE": -0.856228688931289
          },
          "z": {
            "e": 0.00010610201077206217,
            "E": 960.1510889350922,
            "deltaE": -0.5643266735707441
          },
          "d": {
            "e": 1.885386910940683e-9,
            "E": 959.95071551225,
            "deltaE": -0.7647000964128212
          },
          "ratio": 3.267145640810687,
          "brightAdvantage": 0.09152859251844347,
          "ordered": false
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.0000016786282609372997,
            "E": 960712.1990476351,
            "deltaE": -3.2165610277856787
          },
          "ratio": 1.2273559010792328
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.6785144213905046e-8,
            "E": 960715388.805424,
            "deltaE": -26.803238901560903
          },
          "ratio": 1.0227417776218604
        }
      ]
    },
    {
      "p": {
        "g": 1.2284178155940024,
        "c": 0.821785325743258,
        "b": 0.010160144100664183,
        "m": 2,
        "s": 0.576652003196068,
        "A": 0.4,
        "M": 1.3,
        "K": 0.11989342635497452,
        "d0": 2.0496535154059528,
        "j": 0.09959468157961965,
        "h": 2.03892850605771
      },
      "sign": 1,
      "k": 3.490985832189621,
      "v": 0.9607154156086629,
      "B": 0.0005658905229398396,
      "bright": 1.7998312251065878,
      "dark": 0.8999156125532939,
      "partial": 1.3498734188299408,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 2.39732043979336,
          "brightCurv": 1.7853995019588165,
          "darkCurv": 0.4720918358859071,
          "partial": -0.7634633582522086
        },
        {
          "e": 0.0001,
          "forceRatio": 1.4484405520460075,
          "brightCurv": 1.2461695424483652,
          "darkCurv": 0.8372818268594518,
          "partial": -0.8411100460004627
        },
        {
          "e": 0.00001,
          "forceRatio": 1.142623082976692,
          "brightCurv": 1.0776796229835721,
          "darkCurv": 0.9490246489345789,
          "partial": -1.0857758756118396
        },
        {
          "e": 0.000001,
          "forceRatio": 1.0451882660781668,
          "brightCurv": 1.0245498955092434,
          "darkCurv": 0.9839302847552601,
          "partial": -1.8596246263134006
        }
      ],
      "bs": {
        "d": 1.7991045366314182,
        "shift": -0.002536859171232363,
        "V": 0.960715363564113,
        "F": -7.905227999509266,
        "P": 68768327.30789316,
        "Fdd": 43.95567204614499,
        "Fd": 1.253122605682222e-12
      },
      "ds": {
        "d": 0.8942769932467818,
        "shift": -0.019684340112144625,
        "V": 0.960715363564113,
        "F": -0.6441648004391607,
        "P": 6700.354232715356,
        "Fdd": -43.38971629895915,
        "Fd": 2.5162927297373017e-11
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.004227779093850063,
            "E": 8.810959420502014,
            "deltaE": -0.7961947355846152
          },
          "z": {
            "e": 0.0024464622268178557,
            "E": 8.844574092137924,
            "deltaE": -0.7625800639487054
          },
          "d": {
            "e": 0.0000016552794066584848,
            "E": 8.962303140235502,
            "deltaE": -0.6448510158511273
          },
          "ratio": 14.101479738236085,
          "brightAdvantage": 0.1513437197334877,
          "ordered": true
        },
        {
          "P": 100,
          "b": {
            "e": 0.0008002851475942025,
            "E": 95.20575809968365,
            "deltaE": -0.8657834611826444
          },
          "z": {
            "e": 0.0004926946634365457,
            "E": 95.26703940721055,
            "deltaE": -0.8045021536557302
          },
          "d": {
            "e": 1.2116771011724676e-8,
            "E": 95.42668391100239,
            "deltaE": -0.6448576498638965
          },
          "ratio": 7.117399410537172,
          "brightAdvantage": 0.220925811318736,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0001687555693818896,
            "E": 959.7074926790035,
            "deltaE": -1.0079229296594021
          },
          "z": {
            "e": 0.00010571569406894099,
            "E": 959.8223859133724,
            "deltaE": -0.8930296952905796
          },
          "d": {
            "e": 1.177379699638354e-10,
            "E": 960.0705573993237,
            "deltaE": -0.6448582093391481
          },
          "ratio": 3.8459713491031047,
          "brightAdvantage": 0.36306472032015336,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.000001678599724365596,
            "E": 960712.0477828224,
            "deltaE": -3.367825840510842
          },
          "ratio": 1.2850746133685758
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.6785141402090368e-8,
            "E": 960715388.654199,
            "deltaE": -26.95446390812421
          },
          "ratio": 1.028512129951348
        }
      ]
    },
    {
      "p": {
        "g": 1.276396071864292,
        "c": 0.6609672453254462,
        "b": 0.011508347567869351,
        "m": 3,
        "s": 0.4839194987202063,
        "A": 0.4,
        "M": 1.3,
        "K": 0.3476474597118795,
        "d0": 1.4615205267444253,
        "j": 0.09707660840824248,
        "h": 1.4580627237446606
      },
      "sign": -1,
      "k": 2.0338612659168196,
      "v": 1.0137303320444506,
      "B": 0.00971243736640913,
      "bright": 1.5446445174192511,
      "dark": 3.0892890348385023,
      "partial": 0.7723222587096256,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 1.3126474094552742,
          "brightCurv": 1.1293135228179956,
          "darkCurv": 0.725537661271981,
          "partial": -1.1444492761854095
        },
        {
          "e": 0.0001,
          "forceRatio": 1.0981798318850535,
          "brightCurv": 1.0403542872368048,
          "darkCurv": 0.9114146539901102,
          "partial": -2.4731192211151445
        },
        {
          "e": 0.00001,
          "forceRatio": 1.0309773166800413,
          "brightCurv": 1.0127055904940527,
          "darkCurv": 0.9717991114887536,
          "partial": -6.673332674949696
        },
        {
          "e": 0.000001,
          "forceRatio": 1.0097888676789932,
          "brightCurv": 1.0040122491759418,
          "darkCurv": 0.991063043099649,
          "partial": -19.955515159299754
        }
      ],
      "bs": {
        "d": 1.5452390474836857,
        "shift": 0.001209191669476464,
        "V": 1.0137302827216677,
        "F": -123.58209066933159,
        "P": 1245404770.2624643,
        "Fdd": 254.42001531151843,
        "Fd": -6.362632920531297e-10
      },
      "ds": {
        "d": 3.0923326419339743,
        "shift": 0.006190274580150143,
        "V": 1.0137302827216677,
        "F": -0.34696851025314346,
        "P": 12449.484333656,
        "Fdd": -253.37541929990815,
        "Fd": 5.277528414282529e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.027371910456527888,
            "E": 9.060458006324989,
            "deltaE": -1.076845314119519
          },
          "z": {
            "e": 0.01709045168761048,
            "E": 9.383734922905791,
            "deltaE": -0.7535683975387143
          },
          "d": {
            "e": 0.0003378259456146256,
            "E": 9.790601023293089,
            "deltaE": -0.3467022971514187
          },
          "ratio": 2.91817094440118,
          "brightAdvantage": 0.7301430169680998,
          "ordered": true
        },
        {
          "P": 100,
          "b": {
            "e": 0.0054247319107534045,
            "E": 99.85512339710895,
            "deltaE": -1.5179098073361061
          },
          "z": {
            "e": 0.0034084666414671743,
            "E": 100.3432774153606,
            "deltaE": -1.029755789084461
          },
          "d": {
            "e": 0.000002763319680024936,
            "E": 101.02497460832619,
            "deltaE": -0.3480585961188756
          },
          "ratio": 1.9092818322693246,
          "brightAdvantage": 1.1698512112172352,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0011588623543733602,
            "E": 1011.2908981481503,
            "deltaE": -2.439433896300232
          },
          "z": {
            "e": 0.0007295669975739589,
            "E": 1012.1209372586346,
            "deltaE": -1.609394785816046
          },
          "d": {
            "e": 2.711279675430504e-8,
            "E": 1013.3821519436266,
            "deltaE": -0.3481801008241811
          },
          "ratio": 1.4242288992040997,
          "brightAdvantage": 2.091253795476291,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.00001157556630924626,
            "E": 1013712.4756921675,
            "deltaE": -17.856352283094942
          },
          "ratio": 1.0425178150768366
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.1575518615834732e-7,
            "E": 1013730160.0350713,
            "deltaE": -172.00937936146948
          },
          "ratio": 1.0042523775385601
        }
      ]
    },
    {
      "p": {
        "g": 1.276396071864292,
        "c": 0.6609672453254462,
        "b": 0.011508347567869351,
        "m": 3,
        "s": 0.4839194987202063,
        "A": 0.4,
        "M": 1.3,
        "K": 0.3476474597118795,
        "d0": 1.4615205267444253,
        "j": 0.09707660840824248,
        "h": 1.4580627237446606
      },
      "sign": 1,
      "k": 2.0338612659168196,
      "v": 1.0137303320444506,
      "B": 0.00971243736640913,
      "bright": 3.0892890348385023,
      "dark": 1.5446445174192511,
      "partial": 2.3169667761288766,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.49791256656864186,
          "brightCurv": 1.0327170100642793,
          "darkCurv": 0.7533630712495022,
          "partial": -1.2475627703638499
        },
        {
          "e": 0.0001,
          "forceRatio": 0.8405380526229338,
          "brightCurv": 1.008553293225206,
          "darkCurv": 0.9214683158042787,
          "partial": -2.5744537679199184
        },
        {
          "e": 0.00001,
          "forceRatio": 0.949503832391378,
          "brightCurv": 1.0025170463679838,
          "darkCurv": 0.9751105453372033,
          "partial": -6.774074716834878
        },
        {
          "e": 0.000001,
          "forceRatio": 0.9840246897527805,
          "brightCurv": 1.0007769070231585,
          "darkCurv": 0.9921236520326893,
          "partial": -20.056066719859523
        }
      ],
      "bs": {
        "d": 3.0867804432000083,
        "shift": -0.005102127365535611,
        "V": 1.0137302827216677,
        "F": -123.04395346533765,
        "P": 1245396728.3726447,
        "Fdd": 254.15699790306624,
        "Fd": 7.0227235138276e-10
      },
      "ds": {
        "d": 1.544601840609168,
        "shift": -0.00008679871098108132,
        "V": 1.0137302827216677,
        "F": -0.8101817705919383,
        "P": 133.71532148746726,
        "Fdd": -253.4647619681213,
        "Fd": 5.815007225740132e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.0263238598549532,
            "E": 9.58261284176822,
            "deltaE": -0.5546904786762865
          },
          "z": {
            "e": 0.016548802447146474,
            "E": 9.274099809439338,
            "deltaE": -0.8632035110051686
          },
          "d": {
            "e": 0.00002240992359327922,
            "E": 9.327204443720305,
            "deltaE": -0.8100988767242021
          },
          "ratio": 1.5031700623897262,
          "brightAdvantage": -0.2554083980479156,
          "ordered": false
        },
        {
          "P": 100,
          "b": {
            "e": 0.005372854863957352,
            "E": 100.38578527780551,
            "deltaE": -0.9872479266395552
          },
          "z": {
            "e": 0.0033800459002187827,
            "E": 100.23815692588704,
            "deltaE": -1.1348762785580144
          },
          "d": {
            "e": 1.736320234556647e-7,
            "E": 100.56284676202476,
            "deltaE": -0.8101864424203108
          },
          "ratio": 1.2417961338470265,
          "brightAdvantage": 0.1770614842192515,
          "ordered": false
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0011562622171118575,
            "E": 1011.825835940809,
            "deltaE": -1.9044961036414072
          },
          "z": {
            "e": 0.0007281004703421649,
            "E": 1012.0181926070125,
            "deltaE": -1.7121394374383094
          },
          "d": {
            "e": 1.6954454828003926e-9,
            "E": 1012.920137985684,
            "deltaE": -0.8101940587666102
          },
          "ratio": 1.1119130521804745,
          "brightAdvantage": 1.0943020448750076,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.000011575288529660227,
            "E": 1013713.0142100584,
            "deltaE": -17.31783439212309
          },
          "ratio": 1.0110772114095767
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.1575515819720253e-7,
            "E": 1013730160.5739602,
            "deltaE": -171.47049032690498
          },
          "ratio": 1.0011061503025813
        }
      ]
    },
    {
      "p": {
        "g": 1.0585798959713428,
        "c": 0.9358187360689044,
        "b": 0.016964027805952357,
        "m": 2,
        "s": 0.3599956303136423,
        "A": 0.4,
        "M": 1.3,
        "K": 0.08975126361474395,
        "d0": 2.132477604039013,
        "j": 0.05023995937779546,
        "h": 1.893117395695299
      },
      "sign": -1,
      "k": 2.8508841995512038,
      "v": 1.073083575630696,
      "B": 0.01317930054560408,
      "bright": 1.1019713301874392,
      "dark": 2.2039426603748784,
      "partial": 0.5509856650937196,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.7868683798073591,
          "brightCurv": 0.9067549492410002,
          "darkCurv": 0.7408937383054215,
          "partial": -1.4000716394836275
        },
        {
          "e": 0.0001,
          "forceRatio": 0.9290398382501222,
          "brightCurv": 0.968064751819858,
          "darkCurv": 0.9106864336372475,
          "partial": -3.2011940804613803
        },
        {
          "e": 0.00001,
          "forceRatio": 0.977177316530608,
          "brightCurv": 0.9896384309495474,
          "darkCurv": 0.9709430927117786,
          "partial": -8.900116491286566
        },
        {
          "e": 0.000001,
          "forceRatio": 0.9927436026802453,
          "brightCurv": 0.9966965043582192,
          "darkCurv": 0.990727437066833,
          "partial": -26.923209649225356
        }
      ],
      "bs": {
        "d": 1.1025494224684624,
        "shift": 0.0016480741498516541,
        "V": 1.0730835290360017,
        "F": -167.39341765648751,
        "P": 1788897959.5986502,
        "Fdd": 676.7463603882912,
        "Fd": -6.154881049269534e-10
      },
      "ds": {
        "d": 2.2043878582086194,
        "shift": 0.001269207469886565,
        "V": 1.0730835290360017,
        "F": -1.070002706104435,
        "P": 3915.6857784975073,
        "Fdd": -675.4640655782556,
        "Fd": 1.0307520531549486e-9
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.03442993501351898,
            "E": 9.617073065676996,
            "deltaE": -1.1137626906299634
          },
          "z": {
            "e": 0.02130411655114079,
            "E": 9.889677654025364,
            "deltaE": -0.8411581022815967
          },
          "d": {
            "e": 0.006313288251149594,
            "E": 9.69683368716354,
            "deltaE": -1.0340020691434195
          },
          "ratio": 2.50963764526428,
          "brightAdvantage": 0.07976062148654428,
          "ordered": false
        },
        {
          "P": 100,
          "b": {
            "e": 0.006879182561198796,
            "E": 105.66762562516874,
            "deltaE": -1.6407319379008438
          },
          "z": {
            "e": 0.004310592476448777,
            "E": 106.13891482767798,
            "deltaE": -1.1694427353916168
          },
          "d": {
            "e": 0.0000950199341487811,
            "E": 106.24258503407374,
            "deltaE": -1.0657725289958497
          },
          "ratio": 1.7160212176403797,
          "brightAdvantage": 0.5749594089050021,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0014738090261406254,
            "E": 1070.336688182401,
            "deltaE": -2.7468874482946903
          },
          "z": {
            "e": 0.0009272075414115117,
            "E": 1071.2193326021666,
            "deltaE": -1.8642430285294527
          },
          "d": {
            "e": 0.0000010166653813800923,
            "E": 1072.013683459506,
            "deltaE": -1.0698921711899698
          },
          "ratio": 1.333498565719531,
          "brightAdvantage": 1.6769952771048793,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.000014736259481994479,
            "E": 1073062.2895585217,
            "deltaE": -21.28607217418526
          },
          "ratio": 1.033349463652043
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.4736371572770413e-7,
            "E": 1073083368.9527872,
            "deltaE": -206.67790887479293
          },
          "ratio": 1.0033345021891888
        }
      ]
    },
    {
      "p": {
        "g": 1.0585798959713428,
        "c": 0.9358187360689044,
        "b": 0.016964027805952357,
        "m": 2,
        "s": 0.3599956303136423,
        "A": 0.4,
        "M": 1.3,
        "K": 0.08975126361474395,
        "d0": 2.132477604039013,
        "j": 0.05023995937779546,
        "h": 1.893117395695299
      },
      "sign": 1,
      "k": 2.8508841995512038,
      "v": 1.073083575630696,
      "B": 0.01317930054560408,
      "bright": 2.2039426603748784,
      "dark": 1.1019713301874392,
      "partial": 1.652956995281159,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.8450525194115723,
          "brightCurv": 0.7947227648963004,
          "darkCurv": 0.8540603266634295,
          "partial": -1.5981135196931913
        },
        {
          "e": 0.0001,
          "forceRatio": 0.9474392787347763,
          "brightCurv": 0.9277086664629421,
          "darkCurv": 0.9514012490410523,
          "partial": -3.3918735702126748
        },
        {
          "e": 0.00001,
          "forceRatio": 0.9829957304910304,
          "brightCurv": 0.9763259953708666,
          "darkCurv": 0.9843689686917905,
          "partial": -9.088236033523668
        },
        {
          "e": 0.000001,
          "forceRatio": 0.9945835467287106,
          "brightCurv": 0.9924296603494024,
          "darkCurv": 0.9950301540803386,
          "partial": -27.11049474453832
        }
      ],
      "bs": {
        "d": 2.204127233749963,
        "shift": 0.0005261973186868282,
        "V": 1.0730835290360017,
        "F": -167.33101743576796,
        "P": 1788896653.6734443,
        "Fdd": 675.8289773140864,
        "Fd": -1.3955087085903983e-10
      },
      "ds": {
        "d": 1.102031547703125,
        "shift": 0.00017167316400503485,
        "V": 1.0730835290360017,
        "F": -0.9107730649051938,
        "P": 814.0373988879352,
        "Fdd": -676.3900973557966,
        "Fd": -1.1863603988082616e-9
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.030616466177230198,
            "E": 9.59927676067131,
            "deltaE": -1.13155899563565
          },
          "z": {
            "e": 0.01961002974558743,
            "E": 9.666694676573181,
            "deltaE": -1.0641410797337791
          },
          "d": {
            "e": 0.0007404210584591964,
            "E": 9.823190641036678,
            "deltaE": -0.9076451152702816
          },
          "ratio": 2.5497379982071626,
          "brightAdvantage": 0.22391388036536775,
          "ordered": true
        },
        {
          "P": 100,
          "b": {
            "e": 0.0066211591122339805,
            "E": 105.68404894204596,
            "deltaE": -1.624308621023626
          },
          "z": {
            "e": 0.004193285614305986,
            "E": 105.93134956916512,
            "deltaE": -1.377007993904471
          },
          "d": {
            "e": 0.000006490396564883191,
            "E": 106.39780908743049,
            "deltaE": -0.9105484756391174
          },
          "ratio": 1.6988442738786862,
          "brightAdvantage": 0.7137601453845264,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0014584540738854454,
            "E": 1070.3750225650333,
            "deltaE": -2.7085530656627124
          },
          "z": {
            "e": 0.0009203010728210007,
            "E": 1071.0216814018645,
            "deltaE": -2.061894228831595
          },
          "d": {
            "e": 6.41388602392441e-8,
            "E": 1072.1727565912051,
            "deltaE": -0.9108190394909192
          },
          "ratio": 1.3148888318954455,
          "brightAdvantage": 1.7977340261718382,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.000014734362069997385,
            "E": 1073062.3493965843,
            "deltaE": -21.22623411163732
          },
          "ratio": 1.030444576863447
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.4736352187614812e-7,
            "E": 1073083369.0150379,
            "deltaE": -206.61565798792498
          },
          "ratio": 1.0030323002609491
        }
      ]
    },
    {
      "p": {
        "g": 1.0343912086915223,
        "c": 0.7069067001342774,
        "b": 0.03384534773300402,
        "m": 3,
        "s": 0.4167176896939054,
        "A": 0.4,
        "M": 1.3,
        "K": 0.244459995534271,
        "d0": 0.8924693578854204,
        "j": 0.021202806998044253,
        "h": 1.4695626833476125
      },
      "sign": -1,
      "k": 1.5841882127867102,
      "v": 1.0673458160030131,
      "B": 0.020420179691305926,
      "bright": 1.9830930619433706,
      "dark": 3.9661861238867413,
      "partial": 0.9915465309716853,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 1.3166711884054914,
          "brightCurv": 1.0303705840001876,
          "darkCurv": 0.8209888134198475,
          "partial": -1.994188993979277
        },
        {
          "e": 0.0001,
          "forceRatio": 1.099310578468114,
          "brightCurv": 1.009071684353486,
          "darkCurv": 0.9416981501780102,
          "partial": -4.786773721316849
        },
        {
          "e": 0.00001,
          "forceRatio": 1.0313192952009647,
          "brightCurv": 1.002813795766315,
          "darkCurv": 0.9813862212142855,
          "partial": -13.617474401146394
        },
        {
          "e": 0.000001,
          "forceRatio": 1.0098954034290535,
          "brightCurv": 1.0008842536911595,
          "darkCurv": 0.9940958398827165,
          "partial": -41.542927579978944
        }
      ],
      "bs": {
        "d": 1.9824878113269335,
        "shift": -0.000958830892341584,
        "V": 1.0673457691578385,
        "F": -258.8674133110373,
        "P": 2756922627.9269,
        "Fdd": 324.20829538614504,
        "Fd": 8.841398724257488e-10
      },
      "ds": {
        "d": 3.9687431532118698,
        "shift": 0.004050815716618476,
        "V": 1.0673457691578385,
        "F": 0.23885624328562255,
        "P": 12372.066280345467,
        "Fdd": -323.5095376517192,
        "Fd": 6.938676300194402e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.04578755864212979,
            "E": 9.531457709980128,
            "deltaE": -1.1420004500500052
          },
          "z": {
            "e": 0.028898474745241733,
            "E": 9.609225898016716,
            "deltaE": -1.064232262013417
          },
          "d": {
            "e": 0.0012926886107933904,
            "E": 10.91681660907594,
            "deltaE": 0.2433584490458088
          },
          "ratio": 1.9183611301549448,
          "brightAdvantage": 1.385358899095813,
          "ordered": true
        },
        {
          "P": 100,
          "b": {
            "e": 0.009176241135197508,
            "E": 104.88559366404445,
            "deltaE": -1.8489879362568624
          },
          "z": {
            "e": 0.005779952979208129,
            "E": 105.22560654622897,
            "deltaE": -1.5089750540723275
          },
          "d": {
            "e": 0.000011454944157232213,
            "E": 106.97281383857823,
            "deltaE": 0.23823223827691095
          },
          "ratio": 1.4416665946335019,
          "brightAdvantage": 2.0872201745337833,
          "ordered": true
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0019664071798992646,
            "E": 1064.012747290984,
            "deltaE": -3.3330687120292453
          },
          "z": {
            "e": 0.00123866736545029,
            "E": 1064.9023525927073,
            "deltaE": -2.4434634103058057
          },
          "d": {
            "e": 1.1328335209995352e-7,
            "E": 1067.5835679733577,
            "deltaE": 0.23775197034444398
          },
          "ratio": 1.206262123617488,
          "brightAdvantage": 3.5708206823737783,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.00001966135794239416,
            "E": 1067317.614303892,
            "deltaE": -28.20169912142547
          },
          "ratio": 1.0206402691026686
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.9661490404055015e-7,
            "E": 1067345539.118966,
            "deltaE": -276.88404711852763
          },
          "ratio": 1.0020637662451803
        }
      ]
    },
    {
      "p": {
        "g": 1.0343912086915223,
        "c": 0.7069067001342774,
        "b": 0.03384534773300402,
        "m": 3,
        "s": 0.4167176896939054,
        "A": 0.4,
        "M": 1.3,
        "K": 0.244459995534271,
        "d0": 0.8924693578854204,
        "j": 0.021202806998044253,
        "h": 1.4695626833476125
      },
      "sign": 1,
      "k": 1.5841882127867102,
      "v": 1.0673458160030131,
      "B": 0.020420179691305926,
      "bright": 3.9661861238867413,
      "dark": 1.9830930619433706,
      "partial": 2.974639592915056,
      "fixed": [
        {
          "e": 0.001,
          "forceRatio": 0.5043389099689352,
          "brightCurv": 0.9464500479976511,
          "darkCurv": 0.8519960498783602,
          "partial": -1.4833289376328629
        },
        {
          "e": 0.0001,
          "forceRatio": 0.8424285567947509,
          "brightCurv": 0.9813724761102637,
          "darkCurv": 0.9526647039138461,
          "partial": -4.273523488259165
        },
        {
          "e": 0.00001,
          "forceRatio": 0.9500860673573074,
          "brightCurv": 0.9939323446720659,
          "darkCurv": 0.9849763423541325,
          "partial": -13.103429531465457
        },
        {
          "e": 0.000001,
          "forceRatio": 0.9842072012617173,
          "brightCurv": 0.9980632724759418,
          "darkCurv": 0.9952435556471957,
          "partial": -41.02862739087473
        }
      ],
      "bs": {
        "d": 3.9640160121178303,
        "shift": -0.0034378654847385557,
        "V": 1.0673457691578385,
        "F": -257.73938483073476,
        "P": 2756914317.166949,
        "Fdd": 323.91713295491337,
        "Fd": 9.991859561964134e-10
      },
      "ds": {
        "d": 1.9840909803864162,
        "shift": 0.0015808906347951966,
        "V": 1.0673457691578385,
        "F": -0.7315392287384659,
        "P": 1989.3876642354237,
        "Fdd": -323.6298052572191,
        "Fd": -5.445837114592678e-10
      },
      "mom": [
        {
          "P": 10,
          "b": {
            "e": 0.043546917497072846,
            "E": 10.62195542746669,
            "deltaE": -0.051502732563444065
          },
          "z": {
            "e": 0.02801679929122643,
            "E": 10.108491387164818,
            "deltaE": -0.5649667728653129
          },
          "d": {
            "e": 0.00009332631756943956,
            "E": 9.942113379013024,
            "deltaE": -0.7313447810171071
          },
          "ratio": 0.08651558783724665,
          "brightAdvantage": -0.6798420484536649,
          "ordered": false
        },
        {
          "P": 100,
          "b": {
            "e": 0.009051618402097797,
            "E": 105.9944852663301,
            "deltaE": -0.7400963339712094
          },
          "z": {
            "e": 0.005730569250547668,
            "E": 105.7321068260206,
            "deltaE": -1.0024747742807312
          },
          "d": {
            "e": 7.258369377343575e-7,
            "E": 106.00288981584062,
            "deltaE": -0.7316917844606997
          },
          "ratio": 0.5770573947913461,
          "brightAdvantage": 0.008404549510515835,
          "ordered": false
        },
        {
          "P": 1000,
          "b": {
            "e": 0.0019598031622368914,
            "E": 1065.1316820063223,
            "deltaE": -2.214133996690739
          },
          "z": {
            "e": 0.001236040313135743,
            "E": 1065.4128369964883,
            "deltaE": -1.932979006524869
          },
          "d": {
            "e": 7.0898999244522824e-9,
            "E": 1066.614093974017,
            "deltaE": -0.7317220289963562
          },
          "ratio": 0.8013114062673462,
          "brightAdvantage": 1.4824119676945884,
          "ordered": true
        }
      ],
      "high": [
        {
          "P": 1000000,
          "b": {
            "e": 0.00001966062112040951,
            "E": 1067318.7420686584,
            "deltaE": -27.073934354553426
          },
          "ratio": 0.9798256312970223
        },
        {
          "P": 1000000000,
          "b": {
            "e": 1.966148295547597e-7,
            "E": 1067345540.2476678,
            "deltaE": -275.75534532476104
          },
          "ratio": 0.997978911295248
        }
      ]
    }
  ]
}
```
