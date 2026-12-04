# PA61 — Causal constitutive obstruction to inverse-square vacuum potential; C67/I60/I54/C60 audit
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped result. P1/G1 OPEN. No claim of a fundamental RH law or literature novelty.

Preflight: root AGENTS 8db0201d; state cb6b54a1 (opening), protocol ca67d897 (opening), log 8b070977 (opening), continuity 61459cf; BOARD M61 4aa689d6 (latest section), CERTIFICATION C67/C60 2bf4ea59, OBLIGATIONS I60/I54 56963f4c, AUDIT_PA60, AUDIT e667c91f. The separate root CI summary 9536d856 reports native checks passing and archive sweep failures; not a replay of this work. Personal-context recovery found M42 relativistic-fluid exponent, M50 causal transport, SC53/57/63 and PCE54/56 wave controls, but no exact prior electrostatic exponent obstruction; full history not exhaustively recovered. M61 static constitutive model is the exact starting point, not a prescribed new arithmetic potential. Literature verification: Schellstede, Perlick & Lämmerzahl, On causality in nonlinear vacuum electrodynamics of the Plebański class, Ann. Phys. 528 (2016), https://doi.org/10.1002/andp.201600124 and https://arxiv.org/abs/1604.02545 ; Shabad & Usov, Phys. Rev. D 83 105006 (2011), https://doi.org/10.1103/PhysRevD.83.105006. These establish broader known causality conditions. Independent derivation below connects a specific physical radial exponent and differential propagation test; not a novelty claim.

## New scoped obstruction and independent discriminator

M61 obtains 1/r^2 attractive potential in three dimensions by choosing a sublinear high-field constitutive relation D~E^(2/3). Convex static fixed-flux energy does not certify a causal vacuum action. Take a local, smooth, parity-even Lorentz-invariant electrodynamics L(X,Y) with X=(|E|^2-|B|^2)/2, Y=E dot B, in units c=1, common electric/magnetic units. Assume positive L_X and positive electric incremental susceptibility along a constant nonzero pure electric background E0 zhat, B0=0. Parity implies L_Y=L_XY=0 there. Constitutive D=partial_E L, H=-partial_B L; background D(E)=E L_X(E^2/2,0). For perturbations with wavevector along x, E_pert along z, B_pert along y, Y stays zero to linear order. This polarization decouples even if L_YY is nonzero. The incremental D_z= (L_X+E0^2 L_XX) delta E_z = D'(E0) delta E_z; incremental H_y=L_X delta B_y. Source-free Maxwell gives delta D_t=partial_x delta H_y, delta B_t=partial_x delta E_z. Hence exact local characteristic speed in this polarization is

  v_perp^2/c^2 = L_X/D'(E) = D(E)/(E D'(E)).

