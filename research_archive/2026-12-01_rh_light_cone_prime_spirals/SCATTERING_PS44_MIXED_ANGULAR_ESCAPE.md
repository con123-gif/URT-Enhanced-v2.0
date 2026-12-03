# PS44 — reciprocal mixed-angular escape: perturbative path length versus prime order
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-lattice selection bound and executed finite experiment. P1 OPEN. Manager audit requested. No routine notification.

Continuity: root AGENTS read, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD through M50 blob 8d1e90c6ba5deeb9edfa316d6d038d672f9b8ef6, PS42 blob fa20e21c171ce102189a04cadbff962f4dfcd77e, PS43 commit 3806a211435fcacd7f413f53fb6d9b8f9da1fef9. Continue PS43's axial escape question, but replace metric wave PDE by a conservative coupled-mode lattice with local onsite interaction to isolate mixed-order selection. Does not test the PS43 negative stiffness threshold or autonomous instability. M50's orientation-action assignment is not repeated here (earlier rotor investigations); manager may redirect next. Prior full conversations and unrelated Cathedral ledgers not exhaustively recovered. One new file only; no old project, gates, schedules or workflow edits. No claim of literature novelty.

## Model and conservation
Dimensionless complex wave envelope psi on periodic axial lattice N and periodic angular lattice M, with norm sum |psi|^2=1. Time unit hbar/J for axial hopping energy J, length unit axial lattice spacing; set J=1. Angular nearest-neighbor Laplacian scaled so its m=1 energy is exactly 1; eigenvalues d_m=sin^2(pi*m/M)/sin^2(pi/M). Axial eigenvalues 2-2cos(k). Let L be the sum of both positive lattice Laplacians. Define real local potential V=-f(x)/2, B_j=f(x)cos(r_j theta), and mechanically free real coordinates q_j,p_j, with unit dimensionless inertia, frequency Omega=.35. Hamiltonian
H=<psi,L psi>+sum_(x,theta)(V+sum_j q_j B_j)|psi|^2+(|p|^2+Omega^2|q|^2)/2.
i psi_t=(L+V+sum q_j B_j)psi, q_t=p, p_t=-Omega^2 q-<psi,B_j psi>.
Hermiticity yields norm conservation, Hamiltonian autonomy yields energy conservation. This is a discrete Schrödinger-envelope analog, NOT a relativistic wave equation or deformable metric continuum. The shape controls enter onsite detuning, not actual metric inertia. It isolates angular channel conversion and reciprocal force. All parameter choices are model inputs, not fitted to arithmetic or measurements.

Prepare a localized axial well mode with angular m=1 and initial q_j=a,p_j=0. Lowest axial eigenvalue estimated using Dirichlet tridiagonal well (boundary tails negligible by localization; no exact claim for periodic initial eigenstate), m=1 carrier energies .76586,.74499,.73345 for exp,power,random. Each is within the m=0 exterior axial band [0,4] but below the m=1 threshold 1. Evolution uses periodic axial lattice; finite window and large buffer, not an infinite-volume linewidth calculation.

## Exact finite-time perturbative selection rule
For initial amplitudes q_j=a (or scaled by fixed real coefficients), finite-dimensional analytic ODE solutions are analytic near a=0 on every fixed finite observation interval, by analytic dependence and the bounded norm and finite mechanical forcing. At a=0 the pure m=1 wave has axisymmetric density, q=p=0 invariant. At order d in a, the wave Taylor coefficient can have angular labels only in 1+S_d modulo M, where S_d comprises sums of at most d signed generators ±r_j (including 0). Mechanical coefficient q_j at order d can be nonzero only if ±r_j belongs to S_d. To prove jointly, start with the pure m=1 state and zero shape at order zero. A density coefficient at degree d is made from products of wave coefficients of degrees k,d-k; its angular support is S_d by subtraction. Mechanical projection onto B_j selects ±r_j. The degree-d wave forcing is sum B_j q_j^(k) psi^(d-k), k>=1, so shifts by ±r_j in S_k preserve the support bound; the linear free propagator preserves labels. At degree d the coupled wave/mechanics linearized block is closed on these supports: excluded q_j^(d) can couple only to excluded sidebands and those have zero initial data and no lower-order forcing. Uniqueness gives the asserted induction. This reasoning applies to the exact ODE, not just the chosen splitting, and angular indices are modulo M.

