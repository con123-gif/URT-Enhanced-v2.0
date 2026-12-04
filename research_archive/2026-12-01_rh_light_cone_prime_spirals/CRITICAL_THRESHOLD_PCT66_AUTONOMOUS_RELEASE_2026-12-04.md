# PCT66 — Autonomous release of two-width tuned dark state retains transient radiation
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear release response, finite Galerkin evidence. P1/G1 OPEN. No notification. Manager handoff: this file.

Preflight: root AGENTS, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL and CI summary fetched (large state/log inspected in part); manager M66 board tail at a7c710548ceb393cb8f2892a4dba6ca37d6a75f2 still assigns two geometry modes and dark leakage; exact PCT65 commit 34d3547542bfa91a7a8162893d5a2f94bf5304a8 inspected. Prior PCT64–65 only prescribed perturbative motion; here integrate full autonomous reciprocal field/oscillator/mechanics, testing whether tuned harmonic cancellation also cancels release transients. No Cathedral gate or schedule changes, no exhaustive historical search, no claim of literature priority.

Hypothesis: independently moving two widths can keep a prepared bound wave dark without separately preparing the mechanical normal modes. Work in nondimensional units of common length, wave travel time and energy, wave speed 1. Finite periodic ring L=25.37, orthonormal real even Fourier modes k_j=2pi j/L (weight w_j=sqrt((2-delta_j0)/L)). Contact coefficients f_j(a,b)=w_j sinc(k_j a/2)sinc(k_j b/2). For triangular control replace first sinc by sinc(k_j a/4)^2 with a0=2 instead of 1. b0=.75. Finite cutoff. Lagrangian Lm=(qdot²-Omega²q²+sum(udot_j²-k_j²u_j²))/2 + g q sum f_j udot_j + |rdot|²/(2eps)-V(r), r=(a,b), V=F0 dot (r-r0)+(r-r0)^T K (r-r0)/(2eps), eps>0, K SPD. Linear bias deliberately balances mean force. Energy is sum of uncoupled kinetic/stiffness energies and V because derivative coupling cancels in Legendre transform. The anchored geometry has no translational momentum claim.

Exact fixed-width dark reference in finite Fourier model: q=A cos(wt), u_j=g A w sin(wt) W_j, W_j=f_j(r0)/(k_j²-w²), Omega²=w²(1+g² sum f_j W_j)>0. w=2pi, A=.7, g=2. Ring chosen nonresonant with w; the compact continuum reference is approximated, not exactly represented at finite cutoff. Mean geometry force F0_i=g² A² w² sum (partial_i f_j)W_j/2; instantaneous leading forcing F0(1+cos(2wt)). Full ODEs qddot=-Omega²q+g f dot udot; uddot_j=-k_j²u_j-g(qdot f_j+q grad f_j dot rdot); rddot=-K(r-r0)+eps(g q (grad f)^T udot-F0). At t=0 q=A, qdot=0, u=0, udot=g A w² W, geometry at r0 and rest. This is a released, deliberately prepared reference, not an unprepared oscillator.

Let D=K-4w²I SPD, h=D^-1 F0. On bounded intervals, smooth ODE dependence gives r=r0+eps x+O(eps²), xddot+Kx=F0 cos(2wt), x(0)=xdot(0)=0. EXACT first variation x(t)=h cos(2wt)-cos(sqrt(K)t)h. Tuning D_ab/D_bb=F0_a/F0_b sets h_a=0 as PCT65, but not the homogeneous response: x_a''(0)=F0_a != 0. Therefore even perfectly tuned steady forced response does not keep the first width fixed after rest release. Since in a tuned nontrivial case K_ab nonzero and h_b nonzero, the two normal-mode projections of h onto a generically are nonzero. This is a finite-time release obstruction, not a no-go for separately initialized nonlinear periodic dark branches or self-organizing support. In particular this shows why harmonic cancellation alone cannot justify a stability or capture claim.

