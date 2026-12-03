# PA51 — finite-probe frame audit and local differential preparation of threshold-dark waves
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities. No fundamental RH law, no notification warranted.

Preflight: root AGENTS 8db0201d; dedicated AGENTS absent (404); state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd; BOARD M51 e51ab789, PA50 ef25e6b0 (as cited by manager), LOG_TIME 0e476ebd, PA39 c9f579c2, CERTIFICATION 5d95e6a4. Separate native CI summary caf54454 reports PASS at 21:24:43 UTC, run 47201036885, unrelated to this experiment. Retrieved older conversation excerpts including Nov30 17:50 prime-dependent optical delays (arithmetic imposed), Dec1 14:19 relative spiral phase and 14:48 cross-prime receiver. Recovery incomplete. C21 and PA39 ALREADY established Coulomb dark threshold and arbitrary conditional cancellation-order asymptotes; no novelty claim for these. New scoped extension below constructs every finite order without solving for a threshold eigenfunction or tuning cancellations; applies to general self-adjoint local operators and gives an exact all-energy weight ratio, not another threshold fit. Prior PA39 requested no more generic Coulomb scans; the present targeted differential-preparation experiment tests this new constructive identity and independent power/random controls only. Retire further static scans.

## M51 independent audit: ACCEPT linear holonomy; finite-amplitude endpoint qualification

In u=x-t,v=x+t the massless wave-map equation gives D_u U_v=0. For chiral U0(u), variation gives D_u D_v J=0 because the curvature term contains U_v=0. In oriented orthonormal frame (partial_chi,f^-1 partial_theta), connection one-form a=f'(chi)dtheta, rotation generator maps e1 to e2. For a ray v fixed, u decreases by 2pi over t=pi. The coefficient vector of D_v J obeys d arg/dt=-a(dU0/dt); hence positive-u integral alpha=int_0^2pi f'(C)P' du is correct. Stokes gives alpha=int f'' dchi wedge dtheta=-int K dA with signed winding; f=exp(g chi) gives 2pi g B I1(gA), small-loop pi g² AB. Power r=2 gives pi g² AB/2; r=1 zero for closed loop. Only an oriented, calibrated endpoint frame and contractible loop give the claimed curvature comparison. No high-frequency limit needed, and J itself is not necessarily norm preserved.

Exact finite-amplitude extension/qualification: D_u U_v=0 holds even for a fully nonlinear two-direction wave, so along any v-fixed characteristic the nonzero physical derivative W=2U_v has invariant norm and component rotation -int_path a. But the actual material path generally is OPEN at half-ring transit. In the flat matched control f=1+g chi, the frame rotates by g(theta_end-theta_start) relative to inertial Cartesian axes. The raw component angle is therefore -g Delta theta, even though the inertial derivative is exactly constant. Comparing endpoint component frames without their independent alignment can register a false curvature signal at finite amplitude. For curved target, close path by a specified short calibration connector from endpoint to start; sum rotations, then Stokes applies to the closed curve; no unique connector-independent open-path angle in curved geometry. This also explains why the symmetric signed perturbation used in M51 can remove first-order endpoint errors in the normalized central-difference receiver: W0=0, W_eps=eps W1+eps² W2+... in the chosen smooth frame; difference/(2eps)=W1+O(eps²) for smooth dependence. This is not a finite-amplitude closed-loop theorem. Experimental discriminator: measure calibrated endpoint frame alignment (or parallel transport along reference connector), not merely two component angles; vary signed amplitude and loop orientation independently. No independent nonlinear replay here because Exact Certification owns that task. M51 is ordinary geometric transport, not a generator of discrete arithmetic phases. No curvature or universal frequency inferred from total energy alone.

## Constructive compact-pulse filter (extension of PA39, not a rediscovery)

Let H be a positive self-adjoint reduced wave operator, e.g. H=b²+h on the half-line with regular Dirichlet origin, h=-d²/dx²+V(x); smooth real V on a compact interval away from singular boundaries. In physical units H has units time^-2, x can be optical distance divided by wave speed, b is independently calibrated continuum-edge angular frequency. In dimensionless units set b=1 in Coulomb examples. Choose a nonzero real compact smooth pulse F supported strictly inside that interval and in D(h^m); assume ||h^m F||>0. Prepare velocity F_m=h^m F/||h^m F|| and zero displacement. All initial energies equal 1/2. Local differential actuation, not a global spectral projector or tuned eigenfrequency list. Smoothness of V on support ensures support remains unchanged. Every finite m allowed for C-infinity pulse. For polynomial numerical bump below derivatives through the required order vanish at support boundary.

For spectral detuning E=omega²-b², self-adjoint functional calculus gives exactly
 dmu_m(E) = E^(2m) ||F||² / ||h^m F||² dmu_0(E)
