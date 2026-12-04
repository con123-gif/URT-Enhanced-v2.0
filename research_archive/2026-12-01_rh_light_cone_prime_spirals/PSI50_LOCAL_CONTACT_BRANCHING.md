# PSI50 — Local reciprocal multichannel contact: hidden branching interference and finite log-phase flow

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the mathematical model below; P1/G1 remain open. Not a fundamental discovery. Manager handoff: many-channel physical branching can hide signed interference from unresolved direction counts; local microscopic contact supplies no autonomous prime-log hierarchy.

Preflight: AGENTS.md 8db0201d; latest BOARD.md d2a59d12 (M60 tail, explicit assignment many-channel branching); PSI49 full commit db5719f57b4600384cc584805baa7facee913d0c; SPIRAL_INTERACTIONS.md 63cdcb79 tail, RESEARCH_STATE cb6b54a1 excerpt, RESEARCH_LOG 8b070977 excerpt, protocol ca67d897 and continuity 61459cfd excerpts. Earlier PSI49 stipulated relativistic elastic sector mixing. Here replace it with a specified local Hamiltonian, but in a nonrelativistic, distinguishable massive-particle analogue, NOT a microscopic relativistic photon-mirror theory. Internal channels are degenerate. Prior records and old gates/workflows/registry untouched. Full historical transcripts, all peer auxiliary records, latest CI and literature novelty review not recovered. No claim of new physics relative to literature.

## Local interaction and exact conservation

Set hbar=1 for calculations. Two masses m,M, relative coordinate x and center of mass R, total momentum K and relative momentum q. Restore hbar by taking q as wave number, physical relative momentum hbar*q. H = -hbar²/(2(m+M)) d_R² - hbar²/(2 mu) d_x² + U delta(x), mu=mM/(m+M). U is a fixed real symmetric positive definite matrix on three degenerate internal states (units energy times length). No external momentum reservoir. Integrating Schrödinger's equation across zero gives continuous psi and derivative jump 2 Gamma psi(0), Gamma=mu U/hbar² (inverse length). For q>0, t=I+r, r=-i Gamma(qI+i Gamma)^(-1), t=q(qI+i Gamma)^(-1). Derived, not prescribed scattering matrix. Full two-direction S=[[t,r],[r,t]] is unitary: odd parity t-r=I; even parity t+r=(qI-i Gamma)(qI+i Gamma)^(-1). K and E=K²/(2(m+M))+q²/(2mu) conserved in hbar=1 units, and internal states are exactly degenerate. No bound states for positive U, no external work.

Prepare real nonnegative incident sector amplitudes A(K,q), B(K,q) with relative motion +q and -q, respectively, and both internal state i=0. Input (A,e^(i theta)B)/sqrt(2), each branch normalized. Outgoing relative-direction amplitudes for channel j are (t_ji A+r_ji e^(i theta)B)/sqrt(2), (r_ji A+t_ji e^(i theta)B)/sqrt(2). For j != i, t_ji=r_ji: summed probability in that internal channel is |r_ji|²(A²+B²+2AB cos theta). Hence exact phase 0 versus pi conversion contrast

  Delta P_convert = 4 integral dK dq A B sum_{j!=i}|r_ji(q)|².

But summing over internal states in the positive direction, t^dagger r is purely anti-Hermitian (diagonalize Gamma and obtain -i q gamma/(q²+gamma²)). Thus its diagonal is imaginary; real A,B give no integrated directional contrast between phase 0 and pi, pointwise in K,q. The missing conversion flux is offset by same-state output; total probability and energy conserved. Quadrature phases +/-pi/2 generally do change direction counts. This is a concrete channel-resolution discriminator, not evidence of a new universal law. "Direction" means relative momentum, not necessarily laboratory probe sign. Degenerate internal states can be measured after separating the particles. The outgoing internal and momentum channels generally correlate, but no entanglement entropy calculation is claimed.

