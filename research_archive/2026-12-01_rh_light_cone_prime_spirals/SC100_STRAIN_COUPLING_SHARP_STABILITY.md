# SC100 — strain-coupled acoustic waves: sharp extensivity threshold and soft-mode crossover
2026-12-05. Spiral Computation lane, manager handoff by this new file. P1/G1 remain OPEN. Prior SC99 commit 3c8ea88af0c007920f55cfc81a8e0b0283745f22 retrieved: unscreened displacement coupling g q S gives N² infrared collapse even after zero-mode removal. Root AGENTS, state/log/protocol beginnings, continuity and current BOARD M98 tail read; M98 harmonic spring arrangement result is distinct. CI checkpoint 8ebc40f unrelated to this experiment. Full earlier conversations and all peer records not recovered. No old files, native gates, registry, workflows or schedules changed.

## Exact analytic result (model-specific, independent audit pending)
Replace displacement coupling by reciprocal strain coupling to enforce mechanical translation symmetry, and add local repulsion. On a periodic N-site ring with unit lattice spacing and mass in reference units, define Dq_j=q_(j+1)-q_j, L=D*D, e=Dq, two wave fields a,b, n=|a|²+|b|², S=2 Re(conj(a)b), mean action A=<n>. Hamiltonian density
H=<J(|Da|²+|Db|²)+p²/2+c e²/2+g e S+u n²/2>.
J,c>0; A>0 fixed; g real nonzero. Model and coefficients chosen for test, not derived from URT or arithmetic. In dimensional units c is elastic stiffness, e is displacement difference, g is energy per strain per wave action, u is energy per action squared, so g²/c has the units of u. Canonical equations i dot a=J L a+u n a+g e b, i dot b=J L b+u n b+g e a; dot q=p, dot p=-c L q-g D*S. Unitary rotation psi±=(a±b)/sqrt(2) diagonalizes S=|psi+|²-|psi-|². Both branch actions, energy, total mechanical momentum conserved. Mean strain zero on ring. Completing square:
H=<J kinetic+p²/2+c(e+g S/c)²/2+(u-g²/c)n²/2+(g²/(2c))(n²-S²)>.
For u>=u_c=g²/c, H>=0 for every N and fixed A, including arbitrary concentration, hence uniform extensive lower bound. For u<u_c choose even N>=4 with psi+ concentrated at site 0 and psi- at site N/2, each squared amplitude N A/2, all other sites zero. Then <S>=0, e=-g S/c is exactly integrable to periodic q, p=0. Kinetic density is 2JA and H=2JA+(u-u_c) N A²/4, tending to -infinity linearly. Thus threshold is necessary AND sufficient for uniform lower boundedness of energy density on this class at fixed A, even under <S>=0. (Not a proof of equilibrium, continuum well-posedness or stability of arbitrary backgrounds.) Unlike SC99's N² acoustic divergence at bounded site amplitude, the failure below threshold here is concentration-driven, and disappears above threshold. For fixed bounded n the strain model has no growing infrared static susceptibility: e=-g(S-<S>)/c, displacement amplitude still scales as inverse wavenumber, not strain. Mechanical strain is the translation-invariant observable.

## Independent dynamic discriminator
Uniform plus-only wave density A and e=p=0 is an exact rotating solution (psi-=0 invariant). In rotating frame let r=delta n, e=delta Dq. At Fourier lattice eigenvalue lambda=4 sin²(pi k/N), epsilon=J lambda, linear equations:
r''=-epsilon(epsilon+2uA)r-2A epsilon g e;
e''=-c lambda e-g lambda r.
Product of squared frequencies = epsilon lambda [c(epsilon+2uA)-2A g²]. Trace = epsilon(epsilon+2uA)+c lambda. Hence same threshold separates long-wave modulational instability (u<u_c) from acoustic stability (u>u_c) in this particular homogeneous polarized state. At u=u_c, determinant=c J² lambda³, trace=(c+2u_c A J)lambda+J² lambda², so soft branch omega_-² ~ [c J²/(c+2u_c A J)]lambda², i.e. dynamic exponent z=2 instead of acoustic z=1. The other branch remains acoustic. This is a measurable physical prediction: calibrate J,c,g,u independently, prepare uniform polarized wave on rings of different length, measure density/strain oscillation frequency and compare omega_-(2N)/omega_-(N) approaching 1/4 at threshold versus 1/2 above it. Below threshold long wavelengths grow, with growth rate proportional to inverse length. Exact dimensionless threshold u c/g²=1 is conventional competition of local repulsion and elastic relaxation, not RH's 1/2; no arithmetic amplitude or prime input. Model may be implemented by a two-mode waveguide with movable bonds if the calibrated Hamiltonian applies. No lab measurements, novelty claim, or general RH falsification.

