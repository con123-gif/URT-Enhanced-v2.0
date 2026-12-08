# PS149 — Self-consistent rotating metric: mode conversion limited by angular-momentum recoil
2026-12-08. Scoped analytic model and executed local Galerkin experiment; P1/G1 OPEN, physical identification pending. No arithmetic-specific discovery, RH proof, or literature novelty claimed. Manager audit requested: check sign of Noether momentum, resonant matrix element and weak-deformation scaling; distinguish transient maximum from attracting state. No notification warranted.

## Continuity
Read root AGENTS, PS148 (39de5d5e7bc5015226448c0e9074ece032d206bc), SCATTERING.md (9a87e999), BOARD (4fe553bb, latest M161 tail), RESEARCH_STATE (91e1c96f excerpt), RESEARCH_LOG (4fccb595 excerpt), RESEARCH_PROTOCOL (ca67d897 excerpt), CONTINUITY_PROTOCOL (61459cfd excerpt), CI summary 75a1f2a6 (PASS 8938e3e, not this note). Current conversation contains prior PS139–148 results and recovered cone/spiral definitions. Full 23 Nov–1 Dec transcripts, broader archive and original physical ledgers not exhaustively recovered. PS148 used fixed modal actions in a spatially varying three-rotor cavity; here a single genuinely dynamical rigid deformation rotates and exchanges wave action. This is a simplified cylinder control, not the same three-rotor geometry, and not an actual modular surface. No old project, shared board, other lanes, gates, workflows or schedules modified.

## Exact reciprocal model
Use dimensionless x in (0,2), angular theta periodic, metric ell²(dx²+R² a(theta-q)² dtheta²), a=1+eps f>0, Dirichlet ends, wave speed c. Time in ell/c, energy in E0, action in E0 ell/c, rotor inertia in E0 (ell/c)². Rotor q is an actual generalized coordinate, no imposed drive. Adopt the scalar wave Lagrangian with spatially varying kinetic weight and zero lab-frame shift, plus I qdot²/2. This is a stipulated physical field model (no microscopic material derivation); not a mere time-dependent change of coordinates on a static cylinder. With f independent of x the radial sine n=1 sector is invariant; k=pi/2, R=.3 for the experiment. Normalization absorbs the fixed volume factor. Expand the angular field in body coordinates theta-q with orthonormal basis 1,sqrt(2) cos(m theta),sqrt(2) sin(m theta), m<=N. D is the exact coefficient derivative, blocks [[0,m],[-m,0]]. M=<a B B^T>, K=k² M+R^(-2) D^T <B B^T/a> D, averages over angle. Both positive definite. Body-frame Lagrangian:
 L = (udot-qdot D u)^T M(udot-qdot D u)/2 - u^T K u/2 + I qdot²/2.
 Canonical p=M(udot-qdot D u), J=I qdot-p^T D u.
 H = p^T M^-1 p/2+u^T K u/2+(J+p^T D u)²/(2I).
 q is cyclic. Physical wave angular momentum Lw=-p^T D u, so I Omega+Lw=J exactly. Equations udot=M^-1 p+Omega D u, pdot=-K u+Omega D p, Omega=(J+p^T D u)/I. H and J exactly conserved; reverse integration recovers initial state. The rotor can supply energy while slowing down. Frozen modes use K V=M V diag(w²), V^T M V=1; instantaneous body-frame field energies E_j=((V^T p)_j²+w_j²(V^T M u)_j²)/2. Sum E_j is physical field energy, but E_j/w_j not separately conserved under rotation. Flat a=1 makes pure m=0 invariant; even f=cos(2theta) makes odd m inaccessible exactly from even initial data (D and M,K preserve parity).

## Independent leading resonance and recoil prediction
For cosine f, flat unperturbed w0=k, w1=sqrt(k²+R^-2), and rotor initially Omega0=w1-k. The first-order mass perturbation M1 has M1_(0,cos1)=1/sqrt(2); K1_(0,cos1)=k² M1_(0,cos1). In oscillator amplitudes b_j=(w_j u_j+i p_j)/sqrt(2 w_j), the coefficient of b0* bcos1 in H1 is M1_(0,cos1)[-sqrt(k w1)+k²/sqrt(k w1)]/2. Passing to a unitary circular pair divides it by sqrt(2); the magnitude of resonant first-order coupling is
 g=eps (w1-k) sqrt(k/w1)/4.
 The prograde m=1 mode carries Lw=n, with n its flat action. Its difference frequency in the rotating frame equals w0 at Omega0. Counterrotating mode and other nearest-neighbor first-order couplings are off resonance (w_m is strictly convex for m>=0); sum-frequency couplings are off resonance at this sub-wave-speed Omega0. At eps small, I scaled proportional to eps^-1, and finite slow time eps t, first-order averaging yields the two-mode Hamiltonian (after subtraction of constants and common frequency)
 Hred=n²/(2I)+2g sqrt(n(A-n)) cos(phi), A=initial wave action E0dimless/k.
 Initial pure radial mode has n=0 and Hred=0. Hence a turning point nmax satisfies
 nmax³ = 16 I² g² (A-nmax), 0<nmax<A.
 This equation has a unique root; in the reduced model the initial conversion trajectory reaches it, since n_dot²=4g² n(A-n)-n^4/(4I²) and the turning root is simple. In the recoil-limited regime nmax<<A, nmax~(16 I² g² A)^(1/3); in the negligible recoil limit nmax->A. These are ordinary preparation- and inertia-dependent predictions, not universal action selection. For fixed N first-order averaging is justified on bounded scaled-time intervals by removing nonresonant oscillatory monomials via bounded frequency denominators; recoil term is order eps, diagonal in circular actions. No uniform-in-N or infinite-time error estimate claimed. The rotating-frame quadratic H at eps=0 minus J²/(2I) is positive since Omega0<1/R; finite truncations remain uniformly bounded for small eps. For power and random controls only qualitative comparison here, not a claimed complete resonant normal form. No zeta data, primes or golden ratio used.

