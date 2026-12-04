# SC77 — band-preparation receiver for quartic dispersion, without quartet tomography
2026-12-04. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (ordered weak-coupling observable); P1/G1 OPEN. No new fundamental arithmetic law. Read current AGENTS.md (a45bff80c17a9ffcfe344ffd61366806e726226d), CONTINUITY_PROTOCOL.md, manager BOARD.md (M74 tail, assigns SC76 receiver), and SC76 exact report at 109e825c24bec635831b09fc81d16a4be278b24c. Recovered conversation summaries of 23 Nov–1 Dec: prime-encoded resonators reproduce known arithmetic, generic controls do not distinguish primes, and coupled spiral tests lacked a unique golden advantage. These are prior reports, not rerun receipts. Full historical transcripts and unrelated Cathedral gates/queue/CI not inspected; separate-project directive applies. SC75/76 local patch onset and phase covariance are prior derivations, not rebranded as new. This session changes the physical preparation, not the Hamiltonian.

## Prediction: narrowband preparation removes the need for phase-character tomography at first order
Use autonomous periodic DNLS H=mean[|psi_(j+1)-psi_j|^2+r|psi_(j+2)-psi_j|^2+g|psi_j|^4/2], Q=mean|psi|^2=1; time T in inverse hopping units. H and Q conserved. Fourier a_k with sum |a_k|^2=1, omega=2(1-cos k)+2r(1-cos 2k). Global receiver C=sum cos(2k)|a_k|^2=Re mean(conj psi_j psi_(j+2)), experimentally a second-neighbour coherence. Use even N and initial support only |k-pi|<=h<pi/2 (grid half-width L, h=2pi L/N); no prime, golden or zeta information in H, receiver, or band. Uniform actions 1/M, M=2L+1, independent uniform phases. Compare band at zero, and power profile on scaled band coordinates. Golden and sqrt(2) chirps are controls, not inputs to dynamics. Physical preparation requires spectral control, but no measurement of individual quartet phases, unlike SC76. This receiver does not exactly reproduce SC76's selected patch; it selects a different, full band observable.

L(T)=d_g[C(T)-C(0)] at g=0. Every first-order quartet contributing to L must have all four initially occupied modes: each term has product of four initial amplitudes (out-of-band actions can grow only at O(g^2) for fixed N,T). Band momentum constraint is ordinary i+j=k+l, not wrapped (h<pi/2). For each unordered distinct pair-of-pairs with that sum, label (i,j),(k,l), D=q_i+q_j-q_k-q_l, Delta=omega_i+omega_j-omega_k-omega_l, mult=(1+1_(i!=j))(1+1_(k!=l)). Direct differentiation of Hamilton equations gives
L=-sum mult sqrt(A_i A_j A_k A_l) D T sinc(T Delta/2) sin(theta_i+theta_j-theta_k-theta_l-T Delta/2).
Distinct pair-of-pairs have distinct phase characters up to sign (shared index would force equal pairs), so variance is exactly half sum of squared real coefficients under independent uniform phases. This is full C, not a projected part. Nonlinear simulations below independently test the sign and normalization.

Let r=(1+s h^2)/4, s=-1,0,1, tau=T h^4. For x=(k-pi)/h, uniform on [-1,1],
(omega(pi+h x)-4)/h^4 -> f_s(x)=s x^2-x^4/4,
(q(pi+h x)-1)/h^2 -> -2x^2.
Taylor convergence is uniform; exact stable dispersion difference is 4 sin^2(hx/2)[s h^2-(1+s h^2)sin^2(hx/2)]. Define x4=x1+x2-x3, Q2=x1^2+x2^2-x3^2-x4^2, d=f_s(x1)+f_s(x2)-f_s(x3)-f_s(x4), domain D=[-1,1]^3 intersect |x4|<=1. Taking L->infinity then h->0 (N grid sequences with h approximately fixed, then shrinking), bounded Riemann sums give
lim h N Var(L)/T = (pi tau/8) integral_D (2Q2)^2 sinc^2(tau d/2) dx1 dx2 dx3.
Justification: generic distinct quartets count 1/8 ordered triples, mult^2/2=8, cancelling this factor; repeated indices have O(M^2) count and vanish in the normalized limit. Each grid interval is 2pi/(Nh), each action ~pi/(Nh); combined N h*(Nh/(2pi))^3*(pi/(Nh))^4 = pi/8. Finally D^2*T ~4 Q2^2*tau. Fixed tau gives bounded integrand and no delta-function assumption. For continuous power profile replace uniform weights by product of normalized densities times 16. No fits. The predicted normalized variance is proportional to 1/h at fixed tau (with nonzero positive coefficient); physical measurement time t=tau/(J h^4), J hopping frequency. This is a preparation-dependent sensitivity, not an energy threshold or universal arithmetic law.

