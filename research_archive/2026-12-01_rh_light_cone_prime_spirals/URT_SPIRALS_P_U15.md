# P-U15 — transmissive reciprocal string junction and elastic internal resonance, 2026-12-02 UTC

P1 OPEN. URT Spiral Structure lane. Read AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), CONTINUITY_PROTOCOL.md, BOARD through P-M17 (eb517b145b73c80b2300e113dc270b75429112ae), U14 (4ce42c631b8ef3f5c178cca338e8e15e9ef12fd0) and current conversation directives. U14 established preparation-dependent action pressure balance for reflecting junctions, not the transmissive model. This executes the distinct P-M17 handoff. No claim of literature novelty; classical string normal modes are standard (Blevins, https://doi.org/10.1002/9781119038122.ch3). Older full transcripts and unrelated Cathedral ledgers not newly retrieved; no changes to them. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic fixed-junction result and finite numerical calculation; independent audit pending.

## Hypothesis, positive energy and physical discriminator

Can wave energy exchange through a reciprocal junction with its own elastic resonance select an irrational length ratio independently of preparation? A uniform string of length L, tension T, density rho, wave speed c=sqrt(T/rho), fixed endpoints, carries a transverse junction mass M at coordinate x and an internal resonator of mass m, displacement v, attached to the junction by spring stiffness K. For fixed x its exact linear energy is
E= (1/2) integral_0^L [rho u_t^2+T u_z^2] dz + (M/2) u_t(x)^2+(m/2) v_t^2+(K/2)(v-u(x))^2.
All parameters positive; no arithmetic input. Continuity of u and the jump T[u_z]=M u_tt(x)+K(u(x)-v), with m v_tt=K(u(x)-v), follow from variation. Fixed endpoints exert force; total energy conserved, not total momentum. This is a transverse point attachment, not a perfectly reflecting partition. For moving x the complete continuum kinetic coupling would involve material derivatives; do not claim that fixed-x mode calculations simulate a mobile attachment. The mechanical prediction below uses a single-mode slow-coordinate adiabatic reduction only.

For time harmonic angular frequency w, k=w/c, away from w^2=K/m:
v=K u(x)/(K-m w^2);
M_eff(w)=M+m K/(K-m w^2).
Thus derivative jump is -w^2 M_eff u(x)/T. For nonzero junction displacement and sin(kx)sin(k(L-x)) nonzero, eigencondition is
D(w,x)=k[cot(kx)+cot(k(L-x))]-w^2 M_eff(w)/T=0.
Equivalently multiply by sine factors and K-m w^2, obtaining the regular determinant
(K-m w^2) sin(kL) -(w^2/(Tk))[M(K-m w^2)+mK] sin(kx)sin(k(L-x))=0.
Use the original interface conditions at exceptional frequencies/nodes rather than dividing by zero. No claim that the determinant at w=0 gives a physical zero mode (positive fixed-end energy excludes one).

### Ground-mode force selects the midpoint, not a golden ratio

For any interior x, D has a unique root in 0<w<min(pi c/L,sqrt(K/m)). As w->0, D->1/x+1/(L-x)>0. At the upper endpoint either the pole drives D negative infinity, or at kL=pi the cot sum is zero and the positive effective mass term makes D negative. D_w<0 because each k cot(k l) is strictly decreasing in k for 0<kl<pi (sin y cos y-y<0), and w^2 M_eff increases strictly below the pole. No modes below that root can have a junction node: both string subsegments have first Dirichlet frequencies above pi c/L, and the internal oscillator equation is invertible. Thus root is the ground mode.
For x<L/2, D_x=k^2[csc^2(k(L-x))-csc^2(kx)]<0, since sin(k(L-x))-sin(kx)=2 cos(kL/2) sin(k(L-2x)/2)>0. Implicit derivative w_x=-D_x/D_w<0; opposite sign on right. At center D_xx=4 k^3 csc^2(kL/2) cot(kL/2)>0. Hence w_xx>0 there. At fixed positive ground-mode action J, slow Hamiltonian P^2/(2 I)+J w_1(x), I a separate positive longitudinal inertia, has unique stable equilibrium x=L/2, frequency sqrt(J w_1''/I). Ratio 1, not phi, independently of all positive attachment parameters. No attraction in the conservative model; excited modes or multiple actions can change force balance. Physical test: prepare the ground mode, calibrate action and longitudinal inertia, measure mean force versus x and small oscillation stiffness. A golden split has nonzero force toward center. This is a falsifiable adiabatic prediction, not a full mobile-junction experiment.

### Transparency cancels the positional force instead of selecting a ratio

Infinite string with this attachment has reflected amplitude R=-g/(2 i k+g), transmitted A=1+R, g=w^2 M_eff/T (incident exp(i k z), time exp(-i w t)). Flux reflection =g^2/(4k^2+g^2) for equal media. R vanishes at w_a^2=K(1/M+1/m), and tends to unit magnitude at internal resonance w_r^2=K/m. These frequencies depend on independent positive material constants. At w_a, effective mass is zero although both masses move and the spring stores energy. If independently calibrated w_a coincides with bare string mode n pi c/L, u=sin(n pi z/L), v=K u(x)/(K-m w_a^2) is an exact eigenmode at every x; direct derivative jump vanishes, including nodes. The single-mode adiabatic force is zero everywhere along the simple branch, not a preferred split. At degeneracies branch following needs additional analysis. This transparency is deliberately tuned as a null control, not emergence. Detuning K removes generic flatness; nodes retain bare modes. This is an example of a nontrivial internal resonance invisible to positional force, not invisibility to all measurements.

## Executed local experiments (NumPy/SciPy float64, exit zero)

Dimensionless L=c=T=rho=1, M,m relative to total string mass, K in tension/length units. Independent sine Galerkin discretization: f_j=sqrt(2)sin(j pi z), b_j=f_j(x), e=(b,-1). Stiffness A=diag((j pi)^2,0)+K e e^T; mass B=diag(1,...,1,m)+M diag-block(bb^T,0). Both positive definite; finite modal dynamics exact in time up to roundoff. No primes or zeta inputs. Ground scans include 3 fixed and 8 seeded log-uniform positive material triplets, 5 positions including golden split (a probe only), two truncations, 110 eigencalculations. All ground frequencies strictly decreased toward center. Maximum relative Galerkin vs exact root errors N=64: .00148299313, N=128: .00076184156. Golden split frequency excess relative to center .00395016 to .02375157 across material controls. Ordinary reflecting control U14 had a preparation-dependent ratio; strict zero-transmission (pinned Dirichlet interface) gives exactly zero right energy if initially empty, by independent conserved right-domain energy. No generic physical power exponent is assumed.

Transparency flat branch: n=2, M=.15,m=.12,K=(2 pi)^2/(1/M+1/m); 17 x positions from .11 to .89, N=32,64,128. Exact candidate generalized eigenvector normalized residual max 1.742e-16. At N=128 nearest-frequency scans of 17 positions for K multipliers .8,1,1.2 respectively gave spans .2347352190, 2.70983e-12, .2651367080, around bare w=6.283185307. Nearest-frequency tracking can switch branches; no claim of mode continuation across degeneracies.

Time-domain transfer: initial compact smooth sin^4 bump supported [.08,.32], rightward velocity -u_z, zero internal oscillator displacement and velocity, x=.5; evaluate at t=.5 L/c. Nine independent finite modal simulations at N=96,192,384, 181 times 0..0.9. The full run at N=96,192 and separate refinement at N=384 both completed; ground and transparency scans repeated during refinement. Right string energy / initial total energy at t=.5, max internal attachment energy fraction, max relative total energy drift:
N=96 loaded (.15,.12,2): .26010975,.19157740,2.76e-14
N=192 loaded: .24064144,.19487863,7.68e-14
N=384 loaded: .23125750,.19632420,4.38e-13
N=96 weak (.005,.005,2): .92728138,.06991678,3.60e-14
N=192 weak: .92724887,.06992719,1.96e-13
N=384 weak: .92723265,.06993242,3.70e-13
N=96 stiff (.15,.12,20): .25569510,.20027686,5.27e-14
N=192 stiff: .23720334,.20489885,1.23e-13
N=384 stiff: .22823364,.20716043,8.20e-13.
At finest resolution initial right energy fraction <8.24e-16. Transfer is present and depends on material; loaded/stiff values still shift by ~.009 under doubling, so not continuum-converged to high precision. Finite cavity reflections and broadband pulse mean t=.5 right-energy fraction is NOT a monochromatic scattering coefficient. No full moving-interface simulation or long-time stability asserted. No arithmetic spectrum or new fundamental physical law found.

## Reproduction (same executed arithmetic, combined refinements in one loop)

~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.integrate import simpson
from math import pi
def meff(w,M,m,k): return M+m*k/(k-m*w*w)
def root(x,M,m,k):
    def D(w): return w*(1/np.tan(w*x)+1/np.tan(w*(1-x)))-w*w*meff(w,M,m,k)
    return brentq(D,1e-8,min(pi,np.sqrt(k/m))*(1-1e-11),xtol=1e-13)
def matrices(x,M,m,k,N):
    j=np.arange(1,N+1); b=np.sqrt(2)*np.sin(pi*j*x); e=np.r_[b,-1.]
    K=np.diag(np.r_[(pi*j)**2,0.])+k*np.outer(e,e)
    B=np.diag(np.r_[np.ones(N),m]); B[:N,:N]+=M*np.outer(b,b)
    return K,B,b
def modes(x,M,m,k,N,n=5):
    K,B,b=matrices(x,M,m,k,N)
    return np.sqrt(eigh(K,B,subset_by_index=[0,n-1],eigvals_only=True,driver='gvx'))
rng=np.random.default_rng(20261202)
params=[(.15,.12,2.),(.05,.25,.5),(.3,.04,5.)]+[tuple(np.exp(rng.uniform(np.log([.03,.03,.3]),np.log([.5,.5,8.])))) for _ in range(8)]
phi=(1+np.sqrt(5))/2; xs=np.array([.15,.25,1/(1+phi),.45,.5]); errs=[0.,0.]; gaps=[]
for M,m,k in params:
    f=np.array([root(x,M,m,k) for x in xs]); assert np.all(np.diff(f)<0)
    for i,N in enumerate([64,128]):
        v=np.array([modes(x,M,m,k,N,1)[0] for x in xs]); errs[i]=max(errs[i],max(abs(v/f-1)))
    gaps.append(f[2]/f[-1]-1)
print('ground scans',len(params)*len(xs)*2,'max relative errors',errs,'golden minus center fractional range',min(gaps),max(gaps))
assert errs[1]<errs[0] and errs[1]<.01
M=.15;m=.12;n=2;w=n*pi;k=w*w/(1/M+1/m)
for N in [32,64,128]:
    es=[]
    for x in np.linspace(.11,.89,17):
        K,B,b=matrices(x,M,m,k,N); q=np.zeros(N+1); q[n-1]=1; q[-1]=k*b[n-1]/(k-m*w*w)
        residual=np.linalg.norm(K@q-w*w*B@q)/max(np.linalg.norm(K@q),1)
        es.append(residual)
    print('transparent flat branch N',N,'residual',max(es)); assert max(es)<1e-12
for factor in [.8,1.,1.2]:
    v=[]
    for x in np.linspace(.11,.89,17):
        fs=modes(x,M,m,k*factor,128,5); v.append(fs[np.argmin(abs(fs-w))])
    print('detuning',factor,'near frequency range',min(v),max(v),'span',np.ptp(v))
for N in [96,192,384]:
    z=np.linspace(0,1,4001); j=np.arange(1,N+1); F=np.sqrt(2)*np.sin(pi*z[:,None]*j); dF=np.sqrt(2)*np.cos(pi*z[:,None]*j)*(pi*j)
    a=.08;b0=.32; s=(z-a)/(b0-a); active=(s>0)&(s<1); u=np.zeros_like(z);du=u.copy();u[active]=np.sin(pi*s[active])**4;du[active]=4*pi/(b0-a)*np.sin(pi*s[active])**3*np.cos(pi*s[active])
    q0=np.r_[simpson(F*u[:,None],x=z,axis=0),0.];v0=np.r_[simpson(F*(-du[:,None]),x=z,axis=0),0.]
    for name,M,m,k in [('loaded',.15,.12,2.),('weak',.005,.005,2.),('stiff',.15,.12,20.)]:
        K,B,bb=matrices(.5,M,m,k,N);lam,V=eigh(K,B);w=np.sqrt(lam);a0=V.T@B@q0;v00=V.T@B@v0
        E0=.5*(q0@K@q0+v0@B@v0); ts=np.linspace(0,.9,181);wt=w[:,None]*ts
        q=V@(a0[:,None]*np.cos(wt)+v00[:,None]*np.sin(wt)/w[:,None]);v=V@(-a0[:,None]*w[:,None]*np.sin(wt)+v00[:,None]*np.cos(wt))
        H=.5*(np.sum(q*(K@q),axis=0)+np.sum(v*(B@v),axis=0));mask=z>=.5
        ER=.5*simpson((F[mask]@v[:-1])**2+(dF[mask]@q[:-1])**2,x=z[mask],axis=0)
        EI=.5*(M*(bb@v[:-1])**2+m*v[-1]**2+k*(q[-1]-bb@q[:-1])**2)
        drift=max(abs(H/E0-1));print('pulse',N,name,'right frac t=.5',ER[100]/E0,'max internal frac',max(EI/E0),'energy drift',drift,'initial right',ER[0]/E0);assert drift<1e-8 and ER[100]/E0>0
~~~

## Manager handoff / RESUME HERE

No user-facing notification recommended; scoped classical model discriminator, not fundamental discovery or broad decisive falsification. Manager audit D monotonicity, force approximation, determinant exceptional cases and flat-branch cancellation. Retire ground-mode single transmissive attachment as a direct universal golden ratio selector; preserve internal resonant energy/force decoupling. Next: two mobile positive elastic attachments coupled through the same continuous field, derive collective force Hessian and compare symmetric vs randomized material and excited-mode actions; test whether stable separation is independent of preparation without fixing arithmetic lengths. Distinguish actual mobile dynamical coupling from frozen spectra. No change to BOARD (manager owned), old archive, gates, schedules, protected workflows or CI registration.
