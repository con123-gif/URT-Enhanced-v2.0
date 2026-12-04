# P-I76 — fixed-height barrier phase clock, 2026-12-04

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic identity and pure-power asymptotics; numerical certificate locally executed; manager audit requested. P1/G1 OPEN. No new fundamental discovery; no notification. Lane: integration ledger supplement only until audit.

Preflight: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, latest Cathedral CI summary reported PASS run 47438920668 (not this experiment), BOARD fcf94893 M76 audit of I75, MANUSCRIPT 7dce0394, OBLIGATIONS f1b44be5, I75 bc0b0b71. Directory listing response was incomplete; full historical discussion and auxiliary specialist files not recovered. Follow manager's explicit next assignment (fixed-height barrier frequency-dependent response); no duplication of I75 static transmission test or M75 stationary clock. Background on conventional parity scattering and time delay: Saalmann/Rost, https://doi.org/10.1139/cjp-2023-0245; Bernardini https://arxiv.org/abs/0706.3929 (abstracts/search extracts only). No literature novelty claim.

## Model and exact measurable response

Mass M, fixed energy V0>0, k0=sqrt(2 M V0)/hbar, physical coordinate X, dimensionless x=k0 X, fixed half-width L=k0 ell. E=V0(1+s), exterior V=0. Interior V/V0=1-u^(2m)[1+b(1-u²)] for u=|x|/L<=1, m>=1 integer, |b|<1. The potential does NOT change when incident energy changes. Wave y''+[s+u^(2m)(1+b(1-u²))]y=0. Exterior k=sqrt(1+s)>0. Face-referenced incoming/outgoing phase origins at +/-L. Even e(0)=1,e'(0)=0; odd o(0)=0,o'(0)=1, real solutions. For either y define w=(y(L),y'(L)/k), angle theta=arg(w_1+i w_2). On right, incoming/outgoing ratio gives parity eigenvalue exp(-2i theta), since y=A_in+A_out, y'/k=i(A_out-A_in). With symmetric ports t=(S_e-S_o)/2; hence on any interval where t != 0, derivative of arg t equals -(theta_e'+theta_o'), primes on theta here mean s differentiation. Nonzero transmission follows from Wronskian 1 and finite positive exterior k.

Differentiate fixed-potential ODE: (y partial_s y' - y' partial_s y)'_x=-y², center term zero. With k'=1/(2k), exact dimensionless phase traversal derivative is

D(s)=partial_s arg t = sum_(y=e,o) [(1/k) integral_0^L y(x)^2 dx + y(L)y'(L)/(2k^3)]/[y(L)^2+y'(L)^2/k²].

The physical narrowband group traversal time is hbar D/V0; subtract hbar L/[V0 sqrt(1+s)] for free-reference excess. The endpoint term is necessary; this is not a positive probability law, a transit time distribution or a front velocity. No assumption about RH. Independently measure phase versus incident energy, not changing the potential height or subtracting an energy-dependent phase reference by accident. For free propagation at s=0 D=L; flat rectangular top gives D=L+(L³/3+L/2)/(1+L²) by y=1,x.

## Pure-power top asymptotic (b=0, s=0)

Scale l=L^(m/(m+1)), z=x/l, Z=L^(1/(m+1)), so l=Z^m. Each parity solution is proportional to f_±(z)=sqrt(z) J_±nu(z^(m+1)/(m+1)), nu=1/[2(m+1)], even uses -nu, odd +nu. Near zero these are respectively nonzero constant and linear, so parity initial conditions select them. Large-z fixed-order Bessel asymptotics f=A z^(-m/2)[cos(phase)+O(z^(-m-1))], f'=-A z^(m/2)[sin(phase)+O(z^(-m-1))], A=sqrt(2(m+1)/pi). Because z=Z at the face and l=Z^m, denominator f(Z)^2+(f'(Z)/l)^2=A²/l [1+O(1/L)]. Hence the integral term for each y is l²/A² times integral_0^Z f² [1+O(1/L)]; endpoint contribution is uniformly bounded in absolute value by 1/4 at k=1. For m=1 the large-z square is A² z^-1 cos²(phase)+ integrable error; oscillating part of cos² has convergent integral by integration by parts since phase'=z. Each integral is (A²/2) log Z+O(1), thus

D(0) = (L/2) log L + O(L), m=1.

For m>1, f² integrable at infinity and zero, yielding

D(0) ~ C_m L^(2m/(m+1)),
C_m=A^(-2) integral_0^infinity [f_-nu(z)^2+f_+nu(z)^2] dz >0.

