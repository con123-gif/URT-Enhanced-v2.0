# P-G84 — Balanced compact waves can be transversely unstable even with outgoing leads
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation and local numerical checks. No notification: a model-specific parametric instability, not a new fundamental law or broad falsification. P1/G1 remain open.

Continuity: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, prior CI summary a3f7c612 (not a verdict on this work), PRIME_GEOMETRY c633efb8, BOARD 21130935 tail M84, exact PG83 commit e3a2eaeee99ce29e1ad8a584e1188bb33daaa1fd read. PG83 established exact compact periodic motion under balanced opposing stiffness slopes, not transverse stability. Recovered conversation summaries also identify PG60 radiating reciprocal interface and earlier moving wave–strain instability, not this Floquet compact-mode calculation. Full historical transcripts and exhaustive auxiliary archive search unavailable. M84 requests homogeneous mixed-mode open traction, so this run extends the prior PG83 tangent problem to actual infinite outgoing leads, rather than driven dark response. No peer files, old gates or workflows edited.

## Exact variational system
Use PG83 unit mass and spring chain with attachments at 0,L, equal side masses mu>0, k_i(q)=kap exp(+/-g q), kap=mu*w^2, w=2 sin(m*pi/(2L)), 1<=m<L, mechanical mass 1 and U(q)=Omega^2 q^2/2. Dimensionless units inherited from PG83. Let u_j=A sin(m*pi*j/L) cos(wt) inside, zero elsewhere; side displacement amplitudes A V_i with V_i=-sin(m*pi*j_adj/L)/kap. Because |V_0|=|V_L|, q=0 remains exactly invariant at arbitrary A. Let K be the mass-normalized fixed-stiffness lattice Hessian (chain and side masses), R the two rows extracting side displacement minus attachment displacement, D the diagonal inverse square roots of masses. Set h=D R^T diag(g,-g) kap V and b=kap*g^2*(V^T V). Mass-normalized lattice variation x and scalar variation y obey
x''+K x+A cos(wt) h y=0,
y''+[Omega^2+b A^2 cos^2(wt)]y+A cos(wt) h^T x=0.
These are the exact linearization of the autonomous conserved Hamiltonian, not a prescribed external pump in the full nonlinear model. The time-dependent tangent quadratic energy is not separately conserved; growth draws on the prepared carrier when nonlinear corrections are included. Reflection parity of h is opposite to the compact mode, so all same-parity lattice modes decouple from y exactly in the tangent system. This symmetry is necessary to distinguish an invariant carrier from its stability.

## Finite reflecting leads
For a finite chain with fixed external ends, K>0 and K e_j=nu_j^2 e_j, ||e_j||=1. Write h_j=e_j^T h. If Omega+nu_j=w and the relevant Floquet multiplier collision is isolated (only the two resonant modes, nonzero h_j, no other exact resonant partners at that multiplier), first-order averaging in the resonant eigenspace gives real splitting
growth exponent = |A h_j|/(4 sqrt(Omega nu_j)) + O(A^2).
Indeed the interaction A h_j cos(wt) x_j y couples positive and negative frequency amplitudes; in normalized complex coordinates the resonant off-diagonal terms have product A^2 h_j^2/(16 Omega nu_j), with opposite signed frequency branches. The detuning Delta=Omega+nu_j-w of order A yields leading real growth sqrt((A h_j)^2/(16 Omega nu_j)-Delta^2/4) when the radicand is positive. This is ordinary sum-frequency parametric amplification, not arithmetic selection. Assumption of an isolated collision is analytic; no interval certification of numerical mode separation claimed.

Executed 25 full monodromy integrations at five geometries, amplitudes .004,.002,.001, a detuning of four times the predicted .001 resonant rate and uncoupled controls. At .001 maximum relative slope error .000220026; max symplectic infinity-norm defect 1.7753e-9. All programmed assertions passed. L=5,m=2,mu=.7,g=.8,B=8 gave slope .16983039, growing rate .00016981585 at A=.001; B=20 gave slope .10582680, rate .00010580351. Finite reflecting geometry changes the single resonant channel and growth. Detuning and uncoupling had no resolved positive growth in these five cases; this is not a global stable-region theorem.

