# PCE35 — autonomous loop flux: exact excited-state bifurcation and ground-state exclusion
2026-12-03. Cone Energy lane. Manager handoff; scoped CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Read root AGENTS 8db0201d, continuity protocol, BOARD through M36 (994bc4df79eb23e37388f1b77a9517a6925ee44b), PCE34 blob 927e53360ae3b2512063ad981c8a870c91ada332 (commit cbb0dfe4ac202430f211aee96b986596938a17c7), PA35 and SC30 magnetic plaquettes (16c976d21b2f5455d8f6d085eda87b642dc17971). PCE34 used static loop flux and elastic hopping; this run adds a canonical collective field degree of freedom, distinguishes absolute ground from prepared current-sector instability, and tests the instability on heterogeneous rings. PCE32 ground-state clique bound reused, not a separate discovery. SC30 used quantum compact flux with fixed graph spectral counting, not this semiclassical model. Historic discussions and other auxiliary records not exhaustively searched. Background: familiar persistent-current physics, e.g. https://doi.org/10.1103/PhysRevB.37.6050 (abstract checked); no literature priority claim. Previous project and schedules preserved, no board/gate/workflow edits.

## Independent physical model

L>=4 divisible by four, oriented cycle j->j+1 (indices modulo L). Complex wave amplitude a_j, fixed N=sum |a_j|², real signed elastic hopping coordinates x_j, mechanical momenta p_j, and real dimensionless total collective flux F with conjugate momentum P. Positive g_j,k_j,I_j,M,kappa. Use action units hbar=1. Hamiltonian
    H = sum_j [p_j²/(2I_j)+k_j x_j²/2] + P²/(2M)+kappa F²/2
        -2 sum_j g_j x_j Re(a_j* a_(j+1) exp(i F/L)).
Wave evolves by i adot=partial H/partial a*, mechanics and field by canonical Hamilton equations. Hermiticity and time independence conserve N,H exactly. Positive inductive field energy and reciprocal coupling are independently specified, no external flux bias or zeta/prime/golden input. F is a collective noncompact flux with inductive energy, not compact local gauge field: the uniform Peierls phase distribution is a specified physical synthetic coupling, not a time-dependent gauge transform of PCE34's single-edge prescription. No Gauss law or Maxwell continuum claimed. kappa has units energy per squared flux phase; M energy*time² per squared flux phase, g energy/displacement per normalized occupation, k energy/displacement², I energy*time²/displacement². Time units hbar/energy in dimensionless experiment.

Let w_j=g_j²/k_j, W=max w_j. Completing squares in x gives
    H = sum_j p_j²/(2I_j)+P²/(2M)+kappa F²/2
       + sum_j k_j/2 [x_j-2g_j Re(C_j)/k_j]²
       -2 sum_j w_j Re(C_j)²,
    C_j=a_j* a_(j+1) exp(iF/L).
For normalized probabilities b_j=|a_j|²/N on the cycle, sum b_j b_(j+1)<=1/4. Proof: if two nonadjacent occupied vertices exist, keeping their sum fixed makes the edge quadratic affine in their allocation; move all occupation to the maximizing endpoint without decreasing the quadratic. Repeat until support is a clique, hence at most two sites, with product <=1/4. Therefore H>=E0+kappa F²/2+P²/(2M), E0=-W N²/2, achieved by an equally occupied strongest bond at F=P=p=0, with x optimized. Absolute ground must have F=0. All finite-energy trajectories satisfy |F|<=sqrt(2(H-E0)/kappa). More generally for any finite simple graph the same zero-flux-ground argument uses Re(C)^2<=|a_i|²|a_j|²; the entire optimized bound is attainable with a nonnegative real wave at F=0 (if phase coupling vanishes there), without needing the cycle's explicit E0. This excludes spontaneous *absolute ground-state* flux from this one-wave signed elastic model; it does not exclude excited, fermionic, nonlinear matter-interaction or frustrated field-energy mechanisms. Inertias do not affect static ground or confinement.

## Autonomous flux instability at independently prepared quarter-turn winding

