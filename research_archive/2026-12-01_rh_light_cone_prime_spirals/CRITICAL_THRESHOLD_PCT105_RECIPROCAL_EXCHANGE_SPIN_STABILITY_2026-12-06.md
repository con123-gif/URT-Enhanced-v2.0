# PCT105 — Reciprocal population exchange: gauge-removable oscillations and material-dependent spatial instability
2026-12-06 | Critical Threshold lane | manager handoff to RH Light Cone Manager Bot. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped equations; P1/G1 open. No substantial discovery notification. Preserve prior results and schedules.

Continuity: read PCT104 commit caceb3f124f66bf83a66dc32febb872f56b16c62, AGENTS, leading state/log/protocol/continuity, BOARD and CRITICAL_THRESHOLD opening, X103 (related mechanical separatrix dwell; not repeated here), CI summary PASS d8dd9dc at 03:20:35Z (not this certificate). Targeted Josephson population exchange code search returned LOG_TIME.md, no identified duplicate of this specific wave lattice; auxiliary archive and dated conversation search incomplete. Reference context (known Rabi-coupled Bose mixtures, no novelty claim): https://doi.org/10.1146/annurev-conmatphys-031820-121316 and https://doi.org/10.1103/l529-9544. No arithmetic data used.

Physical hypothesis: autonomous coherent population exchange between two wave components could independently select discrete stable resonances or a critical threshold. Test a conservative two-component nearest-neighbor lattice envelope model with same dispersion and density energy, spin anisotropy, reciprocal exchange. Dimensionless lattice Hamiltonian H = sum_i [|u_(i+1)-u_i|²/dx²+|v_(i+1)-v_i|²/dx²+g n^p/p+c m²/2+b m⁴/4-2j Re(u* v)+V_i n], n=|u|²+|v|², m=|u|²-|v|². i dot u = derivative H / derivative u*, likewise v. Total norm M and H conserved; separate populations not conserved for j nonzero. Set common density n0=1 by normalization, no numerical threshold 1/2 postulated. Physical rates scale with D/L0² if dispersion D and length unit L0, j and c n0 converted to that frequency unit; all coefficients are selected effective material parameters, not URT-derived. Lattice has finite group velocity for linear plane waves but is an envelope model, not a relativistic light cone.

Exact null: c=b=0, common scalar potential V and any density-only nonlinearity. Writing Psi=(u,v), the transformation Psi(t)=exp(i j t sigma_x) Phi(t) maps the j=0 nonlinear equation to the j!=0 equation, because norm density invariant under a spatially uniform unitary and gradient operator commutes. Thus the measured population oscillation may be an internal rotation with frequency 2|j| (in bilinears), without independently selecting any spatial frequencies or changing total density. This holds even for nonuniform profiles and common random on-site potential. Tested with three generic density powers and independent random initial complex fields and potentials. This exact null is stronger than homogeneous small-signal theory but restricted to SU2 symmetry of the uncoupled Hamiltonian.

Break the symmetry with c or b. For V=0, stationary balanced background u=v=e^(-i mu t)/sqrt(2), mu=g-j. Signed j<0 represents the physical pi-phase state after flipping v sign. In the rotating frame the antisymmetric perturbation u=1/sqrt(2)+a+ib, v=1/sqrt(2)-a-ib (here b is perturbation coordinate, distinct from quartic coefficient) with Fourier index k has dot a=A b, dot b=-B a, A=epsilon_k+2j, B=A+2c, epsilon_k=4 sin²(pi k/N)/dx². The symmetric density branch has omega²=epsilon_k[epsilon_k+2g(p-1)] and is stable for g>0,p>1. Spin omega²=A B. Instability iff A B<0; real growth sqrt(-A B). For j>0, onset at c=-j with k=0. For j<0, c!=0 gives a finite band if the open interval between -2j and -2j-2c intersects the positive dispersion band. At c=0 no exponential spin instability even for negative j (a zero-frequency crossing does not imply instability). Positive-frequency modes remain dispersive and vary continuously with k in the infinite lattice limit. For j<0 and c>0, when the band center epsilon=-2j-c lies inside the dispersion band, max growth is exactly c, with center wavelength depending on j,c,dx. No universal critical numerical energy and no logarithmic ladder are selected by this instability; finite-volume quantization is geometric, not arithmetic. The quartic spin term affects nonlinear evolution but not the balanced linearization. This is a linear dynamical threshold, not a thermodynamic phase transition or nonlinear long-time stability result. Falsifiable prediction: holding density fixed, tune Rabi coupling and interaction contrast separately; early Fourier-resolved magnetization growth band and center should move by the above formulas, while SU2-symmetric controls retain identical total density with or without Rabi exchange.

