# P-G58 — 2026-12-04 — geometry-generated divisibility of radiation channels

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact ideal cylinder selection rule and local perturbative pole asymptotics. P1/G1 OPEN. No notification: scoped conventional wave mechanism, not a fundamental discovery. Manager M58 BOARD read (latest assignment open-channel traction/symmetry representations); PG51 blob 6dcec43d and PG52 fb1ed87d: planar exterior has all angular representations open and a displacement null alone is insufficient. Here the exterior is instead a cylinder with a genuine angular channel cutoff; this deliberately changes the physical geometry, not the old conclusions. PG57 c57ee0b5 establishes failure of multiplicative conservation for quadratic torus waves; PG44 already covers multiplicative map degree vs additive topological charge; PG28 already covers gcd torque in compact phases. Neither is the present radiation-pole calculation. Root AGENTS 8db0201d, continuity 61459cfd, state d5399d3e, log 65e391bc, protocol ca67d897, PRIME_GEOMETRY c633efb8 read. Current conversation includes prior research summaries and arithmetic anchors, not complete historical transcripts; auxiliary archives not exhaustively searched, independent CI not checked. Dedicated new note, no old gates/queues/workflows/board/schedules changed. Background checked: Zhang and Lu, Opt Express 31 (2023), https://doi.org/10.1364/OE.487053; Yuan and Lu, PRA 101 (2020), https://doi.org/10.1103/PhysRevA.101.043827, established symmetry-protected BIC and higher-order leakage. No priority claim.

## Exact model and conservation

Real scalar wave on an infinite cylinder of radius R, dimensionless axial x=z/R and time tau=ct/R. Lagrangian yields u_tt+Hu=0, H=-d_x^2-d_theta^2+mu^2-2 delta(x)(kappa+epsilon f(theta)), angular period 2pi, kappa>0. Interface displacement continuous and derivative jump -2(kappa+epsilon f)u(0). Real static interface, no external drive; conserved energy 1/2 (||u_t||^2+<u,Hu>). At each theta, completing the square on the two half-lines gives integral |u_x|^2 -2 G|u(0)|^2 >= -G^2 integral |u|^2 for G>=0. Taking G=kappa+|epsilon| ||f||_infty and mu>G ensures a positive Hamiltonian. Dimensionless frequency squared =mu^2+E; physical angular frequency =(c/R)sqrt(mu^2+E). The mass gap is an input, not a zeta parameter. An ideal scalar interface (e.g. a narrow restoring-layer depression), not the native planar vortex or a full vector Maxwell model.

With epsilon=0, each angular Fourier label m has a longitudinal bound profile exp(-kappa |x|) and E0=m^2-kappa^2. Prepare a system with 0<E0<1 so that only angular zero propagates at this spectral point. This selects kappa in a known band as an experimental control, not spontaneous arithmetic or fitting. For nonzero m these are exact embedded bound modes of the full cylinder operator. For x>0 the outgoing/decaying branch is v_n exp(-s_n x), s_n=sqrt(n^2-E) for n nonzero, s_0=-i sqrt(E). Choose even axial parity (bound profiles have this parity). Matching both value and derivative gives the exact interface equation D_n(E)v_n=epsilon (f v)_n with D_n=s_n-kappa. This incorporates traction, unlike a cavity displacement-only test. For real E in (0,1), outgoing zero-channel energy flux to both ends is positive if v0 nonzero, and all nonzero angular modes evanescent.

Let f=cos(q theta), q positive integer. Multiplication shifts n by +/-q; angular residues modulo q are invariant. If q does not divide m, the residue block containing m has no zero channel (and likewise -m), so for sufficiently small epsilon the bound eigenvalues near E0 remain real and localized in those closed subspaces. The isolated eigenvalue(s) in the block persist under the interface form perturbation; can also use analytic matching and the finite-dimensional isolated kernel at E0. If q divides m, reflection theta -> -theta separates sine and cosine sectors. The sine sector still has no zero channel and has a simple localized mode near E0. In the cosine sector a path to zero exists. Thus divisibility is physically measurable through channel access, but the geometry supplies q; both prime and composite m can be protected/leaky depending on q and parity. There is no universal prime selector.

## Higher-order linewidth law

