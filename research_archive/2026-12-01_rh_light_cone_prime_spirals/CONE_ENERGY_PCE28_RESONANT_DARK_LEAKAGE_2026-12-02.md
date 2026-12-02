# PCE28 — Singular symmetry-breaking leakage of a protected wave mode (2026-12-02)

Preflight: AGENTS 8db0201d, continuity 61459cfd, research protocol ca67d897, BOARD P-M26 8872d454, PCE27 c6c28aca, PCE26 d6a376cc, PCE18 e0336fbc, PCE19 aff7c765, PCE20 aedaef6a and PA26 read. Old state/log heads e081d2bb/5f0b7dfe and unrelated orchestrator summary ef55c441 inspected (not evidence of this calculation). PCE19 already established the nonlinear invariant radial manifold and transverse Floquet instability: do NOT rediscover those. PCE27's resume asks for calibrated symmetry-breaking leakage. Here the new question is the singular resonant timescale near a stationary minimum, not a finite-amplitude Floquet or generic inertia sweep. The three-site model is chosen to obtain a controlled analytic asymptotic, not an arithmetic fit. Full historical conversations, other lane archives and previous numerical certificates were not exhaustively recovered/replayed. Separate project only; no changes to old gates, protected workflows, peer files or schedules.

## Independent physical model and exact degeneracy

Use the conservative PCE18 wave/rotor Hamiltonian on a triangle, with root 0, siblings 1,2, two fixed real hoppings t(1+e)/sqrt(2), t(1-e)/sqrt(2), and dynamic chord g exp(i theta) with g>0, rotor inertia I>0. Here t denotes hopping ENERGY in reduced units, not time; use tau for time, |e|<1 dimensionless fabrication mismatch. Norm N=3, H=-a* A(theta) a+P^2/(2I); a_dot=i A(theta) a, theta_dot=P/I, P_dot=-2g Im(conj(a_1) exp(i theta) a_2). H,N conserved. Units energy J0, time hbar/J0, inertia reduced in corresponding units; physical angular frequency J0/hbar times reduced rate. No arithmetic inputs.

At zero phase the real adjacency in root/symmetric/antisymmetric basis (R,S,A) is
 B(e)=[[0,t,t e],[t,g,0],[t e,0,-g]].
Take 0<g/t<1/sqrt(2), so at e=0 its ordered eigenvalues are lambda_-=(g-sqrt(g^2+4t^2))/2 < -g < lambda_+=(g+sqrt(g^2+4t^2))/2. Let Omega=lambda_+-lambda_-, mu=lambda_++g, so mu<Omega. At any small e use the positive real Perron vector r normalized r^T r=3, and real orthonormal remaining eigenvectors v_d,v_a (at zero the radial lower eigenvector and antisymmetric eigenvector). Choose signs locally smoothly. Write m_j=lambda_top-lambda_j>0, c_j=v_j^T C, C=sqrt(2)g(0,r_A,-r_S), D=g(r_S^2-r_A^2)>0. At the rotating Perron equilibrium the phase/action reduced quadratic energy is (p^T m p+q^T m q+2q^T c theta+D theta^2+P^2/I)/2. It is positive definite: exact graph edge-square identity with fixed connected tree removes all non-global phase null directions. In mass-normalized coordinates y=(m^(-1/2)q,sqrt(I)theta), yddot=-L y, with L diagonal (m_d^2,m_a^2,D/I) and only additional entries L_jr=sqrt(m_j/I)c_j. Thus the rotor coordinate is a physically calibrated sensor of the mode. At zero e the radial frequency Omega is exactly dark (c_d=0) for ALL I.

At e=0 the bright 2x2 block has determinant at squared frequency Omega^2 equal to
 (mu^2-Omega^2)(D/I-Omega^2)-mu c_a^2/I.
Therefore choose the independently measurable inertia
 I_star=[D-mu c_a^2/(mu^2-Omega^2)]/Omega^2 >0.
At this inertia the upper bright eigenvalue equals Omega^2, the lower is strictly less than mu^2 (since nonzero offdiagonal), and the dark and bright modes cross. This is a calibration to a physical degeneracy, NOT a claim of autonomous frequency selection. The bright unit eigenvector b in the last two coordinates has 0<|b_r|^2<1.

## Exact asymptotic leakage

