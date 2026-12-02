# PCE15 — polarization conversion reverses scalar screening
2026-12-02 UTC. Manager handoff P-M16: noncommuting multichannel mediator, not scalar power sweep. Read root AGENTS.md (8db0201d), continuity (61459cfd), BOARD.md through P-M16 (2445f8e9), CONE_ENERGY.md, and PCE14 finite transmission via commit 55d48599ffa860db38a75a84ec7b88e5c4a0be7f. Current conversation and earlier reported results consulted; older full transcripts and unrelated Cathedral queue not freshly retrieved. PCE14 established scalar screening, not a multichannel theorem. New scope: two independent degenerate acoustic polarizations with noncommuting positive rank-one local defects. Existing gates and workflows untouched. Related known literature (not novelty claim): https://arxiv.org/abs/2502.15997 discusses strong polarization mixing and sign errors in scalar Casimir approximations; https://doi.org/10.1103/PhysRevD.83.125032 discusses irreducible many-body energies. This is an independently derived specific model, not experimental electromagnetism.

## Conservative model and exact sign reversal
Two transverse displacements q_i in R^2 at each site of an acoustic chain. H=sum_i p_i^T M_i^(-1)p_i/2 + K sum_i |q_(i+1)-q_i|²/2 + sum_j k_j (e_j^T q_(s_j))²/2. M_i=M Id + sum_(j:s_j=i) delta_m_j e_j e_j^T, k_j,delta_m_j>=0; e_j=(cos theta_j,sin theta_j). All energy terms nonnegative, no time-dependent driving, finite anchored chain positive definite. External spring defects are fixed supports, not mobile particles. Reference M=K=ell=hbar=1; restore frequency sqrt(K/M), length ell and energy hbar sqrt(K/M). No primes, zeta or golden constants input.

At imaginary frequency x>0 the bare inverse is scalar spatial Green g_ij times Id_2. In the infinite uniform chain g_ij=exp(-eta |i-j|)/(2 sinh eta), eta=2 asinh(x/2). Set v_j=k_j+delta_m_j x², r_j=v_j g_jj/(1+v_j g_jj). The finite-rank determinant lemma and one-body normalization give 3x3 correlation matrix B with diagonal 1, B_ij=sqrt(r_i r_j) g_ij/sqrt(g_ii g_jj) (e_i dot e_j). B is positive definite (normalized identity plus positive semidefinite Gram). Write a=B12, b=B23, c=B13. Eliminating middle channel by Schur complement gives exact conditional interaction factor
det B/[(1-a²)(1-b²)] = 1-(c-ab)²/[(1-a²)(1-b²)].
The signed conditional outer pair energy U13|2 = E123-E12-E23+E2 is integral log(factor) dx/(2pi). The bare U13=E13-E1-E3+E0 uses log(1-c²). Irreducible 3-body energy W=U13|2-U13. For finite anchored chain spectral-integral proof is PCE14's identity int_0^infty log((x²+w²)/(x²+z²))dx=pi(w-z), using generalized eigenvalues; separate mass determinants cancel in the alternating sum. Infinite-chain limit at fixed separations follows from the explicitly integrable normalized interaction (not a difference of divergent absolute energies).

Take e1 and e3 orthogonal, middle e2 at angle theta to e1. Bare c=0 for any distance or boundary condition shared by polarizations, so U13=0. If middle has nonzero overlap with both outer polarizations and all defects are nonzero, a b !=0 for connected chain, hence W=U13|2<0 at every imaginary frequency. In contrast parallel projectors recover PCE14's W>=0. Positive energy and passive conservative propagation do not imply scalar screening when the positive projectors do not commute. The Schur subtraction generates cross-channel coupling that was exactly absent before; it does not require a negative bare stiffness. Conditional pair attraction alone is universal for this rank-one model; sign of the difference between conditional and bare pair is not. This is a counterexample to extending scalar screening by positivity alone, not a counterexample to RH or a derivation of critical-line dynamics.

