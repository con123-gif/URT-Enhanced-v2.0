# SC120 — 2026-12-06 — propagating reciprocal mediator yields a single resonant step, not an arithmetic cascade

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite-band averaging and numerical certificate. P1/G1 OPEN. Manager handoff; no fundamental discovery or notification.

Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board M120 tail 7f4372a3, SC119 exact previous commit 8e2c2dcac6fe22518f31373c0f20974b28473213, SPIRAL_COMPUTATION.md tail (SC18) read. Project AGENTS absent (404). CI run 47685917074 predates this result, not its certificate. Recovered conversation summaries SC18/19 (difference matching and phase dependence), SC119 (two-stage secular sideband), PSI92 (prepared gcd confinement), C74 (material-dependent logarithmic residence). Distinct task: derive full resonant interaction graph from a propagating mediator's constitutive energy and bound full broadband slow-time dynamics by it, rather than calculate another prepared two-mode coefficient. Complete historical recovery unavailable. No prior files, gates, workflows, registry or schedules changed.

## Model and exact scoped result

Use normalized periodic coordinate x of period 2pi and time in inverse reference angular frequency units. Physical wave speed reference v and length R give time R/v, energy action times v/R. Restrict a single co-propagating complex wave envelope to Fourier k=0,...,K, dispersion D(k)=k (unidirectional approximation, not a full bidirectional relativistic field). Real mechanical field q and momentum p have Fourier l=-K,...,K. Hamiltonian spatial average H=<u*Du+(p^2+q^2+c^2 q_x^2)/2+g q |u|^2>. Wave action A=<|u|^2> and total momentum conserved by phase/translation symmetry. All products projected orthogonally onto their respective finite bands; no aliasing. The mediator dispersion Om_l=sqrt(1+c^2 l^2) follows from positive onsite and gradient stiffness; c is measured speed relative to v, not a fitted arithmetic parameter. The gradient energy is the continuum limit of positive nearest-neighbor spring energy. A finite lattice version Om(q)=sqrt(Om0^2+4c^2 sin^2(qa/2)/a^2) likewise has Om(q)/q strictly decreasing on the positive first Brillouin half-zone for positive gap, because both gap/q and sin(qa/2)/(qa/2) decrease. The lattice claim concerns ordinary momentum differences without Umklapp and a linear receiving branch; lattice dynamics not simulated. Complete square in q and use finite-band action to bound density, so finite Hamiltonian evolution exists globally.

Set b_l=(Om_l q_l+i p_l)/sqrt(2 Om_l), so q_l=(b_l+conj(b_-l))/sqrt(2 Om_l). Let U_k=e^(ikt)u_k, B_l=e^(i Om_l t)b_l and rho_l=sum_k U_k conj(U_(k-l)), zero extension outside wave band. Then
i U'_k=g sum_l Q_l(t) U_(k-l),
i B'_l=g exp(i(Om_l-l)t) rho_l/sqrt(2 Om_l),
Q_l=[B_l exp(i(l-Om_l)t)+conj(B_-l) exp(i(l+Om_l)t)]/sqrt(2 Om_l).
Q_-l=conj Q_l. H=sum k|U_k|^2+sum Om_l |B_l|^2+g sum conj(rho_l) Q_l; P=sum k|U_k|^2+sum l|B_l|^2.

