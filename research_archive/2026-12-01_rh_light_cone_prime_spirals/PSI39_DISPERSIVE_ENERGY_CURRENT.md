# PSI39 — 2026-12-03 — autonomous sideband conversion with zero reciprocal force

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite Hamiltonian identity and invariant subspace; P1/G1 OPEN. No notification recommended: known physical mechanism, no arithmetic selection or broad falsification.

Preflight: AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md latest M46 (blob 658432106d71ba5f5d25c678ebd32267133d892e), PSI38 at cff7a84286cff7fe80d4495e2fb3b37d0ce0ad90. Manager assigns actual many-channel escape/return local energy flux, not mechanical holonomy. PSI38 measured action/angular momentum flux only. Prior conversation summaries and previous receipts are not independent replays; full historical/peer archive not exhausted. Prior work on balanced Stokes/anti-Stokes and multimode detuning is established, e.g. Kharel et al., https://pmc.ncbi.nlm.nih.gov/articles/PMC6450694/ ; this classical finite Hamiltonian example is not a priority claim or quantum noise calculation.

## Autonomous model
Three finite open chains (input a, high b, low c), hub h, oscillator q,p with mass 1 and frequency Om. H = (p²+Om² q²)/2 + sum eps_jn |u_jn|² - 2 Re[sum J_jn conj(u_jn)u_j,n+1 + conj(h)(gin a0+g q(b0+c0))]. All real parameters. i udot=partial H/partial conj(u), qdot=p, pdot=-Om²q+2g Re[conj(h)(b0+c0)]. Global U(1) implies wave action A=|h|²+sum |u|²; autonomy implies H conserved. Units t0, A0; energy A0/t0, action A0, q dimensionless, oscillator mass scaled to A0*t0, p in A0, frequencies in 1/t0. Carrier shift adds omega_c A to H and a common wave phase, with no oscillator effect. The relative energy current can be negative without negative physical energy; omega_c=3 in these units gives positive far-lead bands in all tested cases. No external drive after preparation except frozen control, which is a static constrained Hamiltonian.

## Exact local flux
At cut m-1 to m define region energy E_R = sum_{n>=m} eps_n |u_n|² - 2 Re sum_{n>=m} J_n conj(u_n)u_{n+1}, excluding cross-cut bond. Let H_R internal Jacobi operator and V†u_L=-J_{m-1}u_{m-1} e_m. Differentiating gives E_Rdot=2 Im(u_R† H_R V†u_L), internal term vanishes. Thus j_A=2J_{m-1} Im(conj(u_{m-1})u_m), j_E=eps_m j_A-2J_{m-1}J_m Im(conj(u_{m-1})u_{m+1}). Both are exact time-local signed cross terms, and integrate to changes in region action and energy. Carrier shift j_E -> j_E+omega_c j_A. For uniform monochromatic traveling wave exp(i k n-i E t), E=eps-2J cos k, j_E=E j_A. A finite packet need not obey this at each instant. No boundary-bond energy silently assigned; total ledger includes every bond.

## Exact balanced conversion symmetry
Input and hub onsite zero, output onsite eps_b,n=-eps_c,n and output bonds identical site by site, initial input even sites real, odd sites imaginary, hub initially imaginary, and output pair initially empty. For real q(t), the subspace a_n=(-1)^n conj(a_n), h=-conj(h), c_n=(-1)^n conj(b_n) is invariant. Verify by conjugating each equation: staggered parity changes nearest-neighbor signs, mirrored onsite terms restore sign of detuning, and hub sign restores common boundary source. The hub derivative is imaginary since a0 and b0+c0 are real. The oscillator force 2g Re[conj(h)(b0+c0)] vanishes identically. Uniqueness then gives q=q0 cos(Om t)+(p0/Om)sin(Om t), even at finite wave action and for spatially disordered but paired bonds. This is an exact invariant preparation, not an attractor or weak-field approximation. At every output cut, j_A,b=j_A,c and j_E,b=-j_E,c (relative to carrier); likewise all corresponding region actions equal and relative energies opposite. Thus a reciprocal autonomous oscillator can enable conversion across disjoint wave bands without any change to its own energy, not merely zero averaged energy transfer. The incoming field supplies absolute energy; the two signed relative energy fluxes balance. Zero seed q=p=0 with empty outputs instead stays trapped in input/hub subsystem. No spontaneous generation of the mechanical oscillation in this invariant initial family.

