# PCT139 — matched reservoir geometry and independent acoustic frequencies
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model; P1/G1 OPEN. Manager handoff via this note. PCT138 commit 4727329cd85a5f31fa985efff927a7c2e1feaf2f calibrated acoustic frequency separately to each geometry; here remove that confound and match reservoir energy, frequency, and source participation exactly. AGENTS, leading research state/log/protocol/continuity, BOARD leading section, PCT138, latest unrelated CI summary 47840414349 PASS, archive index (1000-entry cap) checked; prior archive inspection incomplete. No Cathedral gates, registry, workflow, board or schedule changes.

Hypothesis: geometric isolation alone might select a universal energy threshold independently of material frequency and seed. Design matched controls (not a claim of naturally occurring geometry): unit masses, positive springs k=.2, positive normalized eigenvector u with source squared participation .9 and fixed eigenvalue L=3. For chosen tail shape, set pin_i=L-degree_i+sum_j k_ij u_j/u_i, which ensures Ku=L u exactly. Positivity checked. Because K is irreducible symmetric with negative off-diagonals and u strictly positive, this is its lowest eigenmode (Perron-Frobenius applied to cI-K). Prepare q=sqrt(2E/L)u at rest, fixed independent acoustic w grid .8,.85,.9,1, g=.45, acoustic damping .04, terminal damping .3. All quantities in consistent nondimensional unit-mass units; selected parameters illustrative, not physical fits or arithmetic inputs. Source initial amplitude and pump frequency identical across geometry at each E; only terminal participation and other modes vary. Total energy differs by seed and coupling energy O(eps²); reservoir energy matched exactly. V= w²x²/2 + pin0*(q0+g*x²/pin0)^2/2 + remaining pin and bond energies. Reciprocal gradients; H+integrated acoustic and terminal powers conserved. Even-power positive control V_int=g q0²x²; harmonic null V_int=0. Compare uniform evanescent, power-law ratio and random ratio tails (three seeds). These are deliberately engineered controls, not autonomous selection.

For zero terminal loss, zero acoustic seed is invariant, and along it q0=Q cos(omega t), Q=sqrt(2E p0/L). The exact acoustic transverse linearization is xddot+2 gx xdot+[w²+2gQ cos(omega t)]x=0. Thus its Floquet multipliers are completely independent of matched geometry, while their determinant is exp(-2 gx P), P=2pi/omega. Positive maximal exponent denotes transverse instability of the periodic orbit, not a global threshold or an equilibrium. With finite port loss the pump is nonperiodic, and the Floquet threshold is only an ideal no-leak reference. Bisection reports a sign-changing root within [0,1.2], not a proof of the first instability tongue or uniqueness. Under finite terminal and acoustic damping, the PCT138 LaSalle argument applies unchanged: every trajectory ultimately loses all energy. Exact seed zero remains invariant; arbitrary finite-time transfer can be suppressed by taking the seed sufficiently small (continuous dependence). Neither critical energy nor ratio is universally selected. No RH, zeta or prime spectrum encoded or measured. Limitations: selected matched geometry and parameters, ideal acoustic ports, finite time, 3 random seeds, one timestep refinement, finite sampled detuning grid, no independent CI/lab validation. Initial execution failed the refinement assertion due to selecting E=.5 rather than matching E=.15; corrected index and reran full experiment. No evidence of universal law. Next: abandon engineered single-mode matched barriers in favor of genuinely independently generated multi-reservoir nonlinear frequency competition with broadband preparation, independent observables and controls.

