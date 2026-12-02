# SC22 — Untagged weak-port scattering misses a macroscopic fraction of closed graph modes (2026-12-02)

Manager P-M17 handoff: weak-port response and residue vs length-weighted trace. Read root AGENTS (8db0201d), continuity protocol (61459cfd), BOARD (eb517b14), main SPIRAL_COMPUTATION (b5cf0ec0), SC21 (6840d596; file SPIRAL_COMPUTATION_SC21_LOCAL_TRACE_2026-12-02.md), and current user correction. SC21 path-tagged trace is not a physical single port. Here use a reciprocal untagged lead and no fixed phase shift. Earlier full transcripts and unrelated Cathedral queues not recovered. No old files, workflows, gates or schedules altered. P1 OPEN.

## Exact physical discriminator
Collapse each degree-two segment of SC21 into a single loop, lengths A,B, joined by a bridge C; dimensional lengths are ell times these numbers, k=omega ell/c. Equal internal wave impedances, positive wave energy, real continuity and Kirchhoff current matching. At left junction attach one semi-infinite lead of positive impedance ratio epsilon (both density and stiffness scaled by epsilon at unchanged speed). This is reciprocal, conservative and untagged. The lead outward coordinate x has incident exp(-ikx), reflected R exp(ikx); use exp(-i omega t). Normalize left vertex field to 1 away from exceptional frequencies. On a loop of length A the internal wave is cos(kx)+tan(kA/2)sin(kx); the summed outward derivative divided by k is 2 tan(kA/2). On right loop it is Y_R=2 tan(kB/2) times right vertex field. Bridge u=cos(kx)+d sin(kx), condition u'(C)/k=Y_R u(C), so d=(sin(kC)+Y_R cos(kC))/(cos(kC)-Y_R sin(kC)). Thus

Y(k)=2 tan(kA/2)+d,  R=(i epsilon-Y)/(i epsilon+Y)=(epsilon+iY)/(epsilon-iY).

Real k gives |R|=1 exactly, not absorption. For the closed graph, generic visible modes have Y=0. Differentiating the wave equation at fixed vertex field and integrating the Lagrange identity on all edges gives Y'=2 integral u² dx -Y/k; in particular Y'=2 integral u² dx>0 at visible roots. Direct derivative matches this identity away from poles. Phase-referenced delay d arg R/dk=2 epsilon Y'/(epsilon²+Y²), physical delay ell/c times that. At a simple root the weak-coupling half-width in k is epsilon/Y' to leading order (phase derivative Lorentzian); peak height 2Y'/epsilon. Product peak times half-width tends to 2; narrowing is controlled by local modal norm, not global mode multiplicity. Width measured here via Y=epsilon (phase pi/2), asymptotically equivalent to delay half-width, not asserted identical at finite loading. The physical derivative with respect to omega has units time. No arithmetic inputs.

## Exact dark modes and asymptotic bound
For each loop separately, u(x)=sin(2 pi m x/A) (or B), m>=1, with zero field elsewhere, is a closed eigenmode with zero values at junctions and canceling endpoint outward derivatives. It remains an exact bound mode on the graph-plus-lead, invisible to scattering from that lead, for every positive epsilon. Orthogonality follows by support and sine orthogonality. Counts of these linearly independent modes below K are floor(K A/(2 pi))+floor(K B/(2 pi)); coincident frequencies count multiplicity. Dirichlet/Neumann bracketing on finite intervals gives total closed eigenvalue count (A+B+C)K/pi+O(1) including multiplicity; cutting vertices changes only finitely many constraints. Therefore at least (A+B)/(2(A+B+C)) of the high-frequency mode count is invisible in this untagged one-lead measurement, even with arbitrarily good resolution and negligible losses. This is not a statement that every remaining mode is visible: accidental zeros and other degeneracy can add dark states. At compact loop frequencies the scattering coefficient is continued through removable singularities if needed; its response cannot contain the dark eigenvector's residue. In generic cases Y at dark k is nonzero; coincident visible root would contribute only its bright component. A global spectral trace does contain dark modes. A calibrated probe inside the loop with nonzero overlap can recover them. No phase scrambling can repair zero overlap without changing the coupling geometry; changing loop lengths moves the dark frequencies continuously. This separates an apparent missing arithmetic resonance from a true absence of a closed mode. It does not assert that arithmetic frequencies occur in this model, or that a continuum cusp has these dark loop modes.