Fix I=I_star while perturbing the two tree hoppings oppositely. Eigenvalues of B(e) are even analytic functions locally, since conjugation by diag(1,1,-1) sends e to -e and they are simple. In smooth eigenvector gauge, r_A and v_d,A are odd, r_R,r_S,v_d,R,v_d,S even; c_d is odd and c_a,D even (choose v_a odd under the combined conjugation so its A component stays fixed). At zero the differentiated eigenvector equations give r_A'=t r_R/(lambda_++g), v_d,A'=t v_d,R/(lambda_-+g). Hence
 c_d'=sqrt(2)g t [r_R v_d,S/(lambda_++g)-r_S v_d,R/(lambda_-+g)].
Using v_R=t v_S/lambda, the bracket is t r_S v_d,S times [1/(lambda_+(lambda_++g))-1/(lambda_-(lambda_-+g))]. Its combined numerator is -2g Omega, so c_d' is NONZERO for all stated couplings. No fitted constants.

Project L'(0) onto the degenerate span of d=(1,0,0) and b=(0,b_a,b_r). Its diagonal entries vanish, its offdiagonal is k_signed=sqrt(Omega/I_star)c_d' b_r. Set k=|k_signed|>0. First-order symmetric matrix perturbation gives eigenvalues Omega^2 +/- k e+O(e^2) as an unordered pair and normalized eigenvectors tending to (d +/- sign(k_signed)b)/sqrt(2); the third eigenspace stays separated. Angular frequency splitting = (k/Omega)|e|+O(e^2). This is an ordinary avoided crossing of a previously invisible mode, not a universal frequency ratio.

Prepare y(0)=d, ydot(0)=0 in these normalized coordinates; define complex analytic signal Z(tau)=exp(-i sqrt(L) tau)d. Its real part is the physical coordinate motion, and imaginary part is recovered from the velocity by L^(-1/2). At the predicted exchange time tau_e=pi Omega/(k |e|), the two split phases differ by pi+O(|e|), and
 |Z_r(tau_e)|^2 -> |b_r|^2, |Z_d(tau_e)|^2 -> 0.
Thus vanishingly small geometric asymmetry produces ORDER ONE normalized rotor visibility on a diverging 1/|e| time horizon. For any fixed finite horizon, Z_r=O(e); at exactly e=0 it is identically zero. At fixed I != I_star with a nonzero dark/bright squared-frequency separation, perturbation of the spectral projector gives |Z_r|=O(|e|) uniformly for ALL tau (decompose d into its isolated perturbed eigenvector plus O(e) orthogonal remainder; unitarity and small rotor projection suffice). In particular the same tiny mismatch has only O(e^2) rotor signal power away from resonance. A common-mode change of both tree couplings preserves exact darkness even at crossing. These are noncommuting small-asymmetry/long-time limits. Z_r^2 is a normalized complex modal signal power, NOT the literal fraction of total Hamiltonian energy or necessarily the instantaneous physical angle squared. Near resonance the real angle has envelope sqrt(|b_r|^2)/sqrt(I_star) per unit initial y amplitude.

This effect also survives a controlled full nonlinear small-amplitude joint limit. At fixed N eliminate common phase locally by requiring Perron overlap positive real, and solve for the real Perron component by normalization. This gives smooth local coordinates (q,p,theta,P) with the same linearization, a uniformly positive quadratic energy for all sufficiently small e at fixed I_star, and nonlinear vector-field remainder O(||x||^2) with uniform local constants. For an initial perturbation of size A (amplitude, not adjacency), the conserved shifted energy is O(A^2); local coercivity and continuity keep ||x||=O(A) for all times (the trajectory cannot cross the boundary of the local energy neighborhood). The positive quadratic linear evolution is uniformly bounded. Duhamel therefore bounds nonlinear-minus-linear coordinate error by O(A^2 tau), plus the O(A^2) preparation correction if needed. For A=o(|e|), normalized error at tau_e is O(A/|e|)=o(1). This justifies the simultaneous limit, not a claim about a fixed finite-amplitude preparation as e tends to zero. Rotor measurements themselves require no common-phase gauge. The positivity and conservation do not forbid resonant visibility. They do not select the frequency or the crossing inertia.

## Executed local certificate

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, DOP853, exit 0. Ten independent coupling choices (three fixed g/t values .2,.4,.6, four seeded random t and ratios, three material power-law variants g=.35 t^p with p=.5,1.5,2). Six mismatch magnitudes .02,.01,.005,.0025,.001,.0005, two inertias I_star and 2 I_star: 120 sampled positive mixed eigensystems, plus analytic-reference and derivative checks and ten common-mode controls. Power controls change material strengths rather than introducing a spatial power-law hierarchy; no interpretation as a continuum test. At e=.0005, the relative splitting coefficients all agree within .002, normalized resonant rotor signals within .002 absolute of |b_r|^2, dark residual <.001, detuned rotor power <.002. Representative results (t=1):
 g    I_star       gap/e numerical    analytic     resonant rotor    analytic     detuned rotor
 .2   .099882873   .414449475         .414448591  .760113367        .760094298   4.74270e-8
 .4   .318037844   .956475397         .956475276  .446778499        .446621454   3.86373e-7
 .6   1.333195320  1.425727840        1.425727844 .142436658        .142629745   6.29177e-6
