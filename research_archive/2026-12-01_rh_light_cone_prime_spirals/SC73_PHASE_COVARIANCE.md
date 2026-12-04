# SC73 — Actual phase covariance and the coherence-transport scaling law
2026-12-04. Spiral Computation lane. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped perturbative identities; P1/G1 OPEN. No fundamental discovery asserted. Continuity: root AGENTS.md, CONTINUITY_PROTOCOL, BOARD (M70 tail), SPIRAL_COMPUTATION and SC72 exact note/commit d74373b4cdecd851de4b9545eef6b3fc536c9f22 fetched. Prior SC72 establishes count and weighted density, not transport. Full 23 Nov–1 Dec transcripts and old Cathedral gate logs not recovered. User's separate-project correction supersedes old queue/registry. No edits to old research, board, gates, registry or workflows. Related literature (known random-phase wave kinetic machinery, not evidence of novelty): https://arxiv.org/abs/1507.08320 and https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/on-the-derivation-of-the-wave-kinetic-equation-for-nls/CD3D475C562B35058061A65DADC85231 .

## Exact finite-time perturbative prediction
Keep SC72 autonomous DNLS on an N-site ring, dimensionless time t=J t_phys, g=nonlinear frequency / J, H=sum omega_k I_k + g/(2N) sum_j |psi_j|^4, Q=sum I_k=1, psi_j=sum a_k exp(2pi ikj/N), I_k=|a_k|^2, omega=2(1-cos(2pi k/N)). No primes or zeta amplitudes. Select independent uniform phases at fixed actions A_k; deterministic phase preparations are separate controls. Observable C_q=sum q_k I_k. With q_k=cos(4pi k/N) this is normalized second-neighbour real coherence. For each total momentum modulo N group unordered pairs P=(i,j), i<=j, and Q=(k,l), k<=l. Include each unordered pair-of-pairs exactly once with an arbitrary fixed orientation P,Q. Distinct pairs in a common group cannot share a mode: the other mode would then also coincide modulo N. Write d=e_i+e_j-e_k-e_l, D_q=q dot d, Delta=omega dot d, m=(2-delta_ij)(2-delta_kl), B=sqrt(A_i A_j A_k A_l), theta the initial phases, F_T(Delta)=int_0^T exp(-i Delta t)dt=T exp(-i Delta T/2)sinc(Delta T/2). sinc here is sin(x)/x. Repeated indices retained exactly. The quartic Hamiltonian term per nontrivial channel is g m Re(a_i a_j conj(a_k a_l)). Hamilton's equation for phase convention a=sqrt(I)exp(i theta) gives I_dot=partial H/partial theta. Hence at fixed N,T:
C_q(T)-C_q(0)=g L_q+O(g^2), L_q=-sum_channels m D_q B Im(exp(i d dot theta) F_T).
The remainder follows by smooth ODE parameter dependence on the compact fixed-Q sphere at finite N,T; no uniform large-N or long-time bound claimed.

Distinct channels have different integer characters d up to sign, because the positive and negative multisets uniquely recover the channel; repeated indices do not invalidate this. Haar integration makes mean L_q zero, cross terms between distinct channels vanish, and yields
Cov(L_q(T),L_r(U))=1/2 sum_channels m^2 B^2 D_q D_r Re(F_T conj(F_U)).
This is exact for independently uniform phases, not an assumption that interacting phases stay random; for coherent phases the original signed sum, NOT the incoherent variance, is required. Physical variance to leading order is g² times the formula. Constant q is an exact null direction, and the formula applies to cross-observables and cross-times. This is not a kinetic-time theorem.

## Actual temporal scaling, with ordered limits
Flat A=1/N, q=cos(4pi k/N), odd N. Ordered triples corresponding to each unoriented channel number 2m. For distinct four indices m=4, so the variance weight m²/(2 N^4) equals ordered weight 2m/N^4. Repeated channels m=2 contribute half the naive ordered weight; two repeated pairs cannot be distinct for odd N. At fixed T their normalized correction vanishes as N→infinity, by O(N²) repeated triples and bounded D_q,F_T. Trivial permutations have D_q=0. Thus lim_(odd N→infinity) N Var(L_q(T)) = E[D_q² |F_T(Delta)|²] where independent uniform half-angle variables S,A,B on [0,pi] give Delta absolute = 8 |cos S sin A sin B|, D_q²=16 cos²(2S) sin²(2A) sin²(2B). SC72's weighted small-detuning law W(e)=E[D_q²/16 1_(|Delta|<=e)]~16e/(9pi³) gives
lim_(T→infinity) lim_(odd N→infinity) (N/T) Var(L_q(T)) = 256/(9pi²)=2.88202477915983.
Proof of last step without postulating a smooth density: define positive finite measure nu([0,e])=16 W(e)~c e, c=256/(9pi³). Then rescaled measures T nu(d(x/T)) converge vaguely to c dx on [0,infinity), including zero (no atom). Integrate continuous kernel 4sin²(x/2)/x², bounded near 0; dyadic tails are uniformly O(1/R) from nu([0,e])<=C e (extend constant bound globally). Integral on [0,infinity) equals pi by standard sinc-square integral. This proves the coefficient. Fixed odd N instead has positive minimum nontrivial mismatch and bounded Var(L_q(T)) uniformly in T, giving reversed iterated limit zero. Distinct order of limits is a concrete observable consequence. At small g the leading variance is proportional to g² T/N in the specified order, with no logarithm-squared enhancement. It is NOT a full nonlinear diffusion law, RH critical line, or independent arithmetic mechanism. The variance is of second-neighbour coherence, not individual mode energy or total energy.

