# PS98 — radiation rank does not count protected modes in a degenerate hyperbolic cusp

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact reduced-model symmetry and leading-order resonance criterion. Numerical certificate local only. P1/G1 OPEN. No fundamental discovery notification. Manager audit requested.

Preflight: root AGENTS; state 91e1c96f; research log 4fccb595 (head); protocol ca67d897; continuity 61459cfd; CI summary 3e80f95a (05:17, unrelated PASS); BOARD.md head; PS97 source at commit 8bedbf918da86f1b59aac78ac045dfef92624fa4. Separate RH project per user direction; no old gates/workflows/board/registry modified. Conversation recovery found Nov 30 cusp scattering and energy caveat, Dec 1 signed interference obstruction, Dec 2 gauge phase measurements, P-G56 geometric resonance degeneracy lifted by anisotropy and P-G84 transverse instability of nonradiating compact waves. No prior specific two-degenerate-cusp radiation-rank calculation retrieved; historical recovery remains partial. PS97 derived single-channel pole/flux and quadratic width. Here we instead test whether collective modes escape that decay under a single open channel. Established background: Friedrich and Wintgen, Phys Rev A 32, 3231 (1985), https://doi.org/10.1103/PhysRevA.32.3231. This is known BIC physics, not a novelty claim.

## Model and physical discriminator

Use PS97 geometry and units (curvature radius ell, wave speed c, frequency unit c/ell), with two closed cusp channels corresponding to first cosine/sine Fourier modes. Canonical real scalar vector satisfies u_tt=-Hu, H=-d_x^2+V. Neumann at x=0, core 0<=x<=L=2. Core potential has diagonal (1/4,1,1), open-to-closed entries g*c1(x), g*c2(x), no direct closed mixing. Cusp x>=L has V=diag(1/4,1/4+a^2 exp(2(x-L)),1/4+a^2 exp(2(x-L))), a=2pi. This uses actual cusp Fourier potentials, but a designed core, not the full modular surface. V positive for tested profiles and couplings; canonical conserved energy 1/2 integral (|u_t|^2+|u_x|^2+u^T V u), outgoing flux -u_t^T u_x. Essential spectrum [1/4,infinity) since only open channel is asymptotically free, closed channels confining, core compact. All profiles have sum of mean-square couplings equal to 1. No arithmetic or zeta data supplied.

The pair of uncoupled bound modes has common squared frequency z0=1.5341828489540168. Let k=sqrt(z0-1/4), q=sqrt(z0-1), psi(x)=cos(qx) on core, continued into closed cusp by decaying Bessel solution. N=integral |psi|^2 including cusp. If the core reflection symmetry forbids coupling to the odd sine mode, c2=0 and the odd mode is exactly trapped (BIC), even though its frequency exceeds threshold. More generally if coupling vector has constant direction for every x, a constant orthogonal rotation splits off an exactly uncoupled closed channel; degeneracy of the two closed operators is essential. This gives exact all-g decoupling, not just a vanishing leading-order width. Symmetry-protected odd mode physically requires full device reflection symmetry; accidental constant coupling direction is a separate control.

For generic profiles, eliminate the open channel using its outgoing resolvent at z0. On 0<=x,y<=L the Green kernel of d_x^2+k^2 with Neumann at 0 and outgoing at L is
G(x,y)=cos(k min(x,y))*exp(i k max(x,y))/(i k).
It has derivative jump +1 at x=y and satisfies both boundary conditions. Its imaginary part is -cos(kx)cos(ky)/k. The degenerate leading eigenvalue shifts are z=z0+g^2 eig(S)+O(g^4), when S has simple eigenvalues, where
S_ij=(1/N) integral_0^L integral_0^L c_i(x)psi(x) G(x,y) c_j(y)psi(y) dxdy = A_ij-i v_i v_j,
v_i=integral_0^L c_i(x)psi(x)cos(kx)dx/sqrt(k N), A real symmetric.
Derivation: u_open=g G sum_i c_i psi b_i+O(g^3); project closed equation (z-Hclosed)u_i=g c_i u_open onto psi; all other closed states are separated from z0, so their correction is O(g^2). Outgoing analytic continuation near positive k and the simple closed matching root justify finite-dimensional analytic Schur reduction. With simple eig(S), apply implicit function theorem to the reduced matrix divided by g^2, using g^2 as parameter. For any eigenvector b, Im eig(S)=-|v^T b|^2/||b||^2. For v nonzero a real eigenvalue occurs exactly when the one-dimensional nullspace of v^T is invariant under A, equivalently b_bright^T A b_dark=0. Thus rank-one loss and two degenerate bare levels do NOT guarantee a nondecaying eigenmode. The initially dark combination generally rotates into the bright channel through the reactive part of the *same* wave interaction. For generic nonzero mixing both widths are quadratic in g: Gamma=-2 Im sqrt(z)=-g^2 Im eig(S)/sqrt(z0)+O(g^4). A leading real shift does not alone guarantee an exact BIC; the symmetry case above does.