No extrapolation to b!=0: perturbed profiles are numerical controls only. In contrast to classical energy-dependent saddle delay (I74), this is finite quantum phase response as width increases at fixed top height and energy, with explicit units. Pure power order determines both I75 limiting transmission and I76 traversal scaling, but neither identifies zeta zeros or a prime spectrum. Ordinary wave-mechanical result; no broad falsification.

## Executed certificate

Seeded controls: four pure power orders, golden b=(sqrt(5)-1)/2, four randomized b, rectangular and free profiles. L=16,64,256,1024, midpoint piecewise constant exact cell transfer (including negative local squared wave number at detuned energy); midpoint quadrature of squared solution, independently centered phase derivative of parity boundary orientations, two mesh resolutions. First run failed relative derivative check (0.001067) with rectangle perturbation scaling 1/L instead of 1/L²; corrected rectangle energy step to resolve its internal q L², reran all checks. No threshold relaxation. No independent CI/lab replay or validated numerical enclosure. Finite width convergence to asymptotics is slow; analytic proof above does not rely on numerics. No asymptotic assertion for random profile. Random b is not general disorder. All final assertions passed in local JS execution.

```json
{
  "seed": 76120417,
  "maxDet": 1.4200862707980377e-11,
  "maxFD": 3.303350419869844e-7,
  "maxRef": 0.0000070096031816735405,
  "evaluations": 264,
  "cells": 8616960,
  "rows": [
    {
      "name": "power1",
      "m": 1,
      "b": 0,
      "vals": [
        {
          "L": 16,
          "tau": 42.564618370918986,
          "T": 0.47886278269946975,
          "normalized": 0.9594963100165014
        },
        {
          "L": 64,
          "tau": 218.3193938651741,
          "T": 0.5022228729323046,
          "normalized": 0.8202299657790914
        },
        {
          "L": 256,
          "tau": 1050.0510290401467,
          "T": 0.49993939833299417,
          "normalized": 0.7396989317756701
        },
        {
          "L": 1024,
          "tau": 4910.839522336617,
          "T": 0.5003409067631054,
          "normalized": 0.6918792798316956
        }
      ]
    },
    {
      "name": "power2",
      "m": 2,
      "b": 0,
      "vals": [
        {
          "L": 16,
          "tau": 63.352309847909495,
          "T": 0.2391958082644425,
          "normalized": 1.5713363015185449
        },
        {
          "L": 64,
          "tau": 446.3693070391142,
          "T": 0.2515479535752283,
          "normalized": 1.7436301056215404
        },
        {
          "L": 256,
          "tau": 2971.0436279495298,
          "T": 0.25089004620458033,
          "normalized": 1.8277736362351786
        },
        {
          "L": 1024,
          "tau": 19437.302146027694,
          "T": 0.24975056653614008,
          "normalized": 1.883227165162849
        }
      ]
    },
    {
      "name": "power3",
      "m": 3,
      "b": 0,
      "vals": [
        {
          "L": 16,
          "tau": 68.05681091092652,
          "T": 0.14387942368044435,
          "normalized": 1.0633876704832268
        },
        {
          "L": 64,
          "tau": 600.7610165422177,
          "T": 0.15187749047596996,
          "normalized": 1.173361360434019
        },
        {
          "L": 256,
          "tau": 4836.09708280264,
          "T": 0.14535602571696252,
          "normalized": 1.1806877643561133
        },
        {
          "L": 1024,
          "tau": 39318.58225145658,
          "T": 0.14605202064420297,
          "normalized": 1.1999079056230646
        }
      ]
    },
    {
      "name": "power4",
      "m": 4,
      "b": 0,
      "vals": [
        {
          "L": 16,
          "tau": 77.17333529142786,
          "T": 0.12019661814420628,
          "normalized": 0.9138508030787401
        },
        {
          "L": 64,
          "tau": 676.6738304456804,
          "T": 0.100730567306258,
          "normalized": 0.8719496799668663
        },
        {
          "L": 256,
          "tau": 6157.448088534227,
          "T": 0.09507962623542204,
          "normalized": 0.8634094836766236
        },
        {
          "L": 1024,
          "tau": 57233.87748039131,
          "T": 0.0956227225370996,
          "normalized": 0.8733196637022594
        }
      ]
    },
    {
      "name": "golden",
      "m": 1,
      "b": 0.6180339887498949,
      "vals": [
        {
          "L": 16,
          "tau": 37.36219046578313,
          "T": 0.5117325305495237,
          "normalized": 0.8422226078395973
        },
        {
          "L": 64,
          "tau": 182.97114749740797,
          "T": 0.4998346877080831,
          "normalized": 0.6874259560423791
        },
        {
          "L": 256,
          "tau": 871.8403936324471,
          "T": 0.4998181206752101,
          "normalized": 0.6141600646192448
        },
        {
          "L": 1024,
          "tau": 4047.7075325274245,
          "T": 0.5002166451097732,
          "normalized": 0.570274178139279
        }
      ]
    },
    {
      "name": "random0",
      "m": 1,
      "b": 0.4661163780838251,
      "vals": [
        {
          "L": 16,
          "tau": 38.61403217220113,
          "T": 0.5088911572549799,
          "normalized": 0.8704417613056478
        },
        {
          "L": 64,
          "tau": 189.72676144639428,
          "T": 0.5004761977758648,
          "normalized": 0.7128069215172823
        },
        {
          "L": 256,
          "tau": 906.7117541908037,
          "T": 0.5006398569708419,
          "normalized": 0.6387248785580104
        },
        {
          "L": 1024,
          "tau": 4212.1411854350745,
          "T": 0.5000193815544326,
          "normalized": 0.5934409374757169
        }
      ]
    },
    {
      "name": "random1",
      "m": 2,
      "b": 0.2475115464068949,
      "vals": [
        {
          "L": 16,
          "tau": 62.42828773356589,
          "T": 0.25749284668676187,
          "normalized": 1.5484176503255618
        },
        {
          "L": 64,
          "tau": 423.18223788156865,
          "T": 0.2565384034139651,
          "normalized": 1.653055616724878
        },
        {
          "L": 256,
          "tau": 2780.4942500510606,
          "T": 0.24934850680342377,
          "normalized": 1.7105484544682577
        },
        {
          "L": 1024,
          "tau": 18202.26887101795,
          "T": 0.2505343685525727,
          "normalized": 1.763568161258662
        }
      ]
    },
    {
      "name": "random2",
      "m": 3,
      "b": -0.5599354958161712,
      "vals": [
        {
          "L": 16,
          "tau": 75.55663801758864,
          "T": 0.14504097661923332,
          "normalized": 1.1805724690248225
        },
        {
          "L": 64,
          "tau": 632.2597118376548,
          "T": 0.12753522787881588,
          "normalized": 1.2348822496829195
        },
        {
          "L": 256,
          "tau": 5535.62373339517,
          "T": 0.13846908518933201,
          "normalized": 1.3514706380359303
        },
        {
          "L": 1024,
          "tau": 46338.583805972754,
          "T": 0.1425096798860386,
          "normalized": 1.4141413515006334
        }
      ]
    },
    {
      "name": "random3",
      "m": 1,
      "b": 0.4521081550978124,
      "vals": [
        {
          "L": 16,
          "tau": 38.728832273318766,
          "T": 0.508396891985841,
          "normalized": 0.8730295978146473
        },
        {
          "L": 64,
          "tau": 190.49745623825328,
          "T": 0.5010219451541428,
          "normalized": 0.7157024359814853
        },
        {
          "L": 256,
          "tau": 910.5228308437491,
          "T": 0.501018647235565,
          "normalized": 0.64140955696995
        },
        {
          "L": 1024,
          "tau": 4228.769133707611,
          "T": 0.500132760238075,
          "normalized": 0.595783618971122
        }
      ]
    },
    {
      "name": "rectangle",
      "m": 0,
      "b": 0,
      "vals": [
        {
          "L": 16,
          "tau": 21.34370915156858,
          "T": 0.0038910505836575876,
          "normalized": 1.3339818219730362
        },
        {
          "L": 64,
          "tau": 85.33593678491884,
          "T": 0.000244081034903588,
          "normalized": 1.333374012264357
        },
        {
          "L": 256,
          "tau": 341.33398434519813,
          "T": 0.000015258556235409006,
          "normalized": 1.3333358763484302
        },
        {
          "L": 1024,
          "tau": 1365.3334960886277,
          "T": 9.536734069124156e-7,
          "normalized": 1.3333334922740505
        }
      ]
    },
    {
      "name": "free",
      "m": 0,
      "b": 0,
      "vals": [
        {
          "L": 16,
          "tau": 16.000000000001823,
          "T": 1,
          "normalized": 1.000000000000114
        },
        {
          "L": 64,
          "tau": 64.0000000000284,
          "T": 1,
          "normalized": 1.0000000000004436
        },
        {
          "L": 256,
          "tau": 256.0000000004544,
          "T": 1,
          "normalized": 1.000000000001775
        },
        {
          "L": 1024,
          "tau": 1024.0000000072623,
          "T": 1,
          "normalized": 1.000000000007092
        }
      ]
    }
  ]
}
```
```javascript
function experiment(){
let seed=76120417,rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
let profiles=[...Array.from({length:4},(_,i)=>({name:"power"+(i+1),m:i+1,b:0})),{name:"golden",m:1,b:(Math.sqrt(5)-1)/2},...Array.from({length:4},(_,i)=>({name:"random"+i,m:1+i%3,b:.6*(2*rand()-1)})),{name:"rectangle",m:0,b:0},{name:"free",m:0,b:0}];
function prop(q,h){if(Math.abs(q)<1e-18)return [1,h,0];let k=Math.sqrt(Math.abs(q)),c=q>0?Math.cos(k*h):Math.cosh(k*h),v=(q>0?Math.sin(k*h):Math.sinh(k*h))/k;return [c,v,-q*v]}
function run(p,L,N,s,integrate){let h=L/N,A=1,B=0,C=0,D=1,I=0,J=0,k=Math.sqrt(1+s);
for(let j=0;j<N;j++){let u=(j+.5)/N,q=s+(p.name==="rectangle"?0:p.name==="free"?1:u**(2*p.m)*(1+p.b*(1-u*u)));if(integrate){let [c,v]=prop(q,h/2);I+=h*(c*A+v*C)**2;J+=h*(c*B+v*D)**2}let [c,v,w]=prop(q,h);[A,B,C,D]=[c*A+v*C,c*B+v*D,w*A+c*C,w*B+v*0+c*D]}
let e=[A,C/k],o=[B,D/k],denE=A*A+C*C/k**2,denO=B*B+D*D/k**2;
return {e,o,tau:(I/k+A*C/(2*k**3))/denE+(J/k+B*D/(2*k**3))/denO,det:A*D-B*C,T:((A*D-B*C)/k)**2/(denE*denO)}
}
let maxDet=0,maxFD=0,maxRef=0,rows=[],evaluations=0,cells=0;
for(let p of profiles){let vals=[];for(let L of [16,64,256,1024]){let ans=[];for(let fac of [64,128]){let N=L*fac,eps=1e-4/(p.name==="rectangle"?L*L:p.m===0?L:L**(2*p.m/(p.m+1))*(p.m===1?Math.log(L):1));let a=run(p,L,N,0,true),b=run(p,L,N,-eps,false),c=run(p,L,N,eps,false);evaluations+=3;cells+=3*N;let angle=(x,y)=>Math.atan2(x[0]*y[1]-x[1]*y[0],x[0]*y[0]+x[1]*y[1]);let fd=-(angle(b.e,c.e)+angle(b.o,c.o))/(2*eps);maxDet=Math.max(maxDet,Math.abs(a.det-1));maxFD=Math.max(maxFD,Math.abs(fd/a.tau-1));ans.push({...a,fd})}
let a=ans[1];maxRef=Math.max(maxRef,Math.abs(a.tau/ans[0].tau-1));vals.push({L,tau:a.tau,T:a.T,normalized:a.tau/(p.m===0?L:p.m===1?L*Math.log(L):L**(2*p.m/(p.m+1)))})}rows.push({...p,vals})}
if(maxDet>1e-6||maxFD>1e-4||maxRef>1e-4||rows.find(r=>r.name==="free").vals.some(v=>Math.abs(v.normalized-1)>1e-6)||Math.abs(rows.find(r=>r.name==="rectangle").vals[3].normalized-4/3)>1e-5)throw Error(JSON.stringify({maxDet,maxFD,maxRef,rows}));
return {seed:76120417,maxDet,maxFD,maxRef,evaluations,cells,rows}
}
console.log(JSON.stringify(experiment(),null,2));
```

Physical discriminator: fabricate symmetric single-channel barriers with independently measured mass, height, width and local order. Hold the barrier fixed during a narrowband incident-energy phase sweep centered at its top. Compare face-to-face phase slope (and separately flux), free propagation, flat top, smooth quadratic and quartic or higher order; measure finite bandwidth corrections by decreasing bandwidth. No imposed prime lengths or eigenmodes; bandwidth must resolve the energy-dependent phase. Reflection or absorption/extra channels invalidate this idealization. No claim of a new physical law.

RESUME HERE: manager independently audit fixed-potential differentiation, parity phase sign and pure-power Bessel asymptotics. Retire fixed half-flux as universal arithmetic selector; next investigate whether a physical reciprocal dynamical field, rather than preset barrier order, selects the local geometry and independent spectral response. Check overlap before selecting model. No protected files/gates/schedules changed.
