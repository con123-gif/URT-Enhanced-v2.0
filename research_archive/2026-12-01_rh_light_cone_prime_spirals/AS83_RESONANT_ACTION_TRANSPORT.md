# AS83 — autonomous resonant action transport, 2026-12-05

Manager handoff. Read AS82 4fb33fcf0171f24a65353820334f715e57f27433 (native four-wave composite leakage, no broad falsification), AS80/81 results via that note, root AGENTS a45bff80, research-state/log/protocol/continuity excerpts, BOARD through M78 (arithmetic lane: microscopic transition strengths), latest Cathedral CI PASS 47452196453 for beec484, not this note. Auxiliary archives and complete literature not exhaustively checked. This is independent RH physics, not a named Cathedral operator; no gate, registry, schedule or workflow changes.

Hypothesis: weak nonlinear interactions in the product-dispersion elastic medium might self-organize a logarithmic frequency hierarchy through wave-action transport, rather than merely supporting additive four-wave conversion. Instead of another prime-carrier phase sweep, initialize all nine positive quadrant modes m,n=1..3 with equal canonical action, random phases, and no arithmetic weighting. Test whether higher-frequency energy propagates and whether logarithmic moment/scale is selected. All mode labels and interaction coefficients are defined independently of primes, zeta, phi and RH.

Model: start from AS82 mixed-strain quartic elasticity. In units x,y in L/(2pi), time in (L/(2pi))²/beta, displacement in an arbitrary reference length, the canonical complex travelling-wave amplitudes have mixed-strain weight proportional to mn/sqrt(omega). Use a finite positive-quadrant projection and exact-resonance averaging of the two-in/two-out part of the quartic interaction (weak nonlinearity limit, slow time proportional to physical quartic coefficient times initial action, overall constant absorbed in time; not a derivation of the entire full PDE). For product dispersion omega=mn and positive indices, three-to-one positive-quadrant resonances cannot occur because omega(sum k) strictly exceeds sum omega(k). Signed modes and nonresonant processes of the full model are omitted, so this projection need not be a dynamically invariant subsystem of the original field. For generic controls the two-to-two truncation is also a modeling choice. Define b_i = w_i a_i with w_i=mn/(3 sqrt(omega_i)); 3 is a common normalization, not fitted. Group ordered pairs (i,j) by equal total wavevector and frequency. H = (1/2) sum_g |sum_(i,j in g) b_i b_j|². The canonical equation i a_i' = dH/d(a_i*) = 2 w_i sum_j w_j conj(a_j) A_group(i,j) follows by differentiating the ordered-pair sum; A_g=sum b_i b_j. This autonomous Hamiltonian is nonnegative. Action N=sum |a|², linear energy E=sum omega |a|², both momentum components sum k |a|² and H itself are conserved (exact frequency grouping). Proof: independent phase transformations a_i->exp(i t f_i) a_i preserve H whenever f_i+f_j is constant on each group; choose f=1,omega,m,n. Hamilton's equation then gives the conservation laws. The group algorithm uses 1e-9 frequency bins, exact for integer/half-integer dispersions, numerically approximate for others; directly measure their energy drift. This is not a causal relativistic field or full nonlinear energy ledger.

Exact discriminator: for any fixed positive m and fixed sum of n, every positive integer pair partition is resonant, with nonzero native weight. An incoming equal pair (m,b),(m,b) can convert to (m,b-d),(m,b+d) for every integer 1<=d<b within cutoff. The change in the sum of logarithms of frequencies per scattering pair is log(1-d²/b²)<0. Thus a logarithmic action-weighted moment is not a conserved charge of this interaction; nor is there a symmetry selecting a specific multiplicative spacing. The reverse process is allowed, so the sign is NOT a universal flux direction or entropy law. The statement is a prediction about accessible channels, not actual monotonicity.

