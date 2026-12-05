# PS73 — native cusp radiation memory and quadratic disappearance of a bound mode
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for uniform cusp analytic model; randomized control numerical only; P1/G1 OPEN. Manager audit requested. No routine notification.

Preflight: root AGENTS, state/log/protocol and continuity read (headers/relevant sections), BOARD tail M80 blob acb2baed9e8977a83aa70c3757927ff95ff2e5b9, SCATTERING.md blob 9a87e9996518b22effdd7c7beec0081ad5611d57, PS72 full (commit 55e603accfbca5c63521a5d56dce32eba4608c34). Nested AGENTS absent. Recovered Nov 30 18:52–19:13 and Dec 1 06:14–07:00 discussions: modular cusp scattering and arithmetic echo distinct from free wave threshold. No prior bound-mode impedance derivation recovered in those summaries, exhaustive historical retrieval incomplete. PS72 Euclidean radiation impedance and PS69 corrugated threshold are distinct prior results. M80 asks adiabatic wave action/separatrix; this is static spectral prerequisite, not a dynamical adiabatic theorem. No other files, gates, or workflows changed.

## Native geometry, energy, radiation
Dimensionless axial x=physical distance/ell, t=c t_phys/ell. Let the scalar axisymmetric field on a cusp with metric dx²+exp(-2x)dtheta² have cross-section weight a=exp(-x), normalized a(0)=1. Attach one point oscillator q=u(0,t), unit dimensionless mass, spring w²>0; Z>0 is ratio of entrance lead mass per dimensionless length to point mass. E=(qdot²+w²q²)/2+Z/2 integral_0^infty a(u_t²+u_x²)dx. Variation gives a u_tt=(a u_x)_x and qddot+w²q=Z u_x(0). Direct energy derivative cancels contact work; total finite-energy system conservative. No prime inputs. This is ideal scalar wave/graded string, not Maxwell or vacuum gravity. Physical angular frequencies equal c/ell times dimensionless ones.

Set m=1/2 from geometry, v=exp(-mx)u. Then v_tt=v_xx-m²v. With initially quiescent lead and Laplace Re s>0, v(x,s)=q(s) exp(-kappa x), kappa=sqrt(s²+m²) on branch Re kappa>0. Dynamic stiffness K=-u_x(0)/q=kappa-m. Importantly the -m boundary term is required by physical traction. For causal zero displacement, Laplace J1 identity gives K=s-m+L[m J1(mt)/t]. Hence force=-Z qdot+Zm q-Z convolution(m J1(mt)/t,q). Kernel has oscillatory t^-3/2 envelope, not a pure exponential. Bessel transform independently integrated below; generic Klein–Gordon transparent-boundary background https://www.mdpi.com/2227-7390/14/22/4155 (search excerpt, not full paper reviewed). The power law is ordinary continuum branch memory, not arithmetic time. For harmonic e^-i omega t, outgoing K=-m-i sqrt(omega²-m²) above threshold; time-average outward power is Z omega (-Im K)|q|²/2. Below threshold real K, no propagating flux.

## Exact bound-mode merger and edge response
For unit velocity impulse at point, G(lambda)=1/[w²-lambda+Z(sqrt(m²-lambda)-m)] with outgoing boundary lambda+i0. This is the point resolvent of positive self-adjoint coupled string/oscillator operator defined by the above energy form and boundary trace. Unit impulse can be understood as velocity vector supported at point mass (form-domain compatibility is on displacement, not arbitrary L² velocity); no initial lead energy. Below m² D is strictly decreasing, D(0)=w²>0, D(m²-)=w²-m²-Zm. A unique subthreshold normal mode iff 0<w²<w_c²=m²+Zm. Let delta=w_c²-w²>0. Then
kappa=(sqrt(Z²+4 delta)-Z)/2, lambda_b=m²-kappa², weight B=1/(1+Z/(2 kappa)).
Indeed u=q exp((m-kappa)x) has lead mass norm |q|²/(2 kappa); B is normalized point participation, also resolvent residue with sign convention (lambda_b-lambda)^-1. Fraction of initial unit-velocity impulse total energy in the bound mode is B; point velocity amplitude is B, not sqrt(B). At threshold kappa=0 tail is not square integrable, no edge atom. For w² above critical no real bound mode; above edge outgoing imaginary stiffness strictly negative excludes a point-coupled embedded atom. As delta->0+, gap m²-lambda_b~delta²/Z², B~2 delta/Z². Hellmann–Feynman slope d lambda_b/d w²=B. Thus an arbitrarily weak instantaneous frequency separation closes quadratically while the measurable participation vanishes linearly. A fixed finite time scale cannot remain large compared to inverse separation all the way to edge; no actual driven adiabatic transition probability claimed.

