# SC97 — two distinct acoustic-gap crossovers, with temporal readout
2026-12-05. Spiral Computation lane. Scoped analytic result and executed finite linear-model certificate; PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. No notification-worthy fundamental discovery. Manager handoff via this file only. Root AGENTS read; BOARD e38a22a8060c3759a411c57680936269db817cd2 M95 tail read; SC96 defb07254b8af6728594a454d627f80ec0def128 actual model and derivation read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd excerpts read. Recovered conversation search returned 1 Dec cone/spiral definitions, nonunique golden tunnel reduction and prior prime resonator encoding (not independent emergence), and separate acoustic inertia work. Full transcripts and raw historical receipts remain incomplete; no historical numerical claims imported. CI verdict not independently read; no old gate, workflow or registry edits.

## Independently specified physical model
Continue SC96 Hamiltonian with additional mean(m q²/2), m=mechanical gap angular frequency squared, not a mass. All equations in fixed dimensionless reference units. Real mechanical q,p and two complex wave fields a,b, positive Laplacian L; i a'=JL a+gqb, i b'=JL b+gqa, q'=p, p'=-(m+KL)q-2g Re(a*b). H, A, D conserved as before. No external pump, prime labels, or fitted frequency constants. For linearization at a=1,b=q=p=0 and nonzero spatial mode d=2J(1-cos k), c=K/J, x=Re b and Q=sqrt(d/2)q satisfy symmetric oscillator matrix diagonals d²,m+cd and off-diagonal g sqrt(2d). Linear energy E=(x'^2+Q'^2+d²x²+(m+cd)Q²+2g sqrt(2d)xQ)/2 conserved, though indefinite in unstable sector. Zero mode excluded as in SC96; no assertion of full nonlinear stability. Let l denote squared growth, g>0 without loss by symmetry, then
(l+d²)(l+m+cd)=2g²d,
F=cl+cd²+l²/d+ld+md+ml/d=2g².
Unstable band 0<d<D=4g²/(m+sqrt(m²+8cg²)). For sufficiently weak coupling D<4J. At maximum l, F_l>0, F_dd=2c+2l(l+m)/d³>0; unique maximum by same strictly increasing minimum argument as SC96. Stationarity: 2cd+l+m=l(l+m)/d².

## Primary crossover: gap-squared m=h g, h>0 fixed
Rescale d=g x, l=g² y. Exact equation (y+x²)(h+cx+g y)=2x. On unstable interval x between 0 and positive root of x(h+cx)=2, l/g² is uniformly bounded by 2/c. The limiting graph y=2x/(h+cx)-x² is approached uniformly: difference from this graph bounded by (2/c) times g(2/c)/h using denominators >=h. Unique strictly concave maximum x_h(h+c x_h)²=h (second derivative -4hc/(h+cx)^3-2). Uniform convergence and uniqueness yield d*/g→x_h, l*/g²→y_h. As h→0, x_h~(h/c²)^(1/3), y_h→2/c; as h→infinity, x_h~1/h, y_h~1/h² (from x_h h=(1+cx_h/h)^(-2) and substitution). These are sequential limits, not a uniform assertion for arbitrary h(g). At fixed h, physical spatial k*~sqrt(g x_h/J) and temporal exponential growth sqrt(l*)~g sqrt(y_h), not a temporal oscillation. The gapped SC95 k~g and growth~g² are recovered separately for fixed positive m by d=g² x/m, l=g⁴ y/m² with limiting y=2x-x². Neither scale is an arithmetic constant.

## Secondary crossover: m=mu g², mu>=0 fixed
Here leading growth remains acoustic. l<=2g²/c; test d=g^(4/3) in exact F and bound all other terms by o(g²), giving l*/g²→2/c. Stationarity yields d³<=l(l+m)/(2c)=O(g⁴); divide d²(2cd+l+m)=l(l+m) by g⁴; the term d²(l+m)/g⁴=O(g^(2/3)) vanishes. Therefore
x_mu=[(4/c²+2mu/c)/(2c)]^(1/3),
d*/g^(4/3)→x_mu,
l*=2g²/c - (3 x_mu²) g^(8/3)+o(g^(8/3)).
The last coefficient follows from F: leading subtracted terms divided by g^(8/3) are c x_mu²+(4/c²+2mu/c)/x_mu=3c x_mu², then divide by c. md and ld are smaller. The mu=0 limit agrees with SC96. Thus the gap begins changing the selected wavelength coefficient at m~g², but changes leading growth at m~g. This separates two experimentally measurable crossovers without numerical fitting. Gap angular frequency itself is sqrt(m); all comparisons refer to dimensionless calibrated units, or restore reference frequency before comparing with dimensional g. Laboratory prediction conditional on the model: vary calibrated gap independently at fixed density and dispersion, measure fastest spatial sideband and growth from time records, independently measure stable normal-mode oscillation frequency using zero crossings. A generic log-spaced spatial ladder is not predicted; material and gap determine the scales. Stable frequencies are not growth rates.

