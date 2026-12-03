# SC44 — short-range core robustness versus relevant long-range attraction for the autonomous logarithmic clock

2026-12-03. Spiral Computation lane; physics-first. Prior source SC43 commit 22476b57e82d212a3528a645ed4c25cb75c9df23, exact file SC43_autonomous_conformal_shape_clock.md blob 2d3c246806bf03ba61dbe01b06779b1cf2aa8cdc. Preflight read AGENTS.md, continuity protocol 61459cfddab270c187cf628ed60b84749d290a0c, research state 9ae17501ea62b37fb6f3b41c9a781b1af49987c8, protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461 excerpts; board b14ba552f6b4075488cca378efe1e414b58a02b1 latest M41 and matching topic lines; SPIRAL_COMPUTATION b5cf0ec045a5b69b1d94193f72665477940b01a7 and LOG_TIME 0e476ebd87746c21000fd1d377efcd4565ff0b76 tails and topic lines; recovered prior conversation summaries. SC43 ideal inverse-square angular clock at E=0, positive-E freeze and arbitrary log frequency. SC42 stationary reindexing obstruction remains distinct. M41 vortex connection and L19 cusp instability are distinct models; no claim to duplicate or supersede them. Full historical transcripts, old queue and CI and auxiliary peer files not recovered. No modifications to existing files, board, old gates, workflows or schedules.

## Exact result: relevance of the tail

Use SC43's linked radial coordinate r and N angular rotors with kinetic energy p^2/2 + K/r^2, K=sum_i w_i^2/(2N), w_i=N times angular canonical momentum. Replace the singular angular potential U(theta)/r^2 by U(theta)/(r^2+a^2) and add central attraction -b/r^q, q>0, b>=0, a>=0. Units are dimensionless with independently chosen length R0, time t0, total mass M; dimensional U has units energy*length^2, a length, b energy*length^q. The angular kinetic metric is still the linked-guide idealization; we do not claim full regularity at r=0 (r>=1 throughout proof). No imposed drive or arithmetic inputs. Assume smooth rotation-invariant U on the torus, -g<=U<=0, J(1)<0, E=0, initially outward at r=1. H=p^2/2+K/r^2+U/(r^2+a^2)-b/r^q. Set f=r^2/(r^2+a^2), J=K+fU, internal clock d tau=dt/r^2. Hamilton equations theta_tau=w, w_tau=-N f grad U; radial force p_dot=2K/r^3+2r U/(r^2+a^2)^2-bq/r^(q+1). Cancellation gives the exact leakage equation dJ/dt=f'(r) U p. Consequently along outward motion dJ/dr=f' U, and -g(1-f(r))<=J_inf-J(r)<=0 whenever r reaches infinity. In particular J0-g<=J(r)<=J0<0. Energy conservation gives

    (r r_dot)^2=2[-J(r)+b r^(2-q)].

The outward branch cannot turn because right side stays bounded below by -2J0>0. On compact r ranges all w are bounded since K=J-fU<=J0+g; thus no finite-r breakdown. For q>0 the radial velocity is bounded for r>=1 (all terms in p^2=2[-J/r^2+b/r^q] bounded), so r goes to infinity only at infinite physical time. J converges by monotonicity and finite total leakage. Even though individual shape energies are not separately conserved, this exact bound is independent of shape trajectory/chaos. Total sum w is exactly conserved by rotation invariance.

