# P-Z148 — 2026-12-08 — subsonic elastic surface waves: no uniform radiative gap

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped ideal model, analytic result and local numerical certificate); P1/G1 OPEN. Manager audit requested here. Preflight AGENTS.md, old research state/log/protocol openings and continuity, BOARD M156 tail, ZERO_EXCLUSION tail 9dcabf1b, SCATTERING tail 9a87e999, exact P-Z147 commit ff3c23899ceacb28f7171f45a17c0bf1b9720504. P-Z147 considered a single breathing membrane with an additional matched incident port; its critical curve was conditional on material constants. Here the preparation is a freely radiating surface with local angular tension and no interior matched port: an independently declared physical model, not the same transfer or a continuation of its pole formula. Other lanes' native nonlinear/cusp/rotor problems distinct. Complete prior discussions and auxiliary archives not exhaustively recovered. No novelty priority claim. No older project, gate, board, other specialist files or schedule changed.

## Physical model and positive conserved energy

Sphere radius r0, homogeneous exterior compressible inviscid fluid with sound speed c and density rho. Time T=c t_phys/r0, exterior radius r=r_phys/r0, velocity unit U0, pressure unit rho*c*U0, radial displacement unit U0*r0/c. Ideal scalar tension-bearing surface: normal displacement q, surface inertia m=mu/(rho*r0)>0, positive tension coefficient tau=tension/(rho*c^2*r0), local linear radial stiffness k0>=0 in units rho*c^2/r0. These coefficients describe an ideal scalar normal-displacement membrane, not the full tangential elasticity, bending, or prestress equilibrium of a real shell. For k0=0 the constant displacement is a zero-stiffness mode; all claims below concern l>=1. Independent material wave speed ratio v=sqrt(tau/m). Take fluid equations p_T=-div V, V_T=-grad p, boundary V_r=q_T, m q_TT= tau Delta_S q-k0 q-p(1). No material damping or prescribed arithmetic. For finite-energy data, integration by parts gives total energy
 E=1/2 int_(r>1)(|p|²+|V|²)d^3r + 1/2 int_S(m|q_T|²+tau|grad_S q|²+k0|q|²)dOmega,
with opposite boundary powers +p q_T and -p q_T; conserved over the full exterior, or decreases by outward flux in a truncated exterior. Physical energy unit rho U0² r0³. Standard smooth compatible solutions or their energy-space limits; estimates below only need the energy inequality for a forced difference of solutions. No assumption of irreversible decay. For complex time harmonic calculations use exp(-i x T), x>0; real fields by real part.

For a normalized spherical harmonic Y_lm, L=l(l+1), K=k0+tau L. Outgoing pressure proportional to spherical Hankel h_l^(1)(xr); its fluid radial velocity is p_r/(i x). Radiation impedance Z_l=i h_l(x)/h_l'(x). Membrane dynamic stiffness D_l(x)=K-m x²-i x Z_l(x). This sign gives added mass at subsonic speeds, not antidamping. For a forced sinusoidal displacement q=Q Y exp(-ixT), time-averaged outgoing power P=Re(Z_l)x² |Q|²/2; mean membrane energy E_m=(m x²+K)|Q|²/4. No numerical subtraction of reactive nearfield terms is needed. This is forced power per stored membrane energy, NOT an exact free-pole width.

## Exact angular barrier and radiation exponent