Continuum density per unit lambda is rho=Im G(lambda+i0)/pi =
Z k/[pi ((w²-w_c²-k²)²+Z² k²)], k=sqrt(lambda-m²)>0.
At noncritical spring rho~Z sqrt(lambda-m²)/(pi (w²-w_c²)²); at critical spring rho~1/(pi Z sqrt(lambda-m²)). Unit velocity impulse q(t)=B sin(sqrt(lambda_b)t)/sqrt(lambda_b)+ integral_m²^infty rho(lambda)sin(sqrt(lambda)t)/sqrt(lambda)d lambda, omit bound term if none. Substitution omega=sqrt(lambda) turns continuum integral into 2 integral_m^infty rho(omega²)sin(omega t)d omega. Standard endpoint Fourier asymptotic (local cutoff near m, smooth high-frequency remainder integrates by parts, density O(omega^-3)) gives q_cont(t)~ in oscillatory leading-term sense 2 C (2m)^alpha Gamma(alpha+1) t^(-alpha-1) sin(mt+pi(alpha+1)/2) plus o(t^(-alpha-1)), where rho~C(lambda-m²)^alpha. Thus threshold-tuned response decays as t^-1/2 versus generic t^-3/2, even with identical spatial continuum threshold. These are amplitude envelopes, not total energy, and not exponential resonance bounds. Bound atom if present persists. No claim this general spectral mechanism is new in literature.

## Controls
Uniform flat lead K=s. Power-law a=(1+x/2)^-2 matches a(0),a'(0) of cusp, yields transformed potential 2/(x+2)^2. Decaying solution v proportional to exp(-sx)(1+1/[s(x+2)]); physical derivative gives K=s²/(s+1/2). Both controls have gapless continua; positive real omega has nonzero outgoing imaginary stiffness, no point-coupled positive bound atom. No cusp critical edge near omega=.5. Random control: four length-.5 cells with contraction rates [.8,1.1,1.2,.9] (seed 20261205 permutation), then exact cusp slope 1. Same end weight exp(-2), no delta force since u and a u_x continuous; in each cell (u,u')'=[[0,1],[s²,beta]](u,u'). Propagate terminal outgoing condition backwards by exact matrix exponential. Random tail preserves essential threshold but changes edge contact stiffness and spring tuning. Flux identity -Im K=a(L)k/|u(0)|² for u(L)=1. No general random ensemble conclusion or exclusion of other random bound levels; sampled one small perturbation only.

## Executed local certificate
Python SciPy/NumPy; three Bessel Laplace quadratures, 12 spectral spring settings (3 each cusp/random/power/flat), nine continuum mass sum rules (random not integrated), two bound-root derivative evaluations and eight exact transfer flux checks. All programmed assertions passed. Cusp critical spring .44999999997171575 (analytic .45); random .4505235854575818. Tiny imaginary regulator 1e-20 used for outgoing square root branch, causing ~3e-11 edge spring error. Cusp below-edge spring .35 yields lambda_b=.219666295457792, B=.465477516193593; random respective .350523585457582, .218839496171365, .470519567864442 (finite difference, not separately normalized by spatial integral). Cusp density exponents below/tuned/above .4999859292,-.5000024430,.5000015635; random .4999861179,-.5000029287,.5000024680. Power and flat near lambda=.25 slopes all abs <4.7e-6. Max mass normalization error 1.77e-10, all tested flux errors <1e-10. These are frequency-domain tests; time-domain exponent derived analytically, not executed pulse propagation or measured laboratory data. No interval enclosures. Geometry and spring/impedance ratios chosen as test settings, no fit or measured constants. Physical test: calibrate point mass/spring, taper slope and entrance impedance, sweep spring across predicted critical value; measure retained mode energy and near-edge susceptibility as well as pulse tail. Finite taper, loss and end returns limit tail window. Random/power controls distinguish asymptotic geometry from local entrance slope; no arithmetic modes, zeta zeros, or prime statistics emerge.

