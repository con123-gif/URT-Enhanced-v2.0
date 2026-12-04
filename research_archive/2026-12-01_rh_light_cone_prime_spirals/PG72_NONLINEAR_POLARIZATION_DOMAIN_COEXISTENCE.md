# P-G72 — Nonlinear polarization coexistence: energy selects macroscopic separation, not a discrete scale hierarchy

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact static bounds in PG71 model; finite dynamical experiment only. P1/G1 OPEN. No literature priority, laboratory discovery or RH inference. No notification.

Preflight: root AGENTS a45bff80; state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd; unrelated Cathedral CI dd60ba7c (18:20Z); main PRIME_GEOMETRY c633efb8; BOARD ad7652bf3 (M72); exact PG71 fc58862fdd378db36c685c534cecbffbc1f73b14 inspected. Board assigns nonlinear polarization domains, no particle collisions. Prior PG70 global-shape single-carrier obstruction, PG71 local finite-band onset. Recovered conversation excerpts only, complete 23 Nov–1 Dec transcripts unavailable. No change to old queue/gates/workflows/schedules. This is an independent lane note, not a Cathedral gate calculation; no registry change.

Use PG71 Hamiltonian unchanged (normalized units, periodic lattice spacing a, constant elastic K, C,D,g,J,M positive, total mean density rho, q=forward displacement gradient so mean q=0). Two complex fields, density n, imbalance s. Define b=lambda^2/K-u, and assume b>0, g>b, rho>J/b. Complete the elastic square: local energy equals g n^2/2-b s^2/2-2J Re(conj psi1 psi2)+K(q+lambda s/K)^2/2. Since 2 Re(conj psi1 psi2)<=sqrt(n^2-s^2), minimize the local field energy over s at fixed n. With y=sqrt(n^2-s^2) in [0,n], it is (g-b)n^2/2+b y^2/2-J y; minimum y=min(n,J/b). Thus f(n)=g n^2/2-J n for n<=J/b and f(n)=(g-b)n^2/2-J^2/(2b) above. The derivatives match and strict convexity follows from g>b. Jensen at fixed mean density gives E>=f(rho) exactly, with all gradient, mechanical kinetic and elastic-square terms nonnegative. In fact mean elastic square >= lambda^2 mean(s)^2/(2K) because mean q=0. At local minima n=rho, s=+/-s0, s0=sqrt(rho^2-(J/b)^2), phases equal within each site, q=-lambda s/K. Equal-length plus/minus domains satisfy zero mean q and hence admit a periodic displacement. Arbitrary global phase common to both chosen zero.

Exact constructive upper bound: for even N, choose two equal blocks of those minima. Let v+ and v- be the two real positive amplitude vectors. Their squared distance d=2rho-2J/b. Across each of two interfaces, wave gradient energy D*d/a^2 and strain gradient C*(2lambda s0/K)^2/(2a^2). Thus 0<=E_min(N)-f(rho)<=W/N with W=2D*d/a^2+C*(2lambda s0/K)^2/a^2. More generally an even number B of sharp walls with equal total occupation has energy f(rho)+BW/(2N) exactly. Static wall comparisons use p=2. For p=4 a two-block trial also has O(1/N) gradient cost (four sites for block lengths >=2, 4D*d/a^4 instead of 2D*d/a^2), so no finite equilibrium wall spacing follows merely from changing dispersion. These are upper bounds, not exact wall tension or exact minimizing profile.