Executed in local container Python NumPy/SciPy, 60 final DOP853 trajectories, four seeded phase configurations, M=6/8 positive mode grids and 1e-8/1e-10 tolerances; product, quadratic omega=(m²+n²)/2, generic power omega=(mn)^.8 and randomized omega=mn*Uniform(.9,1.1) controls. Extra 12 matched-coupling controls use the product weights while changing dispersion, distinguishing weight effects from pair grouping. Random dispersion is coordinate-indexed on a common seeded 64x64 array so the cutoff shares frequencies. Initial trial (48 trajectories) used shape-dependent random indexing and was superseded by this corrected ensemble; not counted as final. T=2 slow-time units. Initial total action is one; initial E differs across dispersions. Group count at M=8 for 4096 ordered pairs: product 1564, quadratic 1141, power .8 2016, random 2080. Counts include trivial permutations, not independent conversion counts.

Final high-frequency linear energy fraction, above each model's initially largest occupied frequency, at M=8, seeds 83/84/85/86:
- product: [.06796834,.08385236,.19659863,.12349095]
- quadratic: [.01966264,.01910012,.02832880,.03743476]
- quadratic with matched product couplings: [.03577520,.03782890,.05236768,.06931119]
- power .8 and randomized: zero in all four preparations, with or without matched coupling. This is an exact-resonance truncation result; near-resonance transfer is excluded by design, so zero does NOT imply zero physical transfer at finite coupling.
Product log moment changes [-.02536892,-.01962301,-.02226853,-.00911082]. Quadratic native changes [.01170271,.00088008,-.01264911,-.00227593]. Product energy fractions in the shell [2*initial_max,4*initial_max) = [.01605525,.02461968,.04906613,.02757987], and in [4*initial_max,8*initial_max) <=1.372e-8. Dyadic shells are diagnostics, not predicted ratios or evidence of log spacing. Every fine product/quad peak high-frequency fraction is at final sampled time. No extended inertial range, equilibrium or asymptotic flux is established.

All programmed final assertions passed. Maximum relative drift across 60 runs [N,E,Px,Py,H] = [5.00334257e-7,8.17362949e-7,6.71620698e-7,6.69987884e-7,1.85730201e-6]. Across M=8 fine runs [7.89668286e-9,1.39571492e-8,1.04664790e-8,1.04529720e-8,2.69321574e-8]. Maximum final high-energy-fraction difference between time tolerances 2.9743622842470785e-10; between cutoffs .0017729301550692134. No CI replay or laboratory confirmation. This is finite-time resonant dynamics, not an independently generated logarithmic oscillator frequency, critical exponent or arithmetic law. Native couplings differ with dispersion, matched controls are diagnostic rather than one common constitutive material. Four phases, one random material, finite positive-quadrant restriction, arbitrarily chosen cutoff and observation duration. No direct zeta-mode comparison or literature priority claim. Scoped internal result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. P1/G1 OPEN.

Reproduction: save code below as as83.py; OPENBLAS_NUM_THREADS=1 python as83.py > as83.jsonl. Prints full measurements, checks temporal/cutoff agreement and conservation.

~~~python
import numpy as np, json
from scipy.integrate import solve_ivp

def setup(M,kind,matched=False):
    m,n=np.meshgrid(np.arange(1,M+1),np.arange(1,M+1),indexing='ij'); m=m.ravel();n=n.ravel();prod=m*n
    w={'product':lambda:prod.astype(float),'quadratic':lambda:(m*m+n*n)/2,'power08':lambda:prod**.8,'random':lambda:prod*np.random.default_rng(8312).uniform(.9,1.1,(64,64))[m-1,n-1]}[kind]()
    weight=prod/np.sqrt(prod if matched else w)/3
    i,j=np.indices((len(m),len(m)));i=i.ravel();j=j.ravel()
    keys=np.stack([m[i]+m[j],n[i]+n[j],np.rint((w[i]+w[j])*1e9).astype(np.int64)],axis=1)
    _,grp=np.unique(keys,axis=0,return_inverse=True)
    pair=weight[i]*weight[j];ng=int(grp.max()+1)
    def sums(x):return np.bincount(grp,weights=x.real,minlength=ng)+1j*np.bincount(grp,weights=x.imag,minlength=ng)
    def H(a):return .5*np.sum(abs(sums(pair*a[i]*a[j]))**2)
    def rhs(t,a):
        q=2*pair*a[j].conj()*sums(pair*a[i]*a[j])[grp];return -1j*(np.bincount(i,weights=q.real,minlength=len(m))+1j*np.bincount(i,weights=q.imag,minlength=len(m)))
    return m,n,w,H,rhs,ng,len(i)