## Executed test, controls and limitations
Local V8 execution: 12 positive-length configurations (golden, non-golden, two power-law lengths, eight seeded random geometries), 72 direct endpoint linear systems and 96 visible-root norm comparisons, three independent impedance ratios per root; two root scan spacings on 0<k<=100. Root counts are numerical sign-scan diagnostics, not certified exhaustive counts; analytic dark lower bound and Weyl law independent. The scalar visible determinant F used for scan comes from clearing cos factors in Y; candidate poles rejected by direct Y residual. No claims for coincident poles or exact multiple roots. Width test uses three coupling strengths; phase derivative finite difference compared at roots. Floating point errors are not rigorous intervals. No physical apparatus, no CI run, no novelty claim for standard quantum graph theory. All assertions in code executed successfully. Static reciprocal phase shifters not needed; phase-random controls replaced here by physical random length controls; arithmetic amplitude phase-scrambling not relevant to dark support theorem. Experimentally fabricate two loops joined by a bridge and a calibrated impedance-tunable lead; compare global multi-probe spectrum against reflection-phase delay, then place a probe inside a loop and check restoration of the missing lines, varying length independently. Finite attenuation, fabrication asymmetry and probe loading will broaden or lift exact dark states, so measure them independently. This is a model-specific decisive obstruction to equating one-port reflection spectrum with global trace, not a decisive falsification of RH as physical law.

Receipt:
```json
{
  "checks": 72,
  "maxDirect": 8.881784197001252e-16,
  "maxNorm": 1.690613587526858e-15,
  "maxDelay": 0.000005909806513049176,
  "maxWidthError": 0.0006082674745815364,
  "configs": [
    {
      "name": "golden",
      "A": 3.35,
      "B": 3.43606797749979,
      "C": 0.9,
      "visible": 136,
      "dark": 107,
      "total": 243,
      "weyl": 244.65514231188368,
      "darkFraction": 0.4403292181069959,
      "asymptoticDarkFraction": 0.4414525084454976,
      "widthMaxAtSmall": 0.00044828895311854744
    },
    {
      "name": "non-golden",
      "A": 3.35,
      "B": 3.41,
      "C": 0.9,
      "visible": 136,
      "dark": 107,
      "total": 243,
      "weyl": 243.82537281678367,
      "darkFraction": 0.4403292181069959,
      "asymptoticDarkFraction": 0.4412532637075718,
      "widthMaxAtSmall": 0.00043084707356666474
    },
    {
      "name": "power-half",
      "A": 3.35,
      "B": 3.1462643699419726,
      "C": 0.9,
      "visible": 132,
      "dark": 103,
      "total": 235,
      "weyl": 235.43040697814556,
      "darkFraction": 0.43829787234042555,
      "asymptoticDarkFraction": 0.43915847548273473,
      "widthMaxAtSmall": 0.00042287898048121164
    },
    {
      "name": "power-two",
      "A": 3.35,
      "B": 3.25,
      "C": 0.9,
      "visible": 132,
      "dark": 104,
      "total": 236,
      "weyl": 238.73241463784302,
      "darkFraction": 0.4406779661016949,
      "asymptoticDarkFraction": 0.44,
      "widthMaxAtSmall": 0.000415587942923068
    },
    {
      "name": "random-0",
      "A": 3.0281592053361237,
      "B": 3.173398056998849,
      "C": 0.949184781871736,
      "visible": 129,
      "dark": 98,
      "total": 227,
      "weyl": 227.6151886221084,
      "darkFraction": 0.43171806167400884,
      "asymptoticDarkFraction": 0.4336303298312422,
      "widthMaxAtSmall": 0.0004437125070037018
    },
    {
      "name": "random-1",
      "A": 3.469748574309051,
      "B": 3.7177877188660204,
      "C": 1.0299525633454323,
      "visible": 147,
      "dark": 114,
      "total": 261,
      "weyl": 261.57079426356097,
      "darkFraction": 0.4367816091954023,
      "asymptoticDarkFraction": 0.43733167264789324,
      "widthMaxAtSmall": 0.00046836971282893103
    },
    {
      "name": "random-2",
      "A": 3.448392334859818,
      "B": 3.7233184846118093,
      "C": 1.0690937669947744,
      "visible": 148,
      "dark": 113,
      "total": 261,
      "weyl": 262.31295699809806,
      "darkFraction": 0.4329501915708812,
      "asymptoticDarkFraction": 0.4351341391621814,
      "widthMaxAtSmall": 0.0004731084545528397
    },
    {
      "name": "random-3",
      "A": 2.228403387591243,
      "B": 3.6208662590943277,
      "C": 0.9528219725936651,
      "visible": 123,
      "dark": 92,
      "total": 215,
      "weyl": 216.517300914449,
      "darkFraction": 0.42790697674418604,
      "asymptoticDarkFraction": 0.42996110417764205,
      "widthMaxAtSmall": 0.0006082674745815364
    },
    {
      "name": "random-4",
      "A": 2.956964621786028,
      "B": 2.009214334189892,
      "C": 1.384701350145042,
      "visible": 123,
      "dark": 78,
      "total": 201,
      "weyl": 202.1547987408241,
      "darkFraction": 0.3880597014925373,
      "asymptoticDarkFraction": 0.39098351067878967,
      "widthMaxAtSmall": 0.00037333943429862515
    },
    {
      "name": "random-5",
      "A": 2.009261385537684,
      "B": 2.2798980590887368,
      "C": 1.3155762501060964,
      "visible": 110,
      "dark": 67,
      "total": 177,
      "weyl": 178.40427810805366,
      "darkFraction": 0.3785310734463277,
      "asymptoticDarkFraction": 0.38263708390901374,
      "widthMaxAtSmall": 0.0005323366689459208
    },
    {
      "name": "random-6",
      "A": 2.8664055704139173,
      "B": 2.2042291713878512,
      "C": 1.0134561235085129,
      "visible": 112,
      "dark": 80,
      "total": 192,
      "weyl": 193.66262708687563,
      "darkFraction": 0.4166666666666667,
      "asymptoticDarkFraction": 0.4167126078534637,
      "widthMaxAtSmall": 0.00032519794258412116
    },
    {
      "name": "random-7",
      "A": 2.6070934645831585,
      "B": 2.721271227579564,
      "C": 0.7848891276866198,
      "visible": 109,
      "dark": 84,
      "total": 193,
      "weyl": 194.59091276088677,
      "darkFraction": 0.43523316062176165,
      "asymptoticDarkFraction": 0.4358043072628413,
      "widthMaxAtSmall": 0.0004407314431073006
    }
  ]
}
```