The balanced theorem holds for arbitrary mirror detuning profiles and matched real bonds, not a special frequency. Breaking mirror symmetry allows oscillator heating or cooling. Equal branch actions alone do not diagnose zero energy exchange: two identical HIGH output bands give equal output actions while both relative energy fluxes are positive and oscillator is depleted. This is a discriminating independent energy observable, not an RH analogy. Sideband frequency is set by calibrated dispersion and oscillator, no primes encoded or emerged.

## Executed local receipt
Python/NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1; 12 cases at two tolerances (24 integrations), 361 sampled states each, N=120, m=8, T=90. All final assertions passed. Max fine absolute total ledger residual 1.00834430e-9; max integrated local-flux residual 1.71205938e-10; terminal amplitude max 9.25374520e-12. Coarse conservation residual reached 1.1841317748562119e-7, within declared 2e-7 threshold. Fine/coarse final observables agree within asserted 2e-6. No infinite-lead claim. Selected fine results: B denotes full-chain action (including any near-junction remnant), Efar relative energy beyond cut; the oscillator energy change is separate.
- matched flat, Om=1.5: Bhigh=Blow=.40963617, Efar high=.614947541, low=-.614947541, oscillator delta=-1.91e-10 (numerical drift); force max 1.63e-16.
- off-resonance Om=.5: Bhigh=Blow=.000313004; static frozen q=1 control .000000120598 each; zero seed exactly zero. Matched power and random controls high/low .40913748 and .36596321 each respectively, zero force to numerical precision.
- lower onsite shifted +.4: Bhigh=.43815628, Blow=.18294249, Efar high=.64888885, low=-.24829802, oscillator delta=-.3828220877.
- low hopping reduced by .75: Bhigh=.38213599, Blow=.49922169, Efar high=.573999634, low=-.749716762, oscillator delta=+.1756285572.
- two high bands (shift +3): Bhigh=Blow=.29500858, Efar both .44159152, oscillator delta=-.8850256952. Equal action splitting does not imply energy neutrality.
- golden prepared q0=1/phi: Bhigh=Blow=.23052647, not golden selective. Nonzero initial p=.7 and action .6: each .26510486; oscillator delta=-2.37e-10.
- shift -.5: Bhigh=.44072143, Blow=.05288537, oscillator delta=-.5817534551.
No failed assertions in executed script. Physical parameters chosen as dimensionless illustrative controls, not inferred universal constants or fitted to zeta.

