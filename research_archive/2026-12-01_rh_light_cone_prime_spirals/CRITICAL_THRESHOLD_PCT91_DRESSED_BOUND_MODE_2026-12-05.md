# PCT91 — dressed high-mode preparation and recoil sidebands
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite model and locked eigenstate construction; P1/G1 OPEN. Manager handoff: read this note, independently audit the controls. No claim of novelty or RH proof.

Preflight: AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board, directory index, PCT56 and PCT90 64ab27db1fced0c9a38dd06a92f364471ae85b94. PCT56 dressed traveling source differs from this contact/lead high-frequency bound eigenmode. Latest CI summary 8a50c85b run 47523078585 PASS predates this note. Full auxiliary archives and registry not exhaustively inspected; no Cathedral changes.

Hypothesis: nonlinear contact recoil converts bound high-frequency energy into propagating sub-band waves even without the contact-quench artifact of PCT90. Keep same positive reciprocal ring/contact/lead Hamiltonian and fixed contact angle initially zero. Narrow lead impedance 0.25; angular frequency edge 2 sqrt(k/mu). Use a bright high eigenstate of the *coupled locked* system plus a sine dark mode. For lambda above all bare squared frequencies and lead edge squared, r+1/r=2-lambda mu/k, |r|<1, x_j=y r^(j+1). Let F=K(y-U), q_j=F sqrt(2)/(w_j²-lambda) for cosine coordinates. The receiver equation gives F=(lambda-.8-k(1-r))y. Thus solve (lambda-.8-k(1-r)) [1/K+sum_j 2/(w_j²-lambda)]=1. The dark sine mode at w_d is exactly uncoupled when locked. Both prepared at rest; J=0 and equal energy between mobile/locked cases. Finite free lead endpoint changes the eigenstate only exponentially, checked by acceleration residual. No arithmetic frequencies or zeta inputs. Dimensionless units with inverse time unit fixing angular frequencies.

Perturbation prediction: torque at leading order is proportional to bright force times dark displacement, with sum/difference harmonics. Angle is O(A²) at fixed finite time; multiplying by dark coordinate produces O(A³) source with possible sideband |2w_d-w_b|, so normalized radiated energy can scale as A^4 at fixed time (not guaranteed dominance, secular effects or other frequencies). Initial angle is not nonlinearly dressed; integrating torque produces a transient, so not all flux is stationary sideband conversion. Test independent lead edges, two cuts, power-law/random dispersion, dark-only, locked and timestep controls. Energy and J checks, bond-current local continuity checks, late Hann-window velocity spectrum. Spectral peak is velocity power not spectral flux. Same-impedance changes in edge also change dressed eigenfrequency; each prediction recomputed. Chosen materials/preparation, finite duration and modes, no external empirical validation. No universal arithmetic threshold. No independent CI replay. No substantial discovery notification; next step assess spectral peak vs independently predicted mixing frequencies across a randomized ensemble rather than further parameter tuning, or abandon mechanism if non-discriminating.

