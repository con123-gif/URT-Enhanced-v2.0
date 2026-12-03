# PS35 — reciprocal dynamical transverse modulation, not a prescribed phase mask
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite model and linear instability result; P1 OPEN. Manager audit requested. Not notification-worthy: no arithmetic-specific discovery.

Continuity: read root AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md through M41 (b14ba552f6b4075488cca378efe1e414b58a02b1), PS33 (8fbf2fdb52f9cde6adc5fb30127e4a296b8fd5ed), PS34 (3306e752219e1316fce7b36459c0d3530d50f21b). PS34 fixed mode conversion only; its suggested next step was autonomous geometry backreaction. M41 still assigns rotor trapping; chose PS34's wave continuation in light of the latest directive and prior retirement of repeated rotor studies. Manager may resolve overlap with optics / broadband lanes; no full historical auxiliary sweep or older Cathedral ledgers retrieved. The user explicitly supersedes old Cathedral queue for this independent project. No previous file, gate, board, workflow or schedule changed.

## Physical model, independently specified
Replace the fixed phase mask by a dynamical real refractive or boundary-mode modulation on a circular transverse waveguide. This is a conservative envelope/Galerkin model, NOT a solved hyperbolic cusp PDE or a claim of finite-speed relativistic dynamics. Use orthonormal Fourier modes exp(i n theta), n=-N..N, with angular average measure. Let e_n=n² (native circle) or an explicitly synthetic dispersion control. Use real cosine shape coordinates q_m and momenta p_m for m=1..M; restrict to the reflection-even invariant sector (the odd sine shape modes would be needed for arbitrary rotated preparations). Let C_m be the projected multiplication operator sqrt(2) cos(m theta), matrix entries 1/sqrt(2) if |n-j|=m, zero otherwise. Take Omega_m²=1+m² for the independent shape stiffness. Define dimensionless Hamiltonian
 H=a* E a + 1/2 sum_m(p_m²+Omega_m² q_m²) + g sum_m q_m a* C_m a.
 i a'=E a+g sum_m q_m C_m a,
 q_m'=p_m, p_m'=-Omega_m² q_m-g a* C_m a.
Time is in units of an independently calibrated inverse envelope frequency; q,p and H scaled to unit oscillator inertia and an energy/action unit, g a dimensionless coupling. No measured material parameters asserted. All terms in H use the same dimensionless energy unit. No prime labels or zeta frequencies enter. For native e_n=n² this models a dispersive wave envelope coupled to a massive elastic angular field; other e_n are controls, not geometry identifications. This is related to established wave-density modulational instability, e.g. Misra and Shukla, Phys Rev E 79, 056401 (2009), https://doi.org/10.1103/PhysRevE.79.056401; no priority claim.

Exact norm conservation follows from Hermitian wave generator. Exact H conservation follows by Hamilton equations or differentiation, as wave derivative contributes zero at fixed q and the explicit q derivative cancels oscillator power. At unit norm |a*C_m a|<=||C_m||<=sqrt(2). Completing squares gives H>=-g² sum_m 1/Omega_m², since e_n>=0. Thus on fixed norm and energy the finite-dimensional motion is bounded, including q and p. Growing perturbations extract energy from the prepared state; do not violate conservation or imply unbounded instability.

## Mode threshold and falsifiable prediction
Uniform state a_0=1, a_n=0 otherwise, q=p=0 is an equilibrium with e_0=0. For each m<=min(M,N), define bright perturbation b_m=(a_m+a_-m)/sqrt(2)=x+iy. Because C_m a_0 is exactly the bright basis vector, linearization gives x'=e_m y, y'=-e_m x-g q_m, and q_m''=-Omega_m² q_m-2g x. Hence the characteristic equation is
 (r²+e_m²)(r²+Omega_m²)-2e_m g²=0.
For positive e_m and Omega_m² the two roots in r² are real; one becomes positive exactly when
 g² > e_m Omega_m²/2.
At equality the soft mode has zero frequency; below it both r² are strictly negative. Uncoupled dark modes are oscillatory, with the uniform phase/norm directions neutral. This is only a linearization, not nonlinear Lyapunov stability below threshold. The growing rate above is sqrt([-(e_m²+Omega_m²)+sqrt((e_m²-Omega_m²)²+8e_m g²)]/2).
The frozen-wave branch and dynamical instability are distinct. For native e_m=m² the large-m onset coupling scales as m²/sqrt(2), versus m^(5/2)/sqrt(2) for cubic control. Threshold mode sets are contiguous low-index intervals for both monotone dispersions, not prime subsets. The randomized monotone spacing control also has the same threshold mechanism. This precisely tests the hypothesis that allowing reciprocal geometry alone would select arithmetic; it does not for this onset. It does not rule out other nonlinear attractors or different physical geometries. No asymptotic statement about primes from finite numerics.

Experimental discriminator: independently calibrate the unperturbed wave dispersion e_m, mechanical mode frequencies Omega_m, and small-signal reciprocal g via static frequency shift and backreaction force. Prepare uniform wave and small shape/sideband perturbations; measure the early exponential envelope and the shape-wave cross-phase, then independently measure total wave-plus-mechanical energy. Repeat with a changed dispersion while holding the elastic field fixed. Growth onset must shift according to the product e_m Omega_m², not a universal half threshold or a prime mode index. In a real waveguide, finite aperture, losses, sine partners, higher deformation modes and validity of the envelope approximation matter. No physical units for a particular device or experimental validation provided.

