# PA73 — permanent cluster is not permanent internal oscillator
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact scoped obstruction and local numerical checks). P1/G1 OPEN. Manager handoff only; no fundamental discovery notification.

Preflight: root AGENTS a45bff80, RESEARCH_STATE 91e1c96f (opening), RESEARCH_LOG 4fccb595 (opening), RESEARCH_PROTOCOL ca67d897, CONTINUITY 61459cfd, CI summary 867c8e0c (19:38:22Z PASS, unrelated to this certificate), BOARD a46a1b62c (M73), PA72 5634d69c, SC75 cf1d77c2 read. Dedicated AGENTS and PA73 not found. Prior conversation excerpts available, full historical recovery and unrelated old-gate records not completed. No changes to other lanes, queue, registry, protected workflows, old projects or gates. One new audit file.

## M73 independent analytic audit
For equal masses m=1, cluster Jacobi decomposition for 3+1 is H=E3+3|u|²/8 when total momentum zero and spectator outside all cutoffs. The code's N/(2n) recoil coefficient agrees for both 2+1 and 3+1. For three particles the cut lower energy bound is -max(wij), as in PA72; D>4R is stricter than D>2R needed by the COM radius bound, and dot(d,u)>0 gives future isolation by the PA72 first-contact proof. No error in these scoped identities. The 0.015 safety margin is NOT a validated numerical trajectory-error bound. M73 labels are empirical; exact conclusions apply to a state with certified strict margins. Decoupled fourth control is appropriate for the stated incoming model, not a proof that every trimer formation requires a fourth particle. M73 selected dimers and imposed subsequent incoming particles; this is not unconstrained spontaneous hierarchy formation. Retaining constituent labels says nothing about pair binding or modal action. Peak shifts at k4 and random control prohibit a stationary-spectrum interpretation. No independent replay of M73 trajectories (certification lane owns this).

## New result: pair-specific protection threshold and energy exchange
For three equal masses m and pair central potentials V_ij(r)>=-w_ij, zero for r>=R, define relative coordinates a=q1-q2, b=q3-(q1+q2)/2, and their velocities. Exact internal energy in COM frame is
E3 = e12 + (m/3)|b_dot|² + V13 + V23,
e12 = (m/4)|a_dot|² + V12.
Therefore e12 <= E3+w13+w23 at every time, for isolated cluster E3 conserved. A strict sufficient guard for perpetual original pair negativity AND r12<R is E3<-(w13+w23). To protect all three pairs take E3< -max(w13+w23,w12+w23,w12+w13). These differ from permanent graph connectivity E3< -max(wij). In uniform depth w the thresholds are -2w versus -w. M73 uniform strict trimer margins are all less than w, so none of those margins by itself certifies the original dimer. Random-depth case requires actual three depths, not inferred from margin alone.

Exact pair-work law, Fij force on i by j:
d(e12)/dt = (a_dot dot (F13-F23))/2.
Proof: reduced kinetic derivative m/2 times a_dot dot (q1_ddot-q2_ddot), internal force gives a_dot dot F12, cancels dV12/dt. Remaining differential force is observable work, not assumed ergodic or dissipative. Integral yields e12(t)-e12(0); conservation of total energy is compatible with arbitrary allowed exchange. Dimensions energy/time. An isolated dimer has zero exchange. For a new trimer formed in a collision, the guard applies only once isolation is established. Even permanent negative e12 does not imply constant isolated-pair action, period or phase.