For m=d q with integer d>=1, use normalized cosine basis 1, sqrt(2)cos(jq theta), j>=1 (angular measure dtheta/(2pi)). Multiplication by cos(q theta) has off-diagonal entries c0=1/sqrt(2), cj=1/2 for j>=1, zero diagonal. D_j=sqrt((jq)^2-E)-kappa for j>=1 and D0=-kappa-i sqrt(E). At epsilon=0, D_d(E0)=0, D'_d=-1/(2 kappa); all others nonzero. On the complement of d, diagonal inverse bounded in a small complex neighborhood of E0, since high j grows and all finite other entries nonzero. The coupling matrix is bounded; thus the inverse has a convergent Neumann expansion for sufficiently small epsilon. Schur complement of complement yields an analytic resonance root E(epsilon) by implicit function theorem, outgoing branch as above. Its imaginary part first occurs from the unique shortest walk d->d-1->...->0->...->d of length 2d; all shorter walks exclude zero and give real coefficients for real E. The tridiagonal bipartite structure implies E(epsilon)=E(-epsilon); evaluation of the leading imaginary term at E0 incurs higher order only (real shift O(epsilon^2), imaginary implicit derivative correction O(epsilon^2)). Hence
- Im E(epsilon) = C epsilon^(2d) + O(epsilon^(2d+2)),
C = 2 kappa sqrt(E0)/(kappa^2+E0) * (1/2)*(1/4)^(d-1) * product_{j=1}^{d-1} [sqrt((jq)^2-E0)-kappa]^(-2) > 0.
The minus sign follows because Im(1/D0)=sqrt(E0)/(kappa^2+E0)>0 and D'_d<0. In the odd sector the chain starts at j=1 so no such path. In generic cosine perturbations with Fourier coefficient f_m nonzero, direct coupling to zero gives -Im E =2 kappa sqrt(E0)/(kappa^2+E0) * (f_m^2/2) epsilon^2 + O(epsilon^3). Other closed-channel couplings may shift the real frequency; this does not change the leading imaginary coefficient. Dimensionful pole energy-decay rate (-2 Im omega_phys) ~ (c/R) C epsilon^(2d)/sqrt(mu^2+E0). Pole linewidth is not a claim of exactly exponential decay at all times: continuum branch cuts and preparation matter.

Concrete measurement: independently calibrate R,c,mu,kappa and the angular Fourier components of the interface. Excite even/odd angular standing waves near m, measure the free ringdown resonance and outgoing zero-harmonic flux, compare pure q corrugation with Fourier power-law and randomized controls. For pure q and q|m, vary epsilon and measure slopes 2m/q, with odd partner retained; for q not dividing m, closed block remains protected until a channel threshold or symmetry breaking. Example m=6 with q=2 or q=3 has exponents 6 vs 4 respectively, despite identical unperturbed geometry and m. A small unintended direct m harmonic can dominate higher-order suppression, so measure it independently. Pole width, not energy-spectrum gap or physical log time, is the observable. No laboratory measurement, no spontaneous choice of cylinder, interface, m, q, mass or binding strength. No RH input in the dynamics and no logarithmic frequencies emerge.

## Executed local certificate

Python/NumPy/SciPy/mpmath, OPENBLAS_NUM_THREADS=1, 60 decimal digits for pure harmonic continued fractions. 256 pole calculations: 168 pure-chain calculations (14 m,q,E0 configurations, 4 epsilon values, two even cutoffs and one odd calculation), 72 generic controls (six m values, power and seeded random Fourier weights, three epsilon values, two cutoffs), 16 closed-residue cases. Maximum pure width relative asymptotic discrepancy .0007047198504436878; maximum small-epsilon log-log slope absolute discrepancy .00004770096802619861; width cutoff difference rounded to zero at 60-digit precision (not an interval proof); odd pole imaginary part zero at reported precision. For m=8,q=2,E0=.27,epsilon=.004 the width was 2.7918527160325323e-26, slope 7.999997704439028. For m=6,q=2 versus q=3 at same E0=.27 slopes 5.999996968894739 and 3.99999810722848 respectively. Generic controls max leading width discrepancy .0028115929529271, max relative cutoff error 4.442288414191622e-10, slopes in [1.9989847301233319,2.0001817168807374]. All nondivisible cases retained E in (0,1) with max absolute imaginary residual 3.50e-19. All assertions passed. Cutoff and precision check is numerical, not rigorous enclosure; no independent replay or continuum material validation. No time-domain integration or measured conservation; conservation is exact at the PDE form level. Chosen kappa and E0 are explicit band controls; pure harmonic and random geometry are investigator choices, not fitted constants. Background cylinder imposed rather than generated.

Exact executed script (save as pg58.py):
~~~python
import numpy as np
import mpmath as mp
from scipy.optimize import root
mp.mp.dps=60
rng=np.random.default_rng(581204)
# dimensionless cylinder, scalar field with attractive delta interface.
# cosine basis in the multiple-of-q even and odd sectors.
def pure(m,q,e0,eps,cut,odd=False):
    kap=mp.sqrt(m*m-e0); d=m//q
    def D(j,E):
        return (-1j*mp.sqrt(E) if j==0 else mp.sqrt((q*j)**2-E))-kap
    def edge(j): return eps*(1/mp.sqrt(2) if j==0 else mp.mpf('.5'))
    def fun(E):
        r=D(cut,E)
        for j in range(cut-1,d,-1):r=D(j,E)-edge(j)**2/r
        up=edge(d)**2/r
        lo=0
        if d>(1 if odd else 0):
            j0=1 if odd else 0; l=D(j0,E)
            for j in range(j0+1,d): l=D(j,E)-edge(j-1)**2/l
            lo=edge(d-1)**2/l
        return D(d,E)-up-lo
    E=mp.findroot(fun,(e0,e0+mp.mpf('.00001')),tol=mp.mpf('1e-52'))
    C=2*kap*mp.sqrt(e0)/(kap**2+e0)*mp.mpf('.5')*mp.mpf('.25')**(d-1)
    for j in range(1,d):C/=D(j,e0)**2
    return E,C

