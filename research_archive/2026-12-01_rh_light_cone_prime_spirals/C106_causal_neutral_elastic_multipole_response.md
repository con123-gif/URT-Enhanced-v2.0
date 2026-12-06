# C106 — causal neutral elastic loads lose marginal angular response under ballistic separation
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped prescribed-trajectory linear-wave result, not autonomous material model); P1/G1 OPEN.

Preflight: AGENTS on newtons-cathedral; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 511cd52f (M102 and topic searches for neutral dipole, retarded field, elastic sheet). C105 exact prior source b3a3c86f3638f2aede6480f42d2150ad23febb76: planar Maxwell fixed charged cores have scale-independent angular curvature but divergent separation energy. M80 free compact initial-data wave tail is distinct from the continuously translating source and receiver here; M6/M7 transverse spectral response, M65 expanding continuum and M85 balanced rail ports overlap physical ingredients but not the present mixed retarded spatial derivative. No exhaustive recovery of all auxiliary records or historical chats. Latest unrelated Cathedral CI PASS 47583760966 at e1d6689; not replay of this certificate. Known linear wave physics; no claim of literature novelty. Separate user-directed physics lane, no changes to Cathedral queue, workflows, old files, or schedules.

Hypothesis: replacing charged cores with net-zero local elastic loads removes the static infrared divergence; can it retain a nonzero asymptotic angular interaction at finite propagation speed? Test a scalar membrane with two translating compact loads; no primes or zeta input. Compare monopole and mixed neutrality, independent direct retarded integration, random geometry and synthetic power laws.

Model and dimensions: homogeneous linear scalar displacement u obeys u_tt-c² Delta u=f/rho, with sheet areal mass density rho, tension rho c², positive field energy integral rho (u_t²+c²|grad u|²)/2. Scale length ell, time ell/c, displacement U0 and load force rho c² U0; below c=rho=1 in these units and energy unit rho c² U0². Source translates at fixed subsonic v from t=0, with fixed compact distribution f_a. Receiver translates at t y(theta), |y|<1, with fixed compact distribution f_b. Receiver orientations are fixed in laboratory coordinates as its center angle varies. The source has zero initial field, is switched on at time zero and remains constant in its translating frame. The receiver is a passive probe in the calculation. Trajectories are prescribed, not a self-consistent mechanical solution. For smooth sources field work is exactly E'=integral f u_t; the instantaneous interaction energy is -integral fu, giving (E-integral fu)'=-integral f_t u. A fully reciprocal matter sector must carry the opposite power, including switching work. No conserved field-only energy or measured reciprocal energy is asserted. The static neutral-source solution has gradient O(r^-2) at infinity, hence finite exterior field energy; compact smooth cores avoid UV singularities. This is not a guarantee of bounded driven energy for arbitrary time-dependent loads.