## Executed local certificate
Static concentrated trial at six sizes and three u values; independent real-space energy/force evaluation. Full nonlinear canonical plus-only subspace integrated by real-space RK4 in a rotating frame (not symplectic; measured drift). Small-amplitude single Fourier mode initialized with lower eigenvector strain/density ratio; frequency measured via actual zero crossing, unstable rate via arcosh of measured final/initial density. Eigenvector-assisted preparation and predicted-rate-dependent duration, but no frequency injected into evolution. Sizes 16,32,64, u=.125,.25,.5, dt .04,.02, J=c=A=1,g=.5. Broadband controls at N=32, density RMS .03, relaxed initial strain, zero initial velocity, T=32, golden, irrational non-golden and four seeded random phase sets for power exponents 0,2. No common pump, no primes or zeta. Action and RMS matched; initial energies not exactly matched because nonlinear kinetic energy differs. Temporal FFT of independently evolved fundamental density and strain (Hann window, coarse bins, not a complete spectrum). Numerical thresholds set in code, no post-fit constants. All numerical results are finite and model-dependent.
```json
{
  "staticRows": [
    {
      "N": 16,
      "u": 0.125,
      "H": 1.5000000000000004,
      "pred": 1.5,
      "action": 1.0000000000000002,
      "coh": 0,
      "force": 0
    },
    {
      "N": 16,
      "u": 0.25,
      "H": 2.000000000000001,
      "pred": 2,
      "action": 1.0000000000000002,
      "coh": 0,
      "force": 0
    },
    {
      "N": 16,
      "u": 0.5,
      "H": 3.000000000000001,
      "pred": 3,
      "action": 1.0000000000000002,
      "coh": 0,
      "force": 0
    },
    {
      "N": 32,
      "u": 0.125,
      "H": 1,
      "pred": 1,
      "action": 1,
      "coh": 0,
      "force": 0
    },
    {
      "N": 32,
      "u": 0.25,
      "H": 2,
      "pred": 2,
      "action": 1,
      "coh": 0,
      "force": 0
    },
    {
      "N": 32,
      "u": 0.5,
      "H": 4,
      "pred": 4,
      "action": 1,
      "coh": 0,
      "force": 0
    },
    {
      "N": 64,
      "u": 0.125,
      "H": -6.661338147750939e-16,
      "pred": 0,
      "action": 1.0000000000000002,
      "coh": 0,
      "force": 0
    },
    {
      "N": 64,
      "u": 0.25,
      "H": 2,
      "pred": 2,
      "action": 1.0000000000000002,
      "coh": 0,
      "force": 0
    },
    {
      "N": 64,
      "u": 0.5,
      "H": 6.000000000000002,
      "pred": 6,
      "action": 1.0000000000000002,
      "coh": 0,
      "force": 0
    },
    {
      "N": 128,
      "u": 0.125,
      "H": -2,
      "pred": -2,
      "action": 1,
      "coh": 0,
      "force": 0
    },
    {
      "N": 128,
      "u": 0.25,
      "H": 2,
      "pred": 2,
      "action": 1,
      "coh": 0,
      "force": 0
    },
    {
      "N": 128,
      "u": 0.5,
      "H": 10,
      "pred": 10,
      "action": 1,
      "coh": 0,
      "force": 0
    },
    {
      "N": 256,
      "u": 0.125,
      "H": -6.0000000000000036,
      "pred": -6,
      "action": 1.0000000000000002,
      "coh": 0,
      "force": 0
    },
    {
      "N": 256,
      "u": 0.25,
      "H": 2,
      "pred": 2,
      "action": 1.0000000000000002,
      "coh": 0,
      "force": 0
    },
    {
      "N": 256,
      "u": 0.5,
      "H": 18.000000000000007,
      "pred": 18,
      "action": 1.0000000000000002,
      "coh": 0,
      "force": 0
    },
    {
      "N": 512,
      "u": 0.125,
      "H": -14,
      "pred": -14,
      "action": 1,
      "coh": 0,
      "force": 0
    },
    {
      "N": 512,
      "u": 0.25,
      "H": 2,
      "pred": 2,
      "action": 1,
      "coh": 0,
      "force": 0
    },
    {
      "N": 512,
      "u": 0.5,
      "H": 34,
      "pred": 34,
      "action": 1,
      "coh": 0,
      "force": 0
    }
  ],
  "modes": [
    {
      "N": 16,
      "u": 0.125,
      "rate": 0.10066145120602148,
      "estimate": 0.100661451235518,
      "err": 2.9302715809365054e-10,
      "ref": 2.367708652895621e-10,
      "rateOverLambda": 0.6611983250165079,
      "rateOverSqrtLambda": 0.2579867882879903
    },
    {
      "N": 16,
      "u": 0.25,
      "rate": 0.12211390143314027,
      "estimate": 0.12211390142234405,
      "err": 8.841105625378987e-11,
      "ref": 6.752065058515239e-12,
      "rateOverLambda": 0.8021095078747823,
      "rateOverSqrtLambda": 0.3129676043669789
    },
    {
      "N": 16,
      "u": 0.5,
      "rate": 0.23570537278181783,
      "estimate": 0.23570537307540881,
      "err": 1.2455845244119246e-9,
      "ref": 9.268415228223398e-9,
      "rateOverLambda": 1.5482391304071212,
      "rateOverSqrtLambda": 0.6040929410181913
    },
    {
      "N": 32,
      "u": 0.125,
      "rate": 0.07525146667137894,
      "estimate": 0.07525146663360088,
      "err": 5.020241999886821e-10,
      "ref": 8.151950591609286e-10,
      "rateOverLambda": 1.9581723868619578,
      "rateOverSqrtLambda": 0.38386891526503836
    },
    {
      "N": 32,
      "u": 0.25,
      "rate": 0.031242099567089704,
      "estimate": 0.03124209959599618,
      "err": 9.252409949311868e-10,
      "ref": 8.834278523268107e-10,
      "rateOverLambda": 0.8129730806048879,
      "rateOverSqrtLambda": 0.15937059305160897
    },
    {
      "N": 32,
      "u": 0.5,
      "rate": 0.10947192429077021,
      "estimate": 0.10947192430927422,
      "err": 1.6902967914234068e-10,
      "ref": 3.097666312925543e-10,
      "rateOverLambda": 2.848647458513395,
      "rateOverSqrtLambda": 0.5584325553811071
    },
    {
      "N": 64,
      "u": 0.125,
      "rate": 0.04026307332976819,
      "estimate": 0.04026307334878868,
      "err": 4.724054480931272e-10,
      "ref": 5.277086156712026e-10,
      "rateOverLambda": 4.180767174450046,
      "rateOverSqrtLambda": 0.4102810443093489
    },
    {
      "N": 64,
      "u": 0.25,
      "rate": 0.007854871704686569,
      "estimate": 0.007854871710547003,
      "err": 7.460889683841287e-10,
      "ref": 9.431199611774887e-10,
      "rateOverLambda": 0.8156205442516614,
      "rateOverSqrtLambda": 0.08004120648018391
    },
    {
      "N": 64,
      "u": 0.5,
      "rate": 0.05354379167308438,
      "estimate": 0.05354379165063187,
      "err": 4.193299041332921e-10,
      "ref": 6.885518269641231e-10,
      "rateOverLambda": 5.559787371147301,
      "rateOverSqrtLambda": 0.5456116721142946
    }
  ],
  "controls": [
    {
      "u": 0.25,
      "power": 0,
      "kind": 0,
      "peak": 0.1968416449617665,
      "tv": 1.8016027180398005e-12,
      "initialE": 0.1250918036627962
    },
    {
      "u": 0.25,
      "power": 0,
      "kind": 1,
      "peak": 0.1968416449617665,
      "tv": 2.308177303238629e-12,
      "initialE": 0.1250907923001813
    },
    {
      "u": 0.25,
      "power": 0,
      "kind": 2,
      "peak": 0.1968416449617665,
      "tv": 5.3345979792549605e-12,
      "initialE": 0.12509074564625777
    },
    {
      "u": 0.25,
      "power": 0,
      "kind": 3,
      "peak": 0.1968416449617665,
      "tv": 6.03643173169769e-12,
      "initialE": 0.12508973404705873
    },
    {
      "u": 0.25,
      "power": 0,
      "kind": 4,
      "peak": 0.1968416449617665,
      "tv": 4.5368911440156786e-12,
      "initialE": 0.12509108595473456
    },
    {
      "u": 0.25,
      "power": 0,
      "kind": 5,
      "peak": 0.1968416449617665,
      "tv": 6.914359152404831e-12,
      "initialE": 0.1250884034727299
    },
    {
      "u": 0.25,
      "power": 2,
      "kind": 0,
      "peak": 0.1968416449617665,
      "tv": 3.882187536189729e-13,
      "initialE": 0.12502939667139654
    },
    {
      "u": 0.25,
      "power": 2,
      "kind": 1,
      "peak": 0.1968416449617665,
      "tv": 8.543218363706067e-14,
      "initialE": 0.12502890589599913
    },
    {
      "u": 0.25,
      "power": 2,
      "kind": 2,
      "peak": 0.1968416449617665,
      "tv": 4.011627700096497e-13,
      "initialE": 0.12502870955602094
    },
    {
      "u": 0.25,
      "power": 2,
      "kind": 3,
      "peak": 0.1968416449617665,
      "tv": 5.087194287226382e-13,
      "initialE": 0.1250286741877568
    },
    {
      "u": 0.25,
      "power": 2,
      "kind": 4,
      "peak": 0.1968416449617665,
      "tv": 6.176436443839677e-13,
      "initialE": 0.12502906921985504
    },
    {
      "u": 0.25,
      "power": 2,
      "kind": 5,
      "peak": 0.1968416449617665,
      "tv": 6.173368947486081e-13,
      "initialE": 0.1250277679287314
    },
    {
      "u": 0.5,
      "power": 0,
      "kind": 0,
      "peak": 0.1968416449617665,
      "tv": 6.798439215333429e-10,
      "initialE": 0.2502043036627962
    },
    {
      "u": 0.5,
      "power": 0,
      "kind": 1,
      "peak": 0.1968416449617665,
      "tv": 2.5674952473645464e-10,
      "initialE": 0.25020329230018123
    },
    {
      "u": 0.5,
      "power": 0,
      "kind": 2,
      "peak": 0.1968416449617665,
      "tv": 5.296978641278823e-10,
      "initialE": 0.2502032456462578
    },
    {
      "u": 0.5,
      "power": 0,
      "kind": 3,
      "peak": 0.1968416449617665,
      "tv": 7.727409566973603e-10,
      "initialE": 0.25020223404705877
    },
    {
      "u": 0.5,
      "power": 0,
      "kind": 4,
      "peak": 0.1968416449617665,
      "tv": 8.811408827402148e-10,
      "initialE": 0.2502035859547346
    },
    {
      "u": 0.5,
      "power": 0,
      "kind": 5,
      "peak": 0.1968416449617665,
      "tv": 7.715556325248616e-10,
      "initialE": 0.25020090347273
    },
    {
      "u": 0.5,
      "power": 2,
      "kind": 0,
      "peak": 0.1968416449617665,
      "tv": 7.47081373924769e-11,
      "initialE": 0.2501418966713966
    },
    {
      "u": 0.5,
      "power": 2,
      "kind": 1,
      "peak": 0.1968416449617665,
      "tv": 2.926566000005643e-11,
      "initialE": 0.25014140589599915
    },
    {
      "u": 0.5,
      "power": 2,
      "kind": 2,
      "peak": 0.1968416449617665,
      "tv": 4.005238486793379e-11,
      "initialE": 0.250141209556021
    },
    {
      "u": 0.5,
      "power": 2,
      "kind": 3,
      "peak": 0.1968416449617665,
      "tv": 7.408520047727404e-11,
      "initialE": 0.2501411741877568
    },
    {
      "u": 0.5,
      "power": 2,
      "kind": 4,
      "peak": 0.1968416449617665,
      "tv": 9.271455189836419e-11,
      "initialE": 0.2501415692198551
    },
    {
      "u": 0.5,
      "power": 2,
      "kind": 5,
      "peak": 0.1968416449617665,
      "tv": 8.590528820968439e-11,
      "initialE": 0.2501402679287314
    }
  ],
  "maxE": 1.7756573988947366e-11,
  "maxA": 1.1107115227559916e-11,
  "maxQ": 1.5569143196891844e-16,
  "maxFreq": 1.2455845244119246e-9,
  "maxRefine": 9.268415228223398e-9,
  "maxTV": 8.811408827402148e-10,
  "trajectories": 66,
  "assertions": true
}
```

