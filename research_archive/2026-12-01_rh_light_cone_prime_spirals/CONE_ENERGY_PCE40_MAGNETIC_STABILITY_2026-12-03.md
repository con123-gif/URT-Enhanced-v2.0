# PCE40 — Gauss-leaf stability of autonomous magnetic circulation
2026-12-03. Scoped theorem / CLOSED INTERNALLY, PHYSICAL IDENTIFICATION PENDING. Preflight: root AGENTS, research state/log excerpts, research and continuity protocols, BOARD through P-M41 (rotor observable/exclusion assignment), CONE_ENERGY (PCE-HESSIAN), SCATTERING, LOG_TIME latest tails/topic headings; PCE39 full commit 9e3d6237896fc0b86c5818da2e33ff6ff9b16bdc. PCE-HESSIAN addresses fixed-magnitude tree/chord ground state; PCE39 constructs circulating stationary states but does not certify stability. This calculation concerns all local perturbations on a conserved Gauss leaf with fully adaptive elastic hopping and magnetic torque. Not a piston, vortex or static field scan. Historical auxiliary records and independent CI summary not exhaustively recovered. No claim of literature priority.

## Exact reduction and physical result
Use PCE39 one-particle ring, N>=5, unit-normalized wave, hbar=1, uniform elastic stiffness K>0, independent positive rotor inertia I_j and hopping mass M_j, loop energy kappa(1-cos F). Choose consistent units: time hbar/E0, energy E0, hopping in E0, phase dimensionless, rotor momentum in hbar, inertia in hbar^2/E0, stiffness in 1/E0 and hopping mass in hbar^2/E0^3. All following variables dimensionless. On open chart n_j>0 write psi_j=sqrt(n_j) exp(i alpha_j), b_j=theta_j+alpha_(j+1)-alpha_j. Fix the Gauss invariants G_j=n_j-P_j+P_(j-1)=n0=1/N. Thus n=n0+B P, B=Id-backward shift. The reduced Hamiltonian is
 H=-2 sum_j t_j sqrt(n_j n_(j+1)) cos b_j + sum_j [P_j^2/(2I_j)+p_j^2/(2M_j)+K t_j^2/2]+kappa(1-cos sum b_j).
The physical variables (b,P,t,p) are canonical pairs (b,P) and (t,p): dot b=P/I+B^T grad_n H_matter follows from dot alpha=-grad_n H_matter; dot P=-grad_b H; elastic Hamilton equations unchanged. This fixes the local gauge redundancy without omitting physical nonuniform modes. Chart valid near uniform branch. Total occupation is automatic; all Gauss charges are fixed, not an imposed uniform density during evolution.

Set k=2pi/N, beta=k+F/N, c=cos beta. PCE39 equilibrium b=beta, P=p=0, t=2 n0 c/K, F in (-pi/2,0) solving 4 cos(beta)sin(beta)/(N^2 K)+kappa sin F=0. Existence when kappa>2/(N^2 K), no uniqueness needed. Nonzero current J=4 n0^2 cos(beta)sin(beta)/K=-kappa sin F independent of all inertias. This is a prepared winding equilibrium, not a claim of spontaneous selection from arbitrary data.

Complete the exact elastic square: H=H_rel+(K/2)sum (t-2 sqrt(n_j n_(j+1)) cos b_j/K)^2+sum p_j²/(2M_j), where H_rel=-2/K sum n_j n_(j+1) cos² b_j+sum P_j²/(2I_j)+kappa(1-cos sum b_j).
Writing d=delta b, r=B delta P, the quadratic term of H_rel at equilibrium is
 sum delta P_j²/(2I_j) - 2 c²/K sum r_j r_(j+1)
 + 2 n0 sin(2beta)/K sum (r_j+r_(j+1)) d_j
 + 2 n0² cos(2beta)/K sum d_j² + kappa cos F/2 (sum d)^2.
This is one-half Hessian quadratic form. The remaining full Hessian adds the positive elastic and kinetic squares, so strict Hessian positivity equivalent to that of H_rel. If cos(2beta)<0, any nonzero zero-mean d with delta P=0 gives negative relaxed energy curvature; no mechanical or rotor inertia can make this branch a strict quadratic energy minimum. No general dynamical instability inference from indefinite energy.

For cos(2beta)>0 and equal I_j=I, diagonalize via ring Fourier q=2pi m/N. The d block is positive since cos F>0. For q=0 the P Schur coefficient in the quadratic energy is 1/(2I). For q!=0 elimination of d gives 1/(2I)-A(q), where
 A(q)=(2-2cos q)[(2c²/K)cos q + sin²(2beta)/(2K cos(2beta))*(2+2cos q)].