## Executed local certificate
Python/NumPy, OPENBLAS_NUM_THREADS=1, source below. Twelve ensembles of 514 full split-step Hamiltonian evolutions each (6168 trajectories, 6144 randomized and 24 deterministic, 3072 distinct random initial phase vectors reused for refinement). Independent free-orbit trapezoid quadrature and exact unordered-channel formula. N=31,63, T=20, modal action power profiles 0,1,2, g=.0002 dt=.1 and g=.0001 dt=.05. Halve g and dt jointly, not an isolated convergence-order test. Two deterministic quadratic chirps golden/non-golden. Matched action, not matched Hamiltonian energy. Independent sample mean of squared leading response compared to analytic population second moment; SE computed from sample variance of squared response. Coherent predictions checked directly. All assertions passed; no failed run. Max sampled H drift 1.358765e-6, Q drift 1.35e-13, nonlinear-vs-perturbative RMS normalized by theory std .007531, chirp quadrature discrepancy .002142 std. Exact finite formula retains repeated indices, which account for up to 29.85% of response variance in profile 2 at N=31; neglecting them would distort the control.

Coarse ensembles columns N,profile, theory Var(L), repeated fraction, random second moment/theory, SE/theory, nonlinear second moment/theory, nonlinear RMS error/theory std, golden and nongolden signed exact response/theory std:
31 0 1.295979846 .04355424 .97083207 .06492375 .97093996 .00316455 -.37923218 -.79062756
31 1 .546285438 .04273865 1.11089397 .07789647 1.11128130 .00393982 -.15624602 -.70264878
31 2 .202168392 .29853579 1.04588003 .07326638 1.04357737 .00332052 -.19219080 -.19161248
63 0 .835121838 .02247246 .95530874 .06977183 .95497238 .00411000 .27912856 .90596257
63 1 .270399452 .02969173 1.05952743 .09004897 1.05975659 .00515987 -.40682645 .52098037
63 2 .096150861 .21414855 1.00478212 .07730492 1.00167768 .00753041 -.31976691 -1.23319973
Fine ensembles same columns:
31 0 1.295979846 .04355424 .97094736 .06492553 .97094362 .00150123 -.37923218 -.79062756
31 1 .546285438 .04273865 1.11118106 .07790139 1.11123095 .00185330 -.15624602 -.70264878
31 2 .202168392 .29853579 1.04604317 .07328072 1.04480802 .00158055 -.19219080 -.19161248
63 0 .835121838 .02247246 .95535625 .06977899 .95516518 .00199550 .27912856 .90596257
63 1 .270399452 .02969173 1.05978397 .09008194 1.05976874 .00247123 -.40682645 .52098037
63 2 .096150861 .21414855 1.00489771 .07731992 1.00327227 .00374417 -.31976691 -1.23319973

Ordered-grid continuum approximation N Var(L)/T without repeated-channel correction (T=10,40,100):
63 2.53830527 2.21464703 1.08201920
127 2.53830527 2.77986882 1.94414924
255 2.53830527 2.78677105 2.77647829
511 2.53830527 2.78677105 2.84291415
Exact finite channel coefficient with repeated correction:
15 1.69740713 .48733738 .15516827
31 2.41052816 1.18631155 .51566615
63 2.48216083 2.16891696 1.05954565
N=511,T=100 grid is 1.36% below continuum asymptotic 2.88202478. This is not full nonlinear large-N measurement; no rigorous quadrature error bound. Coarse ensembles' largest absolute random second-moment deviation from theory is 1.43 SE. No generic golden enhancement. This is a specific perturbative prediction in an idealized system; related wave kinetic ideas are established. No arithmetic-specific spectrum, no novel fundamental law.

## Reproduction (executed in container)
~~~python
import numpy as np
from itertools import combinations_with_replacement, combinations

def theory(N,A,T,theta=None):
 k=np.arange(N); w=2*(1-np.cos(2*np.pi*k/N)); q=np.cos(4*np.pi*k/N); groups=[[] for _ in k]
 for i,j in combinations_with_replacement(k,2): groups[(i+j)%N].append((i,j))
 z=np.array([(i,j,k,l) for group in groups for (i,j),(k,l) in combinations(group,2)])
 i,j,k,l=z.T; d=w[i]+w[j]-w[k]-w[l]; D=q[i]+q[j]-q[k]-q[l]; m=(1+(i!=j).astype(int))*(1+(k!=l).astype(int)); F=T*np.sinc(d*T/(2*np.pi))*np.exp(-.5j*d*T)
 coeff=-m*D*np.sqrt(A[i]*A[j]*A[k]*A[l])*F
 var=np.sum(abs(coeff)**2)/2; repeat=np.sum(abs(coeff[(i==j)|(k==l)])**2)/2
 if theta is None: return var,repeat
 return var,repeat,np.sum(np.imag(coeff*np.exp(1j*(theta[i]+theta[j]-theta[k]-theta[l]))))