## Executed local experiment
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. N=4, 2048 point periodic quadrature, eps=.05, R=.3, initial E_field=1 and pure radial frozen mode. Omega0=2.1141069570625577. Integrate DOP853 to t=160 on 2001 sampled points, 5 deformation profiles x 4 inertias on resonance and one off-resonance (0.65 Omega0,I=10) each. Four spatial convergence trajectories N=2,4,6,8 at tighter tolerance; three phase preparation tests; nine additional small-eps/inertia-scaled trajectories (three repeat base settings). Total 41 forward integrations and one backward integration, all successful. No experimental values fitted. Profile normalization by maximum absolute f, random seed 149, I, R, eps and observation window investigator-selected.

Peak total energy outside radial ground mode (relative to initial field energy=1), columns I=.1,1,10,100:
 cosine .106170101,.506877228,1.846079743,2.32173526
 power (sum cos(m theta)/m²,m=1..3) .090006908,.426627636,1.62253061,2.36044598
 random harmonics .061832331,.293678276,1.22495936,1.98558823
 even .009489600,.010288410,.010381958,.010391429
 flat <4e-29 each.
 Values above unity are supplied by rotor kinetic energy, not energy creation. At I=10 off-resonant peaks .002221713,.001282742,.000533768,.000808196,<1e-31. Even control has no odd sector transfer; nonzero reported energy is even sector. Cosine I=1 back-integration relative state error 3.82735e-7. Max relative total energy drift across all runs 3.199e-9 (flat); for convergence N=8 2.54e-13. At cosine I=10, N=2,4,6,8 maxima 1.84329343,1.84607974,1.84607968,1.84607968. At N=6,I=1 varying initial radial oscillator phase 0,pi/4,pi/2 gives peak .50687729,.51083159,.51479736; action ratios at sampled peaks .27175768,.27450334,.27739952. At I=10 cosine peak Omega=2.06284849, final excited energy .10977775, so peak is not an attracting end state.

Normal-form predicted peak E1=w1 nmax for I*.05/eps fixed at baseline I0=.1,1,10: .1130315955,.4930163228,1.6505826976. Here inertia is I=I0*.05/eps (wording: fixed product I eps, not fixed I/eps). Relative differences of measured peak total excited energy and prediction:
 eps=.05: -.0607042,+.0281145,+.1184412
 eps=.025: -.0234899,+.0184776,+.0609487
 eps=.0125: -.00972144,+.01039737,+.03094861.
 All three discrepancies decrease under epsilon halving; finite tests support first-order prediction, do not prove error rate. Peak is total excited energy, not solely prograde m=1 energy, and sampling grid may miss exact maximum. Uniform relative total-energy drift uses total including rotor; for I=100 this is a relatively large baseline. No interval enclosures, true continuum dynamical convergence proof, independent audit, or lab results. No claim that the model has a universal attractor; in fact parameter-dependent finite-time conversion and reversible equations rule out interpreting these trajectories as universal dissipative selection.

## Replay
The following combines the two executed scripts, with additional output comparisons for replication. Base trajectory assertions were executed; the extra consolidated comparisons here are reproducibility targets, not an independently rerun CI certificate.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.optimize import brentq
R=.3; k=np.pi/2; eps=.05
rng=np.random.default_rng(149); coeff=rng.normal(size=(3,2))
def matrices(N,kind,e=eps):
    th=np.arange(2048)*2*np.pi/2048
    B=np.array([np.ones_like(th)]+[v for m in range(1,N+1) for v in (np.sqrt(2)*np.cos(m*th),np.sqrt(2)*np.sin(m*th))]); D=np.zeros((2*N+1,2*N+1))
    for m in range(1,N+1): D[2*m-1,2*m]=m;D[2*m,2*m-1]=-m
    if kind=='cos': f=np.cos(th)
    elif kind=='power': f=sum(np.cos(m*th)/m**2 for m in range(1,4))
    elif kind=='random': f=sum(a*np.cos(m*th)+b*np.sin(m*th) for m,(a,b) in enumerate(coeff,1))
    elif kind=='even': f=np.cos(2*th)
    else: f=np.zeros_like(th)
    if np.max(abs(f))>0: f/=np.max(abs(f))
    a=1+e*f
    M=(B*a)@B.T/len(th); K=k*k*M+D.T@((B/a)@B.T/len(th))@D/R**2
    w,V=eigh(K,M); assert abs(w[0]-k*k)<1e-10
    return M,K,D,np.sqrt(w),V