## Infinite outgoing leads: different amplitude scaling
For the infinite uniform chain use outgoing resolvent G(z)=h^T(K-z^2)^(-1)h for Im z>0, exactly evaluated on the finite interior and attachments. Exterior solution is a geometric sequence with root r+r^(-1)=2-z^2, |r|<1; subtract r on each endpoint diagonal. Real boundary values use z+i0, so Im G(nu+i0)>=0 for nu>0 away from point poles and thresholds, and G(-nu+i0)=conj G(nu+i0). The sign follows from spectral positivity of K (or outgoing flux). For positive real frequencies above the band [0,2], G is real except at isolated bound poles.

Seek a homogeneous growing Floquet variation y=e^(-izt) sum_k y_k exp(-2ikw t); x has odd sidebands. Eliminate x exactly with outgoing G, yielding a tridiagonal equation indexed by k in Z, f_k=z+2kw:
D_k=Omega^2-f_k^2+A^2[b/2-(G(f_k-w)+G(f_k+w))/4],
C_(k,k+1)=A^2[b-G(f_k+w)]/4,
C_(k,k-1)=A^2[b-G(f_k-w)]/4.
Assume 0<Omega<w; all odd sideband frequencies at z=Omega avoid band edges and point poles and the outgoing boundary value has a local analytic continuation. Assume noncentral bare y harmonics nonresonant (automatic for 0<Omega<w). For small A the noncentral block is invertible by a Neumann expansion, since inverse diagonal is O(k^-2) at large |k|, G=O(k^-2) there, and the off-diagonal perturbations are uniformly bounded O(A^2). Schur elimination changes central D_0 by O(A^4). The analytic implicit function theorem then gives
z=Omega + A^2/(2 Omega) [b/2-(G(Omega+w+i0)+G(Omega-w+i0))/4]+O(A^4).
In particular
Im z = A^2/(8 Omega) [Im G(w-Omega+i0)-Im G(w+Omega+i0)] + O(A^4).
When w>1, 2-w<Omega<w, the positive upper sideband is outside the propagation band. If the lower-sideband traction spectral density is strictly positive and pole/edge exclusions hold, the resulting Im z>0 for all sufficiently small nonzero A: a genuine homogeneous outgoing Floquet instability, not an artifact of reflecting boundaries. The root lies in the upper half-plane, where all eliminated lead solutions decay spatially and the outgoing continuation equals the original resolvent. The proof does not assume a finite truncation; truncation tests below are checks, not its justification. A positive Im z predicts growth without an applied time-dependent source beyond preparation of the invariant carrier. The mechanical-frequency window, spectral density, and prepared mode determine the effect. No prime labels or zeta values in equations.

Executed 24 complex root calculations (12 parameter/amplitude cases, sideband cutoffs J=2 and 4); exact lead root rather than dashpot or finite buffer. Four independently chosen geometries, generic square-root and quadratic mass controls, one seeded random material. Chose Omega=2-w+.31*(2w-2) inside the kinematically allowed interval, not from a fit. All 12 growth rates positive; max relative leading-order discrepancy 3.28559% over all amplitudes, at .005 max .22725%; J=2 vs 4 roots coincided at printed floating precision, max Schur residual 1.641e-16. At L=5,m=3,mu=.7,g=.8, w=1.61803398875 (incidental sine of rational angle, not an assumed golden constant), Omega=.7651470843, lower-sideband Im G=.059884816, upper approximately zero: growth at A=.005 was 2.442923e-7 vs predicted 2.445805e-7. Seven extra spectral controls compared both sidebands; Omega=1.8>w gave negative leading coefficient -1.56416e-5, not a certified stable pole or all-mode stability. Outgoing branch evaluations used +1e-12 i for boundary-value estimates; no rigorous numerical enclosure of strict spectral density or pole exclusions in specific cases. At finite A only truncated numerical roots checked; analytic statement is sufficiently-small-amplitude conditional theorem. No nonlinear saturation/time-domain long-run, full physical calibration, laboratory data or independent audit.