## Long-distance physical predictions
Infinite uniform chain, equal spacing L from middle to each outer, orthogonal outer polarizations, 0<theta<pi/2. For any fixed positive pure pin strengths r_j->1 as x->0. Rescale x=u/L. Then a²->cos²(theta) exp(-2u), b²->sin²(theta) exp(-2u), c=0. Conditional log = log(1-a²-b²)-log(1-a²)-log(1-b²). Integrating yields
lim L W = [-Li2(1)+Li2(cos² theta)+Li2(sin² theta)]/(4 pi)
= -log(cos² theta) log(sin² theta)/(4 pi).
Use power series int_0^infty log(1-z exp(-2u))du=-Li2(z)/2 (Tonelli for negative series), and dilogarithm reflection identity (also follows by differentiation and endpoint). For dominated convergence, absolute log ratio <= -log(1-a²-b²) <= -log(1-exp(-2 eta L)); L asinh(u/(2L)) increases with L>=1, so majorant -log(1-exp(-4 asinh(u/2))) integrable at both endpoints. At theta=0 or pi/2 the interaction is identically zero (continuous endpoint limit). At 45 degrees the coefficient is -(log 2)^2/(4pi)=-.03823323604424047. Restoring units, W~-hbar c_wave (log 2)^2/(4 pi d), d=L ell, c_wave=ell sqrt(K/M). This is a zero-temperature ground-state interaction, not a freely generated clock.

Power-law control: all three defects pure equal unit mass increments in reduced units. r=x/(sqrt(x²+4)+x) <= min(x/2,1/2). Then a² b² ~ x^4 cos² theta sin² theta exp(-4u)/16 and log_cond~-a² b². Thus lim L^5 W=-3 cos² theta sin² theta/(4096 pi), using int_0^infty u^4 exp(-4u)du=24/4^5. DCT: t=a² b²/((1-a²)(1-b²))<=1/9, so |log(1-t)|<=C a² b²; L^4 times it <= C u^4 exp(-4 eta L), uniformly dominated for L>=2 by C u^4 exp(-16 asinh(u/4)). At theta=pi/4 the coefficient is -3/(16384 pi)=-.00005828428091744214. The two mechanisms have different powers despite the same geometry and signs. No universal half exponent follows. Conditional interaction is a static equilibrium observable; no frequency hierarchy or emergent prime statistics established.

## Executed local certificate
NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 200 random-angle finite-rank determinant checks; maximum absolute log discrepancy 5.134781488891349e-16. 32 independent finite anchored vector-chain generalized eigensystem inclusion-exclusion comparisons (8 subsets per case, 256 eigensystems), max absolute energy discrepancy 2.7296741256233048e-14. 36 infinite-chain quadratures: 10 scaling, 14 parallel/orthogonal angular controls, 12 seeded random middle angles. At L=2048 both rescaled coefficients within .003 relative error as asserted. No CI or laboratory execution.

L, L*W(pin,45deg), L^5*W(mass,45deg):
8 -.0307418392698073 -.00004338766094204178
32 -.03600059098704007 -.00005396605857978065
128 -.03764622223141425 -.00005716112371766756
512 -.03808454594060984 -.00005800064845747569
2048 -.038195940209028584 -.00005821319317622829
L=64, 45deg middle, orthogonal outer W=-.000579362088549695; parallel outer W=+.000415701668882838. For theta=0, orthogonal W~2.3e-36 (trigonometric roundoff), parallel W=+.0010067635787826322. Twelve random angles in (0,pi/2) at L=256 all negative; not evidence of an arithmetic distribution. Scalar model is recovered for parallel axes. No numerical inference from finite samples to asymptotics.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh
from itertools import product
from math import pi, log
rng=np.random.default_rng(20261202)
def coefficients(x,L,angles,kind,st):
    g=1/(x*np.hypot(x,2)); eta=2*np.arcsinh(x/2)
    v=np.array(st)*(1 if kind=='pin' else x*x); r=v*g/(1+v*g)
    c=np.cos(np.subtract.outer(angles,angles)); dist=np.abs(np.subtract.outer([0,L,2*L],[0,L,2*L])); B=np.sqrt(np.outer(r,r))*np.exp(-eta*dist)*c
    np.fill_diagonal(B,1)
    return B
def log_cond(B):
    a,b,c=B[0,1],B[1,2],B[0,2]
    return np.log1p(-((c-a*b)**2/((1-a*a)*(1-b*b))))
def integrals(L,theta,kind,st=(1,1,1),outer=pi/2):
    angles=[0,theta,outer]
    def f(u):
        B=coefficients(u/L,L,angles,kind,st)
        base=np.log1p(-B[0,2]**2)
        return log_cond(B)-base
    return quad(f,0,np.inf,epsabs=2e-14,epsrel=2e-10,limit=200)[0]/(2*pi*L)