Product input before projection onto incident relative sign: probe momentum packet at +p or -p with half-width w; mirror momentum packet centered zero with half-width v. Define a=m/(m+M), b=1-a, p1=aK+q, p2=bK-q, p3=aK-q, p4=bK+q. A=f((p1-p)/w)f(p2/v), B=f((p3+p)/w)f(p4/v), real even compact shapes, positive inside support. Normalize each projected branch. Jacobian unity. AB positive requires |aK|+|q-p|<w and |bK|+q<v; this is possible on an open set iff v>max(0,p-w). Therefore narrow mirror momentum preparation can remove phase contrast, independent of Gamma; for nonzero offdiagonal coupling and overlap, conversion contrast is positive (r_ji analytic in q, nonzero somewhere if Gamma_ji !=0 by large-q expansion). No exact support threshold for Gaussian tails. This repeats only the support principle of PSI49, while new local result distinguishes two independently measurable observables with different phase quadratures. A phase-incoherent mixture is the average of phases 0 and pi, or +/-pi/2.

## Exact log-frequency prediction, no arbitrary arithmetic

For positive eigenvalues gamma_j of Gamma, even parity eigenphase continuous from -pi to zero is delta_j(q)=-2 atan(gamma_j/q). Let X=log(q/q0), q0 an arbitrary reference wave number, X_j=log(gamma_j/q0). Measured eigenphase derivative is sech(X-X_j); sum D(X)=sum_j sech(X-X_j). Each contributes total phase winding pi, so integral D = n*pi (n=number of positive eigenvalues). The Fourier integral in X is

  F(omega)=pi sech(pi omega/2) sum_j exp(-i omega X_j).

Derive by y=exp(X-X_j), integral 2 int_0^infinity y^(-i omega)/(1+y²)dy=pi/sin(pi(1-i omega)/2)=pi sech(pi omega/2), using the Euler beta integral. Thus |F|<=n*pi sech(pi omega/2). These log-Fourier modes concern a swept scattering phase, not actual time oscillations. No autonomous arithmetic lines: all finite interference factors are set by independently calibrated coupling ratios. Degenerate gamma equal means no signed channel conversion, but nonzero phase flow; trace phase alone cannot diagnose internal mixing. The finite positive-matrix delta class has finite total phase flow; it cannot produce an unbounded log-spectral winding count. This is a scoped obstruction only, not a no-go for other physical systems. A finite set of imposed golden eigenvalue ratios simply produces imposed log-phase differences.

## Numerical experiment and controls

Executed JavaScript sandbox stationary scattering quadratures, 11 preparations at 180² and 360², four phases in each, plus 25 independent log-Fourier midpoint integrals on [-32,32] with 16000 points. Matrices O diag(gamma) O^T are explicitly chosen physical model couplings, not a substitute for Cathedral operators. No time-domain, CI, real-world data or rigorous quadrature enclosure. First execution reached Fourier stage but failed due to wrong coupling array index; corrected c[5] to c[6], reran the complete experiment. All final programmed assertions passed. Golden, generic power-law, random, diagonal, degenerate and narrow controls; no fitted constants.