The other seven resonant signals range .301528552 to .758134319; predicted coefficients vary with materials. Worst sampled detuned power at the smallest mismatch over all ten was 6.29177e-6. These are finite numerical comparisons, not an error bound for all mismatches.

Six independent full nonlinear Hamiltonian integrations for t=1,g=.4, e=.02,.01,.005 and A=.1 e^2,.05 e^2. Full trajectories compared to the linear rotor angle AND momentum over the entire predicted exchange horizon (164.2276,328.4552,656.9104 in reduced time). Largest sampled normalized angle discrepancy 2.30935e-5; normalized momentum discrepancy 7.64042e-6; largest absolute H or N range 1.59872e-14. One higher precision repeat at e=.01,A=1e-5 changed angle error from 5.93888e-6 to 5.71477e-6, momentum error from 7.96412e-7 to 5.81718e-7. Decreasing initial amplitude does not monotonically reduce observed errors at these tolerances; absolute numerical precision limits the normalized comparison. No CI or physical apparatus execution, no literature priority claim.

Reproduction (same computations, omitted one overwritten derivative assignment and unused temporary):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
def model(t,g,e,I=None):
 A=np.array([[0,t,t*e],[t,g,0],[t*e,0,-g]])
 a,U=eigh(A); U*=np.sign(U[1,:]+1e-100)
 r=np.sqrt(3)*U[:,2];r*=np.sign(r[0]);v=U[:,:2];m=a[2]-a[:2]
 C=np.sqrt(2)*g*np.array([0,r[2],-r[1]]);c=v.T@C;D=g*(r[1]**2-r[2]**2)
 if I is None:
  assert e==0
  I=(D-m[1]*c[1]**2/(m[1]**2-m[0]**2))/m[0]**2;assert I>0
 L=np.diag(np.r_[m*m,D/I]);L[:2,2]=L[2,:2]=np.sqrt(m/I)*c
 return A,a,v,r,m,c,D,I,L
def ref(t,g):
 A,a,v,r,m,c,D,I,L=model(t,g,0);Om,mu=m
 cd=np.sqrt(2)*g*t*(r[0]*v[1,0]/(a[2]+g)-r[1]*v[0,0]/(a[0]+g))
 b,Z=eigh(L[1:,1:]);i=np.argmin(abs(b-Om**2));assert abs(b[i]-Om**2)<1e-12
 bright=Z[:,i];k=abs(np.sqrt(Om/I)*cd*bright[1]);assert k>0
 return Om,I,k,bright[1]**2
def sample(t,g,e,detune=1):
 Om,I,k,f=ref(t,g);I*=detune
 *_,L=model(t,g,e,I);lam,V=eigh(L);w=np.sqrt(lam);assert min(w)>0
 time=np.pi*Om/(k*e);z=V@(V[0,:]*np.exp(-1j*w*time))
 pair=np.argsort(abs(w-Om))[:2];gap=abs(np.diff(w[pair]))[0]
 return gap/e,abs(z[2])**2,abs(z[0])**2,time
def full(t,g,e,amp,rtol):
 Om,I,k,f=ref(t,g);A,a,v,r,m,c,D,I,L=model(t,g,e,I);lam,V=eigh(L);w=np.sqrt(lam);T=np.pi*Om/(k*e);ts=np.linspace(0,T,1001)
 Q=np.array([[1,0,0],[0,1/np.sqrt(2),1/np.sqrt(2)],[0,1/np.sqrt(2),-1/np.sqrt(2)]])
 r0=Q@r;vd=Q@v;g1=t*(1+e)/np.sqrt(2);g2=t*(1-e)/np.sqrt(2)
 x=r0+1j*amp*np.sqrt(m[0]/2)*vd[:,0];x*=np.sqrt(3)/np.linalg.norm(x)
 def rhs(t0,z):
  a=z[:3];th=z[3].real;P=z[4].real;h=g*np.exp(1j*th)
  Az=np.array([g1*a[1]+g2*a[2],g1*a[0]+h*a[2],g2*a[0]+h.conjugate()*a[1]])
  return np.r_[1j*(Az-a*la),P/I,-2*np.imag(a[1].conjugate()*h*a[2])]
 la=a[-1];s=solve_ivp(rhs,(0,T),np.r_[x,0j,0j],method='DOP853',t_eval=ts,rtol=rtol,atol=rtol*.01);assert s.success
 z=s.y[:3];th=s.y[3].real;P=s.y[4].real;h=g*np.exp(1j*th)
 N=np.sum(abs(z)**2,axis=0);H=-2*np.real(g1*z[0].conj()*z[1]+g2*z[0].conj()*z[2]+h*z[1].conj()*z[2])+P**2/(2*I)
 ph=np.angle(r0@z);zz=z*np.exp(-1j*ph);y=np.vstack((np.sqrt(2)*vd.T@zz.imag/np.sqrt(m[:,None]),np.sqrt(I)*th))/amp
 ylin=V@(V[0,:,None]*np.cos(w[:,None]*ts))
 linP=np.sqrt(I)*amp*(V@(-w[:,None]*V[0,:,None]*np.sin(w[:,None]*ts)))[2]
 err=np.max(abs(y[2]-ylin[2]));perr=np.max(abs(P-linP))/(amp*np.sqrt(I)*Om)
 cons=max(np.ptp(N),np.ptp(H));assert cons<2e-8
 return err,perr,cons,np.max(abs(y[2])),np.max(abs(ylin[2])),T
