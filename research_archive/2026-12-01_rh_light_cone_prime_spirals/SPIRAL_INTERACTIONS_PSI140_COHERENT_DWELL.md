# PSI140 — coherent multimode dwell-time sum and nearly invisible long tails
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic model results; P1/G1 OPEN. Prior PSI139 commit 10c17eb9f00ff5c6485d3d585e5a1156af80c3c2 and full file blob 644c2cb0 read. AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD e0ca41f7 M155 tail, main spiral record 63cdcb79 tail checked; CI summary 88dcdc70 covers unrelated prior run. Recovered discussions: P-M14 symmetry-dark root modes, P-M84 static susceptibility, P-M85 radiation scaling, P-G10 two-channel weak coupling, prior cavity fixed threshold but variable lifetime, prior prime-resonator delays with imposed prime labels. Here distinguish integrated coherent phase count from finite observation time and measured impulse energy; do not claim general dark-mode novelty. Full historical retrieval incomplete. No other files, gates, workflows or schedules changed.

## Physical model and exact identities
Independent finite harmonic modes coupled to lossless traveling ports in the flat-band rotating-wave input/output approximation. H real symmetric (angular frequencies), W real m-by-c coupling (units s^(-1/2)), D=WW^T, A=-iH-D. Internal energy-normalized complex a, port amplitudes b with squared norm equal power. Equations da/dt=Aa+sqrt(2)W b_in, b_out=b_in-sqrt(2)W^T a. Direct differentiation gives d||a||²/dt=||b_in||²-||b_out||² exactly: port loss is outgoing energy, no absorption. Assumes a frequency-independent Markov port coupling, not a microscopic infinite-band Maxwell/acoustic theory. Frequencies can be interpreted as detunings about a positive carrier.

With Fourier convention exp(+i omega t), G=(omega I-H+iD)^(-1), S=I-2iW^T G W, impulse K(t)=-2 W^T exp(At) W for t>0 plus direct delta. Resolvent identity G-G†=-2i G† D G gives S†S=I for real omega. Differentiation gives Q=-i S† S'=2 W^T G† G W (positive semidefinite). Sylvester determinant identity gives det S=det(omega I-H-iD)/det(omega I-H+iD). On the bright subspace (orthogonal complement of the largest H-invariant subspace in ker W^T), A is strictly stable: an imaginary-axis eigenvector would have zero dissipation and be an eigenvector of H in ker W^T. The dark subspace reduces H and D and cancels from S. Let M be bright dimension and z_j=Omega_j-i gamma_j, gamma_j>0, poles counted algebraically. Then tr Q=sum_j 2 gamma_j/[(omega-Omega_j)^2+gamma_j²]; integral over real detuning divided by 2pi is M. This counts modes, not prime frequencies. Holds with repeated poles and no diagonalizability assumption; not a count of physical positive-frequency resonances over an arbitrary finite band.

More importantly a time-domain identity measures *coherent* signed interference without diagonal approximations. Restrict to bright modes, B=exp(At), N(t)=||B||_F², N(0)=M. N'=-2 tr(B† D B); since B commutes with A, differentiation using B'=BA yields N''=4 tr(D B† D B)=||K(t)||_F². Consequently exactly
  integral_0^T t||K(t)||_F² dt = M-N(T)+T N'(T)
and at T=infinity the result equals M by strict stability. Same integral as phase winding. This is a direct relation between the summed energy from orthonormal internal preparations, coherent port impulse output, and frequency-domain delay. The cross terms are already included in K, and not assumed random. The total internal energy plus emitted port energy is conserved. The first moment is dimensionless for impulse K (units s^-1); N' has units s^-1. An actual finite pulse measures a bandwidth-filtered response, not ideal delta. No common critical decay rate follows from this integer count.

## Exact two-mode discriminator
Equal bare frequencies omega0 (subtract carrier), H=g sigma_x, W=(sqrt(gamma),0)^T, gamma>0 measured bright amplitude linewidth; g independently measured conservative internal coupling. For 0<g<gamma/2, A poles have decay rates a=(gamma-sqrt(gamma²-4g²))/2, b=gamma-a. a~g²/gamma. Exact signed impulse K=-2gamma [b exp(-bt)-a exp(-at)]/(b-a) in rotating frame; minus between modes is essential. At g=0 only one bright mode, total weighted impulse integral 1; for every g>0 exactly 2. For fixed T the response converges continuously to g=0, so the extra count is carried to arbitrarily late time. On u=a t scale, for every fixed L>0,
  integral_(L/a)^infty t |K|² dt -> (1+2L)exp(-2L),
  integral_(L/a)^infty |K|² dt /a -> 2 exp(-2L),
