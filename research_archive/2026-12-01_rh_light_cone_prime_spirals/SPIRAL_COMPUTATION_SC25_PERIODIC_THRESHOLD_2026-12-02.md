# SC25 — Mean critical coupling fails under reciprocal radial contrast

2026-12-02. Independent RH physics lane only. Preflight AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c, BOARD.md 4111064a9d48a870bf6a8e93236e91cbd2284d9c, SC24 blob 639acb4f7e662bc60185eca0ebb3ebed4d1da777, main spiral blob b5cf0ec045a5b69b1d94193f72665477940b01a7 read. Searched board, spiral, critical, log-time and interaction notes for inverse-square/Hardy analogies. P-M5 already established uniform inverse-square wave instability, negative-mode inertia and supercritical shuffled controls; not new here. SC24 retired the two-loop architecture. Here the new specific question is whether spatially averaged subcritical coupling protects stability under zero-mean contrast, and what a quantum implementation would measure. Not a new claim about classic inverse-square anomaly (literature https://arxiv.org/abs/1309.1683 and https://arxiv.org/abs/0804.4643). Full prior transcripts and other Cathedral archives not recovered; separate project, no gate/queue/workflow modifications.

## Derivation and physical discriminator
Let r=a R, R in [1,exp(L)], Dirichlet ends. Independently specified static radial potential V=-(hbar²/(2ma²))g(log R)/R², bounded for a>0 and bounded g. Quantum Schr evolution is unitary, norm and energy conserved; negative eigenenergies are stable stationary modes, not exponential temporal instability. In a separate scalar wave realization u_tt=-A u in units a/c with A=-d²/dR²-g(log R)/R², negative eigenvalues mean unstable modes and the quadratic conserved energy is indefinite. No claim that the negative restoring potential is a passive positive-energy elastic material. With u=sqrt(R)f(x), x=log R, the exact form is Q=integral (|f'|²+[1/4-g(x)]|f|²) dx and norm integral exp(2x)|f|² dx. This is P-M5's transform extended to a variable coefficient.

Write g=1/4+mu+q(x), q real bounded, zero mean, nonconstant, periodic of period P. The lowest periodic eigenvalue lambda0 of B=-d²/dx²-q is strictly negative: constant trial has zero energy, but if ground energy were zero the constant trial would attain it and hence be an eigenfunction, forcing q=0 a.e. The positive periodic ground state w solves Bw=lambda0 w. For compact Dirichlet trial f=w v, integration by parts gives Q=integral w²(|v'|²+(lambda0-mu)|v|²). Thus mu<=lambda0 gives nonnegative form for every finite interval. For mu>lambda0, a sufficiently long supported smooth v gives Q<0, and disjoint translates give arbitrarily many negative directions as L grows. Hence the all-shell threshold is EXACTLY g_mean=1/4+lambda0 <1/4 for every such nontrivial periodic contrast. The usual 1/4 remains a sufficient bound on the pointwise maximum, not on the mean. This is a threshold for the physical operator, not zeta or prime energy. Negative modes of the finite quantum shell are below the chosen zero of potential at infinity; on the exterior half-line the bounded potential tends to zero and the essential spectrum starts at zero, so disjoint negative trials imply infinitely many negative bound levels accumulating at zero.

For a two-layer log cell q=+d and -d on equal intervals h, P=2h, zero-energy f''+(mu+q)f=0. With state (f,f'), transfer M(qeff,h) has entries [c,s;-qeff*s,c], where c=cos(sqrt(qeff)h), s=sin(sqrt(qeff)h)/sqrt(qeff), continued by hyperbolic functions for negative qeff. det=1. Half trace D(mu) of the full cell is computed directly. At mu=0, D=cos(sqrt(d)h)cosh(sqrt(d)h), strictly between -1 and 1 in the sampled range (sqrt(d)h<=.895). The phase per cell is theta=acos(D); f(2Nh)=M12 sin(N theta)/sin(theta) for f(0)=0, f'(0)=1. With h small enough as here, M12>0 and no zero on a single subcell more than once; the first-band phase gives floor(N theta/pi) negative eigenvalues away from equality. The rigorous finite counts below instead use direct Sturm zero counting of the exact subcell solution, independently of this phase formula; no asserted count identity beyond this regime. For the threshold, D=1 at periodic lambda0. Since -d<lambda0<0 and the next periodic eigenvalue is >=(pi/h)^2-d>0 by minmax for all sampled h,d, the unique root in [-d,0] is the desired threshold. Expand D=1-2mu h²-d²h⁴/6+O(mu²h⁴+ higher terms), or use analytic periodic perturbation: the leading shift is mu_c=-d² h²/12+O(d⁴ h⁶) as d h² ->0; evenness in d follows from translation by h. No fitted constants. In particular at fixed mean exactly 1/4, the density of negative modes per log-radius length is theta/(2 pi h), and small contrast gives d h/(sqrt(12) pi). A larger non-golden h produces more negative modes, not a special golden value.

Physical test: calibrate potential strength as a function of radius and mass (or wave restoring coefficient and speed), compare constant, alternating and shuffled profiles with identical logarithmic mean and histogram, sweep mean and radius range, count negative bound energies or wave exponential modes. Golden h is merely one dimensionless cell width, NOT a dynamical selection. Log-periodic material pattern is explicitly imposed; not a source of arithmetic spectrum. L=512 and 1024 are enormous radius dynamic ranges and not realistic fabrication. Smaller onset requires a separate feasible design, possible finite analog simulator; potential calibration, finite boundaries, damping and disorder restrict comparisons. Do not call this a fundamental physical law. Periodic mean shift is analytic; random counts are finite control samples only, not asymptotic disorder theorem. Power controls approximate smooth exponent profiles by piecewise constants with one refinement, no rigorous continuum error bound.

## Executed numerical certificate
V8 local JavaScript, exact subcell transfers and sign-counting via Sturm, positive rescaling; rerun with all cell-boundary zero-proximity guards. 12 threshold roots, 72 alternating/reversed finite-shell counts, 48 balanced shuffled controls, 4 numerical power controls and 2 analytic constant controls. All assertions completed. Max difference from noninteger predicted phase count 0.9507572458444358; minimum normalized boundary displacement 0.00004570659833648986. At d=.2,h=1 mean threshold 0.24666772418205474; at h=phi 0.2412921247519266; h=2 0.23673369784501724. At N=256,h=1 the alternating profile has 9 negative modes, uniform mean has zero, shuffled matched histogram mean 26.854166666666668, sample SD 1.7257694347287449, range 23–30. This is dispersion over 48 seeded permutations, not measurement uncertainty. The exact threshold theorem, not finite data, supports the scoped mean-coupling falsification.

~~~js
function experiment(){
 const phi=(1+Math.sqrt(5))/2,ds=[.05,.1,.2],hs=[.5,1,phi,2],Ns=[16,64,256];
 const mat=(q,h)=>{if(Math.abs(q)<1e-14)return [1,h,0,1];let k=Math.sqrt(Math.abs(q)),c=q>0?Math.cos(k*h):Math.cosh(k*h),s=(q>0?Math.sin(k*h):Math.sinh(k*h))/k;return [c,s,-q*s,c]};
 const mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
 const disc=(mu,d,h)=>{let m=mul(mat(mu-d,h),mat(mu+d,h));return (m[0]+m[3])/2};
 function root(f,a,b){let fa=f(a),fb=f(b);if(fa*fb>=0)throw Error("not bracketed");for(let i=0;i<55;i++){let m=(a+b)/2,v=f(m);if(v*fa>0){a=m;fa=v}else b=m}return (a+b)/2}
 let minBoundary=1;
 function nodes(qs,h){let f=0,v=1,c=0;for(const q of qs){let M=mat(q,h),g=M[0]*f+M[1]*v,w=M[2]*f+M[3]*v;if(q>0&&Math.sqrt(q)*h>=Math.PI)throw Error("cell too long");if(f*g<0)c++;let z=Math.hypot(g,w);f=g/z;v=w/z;minBoundary=Math.min(minBoundary,Math.abs(f));if(Math.abs(f)<1e-10)throw Error("near endpoint zero")}return c}
 let rows=[],maxCountError=0,seed=20261202;
 const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
 for(const d of ds)for(const h of hs){
  const mu0=root(mu=>disc(mu,d,h)-1,-d,0),D=disc(0,d,h),theta=Math.acos(D),leading=-d*d*h*h/12;
  if(!(mu0<0&&D<1&&D>-1))throw Error("threshold");
  const counts=Ns.map(N=>{const q=Array.from({length:2*N},(_,i)=>i%2?-d:d),n=nodes(q,h),rev=nodes(q.map(x=>-x),h),pred=N*theta/Math.PI;maxCountError=Math.max(maxCountError,Math.abs(n-pred),Math.abs(rev-pred));if(Math.abs(n-pred)>1.00001||Math.abs(rev-pred)>1.00001)throw Error("count");return {N,n,rev,pred}});
  rows.push({d,h,mu0,gcrit:.25+mu0,leading,relAsym:mu0/leading,D,theta,counts})
 }
 let q=Array.from({length:512},(_,i)=>i%2?-.2:.2),random=Array.from({length:48},()=>nodes(shuffle(q),1));
 let power=[];for(const p of [1.998,2,2.002]){let L=64,g=.25;for(const h of [.125,.0625]){if(p===2){power.push({p,h,n:0});continue}let a=Array.from({length:Math.round(L/h)},(_,i)=>g*Math.exp((2-p)*(i+.5)*h)-.25);power.push({p,h,n:nodes(a,h)})}}
 return {rows,maxCountError,minBoundary,random:{count:random.length,mean:random.reduce((s,x)=>s+x,0)/random.length,sd:Math.sqrt(random.reduce((s,x)=>s+(x-random.reduce((s,x)=>s+x,0)/random.length)**2,0)/(random.length-1)),min:Math.min(...random),max:Math.max(...random),values:random},power};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Receipt:
~~~json
{
  "rows": [
    {
      "d": 0.05,
      "h": 0.5,
      "mu0": -0.00005208326874644663,
      "gcrit": 0.24994791673125355,
      "leading": -0.000052083333333333343,
      "relAsym": 0.9999987599317751,
      "D": 0.9999739583430215,
      "theta": 0.007216892684150396,
      "counts": [
        {
          "N": 16,
          "n": 0,
          "rev": 0,
          "pred": 0.03675533262228071
        },
        {
          "N": 64,
          "n": 0,
          "rev": 0,
          "pred": 0.14702133048912283
        },
        {
          "N": 256,
          "n": 0,
          "rev": 0,
          "pred": 0.5880853219564913
        }
      ]
    },
    {
      "d": 0.05,
      "h": 1,
      "mu0": -0.000208329199903063,
      "gcrit": 0.24979167080009693,
      "leading": -0.00020833333333333337,
      "relAsym": 0.9999801595347022,
      "D": 0.99958333581349,
      "theta": 0.028868429973453666,
      "counts": [
        {
          "N": 16,
          "n": 0,
          "rev": 0,
          "pred": 0.1470257065464763
        },
        {
          "N": 64,
          "n": 0,
          "rev": 0,
          "pred": 0.5881028261859051
        },
        {
          "N": 256,
          "n": 2,
          "rev": 2,
          "pred": 2.3524113047436206
        }
      ]
    },
    {
      "d": 0.05,
      "h": 1.618033988749895,
      "mu0": -0.0005453495938502228,
      "gcrit": 0.24945465040614978,
      "leading": -0.0005454237476562282,
      "relAsym": 0.9998640436792052,
      "D": 0.9971442406947242,
      "theta": 0.0755925865173979,
      "counts": [
        {
          "N": 16,
          "n": 0,
          "rev": 0,
          "pred": 0.3849898817710604
        },
        {
          "N": 64,
          "n": 1,
          "rev": 1,
          "pred": 1.5399595270842417
        },
        {
          "N": 256,
          "n": 6,
          "rev": 6,
          "pred": 6.159838108336967
        }
      ]
    },
    {
      "d": 0.05,
      "h": 2,
      "mu0": -0.0008330689544863192,
      "gcrit": 0.24916693104551368,
      "leading": -0.0008333333333333335,
      "relAsym": 0.9996827453835828,
      "D": 0.9933339682454172,
      "theta": 0.1155287924664568,
      "counts": [
        {
          "N": 16,
          "n": 0,
          "rev": 0,
          "pred": 0.5883833084951782
        },
        {
          "N": 64,
          "n": 2,
          "rev": 2,
          "pred": 2.3535332339807127
        },
        {
          "N": 256,
          "n": 9,
          "rev": 9,
          "pred": 9.41413293592285
        }
      ]
    },
    {
      "d": 0.1,
      "h": 0.5,
      "mu0": -0.0002083322999445262,
      "gcrit": 0.24979166770005548,
      "leading": -0.00020833333333333337,
      "relAsym": 0.9999950397337256,
      "D": 0.9998958334883432,
      "theta": 0.014433871286021438,
      "counts": [
        {
          "N": 16,
          "n": 0,
          "rev": 0,
          "pred": 0.0735111028199195
        },
        {
          "N": 64,
          "n": 0,
          "rev": 0,
          "pred": 0.294044411279678
        },
        {
          "N": 256,
          "n": 1,
          "rev": 1,
          "pred": 1.176177645118712
        }
      ]
    },
    {
      "d": 0.1,
      "h": 1,
      "mu0": -0.0008332672064874303,
      "gcrit": 0.24916673279351256,
      "leading": -0.0008333333333333335,
      "relAsym": 0.9999206477849162,
      "D": 0.9983333730157395,
      "theta": 0.05774236107113743,
      "counts": [
        {
          "N": 16,
          "n": 0,
          "rev": 0,
          "pred": 0.2940794300885936
        },
        {
          "N": 64,
          "n": 1,
          "rev": 1,
          "pred": 1.1763177203543744
        },
        {
          "N": 256,
          "n": 4,
          "rev": 4,
          "pred": 4.705270881417498
        }
      ]
    },
    {
      "d": 0.1,
      "h": 1.618033988749895,
      "mu0": -0.00218050951707683,
      "gcrit": 0.24781949048292318,
      "leading": -0.002181694990624913,
      "relAsym": 0.9994566272768755,
      "D": 0.9885783609145683,
      "theta": 0.1512841555364016,
      "counts": [
        {
          "N": 16,
          "n": 0,
          "rev": 0,
          "pred": 0.7704838772832461
        },
        {
          "N": 64,
          "n": 3,
          "rev": 3,
          "pred": 3.0819355091329843
        },
        {
          "N": 256,
          "n": 12,
          "rev": 12,
          "pred": 12.327742036531937
        }
      ]
    },
    {
      "d": 0.1,
      "h": 2,
      "mu0": -0.0033291114731701594,
      "gcrit": 0.24667088852682983,
      "leading": -0.003333333333333334,
      "relAsym": 0.9987334419510476,
      "D": 0.9733434915162285,
      "theta": 0.2314121251885899,
      "counts": [
        {
          "N": 16,
          "n": 1,
          "rev": 1,
          "pred": 1.1785722756852668
        },
        {
          "N": 64,
          "n": 4,
          "rev": 4,
          "pred": 4.714289102741067
        },
        {
          "N": 256,
          "n": 18,
          "rev": 18,
          "pred": 18.85715641096427
        }
      ]
    },
    {
      "d": 0.2,
      "h": 0.5,
      "mu0": -0.000833316799612252,
      "gcrit": 0.24916668320038776,
      "leading": -0.0008333333333333335,
      "relAsym": 0.9999801595347022,
      "D": 0.99958333581349,
      "theta": 0.028868429973453666,
      "counts": [
        {
          "N": 16,
          "n": 0,
          "rev": 0,
          "pred": 0.1470257065464763
        },
        {
          "N": 64,
          "n": 0,
          "rev": 0,
          "pred": 0.5881028261859051
        },
        {
          "N": 256,
          "n": 2,
          "rev": 2,
          "pred": 2.3524113047436206
        }
      ]
    },
    {
      "d": 0.2,
      "h": 1,
      "mu0": -0.0033322758179452766,
      "gcrit": 0.24666772418205474,
      "leading": -0.003333333333333334,
      "relAsym": 0.9996827453835828,
      "D": 0.9933339682454172,
      "theta": 0.1155287924664568,
      "counts": [
        {
          "N": 16,
          "n": 0,
          "rev": 0,
          "pred": 0.5883833084951782
        },
        {
          "N": 64,
          "n": 2,
          "rev": 2,
          "pred": 2.3535332339807127
        },
        {
          "N": 256,
          "n": 9,
          "rev": 9,
          "pred": 9.41413293592285
        }
      ]
    },
    {
      "d": 0.2,
      "h": 1.618033988749895,
      "mu0": -0.008707875248073389,
      "gcrit": 0.2412921247519266,
      "leading": -0.008726779962499652,
      "relAsym": 0.9978337124910334,
      "D": 0.9543358118930745,
      "theta": 0.30336782817570723,
      "counts": [
        {
          "N": 16,
          "n": 1,
          "rev": 1,
          "pred": 1.5450396617349302
        },
        {
          "N": 64,
          "n": 6,
          "rev": 6,
          "pred": 6.180158646939721
        },
        {
          "N": 256,
          "n": 24,
          "rev": 24,
          "pred": 24.720634587758884
        }
      ]
    },
    {
      "d": 0.2,
      "h": 2,
      "mu0": -0.01326630215498277,
      "gcrit": 0.23673369784501724,
      "leading": -0.013333333333333336,
      "relAsym": 0.9949726616237076,
      "D": 0.8934958379925397,
      "theta": 0.46572586000669725,
      "counts": [
        {
          "N": 16,
          "n": 2,
          "rev": 2,
          "pred": 2.3719223278652772
        },
        {
          "N": 64,
          "n": 9,
          "rev": 9,
          "pred": 9.487689311461109
        },
        {
          "N": 256,
          "n": 37,
          "rev": 37,
          "pred": 37.950757245844436
        }
      ]
    }
  ],
  "maxCountError": 0.9507572458444358,
  "minBoundary": 0.00004570659833648986,
  "random": {
    "count": 48,
    "mean": 26.854166666666668,
    "sd": 1.7257694347287449,
    "min": 23,
    "max": 30,
    "values": [
      29,
      28,
      26,
      26,
      27,
      29,
      28,
      26,
      26,
      28,
      25,
      25,
      28,
      28,
      27,
      27,
      25,
      28,
      23,
      29,
      26,
      28,
      30,
      28,
      29,
      25,
      24,
      24,
      26,
      28,
      27,
      29,
      26,
      27,
      26,
      25,
      30,
      28,
      27,
      28,
      25,
      27,
      29,
      25,
      26,
      27,
      28,
      23
    ]
  },
  "power": [
    {
      "p": 1.998,
      "h": 0.125,
      "n": 2
    },
    {
      "p": 1.998,
      "h": 0.0625,
      "n": 2
    },
    {
      "p": 2,
      "h": 0.125,
      "n": 0
    },
    {
      "p": 2,
      "h": 0.0625,
      "n": 0
    },
    {
      "p": 2.002,
      "h": 0.125,
      "n": 0
    },
    {
      "p": 2.002,
      "h": 0.0625,
      "n": 0
    }
  ]
}
~~~

RESUME HERE / manager handoff: P-M5's uniform threshold does not extend to the logarithmic mean of a nonconstant periodic local potential. Exact ground-state transform identifies the replacement (periodic band minimum). Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent audit requested; P1 OPEN. This is a known class of spectral mechanisms and a model-specific discriminator, not a major new discovery, no user notification. Next move to a genuinely independently generated material pattern (not prescribed log-periodicity), or retire this route; no repeats of count sweeps. No CI or lab run claimed.