def grid(N,T):
 a=np.pi*np.arange(N)/N; s=np.sin(a); f=np.sin(2*a); ab=8*s[:,None]*s; q2=16*(f[:,None]*f)**2; out=0.
 for x in a:
  d=np.cos(x)*ab; out+=np.sum(q2*np.cos(2*x)**2*(T*np.sinc(d*T/(2*np.pi)))**2)
 return out/N**3/T

def ensemble(N,profile,g,dt,T=20,M=512):
 k=np.arange(N); w=2*(1-np.cos(2*np.pi*k/N)); q=np.cos(4*np.pi*k/N); A=(1+np.minimum(k,N-k))**(-float(profile)); A/=A.sum(); rng=np.random.default_rng(7300+N+profile); theta=2*np.pi*rng.random((M,N)); theta=np.vstack([theta,2*np.pi*k*k/((1+np.sqrt(5))/2)**2,2*np.pi*k*k/np.sqrt(2)]); a0=np.sqrt(A)*np.exp(1j*theta); a=a0.copy(); C0=q@A
 def energy(a):
  x=np.fft.ifft(a,axis=1)*N; return abs(a)**2@w+g/2*np.mean(abs(x)**4,axis=1)
 def rhs(t):
  z=a0*np.exp(-1j*w*t); x=np.fft.ifft(z,axis=1)*N; c=np.fft.fft(abs(x)**2*x,axis=1)/N; return 2*np.imag(z.conj()*c)@q
 E0=energy(a); h=np.exp(-1j*w*dt/2); old=rhs(0); pred=np.zeros(M+2); errH=errQ=0.
 for j in range(1,round(T/dt)+1):
  a*=h; x=np.fft.ifft(a,axis=1)*N; x*=np.exp(-1j*g*abs(x)**2*dt); a=np.fft.fft(x,axis=1)/N*h
  new=rhs(j*dt); pred+=(old+new)*dt/2; old=new
  if j%10==0 or j==round(T/dt):
   errH=max(errH,np.max(abs(energy(a)-E0))); errQ=max(errQ,np.max(abs(np.sum(abs(a)**2,axis=1)-1)))
 change=(abs(a)**2@q-C0)/g; v,r=theory(N,A,T); exact=np.array([theory(N,A,T,t)[2] for t in theta[-2:]])
 sample=pred[:M]; var=np.mean(sample**2); se=np.std(sample**2,ddof=1)/np.sqrt(M); nonlinear=np.mean(change[:M]**2); err=np.sqrt(np.mean((change-pred)**2)/v); ec=np.max(abs(pred[-2:]-exact))/np.sqrt(v)
 assert errH<1e-5 and errQ<1e-9 and abs(var-v)<5*se and ec<.005 and err<.03
 return dict(N=N,profile=profile,g=g,dt=dt,T=T,M=M,v=v,repeat=r/v,MC=var/v,SE=se/v,nonlinear=nonlinear/v,rmsError=err,chirps=(exact/np.sqrt(v)).tolist(),chirpError=ec,H=errH,Q=errQ)
if __name__=='__main__':
 for N in [63,127,255,511]:
  for T in [10,40,100]:
   val=grid(N,T); print('grid',N,T,val,flush=True)
 for N in [15,31,63]:
  for T in [10,40,100]:
   v,r=theory(N,np.ones(N)/N,T); print('exact',N,T,N*v/T,r/v,flush=True)
 for N in [31,63]:
  for p in [0,1,2]:
   for g,dt in [(2e-4,.1),(1e-4,.05)]: print('ensemble',ensemble(N,p,g,dt),flush=True)
 print('target',256/(9*np.pi**2))
~~~

Physical discriminator: calibrated homogeneous conservative nonlinear optical ring or coupled oscillator analogue implementing DNLS; independently measure hopping J and nonlinear frequency shift. Prepare equal Fourier actions with independent uniform phases, monitor second-neighbour coherence from complex field, compare variance across ensemble with exact finite kernel and power-profile/chirp controls. Leading coefficient in dimensional time is g² J t_phys/N times 256/(9pi²) only in the stated successive limits. Distinguish finite-volume saturation from continuum variance growth. No actual device or material parameter calibration performed. No independent audit or CI replay claimed.

Manager handoff: SC72 count-to-transport gap is now paid for this particular finite-time leading covariance and iterated limit only. Audit m factors, signs, SC72 density and sinc measure argument. Do not claim full nonlinear kinetic law or universal threshold. Next: determine whether covariance temporal scaling survives an independently specified perturbed dispersion that splits the complementary-pair resonant manifold; derive a falsifiable crossover rather than repeat generic phase tests. No notification warranted.
