# P-A2 / A7 — local cubic dynamics destroys exact prime-exponent charges
2026-12-01. Independent audit lane; manager handoff, P1 remains open. AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD.md P-M2 blob 0c6a06e0ce52d043476fe82101604c65c40ab082, AUDIT.md P-A1 blob 65292abe924229068d3f3e5752d6d8b343fde88f, LOG_TIME.md L11/L12 blob aa7c77ffd1ddcb6224ae408da37997b9e057b692, SPIRAL_PHYSICS_LOCAL_OVERLAP_2026-12-01.md blob 9e846cc659aee9c87f658492aa91d6fa0377d1ad read. Prior raw experiment receipts not rerun; no old research, physical gates, workflow or peer files edited.

## Audit and physical prediction
P-M2's phase-volume asymptotic is a mean counting law only. The peer overlap experiment correctly distinguishes bare, ground and favorable Weyl reference, which is not a freely removable energy shift for a number-changing Hamiltonian. L11 exact charge conservation holds for the restricted resonant normal form, not the full local nonlinear field. L12's homogeneous momentum obstruction is valid. One correction to L56: sinc^2 is not globally monotone in absolute detuning. At tau*nu0=2pi/log(6/5) the sinc at the minimum gap is zero but the (2,4,6) channel has detuning log(4/3), whose ratio to log(6/5) is not an integer (prime 5 valuation). Replace the first inequality by sinc^2(actual detuning*tau/2)<=4/(tau^2*actual detuning^2)<=4/(tau^2*nu0^2*log(6/5)^2). The final envelope and numerical bound stand.

