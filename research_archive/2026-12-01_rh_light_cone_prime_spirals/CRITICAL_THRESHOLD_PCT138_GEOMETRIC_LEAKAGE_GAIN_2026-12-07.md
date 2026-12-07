# PCT138 — geometric barrier leakage and reciprocal parametric transfer
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped finite model; P1/G1 OPEN. Manager handoff via this note. Prior PCT137 commit b9274a8e47496076d081fefbae74f4aabc438563 established finite lifetime gain, not permanent instability. PCT91 dressed bound mode and PCT97 transverse bound mode previously studied localization; PCT136 boundary survival; PCE102/PSI93 dark detuning titles also indicate adjacent work. Here test a finite evanescent barrier's terminal participation as a physical origin of reservoir lifetime, then reciprocal energy routing with a seed. Not a claim of a novel tunneling law. AGENTS, leading state/log/protocol/continuity, BOARD, directory index, PCT91/PCT97/PCT137 and latest CI summary (47825692509 PASS, unrelated) checked; historical inspection incomplete. No Cathedral gate, board, workflow, registry or schedule changes.

Hypothesis: geometric isolation can amplify transient acoustic emission by increasing reservoir lifetime without directly imposing an arbitrary decay rate. Unit masses, positive on-site springs and positive intersite springs. Reservoir coordinates q0...qN with terminal acoustic port damping 2 eta, local acoustic x with damping 2 gx. Potential V = w² x²/2 + pin0*(q0+g*x²/pin0)^2/2 + sum other pin_i q_i²/2 + sum bond_i*(q_i-q_{i+1})²/2; full reciprocal derivatives, proper positive energy. Port energies integrate 2 eta v_N² and 2 gx xdot², so H+both ledgers conserved exactly. Coupling g has units of squared frequency per displacement. All parameters illustrative, no prime or zeta inputs. Equal initial reservoir energy A²/2 in the independently computed lowest closed reservoir mode; acoustic energy and coupling vary slightly with seed. Acoustic resonance w=omega/2 is a deliberately calibrated parametric positive control, not an emergent half or RH threshold. Detuned, harmonic, generic even-power coupling, spatial power-law pinning, random pinning (three seeds), and gapless controls. Gapless control prepares its lowest mode, not a mode with matched source participation/frequency. Terminal port is an ideal outgoing acoustic impedance, not a finite explicit bath; closed eigenmode not a damped eigenmode.

Exact physical predictions: for uniform interior below its band, the interior recurrence has q_{j+1}+q_{j-1}=(2+(pin-lambda)/k)q_j, with attenuation exponent arcosh(1+(pin-lambda)/(2k)). For fixed frequency strictly below gap, terminal participation decays exponentially with barrier length, with boundary corrections. In weak terminal loss first-order energy decay rate is 2 eta |u_N|² for unit closed normal vector u. More directly, over finite t the radiated fraction divided by eta tends to 2 |u_N|² [t-sin(2 omega t)/(2 omega)] for mode initially at rest. This finite-time formula is tested at eta=.001 and t=20 without fitting. Full nonlinear system at x=0 is invariant. For finite N with positive ports, zero dissipation requires xdot=v_N=0. On invariant subset v_N=0 implies q_N constant, then last spring equation forces q_{N-1} constant, recursively all q's constant. With x constant, stationary potential requires x=0: for fixed x minimize positive quadratic reservoir energy, yielding effective x potential w²x²/2 + (g²/2)(1/pin0-(K^{-1})00)x⁴, coefficient nonnegative since K >= diag(pins). Thus origin unique equilibrium and LaSalle gives complete asymptotic loss at every finite N (not uniform in N). This establishes geometry-dependent long retention, not a permanent critical energy threshold. No arithmetic spectrum measured. No independent CI or laboratory validation; finite T, weak-loss calibration at one eta, selected materials, lowest-mode preparation, acoustic initial phase fixed, finite N, and nonmatched gapless/detuned controls. Next: compare transfer at fixed independent acoustic frequency and matched reservoir energy/source participation across barriers, and distinguish geometric attenuation from truly autonomous spectral selection.

