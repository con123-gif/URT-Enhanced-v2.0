# SC133 — autonomous optical-to-acoustic parametric branch gate

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped small-amplitude resonance and vertex; finite Floquet experiments executed. P1/G1 OPEN. Manager handoff: an autonomous microscopic conservative lattice can select a specific pair recurrence through a material-controlled resonance and a symmetry-controlled vertex. It does not select a logarithmic spectrum. No notification warranted.

## Continuity
Read root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD ec422494 through M134, SPIRAL_COMPUTATION b5cf0ec0, SC132 commit 51f348483257e34b33fa3b68224c7ea99937e2fa. Search BOARD, own report, SPIRAL_INTERACTIONS and ARITHMETIC_SPECTRUM for diatomic/optical/acoustic/three-phonon/mass ratio. Adjacent SPIRAL_INTERACTIONS already tested finite-time two-mode nonlinear transfer in diatomic chains; this is a distinct autonomous periodic optical orbit and its full Bloch tangent Floquet gate, not another two-mode forced response. SC132 established generic spectral trace threshold in autonomous support fields; M134 separates spatial and temporal frequencies. No old physical gate, workflow, board or other owner's file modified. Historical recovery not exhaustive; no independent replay or literature novelty claim. Separate project directive controls.

## Model and exact gate
Periodic cells with displacements a_j,b_j, masses m,rm, r>=1, positive common small-strain stiffness K. Length measured in an independently calibrated displacement unit L, time in sqrt(m/K); cell wave number q dimensionless in [-pi,pi]. Bond potentials in units K L^2: V_i(x)=x^2/2+c_i x^3/3+x^4/4 for i=1,2 and |c_i|<=1. Bonds are x_1=b_j-a_j, x_2=a_{j+1}-b_j. Hamiltonian is sum of kinetic energies and these potentials. It is time autonomous and translation invariant, hence energy and total mechanical momentum conserved; V_i''>=2/3 ensures strict convexity. Coefficients and mass ratio are chosen material controls, not inferred from primes or claimed universal. Total center of mass fixed on the optical orbit.

Uniform optical displacement d=b_j-a_j, a=-r d/(1+r), b=d/(1+r), yields the exact invariant orbit d''=-Omega^2[d+(c1-c2)d^2/2+d^3], Omega^2=2(1+1/r). For d(0)=A,d'(0)=0, small A>0, d(t)=A cos(Omega t)+O(A^2) over one period and period=2pi/Omega+O(A^2). The latter follows from the absence of a fundamental-frequency forcing in the order-A^2 correction (constant and second harmonic only), or the local analytic period expansion in energy. This is a prepared periodic pump, not externally driven. At zero strain the mass-normalized Bloch stiffness has diagonal 2,2/r and offdiagonal -(1+exp(-iq))/sqrt(r). With S=1+1/r its eigenfrequencies satisfy
omega_±^2=S±sqrt(S^2-4 sin^2(q/2)/r).
The acoustic band reaches sqrt(2/r) at q=pi, so the exact zero-amplitude kinematic resonance Omega=2 omega_-(q) exists iff 1<=r<=3, with sin^2(q/2)=3(r+1)^2/(16r). This is a continuous-Bloch result (infinite periodic lattice or Bloch-twisted boundary); an ordinary finite ring only admits discrete q and may miss resonance. At r=3 the root is at band edge; no claim of a nonzero finite-amplitude growth rate there. For fixed r>3 the acoustic half-frequency lies outside the band, but other channels or large-amplitude effects are not excluded.

At finite d the exact tangent matrix has diagonal k1+k2,(k1+k2)/r, offdiagonal -(k1+k2 exp(-iq))/sqrt(r), k1=1+2c1 d+3d^2, k2=1-2c2 d+3d^2. Write D(d)=D0+d D1+O(d^2). In a gauge making the offdiagonal of D0 real, the part of D1 not equal to (c1-c2)D0 is purely imaginary and offdiagonal. Thus its expectation in the real normalized acoustic eigenvector vanishes, giving <u_-,D1 u_->=(c1-c2)omega_-^2. For interior resonant q and 1<r<3, optical frequency at q equals sqrt(3) omega_-, so no other pair of the four signed frequencies ±omega_-, ±omega_+ is separated by an integer multiple of Omega at this q. The acoustic pair alone is degenerate modulo Omega. First-order degenerate Floquet perturbation (equivalently insert x=a(t)e^{i omega_-t}+conj(a)e^{-i omega_-t} in x''+omega_-^2[1+(c1-c2)A cos(2omega_- t)]x=0 and retain resonant terms) gives a 2x2 envelope generator with off-diagonal entries ±i(c1-c2)A omega_-/4, hence growing and decaying exponents ±|c1-c2| A omega_-/4+O(A^2). Off-resonant optical tangent components do not contribute to this leading splitting. If c1=c2, the first-order acoustic resonance vertex is exactly zero despite allowed kinematics. This is not an all-orders no-instability theorem. For c1=-c2 all instantaneous Bloch stiffnesses are scalar multiples of D0, so acoustic and optical tangent channels exactly decouple while the acoustic branch can still grow parametrically. In real space the pump supplies energy to a pair of counterpropagating perturbations; the tangent calculation neglects pump depletion and cannot predict nonlinear saturation. Physical growth rate multiplies dimensionless rate by sqrt(K/m). No prime labels, zeta amplitudes, URT or golden condition in the equations.

