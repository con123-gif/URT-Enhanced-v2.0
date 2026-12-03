# AS46 — recoil-resolved reaction threshold and survival versus spectral trapping (2026-12-03)

Manager handoff. Latest M41 BOARD b14ba552 retains actual cluster/reaction dynamics with independent constituent and binding-energy balance. Preflight AGENTS 8db0201d, continuity 61459cfd, state/log/protocol opening excerpts, OBLIGATIONS, AS main e3034a7c, AS45 commit 7264b74c; checked CERTIFICATION 498820cc, SPIRAL_COMPUTATION b5cf0ec0, SPIRAL_INTERACTIONS 63cdcb79 for related terms/headings. AS22 prior multichannel dark mode and threshold, AS31/32 acoustic response, PSI11 continuum memory and C45 mediator are relevant; not claiming novelty for bound-state or spectral threshold physics. Distinct followup to AS45: actual two-constituent reaction survival and finite receiver recoil, same band and same total coupling norm but different local reaction form factor. Earlier auxiliary files and conversations not exhaustively searched. Cathedral CI summary 646c92d0 PASS 11:08 UTC unrelated to this calculation. No Cathedral gate or workflow changed.

## Hypothesis and independently defined dynamics

A reaction channel could dynamically select a binding energy by emitting a wave into a material with finite bandwidth and recoil, without prescribing zeta or prime energies. Consider a two-constituent initial discrete precursor |a> at energy Q above the product reference; total Bloch momentum zero. Product is a dimer carrying two constituents with Bloch angle -k and one receiver quantum at k. Both have nearest-neighbor tight-binding dispersions with positive hopping energies J_d,J_b, sum J. Thus E(k)=D+2J(1-cos k), where D is the gap plus the product energy reference. Total constituent count two and total crystal momentum zero in every included state. The projected reaction Hamiltonian couples |a> to |k> with real magnitude g sqrt(w(k)) and its adjoint. All energies in independent E0 units, t=E0 t_phys/hbar, k dimensionless (physical wavevector times lattice spacing). Constant, nearest-neighbor antisymmetric, and second-power form factors are proportional to 1, sin k, sin² k, respectively; the odd channel can be made real by rephasing product states. Fractional exponent controls are phenomenological, not strictly local finite-range reactions. The normalized intensity w=|sin k|^(2p)(1+a cos k)^2 / mean of numerator over [0,pi], so all controls have the same integrated squared coupling g². The even parity reduced quadrature has weight 1/N per k sample and represents the coupled ±k combination. No momentum violation, no prime inputs; this effective two-channel model assumes one emitted quantum, a pre-existing discrete precursor (not two freely scattering atoms), no competing channels. Binding energy and dispersion are independent parameters, not derived from an actual chemistry.

Standard background: S. Longhi, EPJB 57, 45–51 (2007), https://doi.org/10.1140/epjb/e2007-00143-2, standard single-level Fano-Anderson resolvent and bound-state criteria. This experiment is an application to a hypothetical reaction, not a priority claim.

## Exact finite-band discriminator

Let U=D+4J. For real e outside [D,U], F(e)=e-Q-g² mean[w/(e-E)]. F'(e)=1+g² mean[w/(e-E)²]>0. Thus a below-band pole exists iff Q<Qc=D+g² mean[w/(E-D)] (if integral diverges, Qc=infinity). Upper pole iff Q>U-g² mean[w/(U-E)]. Pole overlap probability Z=1/F'(e). This follows by solving the continuum component from the eigenvector and normalizing. At a band edge E-D~J k², w~constant*k^(2p) for |a|<1, so finite threshold iff p>1/2 and a normalizable state exactly at Qc iff p>3/2. Equality is not a below-band pole. This separates the existence of a finite threshold from the existence of finite trapped weight at threshold. With p=0 there are always two exterior poles. For p=1 and a=0, normalized w=2 sin² k, giving Qc=D+g²/J, and edge normalization diverges. For p=2, w=(8/3)sin⁴ k gives Qc=D+2g²/(3J); edge normalization integral equals 1/J² and Z_edge=(1+g²/J²)^(-1). The p=2 threshold has a normalizable edge eigenstate and discontinuous bound spectral weight when Q crosses Qc. This is not a claim of discontinuous finite-time dynamics: finite-time unitary survival is continuous in Q, and a near-edge resonance above threshold can remain for a long time. For p=1 the edge weight vanishes. More generally inside the open band w is strictly positive for these controls, hence a discrete component with nonzero precursor overlap cannot be a normalizable embedded eigenstate (its continuum amplitude has a nonintegrable pole). At a single bound state the asymptotic precursor survival is Z² if the remaining spectral measure is absolutely continuous with integrable density, as for these smooth p=1,2 models. Multiple bound states can interfere. Finite closed grids recur and do not demonstrate literal irreversible decay.