Physical experiment: fabricate/simulate three-mode conservative guide with the same cusp and degenerate first transverse pair, equal RMS mixing and fixed threshold. Calibrate bare frequencies and coupling spatial profiles before measuring linewidths, prepare the symmetry-odd mode directly (it is invisible from open-port excitation in the symmetric case). Compare proportional couplings against distinct spatial envelopes. Measure emitted flux and decay of localized field; independently predict leading width from the Green kernel. Restoring units multiplies Gamma by c/ell. A single radiation port does not fix the number of long-lived modes; preserving a full spatial symmetry rather than simply cancelling one on-shell amplitude matters. Need monitor finite-length leakage, other transverse channels, imperfections, linewidth resolution, late-time continuum tails and absorption. No time-domain evolution or lab measurement claimed.

## Execution receipt

Python local container, NumPy/SciPy/mpmath. Independent double midpoint quadrature at 1200 points (no rigorous error bound), finite closed-tail norm quadrature and backward ODE. Full three-channel matching determinant solved at complex z independently of quadrature, using predicted shifts only as initial guesses. All four profiles at g=.04,.02,.01,.005, two roots each (32 total final roots). Checked potential positive, rank-one imaginary-part identity to 1e-12, matching residual and root separation, both exact dark controls and finite widths in nonproportional controls. Initial attempt at g=.08 failed the fixed .004 tolerance on shift coefficient (error about .00512), expected outside smaller perturbative regime; preserved here, removed that coupling rather than relax tolerance. Final all assertions passed.

N=1.0748363187574945. Leading shifts:
symmetry and proportional: 0.94084395-0.45818819i, 0 (to rounding).
power: -0.00850240-0.00748359i, 0.99891577-0.64538553i; bright-dark reactive mixing 0.1277879672.
seeded random: 0.84938397-0.38478793i, -0.00229832-0.00051276i; mixing 0.03407831027.
At g=.005, measured Gamma/g^2: symmetry/proportional bright .36989908, dark zero to numerical precision; power .006041882 and .521027683; random .310643251 and .00041397657. Power and random narrower modes remain quadratic rather than exactly dark, even at identical bare frequency and threshold. Maximum dark control open amplitude at final couplings <1e-8, numerical negative widths near rounding zero not instabilities. Numerically checked examples, not interval-certified general absence of embedded eigenvalues beyond the two near z0. Profile, length, bare core potential, seed, coupling values and asymptotic regime investigator-selected; not self-selected geometry. No assertion that this falsifies RH-as-physics in general. Conventional Friedrich-Wintgen mechanism.

Replay executed final script as ps98.py with OPENBLAS_NUM_THREADS=1 python ps98.py:

~~~python
import numpy as np
from scipy.linalg import expm
from scipy.optimize import root,brentq
from scipy.integrate import simpson,solve_ivp
import mpmath as mp
mp.mp.dps=24
L=2.; a=2*np.pi; rng=np.random.default_rng(981206)
def cusp(z,r=0):
    x=mp.mpf(a)*mp.exp(r); nu=1j*mp.sqrt(complex(z)-.25)
    f=mp.besselk(nu,x); fp=-x*(mp.besselk(nu-1,x)+mp.besselk(nu+1,x))/2
    return complex(f),complex(fp)
def m(z,r=0):
    f,d=cusp(z,r);return d/f
def normtail(z):
    rs=np.linspace(0,1.6,1601)
    sol=solve_ivp(lambda r,y:[y[1],(.25+a*a*np.exp(2*r)-z)*y[0]],[rs[-1],0],[1+0j,m(z,rs[-1])],rtol=1e-11,atol=1e-12,dense_output=True)
    assert sol.success
    return simpson(abs(sol.sol(rs)[0]/sol.y[0,-1])**2,x=rs)