## Executed JavaScript (V8)
```javascript
function experiment(){
 const L=360,K=.7,n=4,T=240,cuts=[12,32],sq=x=>x*x;
 const base=[1,2,3,4].map(j=>Math.sqrt(.6*j*j+.04*j**4));
 const power=[1,2,3,4].map(j=>.8*j**1.5);
 let seed=912026;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const random=base.map(w=>w*(.85+.3*rand()));
 function run(w,A,mobile,edge,dt=.02,dark=2,bright=true){
  let k=.25*edge/2,mu=.25/(edge/2),N=Math.round(T/dt),q=new Float64Array(8),p=new Float64Array(8),x=new Float64Array(L),v=new Float64Array(L),aq=new Float64Array(8),ax=new Float64Array(L),b=new Float64Array(8),theta=0,om=0,y=0,z=0,at=0,ay=0;
  const rOf=l=>{let h=2-l*mu/k;return 2/(h-Math.sqrt(h*h-4))};
  const root=l=>{let S=w.reduce((a,wi)=>a+2/(wi*wi-l),0);return (l-.8-k*(1-rOf(l)))*(1/K+S)-1};
  let lo=Math.max(...w.map(sq),edge*edge)+1e-8,hi=lo+20;
  if(!(root(lo)<0&&root(hi)>0))throw Error("bracket");
  for(let j=0;j<80;j++){let m=(lo+hi)/2;if(root(m)>0)hi=m;else lo=m}
  let l=(lo+hi)/2,wb=Math.sqrt(l),r=rOf(l),F=l-.8-k*(1-r),norm=1+mu*r*r/(1-r*r);
  for(let j=0;j<n;j++){q[j]=F*Math.SQRT2/(w[j]*w[j]-l);norm+=q[j]*q[j]}
  let a=bright?A/(wb*Math.sqrt(norm)):0;y=a;for(let j=0;j<n;j++)q[j]*=a;
  for(let j=0;j<L;j++)x[j]=a*r**(j+1);
  q[n+dark]=A/w[dark];let E0=0;
  function accel(){let U=0,d=0;for(let j=0;j<n;j++){let t=(j+1)*theta;b[j]=Math.SQRT2*Math.cos(t);b[j+n]=Math.SQRT2*Math.sin(t);U+=q[j]*b[j]+q[j+n]*b[j+n];d+=(j+1)*(-q[j]*b[j+n]+q[j+n]*b[j]);}let f=K*(y-U);for(let i=0;i<8;i++)aq[i]=-sq(w[i%4])*q[i]+f*b[i];at=mobile?f*d:0;ay=-.8*y-f+k*(x[0]-y);ax[0]=k*(y-2*x[0]+x[1])/mu;for(let i=1;i<L-1;i++)ax[i]=k*(x[i-1]-2*x[i]+x[i+1])/mu;ax[L-1]=k*(x[L-2]-x[L-1])/mu;}
  function ledger(){let E=(om*om+z*z+.8*y*y)/2,U=0,J=om,far=[0,0];for(let j=0;j<n;j++)J+=(j+1)*(q[j]*p[j+n]-q[j+n]*p[j]);for(let i=0;i<8;i++){E+=(p[i]**2+sq(w[i%4])*q[i]**2)/2;U+=q[i]*b[i]}E+=K*(y-U)**2/2+k*(x[0]-y)**2/2;for(let j=0;j<L;j++){let ek=mu*v[j]**2/2,h=j?k*(x[j]-x[j-1])**2/2:0;E+=ek+h;for(let c=0;c<2;c++){if(j>=cuts[c])far[c]+=ek;if(j>cuts[c])far[c]+=h;if(j===cuts[c])far[c]+=h/2}}return{E,J,far}}
  accel();let res=0;for(let j=0;j<n;j++)res=Math.max(res,Math.abs(aq[j]+l*q[j]));res=Math.max(res,Math.abs(ay+l*y));for(let j=0;j<L;j++)res=Math.max(res,Math.abs(ax[j]+l*x[j]));
  let init=ledger();E0=init.E;let err=0,je=0,tail=0,thmax=0,flux=[0,0],samples=[],steps=Math.round(.08/dt);
  for(let t=0;t<N;t++){let old=cuts.map(c=>x[c-1]-x[c]);for(let i=0;i<8;i++){p[i]+=.5*dt*aq[i];q[i]+=dt*p[i]}for(let i=0;i<L;i++){v[i]+=.5*dt*ax[i];x[i]+=dt*v[i]}for(let c=0;c<2;c++){let j=cuts[c];flux[c]+=dt*k*(old[c]+x[j-1]-x[j])/2*(v[j-1]+v[j])/2/E0;}if(t%steps===0&&t*dt>=T/2)samples.push(v[cuts[1]]);
   om+=.5*dt*at;theta+=dt*om;z+=.5*dt*ay;y+=dt*z;accel();for(let i=0;i<8;i++)p[i]+=.5*dt*aq[i];for(let i=0;i<L;i++)v[i]+=.5*dt*ax[i];om+=.5*dt*at;z+=.5*dt*ay;
   if(t%32===0||t===N-1){let h=ledger();err=Math.max(err,Math.abs(h.E/E0-1));je=Math.max(je,Math.abs(h.J));tail=Math.max(tail,(mu*v[L-1]**2+k*(x[L-1]-x[L-2])**2)/(2*E0));thmax=Math.max(thmax,Math.abs(theta))}
  }
  let end=ledger(),continuity=Math.max(...flux.map((f,i)=>Math.abs(f-(end.far[i]-init.far[i])/E0)));
  let prediction=Math.abs(2*w[dark]-wb),span=samples.length*.08,peaks=[];
  for(let j=1;j<=Math.ceil(edge*span/(2*Math.PI));j++){let f=2*Math.PI*j/span,re=0,im=0;for(let i=0;i<samples.length;i++){let a=samples[i]*(.5-.5*Math.cos(2*Math.PI*i/(samples.length-1))),t=f*i*.08;re+=a*Math.cos(t);im+=a*Math.sin(t)}peaks.push({f,power:(re*re+im*im)/samples.length**2});}
  peaks.sort((a,b)=>b.power-a.power);
  if(res>1e-10||err>.004||(mobile&&je>1e-9)||tail>1e-8||continuity>1e-5||(!mobile&&Math.abs(flux[1])>1e-12))throw Error(JSON.stringify({res,err,je,tail,continuity,flux}));
  return {w,A,mobile,edge,dt,dark,bright,wb,prediction,E0,res,err,je,tail,thmax,flux,continuity,peaks:peaks.slice(0,4)};
 }
 const rows=[];function add(name,w,A,m,e,dt=.02,dark=2,bright=true){rows.push({name,...run(w,A,m,e,dt,dark,bright)})}
 for(let A of [.12,.06,.03])for(let m of [true,false])add("base",base,A,m,1.6);
 for(let e of [1.0,1.3,1.9])for(let m of [true,false])add("edge",base,.06,m,e);
 for(let [name,w] of [["power",power],["random",random]])for(let m of [true,false])add(name,w,.06,m,1.6);
 add("refine",base,.06,true,1.6,.01);add("dark-only",base,.06,true,1.6,.02,2,false);
 return {base,power,random,rows};
}
console.log(JSON.stringify(experiment(),null,2));
```
## Receipt
```json
{
  "base": [
    0.8,
    1.7435595774162693,
    2.939387691339814,
    4.454211490264018
  ],
  "power": [
    0.8,
    2.2627416997969525,
    4.156921938165306,
    6.4
  ],
  "random": [
    0.846549890395254,
    1.7282303617468904,
    2.997872144434291,
    4.5290452964831385
  ],
  "rows": [
    {
      "name": "base",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.12,
      "mobile": true,
      "edge": 1.6,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.6676851776213955,
      "prediction": 1.2110902050582322,
      "E0": 0.014399999999999996,
      "res": 2.7755575615628914e-17,
      "err": 0.0015176795668995213,
      "je": 1.9020971863542568e-17,
      "tail": 7.009453893613152e-261,
      "thmax": 0.0024721445203068773,
      "flux": [
        0.00002635574527230633,
        0.0000218400545864083
      ],
      "continuity": 1.9434420986943416e-9,
      "peaks": [
        {
          "f": 1.2042771838760873,
          "power": 1.2896977341538829e-9
        },
        {
          "f": 1.2566370614359172,
          "power": 4.6313573148990435e-10
        },
        {
          "f": 1.1519173063162573,
          "power": 2.2311760706477987e-10
        },
        {
          "f": 1.3089969389957472,
          "power": 1.1937032922779652e-12
        }
      ]
    },
    {
      "name": "base",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.12,
      "mobile": false,
      "edge": 1.6,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.6676851776213955,
      "prediction": 1.2110902050582322,
      "E0": 0.014399999999999996,
      "res": 2.7755575615628914e-17,
      "err": 0.0015208294544181156,
      "je": 0.002122348882412712,
      "tail": 8.359865468280868e-287,
      "thmax": 0,
      "flux": [
        2.6616916515579943e-31,
        1.7639942607943666e-31
      ],
      "continuity": 1.6388741385939972e-35,
      "peaks": [
        {
          "f": 0.9948376736367678,
          "power": 2.2074650727618574e-36
        },
        {
          "f": 1.0471975511965976,
          "power": 1.909685200952375e-36
        },
        {
          "f": 1.1519173063162573,
          "power": 1.6364496798333867e-36
        },
        {
          "f": 1.2042771838760873,
          "power": 1.1109306453383948e-36
        }
      ]
    },
    {
      "name": "base",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.06,
      "mobile": true,
      "edge": 1.6,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.6676851776213955,
      "prediction": 1.2110902050582322,
      "E0": 0.003599999999999999,
      "res": 1.3877787807814457e-17,
      "err": 0.0015207355940061174,
      "je": 3.239106929859648e-18,
      "tail": 4.3759649210518935e-262,
      "thmax": 0.0005512167715893065,
      "flux": [
        0.0000016546101451018816,
        0.000001371131255695393
      ],
      "continuity": 1.2201685706206667e-10,
      "peaks": [
        {
          "f": 1.2042771838760873,
          "power": 2.025446225422075e-11
        },
        {
          "f": 1.2566370614359172,
          "power": 7.236403307343595e-12
        },
        {
          "f": 1.1519173063162573,
          "power": 3.525622194336191e-12
        },
        {
          "f": 1.3089969389957472,
          "power": 1.864974188611444e-14
        }
      ]
    },
    {
      "name": "base",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.06,
      "mobile": false,
      "edge": 1.6,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.6676851776213955,
      "prediction": 1.2110902050582322,
      "E0": 0.003599999999999999,
      "res": 1.3877787807814457e-17,
      "err": 0.0015208294544181156,
      "je": 0.000530587220603178,
      "tail": 8.359865468280868e-287,
      "thmax": 0,
      "flux": [
        2.6616916515579943e-31,
        1.7639942607943666e-31
      ],
      "continuity": 1.6388741385939972e-35,
      "peaks": [
        {
          "f": 0.9948376736367678,
          "power": 5.5186626819046435e-37
        },
        {
          "f": 1.0471975511965976,
          "power": 4.774213002380937e-37
        },
        {
          "f": 1.1519173063162573,
          "power": 4.091124199583467e-37
        },
        {
          "f": 1.2042771838760873,
          "power": 2.777326613345987e-37
        }
      ]
    },
    {
      "name": "base",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.03,
      "mobile": true,
      "edge": 1.6,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.6676851776213955,
      "prediction": 1.2110902050582322,
      "E0": 0.0008999999999999998,
      "res": 6.938893903907228e-18,
      "err": 0.0015209463257479516,
      "je": 2.093018412665376e-18,
      "tail": 2.7341982204923348e-263,
      "thmax": 0.0001331044897662136,
      "flux": [
        1.0352540272473565e-7,
        8.578937159207983e-8
      ],
      "continuity": 7.634462943241711e-12,
      "peaks": [
        {
          "f": 1.2042771838760873,
          "power": 3.168675765404952e-13
        },
        {
          "f": 1.2566370614359172,
          "power": 1.1306585534954322e-13
        },
        {
          "f": 1.1519173063162573,
          "power": 5.523999534655194e-14
        },
        {
          "f": 1.3089969389957472,
          "power": 2.9143436898194565e-16
        }
      ]
    },
    {
      "name": "base",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.03,
      "mobile": false,
      "edge": 1.6,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.6676851776213955,
      "prediction": 1.2110902050582322,
      "E0": 0.0008999999999999998,
      "res": 6.938893903907228e-18,
      "err": 0.0015208294544181156,
      "je": 0.0001326468051507945,
      "tail": 8.359865468280868e-287,
      "thmax": 0,
      "flux": [
        2.6616916515579943e-31,
        1.7639942607943666e-31
      ],
      "continuity": 1.6388741385939972e-35,
      "peaks": [
        {
          "f": 0.9948376736367678,
          "power": 1.3796656704761609e-37
        },
        {
          "f": 1.0471975511965976,
          "power": 1.1935532505952343e-37
        },
        {
          "f": 1.1519173063162573,
          "power": 1.0227810498958667e-37
        },
        {
          "f": 1.2042771838760873,
          "power": 6.943316533364968e-38
        }
      ]
    },
    {
      "name": "edge",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.06,
      "mobile": true,
      "edge": 1,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.667649436302558,
      "prediction": 1.21112594637707,
      "E0": 0.0035999999999999995,
      "res": 3.469446951953614e-17,
      "err": 0.0015209741070463245,
      "je": 3.7354152973914645e-18,
      "tail": 0,
      "thmax": 0.0005511609783997117,
      "flux": [
        3.651112939824679e-10,
        1.994622055886323e-10
      ],
      "continuity": 1.615421482036248e-14,
      "peaks": [
        {
          "f": 0.9424777960769379,
          "power": 5.476168145312558e-15
        },
        {
          "f": 0.8901179185171081,
          "power": 4.565261445561512e-15
        },
        {
          "f": 0.9948376736367678,
          "power": 7.70632597255293e-16
        },
        {
          "f": 0.8377580409572781,
          "power": 2.5292017857619185e-16
        }
      ]
    },
    {
      "name": "edge",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.06,
      "mobile": false,
      "edge": 1,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.667649436302558,
      "prediction": 1.21112594637707,
      "E0": 0.0035999999999999995,
      "res": 3.469446951953614e-17,
      "err": 0.0015207079594513617,
      "je": 0.000530653139266103,
      "tail": 0,
      "thmax": 0,
      "flux": [
        7.091278726404528e-32,
        3.337980019236862e-32
      ],
      "continuity": 2.8040172494012352e-36,
      "peaks": [
        {
          "f": 0.8901179185171081,
          "power": 6.413858119385984e-37
        },
        {
          "f": 0.9424777960769379,
          "power": 2.976842796301773e-37
        },
        {
          "f": 0.8377580409572781,
          "power": 1.7875868765398789e-37
        },
        {
          "f": 0.7330382858376184,
          "power": 2.815973832286922e-38
        }
      ]
    },
    {
      "name": "edge",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.06,
      "mobile": true,
      "edge": 1.3,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.66766701250638,
      "prediction": 1.211108370173248,
      "E0": 0.003599999999999999,
      "res": 5.551115123125783e-17,
      "err": 0.0015208691212136305,
      "je": 4.5248500042324724e-18,
      "tail": 0,
      "thmax": 0.0005511754892519419,
      "flux": [
        7.163622705625383e-7,
        4.0566195565338046e-7
      ],
      "continuity": 5.1774295424637637e-11,
      "peaks": [
        {
          "f": 1.2042771838760873,
          "power": 1.599401313683591e-11
        },
        {
          "f": 1.2566370614359172,
          "power": 8.168796345291157e-12
        },
        {
          "f": 1.1519173063162573,
          "power": 2.7915296410626513e-12
        },
        {
          "f": 1.3089969389957472,
          "power": 3.6967354771669717e-13
        }
      ]
    },
    {
      "name": "edge",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.06,
      "mobile": false,
      "edge": 1.3,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.66766701250638,
      "prediction": 1.211108370173248,
      "E0": 0.003599999999999999,
      "res": 5.551115123125783e-17,
      "err": 0.001520780385561138,
      "je": 0.0005306252469046677,
      "tail": 0,
      "thmax": 0,
      "flux": [
        1.7791863810604297e-31,
        1.0762568482861656e-31
      ],
      "continuity": 9.100211335339554e-36,
      "peaks": [
        {
          "f": 0.8901179185171081,
          "power": 9.874521445237559e-37
        },
        {
          "f": 0.9948376736367678,
          "power": 9.076737516939247e-37
        },
        {
          "f": 1.0471975511965976,
          "power": 8.814542768892493e-37
        },
        {
          "f": 0.8377580409572781,
          "power": 4.575968756571538e-37
        }
      ]
    },
    {
      "name": "edge",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.06,
      "mobile": true,
      "edge": 1.9,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.667704108242226,
      "prediction": 1.2110712744374013,
      "E0": 0.0036,
      "res": 5.551115123125783e-17,
      "err": 0.0015205674390873503,
      "je": 5.471938718381187e-18,
      "tail": 1.02360935911358e-174,
      "thmax": 0.0005512875177838057,
      "flux": [
        0.0000020907136295955657,
        0.0000018333168899111945
      ],
      "continuity": 1.538625383421045e-10,
      "peaks": [
        {
          "f": 1.2042771838760873,
          "power": 2.128259878704248e-11
        },
        {
          "f": 1.2566370614359172,
          "power": 7.381041805304585e-12
        },
        {
          "f": 1.1519173063162573,
          "power": 3.732578033146473e-12
        },
        {
          "f": 1.3089969389957472,
          "power": 6.148907164725735e-15
        }
      ]
    },
    {
      "name": "edge",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.06,
      "mobile": false,
      "edge": 1.9,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.667704108242226,
      "prediction": 1.2110712744374013,
      "E0": 0.0036,
      "res": 5.551115123125783e-17,
      "err": 0.0015208526995771354,
      "je": 0.000530537620524066,
      "tail": 2.0361483239293115e-197,
      "thmax": 0,
      "flux": [
        3.0702551635997478e-31,
        2.4393156226209423e-31
      ],
      "continuity": 2.0802322861455988e-35,
      "peaks": [
        {
          "f": 1.2566370614359172,
          "power": 6.8931572426957095e-37
        },
        {
          "f": 1.3089969389957472,
          "power": 6.198939716629071e-37
        },
        {
          "f": 0.9424777960769379,
          "power": 4.117689940190992e-37
        },
        {
          "f": 1.2042771838760873,
          "power": 3.6031066602718694e-37
        }
      ]
    },
    {
      "name": "power",
      "w": [
        0.8,
        2.2627416997969525,
        4.156921938165306,
        6.4
      ],
      "A": 0.06,
      "mobile": true,
      "edge": 1.6,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 6.52635839231209,
      "prediction": 1.7874854840185224,
      "E0": 0.003599999999999999,
      "res": 5.551115123125783e-17,
      "err": 0.0029772685648867814,
      "je": 1.2236449714272436e-18,
      "tail": 2.899945363105175e-263,
      "thmax": 0.00012505649108557551,
      "flux": [
        3.295569686421861e-10,
        3.2597847920284444e-10
      ],
      "continuity": 3.5682523727139026e-14,
      "peaks": [
        {
          "f": 1.4660765716752369,
          "power": 3.326221849430964e-15
        },
        {
          "f": 1.5184364492350668,
          "power": 3.2983096926633563e-15
        },
        {
          "f": 1.5707963267948963,
          "power": 2.149454784336554e-15
        },
        {
          "f": 1.413716694115407,
          "power": 6.159104859351827e-16
        }
      ]
    },
    {
      "name": "power",
      "w": [
        0.8,
        2.2627416997969525,
        4.156921938165306,
        6.4
      ],
      "A": 0.06,
      "mobile": false,
      "edge": 1.6,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 6.52635839231209,
      "prediction": 1.7874854840185224,
      "E0": 0.003599999999999999,
      "res": 5.551115123125783e-17,
      "err": 0.002978183732139761,
      "je": 0.00016632521554356145,
      "tail": 1.3755473033949276e-285,
      "thmax": 0,
      "flux": [
        5.09535844862603e-32,
        4.279550438720348e-32
      ],
      "continuity": 3.981068305741934e-36,
      "peaks": [
        {
          "f": 1.4660765716752369,
          "power": 8.825920510632635e-37
        },
        {
          "f": 1.413716694115407,
          "power": 4.1457602011277655e-37
        },
        {
          "f": 1.5184364492350668,
          "power": 3.5021806143547796e-37
        },
        {
          "f": 0.8901179185171081,
          "power": 2.059925434641968e-37
        }
      ]
    },
    {
      "name": "random",
      "w": [
        0.846549890395254,
        1.7282303617468904,
        2.997872144434291,
        4.5290452964831385
      ],
      "A": 0.06,
      "mobile": true,
      "edge": 1.6,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.736920198441982,
      "prediction": 1.2588240904265993,
      "E0": 0.0036,
      "res": 2.0816681711721685e-17,
      "err": 0.0015643281701362977,
      "je": 3.1721383874673548e-18,
      "tail": 3.946241317228949e-262,
      "thmax": 0.0005191589978941354,
      "flux": [
        0.00000254501015125584,
        0.000002059728828836293
      ],
      "continuity": 2.0143034128472943e-10,
      "peaks": [
        {
          "f": 1.2566370614359172,
          "power": 3.3160694659395554e-11
        },
        {
          "f": 1.2042771838760873,
          "power": 8.06197732011937e-12
        },
        {
          "f": 1.3089969389957472,
          "power": 7.817199140179848e-12
        },
        {
          "f": 1.3613568165555772,
          "power": 3.0265255888957745e-14
        }
      ]
    },
    {
      "name": "random",
      "w": [
        0.846549890395254,
        1.7282303617468904,
        2.997872144434291,
        4.5290452964831385
      ],
      "A": 0.06,
      "mobile": false,
      "edge": 1.6,
      "dt": 0.02,
      "dark": 2,
      "bright": true,
      "wb": 4.736920198441982,
      "prediction": 1.2588240904265993,
      "E0": 0.0036,
      "res": 2.0816681711721685e-17,
      "err": 0.0015623033736464897,
      "je": 0.0005044924574058914,
      "tail": 1.5557639518432542e-285,
      "thmax": 0,
      "flux": [
        2.7262285370897574e-31,
        2.4720330138499596e-31
      ],
      "continuity": 1.7649503204917538e-35,
      "peaks": [
        {
          "f": 1.3089969389957472,
          "power": 3.221515331397222e-36
        },
        {
          "f": 1.2566370614359172,
          "power": 1.884003138756142e-36
        },
        {
          "f": 0.9948376736367678,
          "power": 5.472482818625164e-37
        },
        {
          "f": 0.9424777960769379,
          "power": 5.283945042189027e-37
        }
      ]
    },
    {
      "name": "refine",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.06,
      "mobile": true,
      "edge": 1.6,
      "dt": 0.01,
      "dark": 2,
      "bright": true,
      "wb": 4.6676851776213955,
      "prediction": 1.2110902050582322,
      "E0": 0.003599999999999999,
      "res": 1.3877787807814457e-17,
      "err": 0.000379521947780459,
      "je": 1.0724707661660324e-17,
      "tail": 4.83361757323709e-262,
      "thmax": 0.0005489231634177032,
      "flux": [
        0.0000016738779782885912,
        0.0000013865585556916813
      ],
      "continuity": 3.0845513534664154e-11,
      "peaks": [
        {
          "f": 1.2042771838760873,
          "power": 2.041726837538848e-11
        },
        {
          "f": 1.2566370614359172,
          "power": 7.580454358729875e-12
        },
        {
          "f": 1.1519173063162573,
          "power": 3.4191180911450976e-12
        },
        {
          "f": 1.3089969389957472,
          "power": 2.2721150066213852e-14
        }
      ]
    },
    {
      "name": "dark-only",
      "w": [
        0.8,
        1.7435595774162693,
        2.939387691339814,
        4.454211490264018
      ],
      "A": 0.06,
      "mobile": true,
      "edge": 1.6,
      "dt": 0.02,
      "dark": 2,
      "bright": false,
      "wb": 4.6676851776213955,
      "prediction": 1.2110902050582322,
      "E0": 0.0017999999999999997,
      "res": 0,
      "err": 0.0008639999977737567,
      "je": 0,
      "tail": 0,
      "thmax": 0,
      "flux": [
        0,
        0
      ],
      "continuity": 0,
      "peaks": [
        {
          "f": 0.05235987755982988,
          "power": 0
        },
        {
          "f": 0.10471975511965977,
          "power": 0
        },
        {
          "f": 0.15707963267948966,
          "power": 0
        },
        {
          "f": 0.20943951023931953,
          "power": 0
        }
      ]
    }
  ]
}
```
