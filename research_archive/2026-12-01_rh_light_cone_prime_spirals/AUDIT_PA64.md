# PA64 — Sharp soft-pressure recurrence criterion and finite-calibration nonidentifiability
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (restricted affine fluid theorem). P1/G1 OPEN. No claim of new fundamental law, arithmetic generation, or literature priority.

Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf; BOARD M64 808150cf, OBLIGATIONS I61/I63 9343a754, CERTIFICATION C69/C70 e99f3c1e, LOG_TIME 0e476ebd, AUDIT_PA62 and existing AUDIT_PA63 6d346311, auxiliary X66 75c03fa4. The latter PA63 was already present at preflight and concerns finite-polytrope modal freezing, not this result; preserve it. Directory listing 491 entries, not all read. Personal context recovered M63/M64, C70, X66 and PA63-adjacent records; no exact dyadic or moment-matching result recovered. Historical transcripts, other auxiliary records and current CI replay not exhaustive. Root queue, native gates, workflows, prior reports and schedules untouched. Gaussian quadrature and moment theory are standard mathematics; the restricted physical discriminator below is an application, not a priority claim.

## Independent audit of M64 and physical feasibility

Accept M64 in the stated affine common-velocity frozen-composition ideal continuum. Use its calibrated dimensionless units, R0=1, U=log R, d>=1, m>=1 in physical example, v0>0, B a finite positive measure on (0,1], gamma_alpha=1+alpha/d. Density rho=rho0 R^-d f^m, f=1-|y|², u=v y; pressure measure dp_alpha=rho0 alpha R^(-d-alpha) f^(m+1)dB/[4(m+1)]. D_t(dp_alpha)=-gamma_alpha dp_alpha div u, so each internal-energy density dp_alpha/(gamma_alpha-1) obeys its local work equation, with no external heat. Sum/integral legitimate on the interior since alpha/(gamma_alpha-1)=d, bounded alpha, finite B. Momentum yields Rddot=integral alpha exp(-alpha U)dB/(2R). The reduced energy v²+L(U)=V², L=integral exp(-alpha U)dB, V²=v0²+B_total, follows directly. Energy conversion not external heating. This is not a microscopic construction of the pressure reservoirs.