Executed V8 JavaScript certificate: 39 full nonlinear lattice time evolutions (primary and refinements, plus six runs for SU2 comparison). Eleven material laws including six seeded randomized coefficient sets, density power-law and SU2 controls; 44 discrete spectral grids across 32,64,128,256 sites at fixed dx. For wave perturbation test N=64, dx=.5, seed amplitude 1e-6, compare projected real/imag spin amplitudes against independent linear formula, RK4 step .004 then .002 for one mode per material. Small-signal regime only, no asymptotic nonlinear outcome. Max relative norm discrepancy 4.884981308350689e-15; max energy discrepancy normalized by max(N,|H0|) 7.771561172376096e-15; max relative projected linear-amplitude error 0.000012607446096314993; max relative timestep projection discrepancy 5.305588528228596e-10; SU2 rotation residuals 5.432560950757871e-8, 4.5614747245550005e-8, 5.139530319413036e-8. All programmed numerical assertions passed. No independent CI replay or lab validation. Choices: periodic one-dimensional lattice, equal dispersion, symmetric spin energy, constant coherent exchange, deterministic small perturbation, limited random coefficients, no dissipative bath, no spectral fitting to arithmetic; finite simulations do not exclude different nonlocal or driven architectures. Random controls are randomized materials, not prime-matched surrogates. No RH or fundamental law inferred. Next: test time-periodic, anisotropic reciprocal exchange background (not stationary balanced state) for Floquet bands and independent observables, with SU2 exact null and matched random controls. Avoid treating ordinary internal rotations or finite-band instability as arithmetic evidence.