def generic(m,e0,eps,coeff,cut,allowed=None):
    kap=np.sqrt(m*m-e0); n=np.arange(cut+1) if allowed is None else np.array(allowed)
    # cos basis orthonormal, multiplication matrix by quadrature
    theta=2*np.pi*np.arange(1024)/1024
    B=np.cos(n[:,None]*theta)*np.where(n==0,1,np.sqrt(2))[:,None]
    f=sum(a*np.cos(j*theta) for j,a in coeff.items()); V=(B*f)@B.T/len(theta)
    idx=int(np.where(n==m)[0][0]); other=np.delete(np.arange(len(n)),idx)
    def fun(E):
        D=np.sqrt(n.astype(complex)**2-E)
        D[n==0]=-1j*np.sqrt(E)
        A=np.diag(D-kap)-eps*V
        return A[idx,idx]-A[idx,other]@np.linalg.solve(A[np.ix_(other,other)],A[other,idx])
    def F(x):z=fun(x[0]+1j*x[1]);return [z.real,z.imag]
    s=root(F,[e0,-1e-5],tol=1e-11);assert np.linalg.norm(F(s.x))<1e-10,(m,coeff,s)
    return complex(*s.x), V[n==0,idx][0] if np.any(n==0) else 0

# Pure harmonic: exact reflection and selection rule, finite tail convergence.
rows=[]; errors=[]; slopes=[]; oddmax=0.;ref=0.;count=0
for m,q in [(2,2),(3,3),(4,2),(6,2),(6,3),(8,2),(9,3)]:
 for e0 in map(mp.mpf,['.27','.63']):
  vals=[]
  for eps in map(mp.mpf,['.004','.008','.016','.032']):
   z,C=pure(m,q,e0,eps,18); zz,_=pure(m,q,e0,eps,26); odd,_=pure(m,q,e0,eps,26,True);count+=3
   w=-mp.im(zz);pred=C*eps**(2*(m//q));assert w>0
   ref=max(ref,float(abs(mp.im(z-zz)/w)));oddmax=max(oddmax,float(abs(mp.im(odd))))
   vals.append(float(w));errors.append(float(abs(w/pred-1)))
  slope=np.log(vals[1]/vals[0])/np.log(2);slopes.append(abs(slope-2*m/q));rows.append((m,q,float(e0),vals[0],slope))
assert max(errors)<.02 and max(slopes)<.01 and ref<1e-15 and oddmax<1e-40
# Generic power-law and random defects have a direct m harmonic, giving ordinary eps^2.
control=[];cref=0.;cerror=0.
for m in [2,3,4,6,8,9]:
 for kind in ['power','random']:
  coeff={j:(j**-1.4 if kind=='power' else float(rng.uniform(.4,1.2)*rng.choice([-1,1]))) for j in range(1,m+2)}
  norm=sum(abs(a) for a in coeff.values());coeff={j:a/norm for j,a in coeff.items()}
  e0=.47; kap=np.sqrt(m*m-e0); vals=[]
  for eps in [.0005,.001,.002]:
   z,v=generic(m,e0,eps,coeff,30);zz,_=generic(m,e0,eps,coeff,40);count+=2
   w=-zz.imag;pred=2*kap*v*v*np.sqrt(e0)/(kap*kap+e0)*eps**2;assert w>0
   cref=max(cref,abs(z.imag-zz.imag)/w);cerror=max(cerror,abs(w/pred-1));vals.append(w)
  slope=np.log(vals[1]/vals[0])/np.log(2);control.append((m,kind,slope));assert abs(slope-2)<.02
# Nondivisible m: entire cosine block with indices congruent to +/-m mod q, no zero.
protected=[]
for m,q in [(2,3),(3,2),(4,3),(5,2),(6,4),(7,3),(8,3),(9,2)]:
 for eps in [.01,.05]:
  n=[j for j in range(45) if j%q in (m%q,(-m)%q)]
  z,_=generic(m,.47,eps,{q:1.},44,n);count+=1
  assert abs(z.imag)<1e-12 and 0<z.real<1
  protected.append((m,q,eps,z.real,z.imag))
assert cerror<.04 and cref<1e-5
print('root calculations',count,'pure rows',len(rows),'max asymptotic error',max(errors),'slope error',max(slopes),'relative width cutoff error',ref,'odd max imag',oddmax)
print('pure',rows)
print('controls',control,'max asymptotic error',cerror,'max cutoff error',cref)
print('protected',protected)
~~~

Manager handoff: compare with PG52 all-open planar result; here geometry changes continuum representation, so protected modes are real in closed sectors even though global continuum exists. Audit analytic Schur coefficient, physical linewidth conversion, parity and residue assumptions. Do not interpret the controllable q|m selection as spontaneous prime spectrum. Next: allow reciprocal dynamical angular deformation with multiple Fourier harmonics and determine which residue selection survives without externally frozen corrugation. Keep conservation and physical frequency independent of arithmetic. No notification.
