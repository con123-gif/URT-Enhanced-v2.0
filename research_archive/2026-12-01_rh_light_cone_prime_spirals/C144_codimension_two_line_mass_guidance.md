# C144 — local conservative waveguide: logarithmic compliance produces exponentially shallow binding, not a logarithmic normal-mode ladder
2026-12-07. Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped lattice theorem and finite numerical checks; P1/G1 OPEN. Manager handoff for independent audit. M140 (2e5c932f5360db09f612081eed8659d0ee9a3ed6) retains M127/M128 assignments, fulfilled in C131/C132; M140's new primitive-orbit route belongs to manager, not this lane. C143 marginal elastic dispersion and C143 closed binding bandwidth are distinct prior records. Read AGENTS, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, protocol ca67d897, continuity 61459cfd (initial sections), board and M140 diff, latest commits. Pre-run native CI PASS at 5facf75, run 47843061854, unrelated to this experiment. Commit searches "codimension" and "guided mode" empty; "mass line" yielded unrelated Cathedral commits. Historical and literature novelty not established. No schedule, gates, registry, workflows or previous files changed.

## Hypothesis, model and exact discriminating prediction

Can a local, energy-conserving three-dimensional elastic medium create its own logarithmic spectral scale through a line defect, rather than imposing instantaneous 1/r springs as in C143? Consider a cubic scalar displacement lattice with identical nearest-neighbor springs K, bulk mass M, spacing h, and extra mass mu M per site along one straight line parallel to z, with mu>0. H=sum_i M_i v_i^2/2 + K sum_bond(q_i-q_j)^2/2. Energy and total momentum conserved, local couplings; a lattice is not strictly relativistic. Unit time sqrt(M/K), squared frequency lambda=M omega^2/K. Fourier along z gives a=4 sin^2(k_z h/2)>0 and transverse equation

 (L_d + a)u = lambda (I+mu |0><0|)u,

where L_d is nearest-neighbor positive Laplacian on Z^d; d=2 for physical three-dimensional bulk. d=1 and d=3 are generic dimensional (power-law density of states) controls, not alternative physical identifications. A guided mode below the bulk band has s=a-lambda in (0,a), and its eigenvector is proportional to (L_d+s)^(-1)|0>. The necessary and sufficient condition for a nonzero eigenvector is

 1 = mu (a-s) G_d(s),   G_d(s)=int_[−pi,pi]^d [s+4 sum_j sin^2(p_j/2)]^(-1) d^d p/(2pi)^d.

The RHS is strictly decreasing in s, tends to zero at a; if mu a G_d(0)>1 there is exactly one root; if <=1 no strictly sub-band mode (no claim about an edge eigenstate). Normalizability for s>0 follows from the bounded resolvent on l2. This is autonomous linear wave dynamics with a prepared material defect, not an autonomous defect formation model. No zeta, prime data, golden parameters, or fitted physical inputs.

In d=2 the square-lattice integral reduces (integrate one angle using the elementary cosine resolvent and substitute half-angle in the other) to G_2(s)=2 K_ell(16/(s+4)^2)/(pi(s+4)), where K_ell uses the elliptic parameter, not modulus. The standard endpoint expansion K_ell(1-epsilon)=log(4/sqrt(epsilon))+O(epsilon log(1/epsilon)) gives G_2(s)=(1/(4pi)) log(32/s)+O(s log(1/s)). Hence for fixed mu>0 and a decreasing to zero,

 s = 32 exp[-4pi/(mu a)] (1+o(1)).

To justify relative asymptotics: s<=a; G(s) must be at least 1/(mu a), so the logarithmic expansion first implies s<=C exp[-4pi/(mu a)], then s/a^2 tends to zero, permitting substitution of a for a-s in the exponent with o(1) error. Thus the frequency remains near the ordinary acoustic band edge sqrt(a), not a log-frequency ladder. The physical result is exponentially weak transverse binding. For d=1, G_1(s)=1/sqrt(s(s+4)), giving s~mu^2 a^2/4 at fixed mu and small a, an algebraic gap. For d=3 G_3(0) finite: using sin(|p|/2)>=|p|/pi and enclosing the cube in a sphere gives G_3(0)<=sqrt(3) pi/8, so mu a<=1 suffices to rule out strictly sub-band binding. This control is analytical, not simulated.

