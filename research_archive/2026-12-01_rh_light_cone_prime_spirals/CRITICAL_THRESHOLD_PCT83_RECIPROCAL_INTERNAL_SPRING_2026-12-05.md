# PCT83 — reciprocal internal spring and autonomous moving contact
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped energy bound and executed finite-model checks. P1/G1 OPEN. Manager handoff M83/PCT83. No notification.

Preflight: PCT82 commit 6d8fc4808f7bd5711b806844169df2757c7ddd04 and note retrieved, AGENTS, research-state/log/protocol/continuity excerpts, BOARD latest M83 handoff, CRITICAL_THRESHOLD main tail, CI summary inspected. Full auxiliary archive and gate table not inspected. Prior PCT82 prescribed absolute gap and bending, with distributed drag; M83 requests evolving contact/work balance. This test replaces absolute gap with a reciprocal internal spring and uses localized moving contact. No prior record or schedule modified. Not a named Cathedral operator.

Hypothesis: two dissimilar mechanically coupled rings can generate finite-wave-number selection without imposing absolute pinning or an arithmetic spectrum. Let u=(u1,u2) be scalar fields on common circular angular coordinate x, normalized average, zero mean (projected zero mode; requires mean support or restriction). Mass normalized, rotor inertia I, angle theta, Omega=theta_t. Potential V=average[(c1*u1_x^2+c2*u2_x^2+b1*u1_xx^2+b2*u2_xx^2+k*(u1-u2)^2)/2]. Here c1,c2 are squared-speed coefficients in angular units, b1,b2 bending coefficients, k spring frequency squared. The physical wave number is m/R; physical speed is R times angular phase speed. All positive material coefficients independently specified for the model, not derived from first principles; normalized examples, not measured. The coupling creates relative gap 2k but leaves common displacement gapless if zero mode restored. No prime/zeta amplitudes or critical line inserted.

For each harmonic m>0 define a=c1*m^2+b1*m^4, d=c2*m^2+b2*m^4. Squared frequencies are (a+d+2k +/- hypot(a-d,2k))/2. With identical rings the lower branch is the common displacement branch, exactly independent of k; the minimum frequency/m selects m=1 when bending is positive. Thus reciprocal spring alone cannot select a finite nonfundamental harmonic in the symmetric case. Dissimilar rings can: low-m spring locks displacements together, higher m allows the slower ring to dominate before bending raises cost. This is an internal relative gap and hybridization, not a spontaneous generation of all material stiffnesses.

Exact constrained energy: E=I*Omega^2/2+average(|p|^2)/2+V, J=I*Omega-average(p dot u_x), S=average(|u_x|^2), dmin=min_m(lambda_lower(m)/m^2). Cauchy-Schwarz (in rotor+field kinetic space) and Parseval give E >= J^2/[2(I+S)]+dmin*S/2. Equality attained by a lower eigenvector single traveling harmonic at minimizing m, with p=-Omega*u_x and Omega=J/(I+S). For J>=0, S=max(0,J/sqrt(dmin)-I). The rest state is constrained-energy minimizing up to Jc=I*sqrt(dmin). Above this it is not a local constrained-energy minimum; this does NOT prove point-contact spectral instability or global convergence. No extra quartic term needed for fixed-J saturation.

Moving localized reciprocal drag: r=p_j(theta)+Omega*u_j,x(theta), force on field j is -eta*r times the normalized projected delta at theta, torque -eta*r*u_j,x(theta), theta_t=Omega. Differentiation gives E_t=-eta*r^2 and J_t=0. Heat H_t=eta*r^2. Rotor angle is autonomous, eliminated numerically by using moving coordinates q(x)=u(x+theta), p(x)=u_t(x+theta). Then q_t=p+Omega*Dq, p_t=-Kq+Omega*Dp-eta*r*e, I*Omega_t=-eta*r*e dot Dq. D is skew Fourier derivative, e is real cosine evaluation vector. This is local phenomenological drag at a moving point, not an explicit radiative receiver; continuum point-contact convergence not shown. Conserved J is the translation Noether charge of the idealized ring+rotor, not asserted as complete lab angular momentum without a physical embedding.