Derivation: r multiplier 1-exp(-iq); shift sum multiplier 1+exp(iq), squared modulus 2+2cos q. For N>=8 positive cos q exists and A_max>0. Consequently Icrit=1/(2 max A(q)) is an exact boundary for strict *quadratic energetic* stability. I<Icrit gives positive Hessian; I>Icrit gives negative direction; equality semidefinite and nonlinear conclusion not paid. For unequal I_j, max I_j<Icrit suffices by diagonal comparison, independent of M_j. Inertia changes electrical energy cost at fixed Gauss charge, despite unchanged stationary current. For N>=8 beta<pi/4 since F<0. For N=5,6 beta>pi/4 (N=6 strict from F>-pi/2), hence negative curvature; N=7 depends on F. Borderline cos(2beta)=0 not covered by strict positive formula.
Positive Hessian in this finite local chart implies nonlinear Lyapunov stability by conservation of H and a sufficiently small compact neighborhood contained in n>0: energy difference bounds squared distance there. This is relative/gauge-invariant stability on the fixed Gauss leaf, not attraction, global stability or perturbation of the prescribed charges. Negative curvature alone does not show exponential growth. Indeed the executed checks find imaginary linear spectra with indefinite Hessians at 1.1 Icrit. Gyroscopic cross terms must not be dropped.

Physical discriminator: prepare a calibrated one-particle wave with nonzero winding, with autonomous hopping and gauge variables and a passive loop magnetic energy. Hold K and kappa fixed while varying finite inertia; measure stationary current, perturb gauge-invariant local phases and densities on the same Gauss leaf, and measure quadratic energy curvature plus growth rates separately. For N>=8 sufficient small inertia gives a stable nonzero circulation without externally fixed flux, with the threshold above; varying M_j cannot change the energetic boundary. Generic power-law and random inertia controls retain the small-inertia conclusion. The result distinguishes field torque support from free-rotor net current exclusion, not arithmetic frequencies or RH neutrality. Laboratory realization, noise, quantum link quantization, general Gauss backgrounds and continuum effects untested. No fundamental arithmetic-specific law.

## Executed certificate
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 75 equilibrium Hessian finite-difference/eigensystem comparisons including seven sizes, uniform, sqrt(j) generic power-law and random inertia, independent random positive hopping masses. Maximum scaled Hessian discrepancy 1.9259309558936984e-10; maximum uniform Schur minimum discrepancy 4.366285111245816e-12. All assertions passed. 18 full reduced nonlinear Hamiltonian trajectories (N=8,10,14, each inertia control at .3 and 4 times Icrit); maximum sampled absolute energy drift 1.6209256159527285e-14. Uniform Icrit for N=8,10,14,20 respectively .004888413977936375,.08809218373117633,.20736933878395028,.3239815333583766 (K=1,kappa=.4). At 1.1 times Icrit every tested uniform positive-cos branch was energetically indefinite but linearly neutral to numerical precision; at 4 times Icrit N=8,14,20 uniform exhibited positive growth, N=10 did not in this sample. Not an analytic spectral threshold. Uniform N=8 near-ground trajectory at .3 Icrit showed transient norm amplification ~149, still within small absolute perturbation (initial 1e-6); stability does not imply monotone Euclidean norm. Numerical trajectories finite, no independent replay or laboratory validation. Parameters, sizes, perturbations and seeds investigator-selected without fitting. No failures in executed certificate.

### Reproduction (executed)
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
rng=np.random.default_rng(401203)

def model(N,I,M,K=1.,kap=.4):
 k=2*np.pi/N; n0=1/N
 F=brentq(lambda F: 4*np.cos(k+F/N)*np.sin(k+F/N)/(N*N*K)+kap*np.sin(F),-np.pi/2,0)
 beta=k+F/N;c=np.cos(beta);s=np.sin(beta);t0=2*n0*c/K
 y0=np.r_[np.full(N,beta),np.zeros(N),np.full(N,t0),np.zeros(N)]
 B=np.eye(N)-np.roll(np.eye(N),1,axis=0); R=np.roll(np.eye(N),-1,axis=0); eye=np.eye(N)
 J=np.block([[0*eye,eye,0*eye,0*eye],[-eye,0*eye,0*eye,0*eye],[0*eye,0*eye,0*eye,eye],[0*eye,0*eye,-eye,0*eye]])
 def grad(y):
  b,P,t,p=y.reshape(4,N);n=n0+B@P;nn=R@n;z=np.sqrt(n*nn);v=t*np.cos(b)
  w=-v*np.sqrt(nn/n)-R.T@(v*np.sqrt(n/nn))
  return np.r_[2*t*z*np.sin(b)+kap*np.sin(b.sum()),P/I+B.T@w,K*t-2*z*np.cos(b),p/M]
 def energy(y):
  b,P,t,p=y.reshape(4,N);n=n0+B@P
  return -2*np.dot(t*np.cos(b),np.sqrt(n*(R@n)))+np.sum(P*P/(2*I)+K*t*t/2+p*p/(2*M))+kap*(1-np.cos(b.sum()))
 Hbb=4*n0*n0*np.cos(2*beta)/K*eye+kap*np.cos(F)*np.ones((N,N))
 HbP=2*n0*np.sin(2*beta)/K*(eye+R)@B
 HPP=np.diag(1/I)-2*c*c/K*B.T@(R+R.T)@B
 Hr=np.block([[Hbb,HbP],[HbP.T,HPP]])
 L=np.c_[-2*n0*s/K*eye,c/K*(eye+R)@B]
 H=np.zeros((4*N,4*N)); H[:2*N,:2*N]=Hr+K*L.T@L;H[:2*N,2*N:3*N]=-K*L.T;H[2*N:3*N,:2*N]=-K*L;H[2*N:3*N,2*N:3*N]=K*eye;H[3*N:,3*N:]=np.diag(1/M)
 q=2*np.pi*np.arange(1,N)/N;D=2-2*np.cos(q)
 A=D*(2*c*c/K*np.cos(q)+np.sin(2*beta)**2/(2*K*np.cos(2*beta))*(2+2*np.cos(q)))
 ic=1/(2*A.max()) if np.cos(2*beta)>0 else np.nan
 return y0,grad,energy,J,H,Hr,ic,F

