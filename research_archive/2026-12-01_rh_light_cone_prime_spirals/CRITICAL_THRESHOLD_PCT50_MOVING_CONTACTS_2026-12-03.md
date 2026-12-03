# PCT50 — reciprocal moving contacts: passive node tracking and energy ledger

2026-12-03. Handoff to RH Light Cone Manager Bot, M50. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite-dimensional model identities; numerical observations finite-time only. P1/G1 OPEN. No notification.

Preflight: AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, BOARD 8d1e90c6 M50 explicitly assigns reciprocal moving contact work/node tracking. PCT49 64f1e0be accepted by manager; PCE17 64d3e9c3 conservative two-polarization rotors and PCE48 26c53888 conditional adiabatic frozen point masses; X53 4875f763 traveling strain pressure. Distinct here: multimode ring with genuinely moving dissipative contacts, convective power and reciprocal torque, and largest zero-dissipation invariant set. Static damper nodal protection is known (e.g. https://catalogimages.wiley.com/images/db/pdf/9780470517383.excerpt.pdf p.56; related passive node enforcement https://doi.org/10.1002/msd2.12090). Not literature novelty. Auxiliary lanes and older transcripts not exhaustively recovered. Cathedral unrelated CI summary 0bd27b08 PASS at 20:31:32 UTC, run 47192363544.

Hypothesis: physical contacts with no arithmetic feedback may autonomously migrate to common wave nodes, preserving a subset of the wave spectrum. Test whether this is a unique spectral selector or preparation/material dependent. Model: finite Fourier truncation of mean-zero scalar ring, radius unit R, speed c; time R/c, modal mass m0 and displacement ell, energy m0 ell²(c/R)². Q=(q_jc,q_js), P=Qdot, u(theta)=sum q_jc cos(j theta)+q_js sin(j theta). Independent frequencies omega_j²=j²+disp*j^4, disp>=0, j=1..K (distinct positive). Two sliding grounded spring/dashpot contacts on separate circular tracks so they can pass; angular inertia M_a>0 in units m0 ell². Contact angles theta_a, momenta l_a. Potential V_a=k_a |u_a|^r/r, r=2 or 4, k_a>=0; H= sum (P²+omega² Q²)/2 + sum l²/(2M)+sum V_a. Rayleigh dissipation R_D= sum [gamma (partial_t u+theta_dot partial_theta u)^2+zeta theta_dot²]/2, with independently chosen nonnegative coefficients. This is a passive grounded dissipator surrogate, not explicit radiation or a moving-mass string; no external drive, no arithmetic target. Modal projection nonlocal at finite K; no strict causal propagation claim.

Let D_a=partial_t u_a+theta_dot_a u'_a, F_a=V'_a(u_a)+gamma D_a. Then Qddot=-omega² Q-sum F_a basis(theta_a), ldot_a=-F_a u'_a-zeta theta_dot_a. Exact total Hdot=-sum gamma D_a²-zeta theta_dot_a². Wave work W_wdot=-sum F_a partial_t u_a; mechanical contact work W_mdot=-sum F_a theta_dot_a u'_a. Independent budgets: Delta E_wave=W_w; Delta E_slide=W_m-Q_slide; Delta V=-W_w-W_m-Q_contact. These follow directly from the chain rule; using partial_t u instead of D in the dashpot law would not describe the stated material contact. J=sum j(q_jc p_js-q_js p_jc)+sum l_a; Jdot=-sum zeta theta_dot_a for freely moving contacts, by simultaneous rotation symmetry. Fixed-contact control is a constrained system with unmeasured reaction torque, no J assertion. No prime or half threshold inserted.

Exact asymptotic restriction, for finite K, positive gamma,zeta and nonnegative k_a: energy sublevel compact on angles modulo 2pi and other bounded variables; LaSalle implies omega-limit set lies in largest invariant subset of Hdot=0. There theta_dot=0 and D_a=partial_t u_a=0 throughout the trajectory; each u_a constant, hence modal force is constant. Solution decomposes static qbar plus free harmonics at distinct frequencies. Contact time-independence forces each nonzero harmonic to vanish at both contacts at all times. Static part satisfies (diag omega²) qbar +sum V'_a(u_a) basis=0 with u_a=qbar dot basis. Dot by qbar yields sum omega² qbar²+sum k_a |u_a|^r=0, hence qbar=0. Conversely stationary contacts with all harmonic amplitudes vanishing there are exactly invariant, because F_a=0. Nonzero surviving j requires sin(j*(theta_2-theta_1))=0 and an appropriate standing phase. Any allowed harmonic j can satisfy this by different separation; nothing privileges primes, log modes or the half line. The zero-wave manifold with any stationary contact geometry is also invariant. This proves approach to a set, not convergence to a particular contact configuration or positive wave survival; it is not a proof of asymptotic stability of individual dark orbits. Degenerate equal frequencies across different j excluded. No asymptotic claim when either damping coefficient vanishes.

Executed V8 RK4 with augmented independent work/heat/angular impulse integration. 27 runs, paired moving/clamped standing waves j=2,3,4, traveling and broadband starts, quartic potential, dispersive power-law stiffness, lossless and individual damping controls, zero coupling, golden separation, eight random starts/materials, step and cutoff refinement, longer observation. Max normalized ledger residual 0.0000022445269164452688. Finite truncation and investigator-selected prepared states; no lab or CI validation. A larger K changes the model; not a rigorous continuum convergence certificate. Node-gap diagnostic |sin(j_dom Delta theta)| for dominant final harmonic is necessary but not sufficient for exact nodal state; use contact RMS, modal fractions and retained energy jointly. Contact and sliding heat are irreversible in surrogate only; no claims about actual radiation. No fundamental arithmetic selection established, no decisive falsification of broader RH-physics hypothesis.

## Exact executed reproduction (standalone Node)
~~~javascript
function pct50(){
 let seed=501203;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 function run({K=6,j=3,angles=[.21,1.47],M=[.15,.19],kap=[.6,.7],gam=.10,zeta=.18,r=2,disp=0,init="standing",fixed=false,dt=.01,T=160,phase=.31}={}){
  const n=2*K, b=2*n, L=b+4, N=L+5, w2=Array.from({length:n},(_,i)=>{let h=1+(i>>1);return h*h+disp*h**4});
  let y=new Float64Array(N);y[b]=angles[0];y[b+1]=angles[1];
  if(init==="broad"){for(let i=0;i<n;i++){y[i]=(2*rng()-1)/Math.sqrt(w2[i]*n);y[n+i]=(2*rng()-1)/Math.sqrt(n)}}else{let i=2*(j-1),w=Math.sqrt(w2[i]);y[i]=Math.cos(phase)/w;y[i+1]=Math.sin(phase)/w;if(init==="travel"){y[n+i]=-Math.sin(phase);y[n+i+1]=Math.cos(phase)}}
  function evalState(y,dy){
   let Ew=0,J=0,Ek=0,V=0,damp=0,slide=0,pw=0,pm=0,du2=0,speed2=0,energies=[];
   for(let i=0;i<n;i++){let e=.5*(y[n+i]**2+w2[i]*y[i]**2);Ew+=e;if(i%2===0){energies.push(e);J+=(1+(i>>1))*(y[i]*y[n+i+1]-y[i+1]*y[n+i]);}else energies[energies.length-1]+=e;if(dy){dy[i]=y[n+i];dy[n+i]=-w2[i]*y[i]}}
   for(let a=0;a<2;a++){
    let th=y[b+a],vel=fixed?0:y[b+2+a]/M[a],U=0,Ut=0,Ux=0,c=[],s=[];
    for(let h=1;h<=K;h++){let i=2*(h-1),co=Math.cos(h*th),si=Math.sin(h*th);c.push(co);s.push(si);U+=co*y[i]+si*y[i+1];Ut+=co*y[n+i]+si*y[n+i+1];Ux+=h*(-si*y[i]+co*y[i+1])}
    let D=Ut+vel*Ux,F=kap[a]*Math.sign(U)*Math.abs(U)**(r-1)+gam*D;
    V+=kap[a]*Math.abs(U)**r/r;Ek+=.5*M[a]*vel*vel;J+=fixed?0:y[b+2+a];
    damp+=gam*D*D;slide+=zeta*vel*vel;pw-=F*Ut;pm-=F*Ux*vel;du2+=D*D;speed2+=vel*vel;
    if(dy){dy[b+a]=vel;dy[b+2+a]=fixed?0:-F*Ux-zeta*vel;for(let h=0;h<K;h++){dy[n+2*h]-=F*c[h];dy[n+2*h+1]-=F*s[h]}}
   }
   if(dy){dy[L]=damp;dy[L+1]=slide;dy[L+2]=pw;dy[L+3]=pm;dy[L+4]=fixed?0:-zeta*(y[b+2]/M[0]+y[b+3]/M[1])}
   return {Ew,Ek,V,H:Ew+Ek+V,J,du2,speed2,energies}
  }
  const start=evalState(y),k1=new Float64Array(N),k2=new Float64Array(N),k3=new Float64Array(N),k4=new Float64Array(N),z=new Float64Array(N);
  let eerr=0,jerr=0,werr=0,merr=0,serr=0,du=0,sp=0,last=0,steps=Math.round(T/dt);dt=T/steps;
  for(let step=0;step<steps;step++){
   evalState(y,k1);for(let i=0;i<N;i++)z[i]=y[i]+dt*k1[i]/2;
   evalState(z,k2);for(let i=0;i<N;i++)z[i]=y[i]+dt*k2[i]/2;
   evalState(z,k3);for(let i=0;i<N;i++)z[i]=y[i]+dt*k3[i];
   evalState(z,k4);for(let i=0;i<N;i++)y[i]+=dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6;
   if(step%20===0||step===steps-1){let a=evalState(y);eerr=Math.max(eerr,Math.abs(a.H+y[L]+y[L+1]-start.H)/start.H);if(!fixed)jerr=Math.max(jerr,Math.abs(a.J-start.J-y[L+4])/Math.max(1,Math.abs(start.J)));werr=Math.max(werr,Math.abs(a.Ew-start.Ew-y[L+2])/start.H);merr=Math.max(merr,Math.abs(a.Ek-start.Ek-y[L+3]+y[L+1])/start.H);serr=Math.max(serr,Math.abs(a.V-start.V+y[L+2]+y[L+3]+y[L])/start.H);if(step>=.8*steps){last++;du+=a.du2;sp+=a.speed2}}
  }
  let a=evalState(y),d=y[b+1]-y[b],dominant=1+a.energies.indexOf(Math.max(...a.energies));
  let nodeGap=Math.abs(Math.sin(dominant*d));
  if(Math.max(eerr,jerr,werr,merr,serr)>2e-4)throw Error("ledger "+JSON.stringify({K,init,dt,eerr,jerr,werr,merr,serr}));
  return {K,j,angles,M,kap,gam,zeta,r,disp,init,fixed,dt,T,phase,E0:start.H,retained:a.Ew/start.H,heat:y[L]/start.H,slideHeat:y[L+1]/start.H,work:y[L+3]/start.H,delta:d,dominant,nodeGap,duRms:Math.sqrt(du/last),speedRms:Math.sqrt(sp/last),modeShares:a.energies.map(e=>e/a.Ew),eerr,jerr,werr,merr,serr};
 }
 let rows=[];
 for(let j of [2,3,4])for(let fixed of [false,true])rows.push(run({j,fixed}));
 rows.push(run({init:"travel"}),run({init:"broad"}),run({r:4}),run({disp:.04}),run({gam:0,zeta:0}),run({gam:0}),run({zeta:0}),run({kap:[0,0],gam:0}),run({angles:[.21,.21+2*Math.PI/((1+Math.sqrt(5))/2)**2]}));
 for(let i=0;i<8;i++)rows.push(run({j:2+i%3,angles:[rng()*2*Math.PI,rng()*2*Math.PI],M:[.07+.3*rng(),.07+.3*rng()],kap:[.35+.5*rng(),.35+.5*rng()],gam:.05+.12*rng(),zeta:.08+.2*rng(),phase:rng()*2*Math.PI}));
 rows.push(run({dt:.005}),run({K:10,dt:.005}),run({T:320}),run({j:3,fixed:true,dt:.005}));
 if(Math.abs(rows[0].retained+rows[0].heat+rows[0].slideHeat-1)>.15)throw Error("unexpected storage");
 if(Math.abs(rows[4].retained)<0)throw Error("unreachable");
 return rows
}
console.log(JSON.stringify(pct50(),null,2));
~~~

## Raw results
~~~json
[
  {
    "K": 6,
    "j": 2,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.6406245513794231,
    "retained": 0.04357202494642618,
    "heat": 0.7127319841156422,
    "slideHeat": 0.24368838696304324,
    "work": 0.24368858411367797,
    "delta": -0.0007231407734051842,
    "dominant": 1,
    "nodeGap": 0.000723140710379541,
    "duRms": 0.01492765336238546,
    "speedRms": 0.004032789102006333,
    "modeShares": [
      0.5177503350973003,
      0.3975036600218592,
      0.07413677261582957,
      0.007604182454288801,
      0.0009141348893429055,
      0.002090914921379177
    ],
    "eerr": 4.081374716492508e-9,
    "jerr": 9.658260580192035e-10,
    "werr": 8.33390985287154e-9,
    "merr": 6.529961419088067e-10,
    "serr": 3.9122720124794245e-9
  },
  {
    "K": 6,
    "j": 2,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": true,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.6406245513794231,
    "retained": 0.001326178574128227,
    "heat": 0.9986677626414995,
    "slideHeat": 0,
    "work": 0,
    "delta": 1.26,
    "dominant": 2,
    "nodeGap": 0.5823306495240819,
    "duRms": 0.01679072885413493,
    "speedRms": 0,
    "modeShares": [
      0.09555333727770694,
      0.8993156203394833,
      0.0015869000467310349,
      0.0013871639325642334,
      0.0018442433918467254,
      0.00031273501166776573
    ],
    "eerr": 2.471043551462799e-9,
    "jerr": 0,
    "werr": 1.6667945263931508e-9,
    "merr": 0,
    "serr": 2.6615690906353804e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5428846958900525,
    "retained": 0.10614829166653222,
    "heat": 0.7324961945056985,
    "slideHeat": 0.16133420523974618,
    "work": 0.1613346948807858,
    "delta": 1.0473193522122548,
    "dominant": 3,
    "nodeGap": 0.00036540303883978126,
    "duRms": 0.008474611330214241,
    "speedRms": 0.002306968414469744,
    "modeShares": [
      0.0010116181046571629,
      0.00018621222410123258,
      0.9981288995596918,
      0.000022728678667232462,
      0.000008291604272832341,
      0.0006422498286097614
    ],
    "eerr": 2.591532693490498e-8,
    "jerr": 2.6829245075576935e-9,
    "werr": 2.8065326760933707e-8,
    "merr": 5.563828947319504e-10,
    "serr": 3.0422585418954603e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": true,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5428846958900525,
    "retained": 0.026703380476079154,
    "heat": 0.9731450510802798,
    "slideHeat": 0,
    "work": 0,
    "delta": 1.26,
    "dominant": 3,
    "nodeGap": 0.5959172238077642,
    "duRms": 0.055291386051182986,
    "speedRms": 0,
    "modeShares": [
      0.000595253246445495,
      0.00007557033333154066,
      0.9934526178699047,
      0.003724727526332272,
      0.001639819111349503,
      0.0005120119126364361
    ],
    "eerr": 6.923144920144004e-9,
    "jerr": 0,
    "werr": 9.09419765489503e-9,
    "merr": 0,
    "serr": 2.5774833238398224e-9
  },
  {
    "K": 6,
    "j": 4,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5264698461031392,
    "retained": 0.24169769654373763,
    "heat": 0.6564985757748109,
    "slideHeat": 0.10177177769493184,
    "work": 0.10177424944886705,
    "delta": 0.7815161104193213,
    "dominant": 4,
    "nodeGap": 0.01552758787907005,
    "duRms": 0.02887025224544699,
    "speedRms": 0.007297652060586317,
    "modeShares": [
      0.000007475866314084672,
      0.000012752916403476033,
      0.001314560089279411,
      0.998423816812137,
      0.00023367287432797477,
      0.000007721441538036315
    ],
    "eerr": 4.1890310993942013e-7,
    "jerr": 3.732439971676493e-9,
    "werr": 4.191992407768563e-7,
    "merr": 4.080394641772728e-10,
    "serr": 4.4477114843362906e-9
  },
  {
    "K": 6,
    "j": 4,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": true,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5264698461031392,
    "retained": 0.00014123072383653113,
    "heat": 0.9998553672341062,
    "slideHeat": 0,
    "work": 0,
    "delta": 1.26,
    "dominant": 3,
    "nodeGap": 0.5959172238077642,
    "duRms": 0.004148186275741164,
    "speedRms": 0,
    "modeShares": [
      0.0015985383815851385,
      0.11004098867910268,
      0.8796907967520133,
      0.0041515391586016805,
      0.0034022951025607707,
      0.0011158419261361103
    ],
    "eerr": 6.385398127293688e-9,
    "jerr": 0,
    "werr": 9.636334939741064e-9,
    "merr": 0,
    "serr": 3.90740700535618e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "travel",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 1.0428846958900526,
    "retained": 0.03556770094184152,
    "heat": 0.610264495497497,
    "slideHeat": 0.35406650187301175,
    "work": 0.3540708241960943,
    "delta": 1.5690982538036273,
    "dominant": 2,
    "nodeGap": 0.0033961394541266567,
    "duRms": 0.02442333320535498,
    "speedRms": 0.008825781141415972,
    "modeShares": [
      0.016540467518875755,
      0.9784975623165825,
      0.00033439343974387076,
      0.0020543998240066504,
      0.00011527864946678187,
      0.002457898251324532
    ],
    "eerr": 2.3848834765448558e-9,
    "jerr": 1.2843013319496777e-8,
    "werr": 1.4812275571642604e-9,
    "merr": 4.2630677385835877e-10,
    "serr": 1.934165017626521e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "broad",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.35220823086512343,
    "retained": 0.08782934041478778,
    "heat": 0.8821836660319147,
    "slideHeat": 0.029986221594206507,
    "work": 0.02998631306476586,
    "delta": 1.5703627366766726,
    "dominant": 4,
    "nodeGap": 0.0017343596034017316,
    "duRms": 0.004898601224848581,
    "speedRms": 0.001092545504340958,
    "modeShares": [
      0.0008530195961070157,
      0.34952155160015447,
      0.00001264810961192063,
      0.4672658299121533,
      0.0000024006191524081144,
      0.18234455016282086
    ],
    "eerr": 2.95522653709136e-7,
    "jerr": 1.2217987510609873e-8,
    "werr": 2.988137516250436e-7,
    "merr": 7.480666889767314e-10,
    "serr": 3.4116346007641556e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 4,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.501739375679617,
    "retained": 0.2671758280784,
    "heat": 0.730899826559308,
    "slideHeat": 0.0019242823332594452,
    "work": 0.0019243052314568741,
    "delta": 1.0077736976976885,
    "dominant": 3,
    "nodeGap": 0.11799601965769826,
    "duRms": 0.028359184368676595,
    "speedRms": 0.0007321197477244396,
    "modeShares": [
      0.000012155292452524484,
      0.000009814355241093282,
      0.9996813799069418,
      0.000003428801757154354,
      0.0000052669740118896535,
      0.00028795466959569577
    ],
    "eerr": 3.6955118682564606e-8,
    "jerr": 1.910472682831177e-10,
    "werr": 3.7284567386217587e-8,
    "merr": 1.0244254545458787e-10,
    "serr": 2.329012336074767e-10
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0.04,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5315328646250385,
    "retained": 0.5954307668928253,
    "heat": 0.36399374693604875,
    "slideHeat": 0.04057186851409446,
    "work": 0.04057292252631829,
    "delta": 1.0461694869937095,
    "dominant": 3,
    "nodeGap": 0.003084187719068089,
    "duRms": 0.009501905562342353,
    "speedRms": 0.0034010296391104975,
    "modeShares": [
      0.00003158715451204801,
      0.00005866180768147535,
      0.999758430194915,
      0.0000023254875316023592,
      1.0221421249466152e-7,
      0.00014889314114739638
    ],
    "eerr": 2.5768367808200196e-7,
    "jerr": 5.196648895488404e-9,
    "werr": 2.601587588121048e-7,
    "merr": 2.0977933542951783e-10,
    "serr": 3.3497461641190197e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0,
    "zeta": 0,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5428846958900525,
    "retained": 0.97811543989223,
    "heat": 0,
    "slideHeat": 0,
    "work": 0.006590888175565564,
    "delta": 18.79068754809787,
    "dominant": 5,
    "nodeGap": 0.2901100843350223,
    "duRms": 0.8386827460109136,
    "speedRms": 0.6342504301517394,
    "modeShares": [
      0.0877320681522652,
      0.07222644691117866,
      0.24708448519505932,
      0.08817764255060853,
      0.32804954628506666,
      0.17672981090582152
    ],
    "eerr": 0.0000022445269164452688,
    "jerr": 1.5640797297773734e-7,
    "werr": 0.0000022164458823733267,
    "merr": 3.1769302029815553e-9,
    "serr": 3.7313768412212916e-8
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5428846958900525,
    "retained": 0.3553696399280424,
    "heat": 0,
    "slideHeat": 0.644566419056099,
    "work": 0.6445675625988916,
    "delta": 0.002161104119513646,
    "dominant": 1,
    "nodeGap": 0.002161102437321032,
    "duRms": 0.18664664324213015,
    "speedRms": 0.04400454163878611,
    "modeShares": [
      0.628506417566504,
      0.11194600885065119,
      0.20602876894705133,
      0.024587037376984963,
      0.007652234130149062,
      0.021279533128659434
    ],
    "eerr": 1.6106444748312194e-7,
    "jerr": 7.949937860796119e-9,
    "werr": 1.5732490560354167e-7,
    "merr": 6.259710599147764e-10,
    "serr": 4.738223618071693e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5428846958900525,
    "retained": 0.00010465481392153579,
    "heat": 0.9998776330452835,
    "slideHeat": 0,
    "work": 0.000013705228118394664,
    "delta": -0.6095455078049394,
    "dominant": 1,
    "nodeGap": 0.5724948773198445,
    "duRms": 0.005680007631205799,
    "speedRms": 0.00848901975174205,
    "modeShares": [
      0.7510323214746523,
      0.1748710612387665,
      0.039640188913528926,
      0.02779958713590967,
      0.004247741152406175,
      0.002409100084736546
    ],
    "eerr": 2.9237992345764167e-9,
    "jerr": 2.120487225046319e-9,
    "werr": 5.9565202669862996e-9,
    "merr": 2.872662500963241e-10,
    "serr": 6.294731771080476e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0,
      0
    ],
    "gam": 0,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5,
    "retained": 0.9999998380182429,
    "heat": 0,
    "slideHeat": 0,
    "work": 0,
    "delta": 1.26,
    "dominant": 3,
    "nodeGap": 0.5959172238077642,
    "duRms": 0.7878633611696807,
    "speedRms": 0,
    "modeShares": [
      0,
      0,
      1,
      0,
      0,
      0
    ],
    "eerr": 1.6198175711856777e-7,
    "jerr": 2.435551760271437e-15,
    "werr": 1.6198175711856777e-7,
    "merr": 0,
    "serr": 0
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      2.609963229728653
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5342164930138077,
    "retained": 0.12548083304624372,
    "heat": 0.7467589053480284,
    "slideHeat": 0.12775916534708492,
    "work": 0.12776007276091095,
    "delta": 2.0919878610680347,
    "dominant": 3,
    "nodeGap": 0.007221661202859539,
    "duRms": 0.014827668443016518,
    "speedRms": 0.0039473419006730535,
    "modeShares": [
      0.0002102370419349805,
      0.0053615650649116295,
      0.9939208360926357,
      0.000026269857670083377,
      5.304993274422324e-8,
      0.0004810388929146707
    ],
    "eerr": 2.658648051545401e-8,
    "jerr": 1.7589498191306063e-9,
    "werr": 2.8170079142106078e-8,
    "merr": 5.24693202536572e-10,
    "serr": 2.3308547207997236e-9
  },
  {
    "K": 6,
    "j": 2,
    "angles": [
      0.6437443646167155,
      1.9326713573710237
    ],
    "M": [
      0.21149581827223302,
      0.36772998050320893
    ],
    "kap": [
      0.46102915951050816,
      0.7797682150499895
    ],
    "gam": 0.06348561685532332,
    "zeta": 0.23787377296946943,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 2.8012199601351724,
    "E0": 0.5231407520754731,
    "retained": 0.05852752568805358,
    "heat": 0.6380234239229438,
    "slideHeat": 0.303446012334487,
    "work": 0.3034461295715802,
    "delta": 0.00865847900204475,
    "dominant": 1,
    "nodeGap": 0.00865837081582501,
    "duRms": 0.013438443398446796,
    "speedRms": 0.003059628605217841,
    "modeShares": [
      0.9719898009054715,
      0.0266473101637679,
      0.0011842316075250995,
      0.00011210434093692253,
      0.000059406182343328,
      0.000007146799955320636
    ],
    "eerr": 3.4017760542996524e-9,
    "jerr": 5.216258102541671e-10,
    "werr": 4.2746443060270755e-9,
    "merr": 1.427515604433951e-10,
    "serr": 9.80255354310978e-10
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.5864273030281779,
      0.13643491167885116
    ],
    "M": [
      0.13469067644793542,
      0.08903489152900876
    ],
    "kap": [
      0.7227378585608676,
      0.4520550145767629
    ],
    "gam": 0.10788136945106089,
    "zeta": 0.10468947311863304,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 2.9046030685594655,
    "E0": 0.5228462050155535,
    "retained": 0.07465287778112915,
    "heat": 0.7926525849039986,
    "slideHeat": 0.1326943794704458,
    "work": 0.13269438104556724,
    "delta": -0.0000074393761470559205,
    "dominant": 3,
    "nodeGap": 0.00002231812843931499,
    "duRms": 0.0013308501052068525,
    "speedRms": 0.00036342332226552203,
    "modeShares": [
      0.0006519062722318574,
      0.02203402056477421,
      0.9648168263305131,
      0.00789276515880676,
      0.0006753241131582571,
      0.003929157560516138
    ],
    "eerr": 3.5489990580456934e-8,
    "jerr": 1.431138409169197e-9,
    "werr": 3.822233340300342e-8,
    "merr": 9.566184374781524e-10,
    "serr": 2.5724381199551856e-9
  },
  {
    "K": 6,
    "j": 4,
    "angles": [
      0.47578421493944806,
      4.677958066701789
    ],
    "M": [
      0.2615701841469854,
      0.20158765274565668
    ],
    "kap": [
      0.5308447600342333,
      0.5922299686586484
    ],
    "gam": 0.15958772556856274,
    "zeta": 0.10871694774366916,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 3.916203387807516,
    "E0": 0.5099682267829354,
    "retained": 0.26245443011167674,
    "heat": 0.6999634950316141,
    "slideHeat": 0.037581760299695524,
    "work": 0.03758176175055854,
    "delta": 3.926994560727934,
    "dominant": 4,
    "nodeGap": 0.000014974962769081331,
    "duRms": 0.0008652076041135821,
    "speedRms": 0.00020901213456499948,
    "modeShares": [
      0.00002046516146670295,
      1.2966222890137153e-7,
      1.0001620328286075e-7,
      0.999979101979124,
      1.9967381282748205e-7,
      3.507164622321381e-9
    ],
    "eerr": 2.681675052477455e-7,
    "jerr": 9.081654519659151e-10,
    "werr": 2.6882951163603363e-7,
    "merr": 3.432046318585978e-10,
    "serr": 1.869110090844043e-9
  },
  {
    "K": 6,
    "j": 2,
    "angles": [
      3.6667095192721613,
      2.0180637421008902
    ],
    "M": [
      0.18958846494089812,
      0.33042614029720424
    ],
    "kap": [
      0.8366643262794241,
      0.4057342448737472
    ],
    "gam": 0.08887579052709044,
    "zeta": 0.26925876989960673,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 0.03709396001518343,
    "E0": 0.5510059186281966,
    "retained": 0.007218508535274746,
    "heat": 0.6840369226817576,
    "slideHeat": 0.30822828992434803,
    "work": 0.30822940122224346,
    "delta": -1.0406127520760413,
    "dominant": 1,
    "nodeGap": 0.8627142528361387,
    "duRms": 0.05357356768310924,
    "speedRms": 0.0024081664329356485,
    "modeShares": [
      0.7141268716365143,
      0.2566674271770723,
      0.02348677784986293,
      0.004571051556392595,
      0.0008367254704829616,
      0.0003111463096750633
    ],
    "eerr": 2.2228773566385257e-9,
    "jerr": 5.911452785611893e-10,
    "werr": 5.503802010001873e-9,
    "merr": 6.46222045371494e-10,
    "serr": 2.7646114612823362e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.44503943788464856,
      5.772257904225296
    ],
    "M": [
      0.2758792206458748,
      0.35056596650276334
    ],
    "kap": [
      0.4103556733112782,
      0.49515244180802254
    ],
    "gam": 0.16669627644121648,
    "zeta": 0.10978578764013947,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 1.111661913135074,
    "E0": 0.5429295770598221,
    "retained": 0.10178781595266818,
    "heat": 0.8848844092265619,
    "slideHeat": 0.013327767783875155,
    "work": 0.013327767774049051,
    "delta": 6.283185323898898,
    "dominant": 3,
    "nodeGap": 5.015793573610785e-8,
    "duRms": 0.000004332503083073367,
    "speedRms": 7.341102668532837e-7,
    "modeShares": [
      0.008786627384943308,
      0.14783199026594881,
      0.7831020396508424,
      0.05295028670053253,
      0.006059141361582207,
      0.0012699146361507632
    ],
    "eerr": 1.2628923627373478e-8,
    "jerr": 1.1459091522891818e-9,
    "werr": 1.0389954803638775e-8,
    "merr": 2.4039114977625926e-11,
    "serr": 2.4476069293926478e-9
  },
  {
    "K": 6,
    "j": 4,
    "angles": [
      5.022626203627444,
      1.375639467945527
    ],
    "M": [
      0.08260316560510547,
      0.3250492300186306
    ],
    "kap": [
      0.6673619216540828,
      0.8206752486526966
    ],
    "gam": 0.13071142789907753,
    "zeta": 0.24308644795790318,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 3.6756861279725164,
    "E0": 0.5137041089944492,
    "retained": 0.2885455847884353,
    "heat": 0.62941174958792,
    "slideHeat": 0.08204205759501183,
    "work": 0.08204208303140988,
    "delta": -3.9265217314568885,
    "dominant": 4,
    "nodeGap": 0.0018763410204185186,
    "duRms": 0.002905869192274778,
    "speedRms": 0.0007457321865846132,
    "modeShares": [
      0.000006836484492800045,
      0.0000012631490778625092,
      0.00006123938988560307,
      0.9999271818047407,
      0.0000034701000417135207,
      9.071761359585937e-9
    ],
    "eerr": 3.181577316427606e-7,
    "jerr": 3.612444361006384e-9,
    "werr": 3.233356438724959e-7,
    "merr": 3.5121928237658495e-9,
    "serr": 3.2242831017886405e-9
  },
  {
    "K": 6,
    "j": 2,
    "angles": [
      2.393000227550469,
      3.711091685956121
    ],
    "M": [
      0.34857240703888237,
      0.07664678753819318
    ],
    "kap": [
      0.5414123380556702,
      0.5900361009640619
    ],
    "gam": 0.10015788597986103,
    "zeta": 0.15248130817897618,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 6.179833345744119,
    "E0": 0.5097717238904821,
    "retained": 0.10881968827632998,
    "heat": 0.6144765024429885,
    "slideHeat": 0.2766165528002259,
    "work": 0.27662883444377184,
    "delta": 1.5689676137300728,
    "dominant": 2,
    "nodeGap": 0.0036574179755643143,
    "duRms": 0.025815627998400082,
    "speedRms": 0.007748077235083521,
    "modeShares": [
      0.006020366129282971,
      0.9855294248787158,
      0.000051181070353531184,
      0.00047048711908533736,
      0.00002823150500489549,
      0.00790030929755762
    ],
    "eerr": 6.567497007475752e-9,
    "jerr": 3.2799233815050677e-10,
    "werr": 1.0346517601004833e-8,
    "merr": 1.6945161815877262e-9,
    "serr": 2.0847505671349004e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      3.173361024184229,
      4.584369952609755
    ],
    "M": [
      0.22612853614147752,
      0.19244128473103045
    ],
    "kap": [
      0.6004788505611941,
      0.776764358067885
    ],
    "gam": 0.06467526386491955,
    "zeta": 0.16652151990681888,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 160,
    "phase": 2.5175621531517933,
    "E0": 0.5213151609204383,
    "retained": 0.0873075275335366,
    "heat": 0.7234507833390645,
    "slideHeat": 0.18923586228367653,
    "work": 0.18923587848806828,
    "delta": -0.0010600630909149977,
    "dominant": 2,
    "nodeGap": 0.0021201245935254464,
    "duRms": 0.006009318036831725,
    "speedRms": 0.00216241439166405,
    "modeShares": [
      0.018916603593324435,
      0.8621715594908923,
      0.1145349550603463,
      0.00405517037788654,
      0.00026616423038011033,
      0.00005554724717025994
    ],
    "eerr": 3.120416874118437e-8,
    "jerr": 2.6638852408666924e-9,
    "werr": 3.1105585379681365e-8,
    "merr": 2.042290518486324e-10,
    "serr": 1.635072973042259e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.005,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5428846958900525,
    "retained": 0.10614831045279696,
    "heat": 0.7324962004411806,
    "slideHeat": 0.16133420610620153,
    "work": 0.16133469626121644,
    "delta": 1.0473193510172858,
    "dominant": 3,
    "nodeGap": 0.00036539945393298265,
    "duRms": 0.008458938700245076,
    "speedRms": 0.002301199295731135,
    "modeShares": [
      0.0010116179953767411,
      0.00018621205936351483,
      0.9981288995505211,
      0.00002272864031149979,
      0.000008291609601833365,
      0.0006422501448254697
    ],
    "eerr": 3.220854128342684e-10,
    "jerr": 1.0801348704347902e-10,
    "werr": 4.68861279634577e-10,
    "merr": 3.5469905685979303e-11,
    "serr": 1.9130160383985044e-10
  },
  {
    "K": 10,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.005,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5428846958900525,
    "retained": 0.11319721189217352,
    "heat": 0.7185026158899401,
    "slideHeat": 0.16828414853803733,
    "work": 0.16828483799385852,
    "delta": 1.0476891466195235,
    "dominant": 3,
    "nodeGap": 0.0014747857341684285,
    "duRms": 0.010951912513107637,
    "speedRms": 0.0029932691460822797,
    "modeShares": [
      0.0009915587289996948,
      0.0006864934428947642,
      0.9973216103922321,
      0.000015511885341321083,
      0.0000062365374795489405,
      0.000532826253793193,
      0.0000047057633089821154,
      0.00000231396847807891,
      0.0004369662996485124,
      0.000001776727823826307
    ],
    "eerr": 8.068058032502798e-10,
    "jerr": 1.284646833354941e-10,
    "werr": 1.0102762170186507e-9,
    "merr": 2.6334208978158736e-11,
    "serr": 2.7751101014115574e-10
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": false,
    "dt": 0.01,
    "T": 320,
    "phase": 0.31,
    "E0": 0.5428846958900525,
    "retained": 0.10596677730858624,
    "heat": 0.7326711480181989,
    "slideHeat": 0.16136160667971006,
    "work": 0.1613616096327536,
    "delta": 1.0471445172015428,
    "dominant": 3,
    "nodeGap": 0.0001591019844936639,
    "duRms": 0.0011141399859160269,
    "speedRms": 0.0003507030125444149,
    "modeShares": [
      0.000048506416016336004,
      0.0000019277282713410086,
      0.9993059795407914,
      2.1800119014021958e-7,
      1.5662595539730926e-7,
      0.000643211687775417
    ],
    "eerr": 4.3775787392852123e-8,
    "jerr": 2.6829245075576935e-9,
    "werr": 4.592580409049286e-8,
    "merr": 5.563828947319504e-10,
    "serr": 3.0422585418954603e-9
  },
  {
    "K": 6,
    "j": 3,
    "angles": [
      0.21,
      1.47
    ],
    "M": [
      0.15,
      0.19
    ],
    "kap": [
      0.6,
      0.7
    ],
    "gam": 0.1,
    "zeta": 0.18,
    "r": 2,
    "disp": 0,
    "init": "standing",
    "fixed": true,
    "dt": 0.005,
    "T": 160,
    "phase": 0.31,
    "E0": 0.5428846958900525,
    "retained": 0.02670338176665261,
    "heat": 0.9731450562337235,
    "slideHeat": 0,
    "work": 0,
    "delta": 1.26,
    "dominant": 3,
    "nodeGap": 0.5959172238077642,
    "duRms": 0.05535297638715649,
    "speedRms": 0,
    "modeShares": [
      0.0005952508889997287,
      0.00007557094881817413,
      0.9934526133564227,
      0.003724730802285135,
      0.001639821349253125,
      0.0005120126542211189
    ],
    "eerr": 6.67375734065274e-10,
    "jerr": 0,
    "werr": 5.209816769572752e-10,
    "merr": 0,
    "serr": 1.618579439874259e-10
  }
]
~~~

Manager handoff: review LaSalle compactness and the independent convective work ledger. Compare surviving energy, dominant harmonics, contact RMS and spacing before identifying node capture. RESUME HERE: avoid repeated damping sweeps. If autonomous mobile geometry remains useful, look for a physical contact mechanism with independently calibrated finite-size footprint and reciprocal wave work, where selection is not limited to ideal point nodes. Preserve other lanes and schedules. No physical gate closed.