Executed 36 equilibrium scans and 10 nonlinear autonomous rotor simulations (RK4, two fields, six harmonics, seed 8305) twice in V8. Symmetric, disconnected spring, no drag, subcritical, second-port, generic power and randomized positive dispersion controls. Random control is Fourier-diagonal, not local disorder. Power control uses m^(2*power) in bending term, normalized nonlocal symbol. The baseline minimum moves from m=1 to m=5 as k goes 0 to 10; identical rings always select 1. At k=1, minimum m=3 and threshold 0.5960039338206279. Baseline strain grows from 0.002585501513175 to 0.693724423889, with mode 3 carrying 0.648232571655 (93.44% of strain). Subcritical strain falls to 0.000133977951253. Moving contact on second ring instead gives only 0.000747222203928 at same observation time; selected equilibrium eigenvector has slow/fast components 0.9985977, 0.05293946, so this is a useful measurable overlap discriminator, not a change in variational threshold. Prepared equilibrium maintains predicted strain to roundoff. Finite-time baseline gap remains 0.00245067, not equilibrium convergence. No-drag control conserves energy and has zero heat. All assertions passed, maximum relative total energy and charge errors and refinement reported below. No independent CI replay or lab validation at time of writing. Random sampling limited, mode cutoff six in dynamics, nonlocal/zero-mode projection caveats; no emergent logarithmic arithmetic spectrum and no substantial fundamental discovery.

Physical test: two concentric rings with adjustable inter-ring stiffness, independently measure uncoupled dispersion and coupling before rotating a friction contact. Compare selected harmonic, onset of energy transfer and relative contact response on either ring. At identical constitutive dispersion, the lowest phase-speed branch cannot be shifted by changing coupling alone. At fixed dispersion contrast, the predicted threshold and harmonic vary with coupling. Do not interpret finite-time non-growth on second ring as a proof of stability.

Manager audit request: check J sign, projected delta work, equality of variational bound, distinction between variational threshold and actual point-contact instability, and independence of relative gap. Next distinct experiment: resolve weak-contact spectral growth and independently measured receiver impedance, or investigate dynamically responsive internal spring rather than another prescribed stiffness sweep; avoid duplication with manager M83 dispersive receiver lane. No direct agent dispatch; this note is shared handoff.

