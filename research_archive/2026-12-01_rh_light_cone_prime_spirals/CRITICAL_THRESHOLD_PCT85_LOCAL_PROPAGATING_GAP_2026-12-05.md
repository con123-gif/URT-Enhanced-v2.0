# PCT85 — local propagating reciprocal gap and nonlinear sidebands
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped variational witness and finite-model checks. P1/G1 OPEN. Shared handoff M85/PCT85. No notification.

Preflight: PCT83 commit 1a84ff71d4fdbcfe4e5a20d8cb2a00039716440b, PCT84 responsive internal gap note, AGENTS, research state/log/protocol/continuity excerpts, BOARD M85 tail, CRITICAL_THRESHOLD main tail, unrelated Cathedral CI run 47492949986 PASS inspected. Entire auxiliary archive and gate registry not inspected. PCT84 uses a collective uniform gap; M85 requests evolving reciprocal geometry and work balance. This run gives the gap its own spatial propagation and angular charge; not a named Cathedral operator. Existing records and schedules unchanged.

Hypothesis: a local compliant mediator changes wave energetics compared with a uniform responsive gap, even with the same linearized ring spectrum. Test independently moving elastic fields u1,u2 and a local scalar gap z, on common angular coordinate x, normalized integral over 2pi. Two-ring tension/bending energy as PCT83; replace the global z in PCT84 with an independent field of inertia M, restoring stiffness K and gradient stiffness C. Potential V = average[(c1*u1_x²+c2*u2_x²+b1*u1_xx²+b2*u2_xx²+k0*exp(-z)*(u1-u2)²+K*z²+C*z_x²)/2]. Field masses normalized; rotor inertia I=1; M=.05. z is dimensionless in units of a coupling decay length; C and K have energy units in angular coordinates, M energy*time², k0 inverse time² under unit field mass. Physical arc coordinate R*x. Coupling law and coefficients investigator-selected, not microscopic derivation or measured values. Ring zero modes projected out; mediator zero mode retained. Power/random controls Fourier-diagonal, not physical local disorder. No primes, zeta or critical-line value encoded.

Exact continuum/Galerkin (exact integral) identities: E=I*Omega²/2+average[(p1²+p2²+M*h²)/2]+V with lab velocities p1,p2,h, J=I*Omega-average[p1*u1_x+p2*u2_x+M*h*z_x]. Moving-coordinate time derivatives add Omega*D to each variable. Field accelerations from negative V gradients with inverse mass, plus ring-1 contact force -eta*r*projected_delta; r=p1(theta)+Omega*u1_x(theta). Torque -eta*r*u1_x(theta), theta_t=Omega. Thus E_t=-eta*r² and J_t=0; heat H_t=eta*r². Mediator obeys M*z_tt=C*z_xx-K*z+k0*exp(-z)*(u1-u2)²/2 in lab coordinates. It has its own local energy transport and characteristic speed sqrt(C/M) angular units. Not an explicit outgoing radiation bath; phenomenological friction only at rotor contact. Fixed quadrature in rotating coordinates is not exactly translation invariant for the nonpolynomial energy; conservation for numerical truncation is measured, not an exact grid identity. Fourier truncation also limits causal interpretation; no strict finite-speed claim for bending waves.

At fixed J, exact kinetic minimization over rotor and velocities gives E_red=J²/[2(I+S)]+V, S=average(u1_x²+u2_x²+M*z_x²). This includes the mediator's contribution to the conserved charge. At z=0 let m minimize lower ring frequency/m=w with real normalized eigenvector v and d=v1-v2. Consider u=A*sqrt(2)*cos(mx)*v and z=A²*(z0+sqrt(2)*z2*cos(2mx)). At J=I*w, quadratic ring term vanishes. Provided L=K+4*m²*(C-M*w²)>0, minimizing the quartic coefficient in z0,z2 gives z0=k0*d²/(2K), z2=k0*d²/(2*sqrt(2)*L) and
  E_red-E_rest = A^4*[w²*m^4/(2I)-k0²*d^4/8*(1/K+1/(2L))]+O(A^6).
Uniform-gap control deletes 1/(2L). Thus local response can reverse the quartic sign at the *same* linear ring threshold. Negative coefficient is an explicit lower-energy trial at J=Iw, and by continuity at some J<Iw. In the tested baseline C/M>w², so pure mediator quadratic modes are positive at that onset. A positive coefficient in this restricted trial does NOT imply a global minimum or absence of other finite-wave branches. No claim of spontaneous nucleation, global equilibrium selection or dynamical bifurcation. No universal number selected.

Independently measurable small-amplitude prediction: prepared traveling wave u=A*sqrt(2)*cos(mx-w*m*t)*v drives a uniform gap force F0=k0*A²*d²/2 and a 2m Fourier gap force F=k0*A²*d²/(2sqrt(2)). Starting gap and velocity zero, uniform response F0/K*(1-cos(sqrt(K/M)*t)). For complex lab Fourier coefficient b=z_cos+i*z_sin, nu²=(K+4Cm²)/M, sigma=2mw, leading b=F/[M*(nu²-sigma²)]*(exp(i*sigma*t)-cos(nu*t)-i*sigma/nu*sin(nu*t)). Multiply by exp(-i*sigma*t) for rotating coordinates at Omega=w. Exact leading small-amplitude driven prediction at nonresonance; backreaction is included in actual integration. No input arithmetic frequencies. This sideband is ordinary quadratic mixing, not a new arithmetic spectrum.