## Executed JavaScript (V8/Node replay)
~~~javascript
function experiment(){
 const L=3,om=Math.sqrt(L),p0=.9,g=.45,eta=.3,gx=.04,dt=.025,T=350;
 function geometry(N,kind,seed=0){
 let t=[1];for(let i=1;i<N;i++){let r=.35;if(kind==="power")r=(i/(i+1))**1.2;if(kind==="random"){seed=(Math.imul(seed,1664525)+1013904223)>>>0;r=.22+.5*seed/2**32}t.push(t.at(-1)*r)}
 let u=[Math.sqrt(p0),...t.map(x=>x*Math.sqrt(1-p0)/Math.hypot(...t))],k=Array(N).fill(.2),pin=u.map((x,i)=>L-(k[i-1]||0)-(k[i]||0)+((k[i-1]||0)*(u[i-1]||0)+(k[i]||0)*(u[i+1]||0))/x);
 let err=Math.max(...u.map((x,i)=>Math.abs((pin[i]+(k[i-1]||0)+(k[i]||0)-L)*x-(k[i-1]||0)*(u[i-1]||0)-(k[i]||0)*(u[i+1]||0))));
 if(Math.min(...pin)<=0||err>1e-12||Math.abs(Math.hypot(...u)-1)>1e-12)throw Error("geometry");return {N,kind,u,k,pin,err};
 }
 function step(z,h,f,t=0){let a=f(t,z),b=f(t+h/2,z.map((v,j)=>v+h*a[j]/2)),c=f(t+h/2,z.map((v,j)=>v+h*b[j]/2)),d=f(t+h,z.map((v,j)=>v+h*c[j]));return z.map((v,j)=>v+h*(a[j]+2*b[j]+2*c[j]+d[j])/6)}
 function floquet(w,E,damping=gx,steps=400){let P=2*Math.PI/om,h=P/steps,Q=Math.sqrt(2*E/L*p0),z=[1,0,0,1];
 function f(t,z){let a=w*w+2*g*Q*Math.cos(om*t);return [z[1],-a*z[0]-2*damping*z[1],z[3],-a*z[2]-2*damping*z[3]]}
 for(let i=0;i<steps;i++)z=step(z,h,f,i*h);
 let tr=z[0]+z[3],det=z[0]*z[3]-z[1]*z[2],disc=tr*tr-4*det,rho=disc<0?Math.sqrt(det):Math.max(Math.abs((tr+Math.sqrt(disc))/2),Math.abs((tr-Math.sqrt(disc))/2)),err=Math.abs(det-Math.exp(-2*damping*P));if(err>1e-7)throw Error("det");return {w,E,damping,rate:Math.log(rho)/P,err};
 }
 function run(s,w,E,eps=.001,mode="cubic",h=dt,port=eta,damping=gx){
 let {N,u,k,pin}=s,n=N+1,z=[eps/w,eps,...u.map(x=>x*Math.sqrt(2*E/L)),...Array(n).fill(0),0,0];
 function energy(z){let x=z[0],q=z.slice(2,2+n),v=z.slice(2+n,2+2*n),H=(z[1]**2+w*w*x*x+v.reduce((a,b)=>a+b*b,0))/2;for(let i=0;i<n;i++)H+=pin[i]*q[i]**2/2;for(let i=0;i<N;i++)H+=k[i]*(q[i+1]-q[i])**2/2;if(mode==="cubic")H+=g*q[0]*x*x+g*g*x**4/(2*pin[0]);if(mode==="power")H+=g*q[0]**2*x*x;return H}
 function f(t,z){let x=z[0],v=z[1],q=z.slice(2,2+n),p=z.slice(2+n,2+2*n),a=q.map((v,i)=>-pin[i]*v+(k[i-1]||0)*((q[i-1]||0)-v)+(k[i]||0)*((q[i+1]||0)-v)),fx=w*w*x;if(mode==="cubic"){fx+=2*g*x*(q[0]+g*x*x/pin[0]);a[0]-=g*x*x}if(mode==="power"){fx+=2*g*q[0]**2*x;a[0]-=2*g*q[0]*x*x}a[N]-=2*port*p[N];return [v,-fx-2*damping*v,...p,...a,2*damping*v*v,2*port*p[N]*p[N]]}
 let initial=energy(z),err=0,gain=1,steps=Math.round(T/h);h=T/steps;for(let i=0;i<steps;i++){z=step(z,h,f);err=Math.max(err,Math.abs(energy(z)+z[2+2*n]+z[3+2*n]-initial)/initial);if(eps)gain=Math.max(gain,(z[1]**2+w*w*z[0]**2)/(2*eps*eps))}
 if(err>1e-4)throw Error("energy");return {N,kind:s.kind,w,E,eps,mode,h,port,damping,source:s.u[0]**2,terminal:s.u[N]**2,gain,acoustic:z[2+2*n]/initial,leak:z[3+2*n]/initial,residual:energy(z)/initial,err}
 }
 let gs=[geometry(1,"uniform"),geometry(3,"uniform"),geometry(5,"uniform"),geometry(5,"power"),...([139,140,141].map(i=>geometry(5,"random",i)))],fs=[],thresholds=[],rows=[];
 for(let w of [.8,.85,.9,1])for(let E of [.02,.15,.5,1.2])fs.push(floquet(w,E));for(let d of [.02,.08])for(let E of [.02,.15,.5,1.2])fs.push(floquet(.85,E,d));
 for(let w of [.8,.85,.9,1])for(let d of [.02,.04,.08]){let lo=0,hi=1.2;if(floquet(w,hi,d).rate<=0)continue;for(let i=0;i<38;i++){let m=(lo+hi)/2;if(floquet(w,m,d).rate>0)hi=m;else lo=m}let E=(lo+hi)/2,ref=floquet(w,E,d,800);if(Math.abs(ref.rate)>1e-7)throw Error("floquet refine");thresholds.push({w,d,E,refinedRate:ref.rate})}
 for(let s of gs)for(let E of [.15,.5])rows.push(run(s,.85,E));let s=gs[2];for(let w of [.8,.9,1])for(let E of [.15,.5])rows.push(run(s,w,E));for(let eps of [0,1e-6,.01])rows.push(run(s,.85,.15,eps));for(let m of ["linear","power"])rows.push(run(s,.85,.15,.001,m));rows.push(run(s,.85,.15,.001,"cubic",dt/2),run(s,.85,.15,.001,"cubic",dt,0));
 let base=rows[4],ref=rows.at(-2),refinement=Math.abs(base.acoustic-ref.acoustic);if(refinement>1e-3)throw Error("refinement");
 return {geometries:gs,fs,thresholds,rows,maxLedger:Math.max(...rows.map(r=>r.err)),refinement}
}
console.log(JSON.stringify(experiment(),null,2));
~~~
## Output
~~~json
{
  "geometries": [
    {
      "N": 1,
      "kind": "uniform",
      "u": [
        0.9486832980505138,
        0.3162277660168379
      ],
      "k": [
        0.2
      ],
      "pin": [
        2.8666666666666667,
        3.4
      ],
      "err": 1.942890293094024e-16
    },
    {
      "N": 3,
      "kind": "uniform",
      "u": [
        0.9486832980505138,
        0.29649891210810847,
        0.10377461923783796,
        0.03632111673324328
      ],
      "k": [
        0.2,
        0.2,
        0.2
      ],
      "pin": [
        2.8625074590682464,
        3.3099236282557474,
        3.241428571428571,
        3.3714285714285714
      ],
      "err": 4.163336342344337e-17
    },
    {
      "N": 5,
      "kind": "uniform",
      "u": [
        0.9486832980505138,
        0.29623035072740034,
        0.10368062275459011,
        0.036288217964106535,
        0.012700876287437287,
        0.004445306700603051
      ],
      "k": [
        0.2,
        0.2,
        0.2,
        0.2,
        0.2
      ],
      "pin": [
        2.86245084135794,
        3.310503780737524,
        3.241428571428571,
        3.241428571428571,
        3.241428571428571,
        3.371428571428571
      ],
      "err": 1.8041124150158794e-16
    },
    {
      "N": 5,
      "kind": "power",
      "u": [
        0.9486832980505138,
        0.27545252084555816,
        0.11989767359171902,
        0.07370572892478527,
        0.05218849364158289,
        0.03992847708352341
      ],
      "k": [
        0.2,
        0.2,
        0.2,
        0.2,
        0.2
      ],
      "pin": [
        2.8580704902071314,
        3.375873074867497,
        3.1824270635297105,
        3.0669546580535445,
        3.0354760909127556,
        3.0614098881478182
      ],
      "err": 5.551115123125783e-17
    },
    {
      "N": 5,
      "kind": "random",
      "u": [
        0.9486832980505138,
        0.2847016104244143,
        0.10390722792143618,
        0.06891076785356529,
        0.049408456006079966,
        0.030957899740696394
      ],
      "k": [
        0.2,
        0.2,
        0.2,
        0.2,
        0.2
      ],
      "pin": [
        2.8600203694972723,
        3.339434191751018,
        3.280630953883871,
        3.0449687289896707,
        3.004257391010042,
        3.11919772607267
      ],
      "err": 9.020562075079397e-17
    },
    {
      "N": 5,
      "kind": "random",
      "u": [
        0.9486832980505138,
        0.28513904070438156,
        0.10412212952448797,
        0.07377542414314969,
        0.04126598424399726,
        0.026619822432602632
      ],
      "k": [
        0.2,
        0.2,
        0.2,
        0.2,
        0.2
      ],
      "pin": [
        2.8601125878974205,
        3.338450564310132,
        3.28941053450721,
        2.9941369784235525,
        3.086576285117233,
        3.110039515466164
      ],
      "err": 1.3877787807814457e-16
    },
    {
      "N": 5,
      "kind": "random",
      "u": [
        0.9486832980505138,
        0.29564451832129074,
        0.10801562651232258,
        0.027425048568929425,
        0.011016644202351199,
        0.007310504581288781
      ],
      "k": [
        0.2,
        0.2,
        0.2,
        0.2,
        0.2
      ],
      "pin": [
        2.862327337042577,
        3.314844253201726,
        3.198190423592764,
        3.468055131537879,
        3.2306013430624336,
        3.101392170125938
      ],
      "err": 7.28583859910259e-17
    }
  ],
  "fs": [
    {
      "w": 0.8,
      "E": 0.02,
      "damping": 0.04,
      "rate": -0.039999999995488665,
      "err": 2.4485968808107827e-11
    },
    {
      "w": 0.8,
      "E": 0.15,
      "damping": 0.04,
      "rate": 0.007960454052673678,
      "err": 2.6116109275164945e-11
    },
    {
      "w": 0.8,
      "E": 0.5,
      "damping": 0.04,
      "rate": 0.09313145964569264,
      "err": 3.0503710668483563e-11
    },
    {
      "w": 0.8,
      "E": 1.2,
      "damping": 0.04,
      "rate": 0.17665614950079286,
      "err": 3.9282133101892214e-11
    },
    {
      "w": 0.85,
      "E": 0.02,
      "damping": 0.04,
      "rate": -0.01664164087015821,
      "err": 3.107014645564732e-11
    },
    {
      "w": 0.85,
      "E": 0.15,
      "damping": 0.04,
      "rate": 0.0369523359003901,
      "err": 3.2683411532730133e-11
    },
    {
      "w": 0.85,
      "E": 0.5,
      "damping": 0.04,
      "rate": 0.10159640684156647,
      "err": 3.7022163112965245e-11
    },
    {
      "w": 0.85,
      "E": 1.2,
      "damping": 0.04,
      "rate": 0.1765906027649038,
      "err": 4.570233080869457e-11
    },
    {
      "w": 0.9,
      "E": 0.02,
      "damping": 0.04,
      "rate": -0.03999999999283496,
      "err": 3.8889447218082296e-11
    },
    {
      "w": 0.9,
      "E": 0.15,
      "damping": 0.04,
      "rate": 0.02786654781910963,
      "err": 4.048283930302432e-11
    },
    {
      "w": 0.9,
      "E": 0.5,
      "damping": 0.04,
      "rate": 0.0926526475213318,
      "err": 4.47698544903119e-11
    },
    {
      "w": 0.9,
      "E": 1.2,
      "damping": 0.04,
      "rate": 0.16584711692245319,
      "err": 5.334932495770772e-11
    },
    {
      "w": 1,
      "E": 0.02,
      "damping": 0.04,
      "rate": -0.03999999998916807,
      "err": 5.879208231363009e-11
    },
    {
      "w": 1,
      "E": 0.15,
      "damping": 0.04,
      "rate": -0.03999999998888259,
      "err": 6.034162058909942e-11
    },
    {
      "w": 1,
      "E": 0.5,
      "damping": 0.04,
      "rate": -0.03999999998811281,
      "err": 6.451983391997373e-11
    },
    {
      "w": 1,
      "E": 1.2,
      "damping": 0.04,
      "rate": 0.09956483929348652,
      "err": 7.287148662271647e-11
    },
    {
      "w": 0.85,
      "E": 0.02,
      "damping": 0.02,
      "rate": 0.0038337854335712828,
      "err": 1.7539858454540536e-11
    },
    {
      "w": 0.85,
      "E": 0.15,
      "damping": 0.02,
      "rate": 0.057054958997390035,
      "err": 1.828670548320588e-11
    },
    {
      "w": 0.85,
      "E": 0.5,
      "damping": 0.02,
      "rate": 0.12159188851921862,
      "err": 2.0288881685814886e-11
    },
    {
      "w": 0.85,
      "E": 1.2,
      "damping": 0.02,
      "rate": 0.19651561727069167,
      "err": 2.4300561562995426e-11
    },
    {
      "w": 0.85,
      "E": 0.02,
      "damping": 0.08,
      "rate": -0.058888781720005307,
      "err": 4.5969228423814457e-11
    },
    {
      "w": 0.85,
      "E": 0.15,
      "damping": 0.08,
      "rate": -0.00352489063889726,
      "err": 4.8625548032532606e-11
    },
    {
      "w": 0.85,
      "E": 0.5,
      "damping": 0.08,
      "rate": 0.0615807874034973,
      "err": 5.577682760105063e-11
    },
    {
      "w": 0.85,
      "E": 1.2,
      "damping": 0.08,
      "rate": 0.13687012414505426,
      "err": 7.008260638485808e-11
    }
  ],
  "thresholds": [
    {
      "w": 0.8,
      "d": 0.02,
      "E": 0.10571597259913687,
      "refinedRate": 9.676927138388112e-11
    },
    {
      "w": 0.8,
      "d": 0.04,
      "E": 0.1344218438978714,
      "refinedRate": 5.0985134192480656e-11
    },
    {
      "w": 0.8,
      "d": 0.08,
      "E": 0.24963304086486457,
      "refinedRate": 2.9454585855355266e-11
    },
    {
      "w": 0.85,
      "d": 0.02,
      "E": 0.015959251614549426,
      "refinedRate": 2.343698887546359e-11
    },
    {
      "w": 0.85,
      "d": 0.04,
      "E": 0.0453598149739264,
      "refinedRate": 1.1129778549059468e-11
    },
    {
      "w": 0.85,
      "d": 0.08,
      "E": 0.16336971587661536,
      "refinedRate": 7.4524159814889e-12
    },
    {
      "w": 0.9,
      "d": 0.02,
      "E": 0.040334632105805214,
      "refinedRate": -4.465607113582495e-11
    },
    {
      "w": 0.9,
      "d": 0.04,
      "E": 0.07063592040285585,
      "refinedRate": -2.229701749914095e-11
    },
    {
      "w": 0.9,
      "d": 0.08,
      "E": 0.19227230146716462,
      "refinedRate": -1.266391045668598e-11
    },
    {
      "w": 1,
      "d": 0.02,
      "E": 0.5757037685041725,
      "refinedRate": -3.13349449137095e-10
    },
    {
      "w": 1,
      "d": 0.04,
      "E": 0.6087014202748834,
      "refinedRate": -1.5964122704182243e-10
    },
    {
      "w": 1,
      "d": 0.08,
      "E": 0.7411861331413091,
      "refinedRate": -9.007466340478625e-11
    }
  ],
  "rows": [
    {
      "N": 1,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.09999999999999996,
      "gain": 1,
      "acoustic": 0.000013554811816136692,
      "leak": 0.9977756552475585,
      "residual": 0.0022106449437175376,
      "err": 1.44996907779133e-7
    },
    {
      "N": 1,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.5,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.09999999999999996,
      "gain": 440.94623499355225,
      "acoustic": 0.00559493825868142,
      "leak": 0.9923289897769606,
      "residual": 0.0020759277558165183,
      "err": 1.4420854154601146e-7
    },
    {
      "N": 3,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.0013192235207498848,
      "gain": 32477.800264158024,
      "acoustic": 0.9210491069962375,
      "leak": 0.03389619401795349,
      "residual": 0.04505392244227976,
      "err": 7.765435291756593e-7
    },
    {
      "N": 3,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.5,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.0013192235207498848,
      "gain": 252225.47550556026,
      "acoustic": 0.9129756188387419,
      "leak": 0.049858908674169894,
      "residual": 0.03716503223363863,
      "err": 4.402534496444127e-7
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 34325.07642855139,
      "acoustic": 0.9536928207559124,
      "leak": 0.0007272893383844922,
      "residual": 0.045579106230728576,
      "err": 7.836749744347095e-7
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.5,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 256495.99421020775,
      "acoustic": 0.9250199451382782,
      "leak": 0.027851218080337477,
      "residual": 0.04712837809133958,
      "err": 4.586900446255742e-7
    },
    {
      "N": 5,
      "kind": "power",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.0015942832822094539,
      "gain": 34120.56114462302,
      "acoustic": 0.942429722137287,
      "leak": 0.0091536166522307,
      "residual": 0.04841588077322987,
      "err": 7.804372523901036e-7
    },
    {
      "N": 5,
      "kind": "power",
      "w": 0.85,
      "E": 0.5,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.0015942832822094539,
      "gain": 255557.58907354253,
      "acoustic": 0.9103323215805571,
      "leak": 0.04505459761234282,
      "residual": 0.044612630177320006,
      "err": 4.506297800292459e-7
    },
    {
      "N": 5,
      "kind": "random",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.0009583915563550099,
      "gain": 34155.51736109169,
      "acoustic": 0.945374142225444,
      "leak": 0.007766141589997887,
      "residual": 0.04685893556620361,
      "err": 7.806183546077556e-7
    },
    {
      "N": 5,
      "kind": "random",
      "w": 0.85,
      "E": 0.5,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.0009583915563550099,
      "gain": 256618.09948809727,
      "acoustic": 0.9190121927264724,
      "leak": 0.03790958716809195,
      "residual": 0.04307776905779246,
      "err": 4.5104764309611455e-7
    },
    {
      "N": 5,
      "kind": "random",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.0007086149463432943,
      "gain": 34132.74593496523,
      "acoustic": 0.9454735914830231,
      "leak": 0.006425577654246956,
      "residual": 0.048100048659136536,
      "err": 7.822035934394179e-7
    },
    {
      "N": 5,
      "kind": "random",
      "w": 0.85,
      "E": 0.5,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.0007086149463432943,
      "gain": 256356.79724647632,
      "acoustic": 0.917221814968107,
      "leak": 0.038892881752361455,
      "residual": 0.04388484939551491,
      "err": 4.538840166181214e-7
    },
    {
      "N": 5,
      "kind": "random",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00005344347723304425,
      "gain": 34358.642315230965,
      "acoustic": 0.9541366767710354,
      "leak": 0.0005039588963616448,
      "residual": 0.04535858084231793,
      "err": 7.834902849298118e-7
    },
    {
      "N": 5,
      "kind": "random",
      "w": 0.85,
      "E": 0.5,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00005344347723304425,
      "gain": 256517.95193105206,
      "acoustic": 0.9247576896523285,
      "leak": 0.022122254620948363,
      "residual": 0.05311959107286806,
      "err": 4.6465385495061494e-7
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.8,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 177.65332314629538,
      "acoustic": 0.006199739462055195,
      "leak": 0.0007903753504301948,
      "residual": 0.9930086058527573,
      "err": 0.0000012793347572767182
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.8,
      "E": 0.5,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 198121.77404203182,
      "acoustic": 0.7397891777037593,
      "leak": 0.01954842008599887,
      "residual": 0.24066181934280534,
      "err": 5.828674363447759e-7
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.9,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 22205.46880672865,
      "acoustic": 0.775885320431585,
      "leak": 0.0005997355526526908,
      "residual": 0.22351396942766838,
      "err": 9.745880940336102e-7
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.9,
      "E": 0.5,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 238208.13888424725,
      "acoustic": 0.8572606219904634,
      "leak": 0.01986069092277178,
      "residual": 0.12287819662351734,
      "err": 4.9046324757911e-7
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 1,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 1,
      "acoustic": 0.000007449449098428423,
      "leak": 0.0007907360285285842,
      "residual": 0.9992005336503147,
      "err": 0.0000012808720581775546
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 1,
      "E": 0.5,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 1.9019734027532966,
      "acoustic": 0.000007854909009749854,
      "leak": 0.0007907361279130735,
      "residual": 0.9992001280912773,
      "err": 0.0000012808717998095388
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.15,
      "eps": 0,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 1,
      "acoustic": 0,
      "leak": 0.0007907429739305148,
      "residual": 0.9992079761445052,
      "err": 0.0000012808815643324443
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.000001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 2340218381.6178317,
      "acoustic": 0.018504080073266642,
      "leak": 0.0007909327007256206,
      "residual": 0.9807037075514181,
      "err": 0.0000012796745898019897
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.01,
      "mode": "cubic",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 343.94385331834496,
      "acoustic": 0.953958764039417,
      "leak": 0.0006585165557188667,
      "residual": 0.04538215385392045,
      "err": 5.655509436513812e-7
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.001,
      "mode": "linear",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 1,
      "acoustic": 0.000006666622246408555,
      "leak": 0.0007907377023458325,
      "residual": 0.9992013148024065,
      "err": 0.000001280873001309307
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.001,
      "mode": "power",
      "h": 0.025,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 1,
      "acoustic": 0.00000684880383240443,
      "leak": 0.000790737059360732,
      "residual": 0.9992011332639555,
      "err": 0.0000012808728514560715
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.0125,
      "port": 0.3,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 34325.10923940053,
      "acoustic": 0.9536934698811377,
      "leak": 0.0007272905252059383,
      "residual": 0.045579214851457266,
      "err": 2.4742199215958086e-8
    },
    {
      "N": 5,
      "kind": "uniform",
      "w": 0.85,
      "E": 0.15,
      "eps": 0.001,
      "mode": "cubic",
      "h": 0.025,
      "port": 0,
      "damping": 0.04,
      "source": 0.8999999999999999,
      "terminal": 0.00001976075166242638,
      "gain": 34350.13117765919,
      "acoustic": 0.954084740258304,
      "leak": 0,
      "residual": 0.04591447574659952,
      "err": 7.839950963842732e-7
    }
  ],
  "maxLedger": 0.0000012808815643324443,
  "refinement": 6.491252252383006e-7
}
~~~
