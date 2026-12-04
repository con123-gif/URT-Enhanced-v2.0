# P-G71 — Local reciprocal strain generates an ordinary finite-band polarization instability without selecting arithmetic labels

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for linear dispersion and scoped stability in specified lattice; numerical model evidence only. P1/G1 OPEN. No literature priority or fundamental discovery claim. No notification requested for this scope.

Preflight: AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, Cathedral CI summary 4f1df60f (17:03:30Z, unrelated), PRIME_GEOMETRY.md c633efb8, manager BOARD latest M71 and PG70 8df8c3cd683f4e08cc0479d0200447e33b909428 inspected. PG70 established local barrier for a single carrier and uniform free shape. Manager explicitly assigns local shape-wave barrier; here shape is local displacement strain and two competing coherent polarization envelopes exchange population through Rabi term. No overlap with central-pair assembly or passive receiver. Historical cone and logarithmic discussions present as recovered excerpts in current context; full transcripts not available. No prior files or gates altered.

Model: normalized lattice spacing a, time in independent frequency units, field density in independent reference units; all coefficients dimensionless after rescaling. Periodic one-dimensional N-site chain. Complex envelopes psi1,psi2 represent two competing local polarizations or wave families (not identified with prime labels). Real displacement h_j and velocity v_j, strain q_j=(h_(j+1)-h_j)/a, so mean strain fixed to zero. Forward difference grad and periodic Laplacian L=div grad. n=|psi1|²+|psi2|², s=|psi1|²-|psi2|². Energy per site averaged:
H=avg[D sum_i |grad psi_i|²+g n²/2+u s²/2-2J Re(conj psi1 psi2)+lambda q s+K_j q²/2+C|grad q|²/2+M v²/2].
Alternative bending dispersion replaces gradient energy by D sum_i |L psi_i|², all else unchanged. i dpsi/dt = variation with respect to conjugate field (using per-site, not averaged derivative); M hddot=div(K q-C L q+lambda s). Reciprocal strain coupling follows from same Hamiltonian, not externally driven. H, Q=avg n and P=avg M v exactly conserved by autonomous action, common U(1), and constant displacement shift. For numerical convenience rotate by chemical potential mu=g rho-J; does not alter H,Q,P. Individual polarization charges are not conserved. No prime data, zeta, logarithmic levels or fitted constants enter. Phenomenological model, not derived from microscopic electrodynamics.

Exact sufficient global stability condition: if min K_j>0 and lambda²<=u min K_j, complete square K_j(q+lambda s/K_j)²/2+(u-lambda²/K_j)s²/2. Also -2J Re(conj psi1 psi2)>=-J n. At fixed Q=rho, Jensen gives H>=g rho²/2-J rho; homogeneous equal-phase equal populations and zero strain attain this bound. For strict inequality and positive D,g,J, this controls gradients, spin imbalance, strain, relative phase and mechanical velocity through energy excess; global conserved barrier for finite lattice (not a continuum PDE theorem). It is sufficient, not the sharp linear threshold.

Sharp linear result for constant K=1 (general K>0 insert K in formulas): symmetric background psi1=psi2=sqrt(rho/2) in rotating frame, h=0. Write antisymmetric perturbation (delta psi1-delta psi2)/sqrt(2)=x+i y, s=2 sqrt(rho) x at linear order. For Fourier label k, squared discrete wave number w=4 sin²(pi k/N)/a²; epsilon=D w^(p/2), p=2 or 4. Let A=epsilon+2J, B=A+2u rho. Then xdot=A y, ydot=-B x-lambda sqrt(rho) q. Strain obeys qddot=-w(K+Cw)q/M-2lambda sqrt(rho) w x/M. Thus (x,q)ddot=-S(x,q) with S=[[AB,A lambda sqrt(rho)],[2lambda sqrt(rho) w/M,w(K+Cw)/M]]. For w>0, S is similar to real symmetric matrix (also when lambda=0 by direct diagonal form), positive trace, determinant A w [B(K+Cw)-2lambda²rho]/M. Squared frequency branches are (AB+d ± sqrt((AB-d)²+8 A lambda²rho w/M))/2, d=w(K+Cw)/M. Therefore an exact exponentially growing mode exists iff
2 lambda²rho > (D w^(p/2)+2J+2u rho)(K+Cw).
For w=0 periodic strain vanishes, polarization mode stable with frequency²=2J(2J+2u rho). With all D,J,u,C,K,M positive, RHS increases strictly with w. Unstable w form a single interval, growth rate tends to zero at w=0 and at continuous cutoff; no disjoint prime-selected bands. Finite aperture first unstable mode is k=1 (and its negative partner). As aperture changes, fastest integer label shifts, while physical w tends to a material-dependent maximum. This is a physical wavelength selector, not a mechanism for the prime exponent cone or critical-line spectrum. Symmetric density sector decouples at linear order and is stable for g,D>0; its amplitude and phase give frequency²=epsilon(epsilon+2g rho). No claim of nonlinear saturation or eventual equilibrium pattern.