Falsifiable physical prediction: calibrate masses, harmonic stiffnesses and oriented cubic coefficients independently, prepare small uniform optical motion and inject weak counterpropagating acoustic modes near the predicted q; measure early exponential growth in amplitude and subsequent pump depletion separately. Equal oriented cubic coefficients suppress the leading channel even with identical harmonic dispersion; inversion-alternating cubic coefficients activate it. Vary r across 3 and A towards zero. Seed phase controls growth projection, not Floquet exponent. Finite ring detuning, damping, higher-order interactions and finite seed energy limit applicability. This predicts a material-selected frequency ratio 2:1, not multiple stable recurrence scales or prime specificity. The golden ratio is only one allowed mass ratio.

## Executed numerical experiment
Python NumPy/SciPy local container, exit 0. 30 parameter rows, two tolerance levels per row, each separately integrates the exact pump and the full complex 4x4 Bloch fundamental matrix: 60 pump and 60 tangent integrations. No rotating-wave truncation used in the integrator. Three amplitudes .02/.01/.005, golden, non-golden, square-root power mass ratio, uniform cubic, quartic-only, above-band and four seeded random material controls. Eight equally spaced initial acoustic quadrature phases per row, 100-period linear propagation via monodromy powers; this is phase sensitivity, not independently phase-scrambled broadband preparation. Power control refers only to mass ratio sqrt(2), not a broadband power-law spectrum. No finite-chain nonlinear depletion or laboratory test. q deliberately set by the analytic resonance, not selected by general initial data; above-band control q=pi. Matched harmonic dispersion for c1,c2 controls at r=2, not matched pump energies across all preparations. Numerical error estimates from tolerance comparison, no interval certification or independent integrator.

All assertions passed. Maximum absolute growth-rate refinement discrepancy 2.3704760376830336e-11; maximum symplectic form residual 7.67897515711658e-11; max relative sampled pump energy drift 1.452298281634512e-10. At A=.005 golden rate .00225230764918 vs leading .00224863429993; r=2 rate .00216860033819 vs .00216506350946; sqrt(2) rate .00231347193500 vs .00230969883128. Uniform-cubic, quartic-only and above-band rates below 1e-7 absolute at sampled q (tiny negative values roundoff). For A=.02 golden eight phase norm multipliers span .17847–23.57568 after 100 periods; r=2 span .17992–23.56936. These are tangent norms, not physical energy fractions. Random c1,c2 controls follow predicted vertex without any golden preference. All four random materials have |c1-c2|>.1 and meet 8% relative rate criterion. The model establishes a scoped symmetry gate, not a new fundamental RH law.

## Replay (actual executed source, /tmp/sc133.py)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
rng=np.random.default_rng(133)
phi=(1+np.sqrt(5))/2