This is a characteristic (and nondispersive phase/group) speed of the local action, not an inference from an arbitrary dispersive group velocity. If both susceptibilities are positive the quadratic Hamiltonian of this polarization is positive: 1/2[(delta D)^2/D' + L_X (delta B)^2]. Nevertheless requiring its characteristic cone inside the underlying Minkowski cone forces D'(E)>=D(E)/E. No assertion about other polarization, nonlinear global stability, or ultraviolet completion. Applies also in local geometric optics on slowly varying pure electric backgrounds where this local principal symbol is used. Restoring c just multiplies dimensionless speed by c.

At radii outside a spherical fixed source, homogeneous local Gauss law D(E(r))=Q/(4pi r^2). For E>0,D'>0 define force-field slope A=-d log E/d log r and charge response Bq=partial_log Q log E. Direct differentiation gives

  A=2 Bq=2 v_perp^2/c^2.

Thus a pure r^-3 field (the derivative of a pure inverse-square potential) needs a superluminal characteristic with v_perp/c=sqrt(3/2) in this entire class. More generally a causal theory of this class has A<=2, and if causal for all s>=r with finite potential magnitude V(r)=integral_r^infty E(s)ds, integration gives E(s)>=E(r)(r/s)^2, V(r)>=r E(r), hence -d log V/d log r<=1. This independently rules out a potential slope above one in the stated local parity-even causal vacuum class, not just ordinary linear Poisson positive sources. It does NOT rule out M61's compact-dimensional linear model, static material with independent magnetic response, spatially inhomogeneous media, nonlocal or dispersive effective constitutive laws, gravity, screened systems, parity-violating actions or the broader RH hypothesis. A material's rest frame and independently measured magnetic permeability invalidate the Lorentz-invariant identification L_X=D/E. For a fixed linear compact geometry Bq=1 as M61 finds; it cannot be described by the same homogeneous local 3D vacuum constitutive identity.

Explicit M61 completion: let E,B in independently calibrated common field units E0scale, X dimensionless. L_alpha=[(1+2X)^((alpha+1)/2)-1]/(alpha+1), alpha>0 on 1+2X>0. D(E)=E(1+E^2)^((alpha-1)/2); alpha=2/3 reproduces exactly the M61 static law u(e) on B=0. L_X>0, D'>0 at all electric backgrounds. v/c=[1+(alpha-1)E^2/(1+E^2)]^(-1/2). At alpha=2/3, every nonzero E is superluminal, tending to sqrt(3/2). Local convexity and energy conservation do not repair the causality defect. This is a decisive rejection of this Lorentz-causal interpretation of candidate B, not rejection of a nonlinear dielectric as a quasistatic analog. Alpha=1 Maxwell is luminal; alpha>1 is subluminal for this polarization at pure electric background only; no claim of all-field admissibility.

Physical test: characterize static D(E) on a fixed material and measure transverse polarized pulse transit on the same independently calibrated bias, alongside magnetic response and Maxwell reference. The above identity is a consistency condition only if the medium really has the stated Lorentz-invariant nondispersive action. A measured mismatch rejects that identification, not conservation. For a real dispersive device measure full frequency-dependent response and front constraints, not just group delay. No laboratory experiment, no arithmetic frequencies, no parameters fitted to RH.

## Executed nonlinear wave certificate
Local Python/NumPy container, 36 periodic Maxwell integrations, six constitutive controls and three biases, two spatial/time resolutions. Full nonlinear reduced PDE D_t=H_x, B_t=E_x with iterative constitutive inversion, Fourier spatial derivatives and RK4, dimensionless x,t scaled by common length and length/c. Small randomized multimode right-going preparation of relative amplitude .001; exact speed is a zero-amplitude linearization so small finite-amplitude difference expected. Uniform electric bias fixed by conserved mean D, no dynamic source. No finite propagation certification by this periodic spectral solver (it measures phase), exact characteristic derivation independent of solver. All programmed assertions passed, including inversion residual, mean D/B conservation, energy, phase rate and refinement. Max absolute phase-speed error .00024395037136581976, max resolution difference 1.1310508085671245e-11, max relative fluctuation-energy drift 1.552908912572093e-10. M61 bias e=.5,2,8 exact v/c 1.0350983390,1.1677484162,1.2200613174; observed 1.0350843534,1.1676235434,1.2200058354. Maxwell unit speed to 1.4e-13; alpha=1.4 speeds .9622562894,.8703772077,.8469729118; alpha=.5 observed 1.0540846218,1.2909104173,1.4032149802. Seeded alpha .6387230467 and 1.6312422496 give correct super/sub-luminal ordering. No rigorous error enclosure, no vanishing-amplitude sweep; numerical phase estimate is not an independent proof of front propagation or all-mode stability.

Exact executed script (save pa61.py):
~~~python
import numpy as np
rng=np.random.default_rng(611204)
models=[('M61',2/3),('Maxwell',1.),('steeper-D',1.4),('power-sublinear',.5),('random-sublinear',rng.uniform(.55,.95)),('random-superlinear',rng.uniform(1.05,1.7))]
maxv=maxref=maxenergy=0.;prev={}
for name,a in models:
    for e0 in [.5,2.,8.]:
        k=(a-1)/2; Lx0=(1+e0*e0)**k; D0=e0*Lx0; chi=1+(a-1)*e0*e0/(1+e0*e0); v=chi**(-.5)
        L0=np.expm1((a+1)/2*np.log1p(e0*e0))/(a+1)
        H0=e0*D0-L0
        phases=rng.uniform(0,2*np.pi,3); coeff=rng.uniform(.2,.5,3)
        for n,dt in [(64,.004),(128,.002)]:
            x=2*np.pi*np.arange(n)/n; m=np.fft.fftfreq(n,1/n); T=1.2
            g=np.cos(x)+sum(c*np.cos((j+2)*x+p) for j,(c,p) in enumerate(zip(coeff,phases)))
            d=1e-3*D0*g; b=-d/(Lx0*chi*v)
            y=np.array([d,b]);
            def constit(y):
                D=D0+y[0]; B=y[1]; E=e0+y[0]/(Lx0*chi)
                for j in range(6):
                    U=1+E*E-B*B; lx=U**k
                    E-=(lx*E-D)/(lx*(1+2*k*E*E/U))
                U=1+E*E-B*B; lx=U**k
                assert np.max(np.abs(lx*E-D))<1e-12*max(1,D0)
                return E,lx*B,U
            def rhs(y):
                E,H,U=constit(y);return np.fft.ifft(1j*m*np.fft.fft(np.array([H,E]),axis=1),axis=1).real
            def energy(y):
                E,H,U=constit(y);L=np.expm1((a+1)/2*np.log(U))/(a+1)
                return np.mean(E*(D0+y[0])-L-H0-e0*y[0])
            en=energy(y);assert en>0
            f0=np.fft.fft(y[0])[1];err=0.
            for j in range(round(T/dt)):
                k1=rhs(y);k2=rhs(y+dt*k1/2);k3=rhs(y+dt*k2/2);k4=rhs(y+dt*k3)
                y+=dt*(k1+2*k2+2*k3+k4)/6
                if j%20==0:err=max(err,abs(energy(y)/en-1))
            err=max(err,abs(energy(y)/en-1));maxenergy=max(maxenergy,err)
            measured=-np.angle(np.fft.fft(y[0])[1]/f0)/T
            maxv=max(maxv,abs(measured-v));assert abs(measured-v)<3e-4
            if n==64:prev[name,e0]=measured
            else:
                maxref=max(maxref,abs(measured-prev[name,e0]));print(name,a,e0,v,measured,err)
            assert abs(np.mean(y[0]))<1e-12 and abs(np.mean(y[1]))<1e-12
print('runs',len(models)*3*2,'max_speed_error',maxv,'max_refinement',maxref,'max_rel_energy',maxenergy)
assert maxref<1e-6 and maxenergy<1e-6
~~~

## Requested peer audits
C67 ACCEPT scoped analytic result. In u=N sqrt(R) K_iν(κR), change variable z=κR gives N=κ/sqrt(Iκ). For ν>0, K bounded at small z and exponentially decaying at large z; with adjacent κ'/κ→λ in (0,1), domination follows uniformly by z^(1+s) near zero and exponential tail for s>-2. Orthogonality cancels constant log κ term exactly. For local nonnegative receiver f with integral R f(log R)dR finite, after removing normalization product κκ' the pointwise product of Bessel factors tends to opposite sign times |Γ(iν)|² sin²(ν log R), because each Dirichlet root pins the phase modulo π and successive shallow roots alternate. A fixed positive Gaussian yields strictly positive absolute limit; arbitrary signed f might cancel. Frequency difference ~κ²(1-λ²) so adjacent local line amplitude proportional to gap, not automatically radiative power. A nonzero log or R matrix coefficient is not proven universally, only numerical controls; C67 correctly uses conditional language. Not independent ODE replay.

I60 ACCEPT scoped. For two independent canonical rotor momenta the outward flux weighting at q=0 is uniform in the momentum ellipse after P/M cancels delta(E-H) derivative; at q=R ellipse area shrinks by factor (1-b²/δ²)_+, not the one-rotor square root. Conditional orientation amplitude A=sqrt(cos²θ+η² sin²θ); direct substitution yields J(v)=(2v/π) integral_0^1 (1-u²)/sqrt(1-v²u²) du, expansion 4v/(3π)+O(v³) uniform up to v=1 by continuity of remainder ratio. At η=0 split at arcsin δ; small interval O(δ), remainder δ³ integral csc³=O(δ), main log coefficient 8/(3π²). Nonzero tilt uniform expansion gives stated elliptic K. Squared projection near two simple zeros of cosine: integral (1-u^4) over [-1,1] times two divided by 2π gives 8/(5π). These are crossing fractions, not dwell times or zeta modes. No duplicate trajectory execution.

Recovered C60: ACCEPT exact twisted period-operator spectral mapping and maximum rate 2 sqrt(max(K a0 b0,0)), consistent with PA53. For nonunit multiplier compact twisted inverse gives eigenvalue λ and exp(dF/λ)=μ^-1; multiplying two log equations gives the real-imag constraints as stated. Phase-shift-twisted preparation necessary unless winding quantized. C60 properly discloses failure of stable finite-grid growth tests and CFL artifacts; do not call those stable simulations certified. No replay.

Recovered I54: ACCEPT exact equal-spectrum graph spring nonlinear quench counterexample and small-alpha partition gap. Independent exact SymPy grounded incidence inverse (delete node 6) reproduced R_A=[1/2 twice,5/8 eight times], R_B=[1/2 six times,3/4 four times], means 87/32,45/16 and second moments 20097/1024,5517/256. Wick pairing coefficients 9,72,24 and factor 1/16 correct; exp Taylor inequalities give strict normalized partition gap for 0<alpha<2*(3/32)/(5517/256)=16/1839. Sign of free energy gap follows monotonic log and harmonic partition match. No independent quadrature replay. Grounded calculation executed:
~~~python
import sympy as s
A=[(0,1),(0,5),(0,6),(1,6),(2,3),(2,4),(2,6),(3,4),(4,6),(5,6)]
B=[(0,3),(0,4),(1,2),(1,3),(1,4),(1,5),(1,6),(2,5),(2,6),(5,6)]
for edges in [A,B]:
    G=s.zeros(6,10)
    for j,(u,v) in enumerate(edges):
        if u<6:G[u,j]=1
        if v<6:G[v,j]=-1
    C=G.T*(G*G.T).inv()*G
    r=C.diagonal();mu=3*sum(x*x for x in r)/4
    nu=sum((9*r[i]**2*r[j]**2+72*r[i]*r[j]*C[i,j]**2+24*C[i,j]**4)/16 for i in range(10) for j in range(10))
    print(sorted(r),mu,nu)
~~~
Output means and moments as above. This replay did not independently recalculate graph charpolys.

Manager handoff: keep M61 static constitutive result but reject its interpretation as a homogeneous parity-even local Lorentz-causal vacuum action. Exact radial slope/characteristic identity identifies a distinct measurable obstruction. It is known causality physics applied to the candidate, not fundamental discovery. C67/I60 accepted; previously missing I54/C60 recovered. Next test a genuinely dynamical causal mediator or extra-dimensional source without prescribing the desired force exponent; no repeated static field sweeps. No changes to prior work, workflows, gates or schedule. No user notification warranted.
