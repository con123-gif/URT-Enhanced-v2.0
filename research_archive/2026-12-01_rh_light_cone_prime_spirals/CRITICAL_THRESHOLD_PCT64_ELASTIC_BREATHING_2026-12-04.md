# PCT64 — elastic breathing opens a third-harmonic radiation channel at a simple dark root
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (restricted perturbative obstruction and exact outgoing-field observable); P1/G1 OPEN. Independent audit outstanding. No notification.

Preflight: root AGENTS a45bff80, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd reviewed relevant sections; unrelated root CI PASS 4f900b3 run 47313065328. BOARD 808150cf M64 retains continuum dissipation lane. Main CRITICAL_THRESHOLD 64f1e0be reviewed headings and PCT49 tail; no heading directly duplicates current calculation. PCT62 and PCT63 prior reports and PCT63 exact source (72493527, commit 40fd78709c23692e2bc2a4d565b2dbc65647efee) retrieved; PCT63 exact virial says average outward dilation force times width equals trapped energy. Earlier records not exhaustively retrieved. User physics-first directive takes precedence; no modifications to older results, workflows or schedules. Related prior literature on waveguide interference and modulation: https://doi.org/10.1103/PhysRevResearch.2.043014 and https://arxiv.org/abs/2606.17685 (search excerpts only, no claim of novelty).

Hypothesis: an elastic support can balance the outward average force found in PCT63; does autonomous small breathing preserve the dark oscillation, or leak through a new harmonic? Use the same reciprocal action, in units with wave speed 1, as PCT63:
Lagrangian = (qdot²-Omega² q²)/2 + M Ldot²/2 - V(L) + integral (u_t²-u_x²)/2 dx + g q integral f_L u_t dx,
f_L(x)=f_1(x/L)/L even, real, compact, normalized. Its total energy is exactly conserved, with positive quadratic mechanical/field energy and elastic potential. No momentum conservation claim because contact center and elastic anchor are fixed. Choose a uniform box with F(k,L)=sinc(k L/2) and a prepared localized state q=A cos(omega t), omega L0=2pi n, Omega²=omega²-g²/L0>0. Its instantaneous dilation force from PCT63 is g² q²/L0²=F0(1+cos 2omega t), F0=g² A²/(2L0²). Introduce M large, nu>0 fixed independent of oscillator frequency, elastic V'=M nu²(L-L0)+F0 (the static bias is a chosen preparation, not self-selection). epsilon=1/M. Assume a smooth single-period dark branch continuing the fixed-width state, with q=q0+O(epsilon), L=L0+epsilon ell(t)+O(epsilon²), fundamental frequency omega+O(epsilon), and no incoming waves. Leading width equation in physical time is ell''+nu² ell=F0 cos(2omega t). Assume nu/omega is not an integer (no periodic homogeneous solution; exclude resonance); then ell=F0 cos(2omega t)/(nu²-4omega²). A nonzero homogeneous width oscillation at an incommensurate nu would violate this single-period branch premise; not ruled out dynamically here.

For the wave equation u_tt-u_xx=-g partial_t[q f_L], any periodic source generates an outgoing plane wave at harmonic m>0. Define complex phasor H_m=(2/T) integral_0^T q(t) F(m omega,L(t)) exp(i m omega t) dt (use actual branch frequency in this expression). The source is even in x, so both outgoing amplitudes equal in magnitude. Helmholtz Green's function has magnitude 1/(2m omega), hence displacement amplitude g |H_m|/2, velocity amplitude g m omega |H_m|/2; total time-averaged energy flux into both ends P_m=g²(m omega)² |H_m|²/4. This is exact for prescribed periodic q,L and no incoming fields, with no appeal to dissipation phenomenology. It is also necessary for zero radiation of any true autonomous periodic solution. Dimensionless units use the independent length/time and energy scales of PCT63; physical power is energy scale divided by time scale. This is not a zeta spectrum.

At m=3, F(3omega,L0)=0, partial_L F=(-1)^(3n)/L0. All O(epsilon) oscillator corrections, including q's third harmonic, multiply F=0; a first-order constant shift in frequency or mean width multiplies q0 and cannot contribute at harmonic 3. Width breathing alone generates H_3=epsilon A (-1)^(3n) F0/[2 L0(nu²-4omega²)] + O(epsilon²). Thus P_3=epsilon² g²(3omega)² A² F0²/[16 L0²(nu²-4omega²)²]+O(epsilon³)>0 for sufficiently small positive epsilon. A regular single-period, no-incoming dark branch of the specified uniform box is impossible under these assumptions; the positive radiation contradicts periodic finite conserved total energy. No claim about nonregular branches, other symmetries, multi-frequency states, finite bath, long-time leakage or nonlinear support dynamics. This is a perturbative obstruction, not an existence or stability theorem for a radiating branch.

Physical counter-control: for a triangular coupling footprint (convolution of two equal boxes), F=sinc²(kL/4), roots at omega L0=4pi n are double; the leading-order third-harmonic obstruction vanishes. For prescribed q=A cos and L=L0(1+d cos2omega t), H3 magnitude ~ A d²/4 (because F''=2/L0² and cos theta cos²(2theta) has cos3theta coefficient 1/4), versus A |d|/2 for the uniform box. Thus P3 scales d^4 versus d². This is a forced-source diagnostic only for triangle, not proof of self-consistent dark state or its second-order power. Generic parabolic power profile and a seeded random positive box mixture at the flat geometry have nonzero fundamental flux even without breathing; they are untuned controls. Fixed geometry, zero coupling, and arbitrary small third harmonic corrections to q are further controls. Prime/composite n equally follow the same formula; no arithmetic selector. Independent measurable prediction: impose a calibrated small 2omega breathing amplitude and measure third harmonic outgoing power and relative exponent, keeping baseline footprint and oscillator frequency calibrated separately. In the elastic model, measure M, nu, A and g independently; changing nu changes the leakage coefficient. The calculation does not establish that the full autonomous system realizes the assumed periodic motion or its radiation time scale.

Numerics: executed 131 outgoing spectral quadratures in V8 JS (not autonomous dynamical integrations), two sample resolutions for final d, and all assertions passed. Max relative refinement 7.882415962319536e-11; maximum small-amplitude coefficient relative error 0.0016175326631793219. Results include positive/negative elastic response for nu below/above 2omega, generic power and random controls, and q3 counterterms. Note nu/(2omega)=.4,.8,1.3 are noninteger nu/omega ratios .8,1.6,2.6. No independent PDE, laboratory, CI or audit verification. Prepared tuned geometry, stiffness, static bias and initial q are investigator choices. Real elastic continuum and nonlinear material feedback are omitted. No fundamental discovery or broad RH falsification.

