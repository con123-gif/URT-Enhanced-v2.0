# PS128 — spectral release after threshold crossing, clamped readout
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for spectral energy partition formula; finite numerical experiment only. P1/G1 OPEN. Manager audit requested; not notification-level.

Continuity: root AGENTS.md, opening research state/log/protocol/continuity, native CI summary PASS at 2de9b5b (unrelated), opening BOARD.md and PS127 commit 2cbbb1b3e23b94b1fe31042dd64896e6953c6d12 read. Local AGENTS.md absent. Full historical recovery, registry and later board entries not completed. No edits to native project.

Experiment: use identical PS127 autonomous trajectories and frozen controls; clamp at t=12 for a spectral measurement, not claim that geometry keeps evolving. Restore the missing initial exponential tail analytically beyond x=32, using its original harmonic phase. This is an approximate infinite-domain snapshot, not a claim of exact infinite-domain evolution; terminal displacement/momentum agreement checked. No primacy of radiation in local force follows. All dimensions are in curvature-radius and wave-speed units as PS127; no zeta or prime amplitudes are inputs.

Derivation: let h=dx^-2, Eedge=2(cosh(dx/2)-1)h, R=diag(1+q r), stiffness K(q) with constant exterior diagonal 2h+Eedge and offdiagonal -h. Freeze q. Self-adjoint Jacobi J=R^-1/2 K R^-1/2. The essential band is [Eedge,Eedge+4h]. For energy below/above band, eliminate the semi-infinite constant tail by its decaying ratio z, where E=Eedge+2h-h(z+1/z). The cap Schur complement Kcap-E Rcap-h z e_last e_last^T counts negative directions below band and positive directions above band (congruence with definite exterior). At band edges take limits z=+1 and -1 respectively, provided no zero pivot/eigenvalue of the finite edge Schur complement; numerical pivots checked. For finite-range Jacobi perturbations with nonzero bonds, no embedded l2 eigenfunctions inside band (exterior oscillatory solutions not square summable; recurrence propagates zero), and band-edge solutions linear/constant up to alternating signs also not l2. For ground eigenfunction g_i=sqrt(f_base(x_i) dx) in original b coordinates, K(q)g=0 by stiffness factorization and constant physical field, with finite norm g^T R g. Ground energy is (g^T p)^2/(2 g^T R g). Frozen control additionally has normalized bound b, energy ((b^T p)^2+E(b^T R y)^2)/2. Subtract these from wave energy including exact geometric tail sum. Above-band lattice eigenstates DO occur, so do not equate the remainder with continuum energy. Instead for U=sqrt(R)y, V=R^-1/2 p, positivity of J and spectral theorem give upper-band energy <= (||JU||^2 + <V,JV>)/(2(Eedge+4h)), since each mode has energy (|V_lambda|^2+lambda |U_lambda|^2)/2. The expression is evaluated including the tail and interface. Subtracting this bound gives a conservative lower bound on the continuum spectral energy of the reconstructed snapshot, modulo numerical errors. This is not the outgoing-only energy already measured at a finite cut, and includes arbitrarily slow modes near threshold. No decay rate follows from the band edge.

Executed JS binary64 RK4, 24 simulations at two resolutions, three cap shapes, two phases, moving/frozen pairs. Initial threshold tuning, inertia, initial velocity and profile coefficients inherited investigator-selected choices, not fitted to arithmetic. First run failed terminal comparison (off-by-one exponent, border error 0.00011440199245081606); corrected exponent for first omitted cell from n-b.length to n-b.length+1. Second run failed no-upper-modes assertion (1 above-band lattice eigenstate). Replaced incorrect assumption with independent spectral moment bound as derived above; not a tolerance relaxation. Final assertions retained original energy and flux checks and added below-band count, border, charge and continuum lower bound checks. No independent audit, interval error certification or lab validation. Numerical band count not rigorous interval-certified. No arithmetic-specific mechanism. Manager: audit finite-tail Schur complement, zero-mode normalization, high-band spectral bound and distinction spectral release versus physical outgoing flux. RESUME HERE: compare late-time propagating spectrum and slow cutoff modes, or redirect to modular versus nonarithmetic scattering if threshold mechanism remains generic.