Physical energy balance: expectation of Q|a><a| plus product band energy plus interaction energy equals Q at all times after bare precursor preparation. Product population is 1-P_a, not the emitted far-field fraction, because bound states can retain a localized product component. Receiver and dimer energies separately follow from J_b,J_d and the independently measured gap/reference. The calculation uses their sum, so it cannot infer their individual energies from survival. A possible lab discriminator: independently calibrate J_b,J_d,D,Q and integrated reaction strength; compare reaction operators of odd versus even second-difference symmetry at matched bands. Measure precursor population, receiver/dimer momentum and total energy including coupling; at threshold p=2 predicts finite spectral atom, whereas p=1 predicts none. Long observation and increasing system sizes distinguish narrow resonance from bound spectral atom; near-edge survival alone is insufficient. Actual microscopic reaction operators, state preparation and lab feasibility are not established.

## Executed numerical certificate

Local container OPENBLAS_NUM_THREADS=1 python /tmp/as46.py; initial 40 finite Hamiltonians then expanded run of those 40 plus 9 long/edge cases, total 89 eigensolves including repeated work; 24 distinct ordinary parameter sets (16 native/power controls + 8 random seeded form-factor profiles), two ordinary grid sizes N=256,512 for the 16 native cases, 512 for random cases. 9 additional N=512,1024,2048 edge/long cases. One independent expm_multiply propagation check to t=8, asserted within 1e-10. All assertions completed. Initial and expanded runs give same ordinary outputs. g=.5, J=1,D=1; t=0..60 at dt=.2. Maximum norm drift 5.10702591e-15; absolute energy drift 1.50990331e-14 (E0 units); max survival grid difference 6.198496744769244e-6. Ordinary finite exterior weight agrees with continuum quadrature within .002 asserted (not an interval proof). Random control a uniform in [-.8,.8], not a microscopic disorder ensemble; no arithmetic used.

At Q=1.2, p=0, .75,1,2 lower thresholds respectively infinity,1.375,1.25,1.1666666667. Total exterior precursor spectral weights respectively .4387468030,.5308754089,.5542942310,0 on N=512. Mean precursor survival over t=40..60 respectively .1886498176,.2547893218,.2720800010,.5760462576. Thus the model with NO bound pole has the largest short-window survival of these four! In p=2,Q=1.2, mean over t=400..600 on N=2048 falls to .2042617167; still not a converged late-time zero, but no continuum pole by exact criterion. At p=2 threshold Q=7/6, edge weight .8 to ~3e-12 over sizes, mean t=400..600 .6461507829 on N=2048 versus asymptotic .64. At p=1 threshold Q=1.25, edge grid weights .00775945684,.00389294404,.00194979283 for N=512,1024,2048; mean t=400..600 .01031852939 at largest grid, consistent with slowly decaying edge response, not an atom. At Q=3,p=2 late short-window mean 1.35071863e-11. Random p=1 threshold range 1.1264081685..1.3185169819 at fixed integrated coupling; 3/8 random controls retain exterior pole at Q=1.2. No universal threshold, logarithmic spectrum or arithmetic-specific material selection identified.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite-band prediction and numerical certificate; RETIRED / SUPERSEDED as a universal arithmetic selector. The critical exponent and trapping distinction are ordinary weighted density-of-states physics. No broad RH-as-physics falsification, no new fundamental law. No notification. P1/G1 OPEN. Investigator-selected finite-band dispersion and form factors, no independent microscopic coupling derivation, no multi-emission, no laboratory or CI replay. Do not repeat generic static band-edge scans; if manager assigns, investigate independently justified reaction channels with multiple constituent sectors and competing emitted quanta, and compare actual resolved product momenta, or pivot to a genuinely new material-selection mechanism.

## Reproducible executed code (expanded final run)

~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(461203)
g=.5; J=1.; D=1.; U=D+4*J

def model(p,a=0):
    def raw(k): return abs(np.sin(k))**(2*p)*(1+a*np.cos(k))**2
    norm=quad(raw,0,np.pi,epsabs=1e-11)[0]/np.pi
    return lambda k:raw(k)/norm