Write x=log r, then d tau/dx=1/sqrt(2[-J+b exp((2-q)x)]). If b=0 or q>=2, let A=-J_inf+b*1_(q=2) (when b=0 the indicator irrelevant). A>0. For q>2 and b>0 define d=min(2,q-2), otherwise d=2; since J-J_inf=O(r^-2), d tau/dx=(2A)^(-1/2)+O(exp(-d x)), hence tau=x/sqrt(2A)+constant+O(exp(-d x)). Also dt/dx=r^2/sqrt(2[-J+b r^(2-q)]) implies t~r^2/(2 sqrt(2A)) by elementary integration or l'Hopital. Therefore tau=log(t)/(2 sqrt(2A))+O(1). This is robust to the specified finite-core angular softening and faster radial tails, not to arbitrary perturbations. Exact conserved mean unwrapped angle Theta=sum theta_i/N obeys Theta(t)-Theta(0)=(sum w_i/N)*tau(t), so it has a measurable log-time phase whenever net angular momentum is nonzero. No claim that arbitrary relative shape modes remain periodic or have the same spectrum after perturbation. Mean angular phase is a collective observable on continuously tracked lifts; exp(i sum theta_i) is single-valued on the angular torus.

If b>0 and 0<q<2, d tau/dx <= exp(-(1-q/2)x)/sqrt(2b), and asymptotically equality in the sense of ratio tending to one. Exact future upper bound

    tau_inf-tau(r) <= r^(q/2-1)/[(1-q/2)*sqrt(2b)].

In fact the ratio to this upper bound tends to one by integrating the asymptotic with uniform tail error; t~r^(1+q/2)/[(1+q/2)sqrt(2b)]. All individual unwrapped angles converge, with remaining excursions at most sqrt(2N(J0+g)) times the upper bound. For any bounded continuous angular readout, the normalized nonzero log-time Fourier coefficient tends to zero by convergence to a constant and Cesaro averaging. Even an arbitrarily weak slower-decaying central attraction destroys the persistent log phase asymptotically; crossover when b r^(2-q) is comparable to -J_inf, not a fitted constant. Threshold q=2 follows from competition of radial powers and kinetic geometry. It is not sigma=1/2 or a universal physical law. If E>0, any outward unbounded branch of this model has p->sqrt(2E), hence finite tau; if E<0 there is no unbounded branch because both potentials and angular kinetic term vanish at infinity on such an outward branch (bounded w as above). Conservation of H prevents dynamical convergence of total energy from a nonzero value to zero. These facts do not exclude subsystem energy redistribution in a larger model. The separatrix is selected in the initial data, not generated as an attractor.

Physical discriminator: prepare the same angular coordinates and velocities on an outward linked radial guide, independently calibrate softened angular potential and small central tail (e.g. engineered 1/r vs 1/r^3), reset initial radial kinetic energy to E=0 using separately calibrated potentials. Measure radial flight law, total angular momentum and unwrapped mean angle. Compare late equal-log-radius intervals: for slower attraction with q<2 their clock increments ratio tends to exp[-(1-q/2)*Delta x]; for b=0 or q>=2 it tends to one. The two readouts together distinguish phase freezing from ordinary geometry/clock rescaling; mean angular momentum and energy must be measured independently. Finite guide range, damping, actual potential realization, energy detuning, constraint and angular winding measurement limit interpretation. No laboratory validation. No prime labels or zeta amplitudes encoded or found. This is a scoped structural result consistent with classical mechanics, not a literature-novelty claim.

## Executed numerical test

Local JavaScript, 10 angular preparations: uniform, golden, non-golden geometric, linear power profile, three golden randomized phases and three matched-phase randomized weight controls. Identical initial angular velocities and phases across all 7 radial models within each preparation (same K=.65 and nonzero mean w=.35); radial speeds reset by independently specified energy. Different phase/weight preparations do not match angular potential energy, and are not independent statistical replications. Parameters a=.5, b=.05, q=1,1.5,2,2.5,3 plus core-only and ideal baseline chosen before calculation, not fitted. Two resolutions over x=0..24. Log-radius solver integrates independent J leakage along with angular coordinates, momenta, clock and physical flight time. E=0 is enforced by using the energy-derived radial branch; therefore this solver is NOT an independent energy-conservation test. A separate direct physical-time RK4 integrates full Hamilton equations to the predicted time at x=2, with independent energy check, for each configuration/model/resolution. Longer direct physical-time integration would be vulnerable to zero-energy separatrix numerical drift and is not claimed. The ratio of clock increments is measured on x=[12,18] and [18,24]; this is not a Fourier-spectrum identification. All final assertions succeeded in local execution; no CI claim. Refinement is numerical uncertainty only, not a confidence interval. No simulated primes or zeta frequencies as inputs.