def run(r,c1,c2,A,q,tol):
    S=1+1/r; Om=np.sqrt(2*S); z=np.exp(-1j*q)
    D0=np.array([[2,-(1+z)/np.sqrt(r)],[-(1+z.conjugate())/np.sqrt(r),2/r]])
    w,U=np.linalg.eigh(D0); wa=np.sqrt(w[0]); D1=np.array([[2*(c1-c2),-(2*c1-2*c2*z)/np.sqrt(r)],[-(2*c1-2*c2*z.conjugate())/np.sqrt(r),2*(c1-c2)/r]])
    assert abs(np.vdot(U[:,0],D1@U[:,0])-(c1-c2)*w[0])<1e-12
    def pump(t,y):
        d,v=y;return [v,-Om**2*(d+(c1-c2)/2*d*d+d**3)]
    def turning(t,y):return y[1]
    turning.direction=-1
    p=solve_ivp(pump,[0,4*np.pi/Om],[A,0],events=turning,dense_output=True,rtol=tol,atol=tol/100,max_step=.04)
    assert p.success and len(p.t_events[0])>=2
    T=p.t_events[0][1]; assert abs(p.sol(T)[0]-A)<1e-8
    def rhs(t,y):
        d,v=p.sol(t);k1=1+2*c1*d+3*d*d;k2=1-2*c2*d+3*d*d
        D=np.array([[k1+k2,-(k1+k2*z)/np.sqrt(r)],[-(k1+k2*z.conjugate())/np.sqrt(r),(k1+k2)/r]])
        F=y.reshape(4,4);return np.vstack((F[2:],-D@F[:2])).ravel()
    f=solve_ivp(rhs,[0,T],np.eye(4,dtype=complex).ravel(),rtol=tol,atol=tol/100,max_step=.04)
    assert f.success
    M=f.y[:,-1].reshape(4,4);rho=max(abs(eigvals(M)));rate=np.log(rho)/T
    J=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
    sym=np.linalg.norm(M.conj().T@J@M-J); assert sym<1e-7
    ts=np.linspace(0,T,501);d,v=p.sol(ts);E=v*v/(2*Om**2)+d*d/2+(c1-c2)*d**3/6+d**4/4; drift=max(abs(E/E[0]-1));assert drift<1e-7
    return rate,wa,T,sym,drift,M,U

spec=[('golden',phi,1,-1),('non-golden',2,1,-1),('power-root',np.sqrt(2),1,-1),('uniform-cubic',2,1,1),('quartic-only',2,0,0),('above-band',4,1,-1)]
for i in range(4):spec.append(('random-'+str(i),rng.uniform(1.1,2.8),*rng.uniform(-1,1,2)))
rows=[]; maxref=maxsym=maxdrift=0
for name,r,c1,c2 in spec:
    q=2*np.arcsin(min(1,np.sqrt(3*(r+1)**2/(16*r))))
    for A in [.02,.01,.005]:
        a=run(r,c1,c2,A,q,2e-9);b=run(r,c1,c2,A,q,2e-11)
        rate,wa,T,sym,drift,M,U=b
        pred=abs(c1-c2)*A*wa/4 if r<3 else 0
        ref=abs(a[0]-rate);maxref=max(maxref,ref);maxsym=max(maxsym,sym);maxdrift=max(maxdrift,drift)
        assert ref<1e-8
        if r<3 and abs(c1-c2)>.1:assert abs(rate/pred-1)<.08
        if name in ('uniform-cubic','quartic-only','above-band'):assert abs(rate)<1e-7
        # physical random acoustic initial phase control: displacement + momentum
        vals=[]
        for phase in np.linspace(0,2*np.pi,8,endpoint=False):
            x=np.r_[U[:,0]*np.cos(phase),U[:,0]*wa*np.sin(phase)]
            y=np.linalg.matrix_power(M,100)@x
            vals.append(float(np.linalg.norm(y)/np.linalg.norm(x)))
        row=[name,r,c1,c2,A,q,rate,pred,ref,min(vals),max(vals)]
        rows.append(row);print(' '.join(str(x) for x in row))
print('summary',len(rows),maxref,maxsym,maxdrift)
~~~
Comment in replay says random acoustic phase; actual phases are deterministic uniform grid, as specified above.

## Receipt (growth rates in increasing row order A=.02,.01,.005)
golden: .009049653757865901, .004511660907358417, .002252307649176908
non-golden: .008713322181808498, .004343984434398277, .0021686003381868823
power-root: .009295408643640764, .004634180811497835, .0023134719349952415
uniform-cubic: -1.2093810299307732e-13, -1.1682329037146615e-13, -1.168200049294538e-13
quartic-only: -1.1576509884075274e-13, -1.1593571494029684e-13, -1.1574882332805694e-13
above-band: -1.0686229802502512e-13, -1.0677983102529203e-13, -1.0672429016608615e-13
random-0: .001243893781723102, .0006241398075284217, .0003123033994901556
random-1: .0031024202333815804, .0015509684988552024, .0007752205157279387
random-2: .0025014294551016915, .0012503843288865532, .0006249948706301384
random-3: .000519049588187136, .00026278641548059805, .0001317905551055409
summary 30 2.3704760376830336e-11 7.67897515711658e-11 1.452298281634512e-10

RESUME HERE: manager audit the dispersion threshold, symmetry vertex, first-order Floquet splitting and finite-ring scope. Next distinct experiment: broadband phase-scrambled/power-law preparations on a finite ring, detuning-band scaling including near r=3 band edge, and full conservative nonlinear pump depletion versus linear tangent prediction. Do not promote a single 2:1 instability to logarithmic recurrence. No user notification; no fundamental arithmetic discovery, no protected edits or schedule changes.