Sharpness (no uniform stronger protection inferred from E3 alone): take M73 compact potential, equal depths w, R=sqrt(2) in equilibrium length units. At q1=(-R/2,0,0), q2=(R/2,0,0), q3=(0,y,0) and all velocities zero, choose r13=r23=r0 just below 1 with r0>R/2 and y=sqrt(r0²-R²/4). Subtract COM if desired. E3=2V(r0)>-2w but arbitrarily near -2w and less than -w. V'(r0)<0: third particle repels both endpoints, initial half-separation acceleration strictly positive, V12'(R)=0. Thus r12(t)>R for some arbitrarily small positive t. Fix such t and r0; by continuous dependence on initial conditions, move q1,q2 slightly inward, adjusting y to preserve r0. Initial e12=V12(r12)<0, yet r12(t)>R persists. All inequalities E3 in (-2w,-w) persist by choosing perturbation small enough; exact global graph connectivity by PA72. This is an exact counterexample to the implication 'strict trimer binding preserves original negative-energy dimer'. It is local in time, not a proof of chaotic or asymptotically destroyed oscillations. The finite experiment below starts with r12=1, a stronger prepared scenario but not an interval-certified trajectory. With distance and energy measurement errors, guard requires E3 upper bound plus the two calibrated upper depth bounds <0; pair break can be witnessed by measured r12 minus distance uncertainty >=R upper bound. Use PA72 measurement envelopes. Scope: conservative smooth classical finite-range central model, equal masses; no long-range forces, external reservoir or physical arithmetic input.

## SC75 scope audit (conditional on SC74 normalization)
For a>=0 the root c2=-(1+sqrt(1+8a²))/(4a) enters [-1,1] only at a>=1. Rationalizing gives 1-|c2|=2(a-1)/(4a-1+sqrt(1+8a²)). At a=1+e, this is e/3+O(e²), and sqrt(1+8a²)=3+O(e). Thus f2~1/sqrt(6e), and density 9 z² log(1/z), z=(1+e)/(1+delta), supplies 9(delta-e)(1+O(delta)). Integral of (delta-e)/sqrt(e) is 4 delta^(3/2)/3. Agree factor 12/sqrt(6), assuming supplied K0 and phase variance identity. Endpoint sublevel bound: in squared endpoint coordinate, interval length O(h); if distance from zero to endpoint exceeds a constant times h, original-coordinate length O(h/sqrt(|a-1|)); otherwise O(sqrt(h)) <= C h/sqrt(|a-1|). Degenerate lines sin u sin v=0 are null; D² supplies enough factors that after dividing by sin u sin v the weight becomes x²y² dxdy with x=cos u,y=cos v. The product-density singularity integrable at z=1/b for fixed b, including b=1 due to log. Thus the stated weighted coarea dominance is valid for fixed b, not uniform joint limit b->1,T->infinity. Conditional analytic acceptance of onset coefficient and C1/not-C2 result only; no finite-time cusp confirmation or independent full SC74 normalization / SC75 numerical replay. The selected dispersion has a nonarithmetic threshold.

## Executed physical-model certificate
M73 compact potential, k=2,4,6; physical units m=1, well distance=1, reference depth=1. First exploratory screen 108 trajectories on uniform depths, dt=.001, time 5, x=.5, y in {.65,.72,.8,.866025403784}, u in {0,.4,.7}, v in {-1.4,-.8,0}. Selected examples deliberately; no unbiased capture/break frequency. Final code below executed twice in JS sandbox; each execution 54 full 3D-coordinate Verlet integrations with planar initial states (not a symmetry-reduced integrator), uniform, power-depth and seeded randomized depths, three preparations at two resolutions. Deep and third-decoupled controls. All nine break preparations start with E3<-max(wij)-.015, r12=1, e12<=-.51, yet pair crosses R and becomes positive-energy during trajectory; observed graph remains connected. For k4 uniform, initial e12=-1 exactly, initial total -1.3386776, pair separation reaches 2.1464624 (cutoff 1.4142136), max e12=.6403116; work transferred 1.6403116. All nine deep controls satisfy stronger guard, all decoupled controls retain negative pair energy. The graph counter uses distances even for zero-depth edges in decoupled case; no connectivity inference from that diagnostic for those controls. No arithmetic frequencies encoded. Maximum sampled absolute total energy discrepancy 0.0001541876567865419; max pair-work quadrature residual 0.00018822809592755618; max refinement discrepancy of max separation or max pair energy 0.00005893418452385113 (different units in normalized model). This is a selected demonstration not laboratory evidence, certified ODE integration, statistical prevalence or proof of absence of other stable hierarchies. Random depths sampled in a narrow range; no random-phase premise. Independent CI replay not performed.

