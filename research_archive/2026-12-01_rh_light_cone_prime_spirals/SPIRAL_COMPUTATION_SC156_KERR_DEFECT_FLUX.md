# SC156 — autonomous nonlinear defect: noncompact storage and two independent flux ledgers
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped identities, independent audit pending. P1/G1 OPEN. Manager handoff.

Continuity: root AGENTS, state 91e1c96f, log opening 4fccb595, protocol ca67d897, continuity 61459cfd, latest BOARD 07e68e68 (M158), computation b5cf0ec0, interactions 63cdcb79, obligations 0071748d; root CI summary 1ae7d41d unrelated to this experiment (archive failures also present). Prior SC155b commit b5513b136f0901cfd41c5ad90cb55ab9b6f2e8ca read in full: compact support required two offset constraints and measure-zero alignment. Here the mechanism is different: one nonlinear defect, noncompact exponential tails and independent boundary flux integrals, not another compact-state calculation. Retrieved history includes P-M44 nonlinear localized waves with continuously variable frequency, P-U8 homogeneous Kerr no autonomous winding and P-G86 flux in a different model; no claim that standard discrete nonlinear impurity results are literature-novel. Full historical transcripts and exhaustive auxiliary-file search incomplete. No previous project, board, workflow, physical gate, registry or schedule edits.

## Model and exact result
An autonomous nearest-neighbor coupled-mode chain on Z, i hbar dot a_j = J(a_(j-1)+a_(j+1))+U delta_(j0)|a_0|²a_0, J>0, U>0. This is an effective Kerr envelope model, not full electromagnetic material dynamics. Action N=sum |a_j|² (dimensionless normalization); Hamiltonian H=2J Re sum conj(a_j)a_(j+1)+U |a_0|^4/2. J and U have energy units, hbar energy*time. U(1) and time translation give conservation of N,H; the bounded hopping operator has norm <=2J. Global finite-action dynamics follows from locally Lipschitz vector field and constant N. Hence whenever H>2JN,
|a_0(t)|² >= sqrt(2(H-2JN)/U) for every t.
For an initially occupied single defect this sufficient trapping condition is UN>4J. It is not necessary.

All nonzero single-frequency square-summable states a_j(t)=A_j exp(-iEt/hbar) can be classified. In-band or band-edge tails solve the free constant-coefficient recurrence and are not square summable unless identically zero on each half-line, which then forces the defect zero. Outside the band use A_j=A exp(-kappa |j|) for E>2J, with alternating signs for E<-2J; the defect condition is U|A|²=sign(E)*sqrt(E²-4J²). For positive U only the upper branch exists, E=2J cosh(kappa), U|A|²=2J sinh(kappa), kappa>0. Since N=|A|² coth(kappa), E=UN exactly. Thus stationary localized states exist iff UN>2J (unique shape up to phase at fixed N); no discrete arithmetic selection of E. They are not compact, so this does not contradict SC155b. H=(E²+4J²)/(2U), H-2JN=(UN-2J)²/(2U). Central fraction |A|²/N=sqrt(1-(2J/(UN))²), localization length in lattice sites =1/acosh(UN/(2J)). Near threshold UN=2J(1+epsilon), length ~1/sqrt(2epsilon), central fraction ~sqrt(2epsilon). This gives a tunable material/amplitude threshold and a square-root onset, not a universal RH exponent. Existence not proof of asymptotic capture or nonlinear stability.

## Independently integrated outgoing ledgers
Let R>=1; local action N_R=sum_(|j|<=R)|a_j|², H_R retains only internal bonds plus defect energy. Define rightward action current I_j=-(2J/hbar) Im(conj(a_j)a_(j+1)); dot N_R=I_(-R-1)-I_R. If R>=2, the local energy gradients at the two boundary sites equal J a_(R-1), J a_(-R+1). Since interior gradients agree with full H, only the exterior coupling contributes to dot H_R. Outward Hamiltonian power is
P_R=-(2J²/hbar) Im[conj(a_(R-1))a_(R+1)+conj(a_(-R+1))a_(-R-1)].
Exactly H_R(t)+integral_0^t P_R=H_R(0), and N_R(t)+integral_0^t (I_R-I_(-R-1))=N_R(0). Net flux includes backflow; signed envelope Hamiltonian is not positive physical optical energy. Shifting energy zero by C N shifts energy flux by C times action flux; no inference of nearly zero absolute radiated optical energy. Bench prediction: calibrate J,U independently, vary launch action, measure the stationary frequency and exponential tail (if prepared) as well as the conserved action/trapping inequality and integrated boundary currents. No primes, zeta modes, or fitted arithmetic constants in dynamics.

## Executed experiment
J=hbar=N=1, R=8, T=45, 181 samples. Three-site launch with central action .8 and neighboring action .2 divided by golden, sqrt2, power 2^.75, equal and seeded-random amplitude ratios. Quadrature sign choices give same H=.32U across profiles (up to roundoff); scramble phases uniform independently, not energy matched. U=0,3,8 selected as linear, below sufficient launch bound, and above. Three deliberately prepared stationary positive controls U=2.2,3,8. 66 final integrations across two resolutions. Initial coarse energy tolerance failed for U=8; increased resolution without relaxing tests. Then fixed a multidimensional max diagnostic error; reran all. Final assertions all passed. Worst fine absolute discrepancies in action, H, action-flux ledger, energy-flux ledger respectively 1.10474963e-11,7.37960804e-11,1.10474963e-11,7.37960804e-11; largest joint refinement discrepancy 8.28805913e-11. Finite chain boundaries at +/-110 and +/-140; no rigorous truncation error bound.