Let B_l(x)=|x h_l(x)|². The outgoing spherical Hankel solution is exp(ix) times a degree-l polynomial in 1/x (up to a constant of modulus one), which follows by solving f''+(1-L/x²)f=0 with f=x h_l. The polynomial has alternating powers of i and real coefficients, so B is an even polynomial in 1/x. Alternatively B obeys B'''+4(1-L/x²)B'+4L B/x³=0. Substitution of B=sum_(j=0)^l a_j x^(-2j), a0=1 gives
 a_(j+1)/a_j = (2j+1)/(2j+2) [L-j(j+1)],
 a_j = binom(2j,j)/4^j * (l+j)!/(l-j)!.
All coefficients positive. Define mean jbar using weights a_j x^(-2j)/B. By differentiating |h|² and the unit outgoing Wronskian (constant radial flux of f, fixed by its large-x asymptote), h'/h=A+i b with A=-(1+jbar)/x, b=1/B. Hence
 Re Z = b/(A²+b²)>0; Im Z=A/(A²+b²)<0.
 In particular |Z|<=x, and Re Z<=x²/B. These are exact dimensionless expressions.

For any l>=1, choose a real reactive center x_l, a root of F=Re D=K-m x²+x Im Z. Continuity and |Z|<=x bracket at sqrt(K/(m+1)) <= x_l <= sqrt(K/m); endpoint values have opposite weak signs. Existence suffices; no uniqueness claimed. If 0<v<1 then for all sufficiently large l, c0 l<=x_l<=q0 l with fixed 0<c0<q0<1 (q0 chosen above v).

Elementary exponential bound: choose small d>0 with (1-4d²)/q0²>1. The ratio of adjacent weighted terms w_(j+1)/w_j=[(2j+1)/(2j+2)](L-j(j+1))/x² is >=1+eta for j0<=j<=2d l, uniformly for sufficiently large l and c0 l<=x<=q0 l, with fixed j0 large enough. Ratios in the finite initial segment bounded above and below by positive constants. Consequently sum_(j<d l) w_j / B <= C l exp(-c1 l) by comparison to w_floor(2d l). Thus B grows exponentially, jbar>=d l/2 for large l, and |Z|<=x/(1+jbar)=O(1). At a reactive center F=0 then x_l²=K/m+O(l), hence x_l/l -> v. The branch is subsonic. The exact radiation coefficient is exponentially small, despite the conservative coupled geometry.

Sharper measurable prediction: for any sequence x/l -> v in (0,1),
 (1/l) log B_l(x) -> I(v)=2[atanh(sqrt(1-v²))-sqrt(1-v²)]>0.
Proof: from the displayed factorial coefficients, uniform Stirling estimate log(n!)=n log n-n+O(log(l+2)) for integer 0<=n<=2l, with 0 log 0=0, and 1/(2j+1)<=binom(2j,j)/4^j<=1, gives log w_j/l uniformly equal to int_0^(j/l) log((1-t²)/v²)dt+o(1). The maximum is at t=sqrt(1-v²), and log B differs from max log w_j by at most log(l+1). Integrating yields I(v). Since |A| is bounded above and below by positive constants along these subsonic sequences and b<=1, log(Re Z)/l -> -I(v). Also P/E_m=2x_l² Re Z/(m x_l²+K), with the prefactor tending to 1/m. Thus the same rate holds for log(P/E_m)/l. This is not a fitted decay exponent. The independently measurable v controls the rate continuously. For a prescribed supercritical speed x/l->v>1, dominated convergence of w_j gives B->(1-v^-2)^(-1/2), jbar stays bounded, A->0, so Re Z->(1-v^-2)^(-1/2), not exponential suppression. Domination: for sufficiently large l, L/x²<=r<1, ratio <=r and w_j<=r^j. These are distinct radiation regimes independent of arithmetic.

The number of reactive centers in this chosen one-per-l branch, counted with angular multiplicity 2l+1, up to frequency X is asymptotic to (X/v)^2 since x_l/l->v. This is not a complete resonance counting theorem, and degeneracy counts angular channels rather than distinct poles. It is generic surface-wave scaling, not the Riemann zero counting law.

## Free evolution: quasimodes rule out a uniform positive local energy exponent

This stronger statement does not identify forced radiation coefficients with pole widths. Fix a smooth real radial cutoff chi equal to one near r=1 and vanishing for r>=b0>1, with derivative supported in a0<=r<=b0 for fixed a0>1. Choose x_l above and harmonic amplitudes Q=1/l, p(r)=(-i x_l Q) Z_l h_l(x_l r)/h_l(x_l) times Y, V=grad p/(i x_l), q_T=-i x_l q. Cut both p,V by chi. The exact boundary conditions survive. The membrane harmonic residual is -i x_l Re Z_l Q, exponentially small (sign irrelevant for norm), since the reactive real part vanishes.

For r>=a0, |h(xr)/h(x)|²=r^-2 B(xr)/B(x). The ratio of B polynomials is the weighted mean of r^-2j at x. Split j<d l and j>=d l and use the exponential low-j weight bound above: ratio <=C l exp(-c1 l)+a0^(-2d l). Hence p and V in cutoff annulus are exponentially small up to polynomial prefactors: |h'/h|<= (l+1)/(x r)+1; tangential derivative has L² norm sqrt(L) for normalized Y. On the entire fixed annulus r>=1 the amplitude ratios are <=1, |Z|<=x and x~l give polynomial total energy norm. The cutoff fluid first-order residuals are grad chi dot V and p grad chi (up to signs); in the energy norm both are exponentially small, as is the membrane residual divided by sqrt(m). The q equation and compatibility are exact. Therefore the compactly supported harmonic state U_l satisfies ||(A_generator+i x_l)U_l||_E <= C exp(-c2 l) for some positive c2, after absorbing polynomial factors. Its membrane energy is bounded above and below by positive constants because Q=1/l; total initial energy is at most polynomial in l. An energy estimate for the difference between free solution and exp(-ix_l T)U_l gives error norm <= T C exp(-c2 l). At T_l=exp(c2 l/2), the membrane energy is still bounded below independently of l. Real preparations follow by splitting into real and imaginary parts and summing squared energy norms. Hence no estimate E_mem(T)<=C exp(-gamma T) E_total(0) with fixed C and gamma>0 can hold for all compatible finite-energy angular preparations in this model, even restricted to initial fluid support in the same fixed compact radius. This is a trapped-wave obstruction to universal critical decay in a natural infinite-angular-channel conservative model. It does not rule out exponential tails for a specified smoother observable or single input that has negligible overlap with high l, does not determine actual resonance poles, and does not directly disprove any statement about arithmetic H(s). No prime or zeta data are present. A full elastic shell, interior guide, viscosity, dispersion, heterogeneity, finite microscopic cutoff, and nonlinear dynamics can change this result.

## Executed local certificate and controls

Python/NumPy/SciPy on local container. 39 material profiles: 18 rectangular uniform, 9 paired power-law, 12 seeded random, each constant over the sphere and evaluated at l=16,32,64,128,256,512. 234 reactive root calculations, 117 direct spherical-Bessel checks, 36 fixed phase-speed controls, 45 finite-radius Wronskian flux checks, 12 additional high-l root calculations for slope comparisons. All assertions passed; maximum direct imaginary impedance error 4.884981308350689e-15; max log real impedance error 7.105427357601002e-14; max normalized reactive residual 6.165854439754076e-14; max relative radial Wronskian flux discrepancy 3.430589146091734e-14. At l=512 all profiles have x_l/l in [.29907662,.85043977], log10(P/E_m) in [-411.115664,-26.44691328], log10 pressure amplitude ratio at r=1.05 in [-10.3473035,-5.31070967]. These are logarithmic evaluations; values below floating-point underflow are not claimed directly measured. For m=1,k0=0,v=.35,.65,.85, respectively theoretical I=1.548167160492135,.4722502695288473,.1177978893960423; finite 512-to-1024 slopes of -log Re Z are 1.548165309344986,.4722479312049981,.11779368610839867. Maximum relative slope discrepancy 3.568219825644814e-5. Supercritical q=1.15,1.5,2 controls at l=512 approach finite real impedances within 1.2% of analytic limits. No time-domain free trajectories or exact pole solves executed: quasimode conclusion is analytic, not inferred from these frequency checks. Controls, parameter ranges, seed, radial cutoff and preparation investigator-selected. No laboratory, independent CI or exhaustive historical retrieval. No arithmetic transfer-tail estimate paid; no claim of a new fundamental law.

Reproduction (executed algorithm):
~~~python
import numpy as np
from scipy.special import gammaln,logsumexp,spherical_jn,spherical_yn
from scipy.optimize import brentq
def impedance(l,x):
    j=np.arange(l+1,dtype=float)
    logs=gammaln(2*j+1)-2*gammaln(j+1)-2*j*np.log(2)+gammaln(l+j+1)-gammaln(l-j+1)-2*j*np.log(x)
    logB=logsumexp(logs); mean=j@np.exp(logs-logB)
    A=-(1+mean)/x; b=np.exp(-logB); den=A*A+b*b
    return -logB-np.log(den),A/den,logB,A,b
def direct(l,x):
    h=spherical_jn(l,x)+1j*spherical_yn(l,x)
    hp=spherical_jn(l,x,True)+1j*spherical_yn(l,x,True)
    return 1j*h/hp
rng=np.random.default_rng(148)
rows=[('uniform',m,v,k0) for m in [.5,1,2] for v in [.35,.65,.85] for k0 in [0,2]]
rows += [('power',m,v,k0) for m,v,k0 in zip(np.geomspace(.25,4,9),np.linspace(.3,.85,9),np.geomspace(.125,8,9))]
rows += [('random',m,v,k0) for m,v,k0 in zip(np.exp(rng.uniform(np.log(.25),np.log(4),12)),rng.uniform(.3,.85,12),np.exp(rng.uniform(np.log(.125),np.log(8),12)))]
ells=[16,32,64,128,256,512]
err=flux=resid=0.;count=0;worst=[]
for label,m,v,k0 in rows:
    out=[]
    for l in ells:
        K=k0+m*v*v*l*(l+1)
        f=lambda x: K-m*x*x+x*impedance(l,x)[1]
        lo=np.sqrt(K/(m+1));hi=np.sqrt(K/m)
        x=brentq(f,lo*(1-1e-10),hi*(1+1e-10),xtol=1e-12)
        lr,zi,lb,A,b=impedance(l,x)
        residual=abs(f(x))/K;resid=max(resid,residual)
        assert lo<=x<=hi and residual<1e-11
        if l<=64:
            z=direct(l,x);err=max(err,abs(z.imag-zi))
            hp=spherical_jn(l,x,True)+1j*spherical_yn(l,x,True)
            rr=-2*np.log(x)-2*np.log(abs(hp));flux=max(flux,abs(lr-rr))
        logloss=np.log(2*x*x/(m*x*x+K))+lr
        r=1.05;lb2=impedance(l,x*r)[2];logratio=-np.log(r)+(lb2-lb)/2
        assert logratio<0
        out.append((l,x/l,logloss/np.log(10),logratio/np.log(10)));count+=1
    assert out[-1][2]<out[-2][2] and out[-1][3]<out[-2][3]
    worst.append(out[-1])
print(len(rows),count,err,flux,resid,np.min(worst,axis=0),np.max(worst,axis=0))
assert err<1e-10 and flux<1e-9
for q in [.4,.7,.85,1.15,1.5,2.]:
    vals=[impedance(l,q*l)[0]/np.log(10) for l in ells]
    print(q,vals)
    if q>1:assert abs(10**vals[-1]*np.sqrt(1-q**-2)-1)<.012
    else:assert vals[-1]<vals[-2]
maxfar=0
for l in [1,4,16,32,64]:
    for x in [.4*l,.8*l,1.5*l]:
        hp=spherical_jn(l,x,True)+1j*spherical_yn(l,x,True);amp=1j/hp
        exact=np.exp(impedance(l,x)[0])
        for r in [1,2,4]:
            z=x*r
            directflux=abs(amp)**2*r*r*(spherical_jn(l,z)*spherical_yn(l,z,True)-spherical_yn(l,z)*spherical_jn(l,z,True))
            maxfar=max(maxfar,abs(directflux/exact-1))
assert maxfar<1e-10
print('radial flux',maxfar)
err_rate=0
for v in [.35,.65,.85]:
    a=np.sqrt(1-v*v);rate=2*(np.arctanh(a)-a);values=[]
    for l in [128,256,512,1024]:
        K=v*v*l*(l+1)
        x=brentq(lambda x:K-x*x+x*impedance(l,x)[1],np.sqrt(K/2),np.sqrt(K),xtol=1e-12)
        values.append(impedance(l,x)[0])
    slope=-(values[-1]-values[-2])/512
    err_rate=max(err_rate,abs(slope/rate-1));print(v,rate,slope,slope/rate-1)
assert err_rate<1e-4
~~~

Physical discriminator: calibrate radius, fluid sound speed, membrane inertia and surface-wave speed independently; excite a specified angular harmonic using spatially patterned drive; locate the reactive zero by measuring in-phase force/displacement and record outgoing sound power and membrane motion independently. The slope in angular order should depend on v according to I(v); above sonic speed it should not exhibit the exponential suppression. In free release measure localized energy over time, with finite viscosity and imperfections separately calibrated. Arbitrarily large l and exponentially long time are mathematical idealizations; thin-shell continuum fails at a physical microscopic cutoff. No laboratory measurement claimed. Model selection deliberately removes the matched interior port of P-Z147; its additional radiation/damping could remove this particular obstruction. No general inference about RH or universal physical law.

RESUME HERE: test observable-dependent overlap, not another generic decay exponent. For a physically specified local surface drive/readout, determine whether the angular trap branch couples weakly enough to permit exponential memory despite lack of a uniform energy gap, with analytic smooth versus finite-resolution controls. Coordinate with manager; do not redo generic resonance counting. P1/G1 OPEN. No notification requested: rigorous restricted model obstruction but not a decisive falsification of the broader physical-law hypothesis.