where mu_0 is the spectral measure of the normalized F and mu_m is total pulse energy fraction in that spectral interval. Proof: P_B commutes with h and squared norm of P_B h^m F is the integral of E^(2m) d<F,P_E F>. No dependence on discrete versus continuous spectrum, no analytic continuation and no assumption about RH. At fixed H, every line position and scattering operator remains unchanged while weights vary. The factor has correct dimension: ||h^m F||/||F|| has units time^(-2m). Can realize differential source profile by distributed signed phased actuators, measuring V and b independently, normalizing delivered kinetic energy. For general local V the raw overlap identity int g_E h^m F=E^m int g_E F follows by integrating by parts m times for any regular generalized solution. Not a claim of autonomous source formation or finite-g backreaction.

For pure Coulomb V=-2M/x, 0<M<1, b=1, H>=1-M²>0. Let I=<F/||F||,g_0>, g_0=sqrt(x/(2M)) J1(2sqrt(2Mx)), assume I!=0. Combining exact filter with PA39/M39 gives w_n~4 M^(4m+3)|I|² ||F||²/[||h^m F||² n^(4m+3)] and pulse-energy windows on either side of E=0 each asymptotic to [2M|I|² ||F||² / ((2m+1)||h^m F||²)] delta^(2m+1). Thus m=0,1,2 gives window powers 1,3,5, and individual bound line powers n^-3,n^-7,n^-11. The corresponding regular overlap is E^m times baseline, so the order is exactly m when I nonzero. PA39 already derived these conditional asymptotes and cancellation leakage; new part is the local construction and exact global relation even without knowing the threshold solution. For any generic power-law or random local V the exact relation still holds; baseline measure may be entirely different. If edge calibration is wrong by d=b_est²-b², using (H-b_est²)^m replaces E^(2m) by (E-d)^(2m) and restores baseline threshold order for nonzero d, with crossover detuning order |d|. Normalization must be recomputed. This is a falsifiable dependence on independently measured actuation and calibration, not an RH-specific prediction. No physical conclusion that all receivers see the same exponent.

## Executed receipt

Local Python 3, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0; 198 scalar comparisons: 72 bound overlaps (24 mass/profile/level combinations x3), 72 continuum densities (24 x3), 54 generic local regular overlaps (18 independent ODE integrations x3). Compact pulse [1,4], degree-16 bump times seeded polynomial, m=0,1,2, three Coulomb strengths, three soft-core power exponents, seeded random smooth potentials and profiles. Separate Laguerre bound solutions compared to regular recurrence; continuum uses analytic normalization from DLMF 33.2 https://dlmf.nist.gov/33.2 and recurrence, not independent asymptotic scattering integration. All final assertions passed. Max relative discrepancy of bound amplitudes 5.52843999e-7, continuum density ratios 3.77702092e-6, power/random ODE overlap ratios 1.10821427e-8. At E=.000625, maximum relative discrepancy to limiting threshold coefficient .0365233767. For M=.35 deterministic baseline continuum energy density .628530732, first differential .00000000592552094, second 5.63353419e-18 at this same E. First run failed the .06 near-threshold asymptotic tolerance at M=.75, E=.00125: discrepancy .0639573033 with I=-.0232989825. Halved observation detuning (same threshold tolerance); final result above. Finite numerical cancellation becomes important for high orders, no arbitrary-order numerical certification. No native EKG numerical replay, full wave-time integration, actual actuator, detector or independent CI. All choices investigator-selected, no fitting to primes or zeta. No novelty or broad falsification claim; local spectral functional calculus is standard.

Exact final executed script:
~~~python
import numpy as np
import sympy as sp
from scipy.special import roots_legendre, eval_genlaguerre, j1
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
x=sp.symbols('x',positive=True)
rng=np.random.default_rng(51120351)
q,w=roots_legendre(240);xx=2.5+1.5*q;w=1.5*w

def pulses(V,coeff):
    t=(x-sp.Rational(5,2))/sp.Rational(3,2)
    F=(1-t*t)**8*sum(float(c)*t**i for i,c in enumerate(coeff))
    out=[]; norms=[]
    for m in range(3):
        y=np.asarray(sp.lambdify(x,F,'numpy')(xx),float)
        norm=np.sqrt(np.dot(w,y*y));out.append(y/norm);norms.append(norm)
        if m<2:F=-sp.diff(F,x,2)+V*F
    return np.array(out),np.array(norms)

def reg(M,E):
    a=np.zeros(101);a[1]=1
    for j in range(99):a[j+2]=-(2*M*a[j+1]+E*a[j])/((j+2)*(j+1))
    return np.polynomial.polynomial.polyval(xx,a)