On a finite transverse L by L periodic torus, G_{2,L}(s)=L^(-2) sum_{p_x,p_y} (s+4 sin^2(p_x/2)+4 sin^2(p_y/2))^(-1). Its zero mode alone gives s >= mu a/(L^2+mu), the exact shift for uniformly spreading the same extra mass over the cross section. The finite periodic Green function is at least the infinite one by the nonnegative lattice heat kernel and its periodic image sum, so s_L>=s_infinity. A narrow specimen can therefore imitate substantially stronger confinement than infinite material actually provides. In the weak-binding example below, even width 256 is far from the thermodynamic regime. Distinguish a frequency below a finite-cell reference band from physical transverse localization. No new fundamental arithmetic relation.

Bench prediction: fabricate a scalar-wave analogue with equal spring stiffnesses and one independently measured heavier line. At fixed longitudinal wave number, measure the lowest squared-frequency shift relative to the bulk acoustic band as a function of transverse size and added mass, and compare with a uniform or randomized cross-section mass distribution of the same total budget. In weak binding the finite-size mass shift can dominate by many orders; do not infer infinite-medium confinement from it. A real elastic solid has vector polarization, interfaces and additional branches; the scalar model is not a quantitative claim about an unspecified material.

## Executed certificate
Local Python NumPy/SciPy, seed 144; 18 infinite-line roots (two dimensions), 12 finite torus secular roots, 18 independent sparse generalized-eigenvalue solves (point, uniform and random mass controls for six cells), five independent angular quadratures. All programmed assertions passed. Max normalized generalized eigenvector residual 8.424113016001831e-13, max absolute point gap difference 1.1379786002407855e-15, uniform gap difference 7.216449660063518e-16, mass norm error 1.6653345369377348e-15, Green relative discrepancy 2.069030261836354e-16. The extremely small gaps are computed directly as s in logarithmic variables, not by subtracting nearly equal floating point frequencies. No direct finite eigensolve validates a 1e-21 gap. Quadratures do not reach that gap; asymptotic and stable elliptic expression support it.

Selected receipts (a, mu, infinite d=2 gap, ratio to weak-binding asymptotic, infinite d=1 gap):
- .25,1,4.73291077108e-21,1,0.0138888888889
- .5,2,0.000111265352907,0.997046439,0.131482908179
- 1,4,0.304926264689,0.220506405,0.588989907339

Finite periodic point defect gap for L=12,24,64,256:
- a=.25,mu=1: .00193528766263,.000502538154546,.0000741686436478,.00000497025056006; L=256 shift exceeds infinite prediction by ~1.05e15.
- a=.5,mu=2: .0118271678927,.0037630820182,.000805712760962,.000150780113094.
- a=1,mu=4: .305488797095,.304926816579,.304926264689,.304926264689.
Random and uniform same-budget control at a=1,mu=4,L=24: .00694174491793 and .00689655172414, respectively, versus point .304926816579. Randomization is positive mass loading constant along z, one seed, not independently randomized along z.

Limitations: specified scalar harmonic bulk, investigator-chosen defect mass, no independently generated line, periodic transverse boundaries, finite eigensolver and numerical precision, no dynamical time integration (energy conservation is exact from Hamiltonian), no laboratory or independent CI check. Scoped conventional waveguide physics, no RH claim. Manager audit requested: rank-one equation, elliptic normalization, finite-size bound, weak-binding order of limits, and distinguish shift from actual localization. Next distinct test would measure transverse energy concentration and propagation in a finite-length defect with independent injection and uniform/random controls, rather than fitting frequencies. Not a substantial new fundamental discovery or decisive falsification of broad hypothesis.

