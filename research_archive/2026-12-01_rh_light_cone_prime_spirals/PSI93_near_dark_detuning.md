# PSI93 — near-dark lifetimes from signed subchain detuning
2026-12-06. Manager handoff. THEOREM within specified conservative wave model / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. No fundamental RH law or priority claim. Continuation of PSI92, exact commit c3632827b28a4cb939555de84a37227251e31137, full patch retrieved. AGENTS.md read; BOARD, SPIRAL_INTERACTIONS, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL opening excerpts retrieved; latest complete board, CI and historical full conversation not retrieved. User's separate research directive takes precedence for this project; no Cathedral registry, queue, gate, workflow or shared board edits.

## Model and exact local theorem
Use PSI92's N=m-1 root oscillators with dimensionless squared-frequency block 3I+eps(A+eta V), uniform A offdiagonal 1/2, diagonal zero, V=diag(v_i) real. A semi-infinite uniform lead has diagonal 3 and offdiagonal -1, and joins root l through -sqrt(eps delta). eps,delta positive. Unit physical time sqrt(mass/k0), eigenvalue z in units k0/mass. Require eps(||A+eta V||+delta)<2, ensuring positive stiffness by Schur complement and excluding exterior/edge bound states as in PSI92. Full Hamiltonian energy conserved, no damping introduced. Write z=3+eps y; the continued lead surface resolvent near band interior is g(y)=(eps*y-i*sqrt(4-eps^2*y^2))/2, branch positive square root on real interior. Continued projected root inverse is yI-A-eta V-delta*g(y)e_l e_l^T.

Take j with m dividing jl (j=1,...,m-1), a=cos(theta), theta=pi*j/m, l>=2 and r=m-l>=2. The normalized dark eigenvector has zero at attachment and is a combination of normalized left/right isolated subchain eigenvectors L,R at a. Choose their signs so couplings b_L=sin(theta)/sqrt(2l), b_R=sin(theta)/sqrt(2r) positive, B=sqrt(b_L^2+b_R^2). Then D=(b_R L-b_L R)/B. These subchain eigenvectors have squared entries w_L(i)=2/l sin^2(theta*i), i=1,...,l-1, and w_R(i)=2/r sin^2(theta*i), i=1,...,r-1 (coordinate increasing from attachment or from far end gives the same squares). Let d_L=<L,VL>, d_R=<R,VR>.