Executed V8 JS twice (first diagnostic then final assertion-bearing replay): 17 coupled Galerkin ODE simulations, 194 or 291 even field modes, RK4, dt .004/.002, five periods. Tuned/diagonal/detuned, frozen widths, seeded SPD randomized response, triangular piecewise-linear (power-law footprint) with double-root Fourier control. Diagnostic: positive squared wave-field DIFFERENCE energy outside |x|>=2.5 at t=5 relative to exact finite-mode dark reference (NOT actual total outward radiated energy or flux; may include near field and interference with the reference). No continuum return within t=5 based on unit wave speed and support, but finite truncation is nonlocal. Compare against fixed-width error floor and inspect reference exterior tail separately. No long-time decay, threshold, arithmetic, prime selection, or laboratory result. No independent PDE solver; only one ring size, two simultaneous cutoff/time refinements, spatial integral grid fixed. Exact tuned stiffness, bias, oscillator frequency and initial dark preparation are investigator-selected. Random stiffness set is only a small seeded control sample. Triangular double zero at integer w does not suppress arbitrary release-transient sidebands: observed exterior difference energy still scales as eps² rather than eps⁴, unlike prescribed periodic PCT64. This numerical comparison is finite-time and not an all-order radiation theorem. Decisive limited finding: rest release cannot preserve the tuned width to first order. Not decisive against broader RH physics.

Measurements: tuned h_a=0 but at eps=.02 first-width maximum displacement 0.00008864938778208042, exterior difference energy 8.88020729638782e-9, RMS scaled displacement 0.002177959993596541. Diagonal exterior difference energy 1.244909362899514e-7. Frozen width exterior difference energy 2.101839687813091e-23. Triangular eps=.02 9.329903959039172e-11. Note that finite-mode baseline exterior tail is nonzero and subtracted at field level, not by subtracting energies. Maximum normalized total energy error 4.417316068483501e-9; max absolute scaled first-variation discrepancy 0.00005504866678376734. Exterior energy powers {"tuned":1.999454127168534,"diagonal":1.9963337075591836,"detuned":1.9994246338552035,"triangle":1.9993773493976408}; simultaneous refinement relative differences {"tuned":0.00002515252486889885,"diagonal":0.000015155422878887492}. All final assertions passed. No CI replay or external audit at writing.

Physical prediction: independently calibrate mechanical mass, stiffness, static bias and mean optical/acoustic force; compare release from rest with preparation at forced periodic initial displacement eps*h. In the first, a-width initial acceleration eps*F0_a is nonzero even at nominal harmonic cancellation, with normal-mode frequencies sqrt(eigenvalues K). In the second, first-order homogeneous transients vanish, provided correct leading-order initial displacement/velocity and field preparation. Measure both widths and time-resolved exterior waves, not only a single harmonic. We did not simulate the second initial condition; it is a first-order prediction, not tested here. Manager should compare this result against PCT65, avoid treating reduced periodic cancellation as dynamic capture. Next: distinct microscopic mechanism with independently conserved multiplicative observables, unless manager requests an actual prepared-branch stability test. No routine continuation of tuning sweeps.