## Executed certificate (local Python/NumPy/SciPy DOP853)
Native circle, cubic power and one seeded monotone random spectrum. N=8, M=4. Broad seed of equal bright amplitudes 1e-3 in the four modes, zero initial deformation. Also individual unstable eigenvector seeds 1e-7 to measure linear growth before saturation. g=.5,2,5 (declared experimental settings, not fit). 18 individual linear-seed integrations and 18 broadband integrations at two tolerances. Initial exploratory set at 1e-8,1e-10 executed all 36 integrations, but failed the predeclared absolute energy drift limit 1e-6 (worst 2.44515785e-6); retained this failure, reran with 1e-9,1e-11. Final 36 runs exit 0, max norm drift 5.28524524e-9, energy drift 1.97970081e-7, rate discrepancy 1.15445319735e-5. Total 72 integrations including failed coarse batch. Numerical error is sampled, not certified; no mode-cutoff refinement or continuum convergence.

Thresholds for m=1..4:
 circle 1,3.16227766,6.70820393,11.66190379
 cubic 1,4.47213595,11.61895004,23.32380758
 random 1.27823524,3.61682726,7.38808614,13.05268536.
At g=.5 all three broad preparations keep maximum nonuniform wave norm fraction at the initial 3.999984e-6 over t=0..8. At g=2, fine maximum fractions respectively .80086765,.75739140,.54219198 (only m=1 linearly unstable). At g=5, fine fractions .99122719,.98524722,.94478192 (m=1,2 unstable). Stable higher shape harmonics are also dynamically excited by nonlinear mixing: at t=8, fine q_3 approximately -.50345,-.29411,-.60405 and q_4 -.10496,-.07206,-.14417 respectively. These are finite time samples, not evidence of a stationary spectrum. The random control strongly reproduces the effect. No observed arithmetic specificity. No lab, CI, finite propagation, or full scattering calculation.

Reproduction of final run (replace tolerances with 1e-8,1e-10 for failed exploratory batch):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(351203)
M=4; N=8; n=np.arange(-N,N+1); J=len(n); m=np.arange(1,M+1); O2=1.+m*m
C=np.array([((abs(n[:,None]-n[None,:])==k)/np.sqrt(2)) for k in m])
random_levels=np.r_[0,np.cumsum(rng.uniform(.5,1.5,N))**2]
levels={'circle':n*n,'cubic':abs(n)**3,'random':random_levels[abs(n)]}
def calc(e,g,seed,T,tol,selected=None):
    def unpack(y):return y[:J]+1j*y[J:2*J],y[2*J:2*J+M],y[2*J+M:]
    def rhs(t,y):
        a,q,p=unpack(y); B=C@a; da=-1j*(e*a+g*(q@B)); dq=p; dp=-O2*q-g*np.real(B@a.conj());return np.r_[da.real,da.imag,dq,dp]
    a=np.zeros(J,complex);a[N]=1
    q=np.zeros(M);p=np.zeros(M)
    if selected is None:
        a[N+m]=seed/np.sqrt(2);a[N-m]=seed/np.sqrt(2)
    else:
        j=selected; k=m[j]; E=e[N+k]; O=O2[j]; mu=(-E*E-O+np.sqrt((E*E-O)**2+8*E*g*g))/2
        assert mu>0
        r=np.sqrt(mu); x=seed; yy=r*x/E; q[j]=-(mu+E*E)*x/(E*g);p[j]=r*q[j];a[N+k]=(x+1j*yy)/np.sqrt(2);a[N-k]=a[N+k]
    a/=np.linalg.norm(a); y0=np.r_[a.real,a.imag,q,p]
    ts=np.linspace(0,T,301); sol=solve_ivp(rhs,(0,T),y0,method='DOP853',rtol=tol,atol=tol*.01,t_eval=ts)
    assert sol.success
    a,q,p=unpack(sol.y); d=np.real(np.einsum('it,mij,jt->mt',a.conj(),C,a)); norm=np.sum(abs(a)**2,axis=0); H=e@abs(a)**2+.5*np.sum(p*p+O2[:,None]*q*q,axis=0)+g*np.sum(q*d,axis=0)
    rate=None
    if selected is not None:
        rate=np.log(abs(q[selected,-1]/q[selected,0]))/T
        assert abs(rate-r)<1e-4,(rate,r)
    return np.max(abs(norm-1)),np.max(abs(H-H[0])),float(np.max(1-abs(a[N])**2)),rate, (r if selected is not None else None),q[:,-1]
for name,e in levels.items():
    print(name,'thresholds',np.sqrt(e[N+m]*O2/2))
rows=[]
for name,e in levels.items():
    for g in [.5,2.,5.]:
        for j,E in enumerate(e[N+m]):
            if 2*g*g>E*O2[j]:
                for tol in [1e-9,1e-11]:
                    r=calc(e,g,1e-7,1.,tol,j);rows.append(r);print('linear',name,g,j+1,tol,r[:5])
        for tol in [1e-9,1e-11]:
            r=calc(e,g,1e-3,8.,tol);rows.append(r);print('broad',name,g,tol,r[:3],r[-1])
print('count',len(rows),'max norm energy',np.max(np.array([r[:2] for r in rows]),axis=0),'max rate error',max(abs(r[3]-r[4]) for r in rows if r[3] is not None))
assert max(r[0] for r in rows)<1e-6 and max(r[1] for r in rows)<1e-6
~~~

RESUME HERE: P1 OPEN. Manager audit reciprocal normalization, conserved energy, linear mode-selection scope and overlap with other specialist lanes. Ordinary wave backreaction does not select arithmetic at linear onset; retire repeated generic instability sweeps. A meaningful next step would be a distinct finite-propagation geometry with dynamically measured multiplicative path composition, or an exact nonlinear restriction that removes the generic controls. Do not claim a new law or an RH proof. No routine notification.