On slow time tau=g t, average only zero-frequency terms, for fixed positive g tending to zero. Resonance iff l=Om_l>0, i.e. l=1/sqrt(1-c^2) for c<1; for c>=1 none. At most one positive integer step m in the band. If absent, averaged U,B are constant. If present, i dB_m/dtau=rho_m/sqrt(2m), other B constant, and
i dU_k/dtau=(B_m U_(k-m)+conj(B_m)U_(k+m))/sqrt(2m).
Therefore each residue-class action A_r=sum_(k congruent r mod m)|U_k|^2 is separately conserved by Hermitian hopping on the class. A class initially empty stays empty, while previously absent modes in populated classes can grow; repeated steps do not create a new independently selected logarithmic hierarchy. This is not a claim that all resonant graph paths must activate, nor that a comb in momentum equals the temporal spectrum. At fixed finite band and slow-time interval the original and averaged solutions differ O(g): write oscillatory RHS as a finite sum exp(i nu tau/g)F_nu(z), nu nonzero for discarded terms; integration by parts bounds the primitive by g/|nu| times bounded coefficients and derivatives on a compact tube around the averaged solution. The averaged system has bounded wave action and B grows at most linearly in tau, so the tube exists for every fixed interval at sufficiently small g; Gronwall/continuation closes it. Constants depend on band, material detuning and slow-time horizon; no uniform near-resonance, infinite-band or infinite-time claim. In particular at fixed detuning no-resonance generated-mode action is O(g^2), and in the resonant case class-action drift is O(g). This is a model-specific obstruction to a leading-order multi-step arithmetic generator, not an exclusion of longer-time or higher-order mechanisms or a proof about RH.

Physical discriminator: independently measure the envelope branch velocity, mediator gap and propagation speed in a ring; excite a five-mode broadband optical/acoustic wave state with mediator initially at rest, then vary c at fixed gap and compare class-resolved wave action and mediator momenta over fixed g*t. Match total wave action and initial wave energy across preparations. Calibrate opposite-propagating branches, detuning, finite linewidths, continuum range, loss, higher-order dispersion and coupling. Compare exact resonant positive control to detuned golden-speed and faster controls. Prediction is residue conservation only in the leading slow-time limit; no claim of intrinsic arithmetic selection.

## Executed numerical certificate

Container Python/SciPy DOP853, K=12, tau in [0,2] sampled at 41 times. 12 averaged integrations and 36 full integrations (48 total). Material controls c=sqrt(3)/2 (deliberately resonant m=2), 1/phi (detuned golden), 1.1 (faster). Four five-mode preparations k=4..8, symmetric weights, matched action=1 and energy/momentum=6; quadratic golden and nongolden phases (not translations of each other), seeded uniform random phases, inverse-square-root amplitude profile with seeded phases. Model, finite cutoff, material parameters, phases, seed, times and tolerances investigator selected. No prime/zero spectrum or fitted values. All programmed assertions passed. Full-model max absolute action, momentum, energy drift respectively 4.10782519e-15, 9.96696059e-11, 9.96678295e-11. Max tighter-tolerance state difference 1.253209789e-10. Halving g from .04 to .02 gave full-versus-average maximum trajectory error ratios .4659 to .52505. The resonant averaged parity action drift is below 1e-9; full parity drifts decrease on halving g, not exactly zero. Detuned new-mode power decreased in every tested preparation. Measured end new-mode action (averaged / full g=.04 / full g=.02):

resonant golden .007494788 / .007762768 / .007532981
resonant nongolden .006241639 / .006540051 / .006315450
resonant random .040985490 / .040386810 / .040395980
resonant power .003334235 / .004782308 / .003760381
golden-speed golden 0 / .00007298129 / .00001998320
golden-speed nongolden 0 / .0001537316 / .00004421971
golden-speed random 0 / .002440228 / .0007853177
golden-speed power 0 / .002714086 / .0008509867
faster golden 0 / .0001499962 / .00003819104
faster nongolden 0 / .0001548793 / .00003945609
faster random 0 / .001117378 / .0002938164
faster power 0 / .0004775986 / .0001209496

Random phase preparation generates more new-mode action than golden under the same tuned material and equal initial energy. Only one random seed per preparation, no ensemble uncertainty estimate; state-norm tolerance refinement is numerical uncertainty control, not independent integrator. No continuum or system-size convergence, finite lattice simulation, laboratory validation, independent audit, or CI execution of this certificate. Golden quadratic phases are a control, not an arithmetic spectrum. No fundamental physical law relating RH established.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
K=12; k=np.arange(K+1); l=np.arange(-K,K+1); phi=(1+np.sqrt(5))/2