Numerical experiment: independent broadband seeded real/imaginary and displacement/velocity perturbations, no selected Fourier carrier beyond uniform polarization background. All 5 cases use identical raw initial perturbations; mean displacement and velocity removed. RK4 full nonlinear lattice, two timesteps each, 24 time units, sample energy/Q/P and RMS spin each unit time; compare final complex Fourier x vector to independent analytic linear propagation using two spectral projectors and actual initial x,y,q,qdot. Error is relative Euclidean norm, not a rigorous enclosure. Coarse/fine spin trace absolute difference only, not full field error. Controls: subthreshold lambda=.35, zero coupling, p=4 bending, elastic coefficients with alternating ±.15 plus seeded uniform ±.1 variation (not iid pure random). These are independent constitutive controls, not matched dispersion or energy. No linear homogeneous-spectrum comparison for heterogeneous control. First execution used unrestricted FFT index for fastest mode and reported 61=-3; replay restricts to 1..N/2 to remove sign ambiguity and adds aperture scan, with same integrated measurements. Aperture scan is analytic discrete spectrum evaluated numerically, not extra nonlinear runs. Exact model conservation checked numerically, no external CI replay. Units: lambda and K independently calibratable; p=4 coefficient D has different dimensional units before nondimensionalization. Selected constants illustrative only; no physical values fitted.

Physical prediction: in a periodic elastic medium with two coherently coupled polarization populations, independently measure D,J,u,rho,K,C,M,lambda and preparation, excite broadband weak perturbations and release without drive. Measure spin-density Fourier amplitudes and strain simultaneously; onset and growth rate predicted by dispersion above. Suppression with weak/zero reciprocal coupling; shift in selected wave number when dispersion or elastic gradient stiffness changes; shift in integer label with physical circumference while calibrated material held fixed. Check total charge and energy, elastic momentum, actual boundary constraint and damping. No real apparatus calibration, spatial continuum refinement or nonlinear domain coarsening established. Initial coherent balanced background prepared, not a spontaneous vacuum or mode hierarchy. This does not exclude other mechanisms for arithmetic; it retires interpreting ordinary strain instability as prime selection. Arithmetic cone is formal and not identified with physical spacetime.

