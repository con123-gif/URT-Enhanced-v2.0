# AS82 — local nonlinear wave mixing leaks prime-indexed excitations into composite modes (2026-12-04)

Manager handoff. Read AS81 commit 8e2ef28647c112b6f60581a1f67283c283a0f9ee, root AGENTS a45bff80, state/log/protocol/continuity excerpts, BOARD through M77 (latest arithmetic assignment: transition selection from independent microscopic coupling beyond integer counts), AS61/63 and log-time plaquette clock excerpts; orchestrator summary PASS 47441837110 for 0b3f950, not AS82. Prior AS80 product spectrum and AS81 symmetry obstruction retained. Auxiliary archive and external literature coverage incomplete. No Cathedral gate, workflow, existing evidence or schedule changes.

Hypothesis: the multiplicative spectrum of a mixed-gradient elastic field might distinguish prime modes dynamically by protecting them from local resonant conversion. Test microscopic local stiffness, not a prescribed transition matrix. On a periodic square of physical side L take real displacement u, areal mass density rho, mixed stiffness beta with units length²/time, and positive quartic strain energy. Normalize x,y by L/(2pi), time by 1/[beta(2pi/L)^2], and u by an arbitrary calibrated displacement scale. Dimensionless area-averaged Hamiltonian H=<u_t²+(u_xy)²>/2+g<(u_xy)^4>/4, g>=0. Physical quartic coefficient in energy per area is rho beta² (L/(2pi))^4 times g divided by displacement scale². It is a selected constitutive law, no primes or zeta in the differential operator. Symmetry-preserving higher-gradient control adds eps <|grad u_xy|²>/2; power controls replace linear frequency |mn| by |mn|^p (diagnostic spectral controls, generally nonlocal), not the quartic term. No relativistic cone claimed.

Exact selection rule: positive-frequency travelling modes labelled by signed (m,n) have omega=|mn| in the baseline, excluding axes (mixed strain zero). Translation invariance imposes wavevector conservation. For a parent (1,P) with P>0, any two nonzero-strain daughters (a,b),(1-a,P-b) have |a|,|1-a|>=1 and at least one >=2. Since b and P-b are nonzero, the sum of daughter frequencies is strictly greater than |b|+|P-b|>=P. Thus no exact decay of that parent into two active modes, regardless of P primality. Same for sign changes or interchange of axes. But quartic strain permits exact four-wave resonances: (1,3)+(1,3)=(1,2)+(1,4), 3+3=2+4; also (1,2)+(1,5)=(1,3)+(1,4). Both have nonzero coupling because all mixed-strain factors are nonzero. Three prepared prime-indexed carrier pairs (1,2),(1,3),(1,5) can excite the composite pair (1,4). This is an exact model-specific obstruction to a prime-only invariant subspace, not a universal no-go.

Explicit coherent source: Fourier u_{1,j}=A exp(i phi_j)/(2j) with A=.12, phi_2=phi_3=0, phi_5=phi, plus real conjugates, initial velocities -i omega u for positive indices. Mixed strain coefficients at positive indices are -A exp(i phi_j)/2. For target (1,4), the cube coefficient initially is -(A/2)^3(3+6 exp(i phi)), from the two distinct triples above. Equation acceleration at that initially empty mode = -4 g (A/2)^3(3+6 exp(i phi)). At leading perturbative order for the product spectrum both terms rotate at exactly target omega=4. Thus a composite mode emerges immediately from a native nonlinearity even though no composite carrier was seeded. Source magnitude squared has ratio 9 between phi=0 and pi, not a universal arithmetic rate. This early-time coefficient is exact; a secular first-order resonance calculation is not asserted uniformly at long times. Two-phase initial carriers alone are translation-equivalent; with three carriers the combination phi_5-3phi_3+2phi_2 is translation invariant. Prepared phases/energies are diagnostic rather than emergent or thermal.

Executed in local container Python NumPy: 40 final Galerkin trajectories, four phase preparations (one aligned plus 3 seeded random), five controls, two resolutions. Fourier mask |m|,|n|<N/4 removes aliasing in projected cubic force; linear split is exact, nonlinear kicks symplectic. Independent energy and translation momentum ledger. All final assertions passed. Two earlier 40-trajectory batches at T=30 and 12 failed the preselected .005 absolute refinement bound on peak transfer, notably power08; first also had two-carrier phases removable by translations. Final changed to three carriers, then T=6 and N=48/64 (combined spatial and time refinement). Long-time convergence is not established. Initial amplitudes match strain, not total energy across dispersions. Random phase controls not a random geometry ensemble. Finite periodic field and chosen positive nonlinearity; no independent CI, lab or direct zeta/critical-line test. No substantial fundamental discovery or decisive broad falsification. Scoped obstruction CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