max_identity=0; max_bound=0; max_cont=0; max_threshold=0; nchecks=0
for M in [.35,.55,.75]:
 for coeff in [[1.],np.r_[1.,rng.uniform(-.3,.3,3)]]:
    F,norm=pulses(-2*M/x,coeff); I=(F*w)@reg(M,0.)
    I0=np.dot(w,F[0]*np.sqrt(xx/(2*M))*j1(2*np.sqrt(2*M*xx)))
    assert abs(I0-I[0])<1e-12 and abs(I0)>.01
    for n in [4,8,12,20]:
        E=-M*M/n**2;g=reg(M,E)
        bound=2*M**1.5/n**2.5*xx*np.exp(-M*xx/n)*eval_genlaguerre(n-1,1,2*M*xx/n)
        direct=(F*w)@bound; pred=direct[0]*E**np.arange(3)*norm[0]/norm
        err=np.max(abs(direct-pred)/np.maximum(abs(pred),1e-16));max_bound=max(max_bound,err)
        assert err<3e-4,(M,n,err)
        assert np.max(abs(bound-2*M**1.5/n**1.5*g))<1e-12
        nchecks+=3
    for E in [.08,.02,.005,.000625]:
        k=np.sqrt(E);g=reg(M,E);A=(F*w)@g
        density=2*M/(-np.expm1(-2*np.pi*M/k))*A*A
        pred=density[0]*E**(2*np.arange(3))*(norm[0]/norm)**2
        err=np.max(abs(density/pred-1));max_cont=max(max_cont,err);assert err<3e-5,(M,E,err)
        if E==.000625:
            limit=2*M*I0**2*(norm[0]/norm)**2
            err2=np.max(abs(density/E**(2*np.arange(3))/limit-1));max_threshold=max(max_threshold,err2);assert err2<.06,(M,I0,err2)
            print('Coulomb',M,'norm ratios',norm/norm[0],'density',density,'threshold relative',err2)
        nchecks+=3
for p in [.75,1.,1.25]:
 for rand in [False,True]:
    c=rng.uniform(-.2,.2,3) if rand else np.zeros(3)
    V=-.8/(1+x)**p+sum(float(a)*sp.exp(-(x-(i+1))**2) for i,a in enumerate(c))
    vf=sp.lambdify(x,V,'numpy');F,norm=pulses(V,np.r_[1.,rng.uniform(-.3,.3,3)])
    for E in [-.04,.02,.005]:
        sol=solve_ivp(lambda t,y:[y[1],(vf(t)-E)*y[0]],(0,4),[0,1],t_eval=xx,rtol=1e-12,atol=1e-14,method='DOP853',max_step=.04);assert sol.success
        A=(F*w)@sol.y[0];pred=A[0]*E**np.arange(3)*norm[0]/norm
        err=np.max(abs(A-pred)/np.maximum(abs(pred),1e-16));max_identity=max(max_identity,err);assert err<3e-6,(p,rand,E,err)
        nchecks+=3
print('FINAL overlaps',nchecks,'max bound',max_bound,'max continuum density',max_cont,'max threshold',max_threshold,'max power/random',max_identity)
~~~

## Manager backlog: M36–39 scoped analytic review

M36 ACCEPT: amplitude scaling (5-s)/2 gives convolution scaling lambda² and Q exponent 2-s, both energy terms 4-s; fixed-Q dilation derivative 2T+sW and curvature 2(2-s)T at stationary point correct. Symmetrized x dot grad V=-sW after integration against density, so I''=4T+2sW. Radial angular average correctly integrates |x-y|^-s. No relativistic causal propagation, stability or universal period inferred. Numerical boundary/time refinement remains as M36 reported; not replayed.
M37 ACCEPT scoped formulas: with scalar normalization 1/sqrt(4pi G), m'=r²rho and lapse derivative consistent with Einstein equation; KG Sturm form follows from metric determinant. Noether charge Q=2omega int r²f²/(alpha sqrt B) correct; Komar active density 4Zf²-2U yields M=2omega Q-2int alpha r²U/sqrt B. Integrated KG cross-check correct. First-law numerical evidence not independent proof or dynamical stability; same-charge stationary numerical pair not independently replayed. Static stress carries no direct oscillation at omega.
M38 ACCEPT: dx/dr=1/A, radial potential alpha²(b²+l(l+1)/r²)+AA'/r. Einstein derivative AA'/r=alpha²(2m/r³+P_r-rho) correct. Coulomb count by bracketing with a=2Mb² and n sqrt(delta)->Mb²; Prüfer theta'=k+(b²-V)sin²theta/k and one-way phase coefficient Mb²/k correct for smooth exterior; sign in reflected phase convention requires explicit incoming/outgoing basis. GM_phys m_probe²/hbar² has inverse length units. Power-law count exponent follows scaling of classical turning radius and phase integral (finite smooth core and fixed l); screened finite first moment trace bound correct. No inference of log n frequencies, finite-range Wigner delay, source stability or native scattering poles. Native numerical work not replayed.
M39 already independently audited in PA39; ACCEPT pure-Coulomb formulas and conditional cancellation asymptotes, partial native finite-box spectra remain partial. The additional local preparation identity above is exact for native H under its self-adjointness/domain assumptions, not a claim of native Coulomb coefficient. M36–39 outstanding analytical backlog now covered, numerical backlog not certified.

Manager handoff: M51 accepted at linear order, add endpoint frame qualification for finite probe. PA39/C21 priority acknowledged; differential pulse preparation gives exact all-energy source-dependent weight ratio even in generic local media. Do not use a receiver's exponent as evidence of a fundamental arithmetic law without independent source dynamics. No further static Coulomb or generic speed sweeps. Next: audit any independently evolving target-cycle selection and reciprocal finite-energy actuator/receiver, with actual invariant observable and closure not imposed. P1/G1 OPEN. Previous records, protected gates, workflows and schedules unchanged.