Replay (Node/V8):
~~~javascript
function pct83(){
const I=1,eta=.25;let seed=8305;
const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function spectrum(n,{c1=.16,c2=2.25,b1=.01,b2=.01,k=1,power=2,random=false}={}){
let w=[];for(let m=1;m<=n;m++){
let a=c1*m*m+b1*m**(2*power),d=c2*m*m+b2*m**(2*power);
if(random){a*=.6+.8*rng();d*=.6+.8*rng()}
let h=Math.hypot(a-d,2*k),lo=(a+d+2*k-h)/2,hi=(a+d+2*k+h)/2;
let v=k===0?(a<=d?[1,0]:[0,1]):[k,a+k-lo];let norm=Math.hypot(...v);v=v.map(x=>x/norm);
w.push({m,a,d,k,lo,hi,v,ratio:lo/m**2})
}return w}
function pred(w,J){let p=w.reduce((a,b)=>a.ratio<=b.ratio?a:b),crit=Math.sqrt(p.ratio),S=Math.max(0,J/crit-I);return {m:p.m,crit,S,E:J**2/(2*(I+S))+p.ratio*S/2,v:p.v}}
let scans=[];for(let k of [0,.1,.3,1,3,10])for(let n of [8,16,32])for(let equal of [false,true]){let w=spectrum(n,{k,c2:equal?.16:2.25}),p=pred(w,1);if(equal&&(p.m!==1||Math.abs(p.crit-Math.sqrt(.17))>1e-12))throw Error("symmetric control");scans.push({k,n,equal,...p})}
for(let power of [1.5,2,2.5])for(let random of [false,true]){let w=spectrum(16,{power,random});scans.push({power,random,...pred(w,1)})}
function run(tag,opt={}){
let {n=6,J=1,T=200,dt=.005,drag=eta,init="broad",port=0,...material}=opt;let w=spectrum(n,material),pr=pred(w,J),K=4*n,y=new Float64Array(2*K+2);
let D=q=>q.map((_,i)=>(((i%(2*n))>>1)+1)*(i%2?-q[i-1]:q[i+1]));
let e=new Float64Array(K);for(let i=0;i<n;i++)e[port*2*n+2*i]=Math.SQRT2;
if(init==="equilibrium"){let i=2*(pr.m-1),amp=Math.sqrt(pr.S)/pr.m;y[i]=amp*pr.v[0];y[2*n+i]=amp*pr.v[1];let d=D(y.slice(0,K));for(let i=0;i<K;i++)y[K+i]=-pr.crit*d[i]}
else for(let i=0;i<K;i++){y[i]=.004*(2*rng()-1);y[K+i]=.004*(2*rng()-1)}
y[2*K]=(J+dot(y.slice(K,2*K),D(y.slice(0,K))))/I;
function potential(q,g){let V=0;for(let i=0;i<2*n;i++){let {a,d,k}=w[i>>1],x=q[i],z=q[i+2*n];V+=.5*(a*x*x+d*z*z+k*(x-z)**2);if(g){g[i]=a*x+k*(x-z);g[i+2*n]=d*z+k*(z-x)}}return V}
function ledger(z){let q=z.slice(0,K),p=z.slice(K,2*K),d=D(q),om=z[2*K];return {E:.5*(I*om*om+dot(p,p))+potential(q),J:I*om-dot(p,d),S:dot(d,d)}}
let g=new Float64Array(K);
function f(z,o){let q=z.slice(0,K),p=z.slice(K,2*K),d=D(q),dp=D(p),om=z[2*K],r=dot(e,p)+om*dot(e,d);potential(q,g);for(let i=0;i<K;i++){o[i]=p[i]+om*d[i];o[K+i]=-g[i]+om*dp[i]-drag*r*e[i]}o[2*K]=-drag*r*dot(e,d)/I;o[2*K+1]=drag*r*r}
let E0=ledger(y).E,maxE=0,maxJ=0,minGap=E0-pr.E,steps=Math.round(T/dt),A=y.slice(),B=y.slice(),C=y.slice(),H=y.slice(),tmp=y.slice(),S0=ledger(y).S;
for(let j=0;j<steps;j++){f(y,A);for(let i=0;i<y.length;i++)tmp[i]=y[i]+dt*A[i]/2;f(tmp,B);for(let i=0;i<y.length;i++)tmp[i]=y[i]+dt*B[i]/2;f(tmp,C);for(let i=0;i<y.length;i++)tmp[i]=y[i]+dt*C[i];f(tmp,H);for(let i=0;i<y.length;i++)y[i]+=dt*(A[i]+2*B[i]+2*C[i]+H[i])/6;if(j%100===0||j===steps-1){let l=ledger(y);maxE=Math.max(maxE,Math.abs(l.E+y[2*K+1]-E0)/E0);maxJ=Math.max(maxJ,Math.abs(l.J-J)/J);minGap=Math.min(minGap,l.E-pr.E)}}
let l=ledger(y),d=D(y.slice(0,K)),Smod=Array.from({length:n},(_,i)=>d[2*i]**2+d[2*i+1]**2+d[2*n+2*i]**2+d[2*n+2*i+1]**2);
return {tag,pr,S0,S:l.S,Omega:y[2*K],loss:y[2*K+1],maxE,maxJ,minGap,gap:l.E-pr.E,Smod,dt,T}}
let rows=[],s0=seed;for(let [tag,opt] of [["baseline",{}],["refined",{dt:.0025}],["below",{J:.4}],["equal",{c2:.16}],["disconnected",{k:0}],["power",{power:1.5}],["random",{random:true}],["no-drag",{drag:0}],["second-port",{port:1}],["equilibrium",{init:"equilibrium",T:10}]]){seed=s0;rows.push(run(tag,opt))}
let maxE=Math.max(...rows.map(x=>x.maxE)),maxJ=Math.max(...rows.map(x=>x.maxJ)),ref=Math.max(Math.abs(rows[0].S-rows[1].S),Math.abs(rows[0].Omega-rows[1].Omega),Math.abs(rows[0].loss-rows[1].loss));
if(maxE>2e-5||maxJ>2e-5||ref>2e-4||rows.some(x=>x.minGap< -2e-6)||Math.abs(rows.at(-1).gap)>1e-9||Math.abs(rows.at(-1).S-rows.at(-1).pr.S)>1e-9||rows[7].loss!==0||rows[0].S<10*rows[0].S0)throw Error("certificate "+JSON.stringify({maxE,maxJ,ref,rows}));
return {scans,rows,maxE,maxJ,ref}
}
console.log(JSON.stringify(pct83(),null,2));
~~~