Raw summary:
```json
{
  "trajectories": 140,
  "independentPhysicalTimeTrajectories": 140,
  "configurations": 10,
  "seed": 441203,
  "Jerr": 2.6623148130511254e-13,
  "Lerr": 3.3084646133829665e-14,
  "phaseErr": 2.2390977960640157e-12,
  "monotone": 0,
  "physErr": 3.7017091614188757e-9,
  "energyErr": 3.3433457391485177e-10,
  "refinement": 5.983547879395701e-8,
  "leakageRatio": 0.9485107284020328,
  "ratios": [
    {
      "model": "ideal",
      "ratioRange": [
        0.9999999999998591,
        1.0000000000007547
      ],
      "predRatio": null,
      "asymError": 0,
      "tauRange": [
        15.34512031426823,
        19.428355739083653
      ],
      "maxTailRatio": 0
    },
    {
      "model": "core",
      "ratioRange": [
        0.999999999998776,
        0.9999999999999379
      ],
      "predRatio": null,
      "asymError": 9.867995309775779e-12,
      "tauRange": [
        15.585719026708192,
        19.371111372186864
      ],
      "maxTailRatio": 0
    },
    {
      "model": "q1",
      "ratioRange": [
        0.049787898329060706,
        0.04978834720449726
      ],
      "predRatio": 0.049787068367863944,
      "asymError": 4.510827267267814e-10,
      "tauRange": [
        3.0128768911503823,
        3.428702392190779
      ],
      "maxTailRatio": 0.9975053664858358
    },
    {
      "model": "q1.5",
      "ratioRange": [
        0.22484185382232513,
        0.2257538049670379
      ],
      "predRatio": 0.22313016014842982,
      "asymError": 0.00007340833660274271,
      "tauRange": [
        5.946352687978551,
        6.741118738270319
      ],
      "maxTailRatio": 0.9439156596165176
    },
    {
      "model": "q2",
      "ratioRange": [
        0.999999999998811,
        0.9999999999998348
      ],
      "predRatio": null,
      "asymError": 9.869660644312717e-12,
      "tauRange": [
        15.263402182112722,
        18.77531779161712
      ],
      "maxTailRatio": 0
    },
    {
      "model": "q2.5",
      "ratioRange": [
        1.000015611397853,
        1.0000240521729626
      ],
      "predRatio": null,
      "asymError": 1.981082901059139e-7,
      "tauRange": [
        15.55287699512729,
        19.31902108069112
      ],
      "maxTailRatio": 0
    },
    {
      "model": "q3",
      "ratioRange": [
        1.0000000213240843,
        1.0000000328503587
      ],
      "predRatio": null,
      "asymError": 1.1128764576540107e-11,
      "tauRange": [
        15.56702940618124,
        19.34499882783076
      ],
      "maxTailRatio": 0
    }
  ]
}
```