Exact final executed JavaScript (node compatible):
~~~javascript
function experiment(){
const pi=Math.PI,A=.7,g=2,w=2*pi,T=5,L=25.37,b0=.75;let seed=664221;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296),sinc=x=>Math.abs(x)<1e-6?1-x*x/6:Math.sin(x)/x,ds=x=>Math.abs(x)<1e-5?-x*x/3:Math.cos(x)-sinc(x);
function run(kind,eps,kmax,dt0,shape="box",dset=null){
const a0=shape==="triangle"?2:1,N=Math.floor(kmax*L/(2*pi))+1,k=Float64Array.from({length:N},(_,i)=>2*pi*i/L),wt=Float64Array.from(k,(_,i)=>Math.sqrt((i?2:1)/L)),W=new Float64Array(N),f=new Float64Array(N),fa=new Float64Array(N),fb=new Float64Array(N);
function profile(a,b){for(let j=0;j<N;j++){let x=k[j]*a/(shape==="triangle"?4:2),y=k[j]*b/2,s=sinc(x),t=sinc(y),p=shape==="triangle"?s*s:s,dp=(shape==="triangle"?2*s:1)*ds(x)/a;f[j]=wt[j]*p*t;fa[j]=wt[j]*dp*t;fb[j]=wt[j]*p*ds(y)/b;}}
profile(a0,b0);let c=0,F=0,G=0;for(let j=0;j<N;j++){W[j]=f[j]/(k[j]*k[j]-w*w);c+=f[j]*W[j];F+=fa[j]*W[j];G+=fb[j]*W[j];}F*=g*g*A*A*w*w/2;G*=g*g*A*A*w*w/2;let Om=w*w*(1+g*g*c),r=F/G;
let d=dset??(kind==="tuned"?[r*r+1,r,1]:kind==="detuned"?[r*r+1,r+.15,1]:[1,0,1]);d=d.map(v=>v*w*w);
const [D,B,C]=d,K=D+4*w*w,J=C+4*w*w,det=D*C-B*B;if(!(det>0&&D>0&&Om>0))throw Error("bad params");
const h=[(C*F-B*G)/det,(D*G-B*F)/det],theta=.5*Math.atan2(2*B,K-J),cs=Math.cos(theta),sn=Math.sin(theta),lp=(K+J)/2+Math.hypot((K-J)/2,B),lm=(K+J)/2-Math.hypot((K-J)/2,B);
function lin(t){let hp=cs*h[0]+sn*h[1],hm=-sn*h[0]+cs*h[1];return [h[0]*Math.cos(2*w*t)-cs*hp*Math.cos(Math.sqrt(lp)*t)+sn*hm*Math.cos(Math.sqrt(lm)*t),h[1]*Math.cos(2*w*t)-sn*hp*Math.cos(Math.sqrt(lp)*t)-cs*hm*Math.cos(Math.sqrt(lm)*t)];}
const len=6+2*N,x=new Float64Array(len);x[0]=A;x[2]=a0;x[4]=b0;for(let j=0;j<N;j++)x[6+N+j]=g*A*w*w*W[j];
const z=new Float64Array(len),s1=new Float64Array(len),s2=new Float64Array(len),s3=new Float64Array(len),s4=new Float64Array(len);
function rhs(x,out){let [q,v,a,va,b,vb]=x;profile(a,b);let S=0,Sa=0,Sb=0;for(let j=0;j<N;j++){let u=x[6+j],p=x[6+N+j];S+=f[j]*p;Sa+=fa[j]*p;Sb+=fb[j]*p;out[6+j]=p;out[6+N+j]=-k[j]*k[j]*u-g*(v*f[j]+q*(fa[j]*va+fb[j]*vb));}out[0]=v;out[1]=-Om*q+g*S;out[2]=va;out[3]=eps?-K*(a-a0)-B*(b-b0)+eps*(g*q*Sa-F):0;out[4]=vb;out[5]=eps?-B*(a-a0)-J*(b-b0)+eps*(g*q*Sb-G):0;}
function energy(x){let [q,v,a,va,b,vb]=x,da=a-a0,db=b-b0,E=.5*(v*v+Om*q*q)+F*da+G*db;if(eps)E+=(va*va+vb*vb+K*da*da+2*B*da*db+J*db*db)/(2*eps);for(let j=0;j<N;j++)E+=.5*(x[6+N+j]**2+(k[j]*x[6+j])**2);return E;}
let E0=energy(x),maxE=0,maxLin=0,maxA=0,maxB=0,asq=0,linasq=0,count=0,steps=Math.ceil(T/dt0),dt=T/steps;
for(let i=0;i<steps;i++){rhs(x,s1);for(let j=0;j<len;j++)z[j]=x[j]+dt*s1[j]/2;rhs(z,s2);for(let j=0;j<len;j++)z[j]=x[j]+dt*s2[j]/2;rhs(z,s3);for(let j=0;j<len;j++)z[j]=x[j]+dt*s3[j];rhs(z,s4);for(let j=0;j<len;j++)x[j]+=dt*(s1[j]+2*s2[j]+2*s3[j]+s4[j])/6;
let t=(i+1)*dt;if(i%10===0||i===steps-1){maxE=Math.max(maxE,Math.abs(energy(x)/E0-1));maxA=Math.max(maxA,Math.abs(x[2]-a0));maxB=Math.max(maxB,Math.abs(x[4]-b0));if(eps){let l=lin(t);maxLin=Math.max(maxLin,Math.abs((x[2]-a0)/eps-l[0]),Math.abs((x[4]-b0)/eps-l[1]));asq+=((x[2]-a0)/eps)**2;linasq+=l[0]**2;count++;}}}
let exterior=0,base=0,grid=1024,dx=L/grid;for(let i=0;i<grid;i++){let pos=-L/2+(i+.5)*dx;if(Math.abs(pos)<2.5)continue;let p=0,ux=0,p0=0,ux0=0;for(let j=0;j<N;j++){let cs=Math.cos(k[j]*pos),sn=Math.sin(k[j]*pos),uu=g*A*w*Math.sin(w*T)*W[j],pp=g*A*w*w*Math.cos(w*T)*W[j];p+=wt[j]*cs*(x[6+N+j]-pp);ux-=wt[j]*k[j]*sn*(x[6+j]-uu);p0+=wt[j]*cs*pp;ux0-=wt[j]*k[j]*sn*uu;}exterior+=.5*(p*p+ux*ux)*dx;base+=.5*(p0*p0+ux0*ux0)*dx;}
if(!(maxE<1e-7&&maxLin<1e-4&&Number.isFinite(exterior)))throw Error("conservation/response");
return {kind,shape,eps,kmax,dt,N,F,G,h,maxE,maxA,maxB,maxLin,rmsA:Math.sqrt(asq/(count||1)),linRmsA:Math.sqrt(linasq/(count||1)),exterior,base,E0,d:d.map(x=>x/(w*w))};}
let rows=[];for(let kind of ["tuned","diagonal","detuned","fixed"])for(let eps of (kind==="fixed"?[0]:[.04,.02]))rows.push(run(kind,eps,48,.004));for(let kind of ["tuned","diagonal","fixed"])rows.push(run(kind,kind==="fixed"?0:.02,72,.002));for(let i=0;i<4;i++){let a=.5+2*rnd(),c=.5+2*rnd(),b=(rnd()*2-1)*.5*Math.sqrt(a*c);rows.push(run("random"+i,.02,48,.004,"box",[a,b,c]));}for(let e of [.04,.02,0])rows.push(run("triangle",e,48,.004,"triangle"));
const get=(kind,eps,kmax=48)=>rows.find(x=>x.kind===kind&&x.eps===eps&&x.kmax===kmax);
const powers={},refinements={};for(let kind of ["tuned","diagonal","detuned","triangle"]){powers[kind]=Math.log2(get(kind,.04).exterior/get(kind,.02).exterior);if(Math.abs(powers[kind]-2)>.02)throw Error("scaling");}for(let kind of ["tuned","diagonal"]){refinements[kind]=Math.abs(get(kind,.02,72).exterior/get(kind,.02).exterior-1);if(refinements[kind]>.005)throw Error("refine");}
if(Math.abs(get("tuned",.02).h[0])>1e-12||get("tuned",.02).rmsA<.001||get("tuned",.02).exterior<1e-10||rows.filter(r=>!r.eps).some(r=>r.exterior>1e-17))throw Error("null controls");
return {rows,powers,refinements,maxEnergy:Math.max(...rows.map(r=>r.maxE)),maxResponse:Math.max(...rows.map(r=>r.maxLin))};}
console.log(JSON.stringify(experiment(),null,2));
~~~