Stronger statement for p=2 fixed material/spacing: any minimizing sequence with total excess N(E-f(rho))=O(1) has only O(1) defective sites and O(1) robust opposite-sign neighboring pairs. Define local defect l=g n^2/2-b s^2/2-2J Re(conj psi1 psi2)-f(rho)-f'(rho)(n-rho). It is nonnegative by strict convexity and local minimization; grows quadratically as n->infinity and vanishes only at the two local wells modulo common phase. For any fixed neighborhood of those wells, compactness on bounded amplitudes and coercivity give a strictly positive minimum of l outside that neighborhood. Hence defective sites bounded by total excess divided by this minimum. Choose wells small enough that |s|>=s0/2 and n<=2rho inside. Opposite good neighboring sites satisfy |delta s|>=s0 and |delta s|<= (sqrt(n_j)+sqrt(n_{j+1})) ||delta psi||, so cost >=D s0^2/(8rho a^2). Thus count bounded; all other sign transitions touch a defective site. This proves absence of a positive density of domain walls in low-excess energy minimizers, not a theorem of dynamical coarsening. For p=4 the same conclusion for robust links follows from sum||grad psi||^2 <= (sum||psi||^2 sum||Lap psi||^2)^(1/2) by periodic summation by parts, giving O(sqrt N) instead of O(1) links at bounded total excess. No arithmetic input. Mean spin of low-excess sequences tends to zero by elastic bound, so both phases occur macroscopically. These facts exclude a material-independent positive-density static hierarchy as ground-state selection in this model, but do not rule out finite-energy excited patterns, multiple length scales or other physics.

Critical dynamical distinction: initial uniform balanced state has energy density g rho^2/2-J rho, exceeding f(rho) by (b rho-J)^2/(2b)>0. This extensive energy cannot disappear in autonomous conservative dynamics. Coarsening could export energy into other internal modes, but is not inferred from static minimizers. No heat bath or artificial minimization used in time evolution. We execute full PG71 Hamiltonian equations (same rotating frame), broadband perturbation normalized to Q=rho, zero displacement and velocity means. Four matched coarse/fine pairs: two apertures, independent random perturbation seed and fourth-order bending dispersion. All inputs dimensionless illustrative, no fitted constants. The alternative dispersion coefficient has different physical units prior to nondimensionalization. Monitor Hamiltonian, charge, mechanical momentum, exact nonnegative energy ledger and RMS polarization. Robust walls counted by skipping near-zero spin and counting cyclic transitions between s>s0/2 and s<-s0/2; spectral length is 2pi divided by power-weighted mean physical wave number, excluding DC. Report early [30,60] and late [90,120] means, not extrapolation; compare short-time spin trace <=26 and late spectral statistic across timestep. Static 16 cases exactly compare wall energies. No continuum limit or laboratory validation; finite lattice and finite time, prepared uniform coherent populations. No assertion of asymptotic coarsening rate.

Physical prediction: independently calibrate elastic and wave coefficients in a ring, prepare balanced populations, release broadband perturbations. Compare isolated Hamiltonian evolution with a separately controlled energy-removing environment (latter not simulated), measuring wall count, strain, spin-density spectra and energy partition. Low-temperature / energy-minimized large ring at fixed mean strain and density must have vanishing robust wall density under stated assumptions, while closed release retains extensive energy in excitations. Vary dispersion, aperture and independent perturbations; distinguish local instability wavelength from domain equilibrium and measured dynamic length. No prime or zeta label is inserted, none detected, no identification of formal arithmetic cone with physical spacetime.