z0=brentq(lambda z: (-np.sqrt(z-1)*np.sin(np.sqrt(z-1)*L)-m(z).real*np.cos(np.sqrt(z-1)*L)),1.1,1.8)
k=np.sqrt(z0-.25);q=np.sqrt(z0-1);N=L/2+np.sin(2*q*L)/(4*q)+np.cos(q*L)**2*normtail(z0)
# midpoint quadrature: independent Green-kernel self energy, no pole fitting
n=1200;x=(np.arange(n)+.5)*L/n;dx=L/n
G=np.cos(k*np.minimum.outer(x,x))*np.exp(1j*k*np.maximum.outer(x,x))/(1j*k)
flat=np.ones(4); power=1/(1+np.array([.25,.75,1.25,1.75])**2); random=rng.uniform(.5,1.5,4)
def normalize(p):return p/np.sqrt(np.mean(p*p))
profiles={'symmetry':np.c_[flat,np.zeros(4)],'proportional':np.c_[flat,flat]/np.sqrt(2),'power':np.c_[flat,normalize(power)]/np.sqrt(2),'random':np.c_[flat,normalize(random)]/np.sqrt(2)}
def sigma(p):
    F=np.repeat(p,n//4,axis=0)*np.cos(q*x[:,None]);v=dx*(F.T@np.cos(k*x))/np.sqrt(k*N)
    S=dx**2/N*(F.T@G@F)
    assert np.max(abs(S.imag+np.outer(v,v)))<1e-12
    dark=np.array([-v[1],v[0]])/np.linalg.norm(v);bright=v/np.linalg.norm(v)
    mix=abs(bright@S.real@dark)
    return np.linalg.eigvals(S),mix,v

def port(z,g,p):
    Q=np.vstack([np.eye(3),np.zeros((3,3))]).astype(complex)
    for c in p:
        V=np.diag([.25,1.,1.]);V[0,1:]=g*c;V[1:,0]=g*c
        assert np.linalg.eigvalsh(V)[0]>0
        A=np.block([[np.zeros((3,3)),np.eye(3)],[V-z*np.eye(3),np.zeros((3,3))]])
        Q=expm(A*L/len(p))@Q
    B=Q[3:]-np.diag([1j*np.sqrt(z-.25+0j),m(z),m(z)])@Q[:3]
    return B,Q

def pole(g,p,s):
    def f(y):
        z=z0+g*g*complex(*y);B,_=port(z,g,p)
        D=B[1:,1:]-np.outer(B[1:,0],B[0,1:])/B[0,0]
        v=np.linalg.det(D/g**2);return [v.real,v.imag]
    r=root(f,[s.real,s.imag],tol=1e-10);assert np.linalg.norm(f(r.x))<2e-7
    z=z0+g*g*complex(*r.x);B,Q=port(z,g,p);_,_,vh=np.linalg.svd(B);v=vh[-1].conj();w=Q@v
    assert np.linalg.norm(B@v)<1e-8
    return complex(*r.x),abs(w[0]),-2*np.sqrt(z).imag/g**2
print('z0,N',z0,N)
for name,p in profiles.items():
    vals,mix,v=sigma(p); print(name,'Sigma eigenvalues',vals,'mix',mix,'v',v,flush=True)
    for g in [.04,.02,.01,.005]:
        results=[pole(g,p,s) for s in vals]; print(g,results,flush=True)
        assert max(abs(t[0]-s) for t,s in zip(results,vals))<.004
        if name in ['symmetry','proportional']:
            assert min(abs(t[2]) for t in results)<1e-8 and min(t[1] for t in results)<1e-8
        else:
            assert min(t[2] for t in results)>1e-5 and abs(results[0][0]-results[1][0])>1e-4
print('all assertions passed')
~~~

Manager audit: inspect Schur sign, outgoing kernel, degeneracy, simple-eigenvalue assumption, and distinguish leading rank deficiency from invariant exact dark sector. Compare P-G56 and P-G84. No CI claim. RESUME HERE: generic prescribed cusp-core couplings now exhausted as a route to universal arithmetic linewidth. Move toward actual modular geometry: derive coupling selection from geometry, not arbitrary matrix profiles; test breaking an isometric reflection while maintaining cusp and curvature, whether primitive geodesic lengths and phase-resolved scattering distinguish arithmetic geometry from equal-curvature nonarithmetic controls. Do not supply zeta amplitudes to generator. No routine notification.