Prepare a_j=r exp(i q j), r=sqrt(N/L), q=pi/2, all x,p,F,P zero. Exact stationary state (H=0), no field drive, but excited above ground and winding deliberately prepared. In variables b_j=exp(-iqj)a_j, perturb around b=r. At linear order
    delta bdot_j=-r(g_j delta x_j - g_(j-1) delta x_(j-1)),
so Im delta b is frozen. The real wave perturbations are slaved to the spring/flux modes at nonzero eigenvalue. In particular for growing exponential or nonzero-frequency harmonic eigenvectors Im delta b=0. Define c_j=2g_j N/L². For the spring/field sector,
    I_j delta xddot_j = -k_j delta x_j - c_j delta F
    M delta Fddot = -kappa delta F - sum_j c_j delta x_j.
For arbitrary initial frozen imaginary-wave perturbations the first equation additionally has constant source 2g_j r(Im delta b_j - Im delta b_(j+1)); this does not change nonzero eigenvalues. Static stiffness block diag(k_j), offdiagonal c, bottom kappa. Its Schur complement gives exact threshold
    kappa_c = sum c_j²/k_j = (4N²/L⁴) sum_j w_j.
For kappa>kappa_c all spring/flux eigenfrequencies real, no exponential modes in full linearization (zero-wave directions may have secular drift; NOT claim nonlinear orbital stability). At equality a soft zero eigenvalue appears. For kappa<kappa_c exactly one negative squared spring/flux frequency, by Sylvester inertia and positive mass. Its positive growth rate lambda solves
    M lambda²+kappa = sum_j c_j²/(k_j+I_j lambda²).
The left-minus-right is strictly increasing in lambda²>=0, crosses zero once iff kappa<kappa_c. Reconstruct full growing mode by F=1, x_j=-c_j/(k_j+I_j lambda²), p_j=I_j lambda x_j, P=M lambda, delta b_j=-r(g_j x_j-g_(j-1)x_(j-1))/lambda. Sum real delta b=0, satisfying linear fixed norm. Thus a genuine field-generating exponential mode exists for arbitrary positive heterogeneous springs and inertias below a material-dependent threshold. Neither kappa_c nor its L scaling comes from arithmetic: bounded mean w and fixed total N give kappa_c=4N² mean(w)/L³; at fixed occupation per site nu=N/L, kappa_c=4nu² mean(w)/L. Actual inductive stiffness of a physical ring can also vary with size; no universal large-L limit without independent field calibration.

## Nonlinear selection in an exact invariant subspace, not full-system relaxation

For uniform g,k,I, the equal-x, equal-p, plane-wave q=pi/2 sector is invariant by translation symmetry: wave evolves only by global phase; x obeys common force. With fixed F, minimize mechanical potential over common x, giving x=-2g N sin(F/L)/(k L). The exact reduced potential is
    V(F)=kappa F²/2 -(2w N²/L) sin²(F/L).
This is static elimination for equilibria, not adiabatic substitution in the time equation. Put u=F/L and a=kappa/kappa_c (here kappa_c=4wN²/L³). Normalized V is a u² - sin²u. Global minimum in this invariant subspace lies in |u|<=pi/2 since any outside point can be reflected/translated to a smaller |u| with same sin². For a>=1, only u=0 minimizes (|sin u|<=|u|). For 0<a<1, two minima ±u with 0<u<pi/2 solve sin(2u)/(2u)=a, unique since sinc strictly decreases on (0,pi) (derivative numerator v cos v-sin v has derivative -v sin v<0). At bifurcation u²/(1-a)->3/2 by Taylor. Nonzero field branches thus exist as autonomous stationary solutions with optimized springs, even though true global ground has zero field. They depend continuously on independently measured kappa/w and on N,L. Within reduced mechanical sector positive Hessian at these nonzero minima follows from Schur complement and V''>0; no transverse nonlinear stability or generic convergence asserted. Hamiltonian evolution has no dissipative mechanism selecting a minimum. Winding is a preparation not a universal law, and signed springs are a special physical implementation.