Replay receipt (executed in local JS runtime):
```json
{
  "rows": [
    {
      "c": {
        "name": "stable",
        "lambda": 0.35,
        "p": 2
      },
      "ref": 1.1211155217683987e-9,
      "dt": 0.005,
      "maxH": 5.6066262743570405e-15,
      "maxQ": 1.6653345369377348e-15,
      "maxP": 1.998468359928115e-20,
      "linearError": 0.00006513072665519598,
      "unstable": 0,
      "fast": null,
      "rate": 0,
      "peak": 21,
      "spin0": 0.00001903917800089427,
      "spinEnd": 0.0000223229410471263,
      "coarseH": 1.701971896750365e-13,
      "coarseQ": 1.3766765505351941e-14
    },
    {
      "c": {
        "name": "unstable",
        "lambda": 0.85,
        "p": 2
      },
      "ref": 2.4122433340238595e-10,
      "dt": 0.005,
      "maxH": 5.9396931817445875e-15,
      "maxQ": 1.2212453270876722e-15,
      "maxP": 1.4566319714813796e-19,
      "linearError": 0.00004413655220199868,
      "unstable": 4,
      "fast": 3,
      "rate": 0.302042045273789,
      "peak": 3,
      "spin0": 0.00001903917800089427,
      "spinEnd": 0.006187213140917904,
      "coarseH": 1.886268918838141e-13,
      "coarseQ": 1.5210055437364645e-14
    },
    {
      "c": {
        "name": "uncoupled",
        "lambda": 0,
        "p": 2
      },
      "ref": 8.552642438868266e-10,
      "dt": 0.005,
      "maxH": 4.9960036108132044e-15,
      "maxQ": 7.771561172376096e-16,
      "maxP": 2.956674381509542e-20,
      "linearError": 0.00007197016563251827,
      "unstable": 0,
      "fast": null,
      "rate": 0,
      "peak": 31,
      "spin0": 0.00001903917800089427,
      "spinEnd": 0.000021750661788746027,
      "coarseH": 1.6253665080512292e-13,
      "coarseQ": 1.3211653993039363e-14
    },
    {
      "c": {
        "name": "bending",
        "lambda": 0.85,
        "p": 4
      },
      "ref": 1.065293412470797e-7,
      "dt": 0.001,
      "maxH": 1.901167001605586e-10,
      "maxQ": 1.121103210266483e-12,
      "maxP": 7.318099966481138e-19,
      "linearError": 0.00006854194387289,
      "unstable": 4,
      "fast": 3,
      "rate": 0.342267807125537,
      "peak": 3,
      "spin0": 0.00001903917800089427,
      "spinEnd": 0.012852269452058324,
      "coarseH": 5.271804576212347e-9,
      "coarseQ": 3.118938440849206e-11
    },
    {
      "c": {
        "name": "random elastic",
        "lambda": 0.85,
        "p": 2,
        "random": true
      },
      "ref": 2.497351637553019e-10,
      "dt": 0.005,
      "maxH": 6.161737786669619e-15,
      "maxQ": 1.4432899320127035e-15,
      "maxP": 1.7615638324929277e-19,
      "linearError": null,
      "unstable": null,
      "fast": null,
      "rate": null,
      "peak": 3,
      "spin0": 0.00001903917800089427,
      "spinEnd": 0.006438174961184463,
      "coarseH": 1.8798851364465463e-13,
      "coarseQ": 1.454392162258955e-14
    }
  ],
  "aperture": [
    {
      "n": 32,
      "fast": 1,
      "kappa": 0.3920685613182424,
      "rate": 0.2726973267025545
    },
    {
      "n": 64,
      "fast": 3,
      "kappa": 0.586921897821447,
      "rate": 0.302042045273789
    },
    {
      "n": 96,
      "fast": 4,
      "kappa": 0.5221047688802063,
      "rate": 0.3001550162257443
    },
    {
      "n": 128,
      "fast": 6,
      "kappa": 0.586921897821447,
      "rate": 0.302042045273789
    },
    {
      "n": 160,
      "fast": 7,
      "kappa": 0.5480493667278721,
      "rate": 0.3019591447713936
    },
    {
      "n": 192,
      "fast": 9,
      "kappa": 0.586921897821447,
      "rate": 0.302042045273789
    },
    {
      "n": 256,
      "fast": 12,
      "kappa": 0.586921897821447,
      "rate": 0.302042045273789
    }
  ],
  "seed": 711204,
  "N": 64,
  "a": 0.5,
  "T": 24,
  "runs": 10
}
```

