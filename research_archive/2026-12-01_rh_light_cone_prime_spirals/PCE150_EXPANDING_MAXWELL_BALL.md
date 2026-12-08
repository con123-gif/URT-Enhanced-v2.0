# PCE150 — expanding Maxwell ball: conformal clock does not fix mode ratios
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped derivation and locally executed finite certificate; P1/G1 OPEN. Manager audit requested. No fundamental discovery or broad falsification claimed.

Preflight: AGENTS a45bff80, state 91e1c96f, log and protocol ca67d897, continuity 61459cfd, BOARD a9683225, CONE_ENERGY 66f5f61a, LOG_TIME 59aeeff7, SCATTERING 9a87e999 and ARITHMETIC_SPECTRUM e3034a7c checked. PCE149 blob b13a09db at commit b5d67bc688c459049001051e4004d9edd8ad1ef3: lumped reciprocal circuit frequency varies with launch speed. Manager M42 relativistic expansion and L35-37 scalar Milne-circle work are adjacent, not this vector Maxwell l=1 moving-sphere ratio calculation. Board search for Milne, spherical shell, conducting shell and hyperbolic ball found no exact duplicate; auxiliary archive and full historical transcripts not reconciled. User supersedes native queue for this separate project. No old gates, logs, registry, workflows or peer files edited.

## Physical model
In units c=1, consider source-free classical Maxwell in the interior of a perfectly conducting spherical shell R(t)=beta t, 0<beta<1, t>0. The shell motion is prescribed inertial coasting, not derived with electromagnetic backreaction. For general physical units replace t by ct in the spatial coordinate transformation. Set t=tau cosh chi, r=tau sinh chi, X=atanh beta, T=log(tau/tau0). Minkowski metric is tau²[-dT²+dchi²+sinh² chi dOmega²]. In 4 dimensions the factors in sqrt(|g|) g^mu alpha g^nu beta cancel in the Maxwell action, so the source-free equations on the conformal static hyperbolic ball are exact, not an adiabatic approximation. T and chi are dimensionless. The boundary is comoving chi=X.

Choose an angular coexact one-form Y=*dY_lm normalized to unit L² norm on the unit sphere. A=f(T,chi)Y, with A_T=A_chi=0; angular divergence vanishes. Integrate Maxwell action over the sphere: S=1/2 integral [f_T²-f_chi²-l(l+1) f²/sinh²chi] dchi dT, up to positive electromagnetic normalization. The l(l+1) factor follows from the angular Hodge eigenvalue; angular norm and radial volume factors cancel for radial and time derivatives. This is the TE sector only, l>=1. Tangential electric field in shell rest frame vanishes if f_T(T,X)=0; choose zero static boundary flux f(T,X)=0 (also gives zero normal magnetic field). Regular at center f=O(chi^(l+1)). The field equation is f_TT=-A_l f, A_l=-d²/dchi²+l(l+1)/sinh²chi on the regular Dirichlet domain. Positive conformal energy E_T=1/2 integral [f_T²+f_chi²+l(l+1)f²/sinh²chi] conserved by integration by parts. No signed flux through the comoving boundary in these coordinates. Energy measured by local comoving observers, integrated on the proper-time hyperboloid, is E_T/tau up to fixed units: orthonormal electric/magnetic components scale tau^-2 and volume scales tau³. Its square root has exactly the half exponent in T. This is not conserved inertial laboratory energy, which includes work at the moving boundary; local comoving observer energy sum is not one inertial frame's energy. Dimensional angular frequency with respect to central proper time is k/tau, not k in laboratory Hz.

## Exact l=1 spectrum and ratio obstruction
For l=1, factor D=d/dchi-coth chi. Direct multiplication verifies (-d²+2 csch²chi)D=D(-d²). Applying to sin(k chi) yields the regular radial eigenfunction k cos(k chi)-coth chi sin(k chi), with leading term -k(k²+1)chi²/3. The Friedrichs operator is positive (quadratic form), hence k>0. The shell boundary gives
  tan(q)=a q, q=k X, a=tanh(X)/X.
There is no positive root in (0,pi/2) because tan q>q>=a q, nor in negative-tangent branches. Unique roots q_n in (n pi,(n+1/2)pi) for n>=1: tan(q)-a q strictly increases on each such branch and crosses zero. k=0 is not an eigenvalue (energy positivity). This exhausts regular l=1 Dirichlet eigenvalues by the second-order ODE, including angular degeneracy (2l+1)=3.

Implicit differentiation gives d log(q_n)/da=1/(1-a+a² q_n²). Since q_m>q_n when m>n, this proves d log(q_m/q_n)/da<0 for any m>n. Meanwhile a'(X)<0 (tanh X-X sech² X>0 by derivative 2X sech²X tanh X>0). Thus ALL higher-to-lower radial frequency ratios strictly increase with the independently specified shell speed. Neither absolute rescaling of time nor energy normalization repairs this dependence. As X->0, roots approach nonzero solutions tan q=q (ordinary static spherical TE roots after radius rescaling); as X->infinity, q_n->n pi. First ratio changes from about 1.71924057 to 2, rigorously distinct: at finite X the ratio is strictly below its limiting value. At fixed X>0, q_n=(n+1/2)pi+O(1/n), so counting distinct radial modes grows linearly with k, not as k log k; no arithmetic input or output. This excludes a universal radial ratio in this specific Maxwell family, not all electromagnetic spectra or the RH hypothesis. Other polarizations not tested; no extrapolation of radial counting to full Maxwell cavity.