Measured summary (probability contrasts, not percent; channel arrays ordered phases 0,pi,pi/2,-pi/2):
~~~json
{
  "maxLedger": 2.2315482794965646e-14,
  "maxLocal": 5.551115123125783e-16,
  "maxKinematic": 1.3322676295501878e-15,
  "maxRefine": 6.132396246361083e-7,
  "maxFourier": 3.588240815588506e-13,
  "rows": [
    {
      "name": "narrow",
      "overlap": 0,
      "branch": 0,
      "direction": 0,
      "quad": 0,
      "channels": [
        [
          0.9425587324303215,
          0.05448944714791356,
          0.002951820421769108
        ],
        [
          0.9425587324303215,
          0.05448944714791356,
          0.002951820421769108
        ],
        [
          0.9425587324303215,
          0.05448944714791356,
          0.002951820421769108
        ],
        [
          0.9425587324303215,
          0.05448944714791356,
          0.002951820421769108
        ]
      ]
    },
    {
      "name": "wide",
      "overlap": 0.14356403116655236,
      "branch": 0.013084136864118301,
      "direction": 0,
      "quad": 0.06463005315725434,
      "channels": [
        [
          0.9378089532441802,
          0.058826206850473475,
          0.003364839905346896
        ],
        [
          0.950893090108299,
          0.04684495307219913,
          0.00226195681950294
        ],
        [
          0.9443510216762424,
          0.05283557996133667,
          0.002813398362424924
        ],
        [
          0.9443510216762424,
          0.05283557996133667,
          0.002813398362424924
        ]
      ]
    },
    {
      "name": "golden",
      "overlap": 0.14728093707758952,
      "branch": 0.0035545677452732734,
      "direction": 0,
      "quad": 0.1350248416708863,
      "channels": [
        [
          0.9882976983633753,
          0.01078722906392427,
          0.0009150725727116874
        ],
        [
          0.9918522661086435,
          0.007568422958652229,
          0.0005793109327104552
        ],
        [
          0.9900749822360155,
          0.009177826011288361,
          0.0007471917527110682
        ],
        [
          0.9900749822360155,
          0.009177826011288361,
          0.0007471917527110682
        ]
      ]
    },
    {
      "name": "detuned",
      "overlap": 0.15617572594270773,
      "branch": 0.0028700760048844722,
      "direction": 1.1102230246251565e-16,
      "quad": 0.14869959303282193,
      "channels": [
        [
          0.9911026162327005,
          0.0072993514295142375,
          0.0015980323377914577
        ],
        [
          0.9939726922375784,
          0.005017867451210627,
          0.001009440311210596
        ],
        [
          0.9925376542351366,
          0.006158609440362413,
          0.0013037363245010287
        ],
        [
          0.9925376542351366,
          0.006158609440362413,
          0.0013037363245010287
        ]
      ]
    },
    {
      "name": "power",
      "overlap": 0.10966178394592024,
      "branch": 0.007590551973828456,
      "direction": 1.1102230246251565e-16,
      "quad": 0.0814027602575248,
      "channels": [
        [
          0.9602757476941184,
          0.038378230536107956,
          0.001346021769755952
        ],
        [
          0.9678662996679562,
          0.03111081029978025,
          0.0010228900322552027
        ],
        [
          0.9640710236810452,
          0.034744520417944624,
          0.0011844559010055786
        ],
        [
          0.9640710236810452,
          0.034744520417944624,
          0.0011844559010055786
        ]
      ]
    },
    {
      "name": "diagonal",
      "overlap": 0.14356403116655236,
      "branch": 0,
      "direction": 0,
      "quad": 0.05778841627542114,
      "channels": [
        [
          0.9999999999999925,
          0,
          0
        ],
        [
          0.9999999999999925,
          0,
          0
        ],
        [
          0.9999999999999925,
          0,
          0
        ],
        [
          0.9999999999999925,
          0,
          0
        ]
      ]
    },
    {
      "name": "degenerate",
      "overlap": 0.14356403116655236,
      "branch": 3.3854811076073084e-34,
      "direction": 0,
      "quad": 0.14051807949028167,
      "channels": [
        [
          0.9999999999999925,
          1.4472213994189448e-33,
          5.797820225007999e-34
        ],
        [
          0.9999999999999925,
          1.2046371078563026e-33,
          4.838182033027115e-34
        ],
        [
          0.9999999999999925,
          1.3259292536376274e-33,
          5.318001129017527e-34
        ],
        [
          0.9999999999999925,
          1.3259292536376274e-33,
          5.318001129017527e-34
        ]
      ]
    },
    {
      "name": "random0",
      "overlap": 0.00362377410891627,
      "branch": 0.0003642004495554227,
      "direction": 0,
      "quad": 0.002973238739404249,
      "channels": [
        [
          0.9570151695099476,
          0.0377379626938666,
          0.005246867796167275
        ],
        [
          0.9573793699595022,
          0.03741686983944087,
          0.005203760201037585
        ],
        [
          0.9571972697347217,
          0.037577416266653604,
          0.0052253139986024235
        ],
        [
          0.9571972697347217,
          0.037577416266653604,
          0.0052253139986024235
        ]
      ]
    },
    {
      "name": "random1",
      "overlap": 0.22027904093926887,
      "branch": 0.0005426293382830146,
      "direction": 1.1102230246251565e-16,
      "quad": 0.2135612264477254,
      "channels": [
        [
          0.9986964021433995,
          0.0005915975669311394,
          0.0007120002896856034
        ],
        [
          0.999239031481674,
          0.0003552804476068609,
          0.0004056880707268673
        ],
        [
          0.998967716812542,
          0.0004734390072690008,
          0.0005588441802062347
        ],
        [
          0.998967716812542,
          0.0004734390072690007,
          0.0005588441802062348
        ]
      ]
    },
    {
      "name": "random2",
      "overlap": 0.149537830033349,
      "branch": 0.060669857468051425,
      "direction": 1.1102230246251565e-16,
      "quad": 0.11368477598181631,
      "channels": [
        [
          0.7761942831614761,
          0.19618783313848123,
          0.027617883700042
        ],
        [
          0.8368641406295143,
          0.1427798521917046,
          0.020356007178767205
        ],
        [
          0.8065292118955002,
          0.1694838426650914,
          0.02398694543940506
        ],
        [
          0.8065292118955002,
          0.1694838426650914,
          0.02398694543940506
        ]
      ]
    },
    {
      "name": "random3",
      "overlap": 0,
      "branch": 0,
      "direction": 0,
      "quad": 0,
      "channels": [
        [
          0.8441436618739525,
          0.06141943960233298,
          0.09443689852370578
        ],
        [
          0.8441436618739525,
          0.06141943960233298,
          0.09443689852370578
        ],
        [
          0.8441436618739525,
          0.06141943960233298,
          0.09443689852370578
        ],
        [
          0.8441436618739525,
          0.06141943960233298,
          0.09443689852370578
        ]
      ]
    }
  ]
}
~~~