as g/gamma->0 at fixed gamma. Proof: rescale t=u/a; K/a -> 2 exp(-u) for u>=L; bright term exponentially suppressed and gamma/(b-a)->1, integrable domination follows from b/a->infty. Thus nearly invisible delayed output carries finite phase count; amplitude lifetime diverges as gamma/g² while delayed unweighted impulse energy vanishes as g²/gamma. No universal half rate. A physical bench can excite two equal-frequency coupled resonators, one coupled to a matched port, use calibrated g and gamma, measure complex impulse response and ringdown on t~gamma/g², compare the exact weighted integral and direct heterodyne phase winding. Controls: uncoupled g=0, varied independently measured g, generic unequal modes, golden/power/random frequency spectra. For finite bandwidth, use carrier sufficiently large and pulse flat across resonances; finite observation time, internal dissipation, detuning and frequency-dependent port memory can alter observables. Not a prediction of zeta poles, and not a broad falsification of RH physics.

## Executed certificate
Local sandbox OPENBLAS_NUM_THREADS=1 python /tmp/psi140.py final exit 0. 16 multimode configurations (2,4,8,16 modes; 2 or 4 ports), 816 frequency samples, 48 direct finite-window impulse integrals and 16 internal ringdown integrations; six two-mode couplings, 42 independent matrix-exponential impulse comparisons and 24 scaled quadratures, plus g=0 integral. Max unitarity residual 1.0493917873492936e-15; relative Q matrix error 7.228414356763589e-16; relative pole trace error 1.4118045716524868e-12; Lyapunov integral matrix error 3.673936373861829e-12; finite-window moment error 7.649436639667329e-14; energy balance discrepancy 7.032507909343622e-11. At g=.001, gamma=1: a=1.000001000002e-6; early moment (t<=20) .9999960007843295, late moment 1.000003999216016, tail moment after 1/a .40600747373973295 vs limiting 3 exp(-2)=.4060058497, tail unweighted energy 2.7067191983201246e-7. At g=.2 total moment 2.0, tail moment .48334029689872665. Two initial assertions failed because finite-g results were compared to the limiting formula with overly tight bounds; corrected by retaining exact finite-g bright/dark cross term, then tested limit separately. No data deleted. Max final two-mode impulse difference 3.34e-16. No empirical or independent CI validation. Chosen waveguide mode and port sample geometry are idealized; golden, generic power-law, random mode controls imposed as controls only, not predictions. No zeta amplitudes, prime delays or fitted constants.