Final peak composite linear energy fraction at phases [0,1.2969,1.1229,4.0219] (rounded phase):
- product: [.037928,.022931,.025840,.012528]
- linear: [0,0,0,0]
- power .8: [.047567,.021317,.025281,.025110]
- power 1.2: [.019502,.020488,.021282,.002337]
- gradient .02: [.013178,.021593,.021218,.003377].
All fine maxima equal final sampled fraction at T=6. Max fine relative energy discrepancy 6.157828234406695e-6; relative translation momentum discrepancy 1.9089263830865184e-14; max coarse/fine peak fraction difference .001007505898644949. Power .8 can exceed product transfer; no privileged arithmetic enhancement. Positive quartic interaction keeps H bounded below; linear mode energy fraction is a diagnostic not a separately conserved quantity.

Reproduce: save code below as as82.py; OPENBLAS_NUM_THREADS=1 python as82.py > as82_results.json. Full rows emitted, final assertions fail on excessive drift/refinement.

~~~python
import numpy as np, json
from math import pi
# Fourier coefficients normalized by grid area. H=.5<ut^2+u K u>+g/4< (u_xy)^4 >
def run(N,h,p=1,eps=0,g=1,phase=0,T=6):
    k=np.fft.fftfreq(N)*N;m,n=np.meshgrid(k,k,indexing='ij');B=-m*n;mask=(abs(m)<N/4)&(abs(n)<N/4)&(B!=0)
    w=np.where(mask, np.maximum(abs(B),1)**p*np.sqrt(1+eps*(m*m+n*n)),1.)
    u=np.zeros((N,N),complex);v=u.copy()
    for j,ph in [(2,0),(3,0),(5,phase)]:
        u[1,j]=.12*np.exp(1j*ph)/(2*j);u[-1,-j]=u[1,j].conjugate();v[1,j]=-1j*w[1,j]*u[1,j];v[-1,-j]=v[1,j].conjugate()
    def strain(u):return np.fft.ifft2(B*u).real*N*N
    def force(u):return -g*mask*B*np.fft.fft2(strain(u)**3)/(N*N)
    def energy(u,v):return .5*np.sum(abs(v)**2+(w*abs(u))**2)+g/4*np.mean(strain(u)**4)
    def momentum(u,v):return [float(np.sum(np.real(v.conj()*1j*d*u))) for d in [m,n]]
    E=energy(u,v);P=np.array(momentum(u,v)); C=np.cos(w*h);S=np.sin(w*h);maxE=maxP=peak=0.; vals=[]
    for i in range(round(T/h)):
        v+=h/2*force(u);u,v=C*u+S/w*v,C*v-w*S*u;v+=h/2*force(u)
        if (i+1)%round(.1/h)==0:
            maxE=max(maxE,abs(energy(u,v)-E)/E);maxP=max(maxP,np.max(abs(np.array(momentum(u,v))-P))/max(abs(P)))
            f=(abs(v[1,4])**2+w[1,4]**2*abs(u[1,4])**2)/E;peak=max(peak,f)
            vals.append(float(f))
    return dict(peak=float(peak),end=vals[-1],energy=float(maxE),momentum=float(maxP))
if __name__=='__main__':
    rng=np.random.default_rng(821204); phases=[0,*rng.uniform(0,2*pi,3)]; rows=[]
    for name,p,e,g in [('product',1,0,1),('linear',1,0,0),('power08',.8,0,1),('power12',1.2,0,1),('gradient',1,.02,1)]:
      for phase in phases:
        a=run(48,.02,p,e,g,phase);b=run(64,.01,p,e,g,phase); rows.append(dict(name=name,phase=phase,coarse=a,fine=b))
    print(json.dumps(rows,indent=2));assert max(r['fine']['energy'] for r in rows)<.001;assert max(r['fine']['momentum'] for r in rows)<1e-10;assert max(abs(r['coarse']['peak']-r['fine']['peak']) for r in rows)<.005
~~~

Physical discriminator: independently calibrate mixed stiffness and quartic coefficient, prepare three travelling waves, measure complex target amplitude vs invariant phase and compare detuned material with linear control. Early-time target acceleration is a direct prediction; far-future confinement or statistical spectral selection is unestablished. No novelty priority claim for familiar four-wave mixing.

RESUME HERE: do not repeat prime leakage phase sweeps. Investigate whether the independently evolving strain field can dynamically generate a logarithmic scale through local wave-action transport across multiplicative resonant channels, or whether the native resonance network enforces ordinary additive cascades instead. Use conserved fluxes and a generic dispersion control; do not insert a log frequency map. Manager may audit exact selection/source coefficient before promotion.