## Exact executed replay
~~~python
import numpy as np
from scipy.special import ellipkm1
from scipy.optimize import brentq
from scipy.linalg import eigh
from scipy.sparse import diags, eye, kron
from scipy.sparse.linalg import eigsh
from numpy import pi
rng=np.random.default_rng(144)

def g2(s):
    return 2/(pi*(4+s))*ellipkm1(s*(8+s)/(4+s)**2)
def g1(s): return 1/np.sqrt(s*(s+4))
def root(a,mu,g):
    return np.exp(brentq(lambda x:mu*(a-np.exp(x))*g(np.exp(x))-1,-700,np.log(a),xtol=1e-12))
print('infinite d=2: a, mu, gap, asymptotic ratio, d=1 gap')
for a in [.25,.5,1.]:
    for mu in [1.,2.,4.]:
        s=root(a,mu,g2); s1=root(a,mu,g1); approx=32*np.exp(-4*pi/(mu*a))
        assert abs(mu*(a-s)*g2(s)-1)<1e-10
        assert abs(mu*(a-s1)*g1(s1)-1)<1e-10
        print(a,mu,'%.12g %.9g %.12g'%(s,s/approx,s1))
print('finite torus: a, mu, L, gap, infinite gap, uniform gap')
maxres=0.; maxdiff=0.; maxuniform=0.; maxnorm=0.
for a,mu in [(.25,1.),(.5,2.),(1.,4.)]:
    for L in [12,24,64,256]:
        l=4*np.sin(pi*np.arange(L)/L)**2; t=l[:,None]+l[None,:]
        s=root(a,mu,lambda x:np.mean(1/(t+x)))
        assert s>=root(a,mu,g2)*(1-1e-10)
        unif=a*mu/(L**2+mu)
        print(a,mu,L,'%.12g %.12g %.12g'%(s,root(a,mu,g2),unif))
        if L<=24:
            # independent sparse generalized elastic eigenproblem, same mass budget
            D=diags([-np.ones(L-1),2*np.ones(L),-np.ones(L-1)],[-1,0,1],format='lil');D[0,-1]=D[-1,0]=-1;D=D.tocsr()
            K=kron(D,eye(L))+kron(eye(L),D)+a*eye(L*L);K=K.tocsr()
            for name,w in [('line',np.eye(1,L*L,0).ravel()),('uniform',np.ones(L*L)/L**2),('random',rng.dirichlet(np.ones(L*L)))]:
                mass=1+mu*w
                W=diags(1/np.sqrt(mass)); A=W@K@W
                val,vec=eigsh(A,k=1,which='SA',tol=1e-12,v0=np.ones(L*L));lam=val[0];u=W@vec[:,0]
                res=np.linalg.norm(K@u-lam*mass*u)/np.linalg.norm(K@u)
                maxres=max(maxres,res); maxnorm=max(maxnorm,abs(np.dot(u,mass*u)-1))
                if name=='line':maxdiff=max(maxdiff,abs(a-lam-s))
                if name=='uniform':maxuniform=max(maxuniform,abs(a-lam-unif))
                print('  ',name,'%.12g residual %.3g'%(a-lam,res))
assert maxres<1e-9 and maxdiff<1e-9 and maxuniform<1e-9 and maxnorm<1e-9
# independent angular quadrature for g2, analytically integrate one coordinate
from scipy.integrate import quad
maxgreen=0.
for s in [.001,.01,.1,1.,4.]:
    v=quad(lambda q:1/np.sqrt((s+4*np.sin(q/2)**2)*(s+4*np.sin(q/2)**2+4)),0,pi,epsabs=1e-12,epsrel=1e-12)[0]/pi
    maxgreen=max(maxgreen,abs(v-g2(s))/v)
assert maxgreen<1e-10
print('max residual, gap diff, uniform diff, mass norm error, green discrepancy',maxres,maxdiff,maxuniform,maxnorm,maxgreen)
~~~