Reproduce with node:
```javascript
function certificate(){
const N=64,a=.5,rho=1,D=.7,J=.2,g=.8,u=.15,C=.2,M=1,T=24;
let seed=711204;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)*2-1;
const init=Array.from({length:6*N},(_,j)=>2e-5*rnd()+(j<N||j>=2*N&&j<3*N?Math.sqrt(rho/2):0));
const lap=(x,j,o=0)=>(x[o+(j+1)%N]+x[o+(j+N-1)%N]-2*x[o+j])/a**2;
const cases=[{name:"stable",lambda:.35,p:2},{name:"unstable",lambda:.85,p:2},{name:"uncoupled",lambda:0,p:2},{name:"bending",lambda:.85,p:4},{name:"random elastic",lambda:.85,p:2,random:true}];
const ks=Array.from({length:N},(_,j)=>1+(j%2?1:-1)*.15+.1*rnd());
function modes(k,c,spacing=a,n=N){
 let w=4*Math.sin(Math.PI*k/n)**2/spacing**2,A=D*w**(c.p/2)+2*J,B=A+2*u*rho,b=A*c.lambda*Math.sqrt(rho),d=w*(1+C*w)/M,f=2*c.lambda*Math.sqrt(rho)*w/M,aa=A*B,disc=Math.hypot(aa-d,2*Math.sqrt(b*f)),lo=(aa+d-disc)/2,hi=(aa+d+disc)/2;
 return {w,A,B,b,d,f,aa,disc,lo,hi,rate:k===0?0:Math.sqrt(Math.max(0,-lo))};
}
function run(c,dt){
const K=c.random?ks:Array(N).fill(1),lam=c.lambda,mu=g*rho-J;
let z=Float64Array.from(init),r=new Float64Array(z.length),k1=r.slice(),k2=r.slice(),k3=r.slice(),k4=r.slice(),tmp=r.slice(),q=new Float64Array(N),stress=q.slice(),L=[q.slice(),q.slice(),q.slice(),q.slice()];
for(let o of [4*N,5*N]){let m=0;for(let j=0;j<N;j++)m+=z[o+j]/N;for(let j=0;j<N;j++)z[o+j]-=m}
function deriv(x,out){
 for(let j=0;j<N;j++){q[j]=(x[4*N+(j+1)%N]-x[4*N+j])/a;for(let b=0;b<4;b++)L[b][j]=lap(x,j,b*N)}
 for(let j=0;j<N;j++){let A=x[j],B=x[N+j],F=x[2*N+j],G=x[3*N+j],n1=A*A+B*B,n2=F*F+G*G,nn=n1+n2,s=n1-n2,V1=g*nn+u*s+lam*q[j]-mu,V2=g*nn-u*s-lam*q[j]-mu;
 const disp=b=>c.p===2?-D*L[b][j]:D*lap(L[b],j);
 out[j]=disp(1)+V1*B-J*G;out[N+j]=-disp(0)-V1*A+J*F;out[2*N+j]=disp(3)+V2*G-J*B;out[3*N+j]=-disp(2)-V2*F+J*A;out[4*N+j]=x[5*N+j];stress[j]=K[j]*q[j]-C*lap(q,j)+lam*s;}
 for(let j=0;j<N;j++)out[5*N+j]=(stress[j]-stress[(j+N-1)%N])/(M*a);
}
function obs(x){let H=0,Q=0,P=0,spin=0;for(let j=0;j<N;j++){let A=x[j],B=x[N+j],F=x[2*N+j],G=x[3*N+j],nn=A*A+B*B+F*F+G*G,s=A*A+B*B-F*F-G*G,qp=(x[4*N+(j+1)%N]-x[4*N+j])/a,qm=(x[4*N+j]-x[4*N+(j+N-1)%N])/a,e=0;for(let b=0;b<4;b++)e+=c.p===2?D*((x[b*N+(j+1)%N]-x[b*N+j])/a)**2:D*lap(x,j,b*N)**2;
 H+=(e+g/2*nn**2+u/2*s*s-2*J*(A*F+B*G)+lam*qp*s+K[j]/2*qp**2+C/2*((qp-qm)/a)**2+M/2*x[5*N+j]**2)/N;Q+=nn/N;P+=M*x[5*N+j]/N;spin+=s*s/N;}return {H,Q,P,spin:Math.sqrt(spin)}}
function fftSpin(x){let xk=[],qk=[],yk=[],vk=[];for(let k=0;k<N;k++){let xx=[0,0],yy=[0,0],qq=[0,0],vv=[0,0];for(let j=0;j<N;j++){let co=Math.cos(2*Math.PI*k*j/N)/N,si=-Math.sin(2*Math.PI*k*j/N)/N,sp=(x[j]-x[2*N+j])/Math.SQRT2,sy=(x[N+j]-x[3*N+j])/Math.SQRT2,st=(x[4*N+(j+1)%N]-x[4*N+j])/a,sv=(x[5*N+(j+1)%N]-x[5*N+j])/a;xx[0]+=co*sp;xx[1]+=si*sp;yy[0]+=co*sy;yy[1]+=si*sy;qq[0]+=co*st;qq[1]+=si*st;vv[0]+=co*sv;vv[1]+=si*sv}xk.push(xx);yk.push(yy);qk.push(qq);vk.push(vv)}return {xk,yk,qk,vk}}
const b0=obs(z),base=fftSpin(z);let maxH=0,maxQ=0,maxP=0,trace=[];
const steps=Math.round(T/dt);
for(let j=0;j<=steps;j++){if(j%Math.round(1/dt)===0){let b=obs(z);maxH=Math.max(maxH,Math.abs(b.H-b0.H));maxQ=Math.max(maxQ,Math.abs(b.Q-b0.Q));maxP=Math.max(maxP,Math.abs(b.P-b0.P));trace.push(b.spin)}if(j===steps)break;
 deriv(z,k1);for(let i=0;i<z.length;i++)tmp[i]=z[i]+dt/2*k1[i];deriv(tmp,k2);for(let i=0;i<z.length;i++)tmp[i]=z[i]+dt/2*k2[i];deriv(tmp,k3);for(let i=0;i<z.length;i++)tmp[i]=z[i]+dt*k3[i];deriv(tmp,k4);for(let i=0;i<z.length;i++)z[i]+=dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]);}
let end=fftSpin(z),err=0,den=0,growth=[],amps=[];
function scalar(l,t){if(Math.abs(l)<1e-12)return [1,t];if(l>0){let v=Math.sqrt(l);return [Math.cos(v*t),Math.sin(v*t)/v]}let v=Math.sqrt(-l);return [Math.cosh(v*t),Math.sinh(v*t)/v]}
for(let k=0;k<N;k++){let {A,b,aa,disc,lo,hi,rate}=modes(k,c);growth.push(rate);amps.push(Math.hypot(...end.xk[k]));if(c.random)continue;
 const [cl,sl]=scalar(lo,T),[ch,sh]=scalar(hi,T);
 for(let i=0;i<2;i++){let x=base.xk[k][i],y=base.yk[k][i],q=base.qk[k][i],v=base.vk[k][i],xd=A*y,pred;
 if(k===0||disc<1e-12||lam===0){let [co,sn]=scalar(aa,T);pred=co*x+sn*xd}else{let xl=((hi-aa)*x-b*q)/disc,vl=((hi-aa)*xd-b*v)/disc;pred=cl*xl+sl*vl+ch*(x-xl)+sh*(xd-vl)}
 err+=(end.xk[k][i]-pred)**2;den+=pred*pred;}}
let positive=growth.slice(1,N/2+1),unstable=positive.filter(x=>x>1e-8).length,fast=positive.indexOf(Math.max(...positive))+1,peak=amps.slice(1,N/2+1).indexOf(Math.max(...amps.slice(1,N/2+1)))+1;
if(!Number.isFinite(maxH)||maxH>2e-7||maxQ>2e-7||maxP>1e-10)throw Error(JSON.stringify({c,maxH,maxQ,maxP}));
return {dt,maxH,maxQ,maxP,linearError:c.random?null:Math.sqrt(err/den),unstable:c.random?null:unstable,fast:c.random||!unstable?null:fast,rate:c.random?null:growth[fast],peak,spin0:b0.spin,spinEnd:obs(z).spin,trace};
}
let rows=[];for(let c of cases){let dt=c.p===4?.002:.01,aa=run(c,dt),bb=run(c,dt/2),ref=Math.max(...aa.trace.map((v,i)=>Math.abs(v-bb.trace[i])));if(bb.linearError!==null&&bb.linearError>.03)throw Error(JSON.stringify({c,bb,ref}));if(ref>1e-5)throw Error(JSON.stringify({c,ref}));rows.push({c,ref,...Object.fromEntries(Object.entries(bb).filter(([k])=>k!=="trace")),coarseH:aa.maxH,coarseQ:aa.maxQ})}
if(rows[1].spinEnd<100*rows[1].spin0||rows[0].spinEnd>3*rows[0].spin0||rows[2].spinEnd>3*rows[2].spin0)throw Error("unexpected growth controls");
let aperture=[];for(let n of [32,64,96,128,160,192,256]){let r=Array.from({length:n/2},(_,i)=>modes(i+1,cases[1],a,n));let fast=r.reduce((best,v,i)=>v.rate>r[best].rate?i:best,0);aperture.push({n,fast:fast+1,kappa:Math.sqrt(r[fast].w),rate:r[fast].rate})}
return {rows,aperture,seed:711204,N,a,T,runs:10};
}
console.log(JSON.stringify(certificate(),null,2));
```

Manager handoff: compare this local strain threshold with M71 central-force assembly; distinct mechanism and no arithmetic signal. Audit variation conventions, zero mean strain and exact determinant; do not classify arbitrary FFT integer as prime emergence. Next: move beyond the linear-onset regime to nonlinear domain formation with conserved total population and assess whether coarsening produces a material-independent scale ratio rather than ordinary elastic length. No schedule change.