At eta=0 the continued inverse has a simple kernel D: any vector solving (aI-A-delta*g(a)P_l)q=0 has zero component at l by imaginary part, hence belongs to the simple Hermitian eigenspace. The left kernel is D^T, and D^T(d/dy inverse)D=1, so the implicit analytic simple pole branch y(eta), q(eta) exists locally, with q(0)=D. It may remain an exact real bound-state pole for exceptional perturbations. First-order projection on D gives y'= (b_R^2 d_L+b_L^2 d_R)/B^2; projection of differentiated equation on L gives b_L q'_l=(y'-d_L)b_R/B. Therefore
q'_l=C(d_R-d_L), C=b_L*b_R/B^3.
Neither radiation strength nor lead dispersion enters this signed first-order amplitude. A common-mode shift cancels. For any normalized pole vector q, the scalar imaginary-part identity is exact:
-Im y = delta*(-Im g(y))*|q_l|^2.
Consequently
-Im y(eta)=delta*(-Im g(a))*eta^2 C^2(d_R-d_L)^2+O(eta^3),
C^2=2*l^2*r^2/(m^3 sin^2(theta)).
The real carrier pole frequency is sqrt(k0/mass)*sqrt(3+eps*y); leading energy decay rate of its resonance envelope is sqrt(k0/mass)*eps*(-Im y)/sqrt(3+eps*a). This is a resonance linewidth, not a theorem of exact exponential long-time decay of the entire conservative system; branch-cut tails and excitation overlap can matter. If d_L=d_R, q_l=O(eta^2) and linewidth O(eta^4) (could vanish identically). Center attachment l=r and reflection-even perturbation preserves every initially odd mode exactly by symmetry. Reflection-odd perturbations instead add detunings with opposite sign. For arbitrary small perturbations, the phase-sensitive observable is signed left/right detuning, not total disorder norm. Independent continuous diagonal disorder generically destroys exact dark modes (PSI92); the width coefficient is a continuous linear-functional square. Finite-time primality signatures are not equivalent to exact permanent confinement.

## Gaussian disorder prediction and limits
For independent standard normal v_i, at fixed m,l,j, C(d_R-d_L) is exactly centered normal with variance
S^2 = (3+1_{2j=m})*l*r/(m^2*sin^2(theta)).
Proof: squared normalized subchain weights sum to 3/(2l) for left and 3/(2r) for right, except theta=pi/2 where sums are 2/l and 2/r. Sum sin^4 via elementary finite geometric series (theta*l and theta*r integer multiples of pi). Independence and C^2 yield formula. Gaussian inputs are unbounded; positivity holds for all sufficiently small eta for each fixed draw, not uniformly over all draws. The normalized limiting linewidth has chi-square one-degree distribution; averaging the *pole exponential* yields E exp(-u Z^2)=(1+2u)^(-1/2), Z standard normal, u=physical rate coefficient times eta^2 t. This algebraic ensemble envelope arises despite each individual generic linewidth being positive. Not a proof that exact full conservative survival obeys this formula uniformly in t or eta; Gaussian draws are controls, not autonomous dynamics. Derivation requires fixed finite m, fixed interior dark a and sufficiently small eta; no uniformity near band edges or growing m. The universal 1/2 ensemble exponent is produced by a single random signed cancellation, independent of prime logs, golden ratio or RH. Model-specific non-identifiability, not a falsification of RH itself.

## Independent observable and controls
Build fixed-end grounded 11- or 17-root equal-mass chain, attach lead at l=4 or l=6 (m=12 or 18), excite a former dark mode. Measure isolated left and right subchain frequency shifts by temporarily disconnecting at l; reconnect and measure radiative linewidth. Plot linewidth vs squared difference of subchain shifts at small eta; calibrate lead surface spectral density independently. Compare same-amplitude common shift, mirror-even at center, mirror-odd, independent random onsite, quadratic ramp, golden binary rotation and shuffled binary control. Hold eps/delta constant and measure full outgoing energy plus remaining root energy; distinguish resonance window from late-time reflections and tails. Prediction: equal first-order shifts suppress leading linewidth, with quartic or higher order residual; mirror-even exactly protects central odd modes. No prime or zeta frequencies prescribed. Generic quasi-BIC inverse-square quality scaling and symmetry protection are already known, e.g. https://arxiv.org/abs/1911.03612 and https://www.nature.com/articles/s41377-025-01843-9 ; chain disorder literature shows other regimes too, https://arxiv.org/abs/2503.23080 . These sources were checked at abstract/search-result level, not full-text priority search. No scientific novelty claim. The explicit finite-chain coefficient and Gaussian controls are this session's derivation, not a new law.

## Executed certificate
Local container Python NumPy/SciPy, seed 9301. 1,644 continued pole calculations (6 geometries, each initially dark j, 5 or 7 perturbation profiles, 2 lead settings, 3 eta), 426 protected common/even cases. Max absolute node amplitude/eta prediction discrepancies at eta .001,.0001,.00001: .017524057773450008, .001744667271314504, .000174388392331859. Corresponding max width/eta^2 coefficient discrepancies (computed from node amplitude to avoid subtractive roundoff): .05557585186103253, .0047719957455676365, .0004693407546199069. Exact imaginary identity max absolute discrepancy 8.421722751562611e-16. All assertions passed. Mean predicted node susceptibility (one seed, selected geometries, not standardized profile variances): Gaussian 3.898080337929122, golden .05892255892255893, shuffled .748737373737373, ramp 2.5899231512657446, common 2.067646861124402e-31, even 5.223299293981708e-30, odd 4.426362176422672. No golden advantage inference: same coefficient is fully explained by signed weighted detuning, profiles not variance matched except golden/shuffle. Gaussian ensemble 300,000 draws in five configurations; 20 rescaled exponential means; max relative variance error .00949113861052564, max absolute survival error .002203072743607648. No interval-certified eigenvalues, direct time propagation, laboratory or independent audit; fixed finite cases only. Numerical fixed-point branch selection checked by residual; theorem uses local simple branch, not global pole classification.

Replay (executed):
~~~python
import numpy as np
from scipy.linalg import eig
rng=np.random.default_rng(9301)
phi=(1+np.sqrt(5))/2
def g(y,eps):
    z=eps*y
    return (z-1j*np.sqrt(4-z*z))/2

def pole(A,l,v,a,eta,eps,delta):
    B=A+eta*np.diag(v);y=complex(a)
    for it in range(30):
        C=B.astype(complex);C[l-1,l-1]+=delta*g(y,eps)
        w,Q=eig(C);i=np.argmin(abs(w-a));yn=w[i];q=Q[:,i]
        if abs(yn-y)<2e-14: break
        y=yn
    assert abs(yn-y)<2e-14
    assert np.linalg.norm((B+delta*g(yn,eps)*np.diag(np.arange(len(v))==l-1))@q-yn*q)<1e-11
    return yn,q

maxerr={};maxwidth={};maxidentity=0; count=0; mirror=0; control={}
for m,l in [(12,4),(12,6),(18,6),(18,9),(30,10),(30,15)]:
    n=m-1;r=m-l;jj=np.arange(1,m);A=np.diag(np.full(n-1,.5),1)+np.diag(np.full(n-1,.5),-1)
    gold=np.floor((jj+1)/phi)-np.floor(jj/phi);v0=rng.normal(size=n)
    cases={'gaussian':v0,'golden':gold,'shuffled':rng.permutation(gold),'ramp':(jj/m)**2,'common':np.ones(n)}
    if l==r: cases.update(even=(v0+v0[::-1])/2,odd=(v0-v0[::-1])/2)
    for j in range(1,m):
        if j*l%m:continue
        th=np.pi*j/m;a=np.cos(th);wl=2/l*np.sin(th*np.arange(1,l))**2;wr=2/r*np.sin(th*np.arange(1,r))**2
        bl=np.sin(th)/np.sqrt(2*l);br=np.sin(th)/np.sqrt(2*r);C=bl*br/(bl*bl+br*br)**1.5
        for name,v in cases.items():
            DL=wl@v[:l-1];DR=wr@v[l:];pred=abs(C*(DR-DL))
            for eps,delta in [(.25,.1),(.5,.5)]:
                for eta in [1e-3,1e-4,1e-5]:
                    y,q=pole(A,l,v,a,eta,eps,delta);amp=abs(q[l-1])
                    maxerr[eta]=max(maxerr.get(eta,0),abs(amp/eta-pred))
                    width=-y.imag; gamma=delta*(-g(a,eps).imag)*pred**2
                    maxwidth[eta]=max(maxwidth.get(eta,0),abs(delta*(-g(y,eps).imag)*(amp/eta)**2-gamma))
                    maxidentity=max(maxidentity,abs(width-delta*(-g(y,eps).imag)*amp**2));count+=1
                    if name in ('even','common'):
                        assert amp<1e-11;mirror+=1
                    if eta==1e-5:
                        control.setdefault(name,[]).append(pred**2)
print('pole tests',count,'protected tests',mirror,'amplitude errors',maxerr,'width coefficient errors',maxwidth,'width identity error',maxidentity)
print('mean node susceptibility by control',{k:float(np.mean(v)) for k,v in control.items()})
assert maxerr[1e-5]<maxerr[1e-4]<maxerr[1e-3] and maxerr[1e-5]<.003
assert maxwidth[1e-5]<maxwidth[1e-4]<maxwidth[1e-3] and maxidentity<1e-11
maxvar=0;maxsurv=0;ns=0
for m,l,j in [(12,4,3),(12,6,6),(18,6,3),(30,10,3),(30,15,14)]:
    r=m-l;th=np.pi*j/m;wl=2/l*np.sin(th*np.arange(1,l))**2;wr=2/r*np.sin(th*np.arange(1,r))**2
    C=(np.sin(th)/np.sqrt(2*l))*(np.sin(th)/np.sqrt(2*r))/(np.sin(th)**2*m/(2*l*r))**1.5
    var=(4 if 2*j==m else 3)*l*r/(m*m*np.sin(th)**2)
    assert abs(C*C*(wl@wl+wr@wr)-var)<1e-12
    v=rng.normal(size=(60000,m-1));a=C*(v[:,l:]@wr-v[:,:l-1]@wl)
    err=abs(np.mean(a*a)/var-1);maxvar=max(maxvar,err);assert err<.025
    for u in [.1,1,10,100]:
        actual=np.mean(np.exp(-u*a*a/var));expected=1/np.sqrt(1+2*u);maxsurv=max(maxsurv,abs(actual-expected));assert abs(actual-expected)<.008;ns+=1
print('Gaussian samples',5*60000,'survival evaluations',ns,'max relative variance error',maxvar,'max survival error',maxsurv)
~~~

## Resume here
Manager: signed detuning yields a specific phase-sensitive stability control; one-channel Gaussian ensemble half-power is not a critical-line law. Next derive independent multiple-lead leakage covariance rank and test whether changing lead geometry changes the ensemble decay exponent while preserving exact energy conservation. Seek arithmetic observable beyond prescribed divisibility, not further generic half-power fits. Previous research and schedules unchanged. No routine notification requested.