## Executable certificate (node or JS shell)
~~~javascript
function run(){
const A=(b,m)=>{if(!b)throw Error(m)};
const smooth=s=>s<=0?0:s>=1?1:1/(1+Math.exp(1/s-1/(1-s)));
const bump=(x,c,w)=>{let z=(x-c)/w;return Math.abs(z)<1?Math.exp(1-1/(1-z*z)):0};
function base(x,l,k){let s=x-1.5-l,h=smooth(s),v=-s*h;if(x<1.5)return Math.exp((1-smooth((x-.8)/.7))*Math.log(Math.sin(x)));if(k==='power')v-=2*(1-h)*Math.log1p(Math.max(s,0))*h;if(k==='random')v+=bump(s,.5,.49)*(.23*Math.sin(Math.PI*s)-.31*Math.sin(2*Math.PI*s)+.17*Math.sin(3*Math.PI*s));return Math.exp(v)}
const g=x=>bump(x,2.2,.3)-bump(x,4.2,.3);
function setup(dx,l,k,L){let n=Math.round(L/dx),m=new Float64Array(n),r=m.slice(),d=m.slice(),e=m.slice(),D=m.slice(),B=m.slice(),h=1/dx**2;for(let i=0;i<n;i++){let x=(i+.5)*dx;m[i]=base(x,l,k)*dx;r[i]=g(x)*dx/m[i]}for(let i=0;i<n-1;i++){let w=base((i+1)*dx,l,k)/dx,v=g((i+1)*dx)/dx;d[i]+=w/m[i];d[i+1]+=w/m[i+1];D[i]+=v/m[i];D[i+1]+=v/m[i+1];e[i]=-w/Math.sqrt(m[i]*m[i+1]);B[i]=-v/Math.sqrt(m[i]*m[i+1])}d[n-1]+=Math.exp(-dx/2)*h;return {n,r,d,e,D,B}}
function root(f,a,b){let fa=f(a);A(fa*f(b)<0,'bracket');for(let i=0;i<53;i++){let c=(a+b)/2,fc=f(c);if(fa*fc>0){a=c;fa=fc}else b=c}return (a+b)/2}
function exp(dx,k,phase,freeze){let h=1/dx**2,edge=2*(Math.cosh(dx/2)-1)*h;
function cap(l,q,E,out=false){let {n,r,d,e,D,B}=setup(dx,l,k,8),b=new Float64Array(n),z=Math.exp(-2*Math.asinh(dx*Math.sqrt(Math.max(0,edge-E))/2));b[0]=1;for(let i=0;i<n-1;i++)b[i+1]=-((d[i]+q*D[i]-E*(1+q*r[i]))*b[i]+(i?(e[i-1]+q*B[i-1])*b[i-1]:0))/(e[i]+q*B[i]);let res=(d[n-1]+q*D[n-1]-E*(1+q*r[n-1])-h*z)*b[n-1]+(e[n-2]+q*B[n-2])*b[n-2];return out?{b,z,r}:res}
let l=root(l=>cap(l,0,edge),3.5,4),q0=-.1,s=cap(l,q0,.12)*cap(l,q0,edge)>0?-1:1,E=root(E=>cap(l,s*q0,E),.12,edge),{b,z,r:rc}=cap(l,s*q0,E,true);let nodes=0;for(let i=1;i<b.length;i++)if(b[i]*b[i-1]<0)nodes++;A(nodes===1,'nodes '+nodes);let norm=b.reduce((t,x,i)=>t+x*x*(1+s*q0*rc[i]),0)+b[b.length-1]**2*z*z/(1-z*z);for(let i=0;i<b.length;i++)b[i]/=Math.sqrt(norm);
let {n,r,d,e,D,B}=setup(dx,l,k,32),M=2,v0=.06,Q=2*n,P=Q+1,y=new Float64Array(P+1);y[Q]=q0;y[P]=M*v0;for(let i=0;i<n;i++){r[i]*=s;D[i]*=s;B[i]*=s;let bb=i<b.length?b[i]:b[b.length-1]*z**(i-b.length+1),a=Math.sqrt(2/E);y[i]=a*bb*Math.cos(phase);y[n+i]=-a*Math.sqrt(E)*bb*(1+q0*r[i])*Math.sin(phase)}d[n-1]-=h*z;
let cuts=[10,14].map(x=>Math.round(x/dx)-1);
function obs(y){let q=y[Q],F=0,H=y[P]**2/(2*M),right=[],flux=[];for(let i=0;i<n;i++){let u=y[i],p=y[n+i],v=p/(1+q*r[i]);H+=.5*(p*v+(d[i]+q*D[i])*u*u);F+=.5*(r[i]*v*v-D[i]*u*u);if(i<n-1){H+=(e[i]+q*B[i])*u*y[i+1];F-=B[i]*u*y[i+1]}}for(let j of cuts){flux.push(h/2*(y[j]-y[j+1])*(y[n+j]+y[n+j+1]));let a=h/4*(y[j]-y[j+1])**2;for(let i=j+1;i<n;i++){a+=.5*(y[n+i]**2+edge*y[i]**2);if(i<n-1)a+=h/2*(y[i]-y[i+1])**2}right.push(a+h/2*(1-z)*y[n-1]**2)}return {H,F,right,flux}}
function rhs(y,o){let q=y[Q],F=0;for(let i=0;i<n;i++){let R=1+q*r[i];A(R>.2,'mass '+q);let u=y[i],p=y[n+i],v=p/R;o[i]=v;o[n+i]=-(d[i]+q*D[i])*u-(i?(e[i-1]+q*B[i-1])*y[i-1]:0)-(i<n-1?(e[i]+q*B[i])*y[i+1]:0);F+=.5*(r[i]*v*v-D[i]*u*u);if(i<n-1)F-=B[i]*u*y[i+1]}o[Q]=freeze?0:y[P]/M;o[P]=freeze?0:F;return F}
let dt=dx/5,N=Math.round(12/dt),ks=Array.from({length:4},()=>y.slice()),tmp=y.slice(),start=obs(y),prev=start,flux=[0,0],imp=0,err=0,bal=0,first=null,peak=-Infinity,trace=[];
for(let j=0;j<N;j++){let fs=[];for(let k0=0;k0<4;k0++){let a=k0===3?1:.5;if(k0)for(let i=0;i<y.length;i++)tmp[i]=y[i]+dt*a*ks[k0-1][i];fs.push(rhs(k0?tmp:y,ks[k0]))}for(let i=0;i<y.length;i++)y[i]+=dt*(ks[0][i]+2*ks[1][i]+2*ks[2][i]+ks[3][i])/6;imp+=dt*(fs[0]+2*fs[1]+2*fs[2]+fs[3])/6;let o=obs(y);for(let a=0;a<2;a++){flux[a]+=dt*(prev.flux[a]+o.flux[a])/2;bal=Math.max(bal,Math.abs(o.right[a]-start.right[a]-flux[a]))}prev=o;err=Math.max(err,Math.abs(o.H-start.H));peak=Math.max(peak,o.F);if(first===null&&o.F>1e-6)first=(j+1)*dt;if((j+1)%Math.round(2/dt)===0)trace.push([Math.round((j+1)*dt),y[Q],imp,...flux])}
A(err<1e-5,'energy '+err);A(bal<2e-5,'flux '+bal);if(!freeze)A(Math.abs(y[P]-M*v0-imp)<1e-10,'impulse');
let q=y[Q], W=prev.H-y[P]**2/(2*M);
let cap8=setup(dx,l,k,8);
function inertia(lambda,zz){let neg=0,pos=0,piv=0;for(let i=0;i<cap8.n;i++){let t=cap8.d[i]+s*q*cap8.D[i]-lambda*(1+s*q*cap8.r[i])-(i===cap8.n-1?h*zz:0);if(i)t-=(cap8.e[i-1]+s*q*cap8.B[i-1])**2/piv;A(Math.abs(t)>1e-10,'inertia pivot');piv=t;if(t<0)neg++;else pos++}return {neg,pos}}
let below=inertia(edge,1).neg,above=inertia(edge+4*h,-1).pos;
let a0=Math.sqrt(2/E),theta=phase+Math.sqrt(E)*12;
let bEnd=b[b.length-1]*z**(n-b.length+1);
let bt=a0*bEnd*Math.cos(theta),pt=-a0*Math.sqrt(E)*bEnd*Math.sin(theta);
let border=Math.max(Math.abs(y[n-1]-bt/z),Math.abs(y[2*n-1]-pt/z));
let tail=(pt*pt+(2*h+edge-2*h*z)*bt*bt)/(2*(1-z*z));
W+=h*z*y[n-1]**2/2-h*y[n-1]*bt+tail;
let norm0=0,charge0=0,ov=0,op=0,moment=0;
let w=i=>y[n+i]/(1+q*r[i]);
for(let i=0;i<n;i++){let gg=Math.sqrt(base((i+.5)*dx,l,k)*dx),R=1+q*r[i],bb=i<b.length?b[i]:b[b.length-1]*z**(i-b.length+1);norm0+=gg*gg*R;charge0+=gg*y[n+i];ov+=bb*R*y[i];op+=bb*y[n+i];
let diag=d[i]+q*D[i]+(i===n-1?h*z:0),left=i?e[i-1]+q*B[i-1]:0,right=i<n-1?e[i]+q*B[i]:-h;
let Ky=diag*y[i]+(i?left*y[i-1]:0)+right*(i<n-1?y[i+1]:bt);
let Kw=diag*w(i)+(i?left*w(i-1):0)+right*(i<n-1?w(i+1):pt);
moment+=Ky*Ky/R+w(i)*Kw;
}
let gtail=Math.sqrt(base((n+.5)*dx,l,k)*dx),z0=Math.exp(-dx/2);
norm0+=gtail*gtail/(1-z0*z0);charge0+=gtail*pt/(1-z0*z);ov+=bEnd*bt/(1-z*z);op+=bEnd*pt/(1-z*z);
let kyt=E*bt-h*(y[n-1]-bt/z),kwt=E*pt-h*(w(n-1)-pt/z);
moment+=kyt*kyt+pt*kwt+(E*E*bt*bt+E*pt*pt)*z*z/(1-z*z);
let ground=charge0**2/(2*norm0),one=freeze?.5*(op*op+E*ov*ov):null;
let nonbound=W-ground-(one??0),upper=Math.max(0,moment/(2*(edge+4*h))),continuumLower=nonbound-upper;
A(below===(freeze?2:1),'bound count '+below); A(border<1e-7,'border '+border);A(ground<1e-15,'charge '+ground);A(freeze?Math.abs(nonbound)<1e-9:continuumLower>.9,'continuum '+continuumLower);
return {dx,k,phase,freeze,below,above,border,W,ground,one,nonbound,upper,continuumLower,l,E,kappa:-Math.log(z)/dx,q:y[Q],imp,flux,err,bal,first,peak,trace}}
let out=[];for(let k of ['exp','power','random'])for(let phase of [0,Math.PI/2])for(let dx of [.08,.04]){let f=exp(dx,k,phase,true),m=exp(dx,k,phase,false);out.push({f,m,excess:m.flux.map((x,i)=>x-f.flux[i])})}return out}