## Reproduction (executed code)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=120; m=8; T=90.; x=np.arange(N); phi=(1+np.sqrt(5))/2
def run(kind,Om,delta,q0,p0,amp,tol):
    eps=np.zeros((3,N));eps[1]=1.5;eps[2]=-1.5+delta
    J=np.ones((3,N-1))*.5;J[1:]=.22
    if kind=='power':J[1:]*=(1+x[:-1]/30)**(-.2)
    if kind=='random':J[1:]*=np.random.default_rng(391203).uniform(.85,1.15,N-1)
    if kind=='asym':J[2]*=.75
    g=.30;gin=.5; frozen=kind=='frozen'
    y=np.zeros(1+3*N+2+6,complex); a=np.exp(-((x-23)/8)**2/2-1j*np.pi*x/2); y[1:N+1]=np.sqrt(amp)*a/np.linalg.norm(a);y[-8:-6]=[q0,p0]
    def unpack(y):return y[0],y[1:1+3*N].reshape(3,N),y[-8].real,y[-7].real
    def rhs(t,y):
        h,b,q,p=unpack(y);d=np.zeros_like(y);v=np.array([gin,g*q,g*q]); db=d[1:1+3*N].reshape(3,N)
        db[:]=-1j*eps*b;db[:,:-1]+=1j*J*b[:,1:];db[:,1:]+=1j*J*b[:,:-1];db[:,0]+=1j*v*h;d[0]=1j*np.dot(v,b[:,0]);
        if not frozen:d[-8]=p;d[-7]=-Om**2*q+2*g*np.real(h.conjugate()*(b[1,0]+b[2,0]))
        j=2*J[:,m-1]*np.imag(b[:,m-1].conjugate()*b[:,m]);je=eps[:,m]*j-2*J[:,m-1]*J[:,m]*np.imag(b[:,m-1].conjugate()*b[:,m+1]);d[-6:-3]=j;d[-3:]=je
        return d
    def ledger(y):
        h,b,q,p=unpack(y);v=np.array([gin,g*q,g*q]);A=abs(h)**2+np.sum(abs(b)**2);osc=(p*p+Om**2*q*q)/2
        E=osc+np.sum(eps*abs(b)**2)-2*np.real(np.sum(J*b[:,:-1].conjugate()*b[:,1:])+h.conjugate()*np.dot(v,b[:,0]));Ar=np.sum(abs(b[:,m:])**2,axis=1);Er=np.sum(eps[:,m:]*abs(b[:,m:])**2,axis=1)-2*np.real(np.sum(J[:,m:]*b[:,m:-1].conjugate()*b[:,m+1:],axis=1));return np.r_[A,E],np.r_[Ar,Er],osc
    base,far0,osc0=ledger(y);sol=solve_ivp(rhs,(0,T),y,t_eval=np.linspace(0,T,361),method='DOP853',rtol=tol,atol=tol*.02);assert sol.success
    records=[ledger(z) for z in sol.y.T]; cons=max(np.max(abs(a-base)) for a,b,c in records); flux=max(np.max(abs(b-far0-z[-6:].real)) for (a,b,c),z in zip(records,sol.y.T)); bound=max(np.max(abs(unpack(z)[1][:,-1])) for z in sol.y.T);assert cons<2e-7 and flux<2e-7 and bound<1e-5,(cons,flux,bound)
    z=sol.y[:,-1];h,b,q,p=unpack(z); _,far,osc=records[-1]; B=np.sum(abs(b)**2,axis=1); E=far[3:]; force=max(abs(2*g*np.real(unpack(z)[0].conjugate()*sum(unpack(z)[1][1:,0]))) for z in sol.y.T)
    if delta==0 and kind!='asym':
        assert max(abs(B[1]-B[2]),abs(E[1]+E[2]),abs(osc-osc0),force)<2e-7
        if not frozen:assert np.max(abs(sol.y[-8].real-(q0*np.cos(Om*sol.t)+p0/Om*np.sin(Om*sol.t))))<2e-7
    if q0==p0==0:assert B[1]+B[2]<1e-14
    print(kind,Om,delta,q0,p0,amp,'B',B,'Efar',E,'osc change',osc-osc0,'force',force,'errors',cons,flux,bound,flush=True)
    return np.r_[B,E,osc-osc0],np.array([cons,flux,bound])
if __name__=='__main__':
    cases=[('flat',1.5,0,1,0,1),('flat',.5,0,1,0,1),('frozen',1.5,0,1,0,1),('flat',1.5,0,0,0,1),('power',1.5,0,1,0,1),('random',1.5,0,1,0,1),('flat',1.5,.4,1,0,1),('asym',1.5,0,1,0,1),('flat',1.5,0,1/phi,0,1),('flat',1.5,0,1,.7,.6),('flat',1.5,3.,1,0,1),('flat',1.5,-.5,1,0,1)]
    out=[]
    for c in cases:
        a,e=run(*c,2e-9);b,f=run(*c,2e-11);assert np.max(abs(a-b))<2e-6;out.append((b,f))
    assert sum(out[0][0][1:3])> .3 and sum(out[0][0][1:3])> 5*sum(out[2][0][1:3]);assert abs(out[6][0][-1])>1e-3
    print('fine maxima',np.max([f for b,f in out],axis=0))
~~~

## Manager handoff and next
Audit cut sign and mirror invariance, compare identical-high control (same output action) to mirror case (opposite relative energy). Physical measurement: calibrate output band centres/hoppings and oscillator frequency before test; measure local complex field at three sites across a cut, oscillator displacement and momentum, and integrated absolute energy after adding carrier. Compare matched mirrored disorder to one-sided detuning and static/zero-seed controls. Classical coherent initial packet and harmonic oscillator; no quantum shot noise, material loss, actual device or continuum certification. Finite transient record, not infinite-time escape distribution. No RH-specific law, logarithmic spectrum or prime population generated. Retire repetitive tuned sideband and rotor sweeps. Next consider independently generated multi-loop escape network with path-dependent oscillator memory and a channel-resolved energy-return distribution, testing whether nontrivial signed interference survives generic detuning; avoid compact modes, manager mechanical holonomy and static externally prepared commensurability. No edits to previous archive, manager board, schedules or protected workflows. No independent audit or CI acceptance claimed.