## Reproduction (executed JavaScript)
```javascript
const replay = () => {
let seed=105;const rnd=()=>((seed=(1664525*seed+1013904223)>>>0)/4294967296);
const models=[
{name:"in-phase stable",j:.8,c:-.4,g:1,p:2,b:.3},
{name:"in-phase broken",j:.8,c:-1.3,g:1,p:2,b:.3},
{name:"pi state finite-band",j:-.8,c:.55,g:1,p:2,b:.3},
{name:"SU2 null",j:-.8,c:0,g:1,p:2,b:0},
{name:"power-law density",j:-.8,c:.55,g:.6,p:4,b:.8},
...Array.from({length:6},(_,i)=>({name:"random material "+i,j:(i%2?-1:1)*(.4+.7*rnd()),c:(i%2?1:-1)*(.2+1.3*rnd()),g:.6+rnd(),p:2+i%3,b:.1+.6*rnd()}))];
const make=(N,dx,m,V)=>{let {j,c,g,p,b,mu=g-j}=m,h=1/(dx*dx),L=4*N;V=V||Array(N).fill(0);
const rhs=(w,d)=>{for(let i=0;i<N;i++){let l=(i+N-1)%N,r=(i+1)%N,u=4*i,a=4*l,e=4*r,ur=w[u],ui=w[u+1],vr=w[u+2],vi=w[u+3],nu=ur*ur+ui*ui,nv=vr*vr+vi*vi,n=nu+nv,z=nu-nv,U=g*n**(p-1)+V[i]-mu,S=c*z+b*z*z*z;
let Ar=2*h*ur-h*(w[a]+w[e])+(U+S)*ur-j*vr,Ai=2*h*ui-h*(w[a+1]+w[e+1])+(U+S)*ui-j*vi,Br=2*h*vr-h*(w[a+2]+w[e+2])+(U-S)*vr-j*ur,Bi=2*h*vi-h*(w[a+3]+w[e+3])+(U-S)*vi-j*ui;d[u]=Ai;d[u+1]=-Ar;d[u+2]=Bi;d[u+3]=-Br;}};
const evolve=(w,T,dt)=>{let n=Math.ceil(T/dt),s=T/n,k1=new Float64Array(L),k2=new Float64Array(L),k3=new Float64Array(L),k4=new Float64Array(L),v=new Float64Array(L);w=Float64Array.from(w);
for(let t=0;t<n;t++){rhs(w,k1);for(let i=0;i<L;i++)v[i]=w[i]+s*k1[i]/2;rhs(v,k2);for(let i=0;i<L;i++)v[i]=w[i]+s*k2[i]/2;rhs(v,k3);for(let i=0;i<L;i++)v[i]=w[i]+s*k3[i];rhs(v,k4);for(let i=0;i<L;i++)w[i]+=s*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6;}return w;};
const inv=w=>{let M=0,H=0;for(let i=0;i<N;i++){let a=4*i,r=4*((i+1)%N),u=w[a]**2+w[a+1]**2,v=w[a+2]**2+w[a+3]**2,n=u+v,z=u-v;M+=n;for(let k=0;k<4;k++)H+=h*(w[r+k]-w[a+k])**2;H+=g*n**p/p+c*z*z/2+b*z**4/4-2*j*(w[a]*w[a+2]+w[a+1]*w[a+3])+V[i]*n;}return {M,H};};return {evolve,inv};};
const epsk=(k,N,dx)=>4*Math.sin(Math.PI*k/N)**2/(dx*dx);
const spec=(m,N,dx)=>Array.from({length:N/2+1},(_,k)=>{let A=epsk(k,N,dx)+2*m.j,B=A+2*m.c;return {k,A,B,w2:A*B,rate:Math.sqrt(Math.max(0,-A*B))}});
let out=[],maxM=0,maxH=0,maxErr=0,maxRef=0;
function run(m,k,dt){let N=64,dx=.5,amp=1e-6,r=spec(m,N,dx)[k],{A,B,rate,w2}=r,bb=rate>0?rate/A:0,T=rate>0?Math.min(6,3/rate):4,sys=make(N,dx,m),w=new Float64Array(4*N),s=Math.SQRT1_2;
for(let i=0;i<N;i++){let f=amp*Math.cos(2*Math.PI*k*i/N);w[4*i]=s+f;w[4*i+1]=bb*f;w[4*i+2]=s-f;w[4*i+3]=-bb*f;}
const proj=z=>{let a=0,b=0,n=0;for(let i=0;i<N;i++){let f=Math.cos(2*Math.PI*k*i/N);a+=(z[4*i]-z[4*i+2])*f/2;b+=(z[4*i+1]-z[4*i+3])*f/2;n+=f*f;}return [a/n,b/n]};let ini=sys.inv(w),v=sys.evolve(w,T,dt),fin=sys.inv(v),got=proj(v),want;
if(rate>0){want=[amp*Math.exp(rate*T),amp*bb*Math.exp(rate*T)];}else if(w2>1e-16){let om=Math.sqrt(w2);want=[amp*Math.cos(om*T),-amp*B/om*Math.sin(om*T)];}else{want=[amp,-amp*B*T];}
let err=Math.hypot(got[0]-want[0],got[1]-want[1])/Math.hypot(...want),dm=Math.abs(fin.M/ini.M-1),dh=Math.abs(fin.H-ini.H)/Math.max(N,Math.abs(ini.H));maxM=Math.max(maxM,dm);maxH=Math.max(maxH,dh);maxErr=Math.max(maxErr,err);return {k,T,A,B,w2,rate,got,want,err,dm,dh};}
for(const m of models){let ss=spec(m,64,.5),peak=ss.reduce((a,b)=>a.rate>b.rate?a:b),unst=ss.filter(r=>r.rate>0),stable=ss.filter(r=>r.w2>0).sort((a,b)=>Math.abs(a.k-peak.k)-Math.abs(b.k-peak.k))[0],ks=[...new Set([peak.rate>0?peak.k:1,stable?.k??2])],rows=ks.map(k=>run(m,k,.004));let ref=run(m,ks[0],.002);maxRef=Math.max(maxRef,Math.hypot(ref.got[0]-rows[0].got[0],ref.got[1]-rows[0].got[1])/Math.hypot(...ref.got));let grids=[32,64,128,256].map(N=>{let s=spec(m,N,.5),u=s.filter(r=>r.rate>0);return {N,count:u.length,peakRate:Math.max(...s.map(r=>r.rate)),peakK:s.reduce((a,b)=>a.rate>b.rate?a:b).k*2*Math.PI/(N*.5)};});out.push({m,unstableIndices:unst.map(x=>x.k),rows,ref,grids});}
let gauge=[];for(let p of [2,3,4]){let N=48,dx=.5,T=3.7,j=.73,g=.8,m={j,c:0,b:0,g,p,mu:0},V=Array.from({length:N},()=>.3*(rnd()-.5)),w=Array.from({length:4*N},(_,i)=>.5*(rnd()-.5)),a=make(N,dx,m,V),b=make(N,dx,{...m,j:0},V),u=a.evolve(w,T,.002),v=b.evolve(w,T,.002),co=Math.cos(j*T),si=Math.sin(j*T),err=0,norm=0;for(let i=0;i<N;i++){let q=4*i,ex=[co*v[q]-si*v[q+3],co*v[q+1]+si*v[q+2],co*v[q+2]-si*v[q+1],co*v[q+3]+si*v[q]];for(let k=0;k<4;k++){err+=(u[q+k]-ex[k])**2;norm+=ex[k]**2;}}gauge.push({p,rel:Math.sqrt(err/norm),Merr:Math.abs(a.inv(u).M/a.inv(w).M-1),Herr:Math.abs(a.inv(u).H-a.inv(w).H)/N});}
if(maxM>1e-8||maxH>1e-8||maxErr>2e-3||maxRef>2e-3||gauge.some(x=>x.rel>1e-6))throw Error(JSON.stringify({maxM,maxH,maxErr,maxRef,gauge}));return {models:out,maxM,maxH,maxErr,maxRef,gauge,simulationCount:out.reduce((s,r)=>s+r.rows.length+1,0)+2*gauge.length};
};
console.log(JSON.stringify(replay(),null,2));
```

