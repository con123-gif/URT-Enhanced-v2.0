# P-Z120 — 2026-12-07 — autonomous common-pump energy exchange with protected two-dimensional receiver dynamics

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped classical Hamiltonian identities and executed local certificate. P1/G1 OPEN. Manager audit requested via this owned lane file. Root AGENTS, continuity, protocol and opening research state read; BOARD blob 33edf68499972df4ba51abefe930cc33560f0365 through M127; ZERO_EXCLUSION.md 9dcabf1ba040d76f45dab7bf44ae760000c9a525; P-Z119 commit 4de62e699862403c35fcf87f79ec0d92166d153e and exact note read. Searched board and lane for common stiffness, isotropic pump, Wronskian, rank-two oscillator, dark/flat bands, inverse square, rotor and collision overlap. Rejected inverse-square trapped shape-clock idea before execution because I120 already paid it; rotor-frequency task belongs to Cone Energy. P-Z114 previous matrix exchange concerns resonant polarization conversion, not the exact common-pump coordinate-plane restriction below. Earlier full conversations and separate auxiliary peer notes not exhaustively recovered. Angular momentum and planar motion are established mechanics; no novelty claim. Background: https://www.physik.uni-leipzig.de/jvwikis/mechanics/book/chap6/6.4_several_dof_and_conservation_laws and https://arxiv.org/abs/2404.04263 (the latter discusses the earlier nonrelativistic angular-momentum interpretation of a time-dependent oscillator).

## Native model and exact observable restriction

N equal-inertia, initially degenerate oscillator coordinates x in R^N and one reciprocally coupled pump coordinate Q. Scale positions by a common L, time by 1/omega_ref, and energy by m L² omega_ref² (equal effective masses assumed including pump; different pump mass can be mass-normalized). Dimensionless Hamiltonian
 E = (|v|² + w²|x|² + W² + Om² Q² + Q² sum_j g_j x_j²)/2,
 v=x', W=Q', w,Om>0, g_j>=0. Physical g_j corresponds to a quartic potential coefficient in units m omega_ref²/L². Full equations
 x_j''=-(w²+g_j Q²)x_j,
 Q''=-(Om²+sum_j g_j x_j²)Q.
Hamiltonian is positive and autonomous, with compact energy sublevel for finite N. Total energy conserved by differentiation. The bare receiver energy B=(|v|²+w²|x|²)/2 changes as B'=-Q² sum_j g_j x_j v_j; pump plus interaction energy changes by -B'. No external modulation, no assumed resonance, no arithmetic inputs.

For common g_j=g, L_ij=x_i v_j-x_j v_i is exactly constant, since L_ij'=x_i x_j(g_i-g_j)Q². If x0 and v0 are independent, their span S has dimension two. Projection onto S-perp satisfies the same homogeneous scalar second-order ODE with zero initial value, so x(t) remains in S for all t, even though Q(t) is evolved reciprocally and can transfer finite energy. This also follows by writing x(t)=a(t)x0+b(t)v0 with a,b the two scalar fundamental solutions for the actual Q(t); Wronskian ab'-a'b=1. This representation does not assume Q is prescribed, periodic, or linear. If initial vectors are dependent, the rank bound is one.

For every finite sample matrix X=[x(t_1),...,x(t_M)], rank X<=2, for any time grid. Any linear time-frequency analysis shared by the coordinates (including windowed Fourier transforms, multiple windows, or frequency bands) has outputs in the same fixed complexification of S. Its aggregate channel covariance or cross-spectrum integrated across frequencies/windows has rank <=2. This is not a bound on the number of scalar Fourier lines in either of the two active functions; broadband spectra remain possible. It prohibits N independently generated receiver directions from this common scalar coupling, not a zeta spectrum in an arbitrary scalar signal.

For an oriented orthonormal basis in S, write x=r(cos theta,sin theta) within S, angular momentum ell=sqrt(sum_{i<j}L_ij²)>0, then theta'=ell/r². Positivity gives r²<=2E/w² and |v|²<=2E, hence ell<=r|v| and r²>=ell²/(2E). Therefore
 ell w²/(2E) <= theta' <= 2E/ell.
