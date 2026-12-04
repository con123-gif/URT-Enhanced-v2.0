# PA71 — support-frequency obstruction for M71's planar assemblies
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped transverse identities; P1/G1 OPEN. Independent audit and manager handoff, not a new fundamental discovery. No arithmetic input.

Preflight: AGENTS a45bff80 (read current root); state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary a0f4831e (17:41:28Z PASS, unrelated to this test), BOARD ac611aa6 section P-M71, PA70 prior theorem and certificate, AUDIT e667c91f, integration OBLIGATIONS f1b44be5, PRIME_GEOMETRY c633efb8, CERTIFICATION 70b71074. Prior conversation excerpts and exact M71 source used; exhaustive history and full peer certificate replay outstanding. PA71 file absent on intake. No changes outside this owned note.

## Audit M71
Accept virial A=B and dilation moments at exact collision-free stationary configuration, with positive Hessian for oscillatory response. Euler homogeneity gives Dq=-2p grad B, q dot Dq=2p²A; variance identity follows spectral theorem. The equilateral unequal-depth counterexample is correct: both centered coordinate columns must share a Laplacian eigenvalue to have a pure dilation mode, which forces equal weights on the 3-vertex complete graph. The native model is intrinsically planar and all-pair, not finite-range or local field. Its preparation uses gradient descent, not a dynamical proof of assembly. No claim of spontaneous frequency hierarchy. Independent replay here only of M71 stationary preparations, and new 3D trajectories; not full M71 formation or dilation replay.

## Physical extension: measured confinement threshold
Restore the third coordinate with an independently adjustable harmonic planar support V_support = m Omega² sum z_i²/2, no imposed horizontal force. In units l0,E0,m as M71, all formulas below dimensionless, mass 1, Omega measured in sqrt(E0/(m l0²)). Same pair potential U=A-2B with common isolated minimum r=1, all positive pair weights h, p>0. At a planar stationary state q, signed weight w_ij=2p h_ij (r^-p-r^-2p)/r², transverse Hessian L_w with off-diagonal -w and row sums zero. Planar and vertical blocks decouple by reflection. For any planar q (not necessarily stationary) exact trace identity:
 tr L_w = 2 q dot grad U - 2 sum_(i<j) w_ij (r_ij²-1).
Proof q dot grad U = sum w r² and tr=2 sum w. At equilibrium first term vanishes, and each summand in second term nonnegative, strict for stressed pair. If n>3, all-pair equidistance is impossible in R², so some pair stressed, trace <0. Noncollinear equilibrium has at least three transverse zero directions (translation and infinitesimal rigid rotations). Thus g=-lambda_min(L_w)>0 and g>= -tr/(n-3). This is PA70 specialized to M71, not a distinct discovery by itself.

Novel scoped extension in this lane: all transverse squared frequencies shift by exactly Omega², same stationary geometry for every Omega. Necessary and sufficient condition for nonnegative transverse Hessian is Omega²>=g (strict transverse positive definiteness if >g, zero marginal at equality; no nonlinear stability claimed at equality). For a horizontally stable equilibrium this removes linear exponential instability, not a guarantee of nonlinear global stability. Consequently any arbitrarily small positive soft-mode frequency can be manufactured by support tuning without changing pair geometry at all: omega_soft=sqrt(Omega²-g). Below threshold a perturbation in that eigenvector grows as cosh(sqrt(g-Omega²)t) in the linear zero-velocity release; above threshold it oscillates as cos(sqrt(Omega²-g)t). Even if a planar dilation trace stays unchanged to first order, the physical spectrum can change qualitatively under support adjustment. Reflection-even dilation does not linearly excite reflection-odd vertical modes. This is an operational discrimination of intrinsic planar geometry and merely confined 3D dynamics. In dimensional form critical Omega_phys²=(E0/(m l0²))g; no fit to measured frequencies. Measure static pair forces/distances and reconstruct L_w or measure transverse force Jacobian, then vary independent support stiffness on fixed horizontal geometry and test the threshold. Compare stress-free triangles and different p, random depths. Removing support makes all n>3 M71 planar stationary candidates unstable in accessible 3D under these assumptions, not a claim about full-dimensional self-assembly or intrinsic 2D objects. Noncentral or multiple-rest-length forces can evade.