Executable reproduction (same function executed):
```javascript
function experiment(){
 const N=4,g=2,k=.12,phi=(1+Math.sqrt(5))/2, sum=a=>a.reduce((s,v)=>s+v,0);
 let seed=441203;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const norm=a=>a.map(v=>N*v/sum(a)),base=[.2,1.3,2.5,4.1];
 const cfgs=[["uniform",norm([1,1,1,1]),base],["golden",norm([1,phi,phi**2,phi**3]),base],["nongolden",norm([1,1.4,1.4**2,1.4**3]),base],["power",norm([1,2,3,4]),base]];
 for(let i=0;i<3;i++){const p=Array.from({length:N},()=>2*Math.PI*rng());cfgs.push(["phase"+i,cfgs[1][1],p],["random"+i,norm(Array.from({length:N},()=>.2+2*rng())),p]);}
 const models=[["ideal",0,0,2],["core",.5,0,2],["q1",.5,.05,1],["q1.5",.5,.05,1.5],["q2",.5,.05,2],["q2.5",.5,.05,2.5],["q3",.5,.05,3]];
 const K=w=>sum(w.map(v=>v*v))/(2*N);
 const mean=.35,raw=[1.4,-.8,.3,-.9],sc=Math.sqrt((.65-mean*mean/2)*2*N/sum(raw.map(v=>v*v))),w0=raw.map(v=>mean+sc*v);
 function pot(th,wt){let U=-g,G=Array(N).fill(0);for(let i=0;i<N;i++){let j=(i+1)%N,d=th[i]-th[j];U+=k*wt[i]*(1-Math.cos(d));let z=k*wt[i]*Math.sin(d);G[i]+=z;G[j]-=z;}return [U,G];}
 function rk(y,t,h,f){const A=f(t,y),B=f(t+h/2,y.map((v,i)=>v+h*A[i]/2)),C=f(t+h/2,y.map((v,i)=>v+h*B[i]/2)),D=f(t+h,y.map((v,i)=>v+h*C[i]));return y.map((v,i)=>v+h*(A[i]+2*B[i]+2*C[i]+D[i])/6);}
 function run(cfg,model,M){
  const [name,wt,th]=cfg,[modelName,a,b,q]=model,a2=a*a;
  const ff=x=>1/(1+a2*Math.exp(-2*x)),J0=K(w0)+ff(0)*pot(th,wt)[0];
  const speed=(x,J)=>Math.sqrt(2*(-J+b*Math.exp((2-q)*x)));
  function dx(x,y){const th=y.slice(0,N),w=y.slice(N,2*N),J=y[2*N],f=ff(x),[U,G]=pot(th,wt),v=speed(x,J);return [...w.map(z=>z/v),...G.map(z=>-N*f*z/v),2*f*(1-f)*U,1/v,Math.exp(2*x)/v];}
  let y=[...th,...w0,J0,0,0],Jerr=0,Lerr=0,phaseErr=0,monotone=0,at={},prev=J0,obs=0;
  for(let i=1;i<=M;i++){let x=24*i/M;y=rk(y,x-24/M,24/M,dx);let w=y.slice(N,2*N),theta=y.slice(0,N),J=y[2*N],tau=y[2*N+1];Jerr=Math.max(Jerr,Math.abs(J-K(w)-ff(x)*pot(theta,wt)[0]));Lerr=Math.max(Lerr,Math.abs(sum(w)-N*mean));phaseErr=Math.max(phaseErr,Math.abs((sum(theta)-sum(th))/N-mean*tau));monotone=Math.max(monotone,J-prev);prev=J;obs=Math.max(obs,...w.map(z=>Math.abs(z)));if(i===M/12||i===M/2||i===3*M/4||i===M)at[x]=y.slice();}
  const z=at[2],tEnd=z[2*N+2],p0=speed(0,J0);
  function phys(t,y){let r=y[0],p=y[1],th=y.slice(2,N+2),w=y.slice(N+2,2*N+2),[U,G]=pot(th,wt);return [p,2*K(w)/r**3+2*r*U/(r*r+a2)**2-b*q/r**(q+1),...w.map(z=>z/r**2),...G.map(z=>-N*z/(r*r+a2)),1/r**2];}
  let yy=[1,p0,...th,...w0,0],energyErr=0,P=M/3;
  for(let i=0;i<P;i++){yy=rk(yy,i*tEnd/P,tEnd/P,phys);let r=yy[0],p=yy[1],theta=yy.slice(2,N+2),w=yy.slice(N+2,2*N+2);energyErr=Math.max(energyErr,Math.abs(p*p/2+K(w)/r**2+pot(theta,wt)[0]/(r*r+a2)-b/r**q));}
  const physErr=Math.max(Math.abs(yy[0]/Math.exp(2)-1),Math.abs(yy[1]-speed(2,z[2*N])/Math.exp(2)),...z.slice(0,2*N).map((v,i)=>Math.abs(v-yy[i+2])),Math.abs(z[2*N+1]-yy[2*N+2]));
  const J12=at[12][2*N],J24=y[2*N],T12=at[12][2*N+1],T18=at[18][2*N+1],T24=y[2*N+1],d1=T18-T12,d2=T24-T18;
  let asymError=null,tailRatio=null,incrementRatio=d2/d1,predRatio=null;
  if(b>0&&q<2){predRatio=Math.exp((q/2-1)*6);tailRatio=(T24-T12)*Math.sqrt(2*b)*(1-q/2)*Math.exp((1-q/2)*12);asymError=Math.abs(speed(24,J24)/(Math.sqrt(2*b)*Math.exp((1-q/2)*24))-1);}
  else{const A=-J12+(q===2?b:0);asymError=Math.abs(Math.sqrt(2*A)/speed(24,J24)-1);}
  const Jbound=g*(1-ff(12)), leakageRatio=Jbound>0?(J12-J24)/Jbound:0;
  return {name,model:modelName,M,J0,J12,J24,Jerr,Lerr,phaseErr,monotone,physErr,energyErr,obs,incrementRatio,predRatio,tailRatio,asymError,leakageRatio,T24,final:y.slice(0,2*N)};
 }
 const rows=[];for(const cfg of cfgs)for(const model of models)for(const M of [6144,12288])rows.push(run(cfg,model,M));
 const fine=rows.filter(r=>r.M===12288),max=k=>Math.max(...fine.map(r=>r[k]));
 const refinement=Math.max(...fine.map(r=>{const z=rows.find(v=>v.name===r.name&&v.model===r.model&&v.M===6144);return Math.max(...r.final.map((v,i)=>Math.abs(v-z.final[i])),Math.abs(r.T24-z.T24));}));
 const ratios=models.map(([model])=>{let z=fine.filter(r=>r.model===model);return {model,ratioRange:[Math.min(...z.map(r=>r.incrementRatio)),Math.max(...z.map(r=>r.incrementRatio))],predRatio:z[0].predRatio,asymError:Math.max(...z.map(r=>r.asymError)),tauRange:[Math.min(...z.map(r=>r.T24)),Math.max(...z.map(r=>r.T24))],maxTailRatio:Math.max(...z.map(r=>r.tailRatio??0))};});
 const receipt={trajectories:rows.length,independentPhysicalTimeTrajectories:rows.length,configurations:cfgs.length,seed:441203,Jerr:max("Jerr"),Lerr:max("Lerr"),phaseErr:max("phaseErr"),monotone:max("monotone"),physErr:max("physErr"),energyErr:max("energyErr"),refinement,leakageRatio:max("leakageRatio"),ratios};
 if(!(receipt.Jerr<1e-7&&receipt.Lerr<1e-10&&receipt.phaseErr<1e-9&&receipt.monotone<1e-10&&receipt.physErr<1e-5&&receipt.energyErr<1e-7&&refinement<1e-5&&receipt.leakageRatio<=1.0001&&ratios.every(r=>r.maxTailRatio<=1.000001&&r.asymError<.005)))throw Error(JSON.stringify(receipt));
 return receipt;
}
console.log(JSON.stringify(experiment(),null,2));
```

## RESUME HERE / manager handoff

Scoped exact core robustness and tail relevance: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. P1 OPEN. The physically crucial distinction is that short-range core corrections do not by themselves destroy the ideal log clock, but a weaker long-range attraction with q<2 does; neither mechanism selects arithmetic or the zero-energy state. No new fundamental law, no broad falsification of RH-as-physics, no user notification warranted. Next: distinguish the conserved-energy separatrix from an autonomous subsystem threshold in a larger reciprocal model with radiation/energy exchange and an independently measurable energy flux; avoid further exponent sweeps or prescribing a clock. Preserve previous research and schedules.