Physical discriminator: calibrate beta independently and measure the same l=1 radial mode phases versus log of central proper time, with angular selection and known initial excitations. The predicted ratio is independent of initial amplitudes and radius reference, but shifts monotonically with beta. At beta=.198 and .462 the ratio changes measurably in principle (see numerical table); relativistic expanding perfect spherical hardware is not practical as specified. Ideal conductor, indefinitely coasting, prescribed spherical boundary, no mechanical recoil, no plasma dispersion, losses, or quantum backreaction are major limitations. Unlike PCE149, no lumped circuit or inverse-square frequency assumption is needed. The prescribed boundary means this is not the sought self-generating geometry. Power/random controls below are positive comparison Sturm-Liouville operators, not necessarily realizable Maxwell media.

## Executed certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce150.py, final exit 0. Seven hyperbolic configurations x six modes, each exact root and two independent finite-difference discretizations. Flat control with six spherical Bessel roots; three power-law and four seed-150 random positive potentials at X=2, each two grid resolutions. Hyperbolic max relative error at N=1000: 1.57012481e-5; at N=2000: 3.92925070e-6. Ratios at X=.05,.2,.5,1,2,4,8: 1.7192875157,1.7199902931,1.7238774093,1.7371134826,1.7813723894,1.8783280709,1.9667281724. Flat ratio 1.7192405698. Power controls p=0,1,2: 1.9559824041,1.9104499906,1.8512905617; maximum two-grid discrepancy 4.46324e-6. Random controls: 1.7227398243,1.7008922871,1.7202838192,1.6844116824. All final assertions passed. Initial two runs failed the unchanged 1e-5 grid-comparison threshold for power/random controls at N=1000/2000; refined both to N=2000/8000, no tolerance relaxation. Numerical eigenvalues are not interval certificates, monotonicity is analytic; no time-domain or laboratory test, fresh CI or independent external replay.

Replay:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import spherical_jn
rng=np.random.default_rng(150)
Xs=np.array([.05,.2,.5,1,2,4,8])
def roots(X,m=6):
    a=np.tanh(X)/X
    return np.array([brentq(lambda q:np.sin(q)-a*q*np.cos(q),n*np.pi+1e-12,(n+.5)*np.pi,xtol=1e-13) for n in range(1,m+1)])
def fd(X,N,kind='hyper',p=2,coeff=None):
    h=1/(N+1); y=h*np.arange(1,N+1)
    if kind=='hyper': V=2*(X/np.sinh(X*y))**2
    elif kind=='flat': V=2/y**2
    elif kind=='power': V=2*(X/np.sinh(X))**2*y**(-p)
    elif kind=='random': V=2*(X/np.sinh(X*y))**2+sum(a*np.sin(j*np.pi*y)**2 for j,a in enumerate(coeff,1))
    else: raise ValueError(kind)
    return np.sqrt(eigh_tridiagonal(2/h**2+V,np.full(N-1,-1/h**2),select='i',select_range=(0,5),lapack_driver='stebz')[0])
rows=[]
for X in Xs:
    q=roots(X); a=fd(X,1000); b=fd(X,2000)
    e=np.max(np.abs(b/q-1)); c=np.max(np.abs(a/q-1)); assert e<1e-5 and e<c
    print('hyper',X,'beta',np.tanh(X),'q',q,'ratio',q[1]/q[0],'FDrel',c,e)
    rows.append((q[1]/q[0],c,e))
assert np.all(np.diff([r[0] for r in rows])>0)
assert rows[-1][0]-rows[0][0]>.1
flat=np.array([brentq(lambda q:spherical_jn(1,q),n*np.pi,(n+.5)*np.pi) for n in range(1,7)])
f=fd(1,2000,'flat'); assert np.max(abs(f/flat-1))<1e-5
print('flat ratio',flat[1]/flat[0])
for p in [0,1,2]:
    a=fd(2,2000,'power',p); b=fd(2,8000,'power',p); print('power discrepancy',p,max(abs(a/b-1))); assert max(abs(a/b-1))<1e-5
    print('power',p,'ratio',b[1]/b[0])
for i in range(4):
    c=rng.uniform(0,2,4); a=fd(2,2000,'random',coeff=c); b=fd(2,8000,'random',coeff=c);assert max(abs(a/b-1))<1e-5
    print('random',i,'coeff',c,'ratio',b[1]/b[0])
print('max relative hyper errors',np.max(rows,axis=0)[1:])
~~~

RESUME HERE: scoped counterexample to universal logarithmic radial frequency ratios, not RH falsification. Next investigate dynamically reciprocal shell/field motion (Maxwell stress and shell inertia), testing whether speed can become a selected output or remains a conserved-energy-dependent parameter, and whether exact conformal energy survives. Manager may audit factorization and ratio derivative. P1/G1 OPEN. No notification-level result.
