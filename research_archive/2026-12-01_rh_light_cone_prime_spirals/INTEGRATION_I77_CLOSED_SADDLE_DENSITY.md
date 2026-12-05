# P-I77 — closed saddle cavity: local logarithmic spectral pile-up is not a logarithmic mode law (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result; locally executed piecewise-constant Sturm certificate; independent audit requested. P1/G1 OPEN. This is an integration-owned provisional ledger supplement, not promotion of new result into canonical manuscript. No notification warranted. No change to schedules, prior work, gates or protected workflows.

Preflight: AGENTS a45bff80; state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd; BOARD cbb2ef05 (M77 accepts I76); manuscript a1c4d58f; I76 bfd57fa2; scattering 9a87e999; arithmetic spectrum e3034a7c; OBLIGATIONS read tail; unrelated Cathedral CI PASS run 47447384499, not this experiment. Checked existing M2/M5 quantization controls, I19 density distinction, I74 saddle clock, I75 top flux, I76 phase clock; no matching closed-cavity saddle count located in reviewed headings. Full historical transcripts, exhaustive auxiliary records and literature priority not recovered. User's separate project overrides Cathedral queue; do not register new native gate. Model and controls selected by investigator.

## Physical system and count

Put the I76 fixed potential in a perfectly reflecting one-dimensional quantum cavity, with Dirichlet endpoints at physical X=+-ell. With q=X/ell, V0>0, particle mass M, L=ell sqrt(2 M V0)/hbar, H/V0=-L^(-2)d²/dq²+1-A(|q|), A(u)=u^(2m)[1+b(1-u²)], m>=1 integer, -1<b<1. This is a self-adjoint positive Schrödinger operator on H² intersect H¹_0; unitary evolution conserves norm and energy. Energy E=V0(1+s); physical angular frequency E/hbar. Potential is fixed as s varies. A is increasing, 0<=A<=1, A~a²u^(2m), a=sqrt(1+b)>0. Controls A=0 (flat top), A=1 (free), m=2,3, b=0; random b and golden b=1/phi. No prime or zeta input.

Let N_L(s) count eigenvalues <=1+s in dimensionless energy. At fixed s>=0,
    lim_(L->infty) N_L(s)/L = 2/pi int_0^1 sqrt(s+A(u))du.
Proof: divide [-1,1] into finitely many intervals, bound V above/below by its extrema in each, impose Dirichlet/Neumann at internal cuts respectively. Min-max brackets the full count. Each constant-potential interval of length d has N=L d sqrt((1+s-V)_+)/pi+O(1), also for Neumann zero modes (at equality <= convention). Divide by L, take L->infty then refine the fixed partition; continuity gives the limit. Consequently the normalized number in the window above the top is
    F(s)=lim_(L->infty) [N_L(s)-N_L(0)]/L
        = 2/pi int_0^1 [sqrt(s+A(u))-sqrt(A(u))]du. (I77.1)