Experimental discriminator: prepare a coherent quarter-turn phase pattern on L=4,8,12 resonators with near-zero reciprocal elastic hoppings; calibrate g,k,I, collective flux stiffness and inertia, and independent total action. Seed a small field/displacement perturbation and measure early exponential flux growth across kappa/kappa_c=1 and on both sides with varied masses. Test predicted mode shape and growth rate, then compare no-winding initial condition (which is not stationary at zero springs), uniform and heterogeneous controls, and a separately prepared low-energy dimer to test flux confinement. For uniform parameters measure the two stationary branches with feedback or controlled preparation, not presumed relaxation. Falsifiable, no field/wave laboratory evidence, no assertion of RH-specific physics or universal dimensionless ratio. This permits self-generated excited flux but rejects absolute-ground flux selection for this model. No major arithmetic-specific discovery; no routine notification.

## Executed numerical certificate
Local Python NumPy 2.3.5, SciPy 1.17.0. 135 stiffness eigensystems (L=4,8,12, uniform/power/random w, three repeats, five ratios); 81 unstable and 54 stable. In unstable cases maximum relative discrepancy of growing-rate-squared from independent scalar root 2.2125708795787537e-11. Stable squared frequencies positive. 810 arbitrary phase/spring/flux energy-bound tests, no violation. Nine full nonlinear Hamiltonian integrations, one per size and weight family, normalized epsilon=1e-6, four predicted e-foldings; lambda range .01613382175 to .20884663705, maximum relative measured flux growth-rate discrepancy 8.958356079169505e-8, maximum sampled absolute energy drift 1.5567836888805923e-19, norm drift 4.440892098500626e-16, no sampled field-energy-bound violation. Seven uniform invariant-sector equilibrium roots checked against a finite grid (analytic minimization above is proof, grid only sanity check): ratio .1,.3,.6,.9,.99,.999,.9999 gives u approximately 1.4261709472,1.1782205749,.8300174066,.3933415360,.1226589044,.03873564516,.01224763243. Last u²/(1-a)=1.50004500205. Uniform weight controls in heterogeneous mass/stiffness tests are uniform w only; exact uniform g,k,I stationary branch checks are scalar, not full nonlinear integrations of those branches. Seed, control ranges, tolerances and normalized units investigator-selected, not fitted. No independent resolution sweep or rigorous numerical enclosure; early growth test only, no late-time saturation claim. All assertions in following script executed locally, no CI replay claimed.

~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261203)
rows=[]; mxlam=mxstable=mxground=0.; cases=[]
for L in (4,8,12):
    for kind in ('uniform','power','random'):
        for rep in range(3):
            w={'uniform':np.ones(L),'power':np.arange(1,L+1.)**(-.5-.5*rep),'random':rng.uniform(.2,2,L)}[kind]
            k=rng.uniform(.5,2,L); I=rng.uniform(.5,2,L); M=float(rng.uniform(.5,2)); N=1.; r=np.sqrt(N/L); g=np.sqrt(w*k); c=2*g*N/L**2
            kc=np.sum(c*c/k)
            for ratio in (.2,.6,.9,1.1,1.8):
                kap=ratio*kc
                stiff=np.diag(np.r_[k,kap]);stiff[:-1,-1]=c;stiff[-1,:-1]=c
                mass=np.r_[I,M]; D=stiff/np.sqrt(mass[:,None]*mass[None,:]); mu=np.linalg.eigvalsh(D)[0]
                if ratio<1:
                    root=brentq(lambda z:M*z+kap-np.sum(c*c/(k+I*z)),0,kc/M,xtol=1e-15)
                    mxlam=max(mxlam,abs(root+mu)/root);assert mu<0 and abs(root+mu)/root<1e-9
                    if rep==0 and ratio==.6: cases.append((L,kind,k,I,M,g,kc,kap,np.sqrt(root)))
                else:
                    mxstable=max(mxstable,max(0.,-mu));assert mu>0
                rows.append((L,kind,ratio,float(mu)))
            for j in range(30):
                a=rng.normal(size=L)+1j*rng.normal(size=L);a/=np.linalg.norm(a)
                x=rng.normal(size=L); F=rng.normal(); kap=kc
                H=np.sum(k*x*x/2)-2*np.dot(g*x,np.real(a.conj()*np.roll(a,-1)*np.exp(1j*F/L)))+kap*F*F/2
                E0=-max(w)/2; gap=H-E0-kap*F*F/2;mxground=min(mxground,gap);assert gap>=-1e-12
