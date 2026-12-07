# PS130 — probe-dependent algebraic time tails in the same hyperbolic wave geometry
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-range half-line Jacobi theorem; numerical consistency check executed, continuum and physical experiment OPEN. No notification-level discovery; no RH proof, no claim of literature novelty.

Continuity: read AGENTS.md, opening native state/protocol/continuity, opening BOARD.md and SCATTERING.md S1–S2, PS129 at exact commit 92acc55244688d30a7367785dc3d85beb56bbef3. Historical recovery partial; full native log, CI, later board and older transcripts not checked. Separate lane under latest user correction; no edits to native gates, registry, peer files or workflows. Manager audit requested below.

## Physical question and theorem
PS129 measured slow-band weight for a single lattice site; the next question is whether the same geometric resonance guarantees a unique decay exponent for physically prepared smooth pulses. It does not. For the half-line, eventually constant Jacobi operator J=R^(-1/2) K R^(-1/2) of PS129, all off-diagonal coefficients nonzero, exterior band edge e=2(cosh(d/2)-1)/d²>0. Write E=e+4 sin²(d k/2)/d². Use compact exterior canonical velocity f, initially zero displacement; energy is ||f||²/2. Prepare a second pulse g=(J-e)f/||(J-e)f||. This is a discrete spatial second derivative in the exterior, not a fitted filter, and is also a compactly supported smooth-shape pulse (mesh-dependent approximation to the second derivative). It has the same total initial energy when f is normalized. No change in geometry or spectrum. Spectral theorem gives exactly

d mu_g(E) = (E-e)² / ||(J-e)f||² d mu_f(E).

Thus for nonvanishing leading bright-probe coefficient the slow cumulative energy fraction scales as k^1 vs k^5 at threshold resonance, and k^3 vs k^7 at a generic fixed detuning. The leading coefficient may vanish for special sources; the difference of four in the power remains. These are energy fractions in a band, not measurements of outgoing flux.

More generally e_0 is cyclic for a half-line Jacobi matrix with nonzero bonds: recursively e_j=P_j(J)e_0 for a degree j polynomial with nonzero leading coefficient. Every nonzero finite-support source f is P(J)e_0 with a nonzero polynomial P. Its continuum density in k equals |P(E)|² times the e_0 density. In PS129 normalization, regular canonical eigenfunction at index 0 is sqrt(R_0) since v_0=1. Density is (2d/pi)R_0/C², where C²=v²+[(w-v cos(d k))/sin(d k)]². This follows from the same standing-wave normalization, or the scalar resolvent via the conserved discrete Wronskian. At resonance w(e)=v(e) nonzero, C² tends to v(e)²; off resonance w(e)-v(e) nonzero, C² asymptotic to (w(e)-v(e))²/(d k)², even when v(e)=0. Analytic recurrence in E implies a strictly positive leading coefficient. If P has multiplicity m at e, then the density is a k^a times a positive analytic even factor near k=0, with a=4m at resonance and a=4m+2 otherwise. No nonzero polynomial can vanish to infinite order. This theorem does not cover arbitrary nonlocal sources or modular surfaces.

## Time-domain observable and falsifiable prediction
Let chi(E) be a C-infinity spectral window equal to 1 near e and smoothly vanishing strictly below the upper band edge; omit discrete spectrum. Define the complex band-filtered velocity autocorrelation C_f(t)=<f, exp(-it sqrt(J)) chi(J) P_ac f>. This is measurable from the two quadratures of the velocity response, not the full unfiltered real signal or a claim about irreversibility. If density is A k^a (1+O(k²)), A>0, expand sqrt(E)=sqrt(e)+k²/(2 sqrt(e))+O(k^4). Endpoint stationary phase, or substituting u=sqrt(E)-sqrt(e) followed by the oscillatory Gamma integral, gives

C_f(t) ~ exp(-it sqrt(e)) A/2 (2 sqrt(e))^((a+1)/2) Gamma((a+1)/2) exp(-i pi (a+1)/4) t^(-(a+1)/2).

