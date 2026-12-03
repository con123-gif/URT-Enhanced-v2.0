# PCE34 — flux-controlled exact localization and linear instability of a reciprocal elastic wave triangle
2026-12-03. Cone Energy lane; scoped CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Preflight: AGENTS 8db0201d, continuity 61459cfd, BOARD 27d4a1a3 (M35), CONE_ENERGY 66f5f61a, PCE32 commit 99a62b0bc55fc6c92eca7021d0043c6ca5d8e5d8, PCE33 be93fc2c270e6c7b154c356501e68d888de76744 inspected. PCE1–3 previously used synthetic phase flux/rotors on trees, and PCE32–33 used elastic hopping on unfrustrated or triangle-free graphs; this extends the latter to the smallest nontrivial loop with gauge holonomy and shows when a stationary dimer loses linear stability. Not a repeat of the frequency ratio sweep; the earlier ratio route is retired. Background literature search found the familiar Peierls phase prescription (https://en.wikipedia.org/wiki/Peierls_substitution) and related electron-lattice models, e.g. https://arxiv.org/abs/0907.4343; no literature priority claim or comprehensive prior auxiliary note audit. No old project, board, workflow, gate or schedule edits.

## Exact model and physical result
Three sites, three independent signed real elastic coordinates x_e and momenta p_e. H = sum_e (p_e²/(2I_e)+k_e x_e²/2) - a† A(x) a, with A Hermitian, diagonal zero, A01=g1 x1, A12=g2 x2, A20=g3 x3 exp(i Phi); g,k,I positive. Fixed norm N=a†a>0, canonical i adot=-A a, xdot=p/I, pdot=a†(partial A/partial x)a-kx. N,H conserved by Hermiticity and autonomous Hamiltonian. Time units action/energy; g energy per displacement per normalized occupation, k energy/displacement², I energy*time²/displacement², w=g²/k energy per squared normalized occupation. Phi is a static externally calibrated dimensionless synthetic flux, not a dynamical gauge field; real signed x allows pi shifts of actual hopping loop phase. No zeta/prime/golden input. H bounded below at fixed N by completing squares; mechanical coordinates and momenta bounded at finite H. No relaxation or ground-state convergence assumed.

Set y_e=sqrt(k_e)x_e and R=||y||. For R>0 write u=y/R, ||u||=1. The largest eigenvalue L(u) of A for y=u is nonnegative, and minimization over wave at fixed N and p=0 gives R²/2-N R L(u). Minimize R>=0: R=N L(u), H_min=-N² max_u L(u)²/2. Characteristic polynomial for A(y=u) is
lambda³ - lambda sum_e w_e u_e² - 2 sqrt(w1 w2 w3) u1 u2 u3 cos Phi.
For optimizing one can choose signs so product times cos Phi is nonnegative. This maximizes the largest root, since for fixed sum of squares r² the positive largest root for nonnegative product is >=r, and increasing the constant product increases that root. Any negative product cannot produce a larger root: for lambda>=r the cubic with negative product is strictly positive. Write c=|cos Phi|.

Equal strengths w: r²=w, |u1u2u3|<=1/(3 sqrt(3)) with equality at equal magnitudes, hence
H_min = -(2/3) w N² cos²(arccos(c)/3).
Derive using lambda=2 sqrt(w/3) cos theta and cos(3 theta)=c at equal magnitude. At Phi=0 the coefficient is 2/3; at Phi=pi/2 it is 1/2. At exactly pi/2 ALL normalized bond directions have L²=w and hence a continuous ground-state manifold, not merely a single dimer; for unequal strengths, L²=sum w_i u_i² and the unique strongest bond is selected. This is an energy law, not a critical decay exponent.

For unique strongest W=w1>w2,w3 define
c_star = sqrt((W-w2)(W-w3)/(w2 w3)).
The exact dimer localization criterion is c<=c_star. To prove: lambda=sqrt(W)>=r, and the sign of the cubic there is the sign of
(W-w2)u2²+(W-w3)u3² - 2 c sqrt(w2 w3)|u1 u2 u3|.
For c<=c_star, AM-GM and |u1|<=1 make this expression nonnegative, strictly positive if u2 or u3 is nonzero (when both nonzero, |u1|<1). Monotonicity of cubic for lambda>=r gives L<=sqrt(W) with equality only for u=(±1,0,0). Conversely c>c_star: take u2,u3 small with u2/u3=sqrt((W-w3)/(W-w2)), u1 positive near one; choose signs optimally. Expression is negative, hence L>sqrt(W). This excludes all one- or two-edge maximizers in that regime: on a face product vanishes and L²<=W. The maximizing wave has nonzero occupation on all sites: otherwise the Rayleigh quotient of its occupied pair would be <=|g_e x_e|<=sqrt(W) at unit y. Thus exact ground-state delocalization for c>c_star, independent of inertias. If c_star>=1, no delocalized interval; if c_star<1, the transition is at arccos(c_star) in [0,pi/2]. No universal angle selected; weights measured independently, not fitted. Example power-law weights (1,1/sqrt(2),1/sqrt(3)) give c_star=sqrt((sqrt(2)-1)(sqrt(3)-1)), whereas (1,1/2,1/3) has c_star=sqrt(2)>1 and stays dimer-localized for all phases.

## Dynamical stability, not just static energy
Dimer stationary wave on sites 0,1 with amplitudes r0=sqrt(N/2) in the frame removing chemical rate -J, J=NW; x1=g1 N/k1, all other coordinates and momenta zero. At fixed norm remove global phase. Antisymmetric dimer wave frequency 2J and central spring sqrt(k1/I1) decouple as in PCE33. Outside site perturbation z=delta a2, normalized outer displacement vector q=(sqrt(k2) delta x2,sqrt(k3) delta x3), and corresponding canonical momenta P with kinetic term sum k_e P_e²/(2I_e). Remaining quadratic H in rotating frame is
J|z|² + ||q||²/2 -2 r0 Re[z* (sqrt(w2) q2+sqrt(w3) exp(i Phi) q3)] + sum k_e P_e²/(2I_e).
Complete square in z: static Schur stiffness S=I2-(1/W)[[w2,sqrt(w2w3)cos Phi],[sqrt(w2w3)cos Phi,w3]]. The diagonal entries are positive. Its determinant sign is positive, zero, negative according as c<c_star, c=c_star, c>c_star. For c<c_star the full remaining quadratic energy positive definite implies linear generator similar to real skew-symmetric (choose canonical rescaling of real wave quadratures, then conjugate by energy Hessian square root): purely imaginary eigenvalues. The full fixed-N dimer orbit is also energetically Lyapunov stable modulo phase, since strict isolated energy minimum in the quotient (two separated sign-related minima). At threshold isolated minimum still follows from strict global criterion, but a linear zero mode exists; no finite harmonic stiffness inferred there. For c>c_star one negative quadratic energy direction, not by itself sufficient for dynamical instability. Here exact determinant of the 6x6 linear generator at spectral parameter zero is J² det(S) k2 k3/(I2 I3), by block elimination or determinant of symplectic matrix times Hessian. Negative constant term of real monic characteristic polynomial forces a positive REAL root by intermediate value. Thus genuine exponential instability for every positive pair of independent inertias. No adiabatic approximation and no inference from finite numerics. The growth rate itself depends on inertia.

Physical test: coherent three-resonator network with reciprocal signed elastic hopping and calibrated static loop flux. Measure g,k separately, then compare ground-state bond occupation and low-amplitude perturbation growth of a prepared dimer versus Phi with fixed weights, repeated with different mechanical inertias. Threshold independent of inertias; growth rate not. Equal-weight, zero-flux, quarter-flux (Phi=pi/2), randomized and power-law stiffness controls. At pi/2 equal strengths yield flat energy directions, distinct from the generic unique-bond case. A constant carrier term proportional to N shifts H without changing reduced dynamics, so no unbounded negative carrier energy implied. Changing flux during a run can do external work; all simulations fix flux per run. No laboratory data, no dynamically selected flux, no claim of arithmetic or RH hierarchy. Static external Phi and weights prevent identification with a universal physical constant.

## Executed numerical certificate
Local Python/NumPy/SciPy, 325 independent six-dimensional eigensystems: 178 stable and 147 unstable; maximum stable real eigenvalue part 1.1102230246251565e-15; max scaled determinant error 6.09660472264743e-15. 1,625 bounded optimization starts: max stable optimum error 4.440892098500626e-16, smallest detected unstable gain 3.999183718073063e-05; six optimizer warnings (no claim all starts converged, theorem not reliant on optimizer). 357 sampled equal-weight checks plus 17 exact candidate eigenvalues; max equal candidate discrepancy 1.3322676295501878e-15. Six full nonlinear Hamiltonian integrations from unstable eigenvector, max sampled energy drift 8.881784197001252e-16, action drift 7.771561172376096e-16, relative growth rate error 1.5612966253186755e-08. All final assertions passed in local sandbox. Controls, solver tolerances, initial perturbations and seed investigator chosen, not fitted; no CI run claimed. Code as executed (unused variables retained):
~~~python
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261203)
# weights on edges 01,12,20. phase only on 20, positive physical spring coordinates may be signed.
def A(y,w,phi):
    a,b,c=np.sqrt(w)*y
    return np.array([[0,a,c*np.exp(-1j*phi)],[a,0,b],[c*np.exp(1j*phi),b,0]])