Executed receipt (local JS; fail-on-error assertions, no external CI replay):
~~~json
{
  "params": {
    "a": 1,
    "rho": 1,
    "g": 0.8,
    "u": 0.15,
    "J": 0.2,
    "D": 0.7,
    "C": 0.2,
    "K": 1,
    "M": 1,
    "lam": 0.85,
    "b": 0.5724999999999999,
    "T": 120,
    "s0": 0.9369941761986782,
    "f0": 0.07881550218340617,
    "excess": 0.12118449781659384,
    "wall": 2.329293834976449
  },
  "stat": [
    {
      "N": 32,
      "domains": 2,
      "gap": 0.07279043234301398,
      "err": 5.551115123125783e-17
    },
    {
      "N": 32,
      "domains": 4,
      "gap": 0.1455808646860281,
      "err": 2.7755575615628914e-17
    },
    {
      "N": 32,
      "domains": 8,
      "gap": 0.29116172937205625,
      "err": 1.1102230246251565e-16
    },
    {
      "N": 32,
      "domains": 16,
      "gap": 0.5823234587441122,
      "err": 1.1102230246251565e-16
    },
    {
      "N": 64,
      "domains": 2,
      "gap": 0.03639521617150715,
      "err": 1.3183898417423734e-16
    },
    {
      "N": 64,
      "domains": 4,
      "gap": 0.07279043234301415,
      "err": 1.1102230246251565e-16
    },
    {
      "N": 64,
      "domains": 8,
      "gap": 0.1455808646860282,
      "err": 1.3877787807814457e-16
    },
    {
      "N": 64,
      "domains": 16,
      "gap": 0.29116172937205625,
      "err": 1.1102230246251565e-16
    },
    {
      "N": 128,
      "domains": 2,
      "gap": 0.018197608085753672,
      "err": 1.6306400674181987e-16
    },
    {
      "N": 128,
      "domains": 4,
      "gap": 0.03639521617150722,
      "err": 2.0122792321330962e-16
    },
    {
      "N": 128,
      "domains": 8,
      "gap": 0.07279043234301423,
      "err": 1.942890293094024e-16
    },
    {
      "N": 128,
      "domains": 16,
      "gap": 0.1455808646860282,
      "err": 1.3877787807814457e-16
    },
    {
      "N": 256,
      "domains": 2,
      "gap": 0.009098804042876996,
      "err": 2.411265631607762e-16
    },
    {
      "N": 256,
      "domains": 4,
      "gap": 0.01819760808575374,
      "err": 2.3245294578089215e-16
    },
    {
      "N": 256,
      "domains": 8,
      "gap": 0.03639521617150726,
      "err": 2.42861286636753e-16
    },
    {
      "N": 256,
      "domains": 16,
      "gap": 0.0727904323430137,
      "err": 3.3306690738754696e-16
    }
  ],
  "rows": [
    {
      "coarse": {
        "N": 64,
        "p": 2,
        "seed": 721204,
        "dt": 0.02,
        "maxH": 2.983645924770073e-8,
        "maxQ": 6.502785643291986e-9,
        "maxP": 5.657417758006197e-17,
        "maxLedger": 1.3183898417423734e-16,
        "initial": 0.12127648938356268,
        "early": {
          "spin": 0.8581430612486576,
          "mean": -0.0036191367522247333,
          "near": 0.75,
          "walls": 8,
          "ell": 14.906072129938533,
          "grad": 0.05477264430882052,
          "well": 0.03543925687397482,
          "elastic": 0.031064587817813547
        },
        "late": {
          "spin": 0.8971957591299089,
          "mean": -0.004071939111181771,
          "near": 0.744140625,
          "walls": 5.25,
          "ell": 19.516918631878088,
          "grad": 0.05682112780386052,
          "well": 0.03508611723541308,
          "elastic": 0.029369226276398597
        }
      },
      "fine": {
        "N": 64,
        "p": 2,
        "seed": 721204,
        "dt": 0.01,
        "maxH": 8.880783053388797e-10,
        "maxQ": 1.9558965558275077e-10,
        "maxP": 7.526480659417537e-17,
        "maxLedger": 1.6653345369377348e-16,
        "initial": 0.12127648938356268,
        "early": {
          "spin": 0.8581430609428796,
          "mean": -0.003619136947175508,
          "near": 0.75,
          "walls": 8,
          "ell": 14.906072109673081,
          "grad": 0.05477264445925824,
          "well": 0.035439257040565386,
          "elastic": 0.03106458787521968
        },
        "late": {
          "spin": 0.8971957658759183,
          "mean": -0.004071939598340735,
          "near": 0.744140625,
          "walls": 5.25,
          "ell": 19.516917736618016,
          "grad": 0.05682114178176729,
          "well": 0.0350861213037556,
          "elastic": 0.029369225766085513
        }
      },
      "earlyError": 1.7142360855468275e-9,
      "lateEllDiff": 8.952600722977877e-7
    },
    {
      "coarse": {
        "N": 128,
        "p": 2,
        "seed": 721204,
        "dt": 0.02,
        "maxH": 4.5207297655336376e-8,
        "maxQ": 9.884273510785135e-9,
        "maxP": 1.15523435544225e-16,
        "maxLedger": 2.220446049250313e-16,
        "initial": 0.12127008410466981,
        "early": {
          "spin": 0.853963147103389,
          "mean": 0.007034680354720955,
          "near": 0.75048828125,
          "walls": 17,
          "ell": 14.560918532455497,
          "grad": 0.05716464570626688,
          "well": 0.03566154997106184,
          "elastic": 0.02844388777300344
        },
        "late": {
          "spin": 0.9264740332608667,
          "mean": -0.008105087368544726,
          "near": 0.771484375,
          "walls": 8.875,
          "ell": 22.82348089320224,
          "grad": 0.05622094567521648,
          "well": 0.033501859435484914,
          "elastic": 0.03154725029542089
        }
      },
      "fine": {
        "N": 128,
        "p": 2,
        "seed": 721204,
        "dt": 0.01,
        "maxH": 1.3631385742396418e-9,
        "maxQ": 3.0510760584689933e-10,
        "maxP": 6.338008731125028e-17,
        "maxLedger": 1.8388068845354155e-16,
        "initial": 0.12127008410466981,
        "early": {
          "spin": 0.8539631479093813,
          "mean": 0.007034680553315124,
          "near": 0.75048828125,
          "walls": 17,
          "ell": 14.560918501574825,
          "grad": 0.057164646084575575,
          "well": 0.03566154995697045,
          "elastic": 0.02844388804797926
        },
        "late": {
          "spin": 0.9264740304795529,
          "mean": -0.008105097038497579,
          "near": 0.771484375,
          "walls": 8.875,
          "ell": 22.823480339494655,
          "grad": 0.05622095966299792,
          "well": 0.033501866242923777,
          "elastic": 0.03154725734219126
        }
      },
      "earlyError": 1.8412751566498908e-9,
      "lateEllDiff": 5.537075864481267e-7
    },
    {
      "coarse": {
        "N": 64,
        "p": 2,
        "seed": 721205,
        "dt": 0.02,
        "maxH": 2.123957337785143e-8,
        "maxQ": 4.5688198779814115e-9,
        "maxP": 1.2132222310112795e-16,
        "maxLedger": 1.6653345369377348e-16,
        "initial": 0.1212702879820272,
        "early": {
          "spin": 0.7947050588663512,
          "mean": -0.007285567544192679,
          "near": 0.697265625,
          "walls": 9.125,
          "ell": 13.336829348178405,
          "grad": 0.051703401147019566,
          "well": 0.04200403331369073,
          "elastic": 0.027562853340127924
        },
        "late": {
          "spin": 0.8960419323978228,
          "mean": 0.000393133434548835,
          "near": 0.767578125,
          "walls": 6,
          "ell": 18.804726434575652,
          "grad": 0.057023534687119425,
          "well": 0.034021169412879686,
          "elastic": 0.030225572901037504
        }
      },
      "fine": {
        "N": 64,
        "p": 2,
        "seed": 721205,
        "dt": 0.01,
        "maxH": 6.207611091824106e-10,
        "maxQ": 1.345906719407708e-10,
        "maxP": 6.1257422745431e-17,
        "maxLedger": 1.6653345369377348e-16,
        "initial": 0.1212702879820272,
        "early": {
          "spin": 0.7947050589798212,
          "mean": -0.007285567682377741,
          "near": 0.697265625,
          "walls": 9.125,
          "ell": 13.336829332986909,
          "grad": 0.051703401227658166,
          "well": 0.04200403339323444,
          "elastic": 0.02756285335661363
        },
        "late": {
          "spin": 0.8960419360520384,
          "mean": 0.0003931343860651437,
          "near": 0.767578125,
          "walls": 6,
          "ell": 18.804725800177337,
          "grad": 0.05702354290630252,
          "well": 0.034021169484829014,
          "elastic": 0.030225575276468505
        }
      },
      "earlyError": 1.7010534187830717e-9,
      "lateEllDiff": 6.343983152135024e-7
    },
    {
      "coarse": {
        "N": 64,
        "p": 4,
        "seed": 721204,
        "dt": 0.02,
        "maxH": 9.010697870348583e-7,
        "maxQ": 7.817568814516562e-8,
        "maxP": 6.26457097459808e-17,
        "maxLedger": 1.942890293094024e-16,
        "initial": 0.12136512542711993,
        "early": {
          "spin": 0.8415598979572015,
          "mean": 0.010883111681619283,
          "near": 0.6962890625,
          "walls": 9.625,
          "ell": 12.18656036837445,
          "grad": 0.04264487910479533,
          "well": 0.04495840060822456,
          "elastic": 0.033761504833989806
        },
        "late": {
          "spin": 0.9308803878019797,
          "mean": -0.02209280039978031,
          "near": 0.7587890625,
          "walls": 5.75,
          "ell": 18.73759585626924,
          "grad": 0.04208425997304512,
          "well": 0.04317787987990422,
          "elastic": 0.03610220868665731
        }
      },
      "fine": {
        "N": 64,
        "p": 4,
        "seed": 721204,
        "dt": 0.01,
        "maxH": 2.8420942571605323e-8,
        "maxQ": 2.473431015559413e-9,
        "maxP": 1.8548581588858845e-16,
        "maxLedger": 1.5959455978986625e-16,
        "initial": 0.12136512542711993,
        "early": {
          "spin": 0.84155992689217,
          "mean": 0.01088311252624167,
          "near": 0.6962890625,
          "walls": 9.625,
          "ell": 12.186557951655445,
          "grad": 0.042645179236312385,
          "well": 0.04495842340409216,
          "elastic": 0.03376151206163628
        },
        "late": {
          "spin": 0.9308803217427113,
          "mean": -0.02209288618582799,
          "near": 0.7587890625,
          "walls": 5.75,
          "ell": 18.737590216685593,
          "grad": 0.042084886269016956,
          "well": 0.04317799631241729,
          "elastic": 0.03610221835515823
        }
      },
      "earlyError": 3.619180752693907e-7,
      "lateEllDiff": 0.000005639583648076041
    }
  ],
  "runs": 8
}
~~~