def run(M,kind,seed,tol,T=2,matched=False):
    m,n,w,H,rhs,ng,npair=setup(M,kind,matched); rng=np.random.default_rng(seed)
    initial=(m<=3)&(n<=3);a=np.zeros(len(m),complex);a[initial]=np.exp(1j*rng.uniform(0,2*np.pi,initial.sum()))/np.sqrt(initial.sum())
    def observ(a):
        q=abs(a)**2;return np.array([q.sum(),q@w,q@m,q@n,H(a)])
    o=observ(a);times=np.linspace(0,T,81);s=solve_ivp(rhs,(0,T),a,rtol=tol,atol=tol*.01,t_eval=times,method='DOP853');assert s.success
    q=abs(s.y)**2;mom=np.array([observ(b) for b in s.y.T]);drift=np.max(abs(mom-o)/np.maximum(abs(o),1e-15),axis=0)
    high=w>w[initial].max()+1e-8
    frac=(w[high]@q[high])/o[1]; action=q[high].sum(axis=0);logmean=np.log(w)@q
    shell=np.floor(np.log2(w/w[initial].max())).astype(int);sh={str(k):float(np.sum(w[shell==k]*q[shell==k,-1])/o[1]) for k in np.unique(shell)}
    return dict(kind=kind,matched=matched,M=M,seed=seed,tol=tol,groups=ng,pairs=npair,peak_high_energy=float(frac.max()),final_high_energy=float(frac[-1]),final_high_action=float(action[-1]),logmean_change=float(logmean[-1]-logmean[0]),shells=sh,drift=drift.tolist(),nfev=s.nfev)
if __name__=='__main__':
    rows=[]
    for kind in ['product','quadratic','power08','random']:
        for seed in [83,84,85,86]:
            for M,tol in [(6,1e-8),(6,1e-10),(8,1e-10)]:
                rows.append(run(M,kind,seed,tol));print(json.dumps(rows[-1]),flush=True)
    for kind in ['quadratic','power08','random']:
        for seed in [83,84,85,86]:
            rows.append(run(8,kind,seed,1e-10,matched=True));print(json.dumps(rows[-1]),flush=True)
    assert max(max(r['drift']) for r in rows)<1e-5
    for k in range(0,48,3):assert abs(rows[k]['final_high_energy']-rows[k+1]['final_high_energy'])<1e-5
    for k in range(0,48,3):assert abs(rows[k+1]['final_high_energy']-rows[k+2]['final_high_energy'])<.003
~~~

Physical prediction: in an independently calibrated mixed-strain medium, prepare broadband travelling waves and measure outgoing energy and wavevector over slow time while decreasing drive and measuring the actual dispersion. Product dispersion offers a continuum of additive pair partitions, rather than a privileged geometric ladder. Compare exact versus slightly detuned transitions at the same physical coupling to separate coherent beating from redistribution. No substantial fundamental discovery or decisive falsification of broader RH-as-physics hypothesis; no notification warranted.

RESUME HERE: go beyond the exact-resonance truncation, which artificially forbids detuned transport. Test physical resonance broadening in a finite-width detuned channel with native quartic coupling and conserved full Hamiltonian, using the ratio of independently measured detuning to nonlinear frequency shift and controls, not a fitted arithmetic threshold. Then compare whether any robust logarithmic scale emerges across a broadband preparation without constructing it. Manager may audit the canonical Hamiltonian derivative and pair symmetry first.