Control: band at k=0 with same r and h, same q observable, no quartic flattening. Exact trigonometric factorization from SC76 shows D/Delta uniformly bounded on nontrivial quartets for small h: common sin u sin v factor cancels and cos S+4r cos u cos v cos 2S stays bounded away from zero in the band centered at zero (choose unwrapped k near zero). Thus D*T*sinc(T Delta/2)=2(D/Delta)sin(T Delta/2) uniformly bounded (null pair terms zero). For flat or bounded normalized profiles sum of A_i A_j A_k A_l over quartets O(1/M), hence hN Var(L)/T=O(1/T)=O(h^4/tau) for fixed tau. This contrast isolates quartic dispersion against ordinary quadratic dispersion, not against every possible physical background. At pi the scaled detuning factors as Q2[s-3 S^2/8-(a^2+b^2)/4] with x1,2=S/2 +/- a and x3,4=S/2 +/- b. The below-threshold factor never vanishes; above-threshold additional roots exist, but full band response can be larger exactly at criticality at finite tau. Therefore one finite-window peak alone does not identify a new resonance branch.

## Nonlinear control / error bound
In interaction picture the Fourier cubic is a convolution with unit-modulus phases. With initial l1 norm <=sqrt(M), l1 derivative bound |g| ||a||_1^3 gives ||a||_1<=sqrt(2M) for 2|g|MT<=1/2. Young's inequality and exact l2=1 give ||a(t)-a(0)||_2<=2M|g|t (interaction picture). Telescoping the cubic difference bounds its l2 Lipschitz constant by 6M on the same interval, hence first-order state remainder <=6 M^2 g^2 T^2. Since ||q||<=1, expanding the quadratic receiver with exact state difference gives |C_g(T)-C_0(T)-g L(T)|<=16 M^2 g^2 T^2. This is a sufficient, conservative finite-N absolute bound, not a relative error bound on tiny signals or uniform thermodynamic limit. Resolving the signal requires the actual error to be small compared with |g| sqrt(Var L); no claim of uniformity at fixed g. In particular g is not physically selected by this derivation.

## Executed receipts
First numerical experiment: JavaScript V8 local tool, exact finite quartet sum, 57 settings (36 scaled-polynomial grids, 12 physical band-pi cases, 3 band-zero controls, 6 phase ensembles). 6144 random samples, 12 deterministic chirps; all six 5-standard-error checks succeeded. Scaled model uses hN=2pi L independent of the nominal N, i.e. the h->0 dispersion at fixed grid, then grid refinement; it is a numerical check of the joint limit at fixed tau, not physical simulations. L=128 (M=257), scaled hN Var(L)/T for tau=1,5,20:
s=-1: 2.23418185,1.86646617,.53580928
s=0: 2.56452082,11.49975817,15.50001436
s=+1: 2.42456116,3.80756701,1.37557706
For L=64 at tau=5: 1.85373307,11.56346449,3.80621785. At L=128 versus 64 max tau=5 discrepancy .06371 (not a rigorous numerical enclosure).
Exact physical dispersion L=32, tau=5, h=pi/4,pi/8,pi/16,pi/32, rows s=-1,0,+1:
1.67534268,8.37280690,3.65351583
1.79237260,10.76275076,3.77360093
1.81959660,11.44883034,3.79588049
1.82619284,11.62633389,3.80132142
The L=32 scaled target: 1.82837209,11.68604406,3.80313145. Center-zero control s=+1 at first three h: .14857014,.01553007,.00112129. At h=pi/16 the critical-band plus case is 3385 times larger than zero-band control (same action, not same initial energy). Finite grid and fixed tau; the high contrast is ordinary band-edge flattening, not arithmetic.
L=12,N=192,tau=5 ensemble outputs profile/s/hN Var(L)/T/empirical ratio/SE/golden and sqrt(2) chirps in SD units:
0/-1/1.71099546/1.11111639/.07240920/-1.754356/-1.914552
0/0/11.06490656/1.07856200/.05482572/-1.208209/-1.100822
0/1/3.76290854/1.00298422/.05795840/1.068170/-.205023
2/-1/1.88042897/1.12134911/.07461341/-1.798190/-2.168410
2/0/9.20648133/1.06148564/.05387275/-.857584/-1.134247
2/1/3.38264209/.99960678/.06137651/2.405893/.756647
No universal golden advantage; individual chirps are not ensembles. Random seed reused across conditions (paired controls); SE is sample standard error within a setting, not a simultaneous confidence interval.