def peak(y,w,phi):
    return np.linalg.eigvalsh(A(y,w,phi))[-1]**2
def yvec(t):
    return np.array([np.cos(t[0]),np.sin(t[0])*np.cos(t[1]),np.sin(t[0])*np.sin(t[1])])
def lin(w,phi,I,N=1):
    W=w[0]; J=N*W; r=np.sqrt(N/2); g=np.sqrt(w[1:])
    C=np.array([g[0],g[1]*np.exp(1j*phi)])
    L=np.zeros((6,6)); L[0,1]=J; L[1,0]=-J
    L[0,2:4]=-r*C.imag; L[1,2:4]=r*C.real
    L[2:4,4:6]=np.diag(1/I); L[4:6,2:4]=-np.eye(2)
    L[4:6,0]=2*r*C.real; L[4:6,1]=2*r*C.imag
    S=np.eye(2)-np.real(np.outer(C.conj(),C))/W
    return L,S
ws=[np.array([1.,2.**-p,3.**-p]) for p in [.1,.25,.5,1.,2.]]+[np.r_[1.,np.sort(rng.uniform(.15,.99,2))[::-1]] for _ in range(20)]
phases=np.linspace(0,np.pi/2,13)
counts=[0,0]; maxstable=0.; mindet=1.; maxdet=0.; maxopt=0.; mingain=1.; warns=0; maxiso=0.; cases=[]
for w in ws:
    W,b,c=w; crit=np.sqrt((W-b)*(W-c)/(b*c))
    for phi in phases:
        C=abs(np.cos(phi)); stable=C<crit; unstable=C>crit
        if abs(C-crit)<1e-9:continue
        I=np.exp(rng.uniform(-3,3,2)); L,S=lin(w,phi,I)
        eig=np.linalg.eigvals(L); grow=max(eig.real)
        pred=W**2*np.linalg.det(S)/np.prod(I)
        maxdet=max(maxdet,abs(np.linalg.det(-L)-pred)/max(1,abs(pred)))
        if stable:
            counts[0]+=1;maxstable=max(maxstable,grow);assert grow<1e-8
        else:
            counts[1]+=1;assert grow>1e-7
            cases.append((w,phi,I,grow))
        starts=[(0,0),(np.pi/2,np.pi/4),(.2,np.pi/4),(np.pi/4,.2),(np.pi/4,1.3)]
        results=[minimize(lambda t:-peak(yvec(t),w,phi),x,bounds=[(0,np.pi/2)]*2,method='L-BFGS-B',options={'ftol':1e-14,'gtol':1e-9,'maxiter':300}) for x in starts]
        warns+=sum(not z.success for z in results);v=max(-z.fun for z in results)
        if stable:
            maxopt=max(maxopt,abs(v-W));assert abs(v-W)<1e-9
        else:
            mingain=min(mingain,v-W);assert v>W+1e-9