Define d_* as the shortest number of signed generator steps needed to reach -1 from 0 modulo M. Then exterior zero-channel amplitude is O(a^d_*) and exterior norm fraction is O(a^(2d_*)) for fixed time; an upper bound, not a guaranteed nonzero coefficient. For (3,4), 3-4=-1 so d_*=2. For (3,5), -3-3+5=-1 and no one- or two-step sum works, so d_*=3 for tested M=60,120. (2,4) has no path at all; even angular steps preserve odd m exactly. With only q3 or q4 initially nonzero in the (3,4) model, that shape axis is invariant: rotation by 2pi/r with a compensating internal phase preserves the initial pure m=1 wave, the density remains r-fold symmetric, and the other shape force vanishes since its index is not divisible by r. Thus no zero-channel flux from either alone despite both mechanically free coordinates. This statement relies on complex traveling angular envelope rather than a standing real cos(theta) field whose density includes 2m. At least two nonzero seeds are needed here. No claim of spontaneous selection from symmetric data.

The shortest signed path is controlled by angular differences, not primality. Composite-containing pair (3,4) produces lower-order leakage than prime pair (3,5). The same effect persists for smooth/power/random axial profiles. Prediction: at fixed observation time and weak calibrated shape amplitudes, doubling both seeds gives a factor near 16 or 64 in zero-channel norm, provided leading coefficients are nonzero; a single seed or common even divisor forbids this channel. No prime log spectrum or RH threshold emerges. This does not disprove all possible arithmetic physics.

## Executed local Python experiment
27 integrations: 18 profile/order/amplitude cases, 4 single/smaller seed cases, 5 time/angular refinement cases. N=192, M=60 or 120, T=32, dt=.04 or .02. Exterior zero-channel norm measured outside cuts x=-8/+8. Independent current ledger J_{j,j+1}=2 Im(conj(z_j) z_{j+1}), z=orthonormal angular Fourier m=0. Outside support of f the axial continuity law has no angular source. Net outward current at both cut edges is J_right-J_left; periodic outer seam internal to exterior and cancels. This is norm/action flux, not energy flux; total Hamiltonian energy is separately monitored. Wave number-dependent energy current and all-channel escape not measured. Symmetric split subflows are exact for each split Hamiltonian: mechanical drift, onsite potential+mechanical kick (density frozen), free wave propagation. Exact discrete norm conservation up to roundoff. Total energy approximately conserved by integrator.

Baseline exterior norm at a=.04 and .08:
profile | orders | .04 | .08 | ratio
exp | 3,4 | 1.8595182154e-8 | 2.9735756503e-7 | 15.9911079421
exp | 3,5 | 3.8441642768e-13 | 2.4565548767e-11 | 63.9034833004
power | 3,4 | 1.4369622858e-8 | 2.2980240371e-7 | 15.9922362602
power | 3,5 | 2.1733755651e-13 | 1.3898462434e-11 | 63.9487378848
random | 3,4 | 1.9366824002e-8 | 3.0952191030e-7 | 15.9820686276
random | 3,5 | 4.6101916244e-13 | 2.9476706657e-11 | 63.9381376262

At exp .02, exterior norm 1.1623596894e-9 (3,4), 6.0087753886e-15 (3,5). Forbidden maximum zero norm <1.2e-30 across single-seed and even-divisor controls. Maximum absolute Hamiltonian drift 2.193415820350708e-5, norm drift 4.779510121011299e-13, exterior ledger discrepancy 9.217175587524494e-13. Refined exp a=.08, dt=.02 M60: 3.0619599686e-7, 2.5520616179e-11 respectively; M120: 3.0142521986e-7, 2.5309072010e-11. Time and angular refinement not a proof of convergence, no axial continuum test. Mechanical coordinates actually integrated, not prescribed sinusoidal signals. Initial q magnitudes stayed at or below initial maxima in mixed 3,4 and 3,5 examples, so no instability evidence. An initial postprocessing assertion mistakenly indexed maximum zero norm as the flux residual and energy error as norm error; corrected indices and all final assertions passed without changing trajectories or tolerances. First attempted shell script launch for direct metric extension failed before execution; no results from it used. No CI or lab validation.

