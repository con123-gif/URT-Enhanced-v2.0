# P-Z83 — full-ring sideband leakage in the autonomous long-wave crossover
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact linearization and finite numerical tests; P1/G1 OPEN. Manager audit requested via this owned note. No notification warranted.

Continuity: root AGENTS and openings of RESEARCH_STATE (91e1c96f), RESEARCH_LOG (4fccb595), RESEARCH_PROTOCOL (ca67d897), CONTINUITY_PROTOCOL (61459cfd), ZERO_EXCLUSION (9dcabf1b), BOARD opening and M85 tail read. P-Z82 commit 3ac5bbd94434039e04735707151ae77bd45eec61 recovered in full. Its exact invariant helical sector and bounded-time averaging are the starting point; P-Z81's dispersion and P-Z82's conversion ceiling are not new claims. Historical auxiliary records and full transcripts not exhaustively recovered. This is the redirected independent research lane; no Cathedral gate, old queue, registry, protected workflow or schedule edits.

## Full native reciprocal ring and exact variational selection
Use P-Z82 Hamiltonian H=1/2 sum_j (|zdot|²+|Dz|²+|Qdot|²+|DQ-g(Dz)²|²), D forward periodic difference, DT its adjoint. Set z=A x, Q=A y, tau=w t, w=2sin(k/2), G=g A=lambda k; k=4pi/N is pump spatial index m=2 rather than fundamental m=1 so there are two nonzero adjacent forward modes. The independent receiver dispersion nu=2sin(k). Exact equations:
x_tt=-DT(Dx-2G conj(Dx) B)/w², y_tt=-DT B/w², B=Dy-G(Dx)², dots in tau.
Conserved normalized energy F=mean(|xdot|²+|ydot|²+(|Dx|²+|B|²)/w²)/2, and J=mean Im(conj(x)xdot+2conj(y)ydot), from common phase rotation with charges 1 and 2. Translation remains unpinned. Physical time units are sqrt(mass/spring stiffness); all simulations are dimensionless. No prescribed resonance frequencies or arithmetic amplitudes.

Linearize around exact helical solution x=a(tau)e^(ikj), y=b(tau)e^(2ikj). For displacement perturbations xi,eta set C=Deta-2G Dx Dxi. Then
xi_tt=-DT[Dxi-2G(conj(Dxi) B+conj(Dx) C)]/w²,
eta_tt=-DT C/w².
This is exact real-linear variational dynamics. The spatial Fourier indices (m+r,m-r) for xi and (2m+r,2m-r) for eta form closed blocks, because multiplication by the helical background shifts index by m or 2m, and conjugation flips the offset. No mode truncation in the actual nonlinear integrations below. This does not certify stability of the blocks.

For positive l=ck (fixed c>0), the bare co-propagating three-wave mismatch w(k)+w(l)-w(k+l)=kl(k+l)/8+O(k^5), with w(q)=2|sin(q/2)|. The receiver forcing from a pump times a sideband contains the product of three discrete difference factors of magnitudes O(k), O(l), O(k+l). Dividing by receiver frequency in a resonant amplitude projection gives rate O(G k l)=O(k³) at G=lambda k. Thus adjacent long waves can compete with dispersion on precisely the P-Z82 slow scale u=G nu w t/2=G nu tau/2, despite the shrinking strain. For c=1/2 or 3/2, mismatch divided by G k² tends to 3/(32 lambda) or 15/(32 lambda). By contrast counterpropagating l=-k/2 with the same positive temporal frequency convention has mismatch k+O(k³). A fixed nonzero angle l=2pi/3 has mismatch k(1-cos(l/2))+O(k²); its forward sum channel is not resonant on the long-wave slow scale. These are channel comparisons, not a theorem ruling out other couplings or growth.

## Executed full nonlinear test
Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1 python /tmp/pz83.py, exit 0. Six batched full-ring integrations, each containing eleven independently evolving initial states: one exact-helical control and ten perturbed states (five seeds at each of two amplitudes 1e-4 and 1e-5). 66 trajectories, 401 samples in 0<=u<=2.5. N=24,32,48; lambda=.125,.25. Seeds in x only, same initial quadratic energy: traveling indices 1,3,-1,N/3, and seeded random phases at indices 1,3,5,7 with displacement coefficients proportional to 1/j. Positive temporal phase in all seeds; spatial -1 therefore counterpropagating relative to pump. Outside-sector bare quadratic energy E_perp sums |velocity Fourier coefficient|²+w(q)²/w(k)² |displacement coefficient|² divided by 2, omitting pump index 2 for x and receiver index 4 for y. It is a positive diagnostic, not an exact additive partition of nonlinear energy. Report maximum sampled ratio E_perp(u)/E_perp(0) for larger perturbation, columns N lambda forward1 forward3 backward1 high random:
24 .125 3.09321555 1.82643820 1.00519802 1.01643333 1.11308406
24 .25 4.52379494 3.05544867 1.04320313 1.04505217 2.43797541
32 .125 3.15642231 1.85353472 1.00154034 1.01106074 1.06392478
32 .25 4.69248492 3.09118482 1.01152797 1.03357015 2.89239806
48 .125 3.20322496 1.87412745 1.00031284 1.00266250 1.55997950
48 .25 4.82051712 3.11057956 1.00225232 1.00985409 2.85824941
Maximum relative energy drift 9.184e-9, absolute normalized J drift 9.295e-9, unperturbed outside-sector leakage 5.005e-27, maximum relative amplitude-refinement discrepancy of gain traces 1.930e-8 (denominator max(1,gain)). All executed assertions passed. No independent solver-tolerance or time-window refinement here. Random seed phases are regenerated across cases, not paired across ring sizes. High index control scales with N; random coefficient choice is investigator-selected, not a random material model. Finite transient gains of about 3–5 in forward sidebands are distinct from the almost unchanged backward/high controls. They do not establish exponential instability, asymptotic growth or failure of the invariant-sector ceiling for finite noise.