for phi in np.linspace(0,np.pi/2,17):
    w=np.ones(3); ref=4/3*np.cos(phi/3)**2
    for t in [np.array([np.arccos(1/np.sqrt(3)),np.pi/4])]+[rng.uniform(0,np.pi/2,2) for _ in range(20)]:
        val=peak(yvec(t),w,phi);assert val<=ref+1e-12
    y=np.ones(3)/np.sqrt(3);maxiso=max(maxiso,abs(peak(y,w,phi)-ref))
maxE=0.;maxN=0.;maxrate=0.
for w,phi,I,grow in [cases[i] for i in np.linspace(0,len(cases)-1,6,dtype=int)]:
    L,S=lin(w,phi,I);ev,V=np.linalg.eig(L);v=V[:,np.argmax(ev.real)].real;v/=np.linalg.norm(v)
    eps=1e-6;d=eps*v;g=np.sqrt(w);II=np.r_[1.,I];J=w[0]
    a=np.array([1/np.sqrt(2),1/np.sqrt(2),d[0]+1j*d[1]],complex);a/=np.linalg.norm(a)
    x=np.r_[g[0],d[2:4]];p=np.r_[0.,d[4:6]];z0=np.r_[a.real,a.imag,x,p]
    def rhs(t,z):
        a=z[:3]+1j*z[3:6];x=z[6:9];p=z[9:12]
        da=-1j*(J*a-A(x,w,phi)@a)
        f=2*g*np.real(np.array([a[0].conj()*a[1],a[1].conj()*a[2],a[2].conj()*a[0]*np.exp(1j*phi)]))
        return np.r_[da.real,da.imag,p/II,f-x]
    ts=np.linspace(0,4/grow,201);sol=solve_ivp(rhs,[0,ts[-1]],z0,t_eval=ts,rtol=2e-11,atol=2e-13,method='DOP853');assert sol.success
    Z=sol.y.T;a=Z[:,:3]+1j*Z[:,3:6];x=Z[:,6:9];p=Z[:,9:12]
    energy=np.array([np.sum(pp**2/(2*II)+xx**2/2)-np.real(aa.conj()@A(xx,w,phi)@aa) for aa,xx,pp in zip(a,x,p)])
    norm=np.sum(abs(a)**2,axis=1);maxE=max(maxE,np.max(abs(energy-energy[0])));maxN=max(maxN,np.max(abs(norm-norm[0])))
    obs=np.linalg.norm(np.c_[a[:,2].real,a[:,2].imag,x[:,1:],p[:,1:]],axis=1)
    rate=np.log(obs[-1]/obs[0])/ts[-1];maxrate=max(maxrate,abs(rate/grow-1));assert abs(rate/grow-1)<.002
print('stable unstable',counts,'max stable Re',maxstable,'det error',maxdet,'max stable optimization error',maxopt,'min unstable gain',mingain,'optimizer warnings',warns,'equal case discrepancy',maxiso)
print('six trajectories energy/norm/rate discrepancies',maxE,maxN,maxrate)
~~~

RESUME HERE: manager audit exact criterion and real-root argument. Result is an inertia-independent *stability boundary* and gauge-frustration energy control, not a universal protected frequency ratio. Do not repeat phase/stiffness sweeps. Retire static loop flux as an autonomous arithmetic selector. If proceeding on this model, replace externally calibrated Phi by a canonical flux coordinate with independently justified physical field energy; examine whether ground-state minimization actually selects a nontrivial holonomy or whether diamagnetic alignment excludes it, including a conservation-based control. Distinguish flux coordinate from matter-relative phases and don't assume true electromagnetic gauge invariance. No substantial arithmetic-specific discovery, no user notification warranted. Prior records preserved; independent audit pending.