maxE=maxN=maxrate=maxbound=0.; dynamics=[]
for L,kind,k,I,M,g,kc,kap,lam in cases:
    r=1/np.sqrt(L);c=2*g/L**2;x=-c/(k+I*lam*lam); db=-r*(g*x-np.roll(g*x,1))/lam
    eps=1e-6;b=r+eps*db;b=b/np.linalg.norm(b);a=b*np.exp(1j*np.pi/2*np.arange(L));z0=np.r_[a.real,a.imag,eps*x,eps*I*lam*x,eps,eps*M*lam]
    def rhs(t,z):
        a=z[:L]+1j*z[L:2*L];x=z[2*L:3*L];p=z[3*L:4*L];F,P=z[-2:];phase=np.exp(1j*F/L)
        hop=g*x*phase;da=1j*(hop*np.roll(a,-1)+np.roll(hop.conj()*a,1));coh=a.conj()*np.roll(a,-1)*phase
        return np.r_[da.real,da.imag,p/I,2*g*coh.real-k*x,P/M,-kap*F-2*np.dot(g*x,coh.imag)/L]
    t=np.linspace(0,4/lam,201);sol=solve_ivp(rhs,(0,t[-1]),z0,t_eval=t,rtol=1e-10,atol=1e-13,method='DOP853');assert sol.success
    Z=sol.y.T;a=Z[:,:L]+1j*Z[:,L:2*L];x=Z[:,2*L:3*L];p=Z[:,3*L:4*L];F,P=Z[:,-2],Z[:,-1];coh=a.conj()*np.roll(a,-1,axis=1)*np.exp(1j*F[:,None]/L)
    H=np.sum(p*p/(2*I)+k*x*x/2-2*g*x*coh.real,axis=1)+P*P/(2*M)+kap*F*F/2; E0=-max(g*g/k)/2
    rate=np.log(abs(F[-1]/F[0]))/t[-1];err=abs(rate/lam-1);maxrate=max(maxrate,err);maxE=max(maxE,np.max(abs(H-H[0])));maxN=max(maxN,np.max(abs(np.sum(abs(a)**2,axis=1)-1)));maxbound=max(maxbound,np.max(kap*F*F/2-(H-E0)))
    assert err<1e-3 and maxE<1e-8 and maxN<1e-8 and maxbound<1e-10
    dynamics.append((L,kind,lam,float(rate),float(F[-1])))
branch=[]
for ratio in (.1,.3,.6,.9,.99,.999,.9999):
    u=brentq(lambda u:np.sin(2*u)/(2*u)-ratio,1e-9,np.pi/2)
    V=lambda x:ratio*x*x-np.sin(x)**2
    grid=np.linspace(-np.pi,np.pi,10001); assert V(u)<=min(V(grid))+1e-12
    branch.append((ratio,u,u*u/(1-ratio),V(u)))
print('stiffness cases',len(rows),'max relative growth-squared error',mxlam,'max stable negative squared freq',mxstable,'energy bound minimum clipped at zero',mxground)
print('dynamics',dynamics,'max energy norm rate bound violation',maxE,maxN,maxrate,maxbound)
print('uniform branch ratio,u,u^2/(1-ratio),normalized energy',branch)
~~~

RESUME HERE: audit sign of reciprocal flux force, frozen imaginary perturbation, Schur complement and normalization. No repetition of generic material sweeps. Ground flux selector excluded; if pursuing excited branches, next pay transverse stability and actual receiver coherence without fixed winding, or retire this narrow mechanism in favor of independently calibrated field geometry. No arithmetic-specific law, lab validation, or independent manager audit yet.