Exact replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(831205)
def run(N,lam,U=2.5,tol=2e-9):
 j=np.arange(N);k=4*np.pi/N; w=2*np.sin(k/2); nu=2*np.sin(k); g=lam*k; eps=g*nu
 D=lambda z:np.roll(z,-1,axis=-1)-z
 DT=lambda z:np.roll(z,1,axis=-1)-z
 def rhs(t,Y):
  x,p,y,r=Y.reshape(-1,4,N).transpose(1,0,2)
  a=D(x);b=D(y)-g*a*a
  return np.stack([p,-DT(a-2*g*a.conj()*b)/w**2,r,-DT(b)/w**2],axis=1).ravel()
 def ener(Y):
  x,p,y,r=Y.transpose(1,0,2,3)
  a=D(x);b=D(y)-g*a*a
  return np.mean(abs(p)**2+abs(r)**2+(abs(a)**2+abs(b)**2)/w**2,axis=-1)/2
 def bare(Y):
  F=np.fft.fft(Y,axis=-1)/N; z,p,y,r=F.transpose(1,0,2,3)
  f=2*abs(np.sin(np.pi*np.arange(N)/N))/w
  ez=(abs(p)**2+f*f*abs(z)**2)/2;ey=(abs(r)**2+f*f*abs(y)**2)/2
  ez[:,:,2]=0;ey[:,:,4]=0
  return np.sum(ez+ey,axis=-1)
 base=np.array([np.exp(1j*k*j),1j*np.exp(1j*k*j),np.zeros(N),np.zeros(N)])
 def seed(ms,coeff):
  v=np.zeros((4,N),complex)
  for m,c in zip(ms,coeff):
   e=np.exp(2j*np.pi*m*j/N); f=2*abs(np.sin(np.pi*m/N))/w
   v[0]+=c*e;v[1]+=1j*f*c*e
  norm=np.sqrt(np.mean(abs(v[1])**2+abs(D(v[0])/w)**2)/2)
  return v/norm
 phase=np.exp(1j*rng.uniform(0,2*np.pi,4)); seeds=[seed([1],[1]),seed([3],[1]),seed([N-1],[1]),seed([N//3],[1]),seed([1,3,5,7],phase/np.arange(1,5))]
 Y=np.array([base]+[base+a*v for a in [1e-4,1e-5] for v in seeds]);T=2*U/eps;ts=np.linspace(0,T,401)
 sol=solve_ivp(rhs,[0,T],Y.ravel(),t_eval=ts,rtol=tol,atol=tol*.05,method='DOP853');assert sol.success
 Z=sol.y.T.reshape(len(ts),len(Y),4,N).transpose(1,2,0,3)
 H=ener(Z);E=bare(Z); gain=E[1:]/E[1:,:1]
 x,p,y,r=Z.transpose(1,0,2,3);J=np.mean((x.conj()*p+2*y.conj()*r).imag,axis=-1)
 drift=np.max(abs(H/H[:,:1]-1));jd=np.max(abs(J-J[:,:1]));leak=E[0].max()
 print(N,lam,'gains peak',gain.max(axis=1),'final',gain[:5,-1],'energy',drift,'J',jd,'base leakage',leak,'amp refinement',np.max(abs(gain[:5]-gain[5:])/np.maximum(1,gain[:5])),flush=True)
 assert drift<2e-6 and jd<2e-6 and leak<1e-12
 assert np.max(abs(gain[:5]-gain[5:])/np.maximum(1,gain[:5]))<.05
 return gain.max(axis=1),drift,jd,leak
if __name__=='__main__':
 for N in [24,32,48]:
  for lam in [.125,.25]:run(N,lam)
~~~

Physical discriminator: in a reciprocal ring calibrated for equal linear branch speed, prepare a circular m=2 pump and equal-energy weak traveling perturbations at m=1,3,-1. Record complex site motion and Fourier-resolved bare sideband energy versus u, vary N at fixed independently calibrated gA/k. Distinguish co-propagating enhancement from backward mismatch without imposing resonance, damping or arithmetic spectral inputs. The Hamiltonian and prepared polarization were selected by investigator; no laboratory validation. No independently generated prime spectrum or fundamental law.

RESUME HERE: compute actual variational block propagators along the autonomous pump orbit, derive a controlled long-wave limit including both temporal propagation directions, and distinguish finite transient growth from secular or Floquet growth over repeated depletion cycles (the exact pump need not be periodic). P1/G1 still open. No broader decisive falsification or substantial new discovery; no notification.