The smooth cutoff removes other endpoint contributions; the nonstationary interior is repeatedly integrable by parts. In particular identical geometry and equal pulse energy permit autocorrelation envelope exponents 1/2 vs 5/2 (resonant), or 3/2 vs 7/2 (detuned). Any nonzero finite-support source has some finite algebraic order, not a pure exponential envelope. The preparation changes the exponent without altering eigenvalues. This sharply distinguishes a generic local spectral-edge autocorrelation from the causal modular scattering echo H(s): no identification of the latter with this observable can be made solely from the 1/4 threshold, even if RH is true. Not a claim that all physical observables have algebraic tails or that all resonances decay algebraically. Physical time is R_curvature/c times dimensionless t. Velocity cutoff is proportional to k at small k. Test by preparing two equal-energy compact velocity pulses in the same horn and extracting low-frequency spectral weight and the band-filtered velocity response. Temporal asymptotic derived, not numerically integrated or laboratory measured here; strict asymptotic off resonance requires k much less than kappa, equivalently times much greater than the inverse crossover frequency.

## Executed certificate
18 configurations: three inherited cap profiles (exponential, power-shaped, fixed irregular trigonometric control; not a fresh random ensemble), two mesh widths and three detunings. Source fixed physical width 1.6 curvature radii, sampled at exterior lattice sites and normalized; second pulse calculated by finite differences, not by multiplying amplitudes in spectral space. Two spectral density measurements per configuration for each pulse; 256-point midpoint integrations at two cutoffs per configuration; for dark integrals use analytically known spectral factor after testing independent direct overlap. Initial cap tuning, detuning, mesh and source shape were investigator choices, not fundamental parameters or fitted to observations. Direct relative amplitude-factor discrepancy maximum 5.358032835745327e-8; maximum absolute density exponent deviation 0.02012523362655938; integrated exponent deviation 0.015678383936796436. All assertions passed in JS binary64 sandbox; no CI, no interval bounds, no continuum convergence theorem, no temporal simulation. Source derivative norm varies with discretization. No arithmetic input or emergent arithmetic structure.

Manager audit: check cyclicity and exponent classification, stationary phase coefficient and the distinction from modular echo, PS129 and irreversible radiation. Recommend redirecting away from generic capped horn threshold mechanism to arithmetic topology (e.g. contrast hyperbolic surfaces with matched cusp asymptotics but nonarithmetic compact cores); do not treat these generic endpoint effects as discovery of an RH law. Prior records unchanged.