Reproduction, exact executed JS:
~~~javascript
function experiment(){
 const pi=Math.PI, A=.7, g=2, L0=1, ds=[.008,.004,.002,.001,.0005], N=4096;
 const sinc=x=>Math.abs(x)<1e-7?1-x*x/6:Math.sin(x)/x;
 let seed=641204;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const mix=Array.from({length:5},()=>({a:.1+.85*rand(),w:.1+rand()})),sw=mix.reduce((s,x)=>s+x.w,0);
 const profiles={flat:x=>sinc(x),triangle:x=>sinc(x/2)**2,parabolic:x=>Math.abs(x)<1e-4?1-x*x/10:3*(Math.sin(x)-x*Math.cos(x))/x**3,random:x=>mix.reduce((s,z)=>s+z.w*sinc(z.a*x),0)/sw};
 function run(shape,n,d,N,q3=0,q3s=0,gain=g){const omega=(shape==="triangle"?4:2)*pi*n/L0, F=profiles[shape], H=[], P=[];for(const m of [1,3,5]){let re=0,im=0;for(let j=0;j<N;j++){let t=2*pi*j/N,L=L0*(1+d*Math.cos(2*t)),q=A*(Math.cos(t)+q3*d*Math.cos(3*t)+q3s*d*Math.sin(3*t)),v=q*F(m*omega*L/2);re+=v*Math.cos(m*t);im+=v*Math.sin(m*t)}let h=2*Math.hypot(re,im)/N;H.push(h);P.push(gain*gain*(m*omega)**2*h*h/4)}return {shape,n,d,N,q3,q3s,gain,omega,H,P}}
 let rows=[], maxRef=0,maxCoeff=0, slopes=[];
 for(const shape of Object.keys(profiles))for(const n of [1,2,3,4]){for(const d of [0,...ds])rows.push(run(shape,n,d,N));let a=rows.filter(r=>r.shape===shape&&r.n===n),p=a.at(-1),p2=a.at(-2),fine=run(shape,n,p.d,2*N);rows.push(fine);maxRef=Math.max(maxRef,...p.P.map((v,i)=>Math.abs(v-fine.P[i])/Math.max(v,fine.P[i],1e-12)));
 if(shape==="flat"||shape==="triangle"){let ord=shape==="flat"?1:2, pred=A*(shape==="flat"?p.d/2:p.d*p.d/4),e=Math.abs(p.H[1]/pred-1),s=Math.log(p2.P[1]/p.P[1])/Math.log(2);maxCoeff=Math.max(maxCoeff,e);slopes.push({shape,n,powerSlope:s,coefficientError:e,baseP1:a[0].P[0],P3:p.P[1]});if(e>.01||Math.abs(s-2*ord)>.03||a[0].P[0]>1e-23)throw Error("scaling");}else if(a[0].P[0]<1e-6)throw Error("generic profile inadvertently dark");}
 let correction=[];for(const n of [1,2,4])for(const q of [[-3,0],[2,0],[1,4]]){let r=run("flat",n,.0005,N,...q);let error=Math.abs(r.H[1]/(A*r.d/2)-1);correction.push({n,q,error});if(error>.01)throw Error("counterterm");rows.push(r)}
 let nullrow=run("flat",1,.008,N,0,0,0);rows.push(nullrow);if(nullrow.P.some(v=>v!==0)||maxRef>.001)throw Error("control/refinement");
 const forced=[];for(const n of [1,2,4]){let w=2*pi*n/L0;for(const ratio of [.4,.8,1.3]){let nu=ratio*2*w,M=50,F0=g*g*A*A/(2*L0*L0),d=F0/(M*(nu*nu-4*w*w)*L0),r=run("flat",n,d,N);let pred=g*g*(3*w)**2*A*A*d*d/16,err=Math.abs(r.P[1]/pred-1);if(err>.002)throw Error("forced coefficient");forced.push({n,ratio,M,d,P3:r.P[1],pred,err});rows.push(r)}}
 return {rows,mix,maxRef,maxCoeff,slopes,correction,forced,count:rows.length}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Executed receipt:
~~~json
{
  "rows": [
    {
      "shape": "flat",
      "n": 1,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        2.7287202827635557e-17,
        1.0956338379866766e-32,
        8.603495689127384e-33
      ],
      "P": [
        2.9395291740172257e-32,
        4.265138315244997e-62,
        7.305494804928792e-62
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.002777514015480604,
        0.0027869549528366905,
        0.000012967111928198157
      ],
      "P": [
        0.00030455957298815425,
        0.002759701719594153,
        1.6595344202844262e-7
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.0013943892084844398,
        0.0013969687160073911,
        0.00000302284123372609
      ],
      "P": [
        0.00007675872684635373,
        0.000693386859890213,
        9.018419244459429e-9
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.0006985986483483203,
        0.0006992710497615527,
        7.279723704742171e-7
      ],
      "P": [
        0.000019267049749314972,
        0.00017373741012921613,
        5.230335386176934e-10
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.00034964983087411186,
        0.0003498213787703961,
        1.7850372065928916e-7
      ],
      "P": [
        0.000004826434111226072,
        0.000043480541139007035,
        3.1448091251763776e-11
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.00017491247884865953,
        0.00017495579719424792,
        4.4188408711812154e-8
      ],
      "P": [
        0.000001207817522739586,
        0.000010875742617430679,
        1.927154218188823e-12
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.0001749124788486591,
        0.00017495579719424843,
        4.418840871305193e-8
      ],
      "P": [
        0.00000120781752273958,
        0.000010875742617430743,
        1.927154218296962e-12
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        2.7287202827635557e-17,
        1.0956338379866766e-32,
        8.603495689127384e-33
      ],
      "P": [
        1.1758116696068903e-31,
        1.7060553260979986e-61,
        2.922197921971517e-61
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.002776856135452902,
        0.0027810243590742365,
        0.00001837919125929094
      ],
      "P": [
        0.0012176612581585133,
        0.01099187607086622,
        0.0000013335599099908132
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.0013943066370417357,
        0.0013962247739448081,
        0.0000037073534196511472
      ],
      "P": [
        0.00030699854513523974,
        0.002770594174869276,
        5.4260990186284524e-8
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.0006985883060404545,
        0.0006991779129398757,
        8.139598505796789e-7
      ],
      "P": [
        0.00007706591712298894,
        0.0006947645303501123,
        2.6155661216687566e-9
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.0003496485367855019,
        0.0003498097282783833,
        1.89276193102987e-7
      ],
      "P": [
        0.000019305593540288284,
        0.00017391058010081606,
        1.4143331527599445e-10
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.0001749123170064727,
        0.0001749543403776782,
        4.553639375865595e-8
      ],
      "P": [
        0.0000048312611504532386,
        0.000043502245994336695,
        8.186099222302838e-12
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.00017491231700647337,
        0.00017495434037767972,
        4.553639375960668e-8
      ],
      "P": [
        0.000004831261150453277,
        0.00004350224599433745,
        8.186099222644664e-12
      ]
    },
    {
      "shape": "flat",
      "n": 3,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        2.7287202827635557e-17,
        1.0956338379866766e-32,
        9.907679950444823e-33
      ],
      "P": [
        2.645576256615503e-31,
        3.838624483720497e-61,
        8.719391801842879e-61
      ]
    },
    {
      "shape": "flat",
      "n": 3,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.002775759899591317,
        0.002771158745201432,
        0.00002732785611730975
      ],
      "P": [
        0.002737575092939876,
        0.02455656208183888,
        0.000006633662614366565
      ]
    },
    {
      "shape": "flat",
      "n": 3,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.0013941690252144375,
        0.0013949854576348008,
        0.000004845950905400405
      ],
      "P": [
        0.000690610386059353,
        0.006222775254755469,
        2.085932615473762e-7
      ]
    },
    {
      "shape": "flat",
      "n": 3,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.0006985710690875114,
        0.000699022703284608,
        9.572015272135057e-7
      ],
      "P": [
        0.00017338975677972174,
        0.0015625262356194793,
        8.138587190618953e-9
      ]
    },
    {
      "shape": "flat",
      "n": 3,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.00034964637997824836,
        0.00034979031136657336,
        2.0722809775092125e-7
      ],
      "P": [
        0.00004343704957774638,
        0.0003912553667349244,
        3.8145168323486706e-10
      ]
    },
    {
      "shape": "flat",
      "n": 3,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.00017491204726971418,
        0.00017495191236803639,
        4.778296619620489e-8
      ],
      "P": [
        0.0000108703040616943,
        0.00009787733675483445,
        2.0280958026611942e-11
      ]
    },
    {
      "shape": "flat",
      "n": 3,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.0001749120472697165,
        0.00017495191236803796,
        4.7782966196317244e-8
      ],
      "P": [
        0.000010870304061694587,
        0.00009787733675483621,
        2.0280958026707313e-11
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        2.7287202827635557e-17,
        1.0956338379866766e-32,
        8.603495689127384e-33
      ],
      "P": [
        4.703246678427561e-31,
        6.824221304391995e-61,
        1.1688791687886068e-60
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.002774225654077042,
        0.0027573861050781967,
        0.0000397067944713526
      ],
      "P": [
        0.00486142160006791,
        0.04322324756653879,
        0.00002489713555271072
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.001393976383867646,
        0.0013932516472213775,
        0.0000064352564718655146
      ],
      "P": [
        0.001227412528074732,
        0.011035229234769817,
        6.539603959601984e-7
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.0006985469378297343,
        0.000698805448362756,
        0.0000011575912700901066
      ],
      "P": [
        0.00030822716075568486,
        0.0027760980021504047,
        2.11607089521428e-8
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.0003496433604629936,
        0.0003497631288972529,
        2.3235611090436026e-7
      ],
      "P": [
        0.00007722008772255781,
        0.0006954569948400187,
        8.525658360278299e-10
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.00017491166963872645,
        0.00017494851319227561,
        5.092802205720375e-8
      ],
      "P": [
        0.000019324901554283393,
        0.00017399739277334627,
        4.095749121628305e-11
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.00017491166963872688,
        0.00017494851319227523,
        5.0928022058359066e-8
      ],
      "P": [
        0.00001932490155428349,
        0.0001739973927733455,
        4.095749121814131e-11
      ]
    },
    {
      "shape": "triangle",
      "n": 1,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        1.0637020545093227e-33,
        5.562761203592825e-49,
        9.225729085465277e-50
      ],
      "P": [
        1.786733269538418e-64,
        4.3978769274054126e-94,
        3.360169082068814e-95
      ]
    },
    {
      "shape": "triangle",
      "n": 1,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.000022130906793748197,
        0.00001091253383947305,
        0.00001105427581915412
      ],
      "P": [
        7.734248936411569e-8,
        1.69244063624375e-7,
        4.824144744194425e-7
      ]
    },
    {
      "shape": "triangle",
      "n": 1,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.000005566381098233415,
        0.0000027652204713775468,
        0.0000027852693688321786
      ],
      "P": [
        4.8928916804044285e-9,
        1.0867302702006424e-8,
        3.062627252496163e-8
      ]
    },
    {
      "shape": "triangle",
      "n": 1,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.000001395798800604332,
        6.957258846337612e-7,
        6.9837869675391e-7
      ],
      "P": [
        3.0765598611967266e-10,
        6.879209898411888e-10,
        1.925491931880224e-9
      ]
    },
    {
      "shape": "triangle",
      "n": 1,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        3.494749244737884e-7,
        1.744703555801854e-7,
        1.7481114978455315e-7
      ],
      "P": [
        1.9286426541101096e-11,
        4.326189409765422e-11,
        1.206418519423147e-10
      ]
    },
    {
      "shape": "triangle",
      "n": 1,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        8.743437026197388e-8,
        4.3684084344237806e-8,
        4.3727258794056616e-8
      ],
      "P": [
        1.2072135485655374e-12,
        2.712118813862538e-12,
        7.548562276540275e-12
      ]
    },
    {
      "shape": "triangle",
      "n": 1,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        8.743437026197406e-8,
        4.3684084344238785e-8,
        4.3727258794056894e-8
      ],
      "P": [
        1.2072135485655425e-12,
        2.7121188138626594e-12,
        7.548562276540372e-12
      ]
    },
    {
      "shape": "triangle",
      "n": 2,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        1.0637020545093227e-33,
        5.562761203592825e-49,
        9.225729085465277e-50
      ],
      "P": [
        7.146933078153672e-64,
        1.759150770962165e-93,
        1.3440676328275257e-94
      ]
    },
    {
      "shape": "triangle",
      "n": 2,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.000022120438475308198,
        0.000010850346833969544,
        0.000010880868264726851
      ],
      "P": [
        3.090773515269876e-7,
        6.692825012370406e-7,
        0.000001869591963903879
      ]
    },
    {
      "shape": "triangle",
      "n": 2,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.000005565722313772571,
        0.0000027612841637171624,
        0.0000027742972791796568
      ],
      "P": [
        1.9566934383001397e-8,
        4.334554153643814e-8,
        1.2154181570452977e-7
      ]
    },
    {
      "shape": "triangle",
      "n": 2,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.0000013957574869327251,
        6.954784663520175e-7,
        6.976899687276306e-7
      ],
      "P": [
        1.2305510960981473e-9,
        2.7497271661103136e-9,
        7.686784144669408e-9
      ]
    },
    {
      "shape": "triangle",
      "n": 2,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        3.494723380282952e-7,
        1.7445485063212176e-7,
        1.7476803076742863e-7
      ],
      "P": [
        7.714456426602091e-11,
        1.7301682074213925e-10,
        4.823293764296201e-10
      ]
    },
    {
      "shape": "triangle",
      "n": 2,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        8.743420847383375e-8,
        4.368311403226429e-8,
        4.3724561862876135e-8
      ],
      "P": [
        4.82883632370132e-12,
        1.0847993327595356e-11,
        3.0190524687895295e-11
      ]
    },
    {
      "shape": "triangle",
      "n": 2,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        8.74342084738328e-8,
        4.3683114032265435e-8,
        4.372456186287651e-8
      ],
      "P": [
        4.828836323701214e-12,
        1.0847993327595925e-11,
        3.019052468789581e-11
      ]
    },
    {
      "shape": "triangle",
      "n": 3,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 37.69911184307752,
      "H": [
        1.0637020545093227e-33,
        5.562761203592825e-49,
        8.745964480736012e-49
      ],
      "P": [
        1.6080599425845765e-63,
        3.9580892346648706e-93,
        2.7178010660230742e-92
      ]
    },
    {
      "shape": "triangle",
      "n": 3,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 37.69911184307752,
      "H": [
        0.000022103001065485606,
        0.000010747290803866617,
        0.000010596391893970825
      ],
      "P": [
        6.943280758232991e-7,
        0.0000014774158284575817,
        0.000003989498164974966
      ]
    },
    {
      "shape": "triangle",
      "n": 3,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 37.69911184307752,
      "H": [
        0.0000055646244937320625,
        0.0000027547329770920316,
        0.0000027560825252218665
      ],
      "P": [
        4.400823627010763e-8,
        9.706524676239554e-8,
        2.6988993027883933e-7
      ]
    },
    {
      "shape": "triangle",
      "n": 3,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 37.69911184307752,
      "H": [
        0.0000013956886332292298,
        6.950662490973752e-7,
        6.965432209106228e-7
      ],
      "P": [
        2.7684668051590836e-9,
        6.179554234899572e-9,
        1.723845683754648e-8
      ]
    },
    {
      "shape": "triangle",
      "n": 3,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 37.69911184307752,
      "H": [
        3.4946802732362377e-7,
        1.7442901134774768e-7,
        1.7469618346686555e-7
      ],
      "P": [
        1.7357098755943035e-10,
        3.891725368988167e-10,
        1.0843489931210254e-9
      ]
    },
    {
      "shape": "triangle",
      "n": 3,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 37.69911184307752,
      "H": [
        8.743393882751932e-8,
        4.368149688155897e-8,
        4.3720067254815623e-8
      ],
      "P": [
        1.0864814714035774e-11,
        2.4406177851293693e-11,
        6.791471598917253e-11
      ]
    },
    {
      "shape": "triangle",
      "n": 3,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 37.69911184307752,
      "H": [
        8.74339388275202e-8,
        4.368149688155949e-8,
        4.372006725481654e-8
      ],
      "P": [
        1.086481471403599e-11,
        2.4406177851294278e-11,
        6.791471598917538e-11
      ]
    },
    {
      "shape": "triangle",
      "n": 4,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 50.26548245743669,
      "H": [
        1.0637020545093227e-33,
        5.562761203592825e-49,
        9.225729085465277e-50
      ],
      "P": [
        2.8587732312614687e-63,
        7.03660308384866e-93,
        5.376270531310103e-94
      ]
    },
    {
      "shape": "triangle",
      "n": 4,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 50.26548245743669,
      "H": [
        0.00002207860923348235,
        0.000010604242194245735,
        0.000010207501478968606
      ],
      "P": [
        0.0000012316381614314962,
        0.0000025570634025292436,
        0.000006581405084943107
      ]
    },
    {
      "shape": "triangle",
      "n": 4,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 50.26548245743669,
      "H": [
        0.000005563087869155443,
        0.0000027455808728839383,
        0.0000027307326037110407
      ],
      "P": [
        7.819366153274224e-8,
        1.7141574141675264e-7,
        4.710186145029319e-7
      ]
    },
    {
      "shape": "triangle",
      "n": 4,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 50.26548245743669,
      "H": [
        0.0000013955922431174589,
        6.944894525828586e-7,
        6.949401492976323e-7
      ],
      "P": [
        4.921038973219781e-9,
        1.0967648638452918e-8,
        3.050524559590414e-8
      ]
    },
    {
      "shape": "triangle",
      "n": 4,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 50.26548245743669,
      "H": [
        3.4946199241649286e-7,
        1.7439284117024793e-7,
        1.7459563446562963e-7
      ],
      "P": [
        3.085599873285009e-10,
        6.915753838589978e-10,
        1.925513112491857e-9
      ]
    },
    {
      "shape": "triangle",
      "n": 4,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 50.26548245743669,
      "H": [
        8.743356132393221e-8,
        4.36792329459859e-8,
        4.371377538570289e-8
      ],
      "P": [
        1.9315059368329486e-11,
        4.338426321394173e-11,
        1.207025241373957e-10
      ]
    },
    {
      "shape": "triangle",
      "n": 4,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 50.26548245743669,
      "H": [
        8.743356132393247e-8,
        4.367923294598699e-8,
        4.371377538570306e-8
      ],
      "P": [
        1.9315059368329602e-11,
        4.338426321394388e-11,
        1.2070252413739663e-10
      ]
    },
    {
      "shape": "parabolic",
      "n": 1,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.21277448564890986,
        5.700698935039014e-18,
        1.6918569957823375e-18
      ],
      "P": [
        1.787305679450847,
        1.1546715291603797e-32,
        2.825055917508617e-33
      ]
    },
    {
      "shape": "parabolic",
      "n": 1,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.2102285061722583,
        0.0002978008062381665,
        0.000015813873565779998
      ],
      "P": [
        1.7447891237998376,
        0.000031510404954700816,
        2.468176823094063e-7
      ]
    },
    {
      "shape": "parabolic",
      "n": 1,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.2114996596305285,
        0.00014542888475062218,
        0.000003975702980434261
      ],
      "P": [
        1.76595276193113,
        0.00000751456064114712,
        1.5600108112070187e-8
      ]
    },
    {
      "shape": "parabolic",
      "n": 1,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.21213661645168685,
        0.0000718263225460937,
        9.9649937204424e-7
      ],
      "P": [
        1.7766055398020721,
        0.0000018330297308156514,
        9.8006257209734e-10
      ]
    },
    {
      "shape": "parabolic",
      "n": 1,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.21245543736468375,
        0.00003568862078837542,
        2.494335467199111e-7
      ],
      "P": [
        1.7819496868553406,
        4.5254500478212814e-7,
        6.140581070282348e-11
      ]
    },
    {
      "shape": "parabolic",
      "n": 1,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.21261493313063948,
        0.00001778786271085799,
        6.239615780085182e-8
      ],
      "P": [
        1.784626202146222,
        1.1242160567074422e-7,
        3.842513843947997e-12
      ]
    },
    {
      "shape": "parabolic",
      "n": 1,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.21261493313063926,
        0.000017787862710852593,
        6.239615780067225e-8
      ],
      "P": [
        1.7846262021462183,
        1.12421605670676e-7,
        3.842513843925879e-12
      ]
    },
    {
      "shape": "parabolic",
      "n": 2,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.053193621412227464,
        1.4251747337597534e-18,
        4.2296424894558437e-19
      ],
      "P": [
        0.44682641986271177,
        2.8866788229009493e-33,
        7.062639793771543e-34
      ]
    },
    {
      "shape": "parabolic",
      "n": 2,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.052532279454424846,
        0.00008667140555452044,
        0.00001635722933148947
      ],
      "P": [
        0.43578494217663705,
        0.000010676131555007248,
        0.000001056280401726922
      ]
    },
    {
      "shape": "parabolic",
      "n": 2,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.052868659015357616,
        0.000039461476690006296,
        0.000004124275941033631
      ],
      "P": [
        0.4413837273672281,
        0.0000022131400805542075,
        6.715141464526373e-8
      ]
    },
    {
      "shape": "parabolic",
      "n": 2,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.053032584625928456,
        0.000018738464749725,
        0.0000010344770011257832
      ],
      "P": [
        0.4441250970038702,
        4.990341307887649e-7,
        4.224753905899011e-9
      ]
    },
    {
      "shape": "parabolic",
      "n": 2,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.05311346628026605,
        0.000009118334654170239,
        2.5898427396088116e-7
      ],
      "P": [
        0.44548082821664425,
        1.1816620610046582e-7,
        2.6479301464069307e-10
      ]
    },
    {
      "shape": "parabolic",
      "n": 2,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.053153634931294616,
        0.000004496097889289145,
        6.478786356161854e-8
      ],
      "P": [
        0.4461548994741538,
        2.8729876147180786e-8,
        1.6570936556350918e-11
      ]
    },
    {
      "shape": "parabolic",
      "n": 2,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.05315363493129462,
        0.000004496097889288352,
        6.478786356240162e-8
      ],
      "P": [
        0.446154899474154,
        2.8729876147170654e-8,
        1.65709365567515e-11
      ]
    },
    {
      "shape": "parabolic",
      "n": 3,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.02364160951654546,
        6.229930855431882e-19,
        2.175283238781814e-19
      ],
      "P": [
        0.19858951993898172,
        1.241112668654925e-33,
        4.203140250577443e-34
      ]
    },
    {
      "shape": "parabolic",
      "n": 3,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.02332928031534903,
        0.00004753885253810125,
        0.000016361322126982103
      ],
      "P": [
        0.19337704926859528,
        0.000007226735257968116,
        0.0000023778203817579078
      ]
    },
    {
      "shape": "parabolic",
      "n": 3,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.023492548156084148,
        0.000019835697374060465,
        0.000004145692347153725
      ],
      "P": [
        0.19609318372462664,
        0.0000012581710939358987,
        1.526639146669089e-7
      ]
    },
    {
      "shape": "parabolic",
      "n": 3,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.023568875051510344,
        0.000008907242577627774,
        0.0000010411272929875997
      ],
      "P": [
        0.19736946060129976,
        2.537063372634257e-7,
        9.628306748043923e-9
      ]
    },
    {
      "shape": "parabolic",
      "n": 3,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.0236056938586623,
        0.000004197902684135928,
        2.6072897402024114e-7
      ],
      "P": [
        0.19798659520769382,
        5.635202003254415e-8,
        6.03838564699886e-10
      ]
    },
    {
      "shape": "parabolic",
      "n": 3,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.023623764894468924,
        0.000002034659420373113,
        6.522927381777936e-8
      ],
      "P": [
        0.19828984342829936,
        1.3238177583619875e-8,
        3.7794390164577794e-11
      ]
    },
    {
      "shape": "parabolic",
      "n": 3,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.02362376489446883,
        0.0000020346594203769533,
        6.522927381742654e-8
      ],
      "P": [
        0.1982898434282978,
        1.323817758366985e-8,
        3.779439016416894e-11
      ]
    },
    {
      "shape": "parabolic",
      "n": 4,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.013298405353056866,
        3.5629368343993835e-19,
        1.0574106223639609e-19
      ],
      "P": [
        0.11170660496567794,
        7.216697057252373e-34,
        1.7656599484428856e-34
      ]
    },
    {
      "shape": "parabolic",
      "n": 4,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.013108237476360193,
        0.000033801795962315146,
        0.00001624957248320511
      ],
      "P": [
        0.1085346276842223,
        0.000006495338375075209,
        0.000004169688452421152
      ]
    },
    {
      "shape": "parabolic",
      "n": 4,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.013210909787362137,
        0.000012964095031030183,
        0.000004145999201915023
      ],
      "P": [
        0.11024151507800926,
        9.55447086825498e-7,
        2.714426936496598e-7
      ]
    },
    {
      "shape": "parabolic",
      "n": 4,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.013256576727566907,
        0.000005466152546606523,
        0.0000010430031550612897
      ],
      "P": [
        0.11100498922189733,
        1.6985788964437076e-7,
        1.7178726775366833e-8
      ]
    },
    {
      "shape": "parabolic",
      "n": 4,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.01327797351279806,
        0.000002475741322302232,
        2.6131132767531025e-7
      ],
      "P": [
        0.11136361373995428,
        3.484438147857102e-8,
        1.0782915479941247e-9
      ]
    },
    {
      "shape": "parabolic",
      "n": 4,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.013288310381686017,
        0.0000011731553195721511,
        6.538199768698158e-8
      ],
      "P": [
        0.11153707381759533,
        7.824079546982681e-9,
        6.750502460185168e-11
      ]
    },
    {
      "shape": "parabolic",
      "n": 4,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.013288310381685993,
        0.0000011731553195708268,
        6.538199768716473e-8
      ],
      "P": [
        0.11153707381759491,
        7.824079546965017e-9,
        6.750502460222987e-11
      ]
    },
    {
      "shape": "random",
      "n": 1,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.43008532726956256,
        5.356948236799781e-17,
        5.061705302326604e-18
      ],
      "P": [
        7.302456686077413,
        1.0196171833817771e-30,
        2.528677582176941e-32
      ]
    },
    {
      "shape": "random",
      "n": 1,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.4283806628691674,
        0.0005061854819164763,
        0.000022817250128536686
      ],
      "P": [
        7.244684111390356,
        0.00009103777101804616,
        5.138381577400561e-7
      ]
    },
    {
      "shape": "random",
      "n": 1,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.4292330742845826,
        0.00025449424469502647,
        0.000005717356595871624
      ],
      "P": [
        7.273544403514355,
        0.000023012201961780347,
        3.22619271402765e-8
      ]
    },
    {
      "shape": "random",
      "n": 1,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.4296592219632358,
        0.00012758213661626168,
        0.0000014308187468027568
      ],
      "P": [
        7.287994094885949,
        0.000005783383453918524,
        2.0205471477997587e-9
      ]
    },
    {
      "shape": "random",
      "n": 1,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.4298722800858568,
        0.00006387288816684889,
        3.57880150992038e-7
      ],
      "P": [
        7.295223784140534,
        0.0000014495571909063373,
        1.2640811908218325e-10
      ]
    },
    {
      "shape": "random",
      "n": 1,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.4299788050666946,
        0.000031956656497266194,
        8.949137632444306e-8
      ],
      "P": [
        7.2988398342922,
        3.628481515890166e-7,
        7.904276429215137e-12
      ]
    },
    {
      "shape": "random",
      "n": 1,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.42997880506669434,
        0.00003195665649714395,
        8.94913763279701e-8
      ],
      "P": [
        7.298839834292191,
        3.6284815158624057e-7,
        7.904276429838185e-12
      ]
    },
    {
      "shape": "random",
      "n": 2,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.11282063053559946,
        2.892153905844089e-18,
        1.5801885180500701e-18
      ],
      "P": [
        2.010003312931144,
        1.1887897117592893e-32,
        9.85774410765525e-33
      ]
    },
    {
      "shape": "random",
      "n": 2,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.11176218312549632,
        0.000359588841983275,
        0.000027779282573802224
      ],
      "P": [
        1.9724657968575268,
        0.0001837700154183479,
        0.0000030465042455058583
      ]
    },
    {
      "shape": "random",
      "n": 2,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.11228501573067089,
        0.00018335975670837355,
        0.000006770681274034644
      ],
      "P": [
        1.990963674825243,
        0.00004778265591361643,
        1.809774551248252e-7
      ]
    },
    {
      "shape": "random",
      "n": 2,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.11255122265834586,
        0.00009253986962482127,
        0.000001670036480057834
      ],
      "P": [
        2.0004152760955662,
        0.000012170824613131329,
        1.1010616909368784e-8
      ]
    },
    {
      "shape": "random",
      "n": 2,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.11268552614688605,
        0.00004648090871227964,
        4.1462717674471447e-7
      ],
      "P": [
        2.0051921774343864,
        0.000003070516655804014,
        6.786959627402398e-10
      ]
    },
    {
      "shape": "random",
      "n": 2,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.1127529781876791,
        0.00002329268827941608,
        1.0329330303142268e-7
      ],
      "P": [
        2.007593458058091,
        7.710836008825388e-7,
        4.212152313105425e-11
      ]
    },
    {
      "shape": "random",
      "n": 2,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.11275297818767954,
        0.000023292688279449094,
        1.0329330302911791e-7
      ],
      "P": [
        2.007593458058107,
        7.710836008847246e-7,
        4.212152312917454e-11
      ]
    },
    {
      "shape": "random",
      "n": 3,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.10863357600885487,
        7.978696094812261e-18,
        1.191006916866901e-18
      ],
      "P": [
        4.1930534449012775,
        2.0356757455362044e-31,
        1.260000803907767e-32
      ]
    },
    {
      "shape": "random",
      "n": 3,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.10913465064440743,
        0.0006394874026751918,
        0.00004471515092654728
      ],
      "P": [
        4.2318237465477155,
        0.001307701864578692,
        0.00001776035558859754
      ]
    },
    {
      "shape": "random",
      "n": 3,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.10888679229891104,
        0.000306046473041961,
        0.000011206465333492016
      ],
      "P": [
        4.212623579724052,
        0.0002995156457451852,
        0.000001115525645087841
      ]
    },
    {
      "shape": "random",
      "n": 3,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.10876083864161984,
        0.00014958778417088547,
        0.000002802481499809263
      ],
      "P": [
        4.202883399943662,
        0.0000715545102759034,
        6.976342011604995e-8
      ]
    },
    {
      "shape": "random",
      "n": 3,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.10869736902010921,
        0.00007393412567565341,
        7.005638248309323e-7
      ],
      "P": [
        4.197979473370894,
        0.00001747972671366524,
        4.359509921980408e-9
      ]
    },
    {
      "shape": "random",
      "n": 3,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.10866551269606482,
        0.00003675203899725227,
        1.7512352294977573e-7
      ],
      "P": [
        4.195519200432253,
        0.00000431924294896148,
        2.724151304700423e-10
      ]
    },
    {
      "shape": "random",
      "n": 3,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 18.84955592153876,
      "H": [
        0.10866551269606427,
        0.00003675203899725744,
        1.7512352294575169e-7
      ],
      "P": [
        4.195519200432211,
        0.000004319242948962696,
        2.7241513045752295e-10
      ]
    },
    {
      "shape": "random",
      "n": 4,
      "d": 0,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.08646273827693102,
        5.555784887720692e-18,
        9.855239588616477e-19
      ],
      "P": [
        4.722127297199874,
        1.7547411996970766e-31,
        1.533748325592182e-32
      ]
    },
    {
      "shape": "random",
      "n": 4,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.08512108336508592,
        0.000045666149843819935,
        0.00003930455123587816
      ],
      "P": [
        4.57671642452043,
        0.00001185525837694228,
        0.000024395257809968906
      ]
    },
    {
      "shape": "random",
      "n": 4,
      "d": 0.004,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.0857954312525687,
        0.000010794838921879498,
        0.000009765635168468744
      ],
      "P": [
        4.649519168539017,
        6.624522223323513e-7,
        0.0000015059852530784452
      ]
    },
    {
      "shape": "random",
      "n": 4,
      "d": 0.002,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.08612999362750909,
        0.000002379289353900658,
        0.0000024288153948999146
      ],
      "P": [
        4.685851805892207,
        3.21822757356581e-8,
        9.315555164971963e-8
      ]
    },
    {
      "shape": "random",
      "n": 4,
      "d": 0.001,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.08629659675070696,
        4.350733716462289e-7,
        6.053171611319206e-7
      ],
      "P": [
        4.703997228957631,
        1.0760866304628978e-9,
        5.786096883419367e-9
      ]
    },
    {
      "shape": "random",
      "n": 4,
      "d": 0.0005,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.08637972566052758,
        2.89541698769774e-8,
        1.5107401320940665e-7
      ],
      "P": [
        4.713064249404325,
        4.765894946363271e-12,
        3.604120148893969e-10
      ]
    },
    {
      "shape": "random",
      "n": 4,
      "d": 0.0005,
      "N": 8192,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.08637972566052776,
        2.89541698766928e-8,
        1.510740132075131e-7
      ],
      "P": [
        4.713064249404344,
        4.765894946269579e-12,
        3.6041201488036216e-10
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": 0.0005,
      "N": 4096,
      "q3": -3,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.00017465004450539136,
        0.0001749559286703865,
        3.0668643405989384e-7
      ],
      "P": [
        0.0000012041958828040947,
        0.000010875758963287217,
        9.283011257388372e-11
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": 0.0005,
      "N": 4096,
      "q3": 2,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.00017508743507750388,
        0.0001749557095434887,
        1.3081027485368386e-7
      ],
      "P": [
        0.0000012102349704177546,
        0.00001087573172019979,
        1.6888203820929534e-11
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": 0.0005,
      "N": 4096,
      "q3": 1,
      "q3s": 4,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.0001750003071377549,
        0.00017495575336895613,
        3.526669726737729e-7
      ],
      "P": [
        0.000001209030782996563,
        0.00001087573716882547,
        1.2275221147625157e-10
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": 0.0005,
      "N": 4096,
      "q3": -3,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.00017464988290600918,
        0.00017495447258137367,
        3.080283475695983e-7
      ],
      "P": [
        0.000004816774617518305,
        0.00004350231173903148,
        3.7457700155334685e-10
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": 0.0005,
      "N": 4096,
      "q3": 2,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.00017508727307344904,
        0.00017495425224188122,
        1.2945824211549103e-7
      ],
      "P": [
        0.0000048409309232722975,
        0.00004350220216456778,
        6.616360310512616e-11
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": 0.0005,
      "N": 4096,
      "q3": 1,
      "q3s": 4,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.00017500014521430905,
        0.000174954296309867,
        3.524956854273678e-7
      ],
      "P": [
        0.000004836114182500704,
        0.00004350222407949288,
        4.905320043773739e-10
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": 0.0005,
      "N": 4096,
      "q3": -3,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.00017464923650947596,
        0.0001749486483061365,
        3.1339569065587135e-7
      ],
      "P": [
        0.00001926695585145359,
        0.000173997661532059,
        1.5509784689191884e-9
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": 0.0005,
      "N": 4096,
      "q3": 2,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.00017508662505822772,
        0.0001749484231163686,
        1.2405042367528074e-7
      ],
      "P": [
        0.000019363580359261964,
        0.0001739972136009869,
        2.4300557195759337e-10
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": 0.0005,
      "N": 4096,
      "q3": 1,
      "q3s": 4,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.00017499949752152992,
        0.00017494846815440445,
        3.5186153847717294e-7
      ],
      "P": [
        0.000019344313538787303,
        0.00017399730318731885,
        1.9550745509891907e-9
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": 0.008,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 0,
      "omega": 6.283185307179586,
      "H": [
        0.002777514015480604,
        0.0027869549528366905,
        0.000012967111928198157
      ],
      "P": [
        0,
        0,
        0
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": -0.00014776005947840924,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.000051723661833547994,
        0.00005171982990734822,
        3.809451816718478e-9
      ],
      "P": [
        1.0561807895632678e-7,
        9.504218717297176e-7,
        1.432269405293031e-14
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": -0.0003447734721162882,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.00012071231236162229,
        0.00012069136872979762,
        2.0658049667824656e-8
      ],
      "P": [
        5.752582759840986e-7,
        0.0000051755281041966685,
        4.211903184873452e-13
      ]
    },
    {
      "shape": "flat",
      "n": 1,
      "d": 0.00017988181153893304,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 6.283185307179586,
      "H": [
        0.00006294730794024973,
        0.00006295295039302105,
        5.682983850914744e-9
      ],
      "P": [
        1.564278439901259e-7,
        0.0000014081030002405751,
        3.187517584058555e-14
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": -0.00003694001486960231,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.000012929482728199937,
        0.000012929243232837645,
        2.3807766328134524e-10
      ],
      "P": [
        2.6398668883921987e-8,
        2.3757921825717663e-7,
        2.237675152062517e-16
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": -0.00008619336802907205,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.000030170278126045805,
        0.00003016896915053566,
        1.2909646231076313e-9
      ],
      "P": [
        1.4374023665828637e-7,
        0.0000012935498780384757,
        6.579432249818417e-15
      ]
    },
    {
      "shape": "flat",
      "n": 2,
      "d": 0.00004497045288473326,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 12.566370614359172,
      "H": [
        0.00001573895055685711,
        0.00001573930321007096,
        3.5521070638014816e-10
      ],
      "P": [
        3.911751611676727e-8,
        3.5207342191613715e-7,
        4.981175362991351e-16
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": -0.000009235003717400577,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.000003232281145736738,
        0.00000323226617725013,
        1.4879648634468476e-11
      ],
      "P": [
        6.5993016059284666e-9,
        5.939316435766788e-8,
        3.496270936064736e-18
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": -0.000021548342007268014,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.000007542082151936609,
        0.000007542000340960536,
        8.068273363027913e-11
      ],
      "P": [
        3.5930415270224634e-8,
        3.233667220277667e-7,
        1.0279711739702889e-16
      ]
    },
    {
      "shape": "flat",
      "n": 4,
      "d": 0.000011242613221183315,
      "N": 4096,
      "q3": 0,
      "q3s": 0,
      "gain": 2,
      "omega": 25.132741228718345,
      "H": [
        0.000003934870379219718,
        0.000003934892420070054,
        2.220104729109238e-11
      ],
      "P": [
        9.780038863132877e-9,
        8.80213358483471e-8,
        7.78335164438982e-18
      ]
    }
  ],
  "mix": [
    {
      "a": 0.7257992884493433,
      "w": 0.9956046118400991
    },
    {
      "a": 0.5272024467238225,
      "w": 0.8097538206726312
    },
    {
      "a": 0.28225962173892183,
      "w": 0.920626771543175
    },
    {
      "a": 0.11102524475427344,
      "w": 0.6837439810857177
    },
    {
      "a": 0.6832569755031727,
      "w": 0.8856555241160095
    }
  ],
  "maxRef": 7.882415962319536e-11,
  "maxCoeff": 0.0016175326631793219,
  "slopes": [
    {
      "shape": "flat",
      "n": 1,
      "powerSlope": 1.99925598117821,
      "coefficientError": 0.0002525874614404122,
      "baseP1": 2.9395291740172257e-32,
      "P3": 0.000010875742617430679
    },
    {
      "shape": "flat",
      "n": 2,
      "powerSlope": 1.9991839102877882,
      "coefficientError": 0.00026091212755319226,
      "baseP1": 1.1758116696068903e-31,
      "P3": 0.000043502245994336695
    },
    {
      "shape": "flat",
      "n": 3,
      "powerSlope": 1.9990637899148318,
      "coefficientError": 0.0002747864683635415,
      "baseP1": 2.645576256615503e-31,
      "P3": 0.00009787733675483445
    },
    {
      "shape": "flat",
      "n": 4,
      "powerSlope": 1.9988956167258474,
      "coefficientError": 0.00029421032985366136,
      "baseP1": 4.703246678427561e-31,
      "P3": 0.00017399739277334627
    },
    {
      "shape": "triangle",
      "n": 1,
      "powerSlope": 3.9956045436573033,
      "coefficientError": 0.001506643560278631,
      "baseP1": 1.786733269538418e-64,
      "P3": 2.712118813862538e-12
    },
    {
      "shape": "triangle",
      "n": 2,
      "powerSlope": 3.9954122025586405,
      "coefficientError": 0.001528822119673312,
      "baseP1": 7.146933078153672e-64,
      "P3": 1.0847993327595356e-11
    },
    {
      "shape": "triangle",
      "n": 3,
      "powerSlope": 3.995091622177335,
      "coefficientError": 0.0015657855643663732,
      "baseP1": 1.6080599425845765e-63,
      "P3": 2.4406177851293693e-11
    },
    {
      "shape": "triangle",
      "n": 4,
      "powerSlope": 3.994642784685892,
      "coefficientError": 0.0016175326631793219,
      "baseP1": 2.8587732312614687e-63,
      "P3": 4.338426321394173e-11
    }
  ],
  "correction": [
    {
      "n": 1,
      "q": [
        -3,
        0
      ],
      "error": 0.00025183616922008767
    },
    {
      "n": 1,
      "q": [
        2,
        0
      ],
      "error": 0.0002530883229217018
    },
    {
      "n": 1,
      "q": [
        1,
        4
      ],
      "error": 0.0002528378916791807
    },
    {
      "n": 2,
      "q": [
        -3,
        0
      ],
      "error": 0.0002601566778647202
    },
    {
      "n": 2,
      "q": [
        2,
        0
      ],
      "error": 0.0002614157606787293
    },
    {
      "n": 2,
      "q": [
        1,
        4
      ],
      "error": 0.00026116394361708206
    },
    {
      "n": 4,
      "q": [
        -3,
        0
      ],
      "error": 0.0002934382506485367
    },
    {
      "n": 4,
      "q": [
        2,
        0
      ],
      "error": 0.0002947250493222642
    },
    {
      "n": 4,
      "q": [
        1,
        4
      ],
      "error": 0.00029446768911745025
    }
  ],
  "forced": [
    {
      "n": 1,
      "ratio": 0.4,
      "M": 50,
      "d": -0.00014776005947840924,
      "P3": 9.504218717297176e-7,
      "pred": 9.502818825205194e-7,
      "err": 0.00014731335172557536
    },
    {
      "n": 1,
      "ratio": 0.8,
      "M": 50,
      "d": -0.0003447734721162882,
      "P3": 0.0000051755281041966685,
      "pred": 0.000005173756915945049,
      "err": 0.0003423408328599997
    },
    {
      "n": 1,
      "ratio": 1.3,
      "M": 50,
      "d": 0.00017988181153893304,
      "P3": 0.0000014081030002405751,
      "pred": 0.0000014083572701249292,
      "err": 0.00018054359483055116
    },
    {
      "n": 2,
      "ratio": 0.4,
      "M": 50,
      "d": -0.00003694001486960231,
      "P3": 2.3757921825717663e-7,
      "pred": 2.3757047063012985e-7,
      "err": 0.00003682118835546255
    },
    {
      "n": 2,
      "ratio": 0.8,
      "M": 50,
      "d": -0.00008619336802907205,
      "P3": 0.0000012935498780384757,
      "pred": 0.0000012934392289862623,
      "err": 0.00008554638651259161
    },
    {
      "n": 2,
      "ratio": 1.3,
      "M": 50,
      "d": 0.00004497045288473326,
      "P3": 3.5207342191613715e-7,
      "pred": 3.520893175312323e-7,
      "err": 0.0000451465418110919
    },
    {
      "n": 4,
      "ratio": 0.4,
      "M": 50,
      "d": -0.000009235003717400577,
      "P3": 5.939316435766788e-8,
      "pred": 5.939261765753246e-8,
      "err": 0.00000920484997934956
    },
    {
      "n": 4,
      "ratio": 0.8,
      "M": 50,
      "d": -0.000021548342007268014,
      "P3": 3.233667220277667e-7,
      "pred": 3.2335980724656557e-7,
      "err": 0.000021384170345584153
    },
    {
      "n": 4,
      "ratio": 1.3,
      "M": 50,
      "d": 0.000011242613221183315,
      "P3": 8.80213358483471e-8,
      "pred": 8.802232938280808e-8,
      "err": 0.000011287300256124233
    }
  ],
  "count": 131
}
~~~

Manager handoff: audit the uniform box perturbative harmonic obstruction, especially expansion in epsilon with shifted actual frequency and exact outgoing-wave power normalization. PCT63's average-force balance cannot alone ensure dark confinement: inevitable breathing creates a leading sideband at a simple root. Double-root forced control removes leading sideband order but is not autonomously tested. P1/G1 OPEN. RESUME HERE: avoid further prescribed modulation sweeps. If manager retains this lane, test whether two autonomous internal geometry modes with independently derived forces can cancel their radiation coupling on shell without tuned multiple roots; compare generic power/random profiles and distinguish prepared and spontaneous cancellation. If no independent selection mechanism, retire this family and pursue a new microscopic dynamics. No substantial fundamental discovery, no notification.