Executed twice locally in V8 (second replay also requires finding sign split): 43 coefficient scans, each with four finite amplitudes (172 energy evaluations), and 10 nonlinear RK4 simulations (four ring harmonics, eight mediator harmonics, 64 spatial quadrature nodes). At K=.007,C=.02, w=.5960039338206279,m=3, restricted uniform coefficient +.1057586517401834 versus local -.4647984591352632; finite A=.001 gives local -.4638650002593599. At C=.12 the local coefficient becomes positive +.09220448642956924. No global onset inferred. Maximum normalized quartic discrepancy 0.000795249516400268; measured numerical coefficient errors are not rigorous quadrature bounds. In dynamical baseline peak sampled 2m response 0.00004999669512769654, with half and quarter amplitudes 0.000012503099307137473 and 0.000003126020265602179; normalized forced-response errors 0.0645442746275561, 0.016145441648417417, 0.0040369455576795815, consistent with leading A² response and A^4 correction on finite interval. Disconnected control produces zero gap; uniform control cannot produce sideband by definition; stiffer mediator suppresses sampled peak to 0.000006110483705686921. Generic power and random controls select m=4 rather than m=3. Contact run starts nearly comoving and generates only 7.905012072530592e-14 heat, so this does not establish appreciable dissipative transport. Sampled max-gap refinement difference 2.0925401091412017e-8 (sampling intervals also differ, not a pointwise solver error estimate). Max relative full energy-accounting discrepancy 7.871420624084664e-15, J discrepancy 1.8621746701561597e-15; small absolute wave energy relative to rotor means normalized total-energy residual alone is not a strong wave-energy certificate. All final assertions passed in V8. No independent CI replay or laboratory test. No fundamental discovery, no arithmetic emergence, no broader RH falsification.

Physical discriminator: independently calibrate gap stiffness and inertia, wave dispersion and coupling derivative. Prepare a weak traveling wave at independently measured phase speed and measure the Fourier component of spatial gap at twice its wave number and drive frequency, including transient free gap oscillation. Test A² scaling, stiffness dependence and energy balance; constrain gap to uniform in matched control. Near onset, measure constrained energy changes rather than equate negative quartic coefficient with observed hysteresis. Geometry dependence is testable but not universal.

Manager audit: check the mediator contribution to J, effective gradient C-M*w², normalization of 2m harmonic, restricted quartic sign versus global threshold, and aliasing/small signal caveats. Next distinct experiment: test actual mediator resonance and recoil under unbiased multimode preparation with positive energy and independently varied gap dispersion; measure mode-resolved transfer rather than another stiffness sweep. Check whether M86 has assigned overlapping tasks first. No direct dispatch; this note is the manager handoff. No routine user notification.