Receipt (executed):
~~~json
{
  "scans": [
    {
      "k": 0,
      "n": 8,
      "equal": false,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        1,
        0
      ]
    },
    {
      "k": 0,
      "n": 8,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176607,
      "S": 1.4253562503633295,
      "E": 0.32731056256176605,
      "v": [
        1,
        0
      ]
    },
    {
      "k": 0,
      "n": 16,
      "equal": false,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        1,
        0
      ]
    },
    {
      "k": 0,
      "n": 16,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176607,
      "S": 1.4253562503633295,
      "E": 0.32731056256176605,
      "v": [
        1,
        0
      ]
    },
    {
      "k": 0,
      "n": 32,
      "equal": false,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        1,
        0
      ]
    },
    {
      "k": 0,
      "n": 32,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176607,
      "S": 1.4253562503633295,
      "E": 0.32731056256176605,
      "v": [
        1,
        0
      ]
    },
    {
      "k": 0.1,
      "n": 8,
      "equal": false,
      "m": 2,
      "crit": 0.4740263702722447,
      "S": 1.1095872776564648,
      "E": 0.3616758704155051,
      "v": [
        0.9999284867348807,
        0.011959156161360491
      ]
    },
    {
      "k": 0.1,
      "n": 8,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176607,
      "S": 1.4253562503633295,
      "E": 0.32731056256176605,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 0.1,
      "n": 16,
      "equal": false,
      "m": 2,
      "crit": 0.4740263702722447,
      "S": 1.1095872776564648,
      "E": 0.3616758704155051,
      "v": [
        0.9999284867348807,
        0.011959156161360491
      ]
    },
    {
      "k": 0.1,
      "n": 16,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176607,
      "S": 1.4253562503633295,
      "E": 0.32731056256176605,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 0.1,
      "n": 32,
      "equal": false,
      "m": 2,
      "crit": 0.4740263702722447,
      "S": 1.1095872776564648,
      "E": 0.3616758704155051,
      "v": [
        0.9999284867348807,
        0.011959156161360491
      ]
    },
    {
      "k": 0.1,
      "n": 32,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176607,
      "S": 1.4253562503633295,
      "E": 0.32731056256176605,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 0.3,
      "n": 8,
      "equal": false,
      "m": 2,
      "crit": 0.5218352894967571,
      "S": 0.9163134807620452,
      "E": 0.38567925481467497,
      "v": [
        0.9993583983540605,
        0.035816080734874654
      ]
    },
    {
      "k": 0.3,
      "n": 8,
      "equal": true,
      "m": 1,
      "crit": 0.412310562561766,
      "S": 1.42535625036333,
      "E": 0.32731056256176605,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 0.3,
      "n": 16,
      "equal": false,
      "m": 2,
      "crit": 0.5218352894967571,
      "S": 0.9163134807620452,
      "E": 0.38567925481467497,
      "v": [
        0.9993583983540605,
        0.035816080734874654
      ]
    },
    {
      "k": 0.3,
      "n": 16,
      "equal": true,
      "m": 1,
      "crit": 0.412310562561766,
      "S": 1.42535625036333,
      "E": 0.32731056256176605,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 0.3,
      "n": 32,
      "equal": false,
      "m": 2,
      "crit": 0.5218352894967571,
      "S": 0.9163134807620452,
      "E": 0.38567925481467497,
      "v": [
        0.9993583983540605,
        0.035816080734874654
      ]
    },
    {
      "k": 0.3,
      "n": 32,
      "equal": true,
      "m": 1,
      "crit": 0.412310562561766,
      "S": 1.42535625036333,
      "E": 0.32731056256176605,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 1,
      "n": 8,
      "equal": false,
      "m": 3,
      "crit": 0.5960039338206279,
      "S": 0.6778412746197711,
      "E": 0.41839358925579617,
      "v": [
        0.9985977237123352,
        0.052939457841409535
      ]
    },
    {
      "k": 1,
      "n": 8,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 1,
      "n": 16,
      "equal": false,
      "m": 3,
      "crit": 0.5960039338206279,
      "S": 0.6778412746197711,
      "E": 0.41839358925579617,
      "v": [
        0.9985977237123352,
        0.052939457841409535
      ]
    },
    {
      "k": 1,
      "n": 16,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 1,
      "n": 32,
      "equal": false,
      "m": 3,
      "crit": 0.5960039338206279,
      "S": 0.6778412746197711,
      "E": 0.41839358925579617,
      "v": [
        0.9985977237123352,
        0.052939457841409535
      ]
    },
    {
      "k": 1,
      "n": 32,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 3,
      "n": 8,
      "equal": false,
      "m": 4,
      "crit": 0.7005798134707882,
      "S": 0.4273891150900204,
      "E": 0.455173775949406,
      "v": [
        0.9960626747601423,
        0.08865183556853662
      ]
    },
    {
      "k": 3,
      "n": 8,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 3,
      "n": 16,
      "equal": false,
      "m": 4,
      "crit": 0.7005798134707882,
      "S": 0.4273891150900204,
      "E": 0.455173775949406,
      "v": [
        0.9960626747601423,
        0.08865183556853662
      ]
    },
    {
      "k": 3,
      "n": 16,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 3,
      "n": 32,
      "equal": false,
      "m": 4,
      "crit": 0.7005798134707882,
      "S": 0.4273891150900204,
      "E": 0.455173775949406,
      "v": [
        0.9960626747601423,
        0.08865183556853662
      ]
    },
    {
      "k": 3,
      "n": 32,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 10,
      "n": 8,
      "equal": false,
      "m": 5,
      "crit": 0.8579398406610359,
      "S": 0.16558289125436554,
      "E": 0.4899094555642941,
      "v": [
        0.9833413052752406,
        0.18176874687246447
      ]
    },
    {
      "k": 10,
      "n": 8,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 10,
      "n": 16,
      "equal": false,
      "m": 5,
      "crit": 0.8579398406610359,
      "S": 0.16558289125436554,
      "E": 0.4899094555642941,
      "v": [
        0.9833413052752406,
        0.18176874687246447
      ]
    },
    {
      "k": 10,
      "n": 16,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "k": 10,
      "n": 32,
      "equal": false,
      "m": 5,
      "crit": 0.8579398406610359,
      "S": 0.16558289125436554,
      "E": 0.4899094555642941,
      "v": [
        0.9833413052752406,
        0.18176874687246447
      ]
    },
    {
      "k": 10,
      "n": 32,
      "equal": true,
      "m": 1,
      "crit": 0.41231056256176596,
      "S": 1.4253562503633304,
      "E": 0.327310562561766,
      "v": [
        0.7071067811865475,
        0.7071067811865475
      ]
    },
    {
      "power": 1.5,
      "random": false,
      "m": 6,
      "crit": 0.4974019039012761,
      "S": 1.0104466672859362,
      "E": 0.37369757689896893,
      "v": [
        0.9999117201621464,
        0.013287282731159152
      ]
    },
    {
      "power": 1.5,
      "random": true,
      "m": 11,
      "crit": 0.41319332208294796,
      "S": 1.420174641155627,
      "E": 0.32782896137597656,
      "v": [
        0.9999957371123666,
        0.002919889911390297
      ]
    },
    {
      "power": 2,
      "random": false,
      "m": 3,
      "crit": 0.5960039338206279,
      "S": 0.6778412746197711,
      "E": 0.41839358925579617,
      "v": [
        0.9985977237123352,
        0.052939457841409535
      ]
    },
    {
      "power": 2,
      "random": true,
      "m": 3,
      "crit": 0.5899776743980271,
      "S": 0.6949793922631593,
      "E": 0.4159408462539748,
      "v": [
        0.999235929295863,
        0.03908398142760162
      ]
    },
    {
      "power": 2.5,
      "random": false,
      "m": 2,
      "crit": 0.6786101603389406,
      "S": 0.47360009979888473,
      "E": 0.4483542854813193,
      "v": [
        0.9931153016874941,
        0.1171409303111324
      ]
    },
    {
      "power": 2.5,
      "random": true,
      "m": 2,
      "crit": 0.6751713781850844,
      "S": 0.48110543827862084,
      "E": 0.44724318322491124,
      "v": [
        0.9905375322701332,
        0.13724211148257193
      ]
    }
  ],
  "rows": [
    {
      "tag": "baseline",
      "pr": {
        "m": 3,
        "crit": 0.5960039338206279,
        "S": 0.6778412746197711,
        "E": 0.41839358925579617,
        "v": [
          0.9985977237123352,
          0.052939457841409535
        ]
      },
      "S0": 0.0025855015131750637,
      "S": 0.6937244238893568,
      "Omega": 0.585012920660602,
      "loss": 0.08073351542160058,
      "maxE": 3.8012165011840865e-8,
      "maxJ": 1.1633713992154071e-8,
      "minGap": 0.0024506724361101906,
      "gap": 0.0024506724361101906,
      "Smod": [
        0.00020295313481166866,
        0.0006891485326825205,
        0.6482325716547855,
        0.04020709937500806,
        0.004304932672973085,
        0.00008771851909607605
      ],
      "dt": 0.005,
      "T": 200
    },
    {
      "tag": "refined",
      "pr": {
        "m": 3,
        "crit": 0.5960039338206279,
        "S": 0.6778412746197711,
        "E": 0.41839358925579617,
        "v": [
          0.9985977237123352,
          0.052939457841409535
        ]
      },
      "S0": 0.0025855015131750637,
      "S": 0.6937243617132247,
      "Omega": 0.585012921632942,
      "loss": 0.08073351564254944,
      "maxE": 1.1868672283244228e-9,
      "maxJ": 3.62625929284377e-10,
      "minGap": 0.0024506906859129707,
      "gap": 0.0024506906859129707,
      "Smod": [
        0.00020295313424191432,
        0.0006891485400617764,
        0.6482325719376729,
        0.04020710237770385,
        0.0043049133149109025,
        0.00008767240863343081
      ],
      "dt": 0.0025,
      "T": 200
    },
    {
      "tag": "below",
      "pr": {
        "m": 3,
        "crit": 0.5960039338206279,
        "S": 0,
        "E": 0.08000000000000002,
        "v": [
          0.9985977237123352,
          0.052939457841409535
        ]
      },
      "S0": 0.0025855015131750637,
      "S": 0.00013397795125275408,
      "Omega": 0.39989178688348104,
      "loss": 0.0004560840357549632,
      "maxE": 9.783361210334711e-8,
      "maxJ": 1.072388511325073e-8,
      "minGap": 0.0011638831612023615,
      "gap": 0.0011638831612023615,
      "Smod": [
        2.3102343129265993e-7,
        0.000011106460701450228,
        0.000004539223283673083,
        0.00002238851524359473,
        0.00003566258507983695,
        0.00006005014351290643
      ],
      "dt": 0.005,
      "T": 200
    },
    {
      "tag": "equal",
      "pr": {
        "m": 1,
        "crit": 0.41231056256176596,
        "S": 1.4253562503633304,
        "E": 0.327310562561766,
        "v": [
          0.7071067811865475,
          0.7071067811865475
        ]
      },
      "S0": 0.0025855015131750637,
      "S": 1.5581387295456555,
      "Omega": 0.4234644487248193,
      "loss": 0.15418762014152002,
      "maxE": 1.1052435996359328e-10,
      "maxJ": 6.819034226168696e-11,
      "minGap": 0.01912213305499133,
      "gap": 0.01912213305499133,
      "Smod": [
        1.3058057152097238,
        0.1440484359594326,
        0.06823225370852892,
        0.012576950822697167,
        0.02595078535144146,
        0.0015245884938315333
      ],
      "dt": 0.005,
      "T": 200
    },
    {
      "tag": "disconnected",
      "pr": {
        "m": 1,
        "crit": 0.41231056256176596,
        "S": 1.4253562503633304,
        "E": 0.327310562561766,
        "v": [
          1,
          0
        ]
      },
      "S0": 0.0025855015131750637,
      "S": 1.4183833630852651,
      "Omega": 0.4114526461209547,
      "loss": 0.17042542540825592,
      "maxE": 2.2883055051491426e-8,
      "maxJ": 6.6912047014255904e-9,
      "minGap": 0.003772085675061043,
      "gap": 0.003772085675061043,
      "Smod": [
        1.295201075735168,
        0.10323999299977489,
        0.018740082951302812,
        0.00008442293509770904,
        0.0004655517749554335,
        0.0006522366889664037
      ],
      "dt": 0.005,
      "T": 200
    },
    {
      "tag": "power",
      "pr": {
        "m": 6,
        "crit": 0.4974019039012761,
        "S": 1.0104466672859362,
        "E": 0.37369757689896893,
        "v": [
          0.9999117201621464,
          0.013287282731159152
        ]
      },
      "S0": 0.0025855015131750637,
      "S": 1.0022356463002426,
      "Omega": 0.4953962163288348,
      "loss": 0.12230438936994584,
      "maxE": 2.146957023300047e-8,
      "maxJ": 6.779361072517531e-9,
      "minGap": 0.005292963480846458,
      "gap": 0.005292963480846458,
      "Smod": [
        0.0004855192864539581,
        0.0034487628265404808,
        0.08722220908021794,
        0.049138026893419604,
        0.5638656194753688,
        0.29807550873824207
      ],
      "dt": 0.005,
      "T": 200
    },
    {
      "tag": "random",
      "pr": {
        "m": 5,
        "crit": 0.5697152253674024,
        "S": 0.755262902365146,
        "E": 0.40742750635968733,
        "v": [
          0.9996316204907596,
          0.027140805349466886
        ]
      },
      "S0": 0.0014893368337692704,
      "S": 0.6853695074851847,
      "Omega": 0.5933069868221341,
      "loss": 0.07937867596596568,
      "maxE": 6.943493329933814e-8,
      "maxJ": 2.099403384470122e-8,
      "minGap": 0.014496953090298803,
      "gap": 0.014496953090298803,
      "Smod": [
        0.002975289750648681,
        0.004381986587193362,
        0.32169717911269136,
        0.08007025270299,
        0.271882717886171,
        0.004362081445490328
      ],
      "dt": 0.005,
      "T": 200
    },
    {
      "tag": "no-drag",
      "pr": {
        "m": 3,
        "crit": 0.5960039338206279,
        "S": 0.6778412746197711,
        "E": 0.41839358925579617,
        "v": [
          0.9985977237123352,
          0.052939457841409535
        ]
      },
      "S0": 0.0025855015131750637,
      "S": 0.0008607882100857998,
      "Omega": 0.9999297016623843,
      "loss": 0,
      "maxE": 7.449152425400686e-8,
      "maxJ": 2.422390976697386e-8,
      "minGap": 0.08318416956047414,
      "gap": 0.08318416956047414,
      "Smod": [
        0.00002529658807852852,
        0.00003779491455528965,
        0.00010333217771023378,
        0.0003013489475017254,
        0.0002437458097404488,
        0.0001492697724995735
      ],
      "dt": 0.005,
      "T": 200
    },
    {
      "tag": "second-port",
      "pr": {
        "m": 3,
        "crit": 0.5960039338206279,
        "S": 0.6778412746197711,
        "E": 0.41839358925579617,
        "v": [
          0.9985977237123352,
          0.052939457841409535
        ]
      },
      "S0": 0.0025855015131750637,
      "S": 0.0007472222039281785,
      "Omega": 0.9999469556139727,
      "loss": 0.001168657282727826,
      "maxE": 3.4650476687735607e-9,
      "maxJ": 2.185674752297473e-9,
      "minGap": 0.08201554790304988,
      "gap": 0.08201554790304988,
      "Smod": [
        0.000007735805663788606,
        0.00001820729101494407,
        0.00010325246312941112,
        0.0002638628099403714,
        0.00022773773978162966,
        0.00012642609439803354
      ],
      "dt": 0.005,
      "T": 200
    },
    {
      "tag": "equilibrium",
      "pr": {
        "m": 3,
        "crit": 0.5960039338206279,
        "S": 0.6778412746197711,
        "E": 0.41839358925579617,
        "v": [
          0.9985977237123352,
          0.052939457841409535
        ]
      },
      "S0": 0.6778412746197711,
      "S": 0.6778412746197713,
      "Omega": 0.5960039338206279,
      "loss": 2.8740132027426372e-30,
      "maxE": 1.3267686851989405e-16,
      "maxJ": 2.220446049250313e-16,
      "minGap": 0,
      "gap": 5.551115123125783e-17,
      "Smod": [
        2.514740746403746e-30,
        7.251628593864217e-30,
        0.6778412746197713,
        8.162950403701322e-30,
        2.916158949876687e-30,
        1.322147978466982e-31
      ],
      "dt": 0.005,
      "T": 10
    }
  ],
  "maxE": 9.783361210334711e-8,
  "maxJ": 2.422390976697386e-8,
  "ref": 6.217613213177486e-8
}
~~~