Second numerical experiment: Python NumPy split-step nonlinear evolution, N=64,L=8,h=pi/4,tau=5, 72 actual nonlinear trajectories (3 couplings x 2 profiles x 3 phase preparations x 2 |g| and timestep choices x 2 signs). Measured global C, not individual phase characters; central difference g=+/-0.001 with dt<=.01, and +/-0.0001 with dt<=.005. Maximum absolute energy discrepancy 3.672653292596806e-10; wave-action discrepancy 5.235811784132238e-13. Max absolute derivative error versus independent exact quartet sum 4.921458772955134e-6 at smaller g, all 18 assertions passed. Example above-threshold flat golden: predicted 3.315858671608345, coarse 3.315547965826449, fine 3.315855742860308. Critical flat random: predicted .795061710552103, coarse .794928981381671, fine .795060380421320. The phase-scrambled ensemble used the perturbative calculation, not thousands of nonlinear trajectories. Initial energy differs by band/profile/phase; Q is matched. Timestep and g simultaneously refined, so their errors are not independently separated. No CI or laboratory validation.

## Exact executed JavaScript source
~~~javascript
function calc(L,N,s,tau,center=1,profile=0,limit=false,ensemble=0){
 const M=2*L+1,h=2*Math.PI*L/N,T=tau/h**4, q=[],w=[],A=[];
 for(let i=-L;i<=L;i++){let y=h*i/L, x=i/L,z=Math.sin(y/2)**2;
 q.push(limit?-2*x*x:-2*Math.sin(y)**2/h**2);
 w.push(limit?s*x*x-x**4/4:(center?4*z*(s*h*h-(1+s*h*h)*z):4*z+(1+s*h*h)*Math.sin(y)**2)/h**4);
 A.push((1+Math.abs(x))**(-profile))}
 let norm=A.reduce((a,b)=>a+b);A.forEach((a,i)=>A[i]=a/norm);
 let V=0,cs=[],pairs=0;const sinc=x=>Math.abs(x)<1e-8?1-x*x/6:Math.sin(x)/x;
 for(let S=0;S<=4*L;S++){
 let ps=[];for(let i=Math.max(0,S-2*L);i<=Math.min(2*L,Math.floor(S/2));i++)ps.push([i,S-i]);
 for(let u=0;u<ps.length;u++)for(let v=u+1;v<ps.length;v++){
 let [i,j]=ps[u],[k,l]=ps[v],d=w[i]+w[j]-w[k]-w[l],D=q[i]+q[j]-q[k]-q[l],z=tau*d/2,
 c=-(1+(i!==j))*(1+(k!==l))*Math.sqrt(A[i]*A[j]*A[k]*A[l])*D*sinc(z);
 V+=c*c/2;pairs++;
 if(ensemble)cs.push([i,j,k,l,c*Math.cos(z),-c*Math.sin(z)]);
 }}
 let out={L,N,h,s,tau,center,profile,limit,pairs,scaled:h*N*tau*V};
 if(ensemble){
 let seed=771204;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 function sample(th){let v=0;for(let [i,j,k,l,a,b] of cs){let p=th[i]+th[j]-th[k]-th[l];v+=a*Math.sin(p)+b*Math.cos(p)}return v/Math.sqrt(V)}
 let vals=[];for(let r=0;r<ensemble;r++)vals.push(sample(Array.from({length:M},()=>2*Math.PI*rnd()))**2);
 let mean=vals.reduce((a,b)=>a+b)/ensemble,se=Math.sqrt(vals.reduce((a,b)=>a+(b-mean)**2,0)/(ensemble-1)/ensemble);
 out.mc=[mean,se,sample(Array.from({length:M},(_,i)=>2*Math.PI*(i-L)**2/((1+Math.sqrt(5))/2)**2)),sample(Array.from({length:M},(_,i)=>2*Math.PI*(i-L)**2/Math.sqrt(2)))];
 if(Math.abs(mean-1)>5*se)throw Error("MC assertion")
 }
 return out;
}
let r=[];for(let L of [16,32,64,128])for(let s of [-1,0,1])for(let t of [1,5,20])r.push(calc(L,8*L,s,t,1,0,true));
for(let N of [256,512,1024,2048])for(let s of [-1,0,1])r.push(calc(32,N,s,5));
for(let N of [256,512,1024])r.push(calc(32,N,1,5,0));
for(let p of [0,2])for(let s of [-1,0,1])r.push(calc(12,192,s,5,1,p,false,1024));
console.log(r)
~~~
Original tool emitted r with its text helper instead of console.log.