Reproduction (executed locally):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import j1
from scipy.optimize import brentq
from scipy.linalg import expm
m=.5; Z=.4
rng=np.random.default_rng(20261205)
b=rng.permutation(np.array([.8,.9,1.1,1.2]))
def cusp(s): return np.sqrt(s*s+m*m+0j)-m
def power(s): return s*s/(s+m)
def flat(s): return s
def rand(s):
    y=np.array([1,-cusp(s)],complex)
    for beta in b[::-1]:
        y=expm(-.5*np.array([[0,1],[s*s,beta]],complex))@y
    return -y[1]/y[0]
for s in [.3,.7,1.5]:
    v=quad(lambda t:np.exp(-s*t)*m*j1(m*t)/t,0,np.inf,epsabs=1e-11)[0]
    assert abs(v-(np.sqrt(s*s+m*m)-s))<1e-9
print('random slopes',b)
for name,K,gapped in [('cusp',cusp,True),('random',rand,True),('power',power,False),('flat',flat,False)]:
    def load(lam): return K(complex(1e-20,-np.sqrt(lam)))
    edge=m*m if gapped else 0.
    wcrit=edge-Z*load(edge).real
    print(name,'edge critical spring',wcrit,'Kedge',load(edge))
    for w2 in ([wcrit-.10,wcrit,wcrit+.10] if gapped else [.35,.45,.55]):
        def den(lam):return w2-lam+Z*load(lam)
        def rho(lam):return (1/den(lam)).imag/np.pi
        if gapped and w2<wcrit-1e-8:
            root=brentq(lambda x:den(x).real,0,edge-1e-10,xtol=1e-14)
            eps=1e-6
            wt=-2*eps/(den(root+eps).real-den(root-eps).real)
            if name=='cusp': assert abs(wt-1/(1+Z/(2*np.sqrt(edge-root))))<1e-9
        else:root=0.;wt=0.
        if name!='random':
            mass=quad(lambda k:2*k*rho(edge+k*k),0,np.inf,epsabs=1e-8,limit=500)[0]+wt
            assert abs(mass-1)<2e-7,(name,w2,mass)
        else:mass=np.nan
        d=np.array([1e-5,1e-6,1e-7]); r=np.array([rho((edge if gapped else m*m)+x) for x in d]); slope=np.log(r[-1]/r[-2])/np.log(.1)
        target=(-.5 if abs(w2-wcrit)<1e-8 else .5) if gapped else 0.
        assert abs(slope-target)<.002,(name,slope,target,r)
        print('  spring',w2,'bound',root,'weight',wt,'mass',mass,'edge density slope',slope)
for K in [cusp,rand]:
    for omega in [.51,.7,1.2,2.]:
        s=complex(1e-20,-omega); k=np.sqrt(omega*omega-m*m)
        if K==cusp: entrance=1.; aL=1.
        else:
            y=np.array([1,-cusp(s)],complex)
            for beta in b[::-1]: y=expm(-.5*np.array([[0,1],[s*s,beta]],complex))@y
            entrance=y[0]; aL=np.exp(-.5*sum(b))
        assert abs(-K(s).imag-aL*k/abs(entrance)**2)<1e-10
print('all assertions passed')
~~~

RESUME HERE: independently audit physical boundary term, spectral residue and endpoint time asymptotic. Next use time-varying independently calibrated spring to cross the continuum edge, track external work and outgoing wave action (not generic rotor sweep); check whether release scaling follows closing gap and controls. No independent replay, CI, or laboratory validation. No substantial fundamental discovery or decisive broad falsification.