Any receiver with nonzero projection onto S is a constant multiple of r cos(theta-alpha_j). Each successive zero corresponds to theta increasing by pi, with relative offsets alpha_j. Thus zero counts over any interval (use half-open endpoint convention) differ between receivers by at most one. If a long-time mean crossing rate exists, it is common; no assertion that the rate exists or equals a particular eigenfrequency. The positive lower bound and finite upper bound rule out logarithmic growth of cumulative zero count or cumulative zero-to-zero return time for fixed E and ell>0: both grow linearly up to fixed bounds. This uses real physical time, not a reparametrized clock. Exact common degeneracy and actual energy transfer therefore do not generate a hierarchy of distinct receiver crossing clocks in this model. Symmetry breaking g_i != g_j removes this proof; neither full rank nor a particular frequency law is asserted in every anisotropic initial state.

## Falsifiable physical measurement

Use a calibrated common movable spring or tunable elastic element reciprocally coupled to several identical oscillator coordinates with even-in-Q stiffness shift, at small enough displacement that quartic approximation holds. Prepare different receiver amplitude/phase profiles, independently measure x(t), velocities, Q(t) and pump energy. Use fixed time calibration, compare third singular value of simultaneous displacement matrix to first, and crossing counts on common windows. Compare flat, inverse-index power and randomized amplitude controls; vary pump excitation without changing bare receiver frequencies. Break common stiffness by individually modifying quadratic-in-Q coefficients, keeping initial total energy fixed by weighted centering. Test drift of L_ij and SVD rank; energy exchange is independently measured from B. Measurement noise yields nonzero singular values, so estimate rank detection floor; sensor cross-talk, damping, unequal masses, nonlinear higher terms and active feedback violate or modify assumptions. No lab data. The model imposes equal bare stiffness and common coupling by material symmetry, not an emergent universal equality. No arithmetic frequency or prime statistics generated. No connection to H(s) signed tail estimate established.

## Executed local certificate