For a frozen-composition perturbation on an interior smooth background, the principal longitudinal equations in a local rest frame are rho_t'=-rho div u', rho u_t'=-grad integral dp_alpha', and (dp_alpha')_t=-gamma_alpha dp_alpha div u'. The nonzero acoustic characteristic speeds are ±sqrt(integral gamma_alpha dp_alpha/rho); entropy/composition contact modes have zero comoving speed. Transverse velocity modes likewise do not alter the acoustic speed at principal order. This derives C²(U)=integral alpha(1+alpha/d) exp(-alpha U)dB/[4(m+1)] and c_s²=f C². In an infinite-component idealization this is an explicit longitudinal rank-one acoustic block on integrable pressure perturbations; no global well-posedness or microscopic kinetic proof. M64's ray budget Theta=integral C/v dU, exact L² sum rule, o(sqrt U) upper rate, continuum s=1 logarithmic U threshold all correct. No replay of manager quadrature.

Physical caveat: the common-velocity assumption does not follow from collisionless independent gases. A finite number of calorically perfect ideal-gas species with finite heat capacities has a positive lower exponent even when their entropies are separately frozen. In a different control, complete thermal equilibration at common temperature and fixed composition gives a single effective gamma=1+N k_B/C_V>1 for constant finite total heat capacity C_V and particle number N, from p Vol=N k_B T and internal energy=C_V T. An infinite set of equilibrated internal modes with finite constant total heat capacity gives the same result; a continuum of arbitrarily soft frozen responses is not guaranteed by merely adding internal modes. Real thermal relaxation can change B and invalidate this ideal model. These are conditional ideal-gas statements, not universal limits on matter.

I61 was already accepted in PA62/PA63; independent check here confirms derivative of sqrt(t) J_-nu(z) cancels the prefactor term because nu(m+1)=1/2, action constant c²(m+1)/pi, fixed-time normal and crossing coefficients are correct. C69's e=0 loss of hyperbolicity and static/dynamic separation already accepted in PA63. X66 recovered: its first-order enthalpy/peculiar velocity equations yield dE/dt=-H R^-alpha(2K+alpha U_energy) by product rule; for d=1 alpha=2 its rescaled compact wave translates in theta and absolute central pressure R^-3 follows from rho delta h. ACCEPT scoped acoustic diagnostic and ideal receiver protocol, not complete second variation, real detector or nonlinear energy ledger. No independent peer simulation replay.

## New theorem: necessary and sufficient dyadic soft-spectrum condition (not another imposed continuum sweep)

Let b_j=B((2^(-j-1),2^(-j)]) for j=0,1,..., and S=sum_j sqrt(2^j b_j). For every such positive finite B with v0>0 in M64,
  Theta(infinity)<infinity iff S<infinity.
More precisely, with constants independent of B's internal bin distribution,
  e^-1/[V sqrt(8(m+1))] S <= Theta(infinity)
  <= 4/v0 sqrt((1+1/d)/(4(m+1))) S.
Allow extended nonnegative values. Proof: on disjoint U intervals [2^j,2^(j+1)] the jth bin contributes C² >= b_j 2^(-j-1)e^-2/[4(m+1)], since alpha U<=2. Integrate C/v using v<=V and interval length 2^j, sum by positivity. For upper bound use sqrt(sum C_j²)<=sum sqrt(C_j²), v>=v0 and C_j<=sqrt((1+1/d)b_j2^-j/[4(m+1)]) exp(-2^(-j-2) U); integrate each exponential from 0 to infinity and Tonelli. This classifies arbitrary positive finite measures, including singular and discrete measures, without assuming a smooth density or fitting a power law. If v0=0, the near-U=0 integrand is integrable for nonzero B (v²~U integral alpha dB>0), and one may apply the same proof for late intervals using v(1)>0; not included in constants stated above. No claim for signed B.

Counterexample to a stronger claim that a genuinely continuous reservoir is required: countably discrete atoms alpha_j=2^-j with b_j proportional to 2^-j/(j+1)^p, p>=0, have finite total B. Theta diverges iff p<=2. Multiplication of the weights by any bounded factors in [a,b] with a>0 preserves this classification, without any prime/zeta encoding. For p=2 divergence can be as slow as a log of dyadic index; arbitrarily many very soft modes, not just a continuous response, suffice in this idealization. Every finite truncation still has a finite budget. This is a physical reachability criterion for a calibrated material pressure spectrum, not a temporal spectral line or RH equivalent.

## Stronger obstruction: arbitrarily many exact local measurements do not determine the recurrence class

For any B of infinite support on (0,1] with infinite Theta, and any integer n>=2, there exists a positive n-atom B_n supported strictly inside (0,1), with equal mass and exactly the same moments through degree 2n-1. Standard constructive proof: choose monic orthogonal polynomial P_n for B; all n roots simple in (0,1) because otherwise multiplying the factors for its interior sign-changing roots (degree<n) produces a nonzero fixed-sign integrand, contradicting orthogonality. Let L_i be degree n-1 Lagrange cardinal polynomials at the roots and weights w_i=integral L_i dB. For a polynomial degree<=2n-1 divide by P_n; its quotient degree<=n-1 integrates to zero and the remainder is exactly interpolated. Hence the rule is exact, and applying it to L_i² gives w_i=integral L_i² dB>0. Both measures generate their own autonomous M64 expansion with the same v0; no time-dependent controller.

B_n has finite acoustic budget despite matching total stored energy, initial acceleration and sound speed exactly, and matching any prescribed finite number of U-derivatives of pressure, energy and sound-speed-squared by choosing n large enough. Specifically L derivatives use moments up to derivative order k; C² derivatives use moments up to k+2. Moreover on any fixed 0<=U<=Umax, Taylor remainder for exp(-alpha U) gives for r=0,1,2
  |integral alpha^r exp(-alpha U) d(B-B_n)| <= 2 B_total U^(2n-r)/(2n-r)!
since alpha<=1 and moments cancel. Thus L and C² converge uniformly on each fixed interval as n increases, as do v, C and Theta by v>=v0 and continuity of square root. Finite-window experiments can make the two constitutive responses and causal budgets arbitrarily close even while one has finite and the other infinite asymptotic recurrence. This falsifies any inference from an arbitrary but finite set of initial response derivatives, or finite-precision finite-window observations alone, to infinite recurrence in this class. It does not show exact equality of analytic responses on an entire interval; ideal exact continuous data would distinguish the measures by analytic uniqueness. Also not an impossibility of directly measuring additional microscopic information. Gaussian quadrature is a mathematical control construction, not an emergent EOS.

## Executed control experiment

Local container OPENBLAS_NUM_THREADS=1 python /tmp/pa63.py (temporary script filename chosen before discovering existing PA63; repository record is PA64). Five power/log-weight controls p=0,1,2,3,4 and six seeded bounded random controls, 100-atom dyadic surrogate, compared with 2-,4-,6-atom moment-matched positive controls, two resolutions for surrogate. 55 cumulative Simpson angular-budget integrations, not full Euler PDE or physical-time trajectories. Exact reduced conservation imposed through v=sqrt(V²-L), not independently tested dynamical conservation. Integration coordinate x=log2(1+U) is numerical mesh only, U to 2^40-1 is formal log-radius, not actual accessible radii or lab time. Finite surrogates are not divergent: the infinite-series theorem gives the asymptotic distinction. Omitted unnormalized mass for unperturbed p>=0 <=2^-99, randomized <=1.5*2^-99, but long-time conclusions do not follow from small mass error. All assertions passed. Max budget refinement 7.729272777368124e-11, maximum absolute moment discrepancy 5.773159728050814e-15, six-atom early budget discrepancy at U=1 1.6653345369377348e-16. No rigorous floating-point enclosure.

At U=2^40-1, p=0,1,2,3,4 surrogate budgets respectively 6.1670369683,2.2998469609,1.1617167343,.8224376765,.7118791242. Six-atom controls respectively 1.6544963879,1.1413170884,.8773172121,.7520484342,.6938461911. At p=2, dTheta/dx at x=20,40 is .00950379219,.00478136011; p=3 .00220107596,.00078416632; illustrates slow separation of critical vs convergent control, not numerical evidence of divergence. Randomized surrogate budgets range .72395336..5.66796347. For n=6 p=0, minimum positive control exponent .01095577112, so analytic finite budget despite near-indistinguishable early calibration. Numerical lower bound uses exact atom locations (alpha=2^-j); upper bound sums each atom's exponential individually, sharper than general bin constants. Exact executed code:

~~~python
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(631204)
d=3;m=1;v0=1.;V=np.sqrt(2.)
j=np.arange(100);a=2.**(-j)
def gauss(a,w,n):
    # Lanczos with full reorthogonalization, multiplication operator on discrete support
    Q=[];q=np.sqrt(w);diag=[];off=[]
    for k in range(n):
        Q.append(q);z=a*q;diag.append(np.dot(q,z))
        for u in Q:z-=np.dot(u,z)*u
        for u in Q:z-=np.dot(u,z)*u
        if k<n-1:
            beta=np.linalg.norm(z);off.append(beta);q=z/beta
    nodes,U=eigh_tridiagonal(diag,off);weights=U[0]**2
    assert min(nodes)>0 and max(nodes)<=1+1e-12 and min(weights)>0
    return nodes,weights

def budget(a,w,h,X=40):
    x=np.linspace(0,X,round(X/h)+1);u=np.expm1(np.log(2)*x)
    f=np.exp(-a[:,None]*u);L=w@f;C2=(w*a*(1+a/d))@f/(4*(m+1))
    rate=np.sqrt(C2/(V*V-L));jac=np.log(2)*(1+u)
    T=cumulative_simpson(rate*jac,x=x,initial=0)
    return x,T,rate*jac

models=[(f'p={p}',p,np.ones_like(a)) for p in [0,1,2,3,4]]
models += [(f'random{i}',p,rng.uniform(.5,1.5,len(a))) for i,p in enumerate([0,1,2,3,4,2])]
err=0.;momerr=0.;smallerr=0.;count=0
for name,p,g in models:
    w=2.**(-j)/(j+1.)**p*g;w/=sum(w)
    # compare full finite surrogate with 2-,4-,6-atom moment-matched controls
    x,T,r=budget(a,w,.01);x2,T2,r2=budget(a,w,.005);count+=2
    err=max(err,np.max(abs(T-T2[::2])))
    # dyadic bounds for the finite spectrum at U=2^40-1: bins 0..38 lie completely within interval
    lo=np.exp(-2)/(V*np.sqrt(4*(m+1)))*sum(np.sqrt(2.**j[:39]*w[:39]))
    # direct atomic triangle upper bound over all U
    hi=2/v0*sum(np.sqrt(w*(1+a/d)/(4*(m+1)*a)))
    assert lo<=T2[-1]<=hi
    vals=[]
    for n in [2,4,6]:
        b,z=gauss(a,w,n)
        for k in range(2*n):
            e=abs(np.dot(w,a**k)-np.dot(z,b**k));momerr=max(momerr,e);assert e<1e-12
        _,S,_=budget(b,z,.005);count+=1
        # finite control has a bounded infinite budget; use analytic upper bound independent of solver
        upper=2/v0*sum(np.sqrt(z*(1+b/d)/(4*(m+1)*b)))
        assert S[-1]<=upper+1e-9
        idx=200 # x=1, U=1
        if n==6:smallerr=max(smallerr,abs(S[idx]-T2[idx]));assert abs(S[idx]-T2[idx])<1e-8
        vals.append((n,float(b[0]),float(S[-1]),float(abs(S[idx]-T2[idx]))))
    print(name,'Theta@2^40-1',T2[-1],'rates@20,40',r2[4000],r2[-1],'finite_controls',vals)
assert err<2e-7
print('integrations',count,'max_refinement',err,'moment_error',momerr,'six_atom_early_error',smallerr)
~~~

## Manager handoff / resume

Accept M64 scoped ideal frozen-pressure ray theorem; distinguish from PA63 finite-polytrope modal freezing and X66 wave visibility. PA64 gives sharp classification beyond smooth power spectra, and a specific calibration impossibility even with matched arbitrarily many initial derivatives. Neither is an independently generated soft density. A physically defensible next step must derive reservoir statistics from an actual autonomous microscopic Hamiltonian, with energy and thermal equilibration separately tracked. Do not fit B to a desired recurrence law, assume each gapless mode acts as an adiabatic pressure, or infer acoustic visibility from ray reach. No laboratory validation, independent CI, global nonlinear stability, actual transponder backreaction, or autonomous arithmetic observable established. The chosen dyadic distribution, moment-matched quadrature controls and ideal affine geometry are investigator-prepared. P1/G1 OPEN. No substantial fundamental discovery or broad decisive falsification; no notification warranted.