Executable JS (run with Node or any ES2020 runtime; throws if acceptance fails):
```javascript
function certificate(){
  const J=1,c=1,g=.5,A=1,uc=g*g/c, phi=(1+Math.sqrt(5))/2;
  function eigen(N,k,u){const l=4*Math.sin(Math.PI*k/N)**2, e=J*l, a=e*(e+2*u*A), b=c*l, v=2*A*e*g*g*l;const hi=(a+b+Math.sqrt((a-b)**2+4*v))/2;return {l,lo:(a*b-v)/hi,hi};}
  function staticTrial(N,u){
    let a=Array(N).fill(0),b=Array(N).fill(0);a[0]=Math.sqrt(N*A/2); b[N/2]=a[0]; // plus and minus components
    let S=a.map((x,j)=>x*x-b[j]*b[j]),e=S.map(x=>-g*x/c);
    let q=[0];for(let j=0;j<N-1;j++)q.push(q[j]+e[j]);let m=q.reduce((s,x)=>s+x,0)/N;q=q.map(x=>x-m);
    let H=0,action=0,coh=0,force=0;
    for(let j=0;j<N;j++){let k=(j+1)%N,h=(j+N-1)%N,z=q[k]-q[j],n=a[j]*a[j]+b[j]*b[j];H+=J*((a[k]-a[j])**2+(b[k]-b[j])**2)+c*z*z/2+g*z*S[j]+u*n*n/2;action+=n;coh+=S[j];force=Math.max(force,Math.abs(c*(q[k]+q[h]-2*q[j])+g*(S[j]-S[h])));}
    return {N,u,H:H/N,pred:2*J*A+(u-uc)*N*A*A/4,action:action/N,coh:coh/N,force};
  }
  // Full nonlinear canonical subspace psi_minus=0, in frame exp(-i u A t).
  function integrate(N,u,r,e0,T,dt){
    const y=new Float64Array(4*N),tmp=new Float64Array(4*N),ks=Array.from({length:4},()=>new Float64Array(4*N));
    let q=0;for(let j=0;j<N;j++){y[j]=Math.sqrt(A+r[j]);y[2*N+j]=q;q+=e0[j];}
    let qm=y.slice(2*N,3*N).reduce((s,x)=>s+x,0)/N;for(let j=0;j<N;j++)y[2*N+j]-=qm;
    function rhs(z,out){
      for(let j=0;j<N;j++){let k=(j+1)%N,h=(j+N-1)%N,x=z[j],v=z[N+j],n=x*x+v*v,nh=z[h]**2+z[N+h]**2,qq=z[2*N+j],ee=z[2*N+k]-qq, pot=u*(n-A)+g*ee;
        out[j]=J*(2*v-z[N+k]-z[N+h])+pot*v;out[N+j]=-J*(2*x-z[k]-z[h])-pot*x;out[2*N+j]=z[3*N+j];out[3*N+j]=c*(z[2*N+k]+z[2*N+h]-2*qq)+g*(n-nh);}
    }
    function obs(){let H=0,action=0,mq=0,mp=0,rr=0,ii=0,er=0,ei=0;for(let j=0;j<N;j++){let k=(j+1)%N,x=y[j],v=y[N+j],n=x*x+v*v,qq=y[2*N+j],ee=y[2*N+k]-qq,p=y[3*N+j],ang=2*Math.PI*j/N;H+=J*((y[k]-x)**2+(y[N+k]-v)**2)+p*p/2+c*ee*ee/2+g*ee*n+u*n*n/2;action+=n;mq+=qq;mp+=p;rr+=(n-A)*Math.cos(ang);ii+=(n-A)*Math.sin(ang);er+=ee*Math.cos(ang);ei+=ee*Math.sin(ang);}return [H/N,action/N,mq/N,mp/N,2*rr/N,2*ii/N,2*er/N,2*ei/N];}
    let o0=obs(), maxE=0,maxA=0,maxQ=0,prev=o0[4],cross=null, samples=[],steps=Math.ceil(T/dt),h=T/steps, stride=Math.max(1,Math.floor(steps/256));
    for(let i=1;i<=steps;i++){
      rhs(y,ks[0]);for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*ks[0][j]/2;rhs(tmp,ks[1]);for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*ks[1][j]/2;rhs(tmp,ks[2]);for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*ks[2][j];rhs(tmp,ks[3]);for(let j=0;j<y.length;j++)y[j]+=h*(ks[0][j]+2*ks[1][j]+2*ks[2][j]+ks[3][j])/6;
      let o=obs();maxE=Math.max(maxE,Math.abs(o[0]-o0[0]));maxA=Math.max(maxA,Math.abs(o[1]-o0[1]));maxQ=Math.max(maxQ,Math.abs(o[2]),Math.abs(o[3]));if(cross===null&&prev>0&&o[4]<=0)cross=(i-1+prev/(prev-o[4]))*h;prev=o[4];if(i%stride===0)samples.push(o.slice(4));
    }
    const last=obs(), powers=[];let len=samples.length, sampleDt=h*stride;for(let k=1;k<=Math.floor(len/2);k++){let pow=0;for(let channel=0;channel<4;channel++){let re=0,im=0;for(let j=0;j<len;j++){let win=.5-.5*Math.cos(2*Math.PI*j/(len-1)),ang=2*Math.PI*k*j/len;re+=win*samples[j][channel]*Math.cos(ang);im+=win*samples[j][channel]*Math.sin(ang);}pow+=re*re+im*im;}powers.push(pow);}
    let peak=1+powers.indexOf(Math.max(...powers));let tot=powers.reduce((s,x)=>s+x,0);return {maxE,maxA,maxQ,cross,final:last[4],initial:o0[4],initialE:o0[0],peak:2*Math.PI*peak/(sampleDt*len),spectrum:powers.map(x=>x/tot)};
  }
  let staticRows=[],modes=[],controls=[],maxE=0,maxA=0,maxQ=0,maxFreq=0,maxRefine=0,maxTV=0;
  for(let N of [16,32,64,128,256,512])for(let u of [.125,.25,.5])staticRows.push(staticTrial(N,u));
  for(let x of staticRows)if(Math.abs(x.H-x.pred)>1e-10||x.force>1e-10||Math.abs(x.action-A)>1e-12||Math.abs(x.coh)>1e-12)throw Error("static trial");
  for(let N of [16,32,64])for(let u of [.125,.25,.5]){
    let {l,lo}=eigen(N,1,u),rate=Math.sqrt(Math.abs(lo)),T=(lo<0?Math.acosh(3):2.0)/rate,amp=1e-6,ratio=-g*l/(c*l-lo);
    let r=Array.from({length:N},(_,j)=>amp*Math.cos(2*Math.PI*j/N)),e=r.map(x=>ratio*x);
    let vals=[.04,.02].map(dt=>integrate(N,u,r,e,T,dt));
    let estimates=vals.map(v=>lo<0?Math.acosh(v.final/v.initial)/T:Math.PI/(2*v.cross));
    let err=Math.abs(estimates[1]/rate-1),ref=Math.abs(estimates[1]-estimates[0])/rate;
    maxFreq=Math.max(maxFreq,err);maxRefine=Math.max(maxRefine,ref);for(let v of vals){maxE=Math.max(maxE,v.maxE);maxA=Math.max(maxA,v.maxA);maxQ=Math.max(maxQ,v.maxQ);}
    modes.push({N,u,rate,estimate:estimates[1],err,ref,rateOverLambda:rate/l,rateOverSqrtLambda:rate/Math.sqrt(l)});
  }
  function phases(kind){let seed=12345+kind*109;return Array.from({length:5},(_,j)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return 2*Math.PI*(kind===0?j/phi**2:kind===1?j/Math.sqrt(2):seed/2**32);});}
  for(let u of [.25,.5])for(let power of [0,2])for(let kind=0;kind<6;kind++){
    const N=32,ps=phases(kind), weights=ps.map((_,j)=>(j+1)**(-power/2)), norm=Math.sqrt(weights.reduce((s,x)=>s+x*x,0)/2);
    const r=Array.from({length:N},(_,j)=>.03*weights.reduce((s,w,k)=>s+w*Math.cos(2*Math.PI*(k+1)*j/N+ps[k]),0)/norm),e=r.map(x=>-g*x/c);
    const vs=[.04,.02].map(dt=>integrate(N,u,r,e,32,dt));
    // Time sample grid same for dt choices: 800/1600 steps, stride 3/6.
    let tv=.5*vs[0].spectrum.reduce((s,x,j)=>s+Math.abs(x-vs[1].spectrum[j]),0);
    maxTV=Math.max(maxTV,tv);for(let v of vs){maxE=Math.max(maxE,v.maxE);maxA=Math.max(maxA,v.maxA);maxQ=Math.max(maxQ,v.maxQ);}
    controls.push({u,power,kind,peak:vs[1].peak,tv,initialE:vs[1].initialE});
  }
  let result={staticRows,modes,controls,maxE,maxA,maxQ,maxFreq,maxRefine,maxTV,trajectories:2*(modes.length+controls.length)};
  result.assertions=maxE<2e-6&&maxA<2e-6&&maxQ<1e-8&&maxFreq<.002&&maxRefine<.001&&maxTV<.002&&Math.abs(modes.find(x=>x.N===64&&x.u===uc).rateOverLambda-1/Math.sqrt(1.5))<.01;
  return result;
}
const result=certificate();
console.log(JSON.stringify(result,null,2));
if(!result.assertions) throw Error("certificate tolerance");
```
RESUME HERE: sharp stability threshold repaired SC99 infrared defect only in modified model with independently chosen repulsive energy. Soft quadratic mode is not an arithmetic frequency spectrum. Next: use independently calibrated strain model with both branches populated and matched action, energy, polarization; test long-time mode mixing at, above and below threshold and look for distinct arithmetic predictions only after generic acoustic controls. Independent audit needed; no gate closed. No user-facing discovery notification warranted (model-specific standard wave physics).