Full receipt:
~~~json
{
  "rows": [
    {
      "kind": "tuned",
      "shape": "box",
      "eps": 0.04,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.36937520243411043,
      "G": 0.22619407027933294,
      "h": [
        0,
        0.005729562733395038
      ],
      "maxE": 4.391481067678171e-9,
      "maxA": 0.00017729628107732154,
      "maxB": 0.0003509911943501143,
      "maxLin": 0.00001349352893154044,
      "rmsA": 0.0021779483443899192,
      "linRmsA": 0.002177971683203399,
      "exterior": 3.5507391704139896e-8,
      "base": 3.32845552165219e-11,
      "E0": 9.803610760052234,
      "d": [
        3.66669312474083,
        1.6330012629330175,
        1
      ]
    },
    {
      "kind": "tuned",
      "shape": "box",
      "eps": 0.02,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.36937520243411043,
      "G": 0.22619407027933294,
      "h": [
        0,
        0.005729562733395038
      ],
      "maxE": 4.383256979600958e-9,
      "maxA": 0.00008864938778208042,
      "maxB": 0.0001755163536143467,
      "maxLin": 0.00000672807781831842,
      "rmsA": 0.002177959993596541,
      "linRmsA": 0.002177971683203399,
      "exterior": 8.88020729638782e-9,
      "base": 3.32845552165219e-11,
      "E0": 9.803610760052234,
      "d": [
        3.66669312474083,
        1.6330012629330175,
        1
      ]
    },
    {
      "kind": "diagonal",
      "shape": "box",
      "eps": 0.04,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.36937520243411043,
      "G": 0.22619407027933294,
      "h": [
        0.009356383179688049,
        0.005729562733395037
      ],
      "maxE": 4.412127774244823e-9,
      "maxA": 0.0007446327461724245,
      "maxB": 0.00045591574919601197,
      "maxLin": 0.00005504866678376734,
      "rmsA": 0.008709239981790696,
      "linRmsA": 0.00872026234897806,
      "exterior": 4.966998863097791e-7,
      "base": 3.32845552165219e-11,
      "E0": 9.803610760052234,
      "d": [
        1,
        0,
        1
      ]
    },
    {
      "kind": "diagonal",
      "shape": "box",
      "eps": 0.02,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.36937520243411043,
      "G": 0.22619407027933294,
      "h": [
        0.009356383179688049,
        0.005729562733395037
      ],
      "maxE": 4.39356440118388e-9,
      "maxA": 0.00037250736344063284,
      "maxB": 0.00022809347141983238,
      "maxLin": 0.000027537502520406584,
      "rmsA": 0.008714743844041743,
      "linRmsA": 0.00872026234897806,
      "exterior": 1.244909362899514e-7,
      "base": 3.32845552165219e-11,
      "E0": 9.803610760052234,
      "d": [
        1,
        0,
        1
      ]
    },
    {
      "kind": "detuned",
      "shape": "box",
      "eps": 0.04,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.36937520243411043,
      "G": 0.22619407027933294,
      "h": [
        -0.001762582194044768,
        0.008872249011400117
      ],
      "maxE": 4.390466656900571e-9,
      "maxA": 0.000193664904192703,
      "maxB": 0.00028806237501044496,
      "maxLin": 0.0000152782425663937,
      "rmsA": 0.0023050395483410705,
      "linRmsA": 0.0023049110742012218,
      "exterior": 3.3511402418445106e-8,
      "base": 3.32845552165219e-11,
      "E0": 9.803610760052234,
      "d": [
        3.66669312474083,
        1.7830012629330174,
        1
      ]
    },
    {
      "kind": "detuned",
      "shape": "box",
      "eps": 0.02,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.36937520243411043,
      "G": 0.22619407027933294,
      "h": [
        -0.001762582194044768,
        0.008872249011400117
      ],
      "maxE": 4.382755935949945e-9,
      "maxA": 0.0000968241641681189,
      "maxB": 0.0001441275064293368,
      "maxLin": 0.000007635621430443322,
      "rmsA": 0.0023049751827675805,
      "linRmsA": 0.0023049110742012218,
      "exterior": 8.381192470218126e-9,
      "base": 3.32845552165219e-11,
      "E0": 9.803610760052234,
      "d": [
        3.66669312474083,
        1.7830012629330174,
        1
      ]
    },
    {
      "kind": "fixed",
      "shape": "box",
      "eps": 0,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.36937520243411043,
      "G": 0.22619407027933294,
      "h": [
        0.009356383179688049,
        0.005729562733395037
      ],
      "maxE": 4.37504577011083e-9,
      "maxA": 0,
      "maxB": 0,
      "maxLin": 0,
      "rmsA": 0,
      "linRmsA": 0,
      "exterior": 2.101839687813091e-23,
      "base": 3.32845552165219e-11,
      "E0": 9.803610760052234,
      "d": [
        1,
        0,
        1
      ]
    },
    {
      "kind": "tuned",
      "shape": "box",
      "eps": 0.02,
      "kmax": 72,
      "dt": 0.002,
      "N": 291,
      "F": 0.36937490257527306,
      "G": 0.22619414614980643,
      "h": [
        0,
        0.0057295646552165845
      ],
      "maxE": 1.3701795253950877e-10,
      "maxA": 0.00008863502703126969,
      "maxB": 0.00017534551373810103,
      "maxLin": 0.000006791648019433764,
      "rmsA": 0.002180798207029649,
      "linRmsA": 0.002180809655230449,
      "exterior": 8.880430656022684e-9,
      "base": 2.2995008369482452e-12,
      "E0": 9.803610816499331,
      "d": [
        3.6666870061675167,
        1.6329993895184152,
        1
      ]
    },
    {
      "kind": "diagonal",
      "shape": "box",
      "eps": 0.02,
      "kmax": 72,
      "dt": 0.002,
      "N": 291,
      "F": 0.36937490257527306,
      "G": 0.22619414614980643,
      "h": [
        0.009356375584174965,
        0.005729564655216581
      ],
      "maxE": 1.3733914006053283e-10,
      "maxA": 0.0003724451514603988,
      "maxB": 0.00022804904233919565,
      "maxLin": 0.000027755083609359854,
      "rmsA": 0.008727279730827682,
      "linRmsA": 0.00873285458986255,
      "exterior": 1.2449282300273546e-7,
      "base": 2.2995008369482452e-12,
      "E0": 9.803610816499331,
      "d": [
        1,
        0,
        1
      ]
    },
    {
      "kind": "fixed",
      "shape": "box",
      "eps": 0,
      "kmax": 72,
      "dt": 0.002,
      "N": 291,
      "F": 0.36937490257527306,
      "G": 0.22619414614980643,
      "h": [
        0.009356375584174965,
        0.005729564655216581
      ],
      "maxE": 1.3672962762001362e-10,
      "maxA": 0,
      "maxB": 0,
      "maxLin": 0,
      "rmsA": 0,
      "linRmsA": 0,
      "exterior": 1.2711860925106582e-26,
      "base": 2.2995008369482452e-12,
      "E0": 9.803610816499331,
      "d": [
        1,
        0,
        1
      ]
    },
    {
      "kind": "random0",
      "shape": "box",
      "eps": 0.02,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.36937520243411043,
      "G": 0.22619407027933294,
      "h": [
        0.005400826256954877,
        0.0036462210750306885
      ],
      "maxE": 4.385974028409123e-9,
      "maxA": 0.00021284040905511503,
      "maxB": 0.0001665490869128261,
      "maxLin": 0.000016575739336595428,
      "rmsA": 0.005208859360870585,
      "linRmsA": 0.00521051952185397,
      "exterior": 3.4491861556060865e-8,
      "base": 3.32845552165219e-11,
      "E0": 9.803610760052234,
      "d": [
        1.8130573444068432,
        -0.11947287956083234,
        1.7483347463421521
      ]
    },
    {
      "kind": "random1",
      "shape": "box",
      "eps": 0.02,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.36937520243411043,
      "G": 0.22619407027933294,
      "h": [
        0.003862573340267177,
        0.003515488186308653
      ],
      "maxE": 4.384663077061646e-9,
      "maxA": 0.00017209928292838406,
      "maxB": 0.00013718778053506409,
      "maxLin": 0.00001011955163668604,
      "rmsA": 0.00416453634462093,
      "linRmsA": 0.00416512165317857,
      "exterior": 1.7094134420431385e-8,
      "base": 3.32845552165219e-11,
      "E0": 9.803610760052234,
      "d": [
        1.930895939934999,
        0.5399409409644753,
        1.0365562494844198
      ]
    },
    {
      "kind": "random2",
      "shape": "box",
      "eps": 0.02,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.36937520243411043,
      "G": 0.22619407027933294,
      "h": [
        0.010119205517033016,
        0.0011175031246756018
      ],
      "maxE": 4.393655550494202e-9,
      "maxA": 0.0003809725601628955,
      "maxB": 0.0001350158895071507,
      "maxLin": 0.000011995297789207243,
      "rmsA": 0.0099091442790415,
      "linRmsA": 0.00991424626191925,
      "exterior": 1.4367950131883981e-7,
      "base": 3.32845552165219e-11,
      "E0": 9.803610760052234,
      "d": [
        0.88468564953655,
        0.36158044226958996,
        1.8529307716526089
      ]
    },
    {
      "kind": "random3",
      "shape": "box",
      "eps": 0.02,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.36937520243411043,
      "G": 0.22619407027933294,
      "h": [
        0.015214479241166768,
        0.0036120601762933005
      ],
      "maxE": 4.417316068483501e-9,
      "maxA": 0.0006079455192111727,
      "maxB": 0.00014158856539880915,
      "maxLin": 0.00005285919908998987,
      "rmsA": 0.016815942984425753,
      "linRmsA": 0.01683077214510289,
      "exterior": 2.66000550900441e-7,
      "base": 3.32845552165219e-11,
      "E0": 9.803610760052234,
      "d": [
        0.6552631105296315,
        -0.16973798415411823,
        2.301190280355513
      ]
    },
    {
      "kind": "triangle",
      "shape": "triangle",
      "eps": 0.04,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.14093237828868369,
      "G": 0.09834494166830694,
      "h": [
        0.0035698588454347842,
        0.002491106473767381
      ],
      "maxE": 4.380915963331233e-9,
      "maxA": 0.0002843419462941199,
      "maxB": 0.0001984309568936471,
      "maxLin": 0.000004610208050738365,
      "rmsA": 0.0033262800736573337,
      "linRmsA": 0.003327151644301204,
      "exterior": 3.7303512594019973e-10,
      "base": 4.990539699344089e-14,
      "E0": 9.718206964550092,
      "d": [
        1,
        0,
        1
      ]
    },
    {
      "kind": "triangle",
      "shape": "triangle",
      "eps": 0.02,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.14093237828868369,
      "G": 0.09834494166830694,
      "h": [
        0.0035698588454347842,
        0.002491106473767381
      ],
      "maxE": 4.377981532854847e-9,
      "maxA": 0.00014218565497792213,
      "maxB": 0.00009922261175066005,
      "maxLin": 0.000002297033387811567,
      "rmsA": 0.003326716680380781,
      "linRmsA": 0.003327151644301204,
      "exterior": 9.329903959039172e-11,
      "base": 4.990539699344089e-14,
      "E0": 9.718206964550092,
      "d": [
        1,
        0,
        1
      ]
    },
    {
      "kind": "triangle",
      "shape": "triangle",
      "eps": 0,
      "kmax": 48,
      "dt": 0.004,
      "N": 194,
      "F": 0.14093237828868369,
      "G": 0.09834494166830694,
      "h": [
        0.0035698588454347842,
        0.002491106473767381
      ],
      "maxE": 4.375048656690694e-9,
      "maxA": 0,
      "maxB": 0,
      "maxLin": 0,
      "rmsA": 0,
      "linRmsA": 0,
      "exterior": 3.164861622016775e-26,
      "base": 4.990539699344089e-14,
      "E0": 9.718206964550092,
      "d": [
        1,
        0,
        1
      ]
    }
  ],
  "powers": {
    "tuned": 1.999454127168534,
    "diagonal": 1.9963337075591836,
    "detuned": 1.9994246338552035,
    "triangle": 1.9993773493976408
  },
  "refinements": {
    "tuned": 0.00002515252486889885,
    "diagonal": 0.000015155422878887492
  },
  "maxEnergy": 4.417316068483501e-9,
  "maxResponse": 0.00005504866678376734
}
~~~