Receipt:
~~~json
{
  "count": 54,
  "mx": {
    "err": 0.0001541876567865419,
    "maxWork": 0.00018822809592755618,
    "ref": 0.00005893418452385113
  },
  "rows": [
    {
      "k": 2,
      "kind": "uniform",
      "label": "break",
      "w": [
        1,
        1,
        1
      ],
      "E": -1.778742666666667,
      "e0": -0.51,
      "maxR": 2.175347864842181,
      "maxe": 0.20104341877130943,
      "err": 0.0000018484303021537585,
      "maxWork": 0.0000016211514494712809,
      "minEdges": 2,
      "first": 0.399
    },
    {
      "k": 2,
      "kind": "uniform",
      "label": "deep",
      "w": [
        1,
        1,
        1
      ],
      "E": -2.9899999999999998,
      "e0": -0.99,
      "maxR": 1.02818107072117,
      "maxe": -0.99,
      "err": 3.3693245971022634e-8,
      "maxWork": 2.901849122289874e-8,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 2,
      "kind": "uniform",
      "label": "decoupled",
      "w": [
        1,
        0,
        0
      ],
      "E": 0.1433333333333331,
      "e0": -0.51,
      "maxR": 1.2220203673375032,
      "maxe": -0.5099985530177626,
      "err": 0.0000014469822374740815,
      "maxWork": 0.0000014469822373630592,
      "minEdges": 1,
      "first": null
    },
    {
      "k": 2,
      "kind": "power",
      "label": "break",
      "w": [
        1,
        1.08,
        1.1664
      ],
      "E": -2.015542429866667,
      "e0": -0.51,
      "maxR": 2.1550986237054666,
      "maxe": 0.20965295022861796,
      "err": 0.000002172525275678794,
      "maxWork": 0.000002173620621714889,
      "minEdges": 2,
      "first": 0.376
    },
    {
      "k": 2,
      "kind": "power",
      "label": "deep",
      "w": [
        1,
        1.08,
        1.1664
      ],
      "E": -3.2364,
      "e0": -0.99,
      "maxR": 1.028302268479977,
      "maxe": -0.99,
      "err": 3.3651393227529525e-8,
      "maxWork": 2.8200876184454344e-8,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 2,
      "kind": "power",
      "label": "decoupled",
      "w": [
        1,
        0,
        0
      ],
      "E": 0.1433333333333331,
      "e0": -0.51,
      "maxR": 1.2220203673375032,
      "maxe": -0.5099985530177626,
      "err": 0.0000014469822374740815,
      "maxWork": 0.0000014469822373630592,
      "minEdges": 1,
      "first": null
    },
    {
      "k": 2,
      "kind": "random",
      "label": "break",
      "w": [
        1,
        1.0116340450942516,
        0.9825173064833507
      ],
      "E": -1.7731218932841029,
      "e0": -0.51,
      "maxR": 2.1755115717527977,
      "maxe": 0.1986286282211058,
      "err": 0.0000018471517044815755,
      "maxWork": 0.0000016191683090416298,
      "minEdges": 2,
      "first": 0.3995
    },
    {
      "k": 2,
      "kind": "random",
      "label": "deep",
      "w": [
        1,
        1.0116340450942516,
        0.9825173064833507
      ],
      "E": -2.984151351577602,
      "e0": -0.99,
      "maxR": 1.0281291814471991,
      "maxe": -0.99,
      "err": 3.360724454282149e-8,
      "maxWork": 2.871176320637771e-8,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 2,
      "kind": "random",
      "label": "decoupled",
      "w": [
        1,
        0,
        0
      ],
      "E": 0.1433333333333331,
      "e0": -0.51,
      "maxR": 1.2220203673375032,
      "maxe": -0.5099985530177626,
      "err": 0.0000014469822374740815,
      "maxWork": 0.0000014469822373630592,
      "minEdges": 1,
      "first": null
    },
    {
      "k": 4,
      "kind": "uniform",
      "label": "break",
      "w": [
        1,
        1,
        1
      ],
      "E": -1.3386776447575426,
      "e0": -1,
      "maxR": 2.1464623971542793,
      "maxe": 0.6403115533420154,
      "err": 0.00003008229460887968,
      "maxWork": 0.000010491571722226478,
      "minEdges": 2,
      "first": 0.804
    },
    {
      "k": 4,
      "kind": "uniform",
      "label": "deep",
      "w": [
        1,
        1,
        1
      ],
      "E": -2.9899999999999993,
      "e0": -0.99,
      "maxR": 1.015983808939575,
      "maxe": -0.99,
      "err": 1.1533129118390661e-7,
      "maxWork": 9.834035181620002e-8,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 4,
      "kind": "uniform",
      "label": "decoupled",
      "w": [
        1,
        0,
        0
      ],
      "E": -1,
      "e0": -1,
      "maxR": 1,
      "maxe": -1,
      "err": 0,
      "maxWork": 0,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 4,
      "kind": "power",
      "label": "break",
      "w": [
        1,
        1.08,
        1.1664
      ],
      "E": -1.3804027305916717,
      "e0": -1,
      "maxR": 2.0556201797489804,
      "maxe": 0.8468853967696991,
      "err": 0.000034393640629737376,
      "maxWork": 0.000014600858525781746,
      "minEdges": 2,
      "first": 0.7395
    },
    {
      "k": 4,
      "kind": "power",
      "label": "deep",
      "w": [
        1,
        1.08,
        1.1664
      ],
      "E": -3.2363999999999997,
      "e0": -0.99,
      "maxR": 1.0158287331763793,
      "maxe": -0.99,
      "err": 1.1506666641736274e-7,
      "maxWork": 9.294314000835068e-8,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 4,
      "kind": "power",
      "label": "decoupled",
      "w": [
        1,
        0,
        0
      ],
      "E": -1,
      "e0": -1,
      "maxR": 1,
      "maxe": -1,
      "err": 0,
      "maxWork": 0,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 4,
      "kind": "random",
      "label": "break",
      "w": [
        1,
        1.0431809965986758,
        0.9719702081987633
      ],
      "E": -1.3412433319355603,
      "e0": -1,
      "maxR": 2.1386689821628844,
      "maxe": 0.6399181210626494,
      "err": 0.000027660443691290837,
      "maxWork": 0.000010633846448282469,
      "minEdges": 2,
      "first": 0.7995
    },
    {
      "k": 4,
      "kind": "random",
      "label": "deep",
      "w": [
        1,
        1.0431809965986758,
        0.9719702081987633
      ],
      "E": -3.0051512047974382,
      "e0": -0.99,
      "maxR": 1.0156971352787227,
      "maxe": -0.99,
      "err": 1.1430005075752092e-7,
      "maxWork": 9.308046950470394e-8,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 4,
      "kind": "random",
      "label": "decoupled",
      "w": [
        1,
        0,
        0
      ],
      "E": -1,
      "e0": -1,
      "maxR": 1,
      "maxe": -1,
      "err": 0,
      "maxWork": 0,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 6,
      "kind": "uniform",
      "label": "break",
      "w": [
        1,
        1,
        1
      ],
      "E": -1.1285485621361477,
      "e0": -0.5099999999999998,
      "maxR": 2.1547487032291017,
      "maxe": 0.8224241740638,
      "err": 0.0000213802489463788,
      "maxWork": 0.00001818880478232643,
      "minEdges": 2,
      "first": 0.4545
    },
    {
      "k": 6,
      "kind": "uniform",
      "label": "deep",
      "w": [
        1,
        1,
        1
      ],
      "E": -2.9899999999999984,
      "e0": -0.9899999999999998,
      "maxR": 1.0111188226746364,
      "maxe": -0.9899999999999998,
      "err": 2.4465252579375374e-7,
      "maxWork": 2.0782404334837535e-7,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 6,
      "kind": "uniform",
      "label": "decoupled",
      "w": [
        1,
        0,
        0
      ],
      "E": 0.1433333333333333,
      "e0": -0.5099999999999998,
      "maxR": 1.1066596479319097,
      "maxe": -0.5099866652106163,
      "err": 0.000013334789383701029,
      "maxWork": 0.000013334789383478984,
      "minEdges": 1,
      "first": null
    },
    {
      "k": 6,
      "kind": "power",
      "label": "break",
      "w": [
        1,
        1.08,
        1.1664
      ],
      "E": -1.2852444116579878,
      "e0": -0.5099999999999998,
      "maxR": 2.1397294994663936,
      "maxe": 0.8559752899601796,
      "err": 0.00003855313734191235,
      "maxWork": 0.00004700504668453398,
      "minEdges": 2,
      "first": 0.435
    },
    {
      "k": 6,
      "kind": "power",
      "label": "deep",
      "w": [
        1,
        1.08,
        1.1664
      ],
      "E": -3.2363999999999984,
      "e0": -0.9899999999999998,
      "maxR": 1.0110114560489813,
      "maxe": -0.9899999999999998,
      "err": 2.438774786561737e-7,
      "maxWork": 1.9440802687885035e-7,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 6,
      "kind": "power",
      "label": "decoupled",
      "w": [
        1,
        0,
        0
      ],
      "E": 0.1433333333333333,
      "e0": -0.5099999999999998,
      "maxR": 1.1066596479319097,
      "maxe": -0.5099866652106163,
      "err": 0.000013334789383701029,
      "maxWork": 0.000013334789383478984,
      "minEdges": 1,
      "first": null
    },
    {
      "k": 6,
      "kind": "random",
      "label": "break",
      "w": [
        1,
        1.0344088439829646,
        1.0046375416917726
      ],
      "E": -1.1533797576477562,
      "e0": -0.5099999999999998,
      "maxR": 2.153093411126597,
      "maxe": 0.8283525077298626,
      "err": 0.00002142158814333328,
      "maxWork": 0.00003206179278603116,
      "minEdges": 2,
      "first": 0.451
    },
    {
      "k": 6,
      "kind": "random",
      "label": "deep",
      "w": [
        1,
        1.0344088439829646,
        1.0046375416917726
      ],
      "E": -3.0290463856747354,
      "e0": -0.9899999999999998,
      "maxR": 1.011011203425396,
      "maxe": -0.9899999999999998,
      "err": 2.446255189525459e-7,
      "maxWork": 2.0646794206285622e-7,
      "minEdges": 3,
      "first": null
    },
    {
      "k": 6,
      "kind": "random",
      "label": "decoupled",
      "w": [
        1,
        0,
        0
      ],
      "E": 0.1433333333333333,
      "e0": -0.5099999999999998,
      "maxR": 1.1066596479319097,
      "maxe": -0.5099866652106163,
      "err": 0.000013334789383701029,
      "maxWork": 0.000013334789383478984,
      "minEdges": 1,
      "first": null
    }
  ]
}
~~~