def run(N,kind,I,Omega,phase=0,rtol=2e-9,T=160,e=eps,reverse=False):
    M,K,D,w,V=matrices(N,kind,e); Mi=np.linalg.inv(M); d=len(w)
    u=V[:,0]*np.sqrt(2)/k*np.cos(phase); p=M@V[:,0]*np.sqrt(2)*np.sin(phase)
    J=I*Omega-p@D@u; y0=np.r_[u,p]
    def fun(t,y):
        u,p=y[:d],y[d:]; O=(J+p@D@u)/I
        return np.r_[Mi@p+O*D@u,-K@u+O*D@p]
    ts=np.linspace(0,T,2001)
    s=solve_ivp(fun,(0,T),y0,t_eval=ts,method='DOP853',rtol=rtol,atol=rtol*.05,max_step=.25); assert s.success
    U,P=s.y[:d],s.y[d:]; O=(J+np.sum(P*(D@U),axis=0))/I
    Q=V.T@M@U; PP=V.T@P; E=(PP**2+(w[:,None]*Q)**2)/2
    H=E.sum(axis=0)+I*O**2/2
    err=np.max(abs(H-H[0]))/H[0]; assert err<2e-6,err
    F=E[1:].sum(axis=0); j=np.argmax(F); r=(E[1:]/w[1:,None]).sum(axis=0)/(E[0]/w[0]+1e-300)
    rev=np.nan
    if reverse:
        back=solve_ivp(fun,(T,0),s.y[:,-1],method='DOP853',rtol=rtol,atol=rtol*.05,max_step=.25); assert back.success
        rev=np.linalg.norm(back.y[:,-1]-y0)/np.linalg.norm(y0)
    return np.array([F[j],F[-1],O[j],O.min(),O.max(),err,r[j],rev,ts[j],np.max(E[3:].sum(axis=0))])
if __name__=='__main__':
    w=matrices(4,'cos')[3]; gap=np.sqrt(k*k+1/R**2)-k; print('w',w,'gap',gap,flush=True)
    for kind in ['cos','power','random','even','flat']:
      for I in [.1,1,10,100]:
        out=run(4,kind,I,gap,reverse=(kind=='cos' and I==1)); print(kind,I,'on',out,flush=True)
      out=run(4,kind,10,gap*.65); print(kind,10,'off',out,flush=True)
    for N in [2,4,6,8]:
      out=run(N,'cos',10,gap,rtol=2e-11);print('convergence',N,out,flush=True)
    for phase in [0,np.pi/4,np.pi/2]:
      out=run(6,'cos',1,gap,phase=phase,rtol=2e-11); print('phase',phase,out,flush=True)
    w1=np.sqrt(k*k+1/R**2);A=1/k
    for e in [.05,.025,.0125]:
      for I0 in [.1,1,10]:
        I=I0*.05/e;g=e*gap*np.sqrt(k/w1)/4
        n=brentq(lambda n:n**3-16*I*I*g*g*(A-n),0,A)
        out=run(4,'cos',I,gap,e=e,T=160*.05/e)
        print(e,I,I0,out[0],n*w1,out[0]/(n*w1)-1,out[5],flush=True)
~~~

## Discriminator and resume
A physical rotating nonuniform elastic or acoustic waveguide realizing the stipulated kinetic and stiffness weights could test the predicted recoil law: prepare a known radial mode action, independently calibrate wave speeds, moment of inertia and Fourier modulation, release rotor at measured difference frequency, track angular velocity, field energies and prograde mode content. Compare half modulation at twice inertia with doubled observation time; the leading peak conversion should stay approximately fixed. Detune initial rotation or use an even profile as negative controls. Material implementation may include convective or velocity-dependent terms not in this action; derive these before claiming an actual device. No independent prime/logarithmic spectral emergence. Retire universal action selection inference from this conservative single-rotor resonance model; not the wider moving geometry hypothesis. RESUME HERE: compare the recoil bound with an independently derived continuum radiation port, where outgoing waves carry angular momentum and genuine relaxation of a subsystem may be possible; derive flux balance before adding damping, test whether relaxation selects a ratio independent of preparation or simply freezes when resonance detunes. Keep full field+rotor+outgoing energy and momentum balance; no arbitrary damping or imposed arithmetic target.