Replay (Node/V8):
~~~javascript
function pct85(){
 const I=1,M=.05,k0=1,seed0=851205;let seed=seed0;
 const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), norm=a=>Math.sqrt(dot(a,a));
 function material(n,p=2,random=false,equal=false){
  let a=[],b=[];for(let m=1;m<=n;m++){a.push((.16*m*m+.01*m**(2*p))*(random?.8+.4*rng():1));b.push(((equal?.16:2.25)*m*m+.01*m**(2*p))*(random?.8+.4*rng():1))}
  return {a,b}
 }
 function mode(mat,k=1){let best={w:Infinity};for(let j=0;j<mat.a.length;j++){let a=mat.a[j],b=mat.b[j],m=j+1,l=(a+b+2*k-Math.hypot(a-b,2*k))/2,w=Math.sqrt(l)/m;if(w<best.w){let v=k===0?(a<=b?[1,0]:[0,1]):[k,a+k-l];let s=norm(v);best={m,w,v:v.map(x=>x/s),l}}}return best}
 function stat(mat,K,C,k=1,global=false){
  let {m,w,v}=mode(mat,k),d=v[0]-v[1],L=K+4*m*m*(C-M*w*w);
  if(L<=0)throw Error("mediator not subsonic");
  let z0=k*d*d/(2*K),z2=global?0:k*d*d/(2*Math.SQRT2*L);
  let quart=w*w*m**4/2-k*k*d**4/8*(1/K+(global?0:1/(2*L)));
  let rows=[];
  for(let A of [.008,.004,.002,.001]){
   let Z0=z0*A*A,Z2=z2*A*A,S=m*m*A*A+M*4*m*m*Z2*Z2;
   let elastic=.5*A*A*(mat.a[m-1]*v[0]**2+mat.b[m-1]*v[1]**2),coupling=0;
   for(let j=0;j<256;j++){let x=2*Math.PI*j/256,cs=Math.cos(m*x),zz=Z0+Math.SQRT2*Z2*Math.cos(2*m*x);coupling+=k*Math.exp(-zz)*A*A*d*d*cs*cs/256}
   let delta=-.5*w*w*S/(1+S)+elastic+coupling+.5*K*(Z0*Z0+Z2*Z2)+.5*C*4*m*m*Z2*Z2;
   rows.push({A,coef:delta/A**4})
  }
  return {m,w,K,C,k,global,L,quart,z0,z2,rows,err:Math.abs(rows.at(-1).coef-quart)/(1+Math.abs(quart))}
 }
 let statrows=[],base=material(8);
 for(let K of [.003,.007,.01,.02,.05])for(let C of [.020,.03,.12])for(let global of [false,true])statrows.push(stat(base,K,C,1,global));
 for(let p of [1.5,2,2.5])statrows.push(stat(material(8,p),.012,.2));
 for(let j=0;j<8;j++)statrows.push(stat(material(8,2,true),.012,.2));
 statrows.push(stat(material(8,2,false,true),.012,.2),stat(base,.012,.2,0));
 let serr=Math.max(...statrows.map(x=>x.err));
 function run(tag,{n=4,A=.006,K=.012,C=.03,k=1,global=false,eta=0,dt=.01,T=6,power=2,random=false}={}){
  let mat=material(n,power,random),pr=mode(mat,k),m=pr.m,w=pr.w,v=pr.v,nz=global?0:2*n,L=2*n,Z=1+2*nz,N=4*L+2*Z+2;
  let q1=0,q2=L,p1=2*L,p2=3*L,z=4*L,h=z+Z,om=h+Z,heat=om+1;
  let G=64,br=[],bz=[];
  for(let j=0;j<G;j++){let x=2*Math.PI*j/G;let a=[],b=[1];for(let s=1;s<=n;s++)a.push(Math.SQRT2*Math.cos(s*x),Math.SQRT2*Math.sin(s*x));for(let s=1;s<=nz;s++)b.push(Math.SQRT2*Math.cos(s*x),Math.SQRT2*Math.sin(s*x));br.push(a);bz.push(b)}
  let e=br[0],y=new Float64Array(N);y[q1+2*(m-1)]=A*v[0];y[q2+2*(m-1)]=A*v[1];
  function D(y,off,i,zero=false){if(zero&&i===0)return 0;let j=i-(zero?1:0),s=(j>>1)+1;return j%2?-s*y[off+i-1]:s*y[off+i+1]}
  for(let i=0;i<L;i++){y[p1+i]=-w*D(y,q1,i);y[p2+i]=-w*D(y,q2,i)}y[om]=w;
  function evalf(y,off,b){let s=0;for(let i=0;i<b.length;i++)s+=y[off+i]*b[i];return s}
  function ledger(y){let E=.5*y[om]**2,J=y[om];for(let i=0;i<L;i++){E+=.5*(y[p1+i]**2+y[p2+i]**2+mat.a[i>>1]*y[q1+i]**2+mat.b[i>>1]*y[q2+i]**2);J-=y[p1+i]*D(y,q1,i)+y[p2+i]*D(y,q2,i)}
   for(let i=0;i<Z;i++){let s=i===0?0:((i-1)>>1)+1;E+=.5*(M*y[h+i]**2+(K+C*s*s)*y[z+i]**2);J-=M*y[h+i]*D(y,z,i,true)}
   for(let j=0;j<G;j++){let u=evalf(y,q1,br[j])-evalf(y,q2,br[j]);E+=.5*k*Math.exp(-evalf(y,z,bz[j]))*u*u/G}return {E,J}}
  function f(y,o){let O=y[om],r=0,dx=0;for(let i=0;i<L;i++){dx+=e[i]*D(y,q1,i);r+=e[i]*y[p1+i]}r+=O*dx;
   for(let i=0;i<L;i++){o[q1+i]=y[p1+i]+O*D(y,q1,i);o[q2+i]=y[p2+i]+O*D(y,q2,i);o[p1+i]=-mat.a[i>>1]*y[q1+i]+O*D(y,p1,i)-eta*r*e[i];o[p2+i]=-mat.b[i>>1]*y[q2+i]+O*D(y,p2,i)}
   for(let i=0;i<Z;i++){let s=i===0?0:((i-1)>>1)+1;o[z+i]=y[h+i]+O*D(y,z,i,true);o[h+i]=-(K+C*s*s)*y[z+i]/M+O*D(y,h,i,true)}
   for(let j=0;j<G;j++){let u=evalf(y,q1,br[j])-evalf(y,q2,br[j]),kk=k*Math.exp(-evalf(y,z,bz[j])),g=kk*u/G,gz=.5*kk*u*u/(M*G);for(let i=0;i<L;i++){o[p1+i]-=g*br[j][i];o[p2+i]+=g*br[j][i]}for(let i=0;i<Z;i++)o[h+i]+=gz*bz[j][i]}
   o[om]=-eta*r*dx;o[heat]=eta*r*r}
  let initial=ledger(y),errE=0,errJ=0,errForced=0,maxgap=0,maxOther=0,steps=Math.round(T/dt),aa=y.slice(),bb=y.slice(),cc=y.slice(),dd=y.slice(),tmp=y.slice();
  let F=k*A*A*(v[0]-v[1])**2/(2*Math.SQRT2),s=2*m*w,nu=Math.sqrt((K+C*4*m*m)/M),den=M*(nu*nu-s*s),n0=Math.sqrt(K/M),F0=k*A*A*(v[0]-v[1])**2/2;
  for(let j=0;j<steps;j++){f(y,aa);for(let i=0;i<N;i++)tmp[i]=y[i]+dt*aa[i]/2;f(tmp,bb);for(let i=0;i<N;i++)tmp[i]=y[i]+dt*bb[i]/2;f(tmp,cc);for(let i=0;i<N;i++)tmp[i]=y[i]+dt*cc[i];f(tmp,dd);for(let i=0;i<N;i++)y[i]+=dt*(aa[i]+2*bb[i]+2*cc[i]+dd[i])/6;
   if(j%10===0||j===steps-1){let t=(j+1)*dt,l=ledger(y);errE=Math.max(errE,Math.abs(l.E+y[heat]-initial.E)/initial.E);errJ=Math.max(errJ,Math.abs(l.J-initial.J)/initial.J);
    let z0=F0/K*(1-Math.cos(n0*t));let ec=y[z]-z0,err=ec*ec;
    if(!global){let a=F/den*(Math.cos(s*t)-Math.cos(nu*t)),b=F/den*(Math.sin(s*t)-s/nu*Math.sin(nu*t));let c=a*Math.cos(s*t)+b*Math.sin(s*t),d=b*Math.cos(s*t)-a*Math.sin(s*t),ix=1+2*(2*m-1);err+=(y[z+ix]-c)**2+(y[z+ix+1]-d)**2;maxgap=Math.max(maxgap,Math.hypot(y[z+ix],y[z+ix+1]));for(let i=1;i<Z;i++)if(i!==ix&&i!==ix+1)maxOther=Math.max(maxOther,Math.abs(y[z+i]))}
    errForced=Math.max(errForced,Math.sqrt(err)/(A*A));
   }}
  let l=ledger(y);return {tag,m,w,A,K,C,k,global,eta,dt,T,errE,errJ,errForced,maxgap,maxOther,z0:y[z],heat:y[heat],Omega:y[om],E:l.E,J:l.J}
 }
 let dyn=[];for(let [tag,opt] of [["baseline",{}],["half amplitude",{A:.003}],["quarter amplitude",{A:.0015}],["refined",{dt:.005}],["global",{global:true}],["disconnected",{k:0}],["contact",{eta:.2}],["power",{power:1.5,C:.15}],["random",{random:true,C:.15}],["stiffer mediator",{C:.12}]]){seed=seed0;dyn.push(run(tag,opt))}
 let maxE=Math.max(...dyn.map(x=>x.errE)),maxJ=Math.max(...dyn.map(x=>x.errJ));
 let ref=Math.abs(dyn[0].maxgap-dyn[3].maxgap);
 let split=statrows.find(x=>!x.global&&x.quart<0&&statrows.some(y=>y.global&&y.K===x.K&&y.C===x.C&&y.quart>0));
 if(serr>.015||maxE>1e-7||maxJ>1e-7||ref>1e-7||dyn[2].errForced>=dyn[0].errForced*.2||dyn[5].maxgap!==0||dyn[5].z0!==0||!split)throw Error(JSON.stringify({serr,maxE,maxJ,ref,dyn,split}));
 return {statrows,dyn,serr,maxE,maxJ,ref,split}
}
console.log(JSON.stringify(pct85(),null,2));
~~~

