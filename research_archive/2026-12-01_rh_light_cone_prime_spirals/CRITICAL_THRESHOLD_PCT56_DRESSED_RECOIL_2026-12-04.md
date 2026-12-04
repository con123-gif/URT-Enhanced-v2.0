# PCT56 — autonomous recoil and dressed threshold

2026-12-04. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped variational identity and numerical test). P1/G1 OPEN. No fundamental discovery or broad falsification.

Preflight: root AGENTS, state/log/protocol/continuity excerpts, BOARD P-M56 (continuum footprint lane; no chiral duplication), summary PASS 47247568989 (unrelated Cathedral check), PCT55 f351b999dcdd289daf7f069fd5182e9eb14685a6. PCT55 prescribed speed and switching; PCT54 closed conservative bath. This run removes prescribed trajectory using a translating source with finite mass. Full auxiliary specialist archives not exhaustively recovered. Classical field-particle traveling states are established (Komech, Kunze & Spohn 1999, https://www.mat.univie.ac.at/~komech/articles/jKKS.pdf). No priority claim.

Model: finite ring L, k=2pi j/L>0, real cosine/sine coordinate pairs q_j,r_j (canonical momenta), contact X,p, mass M. H=p²/(2M)+sum_j[(|r_j|²+omega_j²|q_j|²)/2-f_j q_j·e_j(X)], e_j=(cos(kX),sin(kX)), f_j=A sqrt(2/L) exp(-sigma² k²/2). Zero mode decouples from momentum and can be kept at its static minimum, omitted here. omega²=g²+c²k²+b k^(2m), m=2 or 3; b=0 control. Units: g inverse time, c length/time, b length^(2m)/time², sigma length; unit field mass density absorbed, A is the source strength in PCT55 normalization. All inputs independently selected dimensionless values, no arithmetic weights. For m>1 the effective continuum has unbounded high-k group velocity; not a relativistic causal cone.

With J(qc,qs)=(-qs,qc), equations qdot=r, rdot=-omega² q+f e, Xdot=p/M, pdot=sum k f q·J e. Exact conservation H and P=p+sum k r·Jq follows by Hamiltonian invariance and opposite forces. For speed V below all phase velocities let D_j=omega²-V²k²>0. Exact completion H-VP=F(V)+(p-MV)²/(2M)+sum [|r-Vk Jq|²/2+D_j|q-f_j e/D_j|²/2], F=-MV²/2-sum f_j²/(2D_j). Equality is a uniformly traveling dressed field. Its P(V)=MV+V sum k² f_j²/D_j² is strictly increasing for positive V. Therefore at each matching P it is a global constrained energy minimizer, not a dissipative attractor. Energy gap bounds |Xdot-V|≤sqrt(2(H-VP-F)/M) at all times. This is a measurable velocity-stability bound, not a proof of scattering or asymptotic convergence.

Continuum L→infinity at fixed subcritical V: P(V)=MV+(V A²/pi) integral_0^infinity k² exp(-sigma²k²)/D(k,V)² dk. Let v*=min omega/k, attained at k0=(g²/((m-1)b))^(1/(2m)) for b>0. Let eps=v*²-V², a=2m(m-1)b k0^(2m-4)>0 (half second derivative of squared phase speed). Near k0, D=k²[eps+a(k-k0)²+O((k-k0)^3)]. Scaling k-k0=sqrt(eps/a)y and dominated convergence on a fixed small neighborhood give the leading order; away from k0 denominators are bounded relative to their critical values and Gaussian tail is integrable. Using integral_R (1+y²)^(-2)dy=pi/2 gives P-MV ~ C eps^(-3/2), C=v* A² exp(-sigma² k0²)/(2 sqrt(a) k0²). Thus for nonzero A any finite positive P has a unique subcritical minimizing dressed speed, and v*²-V² ~ (C/P)^(2/3) at large P. This rounds off the bare radiation threshold for the minimum-energy branch, NOT for all initial conditions. The b=0 control has v*=c attained only at infinity, and exact finite limiting Pcrit=c[M+A²/(4 sqrt(pi) sigma³ g⁴)] by monotone convergence at D=g². No claim about constrained minimizers beyond that limiting P. No universal half threshold or arithmetic hierarchy.

Observable: independently measure dispersion, source form factor, contact mass, conserved total impulse and steady traveling velocity for an energy-minimizing preparation. A finite-k nondegenerate minimum predicts a 2/3 power in velocity-squared deficit vs large total momentum; KG control has finite limiting branch momentum. The coefficient is not universal; a form factor vanishing at k0 changes the conclusion. Bare preparations may radiate/recoil, finite ring recurs. No laboratory calibration.

Executed local V8 certificate: seven continuum parameter cases (quartic/sextic plus five randomized controls), four eps each; KG b=0 limiting integral; eleven finite-ring calculations including uncoupled control and two time-step refinements. Initial assertion failed for uncoupled control: target momentum above finite-grid phase minimum could not match subcritical branch when A=0. Corrected the control to subcritical momentum and explicitly assert momentum match; thus uncoupled control is not matched in impulse with coupled cases. Also corrected Simpson panel parity. Final assertions succeeded. Finite quadrature tests asymptotic coefficient, not rigorous numerical enclosure. Finite-mode Verlet tests conservation and stability; no continuum recoil dynamics, no irreversible radiation. No prime statistics measured because no arithmetic mechanism arose. Parameters/modes/initial preparations investigator-selected. Independent audit pending. Manager: preserve scoped result; no more passive threshold sweeps absent a new independently generated mechanism.

## Exact executed code
```javascript
function experiment(){
const pi=Math.PI,sq=x=>x*x,check=(x,m)=>{if(!x)throw Error(m)};
let seed=561204;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const base={g:1.1,c:.8,b:.03,s:.5,A:.4,M:1.3,m:2};
function om(p,k){return p.g*p.g+p.c*p.c*k*k+p.b*k**(2*p.m)}
function crit(p){if(!p.b)return {v:p.c,k:Infinity,a:0};let k=(p.g*p.g/((p.m-1)*p.b))**(1/(2*p.m));return {k,v:Math.sqrt(om(p,k))/k,a:2*p.m*(p.m-1)*p.b*k**(2*p.m-4)}}
function mom(p,V,e=1e-4){let K=Math.max(12/p.s,12),n=2*Math.ceil(K/(2*Math.min(.001,Math.sqrt(e)/70))),h=K/n,sum=0;for(let i=0;i<=n;i++){let k=i*h,d=p.g*p.g+(p.c*p.c-V*V)*k*k+p.b*k**(2*p.m);sum+=(i===0||i===n?1:i%2?4:2)*k*k*Math.exp(-sq(p.s*k))/(d*d)}return V*p.M+V*p.A*p.A/pi*sum*h/3}
let cases=[base,{...base,m:3,b:.005}];for(let i=0;i<5;i++)cases.push({...base,g:.7+.7*rand(),c:.6+.6*rand(),b:.015+.035*rand(),s:.25+.4*rand(),m:i%2?3:2});
let continuum=[];for(let p of cases){let {v,k,a}=crit(p),C=v*p.A*p.A*Math.exp(-sq(p.s*k))/(2*Math.sqrt(a)*k*k),vals=[];for(let e of [1e-2,1e-3,1e-4,1e-5]){let V=Math.sqrt(v*v-e),P=mom(p,V,e);vals.push([e,P,(P-p.M*V)*e**1.5/C])}check(Math.abs(vals[3][2]-1)<.025,'asymptotic');continuum.push({p,v,k,C,vals})}
let kg={...base,b:0},Kcrit=kg.c*(kg.M+kg.A*kg.A/(4*Math.sqrt(pi)*kg.s**3*kg.g**4)),Knum=mom(kg,kg.c);check(Math.abs(Kcrit-Knum)<1e-9,'KG');
function dyn(p,mode,dt,N=96,L=80){
let k=[],w=[],f=[],qc=[],qs=[],rc=[],rs=[];for(let j=1;j<=N;j++){let z=2*pi*j/L;k.push(z);w.push(om(p,z));f.push(p.A*Math.sqrt(2/L)*Math.exp(-sq(p.s*z)/2))}
let vmin=Math.min(...k.map((z,i)=>Math.sqrt(w[i])/z)),target=(p.A?1.15:.8)*p.M*crit(p).v;
function Pv(V){return p.M*V+k.reduce((a,z,i)=>a+V*z*z*sq(f[i]/(w[i]-V*V*z*z)),0)}
let lo=0,hi=vmin*(1-1e-10);for(let i=0;i<100;i++){let m=(lo+hi)/2;if(Pv(m)>target)hi=m;else lo=m}let V=(lo+hi)/2,x=0,pm=target;check(Math.abs(Pv(V)-target)<1e-9,'momentum match');
for(let i=0;i<N;i++){let q=mode==='bare'?0:f[i]/(w[i]-V*V*k[i]*k[i]);qc[i]=q;qs[i]=0;rc[i]=0;rs[i]=V*k[i]*q}
if(mode==='perturb')qc[2]+=.03;
if(mode!=='bare')pm=target-k.reduce((a,z,i)=>a+z*(qc[i]*rs[i]-qs[i]*rc[i]),0);
let Fmin=-p.M*V*V/2-k.reduce((a,z,i)=>a+f[i]*f[i]/(2*(w[i]-V*V*z*z)),0);
function ledger(){let H=pm*pm/(2*p.M),P=pm,G=sq(pm-p.M*V)/(2*p.M);for(let i=0;i<N;i++){let z=k[i],cs=Math.cos(z*x),sn=Math.sin(z*x),d=w[i]-V*V*z*z,q=f[i]/d;H+=(sq(rc[i])+sq(rs[i])+w[i]*(sq(qc[i])+sq(qs[i])))/2-f[i]*(qc[i]*cs+qs[i]*sn);P+=z*(qc[i]*rs[i]-qs[i]*rc[i]);G+=(sq(rc[i]+V*z*qs[i])+sq(rs[i]-V*z*qc[i])+d*(sq(qc[i]-q*cs)+sq(qs[i]-q*sn)))/2}return {H,P,G,identity:Math.abs(H-V*P-Fmin-G)}}
function kick(h){let force=0;for(let i=0;i<N;i++){let z=k[i],cs=Math.cos(z*x),sn=Math.sin(z*x);rc[i]+=h*(-w[i]*qc[i]+f[i]*cs);rs[i]+=h*(-w[i]*qs[i]+f[i]*sn);force+=z*f[i]*(-qc[i]*sn+qs[i]*cs)}pm+=h*force}
let init=ledger(),he=0,pe=0,ie=init.identity,vgap=0,vs=pm/p.M,vlo=vs,vhi=vs,maxG=init.G,steps=Math.round(30/dt);
for(let j=0;j<steps;j++){kick(dt/2);x+=dt*pm/p.M;for(let i=0;i<N;i++){qc[i]+=dt*rc[i];qs[i]+=dt*rs[i]}kick(dt/2);if(j%20===0||j===steps-1){let l=ledger();he=Math.max(he,Math.abs(l.H-init.H));pe=Math.max(pe,Math.abs(l.P-init.P));ie=Math.max(ie,l.identity);maxG=Math.max(maxG,l.G);let v=pm/p.M;vlo=Math.min(vlo,v);vhi=Math.max(vhi,v);vgap=Math.max(vgap,Math.abs(v-V))}}
check(he<.0002&&pe<1e-10&&ie<1e-10,'ledger');check(vgap<=Math.sqrt(2*(init.G+he+Math.abs(V)*pe)/p.M)+1e-9,'energy bound');if(mode==='dressed')check(vgap<.0001,'traveling state '+JSON.stringify({p,vgap}));return {mode,dt,N,L,V,vmin,target,init,he,pe,ie,vgap,vlo,vhi,finalV:pm/p.M,maxG}}
let dynamic=[];for(let p of [base,{...base,m:3,b:.005},{...base,A:0}])for(let mode of ['bare','dressed','perturb'])dynamic.push({p,...dyn(p,mode,.004)});
dynamic.push({p:base,...dyn(base,'bare',.002)}, {p:base,...dyn(base,'perturb',.002)});
check(Math.abs(dynamic[0].finalV-dynamic[9].finalV)<.0001,'refinement');
return {continuum,Kcrit,Knum,dynamic};
}
console.log(JSON.stringify(experiment(),null,2));
```
## Numerical output
```json
{
  "continuum": [
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "m": 2
      },
      "v": 1.0104707703170603,
      "k": 2.5200898716287647,
      "C": 0.007510277122197157,
      "vals": [
        [
          0.01,
          9.167408877728604,
          1.0465985770341169
        ],
        [
          0.001,
          240.1409574258562,
          1.005609249118399
        ],
        [
          0.0001,
          7516.0640788687515,
          1.0005956383400274
        ],
        [
          0.00001,
          237511.54900332916,
          1.0000607157887962
        ]
      ]
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.005,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "m": 3
      },
      "v": 1.0034723289378422,
      "k": 2.2239800905693157,
      "C": 0.008651919239800344,
      "vals": [
        [
          0.01,
          10.210029463155664,
          1.0300615226211476
        ],
        [
          0.001,
          275.8736474863834,
          1.0035529247556358
        ],
        [
          0.0001,
          8656.464909748995,
          1.0003746244743954
        ],
        [
          0.00001,
          273609.43689947657,
          1.0000380964297442
        ]
      ]
    },
    {
      "p": {
        "g": 1.2124282007338478,
        "c": 0.9566349335946143,
        "b": 0.0444281376095023,
        "s": 0.41019240990281103,
        "A": 0.4,
        "M": 1.3,
        "m": 2
      },
      "v": 1.1942617892575145,
      "k": 2.398355113902679,
      "C": 0.01496846396481379,
      "vals": [
        [
          0.01,
          16.688677533089272,
          1.0115660170037983
        ],
        [
          0.001,
          475.5451787138431,
          1.001370652602595
        ],
        [
          0.0001,
          14972.180790805134,
          1.0001445933329085
        ],
        [
          0.00001,
          473352.90547400306,
          1.0000147058031668
        ]
      ]
    },
    {
      "p": {
        "g": 1.3396611649775876,
        "c": 1.170755914505571,
        "b": 0.01676360155339353,
        "s": 0.3887204732745886,
        "A": 0.4,
        "M": 1.3,
        "m": 3
      },
      "v": 1.4439440289273549,
      "k": 1.941327329231257,
      "C": 0.019918251463054617,
      "vals": [
        [
          0.01,
          21.897748826394235,
          1.0053657870552635
        ],
        [
          0.001,
          632.1437376718004,
          1.0006297237043158
        ],
        [
          0.0001,
          19921.44718053846,
          1.000066202360424
        ],
        [
          0.00001,
          629876.5295763197,
          1.0000067254170644
        ]
      ]
    },
    {
      "p": {
        "g": 1.0328580039786175,
        "c": 1.1437029336579143,
        "b": 0.03059178388095461,
        "s": 0.2765922859311104,
        "A": 0.4,
        "M": 1.3,
        "m": 2
      },
      "v": 1.2920373855311276,
      "k": 2.4300718190881674,
      "C": 0.0318487800572731,
      "vals": [
        [
          0.01,
          33.57894466559252,
          1.0017443172989011
        ],
        [
          0.001,
          1009.0623122081405,
          1.0002346330873488
        ],
        [
          0.0001,
          31851.27319082985,
          1.0000255436868537
        ],
        [
          0.00001,
          1007151.1772186457,
          1.0000026220483622
        ]
      ]
    },
    {
      "p": {
        "g": 0.7335416736314073,
        "c": 1.0453276279382409,
        "b": 0.04483952322858386,
        "s": 0.257593572512269,
        "A": 0.4,
        "M": 1.3,
        "m": 3
      },
      "v": 1.2397118184829172,
      "k": 1.3480099576155349,
      "C": 0.048926638421623744,
      "vals": [
        [
          0.01,
          50.61549247123441,
          1.0016857973280717
        ],
        [
          0.001,
          1549.1964107985855,
          1.000251521537996
        ],
        [
          0.0001,
          48929.62648973102,
          1.0000281338595916
        ],
        [
          0.00001,
          1547202.2733966655,
          1.0000029117821672
        ]
      ]
    },
    {
      "p": {
        "g": 1.0249980540247634,
        "c": 1.0723912716843187,
        "b": 0.016349898924818262,
        "s": 0.4645167104899883,
        "A": 0.4,
        "M": 1.3,
        "m": 2
      },
      "v": 1.1883388930256507,
      "k": 2.831279551879429,
      "C": 0.008223990277299757,
      "vals": [
        [
          0.01,
          10.431018086290743,
          1.0811852596631255
        ],
        [
          0.001,
          264.20838359803565,
          1.0099924200967747
        ],
        [
          0.0001,
          8234.339608792474,
          1.0010705929036976
        ],
        [
          0.00001,
          260095.41903149246,
          1.0001094604746772
        ]
      ]
    }
  ],
  "Kcrit": 1.1386493636966228,
  "Knum": 1.1386493636966162,
  "dynamic": [
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "m": 2
      },
      "mode": "bare",
      "dt": 0.004,
      "N": 96,
      "L": 80,
      "V": 0.955337916141582,
      "vmin": 1.0104735361822745,
      "target": 1.5106538016240052,
      "init": {
        "H": 0.8777211186004075,
        "P": 1.5106538016240052,
        "G": 0.07581068958826451,
        "identity": 2.7755575615628914e-17
      },
      "he": 0.0000014262119816255137,
      "pe": 1.4432899320127035e-14,
      "ie": 2.1371793224034263e-15,
      "vgap": 0.20670346971270925,
      "vlo": 0.7526887760033929,
      "vhi": 1.1620413858646192,
      "finalV": 0.9418557553883175,
      "maxG": 0.07581068958826451
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "m": 2
      },
      "mode": "dressed",
      "dt": 0.004,
      "N": 96,
      "L": 80,
      "V": 0.955337916141582,
      "vmin": 1.0104735361822745,
      "target": 1.5106538016240052,
      "init": {
        "H": 0.8019104290121427,
        "P": 1.5106538016240039,
        "G": 1.706670227641612e-31,
        "identity": 1.1102230246251563e-15
      },
      "he": 5.067435360217587e-11,
      "pe": 9.103828801926284e-15,
      "ie": 2.0410158181316683e-15,
      "vgap": 0.000004831210982270129,
      "vlo": 0.9553379161415816,
      "vhi": 0.9553427473525643,
      "finalV": 0.9553399947200998,
      "maxG": 5.0672340593408455e-11
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "m": 2
      },
      "mode": "perturb",
      "dt": 0.004,
      "N": 96,
      "L": 80,
      "V": 0.955337916141582,
      "vmin": 1.0104735361822745,
      "target": 1.5106538016240052,
      "init": {
        "H": 0.8024709620694438,
        "P": 1.5106538016240039,
        "G": 0.0005605330573011632,
        "identity": 1.029558382992235e-15
      },
      "he": 3.1392795030171783e-9,
      "pe": 1.2212453270876722e-14,
      "ie": 2.1600559882428705e-15,
      "vgap": 0.0004078894439314418,
      "vlo": 0.9549300266976506,
      "vhi": 0.9556501237110915,
      "finalV": 0.9552402480498638,
      "maxG": 0.0005605332364688261
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.005,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "m": 3
      },
      "mode": "bare",
      "dt": 0.004,
      "N": 96,
      "L": 80,
      "V": 0.9455813511300262,
      "vmin": 1.0035641005960476,
      "target": 1.500191131762074,
      "init": {
        "H": 0.8656051660836818,
        "P": 1.500191131762074,
        "G": 0.07675965103715582,
        "identity": 5.551115123125783e-17
      },
      "he": 0.0000012860870349795661,
      "pe": 9.992007221626409e-15,
      "ie": 2.123301534595612e-15,
      "vgap": 0.20841182713823558,
      "vlo": 0.7486977234651272,
      "vhi": 1.1539931782785184,
      "finalV": 0.9105434713676557,
      "maxG": 0.07675965103715582
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.005,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "m": 3
      },
      "mode": "dressed",
      "dt": 0.004,
      "N": 96,
      "L": 80,
      "V": 0.9455813511300262,
      "vmin": 1.0035641005960476,
      "target": 1.500191131762074,
      "init": {
        "H": 0.7888455150465262,
        "P": 1.500191131762073,
        "G": 7.585201011740497e-32,
        "identity": 1.1102230246251565e-15
      },
      "he": 3.11267678299032e-11,
      "pe": 8.215650382226158e-15,
      "ie": 1.9064450949614517e-15,
      "vgap": 0.000003851719521663632,
      "vlo": 0.9455813511300258,
      "vhi": 0.9455852028495478,
      "finalV": 0.9455831147067965,
      "maxG": 3.112855587118898e-11
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.005,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "m": 3
      },
      "mode": "perturb",
      "dt": 0.004,
      "N": 96,
      "L": 80,
      "V": 0.9455813511300262,
      "vmin": 1.0035641005960476,
      "target": 1.500191131762074,
      "init": {
        "H": 0.7894060068218796,
        "P": 1.500191131762073,
        "G": 0.0005604917753531278,
        "identity": 1.3157877565284082e-15
      },
      "he": 3.062013198551483e-9,
      "pe": 8.215650382226158e-15,
      "ie": 1.787090440907857e-15,
      "vgap": 0.00039902477658726454,
      "vlo": 0.9451823263534389,
      "vhi": 0.945885816481565,
      "finalV": 0.9455058651397511,
      "maxG": 0.000560491910764188
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "s": 0.5,
        "A": 0,
        "M": 1.3,
        "m": 2
      },
      "mode": "bare",
      "dt": 0.004,
      "N": 96,
      "L": 80,
      "V": 0.8083766162536483,
      "vmin": 1.0104735361822745,
      "target": 1.0508896011297428,
      "init": {
        "H": 0.4247572899087038,
        "P": 1.0508896011297428,
        "G": 0,
        "identity": 0
      },
      "he": 0,
      "pe": 0,
      "ie": 0,
      "vgap": 0,
      "vlo": 0.8083766162536483,
      "vhi": 0.8083766162536483,
      "finalV": 0.8083766162536483,
      "maxG": 0
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "s": 0.5,
        "A": 0,
        "M": 1.3,
        "m": 2
      },
      "mode": "dressed",
      "dt": 0.004,
      "N": 96,
      "L": 80,
      "V": 0.8083766162536483,
      "vmin": 1.0104735361822745,
      "target": 1.0508896011297428,
      "init": {
        "H": 0.4247572899087038,
        "P": 1.0508896011297428,
        "G": 0,
        "identity": 0
      },
      "he": 0,
      "pe": 0,
      "ie": 0,
      "vgap": 0,
      "vlo": 0.8083766162536483,
      "vhi": 0.8083766162536483,
      "finalV": 0.8083766162536483,
      "maxG": 0
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "s": 0.5,
        "A": 0,
        "M": 1.3,
        "m": 2
      },
      "mode": "perturb",
      "dt": 0.004,
      "N": 96,
      "L": 80,
      "V": 0.8083766162536483,
      "vmin": 1.0104735361822745,
      "target": 1.0508896011297428,
      "init": {
        "H": 0.4253178202759746,
        "P": 1.0508896011297428,
        "G": 0.0005605303672707984,
        "identity": 2.5478751053409354e-17
      },
      "he": 2.7928200863058805e-9,
      "pe": 0,
      "ie": 2.7647155398380363e-17,
      "vgap": 0,
      "vlo": 0.8083766162536483,
      "vhi": 0.8083766162536483,
      "finalV": 0.8083766162536483,
      "maxG": 0.0005605303672707984
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "m": 2
      },
      "mode": "bare",
      "dt": 0.002,
      "N": 96,
      "L": 80,
      "V": 0.955337916141582,
      "vmin": 1.0104735361822745,
      "target": 1.5106538016240052,
      "init": {
        "H": 0.8777211186004075,
        "P": 1.5106538016240052,
        "G": 0.07581068958826451,
        "identity": 2.7755575615628914e-17
      },
      "he": 3.5655773311660255e-7,
      "pe": 1.1102230246251565e-14,
      "ie": 2.831068712794149e-15,
      "vgap": 0.20670346972239195,
      "vlo": 0.7526720459107428,
      "vhi": 1.1620413858646192,
      "finalV": 0.9418544799937985,
      "maxG": 0.07581068958826451
    },
    {
      "p": {
        "g": 1.1,
        "c": 0.8,
        "b": 0.03,
        "s": 0.5,
        "A": 0.4,
        "M": 1.3,
        "m": 2
      },
      "mode": "perturb",
      "dt": 0.002,
      "N": 96,
      "L": 80,
      "V": 0.955337916141582,
      "vmin": 1.0104735361822745,
      "target": 1.5106538016240052,
      "init": {
        "H": 0.8024709620694438,
        "P": 1.5106538016240039,
        "G": 0.0005605330573011632,
        "identity": 1.029558382992235e-15
      },
      "he": 7.940615942558793e-10,
      "pe": 1.0436096431476471e-14,
      "ie": 2.419180307466906e-15,
      "vgap": 0.00041150978912585234,
      "vlo": 0.9549264063524562,
      "vhi": 0.9556480436540988,
      "finalV": 0.9552386898258647,
      "maxG": 0.0005605330959667906
    }
  ]
}
```