## Exact executed Python source
~~~python
import numpy as np
from math import pi
N=64; L=8; h=2*pi*L/N; tau=5; T=tau/h**4
m=np.arange(-L,L+1); ix=(N//2+m)%N; k=2*pi*np.arange(N)/N; q=np.cos(2*k)
rng=np.random.default_rng(771204)
phases=[rng.uniform(0,2*pi,len(m)),2*pi*m*m/((1+np.sqrt(5))/2)**2,2*pi*m*m/np.sqrt(2)]
def predict(a,w):
    p=0.
    for S in range(-2*L,2*L+1):
        ps=[(N//2+i,N//2+S-i) for i in range(-L,L+1) if i<=S-i<=L]
        for j,(i,l) in enumerate(ps):
            for u,v in ps[j+1:]:
                d=w[i]+w[l]-w[u]-w[v];D=q[i]+q[l]-q[u]-q[v]
                p-= (1+(i!=l))*(1+(u!=v))*D*T*np.sinc(d*T/(2*pi))*np.imag(a[i]*a[l]*a[u].conj()*a[v].conj()*np.exp(-.5j*d*T))
    return p
def solve(a,w,g,dt):
    n=int(np.ceil(T/dt)); dt=T/n
    b=np.fft.ifft(a)*N; U=np.exp(-.5j*w*dt)
    E=lambda b: np.dot(w,abs(np.fft.fft(b)/N)**2)+g/2*np.mean(abs(b)**4)
    E0=E(b);maxE=0.;maxQ=0.
    for j in range(n):
        b=np.fft.ifft(U*np.fft.fft(b)); b*=np.exp(-1j*g*abs(b)**2*dt); b=np.fft.ifft(U*np.fft.fft(b))
        if j%32==0 or j==n-1:
            maxE=max(maxE,abs(E(b)-E0));maxQ=max(maxQ,abs(np.mean(abs(b)**2)-1))
    return np.dot(q,abs(np.fft.fft(b)/N)**2),maxE,maxQ
mxE=mxQ=mxerr=0.;count=0
for s in [-1,0,1]:
    r=(1+s*h*h)/4; w=2*(1-np.cos(k))+2*r*(1-q)
    for profile in [0,2]:
        A=(1+abs(m/L))**(-float(profile));A/=A.sum()
        for j,th in enumerate(phases):
            a=np.zeros(N,complex); a[ix]=np.sqrt(A)*np.exp(1j*th); p=predict(a,w)
            vals=[]
            for g,dt in [(1e-3,.01),(1e-4,.005)]:
                plus=solve(a,w,g,dt); minus=solve(a,w,-g,dt);count+=2
                mxE=max(mxE,plus[1],minus[1]);mxQ=max(mxQ,plus[2],minus[2]); vals.append((plus[0]-minus[0])/(2*g))
            err=abs(vals[-1]-p);mxerr=max(mxerr,err);assert err<2e-4*max(1,abs(p))
            print(s,profile,j, p,*vals,err)
print('count,max E,Q,abs derivative error',count,mxE,mxQ,mxerr)
~~~
Executed OPENBLAS_NUM_THREADS=1 python /tmp/sc77.py.

Manager handoff / RESUME HERE: band preparation and global coherence readout solve SC76's practical quartet-tomography requirement only at first order, with finite-N nonlinear cross-check and conservative bound. Does not establish universal stability or RH-related physical law. No notification. Audit ordered normalization and finite-N error; next, test whether a physical bandwidth can be generated autonomously rather than imposed, via independently evolving mode populations and conservation, with leakage vs narrow-band response as discriminator. Avoid more dispersion parameter sweeps without a new physical mechanism. No changes to old archives, shared board, gates, workflows or schedules.