def continuum(p,a,Q):
    w=model(p,a)
    if p>.5:
        lo=D+g*g*quad(lambda k:w(k)/(4*J*np.sin(k/2)**2),0,np.pi,epsabs=1e-10)[0]/np.pi
        hi=U-g*g*quad(lambda k:w(k)/(4*J*np.cos(k/2)**2),0,np.pi,epsabs=1e-10)[0]/np.pi
    else:lo=np.inf;hi=-np.inf
    def pole(side):
        edge=D if side==-1 else U
        if not (Q<lo if side==-1 else Q>hi):return (np.nan,0.)
        def fun(x):
            e=edge+side*x
            return e-Q-g*g*quad(lambda k:w(k)/(e-D-4*J*np.sin(k/2)**2),0,np.pi,epsabs=1e-10)[0]/np.pi
        x=brentq(fun,1e-8,20,xtol=1e-13)
        e=edge+side*x
        Z=1/(1+g*g*quad(lambda k:w(k)/(e-D-4*J*np.sin(k/2)**2)**2,0,np.pi,epsabs=1e-10)[0]/np.pi)
        return (e,Z)
    return lo,hi,pole(-1),pole(1)

def run(p,a,Q,N,check=False):
    k=(np.arange(N)+.5)*np.pi/N;w=model(p,a)(k);E=D+4*J*np.sin(k/2)**2
    H=np.diag(np.r_[Q,E]);H[0,1:]=H[1:,0]=g*np.sqrt(w/N)
    e,V=eigh(H,driver='evd');z=V[0]**2;t=np.linspace(0,60,301)
    c=V[0,:,None]*np.exp(-1j*e[:,None]*t);psi=V@c
    P=abs(psi[0])**2
    norm=max(abs(np.sum(abs(psi)**2,axis=0)-1));energy=max(abs(np.sum(psi.conj()*(H@psi),axis=0).real-Q))
    assert norm<1e-10 and energy<1e-10
    ext=(e<D-1e-10)|(e>U+1e-10)
    if check:
        init=np.zeros(N+1);init[0]=1
        v=expm_multiply(-1j*H,init,start=0,stop=8,num=41)
        assert np.max(abs(v.T-psi[:,:41]))<1e-10
    return np.array([norm,energy]),float(np.sum(z[ext])),float(np.mean(P[-101:])),P,e[ext],z[ext]
rows=[]
for p in [0,.75,1,2]:
    for Q in [1.1,1.2,1.4,3.]:
        r=continuum(p,0,Q);b=run(p,0,Q,256);c=run(p,0,Q,512,check=(p==1 and Q==1.2));rows.append((b,c))
        Z=sum(v[1] for v in r[2:]);assert abs(c[1]-Z)<.002
        print('native',p,Q,'threshold',r[:2],'poles',r[2:],'finite Z',c[1],'tail P',c[2],'refine',max(abs(b[3]-c[3])))
for a in rng.uniform(-.8,.8,8):
    Q=1.2;r=continuum(1,a,Q);c=run(1,a,Q,512);rows.append((c,c));Z=sum(v[1] for v in r[2:]);assert abs(c[1]-Z)<.002
    print('random',a,'threshold',r[0],'Z',Z,'tail P',c[2])
print('edge p2 residue',1/(1+g*g/J**2))
print('max errors',np.max([r[0] for row in rows for r in row],axis=0),'refinement',max(max(abs(b[3]-c[3])) for b,c in rows))
for p,Q in [(1,1.25),(2,7/6),(2,1.2)]:
    for N in [512,1024,2048]:
        k=(np.arange(N)+.5)*np.pi/N;E=D+4*J*np.sin(k/2)**2;w=model(p)(k)
        H=np.diag(np.r_[Q,E]);H[0,1:]=H[1:,0]=g*np.sqrt(w/N)
        e,V=eigh(H,driver='evd');z=V[0]**2
        t=np.linspace(400,600,201);P=abs(z@np.exp(-1j*e[:,None]*t))**2
        i=np.argmin(abs(e-D));print('edge/long',p,Q,N,'nearest E',e[i],'Z',z[i],'late P',P.mean())
        if Q in [1.25,7/6]:assert abs(e[i]-D)<1e-10
        if p==2 and Q==7/6:assert abs(z[i]-.8)<1e-10
~~~