Python NumPy/SciPy container /tmp/pz120.py with OPENBLAS_NUM_THREADS=1. 12 full Hamiltonian integrations: six receiver coordinates, three amplitude preparations, two pump energies, each with common and anisotropic coupling. Seed 120. Same initial x,v,Q,W within matched pairs, same initial Hamiltonian via centering raw contrast in x_j² weights. DOP853 t=0..80, 4001 samples, rtol 2e-11, atol 2e-13, max step .08. All assertions passed. Max sampled relative energy drift 1.810496197407474e-11; common-pump max angular momentum component error 2.645661467681748e-12; max third/first singular-value ratio 1.2377387626283807e-15; anisotropic minimum ratio .27426208515065287 (maximum .7389223663187724). All configurations exchange bare receiver energy, minimum peak-to-peak change divided by E .05012348319911045. Matched initial energies 1.327911375 and 2.6292. Common-pump zero counts differed by at most one on sampled window; exact continuous statement comes from proof, not sign sampling. No independent solver replay or CI/lab verification. Values, seed, profile exponents, finite window and tolerances investigator choices, not fitted constants or fundamental parameters. Numerical errors are sampled diagnostics, not rigorous enclosures.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(120)
N=6; Om=1.37; w=1.; g=.9
profiles=[np.ones(N),np.arange(1,N+1,dtype=float)**(-.65),rng.uniform(.4,1.6,N)]
maxenergy=maxL=maxrank=maxref=0.; minbreak=1.; minexchange=1.; count=0
for j,a in enumerate(profiles):
 x=a*rng.uniform(.5,1.5,N); x*=1.1/np.linalg.norm(x)
 v=a*rng.normal(size=N); v*=.85/np.linalg.norm(v)
 U,_=np.linalg.qr(np.column_stack([x,v])); P=U@U.T
 L0=np.outer(x,v)-np.outer(v,x); ell=np.linalg.norm(L0)/np.sqrt(2)
 raw=np.arange(N,dtype=float) if j==0 else (np.arange(1,N+1,dtype=float)**(-.8) if j==1 else rng.uniform(-1,1,N))
 raw-=np.dot(raw,x*x)/np.dot(x,x); raw/=max(abs(raw))
 for pump in [.35,1.0]:
  y0=np.r_[x,v,pump,.6]; outcomes={}
  for anis in [0.,.45]:
   gg=g*(1+anis*raw)
   def energy(Y):
    X,V,Q,W=Y[:N],Y[N:2*N],Y[-2],Y[-1]
    return .5*(np.sum(V*V,axis=0)+w*w*np.sum(X*X,axis=0)+W*W+Om*Om*Q*Q+Q*Q*np.einsum('i,i...->...',gg,X*X))
   def f(t,y):
    X,V,Q,W=y[:N],y[N:2*N],y[-2],y[-1]
    return np.r_[V,-(w*w+gg*Q*Q)*X,W,-(Om*Om+np.dot(gg,X*X))*Q]
   E=energy(y0); assert abs(E-(.5*(v@v+w*w*(x@x)+.6**2+Om**2*pump*pump+g*pump*pump*(x@x))))<1e-14
   t=np.linspace(0,80,4001)
   sol=solve_ivp(f,(0,80),y0,t_eval=t,rtol=2e-11,atol=2e-13,method='DOP853',max_step=.08)
   assert sol.success; count+=1
   Y=sol.y; X,V,Q,W=Y[:N],Y[N:2*N],Y[-2],Y[-1]
   ed=np.max(abs(energy(Y)/E-1)); maxenergy=max(maxenergy,ed); assert ed<2e-8
   singular=np.linalg.svd(X,compute_uv=False); rank=singular[2]/singular[0]
   bare=.5*(np.sum(V*V,axis=0)+w*w*np.sum(X*X,axis=0)); exchange=np.ptp(bare)/E
   minexchange=min(minexchange,exchange);assert exchange>.005
   if anis==0:
    LL=np.einsum('it,jt->ijt',X,V)-np.einsum('it,jt->ijt',V,X)
    le=np.max(abs(LL-L0[:,:,None]));maxL=max(maxL,le); maxrank=max(maxrank,rank);assert le<1e-8 and rank<1e-8
    assert np.max(np.linalg.norm((np.eye(N)-P)@X,axis=0))<1e-8
    Z=U.T@X; r2=np.sum(Z*Z,axis=0); rate=ell/r2
    assert min(rate)>=ell*w*w/(2*E)-1e-10 and max(rate)<=2*E/ell+1e-10
    nz=np.count_nonzero(np.diff(np.signbit(X),axis=1),axis=1)
    assert max(nz)-min(nz)<=1,(nz,j,pump)
   else:
    minbreak=min(minbreak,rank); assert rank>.02
   outcomes[anis]=(E,rank,exchange)
   print(j,pump,anis,'energy',E,'third singular ratio',rank,'bare energy variation',exchange,'energy drift',ed)
  assert abs(outcomes[0.][0]-outcomes[.45][0])<1e-14
print('count maxenergy maxL maxrank minbreak minexchange',count,maxenergy,maxL,maxrank,minbreak,minexchange)
~~~

RESUME HERE: P1/G1 OPEN. The exact common-pump restriction is a scoped discriminator, established angular-momentum mechanics rather than a substantial new fundamental discovery or decisive falsification of the broader hypothesis. No notification. Manager audit requested: check energy and zero-count bounds, distinguish aggregate spectral rank from number of scalar lines. No shared board edit, schedule change, or protected workflow modification. Next distinct investigation: two autonomous pumps coupled through noncommuting spatial stiffness matrices, derive a genuinely physical observable of generated independent receiver directions and distinguish finite controllability from any arithmetic mode measure. Check other lane files first; do not simply repeat anisotropic sweeps.