if __name__=='__main__':
 rng=np.random.default_rng(20261202)
 cases=[(1.,.2),(1.,.4),(1.,.6)]+[(float(t),float(t*r)) for t,r in zip(rng.uniform(.7,1.3,4),rng.uniform(.2,.6,4))]+[(t,.35*t**p) for t,p in [(.8,.5),(1.2,1.5),(1.3,2.)]]
 for t,g in cases:
  O,I,k,f=ref(t,g);assert 0<f<1
  e=1e-5;*_,cp,D,Ip,Lp=model(t,g,e,I);*_,cm,D,Im,Lm=model(t,g,-e,I)
  A,a,v,r,m,c,D,I,L=model(t,g,0,I);cd=np.sqrt(2)*g*t*(r[0]*v[1,0]/(a[2]+g)-r[1]*v[0,0]/(a[0]+g))
  assert abs((cp[0]-cm[0])/(2*e)-cd)<2e-6
  for e in (.02,.01,.005,.0025,.001,.0005):
   gap,p,remain,T=sample(t,g,e);off=sample(t,g,e,2)
   if e==.0005:
    assert abs(gap/(k/O)-1)<.002 and abs(p-f)<.002 and remain<.001 and off[1]<.002
    print('model',t,g,'I',I,'gap/e',gap,'pred',k/O,'rotor',p,'pred',f,'dark',remain,'off',off[1])
  *_,L=model(t*1.03,g,0,I);assert abs(L[0,2])<1e-14
 for e in (.02,.01,.005):
  for amp in (e**2*.1,e**2*.05):
   z=full(1,.4,e,amp,2e-12);print('full',e,amp,z);assert z[0]<.02 and z[1]<.02
 print('refine',full(1,.4,.01,.00001,2e-13))
~~~

## Physical prediction / manager handoff

A reciprocal three-resonator wave network with mechanically movable phase chord and two independently calibrated root hoppings can test the difference between exact protection and practical finite-time visibility. First measure the dark and bright frequencies with balanced root couplings, calibrate the crossing inertia, then change the two root hoppings oppositely by a measured small e without changing mean hopping or inertia. Prepare the dark-like wave mode near the *new* equilibrium at amplitude A small compared to e, turn off drive, and record chord angle/momentum, wave amplitude and conserved energy over tau_e. Compare fixed-detuning and common-mode controls. Prediction: linear splitting proportional to |e| with derived coefficient, and order-one normalized rotor envelope at time proportional to 1/|e| only at the calibrated crossing. Loss, dephasing and instrumental resolution must be small on that timescale; fixed finite damping may erase this limit and the absolute small-amplitude signal vanishes as e tends to zero. The test is not an arithmetic selector or proof of RH. The effect is generic resonance physics, with tunable frequencies and visibility. No fundamental discovery or decisive falsification of the general RH hypothesis. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation and local execution, independent manager audit pending. P1 OPEN.

RESUME: PCE19 and PCE27 already establish exact manifold and protected band density; PCE28 shows symmetry protection is not a uniform long-time measurement guarantee. Retire further generic rotor gap/visibility sweeps as arithmetic generators. Next distinct task only with manager's independent mechanism: investigate a physically specified symmetry that fixes a nontrivial frequency ratio against independent material perturbations rather than a calibrated accidental crossing, with independent native measurable modes. If no such mechanism is available, do not claim RH-specific progress. Preserve schedules and all prior evidence.