Exact retarded discriminator: 2D wave impulse kernel G(t,x)=1/(2pi sqrt(t²-|x|²)) inside the forward cone and zero outside (Poisson formula, e.g. Aalto PDE notes https://www.math.aalto.fi/~jkkinnun/files/pde.pdf#page=188; standard Duhamel principle). For a point load at v s+a and receiver at x, let w=x-vt-a, A=1-|v|²>0, B=v·w, D=sqrt(B²+A|w|²). The time integral of G from source start is over delay tau from (B+D)/A to t, if the upper limit exceeds the lower. Integrate 1/sqrt(A tau²-2B tau-|w|²), giving K=acosh((At-B)/D)/(2pi sqrt(A)), and zero when the cone has not arrived. This is the exact switched-on source response at nonsingular separated observation points. At x=t y+b, K=F(y-v+(b-a)/t) with F(w)=acosh((A-v·w)/sqrt((v·w)²+A|w|²))/(2pi sqrt(A)). F is smooth on compact subdomains separated from w=0 and the cone boundary |y|=1. This identity uses finite-speed retarded propagation, not static instantaneous Green substitution.

For bounded compact profiles, integrated cross response C(t,theta)=integral f_b(b) f_a(a) F(y(theta)-v+(b-a)/t) da db. Taylor expansion uniform through angular derivatives on compact separated subdomains: if both have nonzero net loads, leading term Q_a Q_b F is O(1). If exactly one is neutral the leading contribution is O(1/t). If both have zero integrated load, constant and first-order terms cancel identically. The second-order cross term is -m_b^T Hess(F) m_a/t² with m_j=integral x f_j(x)dx. Thus C and its angular derivatives (including the second derivative) are O(t^-2) for double neutrality, and smaller if leading moments vanish. With two equal/opposite loads at ±a and ±b all even moments vanish and the next correction to the double-neutral term is O(t^-4) by symmetry. This argument holds for arbitrary compact integrable profiles, including fixed smooth neutral load cores, away from co-moving singularities and cone boundaries; finite signed measures used for the point-load probe. The receiver potential for fixed source field at fixed time is -C, so its instantaneous angular curvature is -C_theta_theta, not necessarily positive or a reciprocal dynamical normal-mode stiffness. For ballistic angular inertia proportional to t², this response alone would produce angular frequency squared O(t^-4), not the marginal O(t^-2) of C103/C104. The implication assumes the target remains in the interior separated subcone and no other stiffness contribution. It excludes constant cross angular curvature for this neutral linear causal mediator under the tested source/receiver assumptions, not nonlinear media, moving/expanding supports, co-moving singular sectors, nonzero homogeneous fields, time-dependent moments or full reciprocal field-body dynamics. Point loads have divergent self-energy; they are only used to sample nonsingular cross responses, not for a total-energy simulation. No arithmetic modes, universal critical energy or RH physical identification.

Physical test: use a linear tensioned sheet with calibrated paired opposite transverse loads of fixed separation, moving at known subsonic velocities; sample remote paired differential displacement and its change as receiver center direction varies. Compare single-load and single-differential controls at equal trajectories, test whether t² times paired differential signal converges to a material/geometry-dependent coefficient. Real sheets have boundaries, dispersion and losses; finite experimental windows must precede boundary returns. Synthetic static kernel |r|^-p gives double-neutral response O(t^-(p+2)) by the same moment cancellation; those are controls, not causal solutions. Distinguish measured retarded response from a mechanical energy transfer.

Executed local JavaScript certificate: first version 360 observation evaluations; final 480 observation evaluations (6 geometry profiles, 4 neutrality cases, 5 times, exact/128-panel/256-panel quadrature and angular refinement), plus 36 static power-control observations and a zero-before-arrival check. Each observation computes the cross signal and centered angular curvature with h=.02 (refined .01). Independent delay integral uses tau=root+L z² to cancel endpoint square-root singularity and Simpson rule in z. Both executions passed assertions. Final max normalized scaled two-time change = 0.000021113003969951378; maximum absolute exact-vs-256-panel discrepancy = 3.1225022567582528e-12; quadrature refinement discrepancy = 4.0245584642661925e-12; normalized scaled angular refinement discrepancy = 0.000023366489512576737; generic power-control scaled convergence discrepancy = 0.00018476589935436698. Normalizations divide by 1+absolute observable; these are not relative errors for near-zero values, nor rigorous error enclosures. At baseline t=256, t^(i+j) C and C_theta_theta are [{"i":0,"j":0,"scaled":[0.16150446155362752,0.03825466129696309]},{"i":0,"j":1,"scaled":[-0.02436708297999246,0.07030794900941828]},{"i":1,"j":0,"scaled":[0.14330573361367982,-0.0484638595921183]},{"i":1,"j":1,"scaled":[-0.023449422820704058,0.2049315526164719]}]. Exact analytic asymptotic, finite numerical cross-response corroboration, no mechanical integration, total-energy numerical conservation check, lab validation or independent CI replay. Speeds, orientations, strengths, power controls, times, numerical tolerances and seed chosen by investigator.

Manager handoff: fixed neutral local loads evade the static monopole infrared issue but lose constant angular cross response even when finite propagation and its interior-cone memory are included. Do not infer all neutral extended media are excluded. Next distinct question: whether dynamically evolving support or multipole moment in a positive-energy reciprocal elastic medium can compensate the t^-2 loss without imposed load trajectories or external energy. A scale-invariant nonlocal angle potential remains uncompleted. No routine user notification. Shared note is the handoff, no separate dispatch.

Replay (Node.js):
~~~js
function cert(){
 const assert=(x,m)=>{if(!x)throw Error(m)},pi=Math.PI,dot=(a,b)=>a[0]*b[0]+a[1]*b[1],add=(a,b)=>a.map((x,i)=>x+b[i]),mul=(a,k)=>a.map(x=>x*k);
 let seed=1061206;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
 let profiles=[{v:[-.25,.1],r:.55,a:[.25,.1],b:[.15,-.2],theta:.7},...Array.from({length:5},()=>({v:[-.15-.25*rnd(),.15*(rnd()-.5)],r:.35+.2*rnd(),a:[.15+.15*rnd(),.15*(rnd()-.5)],b:[.1+.2*rnd(),-.15-.15*rnd()],theta:.5+.5*rnd()}))];
 function kernel(v,t,x,a,n=0){let w=add(add(x,mul(v,-t)),mul(a,-1)),A=1-dot(v,v),B=dot(v,w),D=Math.sqrt(B*B+A*dot(w,w)),root=(B+D)/A,minus=(B-D)/A;if(root>=t)return 0;
 if(!n)return Math.acosh((A*t-B)/D)/(2*pi*Math.sqrt(A));
 let L=t-root,f=z=>2*Math.sqrt(L)/Math.sqrt(A*(root-minus+L*z*z)),s=f(0)+f(1);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(i/n);return s/(3*n*2*pi);
 }
 function load(a,k){return k===0?[[[0,0],1]]:[[a,1],[mul(a,-1),-1]]}
 function cross(p,t,theta,i,j,n=0,power=null){let y=[p.r*Math.cos(theta),p.r*Math.sin(theta)],sum=0;
 for(let [a,q] of load(p.a,i))for(let [b,z] of load(p.b,j)){let x=add(mul(y,t),b);let val=power===null?kernel(p.v,t,x,a,n):Math.hypot(...add(add(x,mul(p.v,-t)),mul(a,-1)))**(-power);sum+=q*z*val}return sum}
 function obs(p,t,i,j,n=0,power=null,h=.02){let f=d=>cross(p,t,p.theta+d,i,j,n,power);return [f(0),(f(h)-2*f(0)+f(-h))/(h*h)]}
 let rows=[],max={quad:0,ref:0,asym:0,power:0,angle:0},checks=0;
 for(let p of profiles)for(let [i,j] of [[0,0],[0,1],[1,0],[1,1]]){let exp=i+j,prev=null;
 for(let t of [16,32,64,128,256]){let v=obs(p,t,i,j),q=obs(p,t,i,j,128),r=obs(p,t,i,j,256),fine=obs(p,t,i,j,0,null,.01);max.quad=Math.max(max.quad,...v.map((x,k)=>Math.abs(x-r[k])));max.ref=Math.max(max.ref,...q.map((x,k)=>Math.abs(x-r[k])));max.angle=Math.max(max.angle,Math.abs(v[1]-fine[1])*t**exp/(1+Math.abs(fine[1]*t**exp)));checks+=4;
 let scaled=v.map(x=>x*t**exp);if(t===256){let err=Math.max(...scaled.map((x,k)=>Math.abs(x-prev[k])/(1+Math.abs(x))));max.asym=Math.max(max.asym,err);rows.push({i,j,theta:p.theta,scaled,prev,err});}prev=scaled;}
 }
 for(let p of profiles)for(let power of [.4,1.2,2.1]){let a=obs(p,128,1,1,0,power),b=obs(p,256,1,1,0,power);for(let k=0;k<2;k++){let u=a[k]*128**(power+2),w=b[k]*256**(power+2);max.power=Math.max(max.power,Math.abs(u-w)/(1+Math.abs(w)))}}
 const outside=kernel([.1,0],1,[2,0],[0,0],256);assert(outside===0,"causality");assert(max.quad<1e-8&&max.ref<1e-8&&max.asym<1e-3&&max.power<1e-3&&max.angle<.002,JSON.stringify(max));return {profiles,max,checks,outside,rows};
}
console.log(JSON.stringify(cert(),null,2));
~~~

Executed final raw results:
~~~json
{
  "profiles": [
    {
      "v": [
        -0.25,
        0.1
      ],
      "r": 0.55,
      "a": [
        0.25,
        0.1
      ],
      "b": [
        0.15,
        -0.2
      ],
      "theta": 0.7
    },
    {
      "v": [
        -0.277257238898892,
        0.02375710280612111
      ],
      "r": 0.4192780728917569,
      "a": [
        0.24862030965741722,
        -0.01865729164564982
      ],
      "b": [
        0.27604496087878944,
        -0.21429027115227656
      ],
      "theta": 0.8299997968133539
    },
    {
      "v": [
        -0.16491236715810373,
        -0.03482349850237369
      ],
      "r": 0.3854207098018378,
      "a": [
        0.22814737397711723,
        0.01807945700129494
      ],
      "b": [
        0.1914337018504739,
        -0.24733969095395877
      ],
      "theta": 0.7816511138807982
    },
    {
      "v": [
        -0.36918321104021745,
        0.0710242266766727
      ],
      "r": 0.4984255793970078,
      "a": [
        0.2510695492615923,
        -0.04810515210265293
      ],
      "b": [
        0.27614203672856097,
        -0.2031744018313475
      ],
      "theta": 0.8553950653877109
    },
    {
      "v": [
        -0.19462423297809436,
        0.051248913444578645
      ],
      "r": 0.4274153776001185,
      "a": [
        0.20896007388364524,
        -0.022608629486057907
      ],
      "b": [
        0.20855322051793337,
        -0.2974471557070501
      ],
      "theta": 0.8742115783970803
    },
    {
      "v": [
        -0.22278269325615838,
        0.027905520144850014
      ],
      "r": 0.4784390698652714,
      "a": [
        0.21748581414576618,
        -0.06479882259154691
      ],
      "b": [
        0.10031466837972403,
        -0.16544876602711156
      ],
      "theta": 0.8089382459875196
    }
  ],
  "max": {
    "quad": 3.1225022567582528e-12,
    "ref": 4.0245584642661925e-12,
    "asym": 0.000021113003969951378,
    "power": 0.00018476589935436698,
    "angle": 0.000023366489512576737
  },
  "checks": 480,
  "outside": 0,
  "rows": [
    {
      "i": 0,
      "j": 0,
      "theta": 0.7,
      "scaled": [
        0.16150446155362752,
        0.03825466129696309
      ],
      "prev": [
        0.16150446155362752,
        0.03825466129696309
      ],
      "err": 0
    },
    {
      "i": 0,
      "j": 1,
      "theta": 0.7,
      "scaled": [
        -0.02436708297999246,
        0.07030794900941828
      ],
      "prev": [
        -0.024366891936299595,
        0.0703069102492293
      ],
      "err": 9.705245952227752e-7
    },
    {
      "i": 1,
      "j": 0,
      "theta": 0.7,
      "scaled": [
        0.14330573361367982,
        -0.0484638595921183
      ],
      "prev": [
        0.14330612257492703,
        -0.04846482458020773
      ],
      "err": 9.203827872628813e-7
    },
    {
      "i": 1,
      "j": 1,
      "theta": 0.7,
      "scaled": [
        -0.023449422820704058,
        0.2049315526164719
      ],
      "prev": [
        -0.023449180227089528,
        0.20493235865615134
      ],
      "err": 6.689505953230017e-7
    },
    {
      "i": 0,
      "j": 0,
      "theta": 0.8299997968133539,
      "scaled": [
        0.1887500361859109,
        0.04425265867788464
      ],
      "prev": [
        0.1887500361859109,
        0.04425265867788464
      ],
      "err": 0
    },
    {
      "i": 0,
      "j": 1,
      "theta": 0.8299997968133539,
      "scaled": [
        -0.07243382474987214,
        0.07066395276922322
      ],
      "prev": [
        -0.07243295666144789,
        0.07066199223082492
      ],
      "err": 0.0000018311426225031886
    },
    {
      "i": 1,
      "j": 0,
      "theta": 0.8299997968133539,
      "scaled": [
        0.11450575182232825,
        -0.04025707461607908
      ],
      "prev": [
        0.11450576822550218,
        -0.04025808610919057
      ],
      "err": 9.723491780765786e-7
    },
    {
      "i": 1,
      "j": 1,
      "theta": 0.8299997968133539,
      "scaled": [
        0.034462851006537676,
        0.22117726075521205
      ],
      "prev": [
        0.03446566183720279,
        0.22116360810287006
      ],
      "err": 0.000011179910387084726
    },
    {
      "i": 0,
      "j": 0,
      "theta": 0.7816511138807982,
      "scaled": [
        0.21037825021218368,
        0.032876559449349085
      ],
      "prev": [
        0.21037825021218368,
        0.032876559449349085
      ],
      "err": 0
    },
    {
      "i": 0,
      "j": 1,
      "theta": 0.7816511138807982,
      "scaled": [
        -0.004785138554510127,
        0.04680610567575627
      ],
      "prev": [
        -0.0047849533510273545,
        0.04680377161392357
      ],
      "err": 0.000002229698336724565
    },
    {
      "i": 1,
      "j": 0,
      "theta": 0.7816511138807982,
      "scaled": [
        0.1254188431254306,
        -0.05839085446268655
      ],
      "prev": [
        0.1254188652798689,
        -0.058391587263173506
      ],
      "err": 6.923722780369321e-7
    },
    {
      "i": 1,
      "j": 1,
      "theta": 0.7816511138807982,
      "scaled": [
        0.08492870781265083,
        0.029003444979025517
      ],
      "prev": [
        0.08492930301963497,
        0.028993072191951796
      ],
      "err": 0.00001008042016218097
    },
    {
      "i": 0,
      "j": 0,
      "theta": 0.8553950653877109,
      "scaled": [
        0.1611148965449445,
        0.049607289364234086
      ],
      "prev": [
        0.1611148965449445,
        0.049607289364234086
      ],
      "err": 0
    },
    {
      "i": 0,
      "j": 1,
      "theta": 0.8553950653877109,
      "scaled": [
        -0.06831835569621347,
        0.06020830140229805
      ],
      "prev": [
        -0.06831784985402933,
        0.06020821567531698
      ],
      "err": 4.734938620520891e-7
    },
    {
      "i": 1,
      "j": 0,
      "theta": 0.8553950653877109,
      "scaled": [
        0.09470053498225894,
        -0.03431467984427172
      ],
      "prev": [
        0.09470052901561843,
        -0.0343154325843642
      ],
      "err": 7.277670008448368e-7
    },
    {
      "i": 1,
      "j": 1,
      "theta": 0.8553950653877109,
      "scaled": [
        0.029483677075404557,
        0.2111076037181192
      ],
      "prev": [
        0.02948542000785892,
        0.2111045205310802
      ],
      "err": 0.000002545758138702783
    },
    {
      "i": 0,
      "j": 0,
      "theta": 0.8742115783970803,
      "scaled": [
        0.20665924029130495,
        0.03959056891815471
      ],
      "prev": [
        0.20665924029130495,
        0.03959056891815471
      ],
      "err": 0
    },
    {
      "i": 0,
      "j": 1,
      "theta": 0.8742115783970803,
      "scaled": [
        -0.0046507620431199825,
        0.12073746750829173
      ],
      "prev": [
        -0.00465027087258818,
        0.12073014270086446
      ],
      "err": 0.000006535703177258808
    },
    {
      "i": 1,
      "j": 0,
      "theta": 0.8742115783970803,
      "scaled": [
        0.10419800249963629,
        -0.07324178797674108
      ],
      "prev": [
        0.1041979207046495,
        -0.07324262236707568
      ],
      "err": 7.774486084594837e-7
    },
    {
      "i": 1,
      "j": 1,
      "theta": 0.8742115783970803,
      "scaled": [
        0.1036133512698143,
        0.1845226097429986
      ],
      "prev": [
        0.10361347889283934,
        0.1844976009124366
      ],
      "err": 0.000021113003969951378
    },
    {
      "i": 0,
      "j": 0,
      "theta": 0.8089382459875196,
      "scaled": [
        0.18139833539401387,
        0.036225112306567664
      ],
      "prev": [
        0.18139833539401387,
        0.036225112306567664
      ],
      "err": 0
    },
    {
      "i": 0,
      "j": 1,
      "theta": 0.8089382459875196,
      "scaled": [
        0.004440283745552165,
        0.042060694536161236
      ],
      "prev": [
        0.004440313146549357,
        0.042060195317716875
      ],
      "err": 4.790684909030754e-7
    },
    {
      "i": 1,
      "j": 0,
      "theta": 0.8089382459875196,
      "scaled": [
        0.08280770642474522,
        -0.06462643241889054
      ],
      "prev": [
        0.0828075547082534,
        -0.06462639655424596
      ],
      "err": 1.401139749134743e-7
    },
    {
      "i": 1,
      "j": 1,
      "theta": 0.8089382459875196,
      "scaled": [
        0.0596500854480837,
        0.031578588277625386
      ],
      "prev": [
        0.05965025241994226,
        0.03157505943818251
      ],
      "err": 0.0000034208149364275643
    }
  ]
}
~~~