Reproduce with Node:
~~~javascript
function certificate(){
const a=1,rho=1,g=.8,u=.15,J=.2,D=.7,C=.2,K=1,M=1,lam=.85,b=lam*lam/K-u,T=120;
const s0=Math.sqrt(rho*rho-(J/b)**2),f0=(g-b)*rho*rho/2-J*J/(2*b),mu0=(g-b)*rho,excess=g/2-J-f0;
const pplus=Math.sqrt((rho+s0)/2),pminus=Math.sqrt((rho-s0)/2),dq=2*lam*s0/K,dd=2*rho-2*J/b;
const wall=2*D*dd/a**2+C*dq*dq/a**2;
let rng=721204;const rnd=()=>((rng=(Math.imul(rng,1664525)+1013904223)>>>0)/4294967296)*2-1;
function run(N,p,seed,dt){
rng=seed;const z=new Float64Array(6*N);for(let j=0;j<6*N;j++)z[j]=.005*rnd()+((j<N||j>=2*N&&j<3*N)?Math.sqrt(.5):0);
let norm=0;for(let j=0;j<4*N;j++)norm+=z[j]*z[j]/N;for(let j=0;j<4*N;j++)z[j]/=Math.sqrt(norm);
for(let o of [4*N,5*N]){let avg=0;for(let j=0;j<N;j++)avg+=z[o+j]/N;for(let j=0;j<N;j++)z[o+j]-=avg;}
const q=new Float64Array(N),stress=q.slice(),L=[q.slice(),q.slice(),q.slice(),q.slice()],S=q.slice();
let k1=z.slice(),k2=z.slice(),k3=z.slice(),k4=z.slice(),tmp=z.slice();
function lap(x,j,o=0){return (x[o+(j+1)%N]+x[o+(j+N-1)%N]-2*x[o+j])/a**2;}
function rhs(x,out){
for(let j=0;j<N;j++){q[j]=(x[4*N+(j+1)%N]-x[4*N+j])/a;for(let o=0;o<4;o++)L[o][j]=lap(x,j,o*N);}
for(let j=0;j<N;j++){
let A=x[j],B=x[N+j],F=x[2*N+j],G=x[3*N+j],n1=A*A+B*B,n2=F*F+G*G,n=n1+n2,s=n1-n2,V1=g*n+u*s+lam*q[j]-(g*rho-J),V2=g*n-u*s-lam*q[j]-(g*rho-J);
let disp=o=>p===2?-D*L[o][j]:D*lap(L[o],j);
out[j]=disp(1)+V1*B-J*G;out[N+j]=-disp(0)-V1*A+J*F;out[2*N+j]=disp(3)+V2*G-J*B;out[3*N+j]=-disp(2)-V2*F+J*A;out[4*N+j]=x[5*N+j];stress[j]=K*q[j]-C*lap(q,j)+lam*s;
}
for(let j=0;j<N;j++)out[5*N+j]=(stress[j]-stress[(j+N-1)%N])/(M*a);
}
function obs(x,detail){
let H=0,Q=0,P=0,spin=0,sm=0,near=0,grad=0,well=0,elastic=0;
for(let j=0;j<N;j++){
let A=x[j],B=x[N+j],F=x[2*N+j],G=x[3*N+j],n=A*A+B*B+F*F+G*G,s=A*A+B*B-F*F-G*G,qp=(x[4*N+(j+1)%N]-x[4*N+j])/a,qm=(x[4*N+j]-x[4*N+(j+N-1)%N])/a,kin=M*x[5*N+j]**2/2,e=0;
for(let o=0;o<4;o++)e+=p===2?D*((x[o*N+(j+1)%N]-x[o*N+j])/a)**2:D*lap(x,j,o*N)**2;
let loc=g*n*n/2-b*s*s/2-2*J*(A*F+B*G),el=K/2*(qp+lam*s/K)**2;
let gd=e+C/2*((qp-qm)/a)**2;grad+=gd/N;well+=(loc-f0-mu0*(n-rho))/N;elastic+=(el+kin)/N;
H+=(gd+loc+el+kin)/N;Q+=n/N;P+=M*x[5*N+j]/N;spin+=s*s/N;sm+=s/N;S[j]=s;if(Math.abs(s)>=s0/2)near++;
}
let peak=0,centroid=0,den=0,max=0,walls=0,first=0,last=0;
if(detail){for(let j=0;j<N;j++){let x=S[j]>s0/2?1:S[j]<-s0/2?-1:0;if(x){if(!first)first=x;if(last&&last!==x)walls++;last=x;}}if(first!==last)walls++;
for(let k=1;k<=N/2;k++){let re=0,im=0;for(let j=0;j<N;j++){let t=2*Math.PI*k*j/N;re+=S[j]*Math.cos(t)/N;im+=S[j]*Math.sin(t)/N;}let w=re*re+im*im;let wave=2*Math.PI*k/(N*a);den+=w;centroid+=w*wave;if(w>max){max=w;peak=k;}}}
return {H,Q,P,spin:Math.sqrt(spin),mean:sm,near:near/N,walls,peak,ell:den?2*Math.PI*den/centroid:null,grad,well,elastic,ledger:Math.abs(H-f0-mu0*(Q-rho)-grad-well-elastic)};
}
let initial=obs(z,true),maxH=0,maxQ=0,maxP=0,maxLedger=0,trace=[];
let steps=Math.round(T/dt),stride=Math.round(2/dt);
for(let i=0;i<=steps;i++){
if(i%stride===0){let o=obs(z,true);maxH=Math.max(maxH,Math.abs(o.H-initial.H));maxQ=Math.max(maxQ,Math.abs(o.Q-initial.Q));maxP=Math.max(maxP,Math.abs(o.P-initial.P));maxLedger=Math.max(maxLedger,o.ledger);trace.push({t:i*dt,...o});}
if(i===steps)break;
rhs(z,k1);for(let j=0;j<z.length;j++)tmp[j]=z[j]+dt*k1[j]/2;rhs(tmp,k2);for(let j=0;j<z.length;j++)tmp[j]=z[j]+dt*k2[j]/2;rhs(tmp,k3);for(let j=0;j<z.length;j++)tmp[j]=z[j]+dt*k3[j];rhs(tmp,k4);for(let j=0;j<z.length;j++)z[j]+=dt*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6;
}
let avg=(lo,hi)=>{let v=trace.filter(x=>x.t>=lo&&x.t<=hi);return Object.fromEntries(["spin","mean","near","walls","ell","grad","well","elastic"].map(k=>[k,v.reduce((s,x)=>s+x[k],0)/v.length]))};
if(!Number.isFinite(maxH)||maxH>3e-4||maxQ>3e-4||maxP>1e-10||maxLedger>1e-10||trace.some(x=>x.well< -1e-10))throw Error(JSON.stringify({N,p,seed,dt,maxH,maxQ,maxP,maxLedger}));
return {N,p,seed,dt,maxH,maxQ,maxP,maxLedger,initial:initial.H-f0,early:avg(30,60),late:avg(90,120),trace};
}
let stat=[];
for(let N of [32,64,128,256])for(let domains of [2,4,8,16]){
 let spins=Array.from({length:N},(_,j)=>Math.floor(j/(N/domains))%2? -1:1),psi=spins.map(x=>x>0?[pplus,pminus]:[pminus,pplus]),q=spins.map(x=>-lam*s0*x/K);
 let H=0;
 for(let j=0;j<N;j++){let k=(j+1)%N;H+=(g/2-b*s0*s0/2-J*J/b+D*((psi[k][0]-psi[j][0])**2+(psi[k][1]-psi[j][1])**2)/a**2+C*(q[k]-q[j])**2/(2*a**2))/N;}
 let expected=wall*domains/(2*N),err=Math.abs(H-f0-expected);
 if(err>1e-12)throw Error(JSON.stringify({N,domains,H,f0,expected,err}));
 stat.push({N,domains,gap:H-f0,err});
}
let rows=[];
for(let [N,p,seed] of [[64,2,721204],[128,2,721204],[64,2,721205],[64,4,721204]]){
let c=run(N,p,seed,.02),f=run(N,p,seed,.01),earlyError=Math.max(...c.trace.filter(x=>x.t<=26).map((x,i)=>Math.abs(x.spin-f.trace[i].spin)));
if(earlyError>.005||f.late.spin<.1)throw Error(JSON.stringify({N,p,seed,earlyError,late:f.late}));
let strip=x=>Object.fromEntries(Object.entries(x).filter(([k])=>k!=="trace"));
rows.push({coarse:strip(c),fine:strip(f),earlyError,lateEllDiff:Math.abs(c.late.ell-f.late.ell)});
}
return {params:{a,rho,g,u,J,D,C,K,M,lam,b,T,s0,f0,excess,wall},stat,rows,runs:8};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

Manager handoff: audit the convex local envelope, periodic strain constraint, wall bound and distinction of closed evolution from energy minimization. Next investigate whether the conserved excess occupies a scale-invariant wave cascade after domain saturation (energy-resolved flux, aperture and dispersion controls, not an arbitrary fit). If no stable discriminating scale, retire polarization mechanism as sufficient arithmetic generator. No change to schedules.