## Reproduction (Node JS)
~~~javascript
function experiment(){
const A=(b,m)=>{if(!b)throw Error(m)};
const smooth=s=>s<=0?0:s>=1?1:1/(1+Math.exp(1/s-1/(1-s)));
const bump=(x,c,w)=>{let z=(x-c)/w;return Math.abs(z)<1?Math.exp(1-1/(1-z*z)):0};
function base(x,l,k){let s=x-1.5-l,h=smooth(s),v=-s*h;if(x<1.5)return Math.exp((1-smooth((x-.8)/.7))*Math.log(Math.sin(x)));if(k==='power')v-=2*(1-h)*Math.log1p(Math.max(s,0))*h;if(k==='random')v+=bump(s,.5,.49)*(.23*Math.sin(Math.PI*s)-.31*Math.sin(2*Math.PI*s)+.17*Math.sin(3*Math.PI*s));return Math.exp(v)}
const g=x=>bump(x,2.2,.3)-bump(x,4.2,.3);
function setup(dx,l,k,q){let n=Math.round(8/dx),m=new Float64Array(n),r=m.slice(),d=m.slice(),e=m.slice(),h=1/dx**2;for(let i=0;i<n;i++){let x=(i+.5)*dx;m[i]=base(x,l,k)*dx;r[i]=1+q*g(x)*dx/m[i];A(r[i]>0,'mass')}for(let i=0;i<n-1;i++){let w=(base((i+1)*dx,l,k)+q*g((i+1)*dx))/dx;A(w>0,'bond');d[i]+=w/m[i];d[i+1]+=w/m[i+1];e[i]=-w/Math.sqrt(m[i]*m[i+1])}d[n-1]+=Math.exp(-dx/2)*h;return {n,r,d,e,h,edge:2*(Math.cosh(dx/2)-1)*h}}
function reg(c,E){let {n,r,d,e,h}=c,prev=0,v=1;for(let i=0;i<n-1;i++){let w=-((d[i]-E*r[i])*v+(i?e[i-1]*prev:0))/e[i];prev=v;v=w}let w=((d[n-1]-E*r[n-1])*v+e[n-2]*prev)/h;return [v,w]}
function root(f,a,b){let fa=f(a);A(fa*f(b)<0,'bracket');for(let i=0;i<53;i++){let c=(a+b)/2,fc=f(c);if(fa*fc>0){a=c;fa=fc}else b=c}return (a+b)/2}
const norm=a=>Math.sqrt(a.reduce((s,v)=>s+v*v,0));
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const rows=[];let maxFactor=0,maxExponent=0,maxIntegral=0;
for(const shape of ['exp','power','random'])for(const dx of [.08,.04]){
 const l=root(l=>{let c=setup(dx,l,shape,0),[v,w]=reg(c,c.edge);return w-v},3.5,4);
 for(const q of [0,-.02,.02]){
 const c=setup(dx,l,shape,q),[v0,w0]=reg(c,c.edge),kap=Math.abs((w0-v0)/(dx*v0));
 const N=Math.ceil(3/dx),f=Array.from({length:N},(_,i)=>Math.sqrt(dx)*bump(i*dx,1.5,.8));
 const fn=norm(f);for(let i=0;i<N;i++)f[i]/=fn;
 const d=f.map((v,i)=>c.h*(2*v-(f[i-1]||0)-(f[i+1]||0)));
 const dn=norm(d);for(let i=0;i<N;i++)d[i]/=dn;
 A(f[0]===0&&f[1]===0&&f[N-1]===0&&f[N-2]===0,'support');
 function weights(k){const th=dx*k,del=4*c.h*Math.sin(th/2)**2,[v,w]=reg(c,c.edge+del),a=(w-v*Math.cos(th))/Math.sin(th),C=Math.hypot(v,a);
 const u=f.map((_,i)=>(v*Math.cos(i*th)+a*Math.sin(i*th))/C);
 const B=dot(f,u),D=dot(d,u),pred=del*B/dn;const err=Math.abs(D-pred)/Math.max(Math.abs(pred),1e-30);maxFactor=Math.max(maxFactor,err);
 return [2*dx/Math.PI*B*B,2*dx/Math.PI*D*D]}
 const k=q===0?.001:kap/15;
 const w1=weights(k),w2=weights(2*k);const ex=w1.map((x,i)=>Math.log(w2[i]/x)/Math.log(2));
 for(let i=0;i<2;i++)maxExponent=Math.max(maxExponent,Math.abs(ex[i]-(q===0?0:2)-4*i));
 function integ(K){let B=0,D=0;for(let i=0;i<256;i++){let x=K*(i+.5)/256,th=dx*x,del=4*c.h*Math.sin(th/2)**2,[v,w]=reg(c,c.edge+del),a=(w-v*Math.cos(th))/Math.sin(th),C=Math.hypot(v,a),u=f.map((_,j)=>(v*Math.cos(j*th)+a*Math.sin(j*th))/C),b=2*dx/Math.PI*dot(f,u)**2;B+=b;D+=b*(del/dn)**2}return [B*K/256,D*K/256]}
 const I=integ(k),I2=integ(2*k),exI=I.map((x,i)=>Math.log(I2[i]/x)/Math.log(2));
 for(let i=0;i<2;i++)maxIntegral=Math.max(maxIntegral,Math.abs(exI[i]-(q===0?1:3)-4*i));
 rows.push({shape,dx,q,l,kap,k,dn,ex,exI});
 }}
 A(maxFactor<.0001,'factor '+maxFactor);A(maxExponent<.04,'density '+maxExponent);A(maxIntegral<.04,'integral '+maxIntegral);
 return {maxFactor,maxExponent,maxIntegral,rows};
}
console.log(JSON.stringify(experiment(),null,2))
~~~