## Executed JavaScript (V8/Node replay)
~~~javascript
function experiment(){
 const g=.18, gx=.04, A=.8, eta=.3, h0=.025,T=500;
 const sq=x=>x*x;
 function setup(N,kind,seed=0){
 let pins=Array.from({length:N+1},(_,i)=>i===0?1.55**2:2.05**2);
 let k=Array(N).fill(.7);
 if(kind==="power")for(let i=1;i<=N;i++)pins[i]=2.05**2*(1+.12*i)**.7;
 if(kind==="random")for(let i=1;i<=N;i++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;pins[i]*=.85+.3*seed/2**32}
 if(kind==="gapless")for(let i=1;i<=N;i++)pins[i]=.6**2;
 let d=pins.map((p,i)=>p+(k[i-1]||0)+(k[i]||0));
 // Sturm count for lowest eigenvalue, valid even for gapless controls.
 function count(l){let a=d[0]-l,c=a<0?1:0;for(let i=1;i<=N;i++){if(Math.abs(a)<1e-15)a=-1e-15;a=d[i]-l-k[i-1]**2/a;if(a<0)c++}return c}
 let lo=0,hi=Math.max(...d)+2;for(let j=0;j<70;j++){let mid=(lo+hi)/2;if(count(mid))hi=mid;else lo=mid}let l=(lo+hi)/2;
 let u=Array(N+1).fill(0);u[N]=1;u[N-1]=(d[N]-l)/k[N-1];for(let i=N-1;i>=1;i--)u[i-1]=((d[i]-l)*u[i]-k[i]*u[i+1])/k[i-1];
 let norm=Math.hypot(...u);u=u.map(x=>x/norm);
 let err=Math.max(...u.map((x,i)=>Math.abs((d[i]-l)*x-(k[i-1]||0)*(u[i-1]||0)-(k[i]||0)*(u[i+1]||0))));
 if(err>1e-9)throw Error("eigen residual "+err);
 return {N,kind,pins,k,d,l,u,err};
 }
 function run(s,eps,kind="cubic",dt=h0,detune=1,port=eta){
 let {N,pins,k,l,u}=s,n=N+1,w=Math.sqrt(l)/2*detune;
 // equal initial dark-mode energy E0=A²/2, mode amplitude A/sqrt(l)
 let z=[eps/w,eps,...u.map(x=>A*x/Math.sqrt(l)),...Array(n).fill(0),0,0]; 
 const energy=z=>{let q=z.slice(2,2+n),v=z.slice(2+n,2+2*n);let y=q[0],x=z[0];let e=(z[1]**2+w*w*x*x+v.reduce((s,a)=>s+a*a,0))/2;
 for(let i=0;i<n;i++)e+=pins[i]*q[i]**2/2;
 for(let i=0;i<N;i++)e+=k[i]*(q[i+1]-q[i])**2/2;
 if(kind==="cubic")e+=g*y*x*x+g*g*x**4/(2*pins[0]); 
 if(kind==="power")e+=g*y*y*x*x;return e};
 const f=z=>{let x=z[0],vx=z[1],q=z.slice(2,2+n),v=z.slice(2+n,2+2*n),y=q[0],fx=w*w*x;
 let a=q.map((qi,i)=>-pins[i]*qi+(k[i-1]||0)*((q[i-1]||0)-qi)+(k[i]||0)*((q[i+1]||0)-qi));
 if(kind==="cubic"){fx+=2*g*x*(y+g*x*x/pins[0]);a[0]-=g*x*x}
 if(kind==="power"){fx+=2*g*y*y*x;a[0]-=2*g*y*x*x}
 a[N]-=2*port*v[N];return [vx,-fx-2*gx*vx,...v,...a,2*gx*vx*vx,2*port*v[N]*v[N]]};
 let E=energy(z),err=0,gain=1,first=0;let steps=Math.round(T/dt);dt=T/steps;
 for(let j=0;j<steps;j++){let a=f(z),b=f(z.map((x,i)=>x+dt*a[i]/2)),c=f(z.map((x,i)=>x+dt*b[i]/2)),d=f(z.map((x,i)=>x+dt*c[i]));z=z.map((x,i)=>x+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6);
 err=Math.max(err,Math.abs(energy(z)+z[2+2*n]+z[3+2*n]-E)/E);gain=Math.max(gain,(z[1]**2+w*w*z[0]**2)/(2*eps*eps||1));if(j+1===Math.round(20/dt))first=z[3+2*n]/E;}
 if(err>2e-4)throw Error("energy "+err);
 return {N,material:s.kind,interaction:kind,eps,dt,detune,port,omega:Math.sqrt(l),endParticipation:sq(u[N]),sourceParticipation:sq(u[0]),predictedWeakLoss:2*port*sq(u[N]),earlyLeak:first,acoustic:z[2+2*n]/E,terminal:z[3+2*n]/E,residual:energy(z)/E,gain,err};
 }
 let rows=[];for(let N of [1,2,3,4,5]){let s=setup(N,"uniform");rows.push(run(s,0),run(s,1e-4),run(s,.01));}
 for(let kind of ["power","random","gapless"])for(let seed of (kind==="random"?[138,139,140]:[0])){let s=setup(3,kind,seed);rows.push(run(s,0),run(s,.01));}
 let s=setup(3,"uniform");rows.push(run(s,.01,"linear"),run(s,.01,"power"),run(s,.01,"cubic",h0,.9),run(s,.01,"cubic",h0,1.1),run(s,.01,"cubic",h0/2));
 // weak-loss ledger calibration measured via first 20 time units (averaging initial phase exact undamped).
 let calibration=[];for(let N of [1,2,3,4,5]){let s=setup(N,"uniform"),r=run(s,0,"cubic",h0,1,.001);let omega=r.omega,expected=r.predictedWeakLoss*(20-Math.sin(40*omega)/(2*omega));calibration.push({N,expected,measured:r.earlyLeak,rel:r.earlyLeak/expected-1});if(Math.abs(r.earlyLeak/expected-1)>.025)throw Error("weak port calibration");}
 let refined=rows.at(-1),base=rows[8];if(Math.abs(refined.acoustic-base.acoustic)>1e-4)throw Error("refinement");
 return {rows,calibration,maxLedger:Math.max(...rows.map(r=>r.err))};
}
console.log(JSON.stringify(experiment(),null,2));
~~~
## Output
~~~json
{
  "rows": [
    {
      "N": 1,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.6918405879103569,
      "endParticipation": 0.10532389131183686,
      "sourceParticipation": 0.8946761086881632,
      "predictedWeakLoss": 0.06319433478710211,
      "earlyLeak": 0.6572200816992358,
      "acoustic": 0,
      "terminal": 1.000000004475848,
      "residual": 9.14861744259168e-13,
      "gain": 1,
      "err": 5.108476835991025e-9
    },
    {
      "N": 1,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.0001,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.6918405879103569,
      "endParticipation": 0.10532389131183686,
      "sourceParticipation": 0.8946761086881632,
      "predictedWeakLoss": 0.06319433478710211,
      "earlyLeak": 0.6572200697819445,
      "acoustic": 1.498031879980741e-8,
      "terminal": 0.9999999894955305,
      "residual": 9.14861735637656e-13,
      "gain": 1,
      "err": 5.108476484918284e-9
    },
    {
      "N": 1,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.6918405879103569,
      "endParticipation": 0.10532389131183686,
      "sourceParticipation": 0.8946761086881632,
      "predictedWeakLoss": 0.06319433478710211,
      "earlyLeak": 0.6571009537296462,
      "acoustic": 0.00014974525857785657,
      "terminal": 0.9998502592183938,
      "residual": 9.1477556242299e-13,
      "gain": 1,
      "err": 5.107012548295153e-9
    },
    {
      "N": 2,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.703782046414977,
      "endParticipation": 0.009132664847326562,
      "sourceParticipation": 0.916342793997176,
      "predictedWeakLoss": 0.005479598908395937,
      "earlyLeak": 0.07697464828898005,
      "acoustic": 0,
      "terminal": 0.8785324480042906,
      "residual": 0.12146691601363317,
      "gain": 1,
      "err": 6.359820762039115e-7
    },
    {
      "N": 2,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.0001,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.703782046414977,
      "endParticipation": 0.009132664847326562,
      "sourceParticipation": 0.916342793997176,
      "predictedWeakLoss": 0.005479598908395937,
      "earlyLeak": 0.0769746468652737,
      "acoustic": 1.4255075584475514e-8,
      "terminal": 0.8785324354802772,
      "residual": 0.12146691428256914,
      "gain": 1,
      "err": 6.359820780529897e-7
    },
    {
      "N": 2,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.703782046414977,
      "endParticipation": 0.009132664847326562,
      "sourceParticipation": 0.916342793997176,
      "predictedWeakLoss": 0.005479598908395937,
      "earlyLeak": 0.07696041661934501,
      "acoustic": 0.00014250104481467648,
      "terminal": 0.8784072521931277,
      "residual": 0.12144961087239871,
      "gain": 1,
      "err": 6.358896589294011e-7
    },
    {
      "N": 3,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.704762076857249,
      "endParticipation": 0.0007263417019628864,
      "sourceParticipation": 0.9209525939266825,
      "predictedWeakLoss": 0.0004358050211777318,
      "earlyLeak": 0.006244924144730426,
      "acoustic": 0,
      "terminal": 0.15172370218806605,
      "residual": 0.8482747728891576,
      "gain": 1,
      "err": 0.0000015249227762470501
    },
    {
      "N": 3,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.0001,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.704762076857249,
      "endParticipation": 0.0007263417019628864,
      "sourceParticipation": 0.9209525939266825,
      "predictedWeakLoss": 0.0004358050211777318,
      "earlyLeak": 0.0062449240262589375,
      "acoustic": 6.38892592151617e-8,
      "terminal": 0.15172369837812438,
      "residual": 0.8482747128098886,
      "gain": 1,
      "err": 0.0000015249227277867286
    },
    {
      "N": 3,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.704762076857249,
      "endParticipation": 0.0007263417019628864,
      "sourceParticipation": 0.9209525939266825,
      "predictedWeakLoss": 0.0004358050211777318,
      "earlyLeak": 0.006243739926354959,
      "acoustic": 0.0006398034879529004,
      "terminal": 0.15168557870490945,
      "residual": 0.8476730932661992,
      "gain": 1,
      "err": 0.0000015245409383972183
    },
    {
      "N": 4,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.704839446984789,
      "endParticipation": 0.000057036034278016393,
      "sourceParticipation": 0.9215311918366448,
      "predictedWeakLoss": 0.000034221620566809836,
      "earlyLeak": 0.0004918757665774245,
      "acoustic": 0,
      "terminal": 0.012812311700502578,
      "residual": 0.9871860350861785,
      "gain": 1,
      "err": 0.000001653213318845992
    },
    {
      "N": 4,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.0001,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.704839446984789,
      "endParticipation": 0.000057036034278016393,
      "sourceParticipation": 0.9215311918366448,
      "predictedWeakLoss": 0.000034221620566809836,
      "earlyLeak": 0.0004918757548193651,
      "acoustic": 1.8395905207976019e-7,
      "terminal": 0.012812311180922673,
      "residual": 0.987185851646787,
      "gain": 1.0191028140440466,
      "err": 0.0000016532132383461682
    },
    {
      "N": 4,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.704839446984789,
      "endParticipation": 0.000057036034278016393,
      "sourceParticipation": 0.9215311918366448,
      "predictedWeakLoss": 0.000034221620566809836,
      "earlyLeak": 0.000491758268436994,
      "acoustic": 0.001840116130953664,
      "terminal": 0.01280711248656051,
      "residual": 0.98535111883223,
      "gain": 1.0173255659072198,
      "err": 0.0000016525502558194302
    },
    {
      "N": 5,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.7048455176345578,
      "endParticipation": 0.000004472345302636378,
      "sourceParticipation": 0.9215931957493682,
      "predictedWeakLoss": 0.0000026834071815818266,
      "earlyLeak": 0.00003846371928190044,
      "acoustic": 0,
      "terminal": 0.0010104248206347832,
      "residual": 0.9989879113356547,
      "gain": 1,
      "err": 0.0000016638437105517825
    },
    {
      "N": 5,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.0001,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.7048455176345578,
      "endParticipation": 0.000004472345302636378,
      "sourceParticipation": 0.9215931957493682,
      "predictedWeakLoss": 0.0000026834071815818266,
      "earlyLeak": 0.00003846371831373239,
      "acoustic": 2.0251965255185483e-7,
      "terminal": 0.001010424777616584,
      "residual": 0.9989877088590918,
      "gain": 1.1662657418895954,
      "err": 0.0000016638436390500616
    },
    {
      "N": 5,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.7048455176345578,
      "endParticipation": 0.000004472345302636378,
      "sourceParticipation": 0.9215931957493682,
      "predictedWeakLoss": 0.0000026834071815818266,
      "earlyLeak": 0.00003845406780080204,
      "acoustic": 0.0020253301059380726,
      "terminal": 0.0010099944383942642,
      "residual": 0.9969630123132317,
      "gain": 1.163665914473955,
      "err": 0.0000016631424360508442
    },
    {
      "N": 3,
      "material": "power",
      "interaction": "cubic",
      "eps": 0,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.7121433415543055,
      "endParticipation": 0.000149309713361378,
      "sourceParticipation": 0.9409496446255804,
      "predictedWeakLoss": 0.00008958582801682679,
      "earlyLeak": 0.0015366973860918903,
      "acoustic": 0,
      "terminal": 0.03873203700342931,
      "residual": 0.9612662909110365,
      "gain": 1,
      "err": 0.0000016720855340948695
    },
    {
      "N": 3,
      "material": "power",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.7121433415543055,
      "endParticipation": 0.000149309713361378,
      "sourceParticipation": 0.9409496446255804,
      "predictedWeakLoss": 0.00008958582801682679,
      "earlyLeak": 0.0015364432770181415,
      "acoustic": 0.0015736592381765963,
      "terminal": 0.03871736736247778,
      "residual": 0.9597073019368956,
      "gain": 1,
      "err": 0.000001671462450033905
    },
    {
      "N": 3,
      "material": "random",
      "interaction": "cubic",
      "eps": 0,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.6991719361824058,
      "endParticipation": 0.0008280144774750915,
      "sourceParticipation": 0.907945282557983,
      "predictedWeakLoss": 0.000496808686485055,
      "earlyLeak": 0.006645852366523988,
      "acoustic": 0,
      "terminal": 0.16202304332266443,
      "residual": 0.8379754710308118,
      "gain": 1,
      "err": 0.0000014856465236842691
    },
    {
      "N": 3,
      "material": "random",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.6991719361824058,
      "endParticipation": 0.0008280144774750915,
      "sourceParticipation": 0.907945282557983,
      "predictedWeakLoss": 0.000496808686485055,
      "earlyLeak": 0.00664458969712522,
      "acoustic": 0.0005921793436219647,
      "terminal": 0.16198351518624704,
      "residual": 0.8374228201851973,
      "gain": 1,
      "err": 0.000001485284933505025
    },
    {
      "N": 3,
      "material": "random",
      "interaction": "cubic",
      "eps": 0,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.6994821206693203,
      "endParticipation": 0.00032364211527305777,
      "sourceParticipation": 0.9098412173978082,
      "predictedWeakLoss": 0.00019418526916383465,
      "earlyLeak": 0.0031991517245074136,
      "acoustic": 0,
      "terminal": 0.07951584215488473,
      "residual": 0.920482595227301,
      "gain": 1,
      "err": 0.0000015626178143102187
    },
    {
      "N": 3,
      "material": "random",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.6994821206693203,
      "endParticipation": 0.00032364211527305777,
      "sourceParticipation": 0.9098412173978082,
      "predictedWeakLoss": 0.00019418526916383465,
      "earlyLeak": 0.0031985788153084524,
      "acoustic": 0.001080090304267028,
      "terminal": 0.07949084288037703,
      "residual": 0.9194275046836303,
      "gain": 1,
      "err": 0.0000015621317256786505
    },
    {
      "N": 3,
      "material": "random",
      "interaction": "cubic",
      "eps": 0,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.6996012544964587,
      "endParticipation": 0.0004243252349189095,
      "sourceParticipation": 0.910273437166214,
      "predictedWeakLoss": 0.0002545951409513457,
      "earlyLeak": 0.003915306172408954,
      "acoustic": 0,
      "terminal": 0.09740662567630755,
      "residual": 0.9025918271993087,
      "gain": 1,
      "err": 0.0000015471243836398519
    },
    {
      "N": 3,
      "material": "random",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.6996012544964587,
      "endParticipation": 0.0004243252349189095,
      "sourceParticipation": 0.910273437166214,
      "predictedWeakLoss": 0.0002545951409513457,
      "earlyLeak": 0.003914595866091667,
      "acoustic": 0.000948816447216784,
      "terminal": 0.097377741820142,
      "residual": 0.9016718950632163,
      "gain": 1,
      "err": 0.0000015466694247554685
    },
    {
      "N": 3,
      "material": "gapless",
      "interaction": "cubic",
      "eps": 0,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 0.6895399948705276,
      "endParticipation": 0.4997917283765034,
      "sourceParticipation": 0.0100567911687664,
      "predictedWeakLoss": 0.299875037025902,
      "earlyLeak": 0.9958624504587458,
      "acoustic": 0,
      "terminal": 0.9999883125906557,
      "residual": 0.000011689695046448186,
      "gain": 1,
      "err": 2.3277118080256014e-9
    },
    {
      "N": 3,
      "material": "gapless",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 0.6895399948705276,
      "endParticipation": 0.4997917283765034,
      "sourceParticipation": 0.0100567911687664,
      "predictedWeakLoss": 0.299875037025902,
      "earlyLeak": 0.995632658144781,
      "acoustic": 0.00022870501710694425,
      "terminal": 0.9997592379819289,
      "residual": 0.00001205928455528512,
      "gain": 1,
      "err": 2.327000099917908e-9
    },
    {
      "N": 3,
      "material": "uniform",
      "interaction": "linear",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.704762076857249,
      "endParticipation": 0.0007263417019628864,
      "sourceParticipation": 0.9209525939266825,
      "predictedWeakLoss": 0.0004358050211777318,
      "earlyLeak": 0.006242973215600551,
      "acoustic": 0.0003124023753892024,
      "terminal": 0.15167630334327128,
      "residual": 0.8480097698360839,
      "gain": 1,
      "err": 0.0000015244452555445692
    },
    {
      "N": 3,
      "material": "uniform",
      "interaction": "power",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1,
      "port": 0.3,
      "omega": 1.704762076857249,
      "endParticipation": 0.0007263417019628864,
      "sourceParticipation": 0.9209525939266825,
      "predictedWeakLoss": 0.0004358050211777318,
      "earlyLeak": 0.006243323730785898,
      "acoustic": 0.0003200120145596457,
      "terminal": 0.15167550415943878,
      "residual": 0.8480029593895062,
      "gain": 1,
      "err": 0.000001524436495427713
    },
    {
      "N": 3,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 0.9,
      "port": 0.3,
      "omega": 1.704762076857249,
      "endParticipation": 0.0007263417019628864,
      "sourceParticipation": 0.9209525939266825,
      "predictedWeakLoss": 0.0004358050211777318,
      "earlyLeak": 0.00624326529907768,
      "acoustic": 0.00035338901725009666,
      "terminal": 0.15167066155908396,
      "residual": 0.847974425034019,
      "gain": 1,
      "err": 0.0000015243896469782304
    },
    {
      "N": 3,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.025,
      "detune": 1.1,
      "port": 0.3,
      "omega": 1.704762076857249,
      "endParticipation": 0.0007263417019628864,
      "sourceParticipation": 0.9209525939266825,
      "predictedWeakLoss": 0.0004358050211777318,
      "earlyLeak": 0.006243436129775157,
      "acoustic": 0.0003153371501737389,
      "terminal": 0.15167609740778368,
      "residual": 0.848007040998077,
      "gain": 1,
      "err": 0.0000015244439656558185
    },
    {
      "N": 3,
      "material": "uniform",
      "interaction": "cubic",
      "eps": 0.01,
      "dt": 0.0125,
      "detune": 1,
      "port": 0.3,
      "omega": 1.704762076857249,
      "endParticipation": 0.0007263417019628864,
      "sourceParticipation": 0.9209525939266825,
      "predictedWeakLoss": 0.0004358050211777318,
      "earlyLeak": 0.006243740491469387,
      "acoustic": 0.000639818967242941,
      "terminal": 0.15168570405726214,
      "residual": 0.8476744296509346,
      "gain": 1,
      "err": 4.732456022305954e-8
    }
  ],
  "calibration": [
    {
      "N": 1,
      "expected": 0.004274689354285259,
      "measured": 0.004265178773404012,
      "rel": -0.0022248589530167173
    },
    {
      "N": 2,
      "expected": 0.0003697091669841187,
      "measured": 0.0003694022057550389,
      "rel": -0.0008302775708372012
    },
    {
      "N": 3,
      "expected": 0.000029393819423891907,
      "measured": 0.00002938379540053343,
      "rel": -0.00034102486695997136
    },
    {
      "N": 4,
      "expected": 0.0000023080880905085672,
      "measured": 0.0000023072940275391644,
      "rel": -0.00034403494938872736
    },
    {
      "N": 5,
      "expected": 1.8098285870959745e-7,
      "measured": 1.8091760811047436e-7,
      "rel": -0.0003605346914525853
    }
  ],
  "maxLedger": 0.0000016720855340948695
}
~~~