## Reproduction certificate (local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1)
Two independent calculations executed exit 0. First:
```python
import numpy as np
from scipy.linalg import eigh,eigvals
from scipy.integrate import solve_ivp
def modes(L,m,B,mu,g):
 N=L+1+2*B; idx=np.array([B,B+L]); w=2*np.sin(np.pi*m/(2*L)); kap=mu*w*w
 K=2*np.eye(N+2); K[np.arange(N-1),np.arange(1,N)]=-1; K[np.arange(1,N),np.arange(N-1)]=-1
 K[N:,N:]=0; R=np.zeros((2,N+2));R[np.arange(2),idx]=-1;R[np.arange(2),N+np.arange(2)]=1
 K+=kap*R.T@R
 mass=np.r_[np.ones(N),mu,mu]; D=1/np.sqrt(mass); vals,U=eigh(D[:,None]*K*D[None,:]); nu=np.sqrt(vals)
 V=-np.sin(np.pi*m*np.array([1,L-1])/L)/kap*np.ones(2)
 h=(kap*g*np.array([1,-1])*V)@R@(D[:,None]*U); b=kap*g*g*np.dot(V,V)
 return w,nu,h,b
def floq(w,nu,h,b,A,Om,rtol=2e-10):
 n=len(nu)+1; d=2*n; p=2*np.pi/w; diag=np.r_[nu**2,Om**2]
 def rhs(t,y):
  X,Y=y.reshape(2,n,d); c=A*np.cos(w*t); F=-diag[:,None]*X; F[:-1]-=c*h[:,None]*X[-1]; F[-1]-=c*(h@X[:-1])+b*c*c*X[-1]; return np.stack([Y,F]).ravel()
 sol=solve_ivp(rhs,[0,p],np.eye(d).ravel(),method='DOP853',rtol=rtol,atol=rtol*.01);assert sol.success
 M=sol.y[:,-1].reshape(d,d); J=np.block([[np.zeros((n,n)),np.eye(n)],[-np.eye(n),np.zeros((n,n))]]); e=np.linalg.norm(M.T@J@M-J,ord=np.inf)
 return np.log(np.max(np.abs(eigvals(M))))/p,e
def case(L,m,B,mu,g):
 w,nu,h,b=modes(L,m,B,mu,g)
 cand=np.where((nu>.2*w)&(nu<.75*w)&(abs(h)>1e-5))[0]; j=cand[np.argmax(abs(h[cand])/np.sqrt(nu[cand]*(w-nu[cand])))]; Om=w-nu[j]; slope=abs(h[j])/(4*np.sqrt(nu[j]*Om)); print('case',L,m,B,mu,g,'w nu Om h slope',w,nu[j],Om,h[j],slope,flush=True)
 errs=[]
 for A in [.004,.002,.001]:
  rate,e=floq(w,nu,h,b,A,Om);errs.append(abs(rate/(A*slope)-1)); print('resonance',A,rate,rate/(A*slope),e,flush=True); assert e<1e-7
 assert errs[-1]<.03
 A=.001; rate,e=floq(w,nu,h,b,A,Om+4*slope*A);print('detuned',rate,e,flush=True);assert rate<.05*A*slope
 rate,e=floq(w,nu,h*0,b*0,A,Om);print('frozen',rate,e,flush=True);assert rate<1e-8
 return errs[-1]
if __name__=='__main__':
 rng=np.random.default_rng(841205);cs=[(5,2,8,.7,.8),(6,2,12,.6*(6/5)**.5,.8),(7,3,16,.6*(7/5)**2,.8),(8,3,10,float(rng.uniform(.5,1.2)),float(rng.uniform(.5,1.2))),(5,2,20,.7,.8)]
 print('max slope error',max(case(*c) for c in cs))
```
Second:
```python
import numpy as np
from scipy.optimize import root
from scipy.linalg import solve
def core(L,m,mu,g):
 N=L+1; w=2*np.sin(np.pi*m/(2*L)); kap=mu*w*w
 K=2*np.eye(N+2); K[np.arange(N-1),np.arange(1,N)]=-1; K[np.arange(1,N),np.arange(N-1)]=-1; K[N:,N:]=0
 R=np.zeros((2,N+2)); R[np.arange(2),[0,L]]=-1; R[np.arange(2),N+np.arange(2)]=1; K+=kap*R.T@R
 mass=np.r_[np.ones(N),mu,mu]; D=1/np.sqrt(mass); V=-np.sin(np.pi*m*np.array([1,L-1])/L)/kap
 h=(kap*g*np.array([1,-1])*V)@R*D; b=kap*g*g*np.dot(V,V); K=D[:,None]*K*D[None,:]
 def G(z):
  c=2-z*z; s=np.sqrt(c*c-4+0j); r=min([(c+s)/2,(c-s)/2],key=abs)
  H=K.astype(complex)-z*z*np.eye(N+2); H[0,0]-=r; H[L,L]-=r
  return h@solve(H,h)
 return w,b,G
def calc(w,b,G,Om,A,J):
 def fun(z):
  k=np.arange(-J,J+1); f=z+2*k*w; Gs=np.array([G(v) for v in z+(2*np.arange(-J,J+2)-1)*w]); d=Om**2-f*f+A*A*(b/2-(Gs[:-1]+Gs[1:])/4); od=A*A*(b-Gs[1:-1])/4
  M=np.diag(d)+np.diag(od,1)+np.diag(od,-1); v=np.arange(len(k))!=J
  return M[J,J]-(M[J,v]@solve(M[np.ix_(v,v)],M[v,J]) if J else 0)
 def eq(v):
  a=fun(v[0]+1j*v[1]); return [a.real,a.imag]
 gp=G(Om+w+1e-12j); gm=G(Om-w+1e-12j); d=(b/2-(gp+gm)/4)/(2*Om)
 z0=Om+A*A*d; r=root(eq,[z0.real,z0.imag],tol=1e-11); z=r.x[0]+1j*r.x[1]; assert abs(fun(z))<1e-10
 return z,d,abs(fun(z))
if __name__=='__main__':
 rng=np.random.default_rng(841205); rows=[]; residual=[]; maxref=0
 for L,m,mu,g in [(5,3,.7,.8),(7,4,.6*(7/5)**.5,.8),(8,5,.6*(8/5)**2,.8),(9,6,float(rng.uniform(.5,1.2)),float(rng.uniform(.5,1.2)))]:
  w,b,G=core(L,m,mu,g); Om=2-w+.31*(2*w-2); print('case',L,m,w,Om, G(w-Om+1e-12j).imag,G(w+Om+1e-12j).imag,flush=True)
  for A in [.02,.01,.005]:
   z,d,e=calc(w,b,G,Om,A,2); z2,d2,e2=calc(w,b,G,Om,A,4); err=abs(z.imag/(A*A*d.imag)-1); ref=abs(z-z2); maxref=max(maxref,ref);residual.extend([e,e2]);print('A',A,'growth',z.imag,'pred',A*A*d.imag,'relerr',err,'ref',ref,flush=True);assert z.imag>0 and d.imag>0 and ref<1e-9;rows.append(err)
  assert rows[-1]<.025
 print('max relative all amplitudes',max(rows),'max truncation difference',maxref,'max residual',max(residual))
 w,b,G=core(5,3,.7,.8)
 for Om in [.1,.2,.3,.4,.6,1.,1.8]:
  gp=G(Om+w+1e-12j); gm=G(Om-w+1e-12j);print('control',Om,'upper/lower spectral Im',gp.imag,gm.imag,'growth coefficient',-(gp+gm).imag/(8*Om))
```
## Physical discriminator and manager handoff
Prepare balanced compact mode, measure independent mechanical frequency and both sideband traction spectral densities using small forced probes before turning off all drives. Seed weak transverse perturbation and measure initial exponential growth, changing amplitude A and reflecting vs matched outgoing boundaries. Prediction: prepared isolated reflecting resonance has O(A) exponent, outgoing single-open negative-frequency sideband O(A^2) exponent with independently calibrated coefficient. Open positive-frequency channel as control; compare difference of traction densities, not just total loss. Mechanical damping, finite reservoir recurrence, imperfect balance, nonlinear saturation and other Floquet resonances can invalidate the comparison. This falsifies automatic transverse stability in the specified balanced reciprocal model, not a fundamental RH hypothesis. Audit: outgoing sign/branch and Schur reduction, analyticity/exclusions, parity, comparison of independent reflection and outgoing results. Next: derive and execute nonlinear carrier depletion and emitted sideband/action ledger in a finite reservoir with controlled absorbing boundaries, to test whether the small-signal unstable mode actually produces autonomous spectral selection or just dissipates prepared energy. No universal logarithmic spectrum or critical threshold established. Previous research and schedules preserved.