Standalone executed source (save as .js and run with node):
```javascript
function experiment(){
 const pi=Math.PI,phi=(1+Math.sqrt(5))/2;let seed=20261202;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const configs=[["golden",3.35,2*phi-1+1.2,.9],["non-golden",3.35,3.41,.9],["power-half",3.35,Math.sqrt(2)+Math.sqrt(3),.9],["power-two",3.35,(2**2+3**2)/4,.9],...Array.from({length:8},(_,i)=>["random-"+i,2+2*rnd(),2+2*rnd(),.6+.8*rnd()])];
 function values(k,A,B,C){
  let l=Math.tan(k*A/2),r=2*Math.tan(k*B/2),s=Math.sin(k*C),c=Math.cos(k*C),den=c-r*s,num=s+r*c;
  let rp=B/(Math.cos(k*B/2)**2),yp=A/(Math.cos(k*A/2)**2)+(C*(1+r*r)+rp)/(den*den);
  return {Y:2*l+num/den,yp,den,r};
 }
 // Entire visible determinant, no tangent poles. All three nodal variables (left,right,bridge amplitude)
 function F(k,A,B,C){let a=k*A/2,b=k*B/2,t=k*C;return 2*Math.sin(a)*(Math.cos(b)*Math.cos(t)-2*Math.sin(b)*Math.sin(t))+Math.cos(a)*(Math.cos(b)*Math.sin(t)+2*Math.sin(b)*Math.cos(t));}
 function bisect(f,l,r){let a=f(l);for(let i=0;i<48;i++){let m=(l+r)/2,b=f(m);if(a*b<=0)r=m;else{l=m;a=b;}}return(l+r)/2;}
 function roots(A,B,C,K,step){let out=[],f=k=>F(k,A,B,C),l=1e-7,x=f(l);while(l<K){let r=Math.min(K,l+step),y=f(r);if(x*y<0){let k=bisect(f,l,r);if(Math.abs(values(k,A,B,C).Y)<1e-5)out.push(k);}l=r;x=y;}return out;}
 // Direct endpoint wave matching, separate from tan formulas: unknown sine coefficients
 function solve(M,b){M=M.map((r,i)=>[...r,b[i]]);let n=b.length;for(let i=0;i<n;i++){let j=i;for(let k=i+1;k<n;k++)if(Math.abs(M[k][i])>Math.abs(M[j][i]))j=k;[M[i],M[j]]=[M[j],M[i]];let d=M[i][i];if(Math.abs(d)<1e-13)throw Error("singular");for(let k=i;k<=n;k++)M[i][k]/=d;for(let j=0;j<n;j++)if(j!==i){let d=M[j][i];for(let k=i;k<=n;k++)M[j][k]-=d*M[i][k];}}return M.map(r=>r[n]);}
 function direct(k,A,B,C){let ca=Math.cos(k*A),sa=Math.sin(k*A),cb=Math.cos(k*B),sb=Math.sin(k*B),cc=Math.cos(k*C),sc=Math.sin(k*C);
 // left loop u=cos(kx)+a sin(kx), right loop v=V cos(kx)+b sin(kx), bridge w=cos(kx)+d sin(kx).
 let [a,V,b,d]=solve([[sa,0,0,0],[0,cb-1,sb,0],[0,-1,0,sc],[0,sb,b0(cb),-cc]],[1-ca,0,-cc,-sc]); // right outward derivative sum: V sinB+b(1-cosB)+sinC-d cosC=0
 function b0(x){return 1-x;}
 return {Y:a*(1-ca)+sa+d,a,V,b,d};
 }
 function norm(k,A,B,C,q){function seg(L,a,b){return (a*a+b*b)*L/2+(a*a-b*b)*Math.sin(2*k*L)/(4*k)+a*b*(1-Math.cos(2*k*L))/(2*k)}return seg(A,1,q.a)+seg(B,q.V,q.b)+seg(C,1,q.d);}
 function phase(k,A,B,C,e){let Y=values(k,A,B,C).Y;return 2*Math.atan2(Y,e);}
 function wrap(x){return Math.atan2(Math.sin(x),Math.cos(x));}
 let out=[],maxDirect=0,maxNorm=0,maxDelay=0,maxWidthError=0,checks=0;
 for(const [name,A,B,C] of configs){
 let K=100,rr=roots(A,B,C,K,.0025),r2=roots(A,B,C,K,.00125);
 if(rr.length!==r2.length||rr.some((x,i)=>Math.abs(x-r2[i])>1e-8))throw Error("root grid mismatch "+name);
 let dark=Math.floor(K*A/(2*pi))+Math.floor(K*B/(2*pi)),total=dark+rr.length,weyl=K*(A+B+C)/pi;
 for(let k of [.317,.731,1.137,2.571,4.019,7.113]){
  let q=direct(k,A,B,C),v=values(k,A,B,C);
  maxDirect=Math.max(maxDirect,Math.abs(q.Y-v.Y)/Math.max(1,Math.abs(v.Y)));
  let pred=2*norm(k,A,B,C,q)-v.Y/k;maxNorm=Math.max(maxNorm,Math.abs(pred-v.yp)/Math.max(1,v.yp));checks++;
 }
 let widths=[];
 for(let k of rr.slice(1,9)){let v=values(k,A,B,C),q=direct(k,A,B,C);maxNorm=Math.max(maxNorm,Math.abs(2*norm(k,A,B,C,q)-v.yp)/v.yp);
 for(let e of [.05,.01,.002]){let h=e/v.yp*1e-3;let deriv=wrap(phase(k+h,A,B,C,e)-phase(k-h,A,B,C,e))/(2*h);maxDelay=Math.max(maxDelay,Math.abs(deriv/(2*v.yp/e)-1));let half=e/v.yp;let f=x=>values(x,A,B,C).Y-e;let right=bisect(f,k,k+2*half);let rel=Math.abs((right-k)/half-1);if(e===.002)maxWidthError=Math.max(maxWidthError,rel);widths.push([e,rel]);}}
 out.push({name,A,B,C,visible:rr.length,dark,total,weyl,darkFraction:dark/total,asymptoticDarkFraction:(A+B)/(2*(A+B+C)),widthMaxAtSmall:Math.max(...widths.filter(x=>x[0]===.002).map(x=>x[1]))});
 }
 if(maxDirect>1e-8||maxNorm>1e-8||maxDelay>1e-4||maxWidthError>.02)throw Error(JSON.stringify({maxDirect,maxNorm,maxDelay,maxWidthError}));
 return {checks,maxDirect,maxNorm,maxDelay,maxWidthError,configs:out};
}
console.log(JSON.stringify(experiment(),null,2));
```

RESUME HERE / manager handoff: independently audit sign of admittance derivative and dark fraction including multiplicity, then retire single-port-as-trace assumption. Next: explore controlled symmetry-breaking local probe overlap and whether an energy-conserving physical probe coverage rule can distinguish arithmetic trace from generic networks, only if not duplicating integration lane. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal graph identities; P1 OPEN. No user notification warranted.