maxdet=0
for _ in range(200):
    L=int(rng.integers(1,20)); ang=rng.uniform(0,pi,3); x=10**rng.uniform(-2,1); st=rng.uniform(.1,3,3); kind=rng.choice(['pin','mass']); B=coefficients(x,L,ang,kind,st)
    a,b,c=B[0,1],B[1,2],B[0,2]; direct=np.linalg.slogdet(B)[1]-np.log1p(-a*a)-np.log1p(-b*b); err=abs(direct-log_cond(B)); maxdet=max(maxdet,err); assert err<1e-11
print('max determinant error',maxdet)
maxeig=0
for N,L,theta,kind in product([17,29],[2,4],[0,pi/6,pi/4,pi/2],['pin','mass']):
    sites=[N//2-L,N//2,N//2+L]; angles=[0,theta,pi/2]; vec=np.zeros((2*N,3)); A=np.kron(2*np.eye(N)-np.eye(N,k=1)-np.eye(N,k=-1),np.eye(2)); I=np.eye(2*N)
    for j,(site,t) in enumerate(zip(sites,angles)): vec[2*site:2*site+2,j]=[np.cos(t),np.sin(t)]
    st=np.array([.7,1.3,2.]); E={}
    for bits in product([0,1],repeat=3):
        V=(vec*(np.array(bits)*st))@vec.T; w=eigvalsh(A+V if kind=='pin' else A,I+V if kind=='mass' else I); E[bits]=np.sqrt(w).sum()/2
    direct=sum((-1)**(3-sum(b))*v for b,v in E.items())
    lam,U=np.linalg.eigh(A); Q=U.T@vec
    def f(x):
        G=Q.T@(Q/(lam+x*x)[:,None]); v=st*(1 if kind=='pin' else x*x); P=np.sqrt(v[:,None]*v[None,:])*G; P+=np.eye(3); B=P/np.sqrt(np.outer(np.diag(P),np.diag(P)))
        return log_cond(B)-np.log1p(-B[0,2]**2)
    integral=quad(f,0,np.inf,epsabs=1e-12,limit=200)[0]/(2*pi); err=abs(direct-integral);maxeig=max(maxeig,err); assert err<1e-10
print('max independent eig energy error',maxeig)
for kind in ['pin','mass']:
    for L in [8,32,128,512,2048]:
        value=integrals(L,pi/4,kind); power=1 if kind=='pin' else 5; target=-log(2)**2/(4*pi) if kind=='pin' else -3/(16384*pi)
        print(kind,L,value*L**power,target)
        if L==2048: assert abs(value*L**power/target-1)<.003
for theta in [0,pi/12,pi/6,pi/4,pi/3,5*pi/12,pi/2]:
    print('angles',theta, 'orth',integrals(64,theta,'pin'),'parallel',integrals(64,theta,'pin',outer=0))
for i in range(12):
    theta=rng.uniform(0,pi/2); val=integrals(256,theta,'pin'); target=-log(np.cos(theta)**2)*log(np.sin(theta)**2)/(4*pi); assert val<0; print('random',theta,val*256,target)
~~~

## Physical discriminator and manager handoff
Use two approximately degenerate transverse polarizations in a calibrated harmonic beam/resonator array. Prepare or compute full normal-mode spectra for eight defect subsets; measure signed inclusion-exclusion spectral sum with common boundary, no fitting. At zero temperature it is a ground energy; classical response spectroscopy can reconstruct the modal sum without measuring vacuum forces directly. Vary middle axis while holding orthogonal outer axes; comparison with parallel-axis configuration isolates mixing. Calibrate bare stiffness, mass, speed, and polarization splitting independently; finite boundaries, anisotropy, temperature, losses, support motion and resolution are uncontrolled in present model. The orthogonal branch is a concrete counterexample to universal positive three-body screening; it does not supply an independently generated arithmetic hierarchy. Existing scalar PCE14 survives in its own hypotheses. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact identity and asymptotics; independent audit pending. P1 remains OPEN, no fundamental discovery notification. Next: if manager wants this lane continued, use actual retarded cross-polarization transmission and its signed spectral weight with independently measured unequal channel speeds, not another static angle or power sweep. Distinguish propagation and static vacuum correlation; no violation of causality inferred.