## Executed experiment
Reproduced the actual M71 deterministic jittered polygons, p and seeded pair weights, and the same approximate relaxation algorithm (gradient tolerance 2e-7). The 12 configurations include n=3,5,7 and uniform, p=2, p=4, randomized positive p=3 depth controls. Built vertical Hessian independently by full 3D force finite differences, compared trace with residual-corrected identity and Jacobi eigenpair residuals. Ran full 3D velocity-Verlet trajectories with small initial displacement in most unstable vertical eigenvector (triangle: fixed mean-zero direction), no planar constraint except the explicit harmonic field. Tested zero, .75g and 1.25g squared confinement for n>3; zero and unit confinement for triangles; two amplitude/time-step refinements at fixed T=1.5/sqrt(g), triangle T=1.5. Triangle eigenvector need not be exact for the approximate relaxed q; residual effects are tiny and compared at finite time. Energy includes the support potential; vertical momentum checked only at zero support, since externally confined system need not conserve it. All final programmed assertions passed in JS sandbox. No independent CI replay, lab test, rigorous numerical enclosures or broad physics falsification. The support stiffness ratios are chosen test controls using predicted g, not fitted or purported emergent. The model is nonrelativistic and finite all-pair, no arithmetic or RH dynamics. No notification.

Executed output:
~~~json
{
  "seed": 711204,
  "integrations": 64,
  "mx": {
    "grad": 1.9977203831809102e-7,
    "trace": 1.7763568394002505e-15,
    "eigen": 9.814984281618062e-14,
    "fd": 1.2968893514653246e-8,
    "energy": 2.842170943040401e-14,
    "response": 2.502843050589121e-7,
    "refinement": 4.017470738304496e-7,
    "planarDrift": 6.147698177042875e-9,
    "verticalMomentum": 1.0926725019580474e-19
  },
  "rows": [
    {
      "n": 3,
      "kind": "uniform",
      "p": 3,
      "energy": -2.999999999999999,
      "virial": 3.329533981855093e-8,
      "trace": -3.995440781142882e-7,
      "gap": null,
      "lower": null,
      "spectrum": [
        -1.997720417216794e-7,
        -1.9977203639260882e-7,
        1.3234889800848443e-23
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 1.0000000035031082,
          "fine": 1.0000000035751233,
          "theory": 1.0000002247435553
        },
        {
          "ratio": 1,
          "coarse": 0.07073695374241622,
          "fine": 0.070737140705842,
          "theory": 0.0707373511214171
        }
      ]
    },
    {
      "n": 3,
      "kind": "power2",
      "p": 2,
      "energy": -2.999999999999999,
      "virial": 4.5530554437789306e-8,
      "trace": -3.6424444377919726e-7,
      "gap": null,
      "lower": null,
      "spectrum": [
        -2.3613451174281588e-7,
        -1.2810993203638138e-7,
        -2.8575090680219203e-24
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 1.0000000022037983,
          "fine": 1.0000000022430278,
          "theory": 1.0000001630517799
        },
        {
          "ratio": 1,
          "coarse": 0.07073694691143576,
          "fine": 0.07073713388518894,
          "theory": 0.07073731009659216
        }
      ]
    },
    {
      "n": 3,
      "kind": "power4",
      "p": 4,
      "energy": -3,
      "virial": 2.4713821211719278e-8,
      "trace": -3.9542114101623634e-7,
      "gap": null,
      "lower": null,
      "spectrum": [
        -1.9771057228447506e-7,
        -1.9771056873176128e-7,
        -6.617444900424222e-24
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 1.000000002998543,
          "fine": 1.0000000031144292,
          "theory": 1.000000222424396
        },
        {
          "ratio": 1,
          "coarse": 0.07073695222306388,
          "fine": 0.0707371392030243,
          "theory": 0.070737349579184
        }
      ]
    },
    {
      "n": 3,
      "kind": "random",
      "p": 3,
      "energy": -2.802862644894048,
      "virial": -2.93292639064191e-8,
      "trace": 3.5195116391692387e-7,
      "gap": null,
      "lower": null,
      "spectrum": [
        1.4719794936679918e-23,
        1.2196530187056117e-7,
        2.2998586204636267e-7
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 0.9999999949490871,
          "fine": 0.9999999950300736,
          "theory": 0.9999997447457686
        },
        {
          "ratio": 1,
          "coarse": 0.07073695071328902,
          "fine": 0.0707371376941537,
          "theory": 0.07073703192449356
        }
      ]
    },
    {
      "n": 5,
      "kind": "uniform",
      "p": 3,
      "energy": -7.968188924695491,
      "virial": -2.1405099914773018e-11,
      "trace": -3.939982063421879,
      "gap": 2.1471770866329694,
      "lower": 1.9699910317109395,
      "spectrum": [
        -2.1471770866329694,
        -1.792804976263703,
        -2.765571816321073e-9,
        -7.593922359676747e-17,
        2.2403671795468056e-9
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 2.352409085256876,
          "fine": 2.3524094854302615,
          "theory": 2.352409615243247
        },
        {
          "ratio": 0.75,
          "coarse": 1.2946832614013313,
          "fine": 1.2946832808235362,
          "theory": 1.2946832846768448
        },
        {
          "ratio": 1.25,
          "coarse": 0.7316888496676108,
          "fine": 0.7316888656253464,
          "theory": 0.731688868873821
        }
      ]
    },
    {
      "n": 5,
      "kind": "power2",
      "p": 2,
      "energy": -8.633174683709555,
      "virial": 1.8179235894422163e-11,
      "trace": -4.249518505702919,
      "gap": 2.3761881125060382,
      "lower": 2.1247592528514594,
      "spectrum": [
        -2.3761881125060382,
        -1.8733303930721108,
        -1.430643399107059e-8,
        -9.415025520486619e-17,
        1.418166446783049e-8
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 2.3524090819750225,
          "fine": 2.35240948226894,
          "theory": 2.352409615243247
        },
        {
          "ratio": 0.75,
          "coarse": 1.2946832587917319,
          "fine": 1.2946832784524511,
          "theory": 1.2946832846768448
        },
        {
          "ratio": 1.25,
          "coarse": 0.7316888475397538,
          "fine": 0.7316888637322784,
          "theory": 0.7316888688738208
        }
      ]
    },
    {
      "n": 5,
      "kind": "power4",
      "p": 4,
      "energy": -7.555004507755122,
      "virial": -3.559703642963541e-10,
      "trace": -3.028989852489408,
      "gap": 1.5976494100135454,
      "lower": 1.514494926244704,
      "spectrum": [
        -1.5976494100135454,
        -1.431340438503421,
        -8.645438936847455e-9,
        2.592190784349241e-17,
        4.672997926053755e-9
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 2.3524091293057667,
          "fine": 2.3524095293482103,
          "theory": 2.3524096152432468
        },
        {
          "ratio": 0.75,
          "coarse": 1.2946832951474823,
          "fine": 1.2946833143055416,
          "theory": 1.2946832846768446
        },
        {
          "ratio": 1.25,
          "coarse": 0.7316888773632253,
          "fine": 0.7316888930441882,
          "theory": 0.731688868873821
        }
      ]
    },
    {
      "n": 5,
      "kind": "random",
      "p": 3,
      "energy": -8.018803619616936,
      "virial": 5.853735274286009e-10,
      "trace": -4.498011308016533,
      "gap": 2.381983517732337,
      "lower": 2.2490056540082666,
      "spectrum": [
        -2.381983517732337,
        -2.1160277896880983,
        -3.173994108391596e-9,
        -4.77303206473795e-17,
        2.577895451022506e-9
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 2.3524090660889474,
          "fine": 2.352409466249787,
          "theory": 2.352409615243247
        },
        {
          "ratio": 0.75,
          "coarse": 1.2946832464372233,
          "fine": 1.2946832658826384,
          "theory": 1.2946832846768448
        },
        {
          "ratio": 1.25,
          "coarse": 0.7316888371581085,
          "fine": 0.73168885314421,
          "theory": 0.7316888688738209
        }
      ]
    },
    {
      "n": 7,
      "kind": "uniform",
      "p": 3,
      "energy": -14.919826075440017,
      "virial": -8.881784197001252e-15,
      "trace": -11.990481161781043,
      "gap": 5.079345501361265,
      "lower": 2.9976202904452607,
      "spectrum": [
        -5.079345501361265,
        -3.247555342302734,
        -1.8317901590585346,
        -1.8317901590585224,
        2.864077068962217e-15,
        4.783208935283766e-15,
        8.052842866442384e-15
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 2.3524090795946706,
          "fine": 2.3524094813310503,
          "theory": 2.352409615243247
        },
        {
          "ratio": 0.75,
          "coarse": 1.2946832573720708,
          "fine": 1.294683277850654,
          "theory": 1.2946832846768448
        },
        {
          "ratio": 1.25,
          "coarse": 0.7316888465243573,
          "fine": 0.7316888632864568,
          "theory": 0.7316888688738208
        }
      ]
    },
    {
      "n": 7,
      "kind": "power2",
      "p": 2,
      "energy": -16.92544570502431,
      "virial": -7.105427357601002e-15,
      "trace": -12.898389247853164,
      "gap": 5.437639941020839,
      "lower": 3.224597311963291,
      "spectrum": [
        -5.437639941020839,
        -3.4145305752093185,
        -2.023109365811519,
        -2.023109365811511,
        5.097337085191333e-15,
        5.127265044093485e-15,
        7.492322362724468e-15
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 2.352409080647158,
          "fine": 2.3524094815941723,
          "theory": 2.352409615243247
        },
        {
          "ratio": 0.75,
          "coarse": 1.294683257834734,
          "fine": 1.2946832779663222,
          "theory": 1.2946832846768448
        },
        {
          "ratio": 1.25,
          "coarse": 0.7316888468060818,
          "fine": 0.7316888633568926,
          "theory": 0.7316888688738208
        }
      ]
    },
    {
      "n": 7,
      "kind": "power4",
      "p": 4,
      "energy": -12.650958092091273,
      "virial": 3.671551951356378e-11,
      "trace": -9.666743435164236,
      "gap": 6.643322484963931,
      "lower": 2.416685858791059,
      "spectrum": [
        -6.643322484963931,
        -1.7187891542327416,
        -1.2080238570339383,
        -0.0966079403990303,
        -2.6496758140987486e-9,
        1.6368855940529982e-16,
        4.1150808596608145e-9
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 2.35240908443113,
          "fine": 2.3524094857080544,
          "theory": 2.352409615243247
        },
        {
          "ratio": 0.75,
          "coarse": 1.2946832611518013,
          "fine": 1.2946832812896318,
          "theory": 1.2946832846768448
        },
        {
          "ratio": 1.25,
          "coarse": 0.7316888496764746,
          "fine": 0.7316888661768652,
          "theory": 0.731688868873821
        }
      ]
    },
    {
      "n": 7,
      "kind": "random",
      "p": 3,
      "energy": -14.814593005110433,
      "virial": 2.020428269133845e-10,
      "trace": -11.133580075771794,
      "gap": 4.929083674878731,
      "lower": 2.7833950189429486,
      "spectrum": [
        -4.929083674878731,
        -2.9057782183998038,
        -1.6661762828023872,
        -1.6325418992640657,
        -8.35748863274944e-10,
        2.298475070552296e-16,
        4.089407634634102e-10
      ],
      "response": [
        {
          "ratio": 0,
          "coarse": 2.352409078207646,
          "fine": 2.3524094799547197,
          "theory": 2.352409615243247
        },
        {
          "ratio": 0.75,
          "coarse": 1.294683256303642,
          "fine": 1.2946832767735033,
          "theory": 1.2946832846768448
        },
        {
          "ratio": 1.25,
          "coarse": 0.7316888456290197,
          "fine": 0.7316888623803849,
          "theory": 0.7316888688738208
        }
      ]
    }
  ]
}
~~~
Reproduction (same executed JS):
~~~javascript
function certificate(){
 let seed=711204;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a)),sub=(a,b)=>a.map((x,i)=>x-b[i]),mul=(A,x)=>A.map(r=>dot(r,x));
 function model(n,p,w,D,O2=0){return function(q,mat=false){let g=q.map(()=>0),L=mat?Array.from({length:n},()=>Array(n).fill(0)):null,U=0,A=0,B=0,stress=0;
  let j=0;for(let i=0;i<n;i++)for(let k=i+1;k<n;k++){let dx=Array.from({length:D},(_,l)=>q[D*i+l]-q[D*k+l]),r=norm(dx),b=r**(-p),a=b*b,c=w[j++],s=2*p*c*(b-a)/(r*r);if(r<.2)throw Error("collision");A+=c*a;B+=c*b;U+=c*(a-2*b);stress+=s*(r*r-1);for(let l=0;l<D;l++){g[D*i+l]+=s*dx[l];g[D*k+l]-=s*dx[l]}if(mat){L[i][i]+=s;L[k][k]+=s;L[i][k]-=s;L[k][i]-=s}}
  if(D===3)for(let i=0;i<n;i++){U+=O2*q[3*i+2]**2/2;g[3*i+2]+=O2*q[3*i+2]}
  return {g,L,U,A,B,stress}
 }}
 function center(q){let n=q.length/2,m=[0,0];q.forEach((x,i)=>m[i%2]+=x/n);return q.map((x,i)=>x-m[i%2])}
 function relax(q,calc){let x=q.slice(),v=calc(x),step=.005,it=0;for(;it<30000&&norm(v.g)>2e-7;it++){let ok=false;for(let j=0;j<50;j++){let y=x.map((z,i)=>z-step*v.g[i]);let u;try{u=calc(y)}catch{step*=.5;continue}if(u.U<=v.U-1e-4*step*dot(v.g,v.g)+1e-14){x=y;v=u;step=Math.min(.1,step*1.2);ok=true;break}step*=.5}if(!ok)break}return center(x)}
 function eig(H){let n=H.length,A=H.map(r=>r.slice()),V=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));for(let it=0;it<100*n*n;it++){let a=0,b=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>m){a=i;b=j;m=Math.abs(A[i][j])}if(m<1e-13)break;let t=.5*Math.atan2(2*A[a][b],A[b][b]-A[a][a]),c=Math.cos(t),s=Math.sin(t),aa=A[a][a],bb=A[b][b],ab=A[a][b];A[a][a]=c*c*aa-2*c*s*ab+s*s*bb;A[b][b]=s*s*aa+2*c*s*ab+c*c*bb;A[a][b]=A[b][a]=0;for(let k=0;k<n;k++){if(k!==a&&k!==b){let x=A[k][a],y=A[k][b];A[k][a]=A[a][k]=c*x-s*y;A[k][b]=A[b][k]=s*x+c*y}let x=V[k][a],y=V[k][b];V[k][a]=c*x-s*y;V[k][b]=s*x+c*y}}return A.map((r,i)=>({lam:r[i],v:V.map(x=>x[i])})).sort((a,b)=>a.lam-b.lam)}
 let rows=[],mx={grad:0,trace:0,eigen:0,fd:0,energy:0,response:0,refinement:0,planarDrift:0,verticalMomentum:0},integrations=0;
 for(let n of [3,5,7])for(let kind of ["uniform","power2","power4","random"]){
  let p=kind==="power2"?2:kind==="power4"?4:3,radius=1.35/(2*Math.sin(Math.PI/n)),q=center(Array.from({length:2*n},(_,i)=>{let j=i>>1,theta=2*Math.PI*j/n+.035*Math.sin(3*j+1),r=radius*(1+.055*Math.cos(2*j+1));return r*(i%2?Math.sin(theta):Math.cos(theta))}));
  let w=Array.from({length:n*(n-1)/2},()=>kind==="random"?.75+.5*rnd():1),calc=model(n,p,w,2),x=relax(q,calc),a=calc(x,true),L=a.L,e=eig(L),trace=L.reduce((s,r,i)=>s+r[i],0),traceError=Math.abs(trace-2*(dot(x,a.g)-a.stress));
  mx.grad=Math.max(mx.grad,norm(a.g));mx.trace=Math.max(mx.trace,traceError);mx.eigen=Math.max(mx.eigen,...e.map(z=>norm(sub(mul(L,z.v),z.v.map(v=>v*z.lam)))));
  if(n===3&&Math.abs(trace)>1e-5)throw Error("triangle stress");if(n>3&&!(trace<0&&e[0].lam<=trace/(n-3)+1e-6))throw Error("trace bound");
  let v=n===3?[-1/Math.sqrt(2),1/Math.sqrt(2),0]:e[0].v,gap=n===3?1:-e[0].lam,lam=n===3?dot(v,mul(L,v)):e[0].lam;
  let base=Array.from({length:3*n},(_,i)=>i%3===2?0:x[2*Math.floor(i/3)+i%3]);
  // independent force Jacobian for vertical block, no confinement.
  let c0=model(n,p,w,3),h=1e-5,fd=0;for(let j=0;j<n;j++){let y=base.slice(),z=base.slice();y[3*j+2]+=h;z[3*j+2]-=h;let g1=c0(y).g,g2=c0(z).g;for(let i=0;i<n;i++)fd=Math.max(fd,Math.abs((g1[3*i+2]-g2[3*i+2])/(2*h)-L[i][j]))}mx.fd=Math.max(mx.fd,fd);
  let out=[];for(let ratio of n===3?[0,1]:[0,.75,1.25]){
   let O2=ratio*gap,T=1.5/Math.sqrt(gap),shift=lam+O2,theory=shift>=0?Math.cos(Math.sqrt(shift)*T):Math.cosh(Math.sqrt(-shift)*T),c=model(n,p,w,3,O2);
   function run(A,steps){integrations++;let y=base.slice(),vel=y.map(()=>0);for(let i=0;i<n;i++)y[3*i+2]=A*v[i];let b=c(y),E=b.U,dt=T/steps;for(let j=0;j<steps;j++){for(let i=0;i<y.length;i++){vel[i]-=dt*b.g[i]/2;y[i]+=dt*vel[i]}b=c(y);for(let i=0;i<y.length;i++)vel[i]-=dt*b.g[i]/2;mx.energy=Math.max(mx.energy,Math.abs(b.U+dot(vel,vel)/2-E));if(O2===0)mx.verticalMomentum=Math.max(mx.verticalMomentum,Math.abs(vel.filter((_,i)=>i%3===2).reduce((s,z)=>s+z,0)));}mx.planarDrift=Math.max(mx.planarDrift,norm(y.filter((_,i)=>i%3!==2).map((z,i)=>z-x[i])));return dot(v,y.filter((_,i)=>i%3===2))/A}
   let coarse=run(1e-5,750),fine=run(5e-6,1500);mx.response=Math.max(mx.response,Math.abs(fine-theory));mx.refinement=Math.max(mx.refinement,Math.abs(fine-coarse));out.push({ratio,coarse,fine,theory});
  }
  rows.push({n,kind,p,energy:a.U,virial:a.A-a.B,trace,gap:n===3?null:gap,lower:n===3?null:-trace/(n-3),spectrum:e.map(z=>z.lam),response:out});
 }
 if(mx.grad>2e-6||mx.trace>1e-9||mx.eigen>1e-9||mx.fd>2e-6||mx.energy>1e-9||mx.response>1e-5||mx.refinement>1e-5||mx.verticalMomentum>1e-10)throw Error(JSON.stringify({mx,rows}));
 return {seed:711204,integrations,mx,rows};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Manager handoff: M71 accepted within scope; all relaxed n=5,7 planar cases fail unconstrained transverse stability. A finite, independently calibrated support can restore linear stability, but introduces an independent arbitrary low frequency while leaving geometry unchanged. Thus do not infer autonomous scales from planar assembly or a single dilation receiver. Next investigate genuinely 3D finite-range valence assembly with no imposed planar support and compare full receiver coupling rather than another static parameter sweep. P1/G1 OPEN; previous research and schedules unchanged.