def run(c,kind,g,tol,avg=False):
    Om=np.sqrt(1+c*c*l*l); f=1/np.sqrt(2*Om); reson=(abs(Om-l)<1e-12)
    rng=np.random.default_rng(120); j=np.arange(-2,3); a=np.ones(5) if kind!='power' else (1+abs(j))**(-.5); a=a/np.linalg.norm(a)
    phases={'golden':2*np.pi*j*j/phi**2,'nongolden':.7*j*j,'random':rng.uniform(0,2*np.pi,5),'power':rng.uniform(0,2*np.pi,5)}[kind]
    U=np.zeros(K+1,complex); U[4:9]=a*np.exp(1j*phases); B=np.zeros(2*K+1,complex); z=np.r_[U,B]
    def qeff(t,B):
        p=np.exp(1j*(l-Om)*t) if not avg else reson
        a=B*p*f
        return a+a[::-1].conj()
    def fun(t,z):
        U=z[:K+1]; B=z[K+1:]; Q=qeff(t,B); rho=np.correlate(U,U,'full'); p=np.exp(1j*(Om-l)*t) if not avg else reson
        return -1j*(1 if avg else g)*np.r_[np.convolve(Q,U)[K:2*K+1],rho*f*p]
    tau=np.linspace(0,2,41); ts=tau if avg else tau/g
    sol=solve_ivp(fun,(0,ts[-1]),z,t_eval=ts,rtol=tol,atol=tol*.1,method='DOP853');assert sol.success
    u=sol.y[:K+1].T;b=sol.y[K+1:].T
    A=np.sum(abs(u)**2,axis=1);P=abs(u)**2@k+abs(b)**2@l
    E=abs(u)**2@k+abs(b)**2@Om+g*np.array([np.vdot(np.correlate(U,U,'full'),qeff(t,B)).real for t,U,B in zip(ts,u,b)])
    parity=np.sum(abs(u[:,::2])**2,axis=1); new=np.sum(abs(u[:,np.r_[0:4,9:13]])**2,axis=1)
    return sol.y,np.max(abs(A-1)),np.max(abs(P-6)),np.max(abs(E-6)),np.max(abs(parity-parity[0])),new[-1],int(sum(reson))

def cert():
    errs=[];rat=[];ref=[];drift=[]
    for c in [np.sqrt(3)/2,1/phi,1.1]:
        for kind in ['golden','nongolden','random','power']:
            a=run(c,kind,.04,2e-11,True); b=run(c,kind,.04,2e-10); d=run(c,kind,.02,2e-10); e=run(c,kind,.02,2e-12)
            err=lambda x:np.max(np.linalg.norm(x[0]-a[0],axis=0))
            R=err(e)/err(b); F=np.max(np.linalg.norm(d[0]-e[0],axis=0));rat.append(R);ref.append(F);drift.extend([b[1:4],d[1:4],e[1:4]])
            print(f'{c:.9f} {kind:9s} res={a[-1]} err={err(b):.7g},{err(e):.7g} ratio={R:.5g} parity={b[4]:.7g},{e[4]:.7g} new={a[5]:.7g},{b[5]:.7g},{e[5]:.7g} ref={F:.4g}')
            assert R<.75 and F<1e-6 and a[4]<1e-9
            if a[-1]==0:assert a[5]<1e-12 and e[5]<b[5]
            else:assert a[5]>.001
    print('MAX ratio/ref/drift',max(rat),max(ref),np.max(drift,axis=0));assert np.max(drift)<1e-7
if __name__=='__main__':cert()
~~~

RESUME HERE / manager: audit interaction-picture signs, momentum and averaging tube. This closes only the single-branch single-propagating-mediator leading slow-time family. Next examine independently calibrated counterpropagating branches or multiple physical mediator polarizations, derive their resonance graph and test whether any nontrivial cycles arise without engineering individual frequencies. Do not claim that gcd classes are emergent primes; compare with ordinary integer hopping and multiple-step controls. No user notification.