Reproduction (Node-compatible):
~~~javascript
function experiment(){
const phi=(1+Math.sqrt(5))/2;
let seed=501204;const rng=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
const assert=(b,m)=>{if(!b)throw Error(m)};
const models=[
["narrow",1,2,1,.25,.5,[.2,.8,2],.3,.4,"cos"],
["wide",1,2,1,.35,1.6,[.2,.8,2],.3,.4,"cos"],
["golden",1,phi,1,.4,1.6,[1/phi,1,phi],.3,.4,"cos"],
["detuned",1,1.2*phi,1,.4,1.6,[.7,1,1.9],.3,.4,"cos"],
["power",1,3,1,.4,1.7,[.4,.4*2**1.4,.4*3**1.4],.3,.4,"power"],
["diagonal",1,2,1,.35,1.6,[.2,.8,2],0,0,"cos"],
["degenerate",1,2,1,.35,1.6,[.8,.8,.8],.3,.4,"cos"]];
for(let i=0;i<4;i++)models.push(["random"+i,1,.6+3*rng(),1,.25+.3*rng(),.4+1.6*rng(),[.1+2*rng(),.1+2*rng(),.1+2*rng()],rng(),rng(),"random"]);
function calc(c,N){
 const [name,m,M,p,w,v,g,theta,psi,kind]=c,a=m/(m+M),b=1-a,mu=m*M/(m+M);
 const C=Math.cos(theta),S=Math.sin(theta),D=Math.cos(psi),F=Math.sin(psi);
 const O=[[C,-S*D,S*F],[S,C*D,-C*F],[0,F,D]];
 const shape=x=>Math.abs(x)>=1?0:kind==="power"?(1-x*x)**2:kind==="random"?Math.cos(Math.PI*x/2)*(1+.22*Math.cos(7*x)):Math.cos(Math.PI*x/2);
 let L=p+w+v,Q=b*(p+w)+a*v,dK=2*L/N,dq=Q/N,wt=dK*dq,nA=0,nB=0,overlap=0,pred=0,local=0,kin=0;
 let rows=Array.from({length:4},()=>({ch:[0,0,0],plus:0,energy:0,momentum:0,probe:0,mirror:0,inE:0,inP:0,inProbe:0,inMirror:0}));
 const phases=[[1,0],[-1,0],[0,1],[0,-1]];
 for(let iq=0;iq<N;iq++){
  const q=(iq+.5)*dq,rr=[0,0,0],ri=[0,0,0];
  for(let j=0;j<3;j++)for(let k=0;k<3;k++){
   let z=O[j][k]*O[0][k],den=q*q+g[k]*g[k];
   rr[j]-=z*g[k]*g[k]/den;ri[j]-=z*q*g[k]/den;
  }
  for(let ik=0;ik<N;ik++){
   const K=-L+(ik+.5)*dK,p1=a*K+q,p2=b*K-q,p3=a*K-q,p4=b*K+q;
   const A=shape((p1-p)/w)*shape(p2/v),B=shape((p3+p)/w)*shape(p4/v);
   if(A===0&&B===0)continue;
   nA+=wt*A*A;nB+=wt*B*B;overlap+=wt*A*B;pred+=wt*4*A*B*(rr[1]**2+ri[1]**2+rr[2]**2+ri[2]**2);
   const E1=p1*p1/(2*m),E2=p2*p2/(2*M),E3=p3*p3/(2*m),E4=p4*p4/(2*M),E=K*K/(2*(m+M))+q*q/(2*mu);
   kin=Math.max(kin,Math.abs(E1+E2-E),Math.abs(E3+E4-E),Math.abs(p1+p2-K),Math.abs(p3+p4-K));
   for(let h=0;h<4;h++){
    let [x,y]=phases[h],row=rows[h],Pp=0,Pm=0;
    for(let j=0;j<3;j++){
     const r=rr[j],s=ri[j],t=r+(j===0?1:0);
     const up=((t*A+(r*x-s*y)*B)**2+(s*A+(r*y+s*x)*B)**2)/2;
     const dn=((r*A+(t*x-s*y)*B)**2+(s*A+(t*y+s*x)*B)**2)/2;
     row.ch[j]+=wt*(up+dn);Pp+=up;Pm+=dn;
    }
    let inP=(A*A+B*B)/2;
    local=Math.max(local,Math.abs(Pp+Pm-inP));
    row.plus+=wt*Pp;row.energy+=wt*(Pp*(E1+E2)+Pm*(E3+E4));row.momentum+=wt*(Pp*(p1+p2)+Pm*(p3+p4));
    row.probe+=wt*(Pp*E1+Pm*E3);row.mirror+=wt*(Pp*E2+Pm*E4);
    row.inE+=wt*inP*E;row.inP+=wt*inP*K;row.inProbe+=wt*(A*A*E1+B*B*E3)/2;row.inMirror+=wt*(A*A*E2+B*B*E4)/2;
   }
  }
 }
 let norm=(nA+nB)/2;
 for(let row of rows)for(let k in row)row[k]=Array.isArray(row[k])?row[k].map(z=>z/norm):row[k]/norm;
 overlap/=norm;pred/=norm;
 let err=Math.max(...rows.map(r=>Math.max(Math.abs(r.ch.reduce((x,y)=>x+y,0)-1),Math.abs(r.energy-r.inE),Math.abs(r.momentum-r.inP),Math.abs(r.probe+r.mirror-r.inProbe-r.inMirror))));
 let branch=(rows[0].ch[1]+rows[0].ch[2])-(rows[1].ch[1]+rows[1].ch[2]),direction=rows[0].plus-rows[1].plus,quad=rows[2].plus-rows[3].plus;
 assert(Math.abs(nA-nB)<1e-10&&err<1e-10&&local<1e-12&&kin<1e-12,"ledger "+name);
 assert(Math.abs(branch-pred)<1e-10&&Math.abs(direction)<1e-10,"phase "+name);
 if(v<=p-w)assert(overlap===0,"support "+name);
 if(name==="diagonal"||name==="degenerate")assert(Math.abs(branch)<1e-12,"no mixing "+name);
 return {name,N,overlap,branch,pred,direction,quad,rows,err,local,kin};
}
let results=[];
for(const c of models){let a=calc(c,180),b=calc(c,360);assert(Math.abs(a.branch-b.branch)<.0002&&Math.abs(a.quad-b.quad)<.0002,"refinement "+c[0]);results.push({a,b});}
assert(results[1].b.branch>.001&&results[0].b.overlap===0,"discriminator");
let fourier=[];
for(const c of models.slice(0,5)){
 let g=c[6];for(let w of [0,.5,1,2,4]){
  let R=0,I=0,T=32,N=16000;
  for(let i=0;i<N;i++){let x=-T+(i+.5)*2*T/N,flow=g.reduce((s,k)=>s+1/Math.cosh(x-Math.log(k)),0);R+=2*T/N*flow*Math.cos(w*x);I-=2*T/N*flow*Math.sin(w*x);}
  let re=Math.PI/Math.cosh(Math.PI*w/2)*g.reduce((s,k)=>s+Math.cos(w*Math.log(k)),0);
  let im=-Math.PI/Math.cosh(Math.PI*w/2)*g.reduce((s,k)=>s+Math.sin(w*Math.log(k)),0);
  let error=Math.hypot(R-re,I-im);assert(error<1e-10,"log phase");fourier.push({name:c[0],w,R,I,error});
 }
}
return {models,results,fourier,maxLedger:Math.max(...results.flatMap(r=>[r.a.err,r.b.err])),maxLocal:Math.max(...results.flatMap(r=>[r.a.local,r.b.local])),maxKinematic:Math.max(...results.flatMap(r=>[r.a.kin,r.b.kin])),maxRefine:Math.max(...results.map(r=>Math.max(Math.abs(r.a.branch-r.b.branch),Math.abs(r.a.quad-r.b.quad)))),maxFourier:Math.max(...fourier.map(x=>x.error))};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Laboratory and remaining obstruction

Use two distinguishable ultracold massive particles with independently measured near-degenerate internal channels and tunable short-range real symmetric interaction; prepare relative-direction coherent incident packets and mirror momentum support. Resolve internal populations separately from relative direction, and compare phases 0/pi and +/-pi/2, narrow/overlap, diagonal coupling and incoherent mixture. Calibrate scattering eigenphases independently by an interferometric sweep over relative momentum; log-transform their derivative only after measurement. Contact limit requires interaction range much smaller than all relevant wavelengths, no inelastic loss or appreciable internal splitting; exact compact momentum packets have spatial tails. Physical feasibility and local interaction realization require experimental review. No photons, no claims of relativistic equivalence, no universal half exponent or prime spectrum. No independent audit or literature novelty claim. This does not decide RH as physics.

RESUME HERE: move from isolated collision to a genuinely reciprocal many-channel return/escape model with finite-duration geometry and calibrated interaction; test whether a joint return-time/channel distribution contains a logarithmic ladder not already imposed by interaction eigenvalues, avoiding duplicate arithmetic-spectrum lane. Preserve previous work; no schedule or board edits.