## Executed local certificate
Actual JavaScript finite oscillator integration, not a nonlinear trajectory experiment or CI run. Ring N=64, J=1, odd spatial modes only, c=.5,1.5; g=.08,.16; m=0,g²,g,1; power 0,2 and golden/non-golden/seeded random phase quadrature controls; dt=.02,.01 to T=30. Linear mode independence means phase and power controls merely change initial amplitudes; this is an intentional null test, not evidence against nonlinear golden effects. For each mode choose the larger real spatial quadrature to avoid zero denominators; the other obeys identical linear equations. No zeta input. Stable high eigenmode projection uses predicted eigenvector for readout, but temporal frequency estimated from actual zero crossings, not assigned; unstable rate estimated from acosh of endpoint projection ratio with zero initial velocities. Relative energy error normalized by each initial quadratic energy; coarse/fine final-state discrepancies normalized by initial coordinate. No saturated spectrum or laboratory evidence. All final assertions succeeded. Counts are individual independent mode integrations, not full nonlinear ring simulations. Numerical optimizer is checked at decreasing couplings against analytic limits; no claim of uniform limit in variable h or mu. Exact outputs:
```json
{
  "primary": [
    [
      0.5,
      0.1,
      0.001,
      1.0052062530970998,
      0.9926728327883928
    ],
    [
      0.5,
      0.1,
      0.00001,
      1.0000533053936642,
      0.9999256241817752
    ],
    [
      0.5,
      1,
      0.001,
      0.9997909072191365,
      0.9992944285875375
    ],
    [
      0.5,
      1,
      0.00001,
      0.9999979075258097,
      0.9999929359253444
    ],
    [
      0.5,
      10,
      0.001,
      0.9999990291768694,
      0.9999980391281656
    ],
    [
      0.5,
      10,
      0.00001,
      0.9999999902917407,
      0.9999999803912148
    ],
    [
      1.5,
      0.1,
      0.001,
      1.0024308049579191,
      0.9980714044546942
    ],
    [
      1.5,
      0.1,
      0.00001,
      1.000024476364989,
      0.9999806283884448
    ],
    [
      1.5,
      1,
      0.001,
      0.9999500102350218,
      0.999688737741377
    ],
    [
      1.5,
      1,
      0.00001,
      0.999999500053415,
      0.9999968857399664
    ],
    [
      1.5,
      10,
      0.001,
      0.9999990829659178,
      0.9999981124575749
    ],
    [
      1.5,
      10,
      0.00001,
      0.9999999908296339,
      0.9999999811245146
    ]
  ],
  "secondary": [
    [
      0.5,
      0,
      0.001,
      0.9645842647654183,
      0.9499150194609894
    ],
    [
      0.5,
      0,
      0.000001,
      0.9996297771215665,
      0.9994711657195049
    ],
    [
      0.5,
      1,
      0.001,
      0.9624280790822007,
      0.94891365427253
    ],
    [
      0.5,
      1,
      0.000001,
      0.9996072181081234,
      0.9994599876498693
    ],
    [
      0.5,
      10,
      0.001,
      0.9433466084762199,
      0.9345802027644208
    ],
    [
      0.5,
      10,
      0.000001,
      0.9994078153081947,
      0.9993034469583661
    ],
    [
      1.5,
      0,
      0.001,
      0.987840077899654,
      0.9826886296535957
    ],
    [
      1.5,
      0,
      0.000001,
      0.9998765544470286,
      0.9998236553859392
    ],
    [
      1.5,
      1,
      0.001,
      0.9855851116584766,
      0.9813452070732184
    ],
    [
      1.5,
      1,
      0.000001,
      0.9998536594857848,
      0.9998097660428464
    ],
    [
      1.5,
      10,
      0.001,
      0.9685399945196387,
      0.9663157720650051
    ],
    [
      1.5,
      10,
      0.000001,
      0.9996802813579511,
      0.9996543921046879
    ]
  ],
  "count": 3072,
  "omegaError": 3.0036823139845126e-8,
  "growthError": 1.7863488466218769e-13,
  "energyError": 0.00000539625000604623,
  "refinement": 0.0001457396299935354,
  "controlSpread": 1.6609977282477928e-15,
  "rows": [
    {
      "c": 0.5,
      "g": 0.08,
      "m": 0,
      "peak": 0.11155236473823153,
      "unstable": 12,
      "stableMeasured": 90
    },
    {
      "c": 0.5,
      "g": 0.08,
      "m": 0.0064,
      "peak": 0.10420477472834808,
      "unstable": 12,
      "stableMeasured": 90
    },
    {
      "c": 0.5,
      "g": 0.08,
      "m": 0.08,
      "peak": 0.037916818716290754,
      "unstable": 12,
      "stableMeasured": 96
    },
    {
      "c": 0.5,
      "g": 0.08,
      "m": 1,
      "peak": 0.005470756375146244,
      "unstable": 6,
      "stableMeasured": 96
    },
    {
      "c": 0.5,
      "g": 0.16,
      "m": 0,
      "peak": 0.20860125086813364,
      "unstable": 18,
      "stableMeasured": 96
    },
    {
      "c": 0.5,
      "g": 0.16,
      "m": 0.0256,
      "peak": 0.18730993562890108,
      "unstable": 18,
      "stableMeasured": 96
    },
    {
      "c": 0.5,
      "g": 0.16,
      "m": 0.16,
      "peak": 0.1139826562451875,
      "unstable": 12,
      "stableMeasured": 96
    },
    {
      "c": 0.5,
      "g": 0.16,
      "m": 1,
      "peak": 0.019944408177675024,
      "unstable": 6,
      "stableMeasured": 96
    },
    {
      "c": 1.5,
      "g": 0.08,
      "m": 0,
      "peak": 0.07714217793466203,
      "unstable": 12,
      "stableMeasured": 90
    },
    {
      "c": 1.5,
      "g": 0.08,
      "m": 0.0064,
      "peak": 0.06875712105707252,
      "unstable": 12,
      "stableMeasured": 96
    },
    {
      "c": 1.5,
      "g": 0.08,
      "m": 0.08,
      "peak": 0.03458514918456344,
      "unstable": 6,
      "stableMeasured": 96
    },
    {
      "c": 1.5,
      "g": 0.08,
      "m": 1,
      "peak": 0.005363276075738828,
      "unstable": 6,
      "stableMeasured": 96
    },
    {
      "c": 1.5,
      "g": 0.16,
      "m": 0,
      "peak": 0.14761488663001462,
      "unstable": 12,
      "stableMeasured": 96
    },
    {
      "c": 1.5,
      "g": 0.16,
      "m": 0.0256,
      "peak": 0.1344994446322504,
      "unstable": 12,
      "stableMeasured": 96
    },
    {
      "c": 1.5,
      "g": 0.16,
      "m": 0.16,
      "peak": 0.08630339918112068,
      "unstable": 12,
      "stableMeasured": 96
    },
    {
      "c": 1.5,
      "g": 0.16,
      "m": 1,
      "peak": 0.01982742291862607,
      "unstable": 6,
      "stableMeasured": 96
    }
  ]
}
```
Executable replay (JavaScript, no dependencies):
```javascript
function experiment(){
 const bis=(f,a,b)=>{for(let i=0;i<100;i++){let x=(a+b)/2;if(f(x)>0)b=x;else a=x;}return (a+b)/2;};
 const eig=(d,c,g,m)=>{let a=d*d,b=m+c*d,r=Math.hypot(a-b,Math.sqrt(8*d)*g);return [2*(2*g*g*d-a*b)/(a+b+r),(a+b+r)/2];};
 function opt(c,g,m){const D=4*g*g/(m+Math.sqrt(m*m+8*c*g*g)); const d=bis(d=>{let l=eig(d,c,g,m)[0];return 2*c*d+l+m-l*(l+m)/(d*d)},D*1e-13,D);return [d,eig(d,c,g,m)[0]];}
 const primary=[],secondary=[];
 for(const c of [.5,1.5])for(const h of [.1,1,10]){
  const x=bis(x=>x*(h+c*x)**2-h,0,Math.max(10,2/h)),y=2*x/(h+c*x)-x*x;
  for(const g of [1e-3,1e-5]){const [d,l]=opt(c,g,h*g);primary.push([c,h,g,d/(g*x),l/(g*g*y)]);}
 }
 for(const c of [.5,1.5])for(const mu of [0,1,10]){
  const x=Math.cbrt((4/(c*c)+2*mu/c)/(2*c));
  for(const g of [1e-3,1e-6]){const [d,l]=opt(c,g,mu*g*g);secondary.push([c,mu,g,d/(g**(4/3)*x),(2*g*g/c-l)/(g**(8/3)*3*x*x)]);}
 }
 let seed=970512;const random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32;};
 const rows=[];let count=0,omegaError=0,growthError=0,energyError=0,refinement=0,controlSpread=0;
 function trajectory(d,c,g,m,dt,amp,phase){
   const a=d*d,b=m+c*d,z=g*Math.sqrt(2*d),[l,hi]=eig(d,c,g,m);
   const angle=.5*Math.atan2(2*z,a-b), C=Math.cos(angle),S=Math.sin(angle);
   // high eigenvector (C,S), low (-S,C). Integrate real spatial quadrature.
   const X0=amp*Math.cos(phase),Y0=0;
   let x=X0,q=Y0,v=0,w=0;
   const energy=()=>.5*(v*v+w*w+a*x*x+b*q*q+2*z*x*q),E=energy();
   let maxE=0,prev=C*x+S*q,cross=[],T=30,step=Math.round(T/dt);
   const rhs=(x,q,v,w)=>[v,w,-a*x-z*q,-z*x-b*q];
   for(let i=1;i<=step;i++){
    const k=rhs(x,q,v,w),j=rhs(x+dt*k[0]/2,q+dt*k[1]/2,v+dt*k[2]/2,w+dt*k[3]/2),p=rhs(x+dt*j[0]/2,q+dt*j[1]/2,v+dt*j[2]/2,w+dt*j[3]/2),r=rhs(x+dt*p[0],q+dt*p[1],v+dt*p[2],w+dt*p[3]);
    x+=dt*(k[0]+2*j[0]+2*p[0]+r[0])/6;q+=dt*(k[1]+2*j[1]+2*p[1]+r[1])/6;v+=dt*(k[2]+2*j[2]+2*p[2]+r[2])/6;w+=dt*(k[3]+2*j[3]+2*p[3]+r[3])/6;
    const u=C*x+S*q;if(u*prev<0)cross.push((i-1+Math.abs(prev)/(Math.abs(prev)+Math.abs(u)))*dt);prev=u;
    maxE=Math.max(maxE,Math.abs(energy()-E)/E);
   }
   const omega=cross.length>=2?Math.PI*(cross.length-1)/(cross.at(-1)-cross[0]):null;
   const growth=l>0?Math.acosh(Math.max(1,(-S*x+C*q)/(-S*X0)))/T:null;
   return {omega,growth,energy:maxE,ref:[x/X0,q/X0,v/X0,w/X0],omegaTrue:Math.sqrt(hi),growthTrue:l>0?Math.sqrt(l):null};
 }
 for(const c of [.5,1.5])for(const g of [.08,.16])for(const m of [0,g*g,g,1]){
   let peaks=[],unstable=0,stableMeasured=0;
   for(const power of [0,2])for(const kind of ["golden","nongolden","random"]){
    let maxGrowth=0;
    for(let j=1;j<=31;j+=2){
     const d=2*(1-Math.cos(2*Math.PI*j/64)),phase=kind==="golden"?2*Math.PI*j*j/((1+Math.sqrt(5))/2)**2:kind==="nongolden"?2*Math.PI*Math.sqrt(2)*j*j:2*Math.PI*random();
     const amp=1e-5/(1+j)**(power/2);
     // both quadratures encode the same travelling phase; use the larger real quadrature for conditioning.
     const theta=Math.abs(Math.cos(phase))>=Math.abs(Math.sin(phase))?phase:phase-Math.PI/2;
     const a=trajectory(d,c,g,m,.02,amp,theta),b=trajectory(d,c,g,m,.01,amp,theta);count+=2;
     energyError=Math.max(energyError,a.energy,b.energy);
     refinement=Math.max(refinement,...a.ref.map((v,i)=>Math.abs(v-b.ref[i])));
     if(b.omega!==null){stableMeasured++;omegaError=Math.max(omegaError,Math.abs(b.omega/b.omegaTrue-1));}
     if(b.growth!==null){unstable++;maxGrowth=Math.max(maxGrowth,b.growth);growthError=Math.max(growthError,Math.abs(b.growth/b.growthTrue-1));}
    }
    peaks.push(maxGrowth);
   }
   controlSpread=Math.max(controlSpread,Math.max(...peaks)-Math.min(...peaks));rows.push({c,g,m,peak:peaks[0],unstable,stableMeasured});
 }
 const result={primary,secondary,count,omegaError,growthError,energyError,refinement,controlSpread,rows};
 if(Math.max(...primary.filter(r=>r[2]===1e-5).flatMap(r=>r.slice(3).map(x=>Math.abs(x-1))))>.002)throw Error("primary");
 if(Math.max(...secondary.filter(r=>r[2]===1e-6).flatMap(r=>r.slice(3).map(x=>Math.abs(x-1))))>.003)throw Error("secondary");
 if(omegaError>1e-4||growthError>1e-5||energyError>2e-4||refinement>1e-3||controlSpread>1e-9)throw Error(JSON.stringify(result));
 return result;
}
console.log(JSON.stringify(experiment(),null,2));
```
Decision: continue SC96 with two singular scales, instead of changing Hamiltonian families or recasting RH. Scope: finite linearized ring, selected couplings and fixed reference units, no matched nonlinear energy preparations, no independent audit, no literature priority claim. Next: manager's broadband branch-mixing handoff, use independently measured nonlinear temporal spectra under matched conserved energy and action, rather than another gap scan. No claim of arithmetic-specific physical law or broad falsification.