Executable reproduction (Node):
~~~javascript
function experiment(){
const R=Math.sqrt(2),dot=(a,b)=>a.reduce((s,z,i)=>s+z*b[i],0),sub=(a,b)=>a.map((z,i)=>z-b[i]);
function pot(r2,k,w){let x=r2/2;if(x>=1)return [0,0];let a=(k-1)/(2*k),B=2*k*2**k*w,y=1-x;return [B*y**k*(a-x),B*y**(k-1)*((k+1)*x-k*a-1)]}
function run(k,w,x,y,u,v,dt,T=5){
let q=[-x,-y/3,0,x,-y/3,0,0,2*y/3,0],p=[-u,-v/3,0,u,-v/3,0,0,2*v/3,0],g=q.map(()=>0),U=0,V=0,Fdiff=[0,0,0],r=[];
const vec=(a,i)=>a.slice(3*i,3*i+3);
function force(){U=0;g.fill(0);Fdiff.fill(0);r=[];for(let [l,i,j] of [[0,0,1],[1,0,2],[2,1,2]]){let d=sub(vec(q,i),vec(q,j));let r2=dot(d,d),[a,b]=pot(r2,k,w[l]);r.push(Math.sqrt(r2));U+=a;if(!l)V=a;for(let h=0;h<3;h++){let f=-b*d[h];g[i*3+h]+=f;g[j*3+h]-=f;if(l)Fdiff[h]+=(l===1?1:-1)*f}}}
let energy=()=>U+dot(p,p)/2,pair=()=>V+dot(sub(vec(p,0),vec(p,1)),sub(vec(p,0),vec(p,1)))/4,rate=()=>dot(sub(vec(p,0),vec(p,1)),Fdiff)/2;
force();let E=energy(),e0=pair(),maxR=r[0],maxe=e0,err=0,work=0,maxWork=0,rate0=rate(),minEdges=3,first=null;
for(let s=0;s<=Math.round(T/dt);s++){maxR=Math.max(maxR,r[0]);maxe=Math.max(maxe,pair());err=Math.max(err,Math.abs(energy()-E));maxWork=Math.max(maxWork,Math.abs(pair()-e0-work));minEdges=Math.min(minEdges,r.filter(z=>z<R).length);if(first===null&&r[0]>=R)first=s*dt;if(s===Math.round(T/dt))break;for(let i=0;i<9;i++){p[i]+=dt*g[i]/2;q[i]+=dt*p[i]}force();for(let i=0;i<9;i++)p[i]+=dt*g[i]/2;let a=rate();work+=dt*(rate0+a)/2;rate0=a;}
return {E,e0,maxR,maxe,err,maxWork,minEdges,first};
}
let seed=731205;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
let rows=[],mx={err:0,maxWork:0,ref:0},count=0;
for(let k of [2,4,6])for(let kind of ["uniform","power","random"]){
let w=kind==="uniform"?[1,1,1]:kind==="power"?[1,1.08,1.08**2]:[1,.95+.1*rnd(),.95+.1*rnd()];
let cases=[["break",w,.5,k===4?.72:.8,k===4?0:.7,k===4?0:-1.4],["deep",w,.5,Math.sqrt(3)/2,.1,0],["decoupled",[w[0],0,0],.5,k===4?.72:.8,k===4?0:.7,k===4?0:-1.4]];
for(let [label,ww,x,y,u,v] of cases){let a=run(k,ww,x,y,u,v,.001),b=run(k,ww,x,y,u,v,.0005);count+=2;for(let z of [a,b]){mx.err=Math.max(mx.err,z.err);mx.maxWork=Math.max(mx.maxWork,z.maxWork);if(label==="break"&&!(z.E < -Math.max(...ww)-.015&&z.e0<-.45&&z.maxR>R+.05&&z.minEdges>=2))throw Error(JSON.stringify({k,kind,label,ww,z}));if(label==="deep"&&!(z.E < -ww[1]-ww[2]&&z.maxR<R&&z.maxe<0&&z.minEdges===3))throw Error("deep "+JSON.stringify(z));if(label==="decoupled"&&!(z.e0<0&&z.maxR<R&&Math.abs(z.maxe-z.e0)<.001))throw Error("control "+JSON.stringify(z));}mx.ref=Math.max(mx.ref,Math.abs(a.maxR-b.maxR),Math.abs(a.maxe-b.maxe));rows.push({k,kind,label,w:ww,...b});}}
if(mx.err>.001||mx.maxWork>.001||mx.ref>.003)throw Error(JSON.stringify(mx));
return {count,mx,rows};
}
console.log(JSON.stringify(experiment(),null,2))
~~~

RESUME HERE / manager: when reusing M73 captures compute e12(t), integrated differential work and original-pair protection gap E3+w13+w23 before interpreting pair-distance spectral peaks. Compare isolated-dimer action with embedded action; distinguish loss of permanent negativity, nonzero work, and genuine loss of phase coherence. Do not claim universal impossibility: stronger bound or weak coupling could preserve a hierarchy, but that would need independently generated dynamics and physical scale selection. No autonomous logarithmic prime spectrum, critical arithmetic line or fundamental physical law established.