Quantitative bound: for s>0, write real left-Dirichlet solution y=R sin(theta), y'=L w R cos(theta), w=sqrt(s+A(|q|)), theta(-1)=0, positive initial derivative, continuous angle. Differentiation yields theta'=Lw+(w'/w)sin(theta)cos(theta). At zeros theta'=Lw>0, hence Sturm oscillation counts floor(theta(1)/pi) up to endpoint equality convention (error <=1 suffices). Then
    |N_L(s)-L/pi int_-1^1 w dq| <= 1+(1/(2pi))log((1+s)/s).
Here the total variation of log w on the two monotone sides is log((1+s)/s). At s=0, split at +-delta, delta=L^(-1/(m+1)), L>=2. Dirichlet/Neumann decoupling changes counts by O(1) (finite codimension in 1D); outer pieces use the same Prüfer bound with endpoint w>=c delta^m; central count is O(1+L delta^(m+1))=O(1) by comparison with constant maximum w there, as is its phase volume. Thus N_L(0)=L/pi int sqrt(A)+O_(m,b)(1+log L). In particular the two-limit prediction can also be used in joint windows provided L F(s) dominates 1+log L+|log s|. No single-eigenvalue spacing law is asserted in windows narrower than the count error.

## Distinct local exponents

For s>0 differentiate I77.1:
    F'(s)=1/pi int_0^1 (s+A(u))^(-1/2) du.
For m=1, subtract (s+a²u²)^(-1/2); the difference is bounded by C u (use A>=c u² and |A-a²u²|=|b|u⁴), uniformly integrable. Hence
    F'(s)=(1/(pi a))asinh(a/sqrt(s))+O(1)
         = (1/(2pi a))log(1/s)+O(1),
    F(s)=s log(1/s)/(2pi a)+O(s).
For m>1 set u=(s/a²)^(1/(2m))v, extend by zero beyond the scaled domain; the rescaled integrand is dominated by C(1+v^(2m))^(-1/2), integrable for m>1. Thus
    F'(s)~ a^(-1/m) I_m s^(-(m-1)/(2m))/pi,
    F(s)~ [2m/(m+1)] a^(-1/m) I_m s^((m+1)/(2m))/pi,
    I_m=int_0^infty (1+v^(2m))^(-1/2)dv.
Integration follows by squeezing the derivative between constant multiples of its leading locally integrable power. For A=0, F=2sqrt(s)/pi; A=1, F=2(sqrt(1+s)-1)/pi~s/pi. No fit. Varying curvature a changes even the quadratic coefficient. For a real spectrometer, count levels in (V0,V0(1+s)] at multiple independently calibrated L and curvature, compare normalized count, not just a fit to a phase transient. Physical density per unit energy is L F'(s)/V0 in the semiclassical window. I76 measures open-port transmission phase delay at fixed top; I77 measures closed-cavity eigenvalues with no input phase or outgoing channel. They share a local saddle but not identical boundary conditions.

At fixed L, bounded 0<=V/V0<=1 gives by min-max (pi n/(2L))² <= E_n/V0 <= (pi n/(2L))²+1, n>=1. Thus the global high-energy count grows as sqrt(E), not a log-index sequence of frequencies and not the zeta zero high-frequency count (t log t) under a direct constant unit conversion. If using wave frequency sqrt(E) instead, the count is linear, also different. The local divergent logarithmic density arises only near the fixed energy separatrix in the large-L limit; it does not produce a logarithmic spectrum of modes. A nonlinear spectral remapping would require independently derived physical dynamics, not a relabeling. This is a scoped obstruction for this fixed compact single-coordinate class, not a decisive falsification of RH as a fundamental physical law. No claim of literature novelty.

## Executed numeric control

Computed continuum piecewise-constant envelope counts via Sturm phase propagation, not finite-difference eigenvalues. Monotonic A yields lower/upper counts for each s by choosing min/max of A at cell ends; at the central zero-energy cells use exact linear propagation. Bounds for the WINDOW subtract opposite endpoint counts. Mathematical envelope ordering is exact; numerical phase counts are floating-point, not interval-certified, and equality at a grid eigenvalue may require endpoint handling. Mesh N=L and 2L; L=16384,65536; s=1/16,1/64,1/256,1/1024; nine profiles (3 pure power, golden, 3 seeded random perturbations, flat, free), 360 count calls including trivial analytic flat/free counts; all nested-envelope assertions passed in local JS. Max finest window width 3 levels; max absolute midpoint mesh discrepancy 1 level; max relative midpoint-vs-phase-volume discrepancy 0.021506798405817117 across all windows (includes integer count error). Simpson quadrature used stable rationalized integrand, not independently refined. At L=65536,s=1/1024, count brackets and volume predictions:
quadratic [95,95], 94.9124730; quartic [264,265], 264.5151237; sextic [421,422], 421.6907342; golden [80,81], 80.2735725; random0 b=-0.3078749567270279 [106,108], 107.2435371; random1 b=.12093551130965347 [91,92], 91.2833361; random2 b=-.13475573156028986 [99,101], 99.6496263; flat [1303,1303], 1303.7972938; free [20,20], 20.3668616. At s=1/16 same L quadratic [3373,3374], quartic [5146,5147], sextic [6260,6261]. For quadratic normalized F/(s log(1/s)) at s=1/16 and 1/1024 is .2970186875 and .2139527408 (limit 1/(2pi)=.1591549431; slow convergence, not a fit). No empirical laboratory or independent CI replay; no asymptotic inference from finite counts alone. This is a stationary spectral experiment, not simulated real-time motion.

Replay (JS):
```javascript
function experiment(){
const pi=Math.PI;let seed=771205;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
let models=[{name:"quadratic",m:1,b:0},{name:"quartic",m:2,b:0},{name:"sextic",m:3,b:0},{name:"golden",m:1,b:(Math.sqrt(5)-1)/2},...Array.from({length:3},(_,i)=>({name:"random"+i,m:1,b:-.45+1.2*rnd()})),{name:"flat",m:0,b:0},{name:"free",m:0,b:1}];
const A=(u,p)=>p.m?u**(2*p.m)*(1+p.b*(1-u*u)):p.b;
function count(p,L,s,N,upper){if(!p.m)return Math.floor(2*L*Math.sqrt(s+p.b)/pi);let theta=0,n=0,old=0;for(let j=0;j<N;j++){let a=Math.abs(-1+2*j/N),b=Math.abs(-1+2*(j+1)/N),u=upper?Math.max(a,b):Math.min(a,b);let w=Math.sqrt(s+A(u,p));if(w===0){
let x=Math.sin(theta),v=old*Math.cos(theta); if(j===0){x=0;v=1}
let end=x+2*L/N*v;if(end<0){n++;end=-end;v=-v}theta=Math.atan2(end,v);old=1;continue;}
if(j)theta=Math.atan2(w*Math.sin(theta),old*Math.cos(theta));
theta+=2*L*w/N;let q=Math.floor(theta/pi);theta-=q*pi;n+=q;old=w;
}return n}
function volume(p,s,N=65536){let sum=0;for(let j=0;j<=N;j++){let u=j/N,a=A(u,p),v=s===0?0:s/(Math.sqrt(s+a)+Math.sqrt(a));sum+=(j===0||j===N?1:j%2?4:2)*v;}return 2*sum/(3*N*pi)}
let rows=[],maxWidth=0,maxRel=0,maxMesh=0;let calls=0;
for(let p of models)for(let L of [16384,65536]){let N=L;let vals=[];const bounds=(s,n)=>{calls+=2;return [count(p,L,s,n,false),count(p,L,s,n,true)]};
let a=bounds(0,N),aa=bounds(0,2*N);
for(let s of [1/16,1/64,1/256,1/1024]){let b=bounds(s,N),bb=bounds(s,2*N);let lo=bb[0]-aa[1],hi=bb[1]-aa[0],coarse=[b[0]-a[1],b[1]-a[0]],v=volume(p,s),pred=L*v,mid=(lo+hi)/2;
if(lo>hi||lo<coarse[0]||hi>coarse[1]||a[0]>aa[0]||a[1]<aa[1])throw Error(JSON.stringify({p,L,s,a,aa,b,bb,coarse,lo,hi}));
maxWidth=Math.max(maxWidth,hi-lo);maxRel=Math.max(maxRel,Math.abs(mid-pred)/pred);maxMesh=Math.max(maxMesh,Math.abs(mid-(coarse[0]+coarse[1])/2)); vals.push({s,lo,hi,pred,normalized:v/(p.m===1?s*Math.log(1/s):p.m>1?s**((p.m+1)/(2*p.m)):p.b?s:Math.sqrt(s))});
}rows.push({p,L,vals})}
return {seed:771205,calls,maxWidth,maxRel,maxMesh,rows};
}
console.log(JSON.stringify(experiment(),null,2));
```

Manager handoff: independently audit Prüfer endpoint/equality convention, central interval min-max count bound and the order of limits; replay with interval or independent tridiagonal Sturm count if warranted. Do not promote finite numerical brackets as rigorous certified intervals. Next integration obligation: after audit, test an independently calibrated multidimensional saddle receiver in which transverse mode coupling is native, or show why local spectral pile-up cannot persist as global arithmetic mode density; avoid duplicating manager's soft-core radiation task. No new fundamental physical law or independent arithmetic spectrum established.