maxfd=0.; maxschur=0.; rows=[]
for N in [5,6,7,8,10,14,20]:
 for kind in ['uniform','power','random']:
  I0={'uniform':np.ones(N),'power':np.arange(1,N+1.)**.5,'random':rng.uniform(.5,2,N)}[kind];I0=I0/I0.max();M=rng.uniform(.7,1.5,N)
  *_,ic,F=model(N,I0,M)
  for scale in ([.25,1.,4.] if not np.isfinite(ic) else [.3*ic,.9*ic,1.1*ic,4*ic]):
   I=scale*I0;y,g,E,J,H,Hr,ic,F=model(N,I,M)
   assert np.max(abs(g(y)))<1e-12
   d=1e-6; fd=np.column_stack([(g(y+d*v)-g(y-d*v))/(2*d) for v in np.eye(len(y))]);err=np.max(abs(fd-H))/max(1,np.max(abs(H)));maxfd=max(maxfd,err);assert err<2e-8
   mine=np.linalg.eigvalsh(H)[0];growth=max(eigvals(J@H).real)
   if np.isfinite(ic):
    if scale<ic:assert mine>0 and growth<1e-8
    if kind=='uniform' and scale>ic:assert mine<0
    if kind=='uniform':
     N2=2*N;bb=Hr[:N,:N];bp=Hr[:N,N:N2];pp=Hr[N:N2,N:N2];S=pp-bp.T@np.linalg.solve(bb,bp)
     pred=min(1/scale,1/scale-1/ic);err=abs(np.linalg.eigvalsh(S)[0]-pred);maxschur=max(maxschur,err);assert err<1e-9
   rows.append((N,kind,scale,ic,mine,growth))
print('rows',len(rows),'maxfd',maxfd,'maxschur',maxschur)
for r in rows:
 if r[1]=='uniform':print(r)
out=[]
for N in [8,10,14]:
 for kind in ['uniform','power','random']:
  I0={'uniform':np.ones(N),'power':np.arange(1,N+1.)**.5,'random':rng.uniform(.5,2,N)}[kind];I0/=I0.max();M=rng.uniform(.7,1.5,N)
  *_,ic,F=model(N,I0,M)
  for scale in [.3*ic,4*ic]:
   y,g,E,J,H,Hr,ic,F=model(N,scale*I0,M);w,v=np.linalg.eig(J@H);ix=np.argmax(w.real);growth=w[ix].real
   if growth>1e-5:
    vec=v[:,ix];vec=vec*np.exp(-1j*np.angle(vec[np.argmax(abs(vec))]));vec=vec.real;T=min(100,4/growth)
   else:vec=rng.normal(size=len(y));T=50
   vec/=np.linalg.norm(vec);eps=1e-6;z=y+eps*vec
   sol=solve_ivp(lambda t,x:J@g(x),(0,T),z,t_eval=np.linspace(0,T,501),method='DOP853',rtol=2e-11,atol=2e-13);assert sol.success
   err=max(abs(E(x)-E(z)) for x in sol.y.T);amp=np.linalg.norm(sol.y-y[:,None],axis=0);assert err<1e-9
   if growth>1e-5 and abs(w[ix].imag)<1e-8:assert abs(np.log(amp[-1]/eps)/T-growth)<.01*growth
   out.append((N,kind,scale/ic,growth,T,amp[-1]/eps,amp.max()/eps,err))
print('dynamics',len(out),'max energy drift',max(x[-1] for x in out));print(*out,sep='\n')
~~~

RESUME HERE: manager handoff PCE40 establishes stable current on prepared winding branch in a sufficient small-inertia range, and exact uniform energetic threshold (not spectral threshold). No arithmetic-specific physical discovery, no routine notification. Next distinct question: derive inertia-independent response sum rule on the *nonzero circulation* branch or a rigorous exclusion of protected logarithmic frequencies, with independently measured current and energy; do not repeat the ground-state or clamped frequency sweeps. P1/G1 OPEN. No old research, protected workflows, gates, board or schedules modified.