Full numerical receipt:
~~~json
{
  "statrows": [
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.003,
      "C": 0.02,
      "k": 1,
      "global": false,
      "L": 0.08360275956660593,
      "quart": -19.533002618678744,
      "z0": 149.0449259683344,
      "z2": 3.7818372886253333,
      "rows": [
        {
          "A": 0.008,
          "coef": -19.207624673554093
        },
        {
          "A": 0.004,
          "coef": -19.451458805817037
        },
        {
          "A": 0.002,
          "coef": -19.51260417958328
        },
        {
          "A": 0.001,
          "coef": -19.52790222951483
        }
      ],
      "err": 0.00024839957694615476
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.003,
      "C": 0.02,
      "k": 1,
      "global": true,
      "L": 0.08360275956660593,
      "quart": -18.93514702560806,
      "z0": 149.0449259683344,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": -18.626586641039122
        },
        {
          "A": 0.004,
          "coef": -18.8578188916218
        },
        {
          "A": 0.002,
          "coef": -18.91580321380159
        },
        {
          "A": 0.001,
          "coef": -18.930310337877728
        }
      ],
      "err": 0.00024262112158587266
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.003,
      "C": 0.03,
      "k": 1,
      "global": false,
      "L": 0.4436027595666059,
      "quart": -19.04782075525724,
      "z0": 149.0449259683344,
      "z2": 0.7127368501265966,
      "rows": [
        {
          "A": 0.008,
          "coef": -18.7369269000885
        },
        {
          "A": 0.004,
          "coef": -18.96990729584825
        },
        {
          "A": 0.002,
          "coef": -19.02833048935612
        },
        {
          "A": 0.001,
          "coef": -19.042947446553402
        }
      ],
      "err": 0.00024308421166232408
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.003,
      "C": 0.03,
      "k": 1,
      "global": true,
      "L": 0.4436027595666059,
      "quart": -18.93514702560806,
      "z0": 149.0449259683344,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": -18.626586641039122
        },
        {
          "A": 0.004,
          "coef": -18.8578188916218
        },
        {
          "A": 0.002,
          "coef": -18.91580321380159
        },
        {
          "A": 0.001,
          "coef": -18.930310337877728
        }
      ],
      "err": 0.00024262112158587266
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.003,
      "C": 0.12,
      "k": 1,
      "global": false,
      "L": 3.683602759566606,
      "quart": -18.948715909297604,
      "z0": 149.0449259683344,
      "z2": 0.08583228274000095,
      "rows": [
        {
          "A": 0.008,
          "coef": -18.639895076325413
        },
        {
          "A": 0.004,
          "coef": -18.871322432021387
        },
        {
          "A": 0.002,
          "coef": -18.92935574716587
        },
        {
          "A": 0.001,
          "coef": -18.94387513336741
        }
      ],
      "err": 0.0002426610290208369
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.003,
      "C": 0.12,
      "k": 1,
      "global": true,
      "L": 3.683602759566606,
      "quart": -18.93514702560806,
      "z0": 149.0449259683344,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": -18.626586641039122
        },
        {
          "A": 0.004,
          "coef": -18.8578188916218
        },
        {
          "A": 0.002,
          "coef": -18.91580321380159
        },
        {
          "A": 0.001,
          "coef": -18.930310337877728
        }
      ],
      "err": 0.00024262112158587266
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.007,
      "C": 0.02,
      "k": 1,
      "global": false,
      "L": 0.08760275956660593,
      "quart": -0.4647984591352632,
      "z0": 63.87639684357189,
      "z2": 3.609156094227573,
      "rows": [
        {
          "A": 0.008,
          "coef": -0.4051443558854733
        },
        {
          "A": 0.004,
          "coef": -0.44986829838943543
        },
        {
          "A": 0.002,
          "coef": -0.46106487859674283
        },
        {
          "A": 0.001,
          "coef": -0.4638650002593599
        }
      ],
      "err": 0.000637260962476951
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.007,
      "C": 0.02,
      "k": 1,
      "global": true,
      "L": 0.08760275956660593,
      "quart": 0.1057586517401834,
      "z0": 63.87639684357189,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 0.1557780533472623
        },
        {
          "A": 0.004,
          "coef": 0.11827750523385398
        },
        {
          "A": 0.002,
          "coef": 0.10888924073006669
        },
        {
          "A": 0.001,
          "coef": 0.10654135166528948
        }
      ],
      "err": 0.0007078397477372804
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.007,
      "C": 0.03,
      "k": 1,
      "global": false,
      "L": 0.4476027595666059,
      "quart": -0.005908169642763639,
      "z0": 63.87639684357189,
      "z2": 0.7063674805470461,
      "rows": [
        {
          "A": 0.008,
          "coef": 0.04521308962330253
        },
        {
          "A": 0.004,
          "coef": 0.006886532754188816
        },
        {
          "A": 0.002,
          "coef": -0.0027085943510438935
        },
        {
          "A": 0.001,
          "coef": -0.005108221657312152
        }
      ],
      "err": 0.000795249516400268
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.007,
      "C": 0.03,
      "k": 1,
      "global": true,
      "L": 0.4476027595666059,
      "quart": 0.1057586517401834,
      "z0": 63.87639684357189,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 0.1557780533472623
        },
        {
          "A": 0.004,
          "coef": 0.11827750523385398
        },
        {
          "A": 0.002,
          "coef": 0.10888924073006669
        },
        {
          "A": 0.001,
          "coef": 0.10654135166528948
        }
      ],
      "err": 0.0007078397477372804
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.007,
      "C": 0.12,
      "k": 1,
      "global": false,
      "L": 3.687602759566606,
      "quart": 0.09220448642956924,
      "z0": 63.87639684357189,
      "z2": 0.08573917912951325,
      "rows": [
        {
          "A": 0.008,
          "coef": 0.1423372929235115
        },
        {
          "A": 0.004,
          "coef": 0.10475173411686414
        },
        {
          "A": 0.002,
          "coef": 0.09534217669370797
        },
        {
          "A": 0.001,
          "coef": 0.09298896241220073
        }
      ],
      "err": 0.0007182501009457901
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.007,
      "C": 0.12,
      "k": 1,
      "global": true,
      "L": 3.687602759566606,
      "quart": 0.1057586517401834,
      "z0": 63.87639684357189,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 0.1557780533472623
        },
        {
          "A": 0.004,
          "coef": 0.11827750523385398
        },
        {
          "A": 0.002,
          "coef": 0.10888924073006669
        },
        {
          "A": 0.001,
          "coef": 0.10654135166528948
        }
      ],
      "err": 0.0007078397477372804
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.01,
      "C": 0.02,
      "k": 1,
      "global": false,
      "L": 0.09060275956660592,
      "quart": 3.838297362404651,
      "z0": 44.71347779050032,
      "z2": 3.489651254259394,
      "rows": [
        {
          "A": 0.008,
          "coef": 3.866402815513878
        },
        {
          "A": 0.004,
          "coef": 3.8453295455326635
        },
        {
          "A": 0.002,
          "coef": 3.8400557716843786
        },
        {
          "A": 0.001,
          "coef": 3.838736986159136
        }
      ],
      "err": 0.00009086331855108127
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.01,
      "C": 0.02,
      "k": 1,
      "global": true,
      "L": 0.09060275956660592,
      "quart": 4.389962429143539,
      "z0": 44.71347779050032,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 4.410259883093528
        },
        {
          "A": 0.004,
          "coef": 4.395041010073788
        },
        {
          "A": 0.002,
          "coef": 4.391232337785303
        },
        {
          "A": 0.001,
          "coef": 4.390279921075098
        }
      ],
      "err": 0.00005890429399689699
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.01,
      "C": 0.03,
      "k": 1,
      "global": false,
      "L": 0.4506027595666059,
      "quart": 4.279039057411168,
      "z0": 44.71347779050032,
      "z2": 0.7016646632725151,
      "rows": [
        {
          "A": 0.008,
          "coef": 4.300158645452211
        },
        {
          "A": 0.004,
          "coef": 4.284323375001041
        },
        {
          "A": 0.002,
          "coef": 4.280360412881887
        },
        {
          "A": 0.001,
          "coef": 4.279369412073929
        }
      ],
      "err": 0.00006257856006893045
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.01,
      "C": 0.03,
      "k": 1,
      "global": true,
      "L": 0.4506027595666059,
      "quart": 4.389962429143539,
      "z0": 44.71347779050032,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 4.410259883093528
        },
        {
          "A": 0.004,
          "coef": 4.395041010073788
        },
        {
          "A": 0.002,
          "coef": 4.391232337785303
        },
        {
          "A": 0.001,
          "coef": 4.390279921075098
        }
      ],
      "err": 0.00005890429399689699
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.01,
      "C": 0.12,
      "k": 1,
      "global": false,
      "L": 3.6906027595666058,
      "quart": 4.376419281679761,
      "z0": 44.71347779050032,
      "z2": 0.08566948386449949,
      "rows": [
        {
          "A": 0.008,
          "coef": 4.396796942043503
        },
        {
          "A": 0.004,
          "coef": 4.381517935456574
        },
        {
          "A": 0.002,
          "coef": 4.377694209913618
        },
        {
          "A": 0.001,
          "coef": 4.376738029068404
        }
      ],
      "err": 0.00005928618508783271
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.01,
      "C": 0.12,
      "k": 1,
      "global": true,
      "L": 3.6906027595666058,
      "quart": 4.389962429143539,
      "z0": 44.71347779050032,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 4.410259883093528
        },
        {
          "A": 0.004,
          "coef": 4.395041010073788
        },
        {
          "A": 0.002,
          "coef": 4.391232337785303
        },
        {
          "A": 0.001,
          "coef": 4.390279921075098
        }
      ],
      "err": 0.00005890429399689699
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.02,
      "C": 0.02,
      "k": 1,
      "global": false,
      "L": 0.10060275956660593,
      "quart": 8.89137108028169,
      "z0": 22.35673889525016,
      "z2": 3.1427769469051294,
      "rows": [
        {
          "A": 0.008,
          "coef": 8.89543407432615
        },
        {
          "A": 0.004,
          "coef": 8.892387349737064
        },
        {
          "A": 0.002,
          "coef": 8.891625179866052
        },
        {
          "A": 0.001,
          "coef": 8.891434605592377
        }
      ],
      "err": 0.000006422295773845404
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.02,
      "C": 0.02,
      "k": 1,
      "global": true,
      "L": 0.10060275956660593,
      "quart": 9.388200169447453,
      "z0": 22.35673889525016,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 9.387066576753387
        },
        {
          "A": 0.004,
          "coef": 9.387916516121319
        },
        {
          "A": 0.002,
          "coef": 9.388129239767244
        },
        {
          "A": 0.001,
          "coef": 9.388182434124545
        }
      ],
      "err": 0.0000017072565621341598
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.02,
      "C": 0.03,
      "k": 1,
      "global": false,
      "L": 0.4606027595666059,
      "quart": 9.279685019755192,
      "z0": 22.35673889525016,
      "z2": 0.6864310449604422,
      "rows": [
        {
          "A": 0.008,
          "coef": 9.279041856606636
        },
        {
          "A": 0.004,
          "coef": 9.279524045254227
        },
        {
          "A": 0.002,
          "coef": 9.27964476433693
        },
        {
          "A": 0.001,
          "coef": 9.279674953822017
        }
      ],
      "err": 9.792063818726805e-7
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.02,
      "C": 0.03,
      "k": 1,
      "global": true,
      "L": 0.4606027595666059,
      "quart": 9.388200169447453,
      "z0": 22.35673889525016,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 9.387066576753387
        },
        {
          "A": 0.004,
          "coef": 9.387916516121319
        },
        {
          "A": 0.002,
          "coef": 9.388129239767244
        },
        {
          "A": 0.001,
          "coef": 9.388182434124545
        }
      ],
      "err": 0.0000017072565621341598
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.02,
      "C": 0.12,
      "k": 1,
      "global": false,
      "L": 3.700602759566606,
      "quart": 9.374693619122962,
      "z0": 22.35673889525016,
      "z2": 0.08543798243235297,
      "rows": [
        {
          "A": 0.008,
          "coef": 9.373601440364453
        },
        {
          "A": 0.004,
          "coef": 9.374420324947723
        },
        {
          "A": 0.002,
          "coef": 9.374625279551207
        },
        {
          "A": 0.001,
          "coef": 9.374676531569316
        }
      ],
      "err": 0.0000016470417607635449
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.02,
      "C": 0.12,
      "k": 1,
      "global": true,
      "L": 3.700602759566606,
      "quart": 9.388200169447453,
      "z0": 22.35673889525016,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 9.387066576753387
        },
        {
          "A": 0.004,
          "coef": 9.387916516121319
        },
        {
          "A": 0.002,
          "coef": 9.388129239767244
        },
        {
          "A": 0.001,
          "coef": 9.388182434124545
        }
      ],
      "err": 0.0000017072565621341598
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.05,
      "C": 0.02,
      "k": 1,
      "global": false,
      "L": 0.13060275956660594,
      "quart": 12.004437443782324,
      "z0": 8.942695558100064,
      "z2": 2.420867940387771,
      "rows": [
        {
          "A": 0.008,
          "coef": 11.999978050846028
        },
        {
          "A": 0.004,
          "coef": 12.00332210958926
        },
        {
          "A": 0.002,
          "coef": 12.004158579453327
        },
        {
          "A": 0.001,
          "coef": 12.004367724143512
        }
      ],
      "err": 0.000005361219131070512
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.05,
      "C": 0.02,
      "k": 1,
      "global": true,
      "L": 0.13060275956660594,
      "quart": 12.3871428136298,
      "z0": 8.942695558100064,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 12.380005039016508
        },
        {
          "A": 0.004,
          "coef": 12.385357516482877
        },
        {
          "A": 0.002,
          "coef": 12.386696435577612
        },
        {
          "A": 0.001,
          "coef": 12.387031213901835
        }
      ],
      "err": 0.000008336336552102877
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.05,
      "C": 0.03,
      "k": 1,
      "global": false,
      "L": 0.4906027595666059,
      "quart": 12.285263285990794,
      "z0": 8.942695558100064,
      "z2": 0.6444562885057397,
      "rows": [
        {
          "A": 0.008,
          "coef": 12.278400864198947
        },
        {
          "A": 0.004,
          "coef": 12.283546858663671
        },
        {
          "A": 0.002,
          "coef": 12.284834127274161
        },
        {
          "A": 0.001,
          "coef": 12.285155991482608
        }
      ],
      "err": 0.000008076204880314652
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.05,
      "C": 0.03,
      "k": 1,
      "global": true,
      "L": 0.4906027595666059,
      "quart": 12.3871428136298,
      "z0": 8.942695558100064,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 12.380005039016508
        },
        {
          "A": 0.004,
          "coef": 12.385357516482877
        },
        {
          "A": 0.002,
          "coef": 12.386696435577612
        },
        {
          "A": 0.001,
          "coef": 12.387031213901835
        }
      ],
      "err": 0.000008336336552102877
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.05,
      "C": 0.12,
      "k": 1,
      "global": false,
      "L": 3.730602759566606,
      "quart": 12.373744877525544,
      "z0": 8.942695558100064,
      "z2": 0.0847509246998196,
      "rows": [
        {
          "A": 0.008,
          "coef": 12.366625180447038
        },
        {
          "A": 0.004,
          "coef": 12.371964101046036
        },
        {
          "A": 0.002,
          "coef": 12.373299629765667
        },
        {
          "A": 0.001,
          "coef": 12.373633561202526
        }
      ],
      "err": 0.000008323496824366654
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.05,
      "C": 0.12,
      "k": 1,
      "global": true,
      "L": 3.730602759566606,
      "quart": 12.3871428136298,
      "z0": 8.942695558100064,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 12.380005039016508
        },
        {
          "A": 0.004,
          "coef": 12.385357516482877
        },
        {
          "A": 0.002,
          "coef": 12.386696435577612
        },
        {
          "A": 0.001,
          "coef": 12.387031213901835
        }
      ],
      "err": 0.000008336336552102877
    },
    {
      "m": 6,
      "w": 0.4974019039012761,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 27.030657691166777,
      "quart": 150.44818306218207,
      "z0": 40.55949085566716,
      "z2": 0.012732161245882603,
      "rows": [
        {
          "A": 0.008,
          "coef": 150.1052646294671
        },
        {
          "A": 0.004,
          "coef": 150.36229849731603
        },
        {
          "A": 0.002,
          "coef": 150.42670221460682
        },
        {
          "A": 0.001,
          "coef": 150.44281224318593
        }
      ],
      "err": 0.00003546307976462192
    },
    {
      "m": 3,
      "w": 0.5960039338206279,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 6.572602759566606,
      "quart": 6.0484370207647675,
      "z0": 37.2612314920836,
      "z2": 0.04810454018398898,
      "rows": [
        {
          "A": 0.008,
          "coef": 6.060042184799437
        },
        {
          "A": 0.004,
          "coef": 6.05134038428834
        },
        {
          "A": 0.002,
          "coef": 6.0491629908062166
        },
        {
          "A": 0.001,
          "coef": 6.048618519999721
        }
      ],
      "err": 0.000025750281150085522
    },
    {
      "m": 2,
      "w": 0.6786101603389406,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 2.843590600227806,
      "quart": -2.4621495710721346,
      "z0": 31.97212913784217,
      "z2": 0.09540491231274593,
      "rows": [
        {
          "A": 0.008,
          "coef": -2.450497073661708
        },
        {
          "A": 0.004,
          "coef": -2.4592348777532504
        },
        {
          "A": 0.002,
          "coef": -2.4614207996957918
        },
        {
          "A": 0.001,
          "coef": -2.4619673727321842
        }
      ],
      "err": 0.00005262578528458723
    },
    {
      "m": 4,
      "w": 0.5873845809591705,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 11.707933932964544,
      "quart": 34.86807611754099,
      "z0": 39.34845568603683,
      "z2": 0.028517646243092377,
      "rows": [
        {
          "A": 0.008,
          "coef": 34.84629961316309
        },
        {
          "A": 0.004,
          "coef": 34.86262700519554
        },
        {
          "A": 0.002,
          "coef": 34.86671352822272
        },
        {
          "A": 0.001,
          "coef": 34.86773545401829
        }
      ],
      "err": 0.00000949768037692045
    },
    {
      "m": 3,
      "w": 0.5716347425400031,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 6.6238206980182035,
      "quart": 5.09497941679431,
      "z0": 36.814148136440274,
      "z2": 0.047159852256275205,
      "rows": [
        {
          "A": 0.008,
          "coef": 5.106540533041542
        },
        {
          "A": 0.004,
          "coef": 5.097871700242239
        },
        {
          "A": 0.002,
          "coef": 5.09570261303982
        },
        {
          "A": 0.001,
          "coef": 5.095160223724148
        }
      ],
      "err": 0.000029664895887868833
    },
    {
      "m": 4,
      "w": 0.6044043225046081,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 11.643025327800787,
      "quart": 37.38072356525127,
      "z0": 39.52516690188215,
      "z2": 0.028805413806444125,
      "rows": [
        {
          "A": 0.008,
          "coef": 37.35660790973959
        },
        {
          "A": 0.004,
          "coef": 37.37468922186837
        },
        {
          "A": 0.002,
          "coef": 37.379214639927305
        },
        {
          "A": 0.001,
          "coef": 37.38034631382309
        }
      ],
      "err": 0.000009829190102215996
    },
    {
      "m": 3,
      "w": 0.5725645539641467,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 6.621905696778907,
      "quart": 5.438529414292125,
      "z0": 36.12823553652371,
      "z2": 0.04629456505719912,
      "rows": [
        {
          "A": 0.008,
          "coef": 5.449013821953434
        },
        {
          "A": 0.004,
          "coef": 5.441152312977614
        },
        {
          "A": 0.002,
          "coef": 5.43918525107405
        },
        {
          "A": 0.001,
          "coef": 5.438693379491565
        }
      ],
      "err": 0.00002546624996013793
    },
    {
      "m": 4,
      "w": 0.5955507797206545,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 11.677021660077187,
      "quart": 36.31872988649917,
      "z0": 38.89245926462151,
      "z2": 0.028261783681083254,
      "rows": [
        {
          "A": 0.008,
          "coef": 36.2948847059579
        },
        {
          "A": 0.004,
          "coef": 36.31276319414247
        },
        {
          "A": 0.002,
          "coef": 36.317237875185945
        },
        {
          "A": 0.001,
          "coef": 36.318356859509095
        }
      ],
      "err": 0.000009995704334263447
    },
    {
      "m": 3,
      "w": 0.6001105980772606,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 6.563761086135634,
      "quart": 6.282347255571356,
      "z0": 37.18298301726952,
      "z2": 0.04806818363658925,
      "rows": [
        {
          "A": 0.008,
          "coef": 6.29371297006181
        },
        {
          "A": 0.004,
          "coef": 6.2851907196996795
        },
        {
          "A": 0.002,
          "coef": 6.283058249149235
        },
        {
          "A": 0.001,
          "coef": 6.282525013215698
        }
      ],
      "err": 0.000024409388635760173
    },
    {
      "m": 4,
      "w": 0.5843929582936841,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 11.719151584949621,
      "quart": 34.739602584418414,
      "z0": 38.66467308201911,
      "z2": 0.02799525443166204,
      "rows": [
        {
          "A": 0.008,
          "coef": 34.71708657027562
        },
        {
          "A": 0.004,
          "coef": 34.733968433004385
        },
        {
          "A": 0.002,
          "coef": 34.73819372426802
        },
        {
          "A": 0.001,
          "coef": 34.73925034774919
        }
      ],
      "err": 0.000009855640347156979
    },
    {
      "m": 3,
      "w": 0.5619179108060679,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 6.643646870727619,
      "quart": 4.129063783544874,
      "z0": 37.97163126472473,
      "z2": 0.04849745656104326,
      "rows": [
        {
          "A": 0.008,
          "coef": 4.142747570500019
        },
        {
          "A": 0.004,
          "coef": 4.132487134939999
        },
        {
          "A": 0.002,
          "coef": 4.129919771796916
        },
        {
          "A": 0.001,
          "coef": 4.129277789617855
        }
      ],
      "err": 0.00004172419802372518
    },
    {
      "m": 1,
      "w": 0.41231056256176596,
      "K": 0.012,
      "C": 0.2,
      "k": 1,
      "global": false,
      "L": 0.778,
      "quart": 0.08499999999999996,
      "z0": 0,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 0.08499456034862785
        },
        {
          "A": 0.004,
          "coef": 0.08499864002388167
        },
        {
          "A": 0.002,
          "coef": 0.08499966000623295
        },
        {
          "A": 0.001,
          "coef": 0.08499991502270707
        }
      ],
      "err": 7.83200856191742e-8
    },
    {
      "m": 1,
      "w": 0.41231056256176596,
      "K": 0.012,
      "C": 0.2,
      "k": 0,
      "global": false,
      "L": 0.778,
      "quart": 0.08499999999999996,
      "z0": 0,
      "z2": 0,
      "rows": [
        {
          "A": 0.008,
          "coef": 0.08499456034883464
        },
        {
          "A": 0.004,
          "coef": 0.08499864002470886
        },
        {
          "A": 0.002,
          "coef": 0.08499966000954166
        },
        {
          "A": 0.001,
          "coef": 0.08499991503594197
        }
      ],
      "err": 7.830788755531464e-8
    }
  ],
  "dyn": [
    {
      "tag": "baseline",
      "m": 3,
      "w": 0.5960039338206279,
      "A": 0.006,
      "K": 0.012,
      "C": 0.03,
      "k": 1,
      "global": false,
      "eta": 0,
      "dt": 0.01,
      "T": 6,
      "errE": 2.8110796751111047e-15,
      "errJ": 3.7243493403123194e-16,
      "errForced": 0.0645442746275561,
      "maxgap": 0.00004999669512769654,
      "maxOther": 5.331224898315044e-19,
      "z0": 0.0026531593722122562,
      "heat": 0,
      "Omega": 0.5960039338206279,
      "E": 0.17772543606810973,
      "J": 0.5961970390951858
    },
    {
      "tag": "half amplitude",
      "m": 3,
      "w": 0.5960039338206279,
      "A": 0.003,
      "K": 0.012,
      "C": 0.03,
      "k": 1,
      "global": false,
      "eta": 0,
      "dt": 0.01,
      "T": 6,
      "errE": 1.5624697991928481e-15,
      "errJ": 1.8626271419507922e-16,
      "errForced": 0.016145441648417417,
      "maxgap": 0.000012503099307137473,
      "maxOther": 1.3128508704017706e-19,
      "z0": 0.0006637247045495137,
      "heat": 0,
      "Omega": 0.5960039338206279,
      "E": 0.17763911744065117,
      "J": 0.5960522101392675
    },
    {
      "tag": "quarter amplitude",
      "m": 3,
      "w": 0.5960039338206279,
      "A": 0.0015,
      "K": 0.012,
      "C": 0.03,
      "k": 1,
      "global": false,
      "eta": 0,
      "dt": 0.01,
      "T": 6,
      "errE": 1.4063936684267156e-15,
      "errJ": 1.8627402942583314e-16,
      "errForced": 0.0040369455576795815,
      "maxgap": 0.000003126020265602179,
      "maxOther": 3.273807816886965e-20,
      "z0": 0.0001659583745906456,
      "heat": 0,
      "Omega": 0.5960039338206279,
      "E": 0.17761753778378656,
      "J": 0.5960160029002877
    },
    {
      "tag": "refined",
      "m": 3,
      "w": 0.5960039338206279,
      "A": 0.006,
      "K": 0.012,
      "C": 0.03,
      "k": 1,
      "global": false,
      "eta": 0,
      "dt": 0.005,
      "T": 6,
      "errE": 2.8110796751111047e-15,
      "errJ": 3.7243493403123194e-16,
      "errForced": 0.06454427656970377,
      "maxgap": 0.00005001762052878795,
      "maxOther": 5.198962594151957e-19,
      "z0": 0.0026531593722157105,
      "heat": 0,
      "Omega": 0.5960039338206279,
      "E": 0.17772543606810973,
      "J": 0.5961970390951858
    },
    {
      "tag": "global",
      "m": 3,
      "w": 0.5960039338206279,
      "A": 0.006,
      "K": 0.012,
      "C": 0.03,
      "k": 1,
      "global": true,
      "eta": 0,
      "dt": 0.01,
      "T": 6,
      "errE": 2.654908582049377e-15,
      "errJ": 1.8621746701561597e-16,
      "errForced": 0.06261200517392165,
      "maxgap": 0,
      "maxOther": 0,
      "z0": 0.002653225047590555,
      "heat": 0,
      "Omega": 0.5960039338206279,
      "E": 0.17772543606810978,
      "J": 0.5961970390951858
    },
    {
      "tag": "disconnected",
      "m": 1,
      "w": 0.41231056256176596,
      "A": 0.006,
      "K": 0.012,
      "C": 0.03,
      "k": 0,
      "global": false,
      "eta": 0,
      "dt": 0.01,
      "T": 6,
      "errE": 0,
      "errJ": 0,
      "errForced": 0,
      "maxgap": 0,
      "maxOther": 0,
      "z0": 0,
      "heat": 0,
      "Omega": 0.41231056256176596,
      "E": 0.08500611999999996,
      "J": 0.4123254057420182
    },
    {
      "tag": "contact",
      "m": 3,
      "w": 0.5960039338206279,
      "A": 0.006,
      "K": 0.012,
      "C": 0.03,
      "k": 1,
      "global": false,
      "eta": 0.2,
      "dt": 0.01,
      "T": 6,
      "errE": 2.8110796751111047e-15,
      "errJ": 1.8621746701561597e-15,
      "errForced": 0.06469716803648357,
      "maxgap": 0.00004999678850640972,
      "maxOther": 1.0313807957934822e-8,
      "z0": 0.0026531538101815214,
      "heat": 7.905012072530592e-14,
      "Omega": 0.5960039338243849,
      "E": 0.17772543606802998,
      "J": 0.596197039095185
    },
    {
      "tag": "power",
      "m": 4,
      "w": 0.5105219381002909,
      "A": 0.006,
      "K": 0.012,
      "C": 0.15,
      "k": 1,
      "global": false,
      "eta": 0,
      "dt": 0.01,
      "T": 6,
      "errE": 7.871420624084664e-15,
      "errJ": 8.693721632611264e-16,
      "errForced": 0.07673229499760366,
      "maxgap": 0.000002646600418400808,
      "maxOther": 4.2675263419450515e-20,
      "z0": 0.002789395602558716,
      "heat": 0,
      "Omega": 0.5105219381002909,
      "E": 0.13046644904682417,
      "J": 0.510815998736637
    },
    {
      "tag": "random",
      "m": 4,
      "w": 0.5873845809591705,
      "A": 0.006,
      "K": 0.012,
      "C": 0.15,
      "k": 1,
      "global": false,
      "eta": 0,
      "dt": 0.01,
      "T": 6,
      "errE": 4.017678117268721e-15,
      "errJ": 9.445122840000204e-16,
      "errForced": 0.08035866848588101,
      "maxgap": 0.0000026758509071439837,
      "maxOther": 4.934855793378231e-20,
      "z0": 0.0028013354210493,
      "heat": 0,
      "Omega": 0.5873845809591705,
      "E": 0.17270905486635574,
      "J": 0.5877229144778032
    },
    {
      "tag": "stiffer mediator",
      "m": 3,
      "w": 0.5960039338206279,
      "A": 0.006,
      "K": 0.012,
      "C": 0.12,
      "k": 1,
      "global": false,
      "eta": 0,
      "dt": 0.01,
      "T": 6,
      "errE": 2.9672507681728326e-15,
      "errJ": 3.7243493403123194e-16,
      "errForced": 0.06273964223413286,
      "maxgap": 0.000006110483705686921,
      "maxOther": 1.104079105364226e-19,
      "z0": 0.002653220490343573,
      "heat": 0,
      "Omega": 0.5960039338206279,
      "E": 0.17772543606810942,
      "J": 0.5961970390951858
    }
  ],
  "serr": 0.000795249516400268,
  "maxE": 7.871420624084664e-15,
  "maxJ": 1.8621746701561597e-15,
  "ref": 2.0925401091412017e-8,
  "split": {
    "m": 3,
    "w": 0.5960039338206279,
    "K": 0.007,
    "C": 0.02,
    "k": 1,
    "global": false,
    "L": 0.08760275956660593,
    "quart": -0.4647984591352632,
    "z0": 63.87639684357189,
    "z2": 3.609156094227573,
    "rows": [
      {
        "A": 0.008,
        "coef": -0.4051443558854733
      },
      {
        "A": 0.004,
        "coef": -0.44986829838943543
      },
      {
        "A": 0.002,
        "coef": -0.46106487859674283
      },
      {
        "A": 0.001,
        "coef": -0.4638650002593599
      }
    ],
    "err": 0.000637260962476951
  }
}
~~~