Replay (same computations; redundant print formatting omitted):
~~~python
import numpy as np
from scipy.linalg import expm,solve_continuous_lyapunov
from scipy.integrate import quad,solve_ivp
rng=np.random.default_rng(140);phi=(1+np.sqrt(5))/2
maxu=maxq=maxc=maxenergy=maxmoment=maxtrace=0.;ns=nt=0
for m in [2,4,8,16]:
 for name in ['waveguide','golden','power','random']:
  j=np.arange(1,m+1.)
  H=np.diag({'waveguide':np.sqrt(1+j*j),'golden':phi**(j/m*3),'power':j**.7,'random':np.cumsum(rng.uniform(.3,1.2,m))}[name])
  c=2 if m<8 else 4;x=np.arange(1,c+1)/(c+1.31)
  W=.22*np.sin(np.pi*j[:,None]*x)/np.sqrt(c)
  D=W@W.T;A=-1j*H-D;poles=np.linalg.eigvals(H-1j*D)
  assert max(poles.imag)<0
  for w in np.linspace(H[0,0]-.5,H[-1,-1]+.5,51):
   G=np.linalg.solve(w*np.eye(m)-H+1j*D,W)
   S=np.eye(c)-2j*W.T@G
   deriv=2j*W.T@np.linalg.solve(w*np.eye(m)-H+1j*D,G)
   Q=-1j*S.conj().T@deriv;target=2*G.conj().T@G
   maxu=max(maxu,np.linalg.norm(S.conj().T@S-np.eye(c),2));maxq=max(maxq,np.linalg.norm(Q-target,2)/max(1,np.linalg.norm(target,2)))
   trace=np.sum(-2*poles.imag/abs(w-poles)**2)
   maxtrace=max(maxtrace,abs(Q.trace()-trace)/max(1,trace));ns+=1
  X=solve_continuous_lyapunov(A,-D);maxc=max(maxc,np.linalg.norm(X-np.eye(m)/2,2))
  assert np.linalg.norm(A@X+X@A.conj().T+D)<1e-10
  for T in [.5,2.,8.]:
   def fun(t):
    B=expm(A*t);K=-2*W.T@B@W
    return t*np.linalg.norm(K,'fro')**2
   meas=quad(fun,0,T,epsabs=1e-10,epsrel=1e-10)[0]
   B=expm(A*T);end=m-np.linalg.norm(B,'fro')**2-2*T*np.linalg.norm(W.T@B,'fro')**2
   maxmoment=max(maxmoment,abs(meas-end));nt+=1
  v=rng.normal(size=m)+1j*rng.normal(size=m);v/=np.linalg.norm(v)
  def rhs(t,z):
   a=z[:m];return np.r_[A@a,2*np.linalg.norm(W.T@a)**2]
  z=solve_ivp(rhs,[0,20],np.r_[v,0j],rtol=2e-11,atol=2e-13,method='DOP853').y
  maxenergy=max(maxenergy,np.max(abs(np.sum(abs(z[:m])**2,axis=0)+z[m].real-1)))
  print('multi',m,name,c,-max(poles.imag),meas)
assert max(maxu,maxq,maxtrace,maxc,maxmoment,maxenergy)<1e-8
print(ns,nt,maxu,maxq,maxtrace,maxc,maxmoment,maxenergy)
for g in [.2,.1,.03,.01,.003,.001]:
 a=2*g*g/(1+np.sqrt(1-4*g*g));b=1-a
 A=np.array([[-1,-1j*g],[-1j*g,0]]);W=np.array([[1.],[0.]])
 def k(t):return -2*(b*np.exp(-b*t)-a*np.exp(-a*t))/(b-a)
 errs=[]
 for t in [0.,1.,5.,20.,.2/a,1/a,5/a]:
  B=expm(A*t);errs.append(abs(k(t)+2*(W.T@B@W)[0,0]))
 early=quad(lambda t:t*k(t)**2,0,20,epsabs=1e-11)[0]
 late=quad(lambda u:u*(k(u/a)/a)**2,20*a,np.inf,epsabs=1e-10)[0]
 tail=quad(lambda u:u*(k(u/a)/a)**2,1,np.inf,epsabs=1e-11)[0]
 tailE=quad(lambda u:(k(u/a)/a)**2,1,np.inf,epsabs=1e-11)[0]*a
 assert abs(early+late-2)<1e-8 and max(errs)<1e-9
 l=b/a;I0=lambda c:np.exp(-c)/c;I1=lambda c:np.exp(-c)*(1/c+1/c**2)
 assert abs(tail-4*(l*l*I1(2*l)-2*l*I1(l+1)+I1(2))/(b-a)**2)<1e-10
 assert abs(tailE/a-4*(l*l*I0(2*l)-2*l*I0(l+1)+I0(2))/(b-a)**2)<1e-10
 if g<=.01:assert abs(tail-3*np.exp(-2))<.001 and abs(tailE/a-2*np.exp(-2))<.001
 print('dark',g,a,a/g**2,early,late,tail,tailE,max(errs),early+late)
assert abs(quad(lambda t:4*t*np.exp(-2*t),0,np.inf)[0]-1)<1e-12
~~~

RESUME HERE: coherent mode count and very slow weakly visible tails coexist in finite lossless ports, extending PSI139 beyond monitored trajectories. Not a new fundamental law. Next distinct question: derive exact junction memory from a semi-infinite elastic lattice with finite propagation band (no imposed flat port), test whether a continuum threshold produces a robust distribution of temporal decay exponents independent of mode count and port calibrations. Check manager/peer overlaps before execution. No notification; independent manager audit requested.