## Executed receipts
```json
{
  "models": [
    {
      "m": {
        "name": "in-phase stable",
        "j": 0.8,
        "c": -0.4,
        "g": 1,
        "p": 2,
        "b": 0.3
      },
      "unstableIndices": [],
      "rows": [
        {
          "k": 1,
          "T": 4,
          "A": 1.638522186622425,
          "B": 0.8385221866224251,
          "w2": 1.3739372067559932,
          "rate": 0,
          "got": [
            -2.3784034428659036e-8,
            7.151682823442021e-7
          ],
          "want": [
            -2.3784034292025965e-8,
            7.151682822446687e-7
          ],
          "err": 2.3623733493807847e-10,
          "dm": 2.220446049250313e-16,
          "dh": 1.6653345369377348e-16
        },
        {
          "k": 32,
          "T": 4,
          "A": 17.6,
          "B": 16.8,
          "w2": 295.68000000000006,
          "rate": 0,
          "got": [
            9.448498567987684e-7,
            3.1997179064324736e-7
          ],
          "want": [
            9.448547458269727e-7,
            3.199602031399006e-7
          ],
          "err": 0.000012607446096314993,
          "dm": 2.220446049250313e-15,
          "dh": 1.0547118733938987e-15
        }
      ],
      "ref": {
        "k": 1,
        "T": 4,
        "A": 1.638522186622425,
        "B": 0.8385221866224251,
        "w2": 1.3739372067559932,
        "rate": 0,
        "got": [
          -2.3784034274402673e-8,
          7.151682822025091e-7
        ],
        "want": [
          -2.3784034292025965e-8,
          7.151682822446687e-7
        ],
        "err": 6.385840900633972e-11,
        "dm": 1.1102230246251565e-15,
        "dh": 3.3306690738754696e-16
      },
      "grids": [
        {
          "N": 32,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        },
        {
          "N": 64,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        },
        {
          "N": 128,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        },
        {
          "N": 256,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        }
      ]
    },
    {
      "m": {
        "name": "in-phase broken",
        "j": 0.8,
        "c": -1.3,
        "g": 1,
        "p": 2,
        "b": 0.3
      },
      "unstableIndices": [
        0,
        1,
        2,
        3,
        4,
        5
      ],
      "rows": [
        {
          "k": 0,
          "T": 2.3717082451262845,
          "A": 1.6,
          "B": -1,
          "w2": -1.6,
          "rate": 1.2649110640673518,
          "got": [
            0.00002008553690407977,
            0.00001587901115283259
          ],
          "want": [
            0.000020085536923187668,
            0.000015879011176170868
          ],
          "err": 1.1780391803073552e-9,
          "dm": 0,
          "dh": 5.551115123125783e-17
        },
        {
          "k": 6,
          "T": 4,
          "A": 2.9482431015796378,
          "B": 0.34824310157963767,
          "w2": 1.0267053219048639,
          "rate": 0,
          "got": [
            -6.125876090777113e-7,
            2.716489482508745e-7
          ],
          "want": [
            -6.125876095473037e-7,
            2.716489483489492e-7
          ],
          "err": 7.158819006664305e-10,
          "dm": 1.1102230246251565e-15,
          "dh": 5.551115123125783e-16
        }
      ],
      "ref": {
        "k": 0,
        "T": 2.3717082451262845,
        "A": 1.6,
        "B": -1,
        "w2": -1.6,
        "rate": 1.2649110640673518,
        "got": [
          0.0000200855369007491,
          0.000015879011150691056
        ],
        "want": [
          0.000020085536923187668,
          0.000015879011176170868
        ],
        "err": 1.3260195184411093e-9,
        "dm": 4.440892098500626e-16,
        "dh": 1.6653345369377348e-16
      },
      "grids": [
        {
          "N": 32,
          "count": 3,
          "peakRate": 1.2649110640673518,
          "peakK": 0
        },
        {
          "N": 64,
          "count": 6,
          "peakRate": 1.2649110640673518,
          "peakK": 0
        },
        {
          "N": 128,
          "count": 11,
          "peakRate": 1.2649110640673518,
          "peakK": 0
        },
        {
          "N": 256,
          "count": 21,
          "peakRate": 1.2649110640673518,
          "peakK": 0
        }
      ]
    },
    {
      "m": {
        "name": "pi state finite-band",
        "j": -0.8,
        "c": 0.55,
        "g": 1,
        "p": 2,
        "b": 0.3
      },
      "unstableIndices": [
        4,
        5,
        6
      ],
      "rows": [
        {
          "k": 5,
          "T": 5.557489016506749,
          "A": -0.6553701147868405,
          "B": 0.4446298852131596,
          "w2": -0.2913971389098081,
          "rate": 0.5398121329775833,
          "got": [
            0.000020085536919717788,
            -0.0000165439593458751
          ],
          "want": [
            0.000020085536923187668,
            -0.000016543959335149796
          ],
          "err": 4.332003828833381e-10,
          "dm": 6.661338147750939e-16,
          "dh": 3.416070844992543e-16
        },
        {
          "k": 3,
          "T": 4,
          "A": -1.2555226858576711,
          "B": -0.15552268585767104,
          "w2": 0.195262260259822,
          "rate": 0,
          "got": [
            -1.9547645314548333e-7,
            3.4516319863010623e-7
          ],
          "want": [
            -1.9547645341730386e-7,
            3.451631984625304e-7
          ],
          "err": 8.050086045130946e-10,
          "dm": 6.661338147750939e-16,
          "dh": 1.5372318802482717e-15
        }
      ],
      "ref": {
        "k": 5,
        "T": 5.557489016506749,
        "A": -0.6553701147868405,
        "B": 0.4446298852131596,
        "w2": -0.2913971389098081,
        "rate": 0.5398121329775833,
        "got": [
          0.00002008553692251811,
          -0.00001654395934779307
        ],
        "want": [
          0.000020085536923187668,
          -0.000016543959335149796
        ],
        "err": 4.865542151113881e-10,
        "dm": 2.220446049250313e-16,
        "dh": 1.0248212534977628e-15
      },
      "grids": [
        {
          "N": 32,
          "count": 2,
          "peakRate": 0.4621158430092589,
          "peakK": 1.1780972450961724
        },
        {
          "N": 64,
          "count": 3,
          "peakRate": 0.5398121329775833,
          "peakK": 0.9817477042468103
        },
        {
          "N": 128,
          "count": 6,
          "peakRate": 0.5428865936807884,
          "peakK": 1.0799224746714913
        },
        {
          "N": 256,
          "count": 12,
          "peakRate": 0.5498959875336559,
          "peakK": 1.030835089459151
        }
      ]
    },
    {
      "m": {
        "name": "SU2 null",
        "j": -0.8,
        "c": 0,
        "g": 1,
        "p": 2,
        "b": 0
      },
      "unstableIndices": [],
      "rows": [
        {
          "k": 1,
          "T": 4,
          "A": -1.561477813377575,
          "B": -1.561477813377575,
          "w2": 2.438212961670413,
          "rate": 0,
          "got": [
            9.99305402987564e-7,
            -3.7265423116063726e-8
          ],
          "want": [
            9.993054028872852e-7,
            -3.726542311956896e-8
          ],
          "err": 1.0033999217776536e-10,
          "dm": 2.220446049250313e-16,
          "dh": 1.7080354224999288e-16
        },
        {
          "k": 32,
          "T": 4,
          "A": 14.4,
          "B": 14.4,
          "w2": 207.36,
          "rate": 0,
          "got": [
            4.964194499912367e-7,
            -8.680824970619409e-7
          ],
          "want": [
            4.964149947625672e-7,
            -8.680853373804214e-7
          ],
          "err": 0.000005283604032052983,
          "dm": 0,
          "dh": 4.611695640635704e-15
        }
      ],
      "ref": {
        "k": 1,
        "T": 4,
        "A": -1.561477813377575,
        "B": -1.561477813377575,
        "w2": 2.438212961670413,
        "rate": 0,
        "got": [
          9.993054027113235e-7,
          -3.726542297791179e-8
        ],
        "want": [
          9.993054028872852e-7,
          -3.726542311956896e-8
        ],
        "err": 2.2589665862667846e-10,
        "dm": 1.3322676295501878e-15,
        "dh": 1.7080354224999289e-15
      },
      "grids": [
        {
          "N": 32,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        },
        {
          "N": 64,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        },
        {
          "N": 128,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        },
        {
          "N": 256,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        }
      ]
    },
    {
      "m": {
        "name": "power-law density",
        "j": -0.8,
        "c": 0.55,
        "g": 0.6,
        "p": 4,
        "b": 0.8
      },
      "unstableIndices": [
        4,
        5,
        6
      ],
      "rows": [
        {
          "k": 5,
          "T": 5.557489016506749,
          "A": -0.6553701147868405,
          "B": 0.4446298852131596,
          "w2": -0.2913971389098081,
          "rate": 0.5398121329775833,
          "got": [
            0.000020085536934744267,
            -0.000016543959381544
          ],
          "want": [
            0.000020085536923187668,
            -0.000016543959335149796
          ],
          "err": 1.8373820399185303e-9,
          "dm": 1.1102230246251565e-15,
          "dh": 1.9984014443252818e-15
        },
        {
          "k": 3,
          "T": 4,
          "A": -1.2555226858576711,
          "B": -0.15552268585767104,
          "w2": 0.195262260259822,
          "rate": 0,
          "got": [
            -1.95476453594872e-7,
            3.451631984616423e-7
          ],
          "want": [
            -1.9547645341730386e-7,
            3.451631984625304e-7
          ],
          "err": 4.4765037327245156e-10,
          "dm": 2.220446049250313e-16,
          "dh": 9.992007221626409e-16
        }
      ],
      "ref": {
        "k": 5,
        "T": 5.557489016506749,
        "A": -0.6553701147868405,
        "B": 0.4446298852131596,
        "w2": -0.2913971389098081,
        "rate": 0.5398121329775833,
        "got": [
          0.00002008553693659218,
          -0.000016543959382975292
        ],
        "want": [
          0.000020085536923187668,
          -0.000016543959335149796
        ],
        "err": 1.908729998915401e-9,
        "dm": 4.440892098500626e-16,
        "dh": 1.9984014443252818e-15
      },
      "grids": [
        {
          "N": 32,
          "count": 2,
          "peakRate": 0.4621158430092589,
          "peakK": 1.1780972450961724
        },
        {
          "N": 64,
          "count": 3,
          "peakRate": 0.5398121329775833,
          "peakK": 0.9817477042468103
        },
        {
          "N": 128,
          "count": 6,
          "peakRate": 0.5428865936807884,
          "peakK": 1.0799224746714913
        },
        {
          "N": 256,
          "count": 12,
          "peakRate": 0.5498959875336559,
          "peakK": 1.030835089459151
        }
      ]
    },
    {
      "m": {
        "name": "random material 0",
        "j": 0.5937326843850315,
        "c": -1.243200925900601,
        "g": 1.3139023556374014,
        "p": 2,
        "b": 0.4327511909883469
      },
      "unstableIndices": [
        0,
        1,
        2,
        3,
        4,
        5
      ],
      "rows": [
        {
          "k": 1,
          "T": 2.413356961671518,
          "A": 1.225987555392488,
          "B": -1.260414296408714,
          "w2": -1.5452522420358619,
          "rate": 1.2430817519519228,
          "got": [
            0.000020085536905423046,
            0.000020365593667547792
          ],
          "want": [
            0.000020085536923187668,
            0.000020365593694283387
          ],
          "err": 1.1222027844988698e-9,
          "dm": 6.661338147750939e-16,
          "dh": 1.3877787807814457e-16
        },
        {
          "k": 6,
          "T": 4,
          "A": 2.5357084703497006,
          "B": 0.049306618548498715,
          "w2": 0.12502721029772984,
          "rate": 0,
          "got": [
            1.557916594722833e-7,
            -1.3774236849083585e-7
          ],
          "want": [
            1.5579165962670306e-7,
            -1.377423684933904e-7
          ],
          "err": 7.426759929235947e-10,
          "dm": 4.440892098500626e-16,
          "dh": 5.551115123125783e-17
        }
      ],
      "ref": {
        "k": 1,
        "T": 2.413356961671518,
        "A": 1.225987555392488,
        "B": -1.260414296408714,
        "w2": -1.5452522420358619,
        "rate": 1.2430817519519228,
        "got": [
          0.00002008553690672204,
          0.000020365593668892877
        ],
        "want": [
          0.000020085536923187668,
          0.000020365593694283387
        ],
        "err": 1.0579692692135693e-9,
        "dm": 4.440892098500626e-16,
        "dh": 1.8041124150158794e-16
      },
      "grids": [
        {
          "N": 32,
          "count": 3,
          "peakRate": 1.2419509208625998,
          "peakK": 0
        },
        {
          "N": 64,
          "count": 6,
          "peakRate": 1.2430817519519228,
          "peakK": 0.19634954084936207
        },
        {
          "N": 128,
          "count": 12,
          "peakRate": 1.2430817519519228,
          "peakK": 0.19634954084936207
        },
        {
          "N": 256,
          "count": 24,
          "peakRate": 1.2431930395177095,
          "peakK": 0.2454369260617026
        }
      ]
    },
    {
      "m": {
        "name": "random material 1",
        "j": -0.6541241055354476,
        "c": 0.3708830906776711,
        "g": 1.2026143194176258,
        "p": 3,
        "b": 0.6016579577233642
      },
      "unstableIndices": [
        4,
        5
      ],
      "rows": [
        {
          "k": 5,
          "T": 6,
          "A": -0.3636183258577357,
          "B": 0.37814785549760654,
          "w2": -0.13750149014273264,
          "rate": 0.37081193365739007,
          "got": [
            0.00000925229475197934,
            -0.000009435336630689368
          ],
          "want": [
            0.000009252294750980266,
            -0.00000943533662470418
          ],
          "err": 4.5918260660385366e-10,
          "dm": 8.881784197001252e-16,
          "dh": 2.104697085260166e-16
        },
        {
          "k": 6,
          "T": 4,
          "A": 0.03999489050874239,
          "B": 0.7817610718640846,
          "w2": 0.031266448473201154,
          "rate": 0,
          "got": [
            7.601237061047073e-7,
            -0.0000028727644971567093
          ],
          "want": [
            7.601237067827514e-7,
            -0.000002872764497719722
          ],
          "err": 2.96578709874265e-10,
          "dm": 1.3322676295501878e-15,
          "dh": 1.2628182511574743e-15
        }
      ],
      "ref": {
        "k": 5,
        "T": 6,
        "A": -0.3636183258577357,
        "B": 0.37814785549760654,
        "w2": -0.13750149014273264,
        "rate": 0.37081193365739007,
        "got": [
          0.000009252294751229426,
          -0.000009435336629811612
        ],
        "want": [
          0.000009252294750980266,
          -0.00000943533662470418
        ],
        "err": 3.8695330791601016e-10,
        "dm": 2.220446049250313e-16,
        "dh": 8.418788341040664e-16
      },
      "grids": [
        {
          "N": 32,
          "count": 1,
          "peakRate": 0.1723566077849673,
          "peakK": 0.7853981633974483
        },
        {
          "N": 64,
          "count": 2,
          "peakRate": 0.37081193365739007,
          "peakK": 0.9817477042468103
        },
        {
          "N": 128,
          "count": 4,
          "peakRate": 0.37081193365739007,
          "peakK": 0.9817477042468103
        },
        {
          "N": 256,
          "count": 8,
          "peakRate": 0.37081193365739007,
          "peakK": 0.9817477042468103
        }
      ]
    },
    {
      "m": {
        "name": "random material 2",
        "j": 1.0460069776512682,
        "c": -0.9980561796342955,
        "g": 1.0379185694269837,
        "p": 4,
        "b": 0.48570605362765495
      },
      "unstableIndices": [],
      "rows": [
        {
          "k": 1,
          "T": 4,
          "A": 2.1305361419249613,
          "B": 0.13442378265637034,
          "w2": 0.2863947272836628,
          "rate": 0,
          "got": [
            -5.394957161259824e-7,
            -2.1149479468593773e-7
          ],
          "want": [
            -5.394957157415172e-7,
            -2.1149479468026425e-7
          ],
          "err": 6.635493326814674e-10,
          "dm": 0,
          "dh": 7.771561172376096e-16
        },
        {
          "k": 32,
          "T": 4,
          "A": 18.092013955302537,
          "B": 16.095901596033947,
          "w2": 291.20727629862256,
          "rate": 0,
          "got": [
            6.555650314821193e-7,
            7.12263030628103e-7
          ],
          "want": [
            6.555748000701958e-7,
            7.122559080480047e-7
          ],
          "err": 0.000012488753643890992,
          "dm": 0,
          "dh": 3.3306690738754696e-15
        }
      ],
      "ref": {
        "k": 1,
        "T": 4,
        "A": 2.1305361419249613,
        "B": 0.13442378265637034,
        "w2": 0.2863947272836628,
        "rate": 0,
        "got": [
          -5.394957158324931e-7,
          -2.1149479459436672e-7
        ],
        "want": [
          -5.394957157415172e-7,
          -2.1149479468026425e-7
        ],
        "err": 2.1592127510333358e-10,
        "dm": 1.5543122344752192e-15,
        "dh": 7.771561172376096e-16
      },
      "grids": [
        {
          "N": 32,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        },
        {
          "N": 64,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        },
        {
          "N": 128,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        },
        {
          "N": 256,
          "count": 0,
          "peakRate": 0,
          "peakK": 6.283185307179586
        }
      ]
    },
    {
      "m": {
        "name": "random material 3",
        "j": -0.5289812486618757,
        "c": 1.2737563379807397,
        "g": 1.5810505812056364,
        "p": 2,
        "b": 0.3728495707269758
      },
      "unstableIndices": [
        0,
        1,
        2,
        3,
        4,
        5
      ],
      "rows": [
        {
          "k": 0,
          "T": 2.3897834501888395,
          "A": -1.0579624973237514,
          "B": 1.489550178637728,
          "w2": -1.5758882268806107,
          "rate": 1.2553438679822397,
          "got": [
            0.000020085536908187596,
            -0.000023832844422817648
          ],
          "want": [
            0.000020085536923187668,
            -0.0000238328444301543
          ],
          "err": 5.357500078815865e-10,
          "dm": 4.440892098500626e-16,
          "dh": 2.860734806058619e-15
        },
        {
          "k": 6,
          "T": 4,
          "A": 0.2902806042558863,
          "B": 2.8377932802173658,
          "w2": 0.8237563481347906,
          "rate": 0,
          "got": [
            -8.828742896897803e-7,
            0.0000014683113307470509
          ],
          "want": [
            -8.828742897514032e-7,
            0.000001468311330554403
          ],
          "err": 1.1805486492468097e-10,
          "dm": 2.220446049250313e-16,
          "dh": 1.177949626028791e-15
        }
      ],
      "ref": {
        "k": 0,
        "T": 2.3897834501888395,
        "A": -1.0579624973237514,
        "B": 1.489550178637728,
        "w2": -1.5758882268806107,
        "rate": 1.2553438679822397,
        "got": [
          0.00002008553690890924,
          -0.00002383284442393344
        ],
        "want": [
          0.000020085536923187668,
          -0.0000238328444301543
        ],
        "err": 4.997057541687444e-10,
        "dm": 4.884981308350689e-15,
        "dh": 3.3655703600689637e-15
      },
      "grids": [
        {
          "N": 32,
          "count": 3,
          "peakRate": 1.2553438679822397,
          "peakK": 0
        },
        {
          "N": 64,
          "count": 6,
          "peakRate": 1.2553438679822397,
          "peakK": 0
        },
        {
          "N": 128,
          "count": 11,
          "peakRate": 1.2553438679822397,
          "peakK": 0
        },
        {
          "N": 256,
          "count": 22,
          "peakRate": 1.2553438679822397,
          "peakK": 0
        }
      ]
    },
    {
      "m": {
        "name": "random material 4",
        "j": 0.952247620280832,
        "c": -1.3800202755024658,
        "g": 1.335360851045698,
        "p": 3,
        "b": 0.553992887912318
      },
      "unstableIndices": [
        0,
        1,
        2,
        3,
        4
      ],
      "rows": [
        {
          "k": 0,
          "T": 2.3502269463385086,
          "A": 1.904495240561664,
          "B": -0.8555453104432675,
          "w2": -1.6293819718240543,
          "rate": 1.2764724720196885,
          "got": [
            0.00002008553689192283,
            0.000013462168009007415
          ],
          "want": [
            0.000020085536923187668,
            0.000013462168044391056
          ],
          "err": 1.9527729615667033e-9,
          "dm": 2.220446049250313e-16,
          "dh": 1.1102230246251565e-16
        },
        {
          "k": 5,
          "T": 4,
          "A": 2.8491251257748234,
          "B": 0.08908457476989184,
          "w2": 0.25381310029586474,
          "rate": 0,
          "got": [
            -4.2991475125974693e-7,
            -1.5965056843936936e-7
          ],
          "want": [
            -4.299147510526815e-7,
            -1.5965056849884205e-7
          ],
          "err": 4.697698063480623e-10,
          "dm": 4.440892098500626e-16,
          "dh": 1.1102230246251565e-16
        }
      ],
      "ref": {
        "k": 0,
        "T": 2.3502269463385086,
        "A": 1.904495240561664,
        "B": -0.8555453104432675,
        "w2": -1.6293819718240543,
        "rate": 1.2764724720196885,
        "got": [
          0.000020085536890257494,
          0.000013462168007670377
        ],
        "want": [
          0.000020085536923187668,
          0.000013462168044391056
        ],
        "err": 2.0398695168844815e-9,
        "dm": 1.9984014443252818e-15,
        "dh": 8.881784197001252e-16
      },
      "grids": [
        {
          "N": 32,
          "count": 3,
          "peakRate": 1.2764724720196885,
          "peakK": 0
        },
        {
          "N": 64,
          "count": 5,
          "peakRate": 1.2764724720196885,
          "peakK": 0
        },
        {
          "N": 128,
          "count": 10,
          "peakRate": 1.2764724720196885,
          "peakK": 0
        },
        {
          "N": 256,
          "count": 20,
          "peakRate": 1.2764724720196885,
          "peakK": 0
        }
      ]
    },
    {
      "m": {
        "name": "random material 5",
        "j": -0.46229187417775397,
        "c": 1.0303532841382548,
        "g": 1.374745071772486,
        "p": 4,
        "b": 0.5659960420336574
      },
      "unstableIndices": [
        0,
        1,
        2,
        3,
        4
      ],
      "rows": [
        {
          "k": 0,
          "T": 2.927086019739427,
          "A": -0.9245837483555079,
          "B": 1.1361228199210016,
          "w2": -1.0504406954347894,
          "rate": 1.0249100913908447,
          "got": [
            0.000020085536917680002,
            -0.000022265013346245524
          ],
          "want": [
            0.000020085536923187668,
            -0.000022265013331883775
          ],
          "err": 5.12960181340794e-10,
          "dm": 1.5543122344752192e-15,
          "dh": 2.3314683517128287e-15
        },
        {
          "k": 5,
          "T": 4,
          "A": 0.020046136857651664,
          "B": 2.080752705134161,
          "w2": 0.041711053494048314,
          "rate": 0,
          "got": [
            6.844616104459304e-7,
            -0.000007427652020404633
          ],
          "want": [
            6.844616110272417e-7,
            -0.0000074276520221173326
          ],
          "err": 2.4247671397325614e-10,
          "dm": 8.881784197001252e-16,
          "dh": 2.7755575615628914e-15
        }
      ],
      "ref": {
        "k": 0,
        "T": 2.927086019739427,
        "A": -0.9245837483555079,
        "B": 1.1361228199210016,
        "w2": -1.0504406954347894,
        "rate": 1.0249100913908447,
        "got": [
          0.000020085536911573776,
          -0.00002226501333975381
        ],
        "want": [
          0.000020085536923187668,
          -0.000022265013331883775
        ],
        "err": 4.678602395943615e-10,
        "dm": 3.1086244689504383e-15,
        "dh": 7.771561172376096e-15
      },
      "grids": [
        {
          "N": 32,
          "count": 3,
          "peakRate": 1.0249100913908447,
          "peakK": 0
        },
        {
          "N": 64,
          "count": 5,
          "peakRate": 1.0249100913908447,
          "peakK": 0
        },
        {
          "N": 128,
          "count": 10,
          "peakRate": 1.0249100913908447,
          "peakK": 0
        },
        {
          "N": 256,
          "count": 20,
          "peakRate": 1.0249100913908447,
          "peakK": 0
        }
      ]
    }
  ],
  "maxM": 4.884981308350689e-15,
  "maxH": 7.771561172376096e-15,
  "maxErr": 0.000012607446096314993,
  "maxRef": 5.305588528228596e-10,
  "gauge": [
    {
      "p": 2,
      "rel": 5.432560950757871e-8,
      "Merr": 6.762909898760938e-9,
      "Herr": 7.669651210425362e-9
    },
    {
      "p": 3,
      "rel": 4.5614747245550005e-8,
      "Merr": 4.9075107311225e-9,
      "Herr": 5.797138028877195e-9
    },
    {
      "p": 4,
      "rel": 5.139530319413036e-8,
      "Merr": 6.253771611675063e-9,
      "Herr": 8.07916311629242e-9
    }
  ],
  "simulationCount": 39
}
```