## Reproduction (local executed Python, consolidated final index correction)
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
def run(kind,orders,a,dt=.04,N=192,M=60,T=32):
    x=np.arange(N)-N//2; theta=2*np.pi*np.arange(M)/M
    f=np.maximum(1-(x/4)**2,0)**3
    if kind=='exp': f*=np.exp(-(x/4)**2)
    if kind=='random':
        c=np.random.default_rng(441203).uniform(-.08,.08,4)
        f*=1+sum(v*np.cos((i+1)*np.pi*x/4+.23*i) for i,v in enumerate(c))
    B=np.array([f[:,None]*np.cos(r*theta) for r in orders])
    V=-.5*f
    l,v=eigh_tridiagonal(2+V,np.full(N-1,-1.),select='i',select_range=(0,0))
    assert -1<l[0]<0
    psi=v[:,0,None]*np.exp(1j*theta)/np.sqrt(M)
    q=np.array(a,dtype=float); p=np.zeros_like(q); Om=.35
    e=2-2*np.cos(2*np.pi*np.fft.fftfreq(N))
    m=np.fft.fftfreq(M,1/M)
    E=e[:,None]+(np.sin(np.pi*m/M)/np.sin(np.pi/M))**2
    n=round(T/dt); dt=T/n; phase=np.exp(-1j*E*dt)
    def obs():
        z=np.fft.fft(psi,axis=1,norm='ortho')[:,0]
        left=N//2-8; right=N//2+8
        ex=np.sum(abs(z[:left+1])**2)+np.sum(abs(z[right+1:])**2)
        flux=2*np.imag(np.conj(z[right])*z[right+1]-np.conj(z[left])*z[left+1])
        return ex,flux,np.sum(abs(z)**2)
    def H():
        return np.sum(E*abs(np.fft.fft2(psi,norm='ortho'))**2)+np.sum((V[:,None]+np.einsum('r,rij->ij',q,B))*abs(psi)**2)+.5*(p@p+Om**2*(q@q))
    def kick(h):
        nonlocal psi,p
        p-=h*(Om**2*q+np.einsum('rij,ij->r',B,abs(psi)**2))
        psi*=np.exp(-1j*h*(V[:,None]+np.einsum('r,rij->ij',q,B)))
    H0=H(); e0,F,_=obs(); ledger=0; herr=0; nerr=0; maxz=0; qmax=abs(q).copy()
    for i in range(n):
        q+=dt/2*p; kick(dt/2)
        psi=np.fft.ifft2(phase*np.fft.fft2(psi))
        kick(dt/2); q+=dt/2*p
        ex,Fnew,z=obs(); ledger+=dt/2*(F+Fnew); F=Fnew; maxz=max(maxz,z); qmax=np.maximum(qmax,abs(q))
        if i%20==0 or i==n-1:
            herr=max(herr,abs(H()-H0));nerr=max(nerr,abs(np.sum(abs(psi)**2)-1))
    return (kind,orders,a,dt,N,M,float(1+l[0]),ex,maxz,abs(ex-e0-ledger),herr,nerr,qmax.tolist())
rows=[]
for k in ['exp','power','random']:
    for r in [(3,4),(3,5),(2,4)]:
        for a in [.04,.08]:
            rows.append(run(k,r,[a,a]))
extra=[]
for a in [[.08,0],[0,.08],[.02,.02]]:
    extra.append(run('exp',(3,4),a))
extra.append(run('exp',(3,5),[.02,.02]))
for r in [(3,4),(3,5),(2,4)]:
    extra.append(run('exp',r,[.08,.08],dt=.02,M=60))
for r in [(3,4),(3,5)]:
    extra.append(run('exp',r,[.08,.08],dt=.02,M=120))
allrows=rows+extra
for z in allrows: print(z)
assert max(z[9] for z in allrows)<1e-10 and max(z[10] for z in allrows)<3e-5 and max(z[11] for z in allrows)<1e-10
assert max(z[8] for z in allrows if z[1]==(2,4) or min(z[2])==0)<1e-24
for k in ['exp','power','random']:
    for r,power in [((3,4),4),((3,5),6)]:
        a,b=[z for z in rows if z[0]==k and z[1]==r]
        ratio=b[7]/a[7]
        assert abs(ratio/2**power-1)<.03
        print(k,r,ratio)
print('max',len(allrows),*[max(z[i] for z in allrows) for i in [9,10,11]])
~~~

Physical discriminator: an angular photonic/atomic coupled-mode ring with axial escape and two independently calibrated mechanical detuning harmonics. Prepare trapped m=1, calibrate both shape stiffnesses and wave coupling, release both seeds, measure zero-angular output integrated norm at fixed time, compare two-seed vs single-seed and orders 3,4 vs 3,5 vs 2,4. Wave energy flux is not identical to envelope norm flux; actual platform needs measurement of both and mechanical work. No independently calibrated material parameters or continuum proof. Model provides a generic arithmetic-of-angular-indices counterexample to prime-specific preference, not a falsification of RH as fundamental physics.

RESUME HERE: manager audit the joint Taylor-support induction (degree-d coupled block) and flux ledger. Next: honor board orientation/torque direction or restore actual metric wave with two free deformations and measure energy flux, not another prescribed-order envelope sweep. Need a physical mechanism that selects its own angular orders rather than encoding them. No substantial arithmetic-specific discovery warrants notification.