console.log(JSON.stringify(run()));
~~~

## Executed trace (freeze: below,above,border,wave,ground,one,nonbound; moving: below,above,border,wave,ground,nonbound,upper bound high energy,continuum lower bound,impulse,q)
~~~json
[
  {
    "k": "exp",
    "dx": 0.08,
    "phase": 0,
    "freeze": [
      2,
      0,
      8.57092521955316e-12,
      0.9999999999982008,
      1.142918160995903e-30,
      0.999999999998243,
      -4.218847493575595e-14
    ],
    "moving": [
      1,
      0,
      8.57092521955316e-12,
      1.0026263504818953,
      5.702280904024724e-31,
      1.0026263504818953,
      0.00040269157713551234,
      1.0022236589047597,
      -0.05759328727726243,
      0.35927488529567736
    ]
  },
  {
    "k": "exp",
    "dx": 0.04,
    "phase": 0,
    "freeze": [
      2,
      0,
      3.8275459190995065e-13,
      0.9999999999998559,
      1.3432525493893744e-30,
      0.9999999999999443,
      -8.837375276016246e-14
    ],
    "moving": [
      1,
      0,
      3.8275459190995065e-13,
      1.0026329095436697,
      9.710314881409403e-31,
      1.0026329095436697,
      0.00010069521530431119,
      1.0025322143283655,
      -0.0578038440802712,
      0.35892266110489646
    ]
  },
  {
    "k": "exp",
    "dx": 0.08,
    "phase": 1.5707963267948966,
    "freeze": [
      2,
      0,
      1.7154489634352288e-11,
      0.99999999999824,
      2.740878967298868e-29,
      0.9999999999982465,
      -6.5503158452884236e-15
    ],
    "moving": [
      1,
      0,
      1.7154489634352288e-11,
      1.0018540134116,
      2.650748653749131e-29,
      1.0018540134116,
      0.0004021372786309636,
      1.0014518761329692,
      -0.03642999179762177,
      0.4091054568482062
    ]
  },
  {
    "k": "exp",
    "dx": 0.04,
    "phase": 1.5707963267948966,
    "freeze": [
      2,
      0,
      7.6650144564816e-13,
      0.9999999999999329,
      2.985910829016164e-28,
      0.9999999999999385,
      -5.551115123125783e-15
    ],
    "moving": [
      1,
      0,
      7.6650144564816e-13,
      1.001866232146856,
      2.199660094595623e-28,
      1.001866232146856,
      0.00010055782597208778,
      1.001765674320884,
      -0.03672292387846421,
      0.4085827435965486
    ]
  },
  {
    "k": "power",
    "dx": 0.08,
    "phase": 0,
    "freeze": [
      2,
      0,
      8.620427288663635e-12,
      0.9999999999983356,
      8.549073828534814e-31,
      0.9999999999983035,
      3.2085445411667024e-14
    ],
    "moving": [
      1,
      0,
      8.620427288663635e-12,
      1.0022842668830652,
      2.4300818306650914e-31,
      1.0022842668830652,
      0.0004023372516004747,
      1.0018819296314647,
      -0.04745393037941431,
      0.39257536313530966
    ]
  },
  {
    "k": "power",
    "dx": 0.04,
    "phase": 0,
    "freeze": [
      2,
      0,
      3.904029877155324e-13,
      0.9999999999997407,
      1.4997202631466068e-29,
      0.9999999999999737,
      -2.3303581286882036e-13
    ],
    "moving": [
      1,
      0,
      3.904029877155324e-13,
      1.0022913924689005,
      5.457975715701371e-31,
      1.0022913924689005,
      0.00010060609266983397,
      1.0021907863762307,
      -0.04765063848720889,
      0.39224049326709903
    ]
  },
  {
    "k": "power",
    "dx": 0.08,
    "phase": 1.5707963267948966,
    "freeze": [
      2,
      0,
      1.7252137218815022e-11,
      0.9999999999983133,
      1.036209940606851e-28,
      0.9999999999983088,
      4.551914400963142e-15
    ],
    "moving": [
      1,
      0,
      1.7252137218815022e-11,
      1.001482840791054,
      1.0926482684857005e-28,
      1.001482840791054,
      0.000401750686659603,
      1.0010810901043945,
      -0.02797480365947223,
      0.4375750562558811
    ]
  },
  {
    "k": "power",
    "dx": 0.04,
    "phase": 1.5707963267948966,
    "freeze": [
      2,
      0,
      7.750085295743503e-13,
      0.9999999999999513,
      1.100713617537988e-29,
      0.9999999999999846,
      -3.3306690738754696e-14
    ],
    "moving": [
      1,
      0,
      7.750085295743503e-13,
      1.0014952185037012,
      1.8011350339534406e-31,
      1.0014952185037012,
      0.00010046079405588676,
      1.0013947577096454,
      -0.028244204648598992,
      0.4370905116293885
    ]
  },
  {
    "k": "random",
    "dx": 0.08,
    "phase": 0,
    "freeze": [
      2,
      1,
      8.464480852343748e-12,
      0.999999999998156,
      1.5119736973309477e-29,
      0.999999999998143,
      1.2989609388114332e-14
    ],
    "moving": [
      1,
      1,
      8.464480852343748e-12,
      1.0030475916311392,
      6.025815617830254e-30,
      1.0030475916311392,
      0.00040310062204976607,
      1.0026444910090895,
      -0.07299326477820975,
      0.3111064183952681
    ]
  },
  {
    "k": "random",
    "dx": 0.04,
    "phase": 0,
    "freeze": [
      2,
      1,
      3.802982234679675e-13,
      0.9999999999997484,
      5.6475375164725326e-30,
      0.9999999999999326,
      -1.8418599978531347e-13
    ],
    "moving": [
      1,
      1,
      3.802982234679675e-13,
      1.0030531229689292,
      6.409855080232909e-32,
      1.0030531229689292,
      0.00010079824423494086,
      1.0029523247246943,
      -0.07322919598868241,
      0.31070585957634284
    ]
  },
  {
    "k": "random",
    "dx": 0.08,
    "phase": 1.5707963267948966,
    "freeze": [
      2,
      1,
      1.6936046315363384e-11,
      0.9999999999981459,
      2.188914043547083e-28,
      0.9999999999981423,
      3.6637359812630166e-15
    ],
    "moving": [
      1,
      1,
      1.6936046315363384e-11,
      1.002362370785045,
      2.007032264710364e-28,
      1.002362370785045,
      0.00040263557894993984,
      1.0019597352060952,
      -0.049640091205508746,
      0.36747987089103423
    ]
  },
  {
    "k": "random",
    "dx": 0.04,
    "phase": 1.5707963267948966,
    "freeze": [
      2,
      1,
      7.563394355258879e-13,
      0.9999999999999218,
      2.980455331566227e-28,
      0.999999999999939,
      -1.7208456881689926e-14
    ],
    "moving": [
      1,
      1,
      7.563394355258879e-13,
      1.0023739825503786,
      1.875838544797163e-28,
      1.0023739825503786,
      0.00010068308687241471,
      1.0022732994635062,
      -0.04997093608722769,
      0.3668840887915065
    ]
  }
]
~~~