NEW scoped exact no-go (does not duplicate the peer's incoming factor-triad overlap ranking). Take a real normalized eigenbasis u_j of a one-dimensional connected Dirichlet trap, u_1>0 in the interior (ground state), finite Galerkin N>=2, psi=sum a_j u_j. Time in hbar/E0 units, amplitudes in a fixed action normalization, all coefficients dimensionless. Local autonomous Hamiltonian
H=sum E_j |a_j|^2 + g int(psi^2 conj(psi)+conj(psi)^2 psi) dx + lambda int |psi|^4 dx,
g real nonzero, lambda>0. The quartic stabilizes the finite-dimensional model; H is conserved by i dot a=partial H/partial conj(a). For real q define Q_q=sum q_j |a_j|^2. If it is conserved for every initial condition, then invariance under its diagonal phase rotation is necessary and sufficient. Cubic and quartic homogeneous degrees cannot cancel in this polynomial identity. The monomial a_1^2 conj(a_1) has coefficient g C_111, where C_ijk=int u_i u_j u_k; C_111>0, forcing q_1=0. For every n>1 the monomial a_n^2 conj(a_1) has coefficient g C_1nn, strictly positive in magnitude because u_1>0 and int u_n^2=1. Consequently 2q_n-q_1=0 and q_n=0. Thus the exact diagonal quadratic charge space is trivial for this full local cubic interaction, regardless of whether its *free* frequencies are log n, harmonic, or random. The same proof works for a fixed sign strictly positive spatial susceptibility (integrable overlaps). No claim about all integrals or conserved energy. No need for uniform coupling assumptions, frequency asymptotics or zeta data.

A direct phase-cycling observable separates cubic charge leakage from quartic leakage. Prepare only ground and mode n with a_1=A exp(i theta1), a_n=B exp(i thetan). At t=0 measure dQ/dt and extract the sine coefficient at phase 2thetan-theta1:
F_n = 2 average_{theta1,thetan} [dot Q sin(2thetan-theta1)]
    = -2 g C_1nn (2q_n-q_1) A B^2.
This follows from dot Q=2 Im sum q_j conj(a_j) partial H/partial conj(a_j); all other cubic monomials have different phase harmonics; quartic is globally U(1)-invariant (total phase harmonic zero), quadratic term contributes zero. Eight equally spaced phases per mode integrate all relevant harmonics exactly. For a prime p=n, q_j=v_p(j), q_1=0, q_n=1, the coefficient is -4g C_1nn A B^2, nonzero even if all log frequencies were exact. This is a direct measurable initial-time violation of the exact prime charges rather than an inference from eigenvalue density. Measuring only long-time resonant scattering can conceal it. If a material realizes this scalar susceptibility and normalization, phase cycling with calibrated g and overlaps predicts the coefficient with no fitted zeta parameters. A number-conserving quartic-only control has zero at this harmonic, not necessarily zero charge leakage in every harmonic or at later times. The result does NOT exclude approximate resonant charges in a weak-coupling limit, separate pump/signal fields, spatial symmetry excluding the ground mode, sign-changing engineered susceptibility, or nonlocal vertex. It does not prove or disprove RH as a physical law.

## Executed independent simulation
Python NumPy 2.3.5 SciPy 1.17.0, local container: OPENBLAS_NUM_THREADS=1 python /tmp/audit_local_charges.py, exit 0. N=8, g=lambda=.05, A=B=1/sqrt(2), M=8 phases each. PM2 softened log trap, generic harmonic trap and fixed-seed smooth random perturbation to log trap; no arithmetic in potential, tensor or RHS. Prime valuations only used for diagnostic. Discretized eigenvectors normalized Euclidean, overlaps rescaled by h^(-1/2) and h^(-1); finite domain L=80. Log h=.05,.025,.0125 and controls h=.025. All phase coefficients negative; maximum phase coefficient error relative to analytic Galerkin formula 1.36e-16 over five models, quartic-only null <1.19e-17. Eigenvector orthonormality <1e-10 asserted. Log finest C_1nn for n=2..8 = [.25842750,.13561903,.09070546,.06754647,.05345606,.04402620,.03729966]; corresponding measured phase coefficients [-.01827358,-.00958971,-.00641384,-.00477626,-.00377991,-.00311312,-.00263748]. For mode 3, coarse/medium/fine coefficient -.00959572/-.00959091/-.00958971. Harmonic control mode 3 -.02360264, random control -.01015743. No prime-specific enhancement.

Actual nonlinear DOP853 evolution from ground plus mode 3, phase pi/4, over t=0..1: finest log dot Q_3=-.0222069079767, finite difference at 1e-5=-.0222068178901, max saved excursion .00210766555; full H maximum absolute drift 1.055e-11 at rtol=1e-10. Coarse and medium excursions .00210822152,.00210777661. Harmonic excursion .00312921455, H drift 5.09e-12; random excursion .00225468982, H drift 6.15e-12. Tighter tolerance leaves excursions unchanged at displayed precision; saved times are 0,1e-5,.01,.1,1, not global bounds. Five-model two-tolerance run all assertions pass. Grid convergence evidence only, not rigorous continuum error enclosure or lab result.

Reproduce (same script executed, output precision as above):
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
from scipy import __version__ as spver
N=8; g=.05; lam=.05; A=1/np.sqrt(2); M=8

def basis(h,L,kind):
 x=np.arange(1,round(L/h))*h
 if kind=='log': v=.5*np.log1p(x*x)
 elif kind=='harmonic': v=.5*x*x
 else:
  rng=np.random.default_rng(20261201)
  v=.5*np.log1p(x*x)+.15*sum(a*np.cos(k*x/3+b) for k,(a,b) in enumerate(zip(rng.uniform(.2,1,4),rng.uniform(0,2*np.pi,4)),1))
 e,U=eigh_tridiagonal(1/h**2+v,np.full(len(x)-1,-.5/h**2),select='i',select_range=(0,N-1))
 if U[:,0].sum()<0: U[:,0]*=-1
 assert np.max(abs(U.T@U-np.eye(N)))<1e-10
 C=np.einsum('xi,xj,xk->ijk',U,U,U,optimize=True)/np.sqrt(h)
 D=np.einsum('xi,xj,xk,xl->ijkl',U,U,U,U,optimize=True)/h
 return e,C,D

def run(h,L,kind):
 e,C,D=basis(h,L,kind)
 def grad(a,cubic=True,quartic=True):
  v=e*a
  if cubic: v=v+g*(np.einsum('ijk,j,k->i',C,a,a)+2*np.einsum('ijk,j,k->i',C,a,a.conj()))
  if quartic: v=v+2*lam*np.einsum('ijkl,j,k,l->i',D,a,a,a.conj())
  return v
 def energy(a):
  return np.dot(e,abs(a)**2)+2*g*np.real(np.einsum('ijk,i,j,k',C,a.conj(),a,a))+lam*np.real(np.einsum('ijkl,i,j,k,l',D,a,a,a.conj(),a.conj()))
 coeffs=[]; null=[]; errs=[]
 for n in range(1,N):
  p=n+1; q=np.zeros(N)
  if all(p%d for d in range(2,int(p**.5)+1)):
   for j in range(1,N):
    z=j+1
    while z%p==0:q[j]+=1;z//=p
  else:q[n]=1
  s=0.; s0=0.
  for k in range(M):
   for l in range(M):
    th1=2*np.pi*k/M; thn=2*np.pi*l/M; a=np.zeros(N,complex); a[0]=A*np.exp(1j*th1);a[n]=A*np.exp(1j*thn)
    weight=np.sin(2*thn-th1)
    s+=2*np.imag(np.dot(q*a.conj(),grad(a)))*weight
    s0+=2*np.imag(np.dot(q*a.conj(),grad(a,cubic=False)))*weight
  coeff=2*s/M**2; expect=-4*g*C[0,n,n]*A**3
  coeffs.append(coeff);null.append(2*s0/M**2);errs.append(abs(coeff-expect))
 assert max(errs)<1e-12 and max(abs(np.array(null)))<1e-12 and max(coeffs)<0
 print(kind,h,L,'E1',round(e[0],8),'C1nn',np.round(C[0,np.arange(1,N),np.arange(1,N)],8),'harmonic',np.round(coeffs,8),'max error',max(errs),'quartic-only null',max(abs(np.array(null))))
 n=2;q=np.array([0,0,1,0,0,1,0,0]); a0=np.zeros(N,complex);a0[0]=A;a0[n]=A*np.exp(1j*np.pi/4)
 deriv=2*np.imag(np.dot(q*a0.conj(),grad(a0)))
 for tol in [1e-8,1e-10]:
  times=np.array([0,1e-5,.01,.1,1.]);sol=solve_ivp(lambda t,a:-1j*grad(a),(0,1),a0,t_eval=times,method='DOP853',rtol=tol,atol=tol/100);assert sol.success
  Q=q@abs(sol.y)**2; energies=np.array([energy(a) for a in sol.y.T]);err=max(abs(energies-energies[0]));fd=(Q[1]-Q[0])/times[1]
  assert abs(fd-deriv)<1e-4 and err<1e-7
  print('dyn',kind,h,tol,'dQ',deriv,'fd',fd,'Q excursion',max(abs(Q-Q[0])),'H drift',err)
print('versions',np.__version__,spver)
for h in [.05,.025,.0125]:run(h,80,'log')
for kind in ['harmonic','random']:run(.025,80,kind)
```

## Verdict / manager handoff
AGREE exact L11 resonant-normal-form invariants, DISAGREE full local scalar cubic exact prime charges; PARTIAL physical hypothesis. The no-go and phase-cycle result sharpen the PM2 and peer local-overlap failures to a general selection-rule obstruction for this class. Not a broad falsification or new empirical physical discovery; no notification recommended pending manager significance audit. No CI/native/lab receipt asserted. RESUME HERE: if a candidate with independent extra field or ground-excluding symmetry is supplied, classify its actual local coupling tensor's diagonal charge space, and establish a quantitative weak-coupling normal-form error before treating approximate prime charges as physical. Do not repeat imposed multiplication-graph simulations.