Matched quadrature U=8: all share exact lower bound .374165739. Measured sampled minimum central actions gold .562716396, sqrt2 .639027404, power .647826278, equal .643798118, random .568860889. Final central actions respectively .715726475,.715024848,.715118131,.715035734,.715890271. Integrated outward action respectively .241451197,.242210353,.242188010,.242230213,.241410821; outward signed envelope energy .008957620,.013483532,.013349536,.013601028,.008710813. No golden-specific retention. At U=0 matched final central action range .000233191 to .005495642; U=3 matched range .004772399 to .007013937; these finite values do not prove complete escape. Stationary central fractions .416597790,.745355992,.968245837 with numerical net boundary action flux <=4.92e-15 in magnitude. No spectral line arithmetic comparison because single-frequency branch already gives continuum of E and broadband launch spectra not measured.

Replay actually executed locally (OPENBLAS_NUM_THREADS=1 python /tmp/sc156.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(156)
phi=(1+np.sqrt(5))/2
profiles=[('gold',phi),('sqrt2',np.sqrt(2)),('power',2**.75),('equal',1.),('random',rng.uniform(.65,1.9))]
R=8; T=45.; ts=np.linspace(0,T,181)
# units J=hbar=N=1; positive hopping; Kerr defect only at site 0

def run(U,r,phase,kind,ext,tol):
    j=np.arange(-ext,ext+1); c=ext; n=len(j)
    z=np.zeros(n,complex)
    if kind=='stationary':
        E=U; k=np.arccosh(E/2); z=np.sqrt(np.tanh(k))*np.exp(-k*abs(j)); z=z.astype(complex)
    else:
        z[c]=np.sqrt(.8); z[c-1]=np.sqrt(.2/(1+r*r))*np.exp(1j*phase[0]); z[c+1]=r*np.sqrt(.2/(1+r*r))*np.exp(1j*phase[1])
    def rhs(t,y):
        a=y[:n]; h=np.zeros(n,complex); h[1:]=a[:-1]; h[:-1]+=a[1:]; h[c]+=U*abs(a[c])**2*a[c]
        current=lambda l:-2*np.imag(np.conj(a[l])*a[l+1])
        power=-2*np.imag(np.conj(a[c+R-1])*a[c+R+1]+np.conj(a[c-R+1])*a[c-R-1])
        return np.r_[-1j*h, current(c+R)-current(c-R-1),power]
    sol=solve_ivp(rhs,[0,T],np.r_[z,0j,0j],t_eval=ts,rtol=tol,atol=tol/100,method='DOP853',max_step=.08); assert sol.success
    a=sol.y[:n]; n0=abs(a[c])**2; norm=np.sum(abs(a)**2,axis=0); H=2*np.real(np.sum(np.conj(a[:-1])*a[1:],axis=0))+U/2*n0**2
    local=np.sum(abs(a[c-R:c+R+1])**2,axis=0); flux=sol.y[-2].real; ef=sol.y[-1].real
    Hloc=2*np.real(np.sum(np.conj(a[c-R:c+R])*a[c-R+1:c+R+1],axis=0))+U/2*n0**2
    d=np.array([max(abs(norm-norm[0])),max(abs(H-H[0])),max(abs(local+flux-local[0])),max(abs(Hloc+ef-Hloc[0]))]); assert max(d)<2e-8, (U,kind,d)
    bound=np.sqrt(max(0,2*(H[0]-2*norm[0])/U)) if U>0 else 0.
    assert min(n0)>=bound-2e-8
    if kind=='stationary': assert max(abs(n0-n0[0]))<2e-8 and max(abs(flux))<2e-8 and np.max(abs(a-z[:,None]*np.exp(-1j*U*ts)))<2e-8
    return np.array([H[0],bound,min(n0),n0[-1],flux[-1],ef[-1],*d]),np.stack([n0,local,flux,ef])

worst=np.zeros(5); rows=[]
def check(label,U,r,phase,kind):
    global worst
    a,x=run(U,r,phase,kind,110,2e-13); b,y=run(U,r,phase,kind,140,3e-14)
    diff=np.max(abs(x-y)); assert diff<3e-7
    worst=np.maximum(worst,[*b[-4:],diff]); rows.append(b)
    print(label,U,kind,np.array2string(b,precision=10), 'ref',diff)
for name,r in profiles:
    phase=tuple(rng.choice([-1,1],2)*np.pi/2)
    for U in [0.,3.,8.]:
        check(name,U,r,phase,'launch')
        check(name,U,r,tuple(rng.uniform(0,2*np.pi,2)),'scramble')
for U in [2.2,3.,8.]: check('exact',U,1.,(0.,0.),'stationary')
print('trajectories',2*len(rows),'worst',worst)
~~~

Limitations: model and U values chosen, no measured material calibration, one seed, small launch support, unmatched scrambled energies, finite observation and joint cutoff/tolerance refinement, no outgoing frequency-resolved measurement, no independent solver/audit/CI/lab. The results are standard-type nonlinear waveguide consequences; no claim of substantial new fundamental physical discovery, RH proof or decisive falsification of broad RH physics. RESUME HERE: next distinct step is to compute frequency-resolved outgoing action of broadband launches with a signed current cross-spectrum and energy/action sum rules, compare to linear dispersion and controls; do not repeat stationary sweeps. Manager audit exact thresholds and flux signs; no notification.