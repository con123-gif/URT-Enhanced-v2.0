# PCE41 — circulating gauge ring: positive flux response, exact moments and movable spectrum
2026-12-03. Scoped analytic result / CLOSED INTERNALLY, PHYSICAL IDENTIFICATION PENDING. Manager handoff only (BOARD ownership unchanged). Preflight root AGENTS, state/log excerpts, research/continuity protocols, BOARD through M42 (inertia-independent rotor observable or exclusion), CONE_ENERGY (PCE-HESSIAN product rule), SCATTERING and LOG_TIME topic scan/tails, prior PCE40 full commit d70be8491ad57478dea3e837acf3a31b1254ad8e. PCE40 established energetic stability on a fixed Gauss leaf; PCE39 established torque balance. Neither is this driven collocated flux response identity. Historical auxiliary records and CI not exhaustively recovered. No literature priority claim. No changes to older evidence, schedules, workflows, gates or board.

## Model and exact response
Use precisely the PCE40 dimensionless Hamiltonian and positive Hessian H in canonical variables x=(delta b,delta P,delta t,delta p) on G_j=1/N; J is its canonical skew matrix. N>=8, K,kappa>0, kappa>2/(N^2 K), winding one, F in (-pi/2,0), beta=(2pi+F)/N, n=1/N. Equilibrium t=2n cos(beta)/K, P=p=0, F solves 4n^2 cos(beta)sin(beta)/K+kappa sin F=0. Assume max I_j<Icrit from PCE40 so H>0. No flux drive in the stationary preparation. Time unit hbar/E0, energy E0, angles dimensionless, rotor inertia hbar^2/E0 and hopping mass hbar^2/E0^3; frequency unit E0/hbar. Probe f is a small energy/angle torque applied uniformly to every b_j, with local unwrapped perturbation energy -f delta F, delta F=sum delta b. This is a response experiment, not a globally periodic potential or spontaneous selection.

Let l=(1_N,0,0,0), y=H^(1/2)x, v=H^(-1/2)l, Q=H^(1/2) J H^(1/2), real skew. Forced linear dynamics ydot=Q y-Q v f. The zero-initial-data Laplace response chi(z)=delta F(z)/f(z)=v^T(z Id-Q)^(-1)(-Q)v, Re z>0. Real orthogonal skew normal form splits Q into planes with positive frequencies omega_r (Q invertible), hence
chi(z)=sum_r w_r omega_r^2/(z^2+omega_r^2), w_r=||projection of v onto plane r||^2>=0.
Degenerate planes may be grouped; dark modes w_r=0. This is a positive-energy response representation, not a generic statement about indefinite Hamiltonians or zeta. It gives two exact independent moments:
sum_r w_r= l^T H^(-1)l=N/[a+N kappa cos F], a=4n^2 cos(2beta)/K;
sum_r w_r omega_r^2=(J l)^T H(J l)=sum_j 1/I_j.
Proof of first: minimize static quadratic energy over elastic coordinates by PCE40 square completion; relaxed Hessian sends (1_N,0) to ((a+N kappa cos F)1_N,0), because B^T 1_N=0. Therefore static response delta P=0 and uniform delta b, irrespective of inertia or hopping mass disorder. Second: Jl is a uniform P perturbation (minus sign), so B delta P=0, all matter terms vanish in its curvature. Both moments have independently measurable torque, flux and inertia; no fitted normalization. Step response f0 sum w_r(1-cos omega_r t); nonnegative in this collocated observable, not monotone or asymptotically decaying in finite lossless system. The long-time Cesaro step response is f0 sum w_r.

Let C=sum_j 2t_j sqrt(n_j n_(j+1)) sin b_j be total matter current, Q_P=sum P_j. Linearized gradient g=Hl-N kappa cos F l. Exact torque balance in the forced linearization: delta C=N f-N kappa cos F delta F-d(delta Q_P)/dt. Static current response dC/df=a chi(0). Stationary unperturbed current per bond is -kappa sin F, independent of masses. A flux response cannot be substituted for a matter-current response: they have distinct dynamic terms.

## Exact bright antiresonance in uniform material; no fixed absolute arithmetic spectrum
For uniform I and M, the uniform sector is invariant; orthonormal uniform b,t coordinates have kinetic masses I,M, and stiffness [[A,d],[d,K]], A=4n^2 cos^2(beta)/K+N kappa cos F, d=2n sin beta>0. (The sign of d follows from the mixed b,t derivative.) The exact transfer is
chi(z)=N(K+M z^2)/[(A+I z^2)(K+M z^2)-d^2].
Both normal frequencies are bright since d!=0; the zero at omega=sqrt(K/M) is strictly between them by evaluating the real squared-frequency characteristic polynomial at K/M, where it equals -d^2. The zero is not necessarily a zero in the matter-current response. Vary M with equilibrium and static susceptibility unchanged: antiresonance moves. The minimum possible ratio of the two bright frequencies over I/M is sqrt((1+r)/(1-r)), r=d/sqrt(AK) in (0,1). Proof: squared-frequency eigenvalues have trace A/I+K/M and determinant (AK-d^2)/(IM). Trace/sqrt(det) is minimized at A/I=K/M by AM-GM; eigenvalue ratio grows strictly with trace/sqrt(det). The minimum is not a universal number; both the ratio and zero are experimentally adjustable. No inference that every possible heterogeneous ratio is unprotected.

Stronger absolute-spectrum obstruction valid with arbitrary positive heterogeneous inertia profiles: scale all I_j,M_j by tau in (0,1], keeping equilibrium, K,kappa fixed. In reordered coordinates q=(delta b,delta t), p=(delta P,delta p), H has blocks V,C; C^T,D0+tau^(-1)D, D=diag(1/I_base,1/M_base)>0. V is positive because initial full H>0. Set p=sqrt(tau) p' and time u=t/sqrt(tau). Exact rescaled linear equations q'=D p'+sqrt(tau) C^T q+tau D0 p', p'=-V q-sqrt(tau) C p'. Limit is ordinary positive harmonic oscillator with squared frequencies eigenvalues D^(1/2)V D^(1/2)>0. By continuity of finite matrix eigenvalues every physical frequency diverges proportional to tau^(-1/2), while stationary current and static flux response are exactly fixed. Energetic stability persists as inverse inertia increases. Thus positivity, neutrality, fixed flux susceptibility and conserved Gauss charge do NOT fix even one finite absolute frequency in this class when inertia can vary; this does not exclude self-selected kinetic scales, protected ratios, other continuum models or an RH-specific physical law. Uniform sector formula already shows its ratio can vary without changing static readouts.

## Executed certificate
Local container Python NumPy/SciPy with OPENBLAS_NUM_THREADS=1. 108 positive Hessians and modal weight calculations, 324 driven resolvent comparisons, 36 uniform antiresonance checks, 48 scaled-spectrum calculations (12 parameter sets x 4 scales), generic power-law and seeded random inertia controls. Maximum relative static moment error 6.394884621840902e-14; second moment error 1.5210055437364645e-14; normalized dynamic response error 7.859145317257552e-14; current identity error 2.806782584130474e-15; uniform formula error 5.355754158788761e-16; normalized antiresonance residual 4.3856954771503614e-12. Smallest full-spectrum positive frequency growth factors between tau=1 and .001 ranged 40.40763946578175 to 65.04075741520917. All assertions passed. No nonlinear forced experiment, noise, damping, laboratory evidence or independent CI. Sizes, K,kappa, masses, torque frequencies and seed investigator-selected without fitting, not native Cathedral constants. Positive energy and exact moments are standard Hamiltonian response techniques applied to this specific prepared branch; not a substantial new fundamental physical discovery.

### Reproduction (executed)
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigh, solve
rng=np.random.default_rng(411203)
def model(N,I,M,K,kap):
    n=1/N;k=2*np.pi/N
    F=brentq(lambda f:4*n*n*np.cos(k+f/N)*np.sin(k+f/N)/K+kap*np.sin(f),-np.pi/2,0)
    b=k+F/N;c=np.cos(b);s=np.sin(b);E=np.eye(N);B=E-np.roll(E,1,axis=0);R=np.roll(E,-1,axis=0)
    a=4*n*n*np.cos(2*b)/K;d=2*n*s;A=4*n*n*c*c/K+N*kap*np.cos(F)
    bb=a*E+kap*np.cos(F)*np.ones((N,N));bp=2*n*np.sin(2*b)/K*(E+R)@B
    pp=np.diag(1/I)-2*c*c/K*B.T@(R+R.T)@B
    Hr=np.block([[bb,bp],[bp.T,pp]]);L=np.c_[-d/K*E,c/K*(E+R)@B]
    H=np.zeros((4*N,4*N));H[:2*N,:2*N]=Hr+K*L.T@L;H[:2*N,2*N:3*N]=-K*L.T;H[2*N:3*N,:2*N]=-K*L;H[2*N:3*N,2*N:3*N]=K*E;H[3*N:,3*N:]=np.diag(1/M)
    Z=0*E;J=np.block([[Z,E,Z,Z],[-E,Z,Z,Z],[Z,Z,Z,E],[Z,Z,-E,Z]])
    l=np.r_[np.ones(N),np.zeros(3*N)];g=H@l-N*kap*np.cos(F)*l
    q=2*np.pi*np.arange(1,N)/N;AA=(2-2*np.cos(q))*(2*c*c/K*np.cos(q)+np.sin(2*b)**2/(2*K*np.cos(2*b))*(2+2*np.cos(q)))
    ic=1/(2*AA.max());return H,J,l,g,a,A,d,ic,F
max0=max2=maxdyn=maxcurrent=maxuni=maxzero=0.; rows=0;uniform=0;scaling=[]
for N in [8,10,14,20]:
 for K,kap in [(1.,.4),(.7,.8),(1.5,.25)]:
  *_,ic,F=model(N,np.ones(N),np.ones(N),K,kap)
  for typ in ['uniform','power','random']:
   I0={'uniform':np.ones(N),'power':np.arange(1,N+1.)**.5,'random':rng.uniform(.5,2,N)}[typ];I0/=I0.max()
   M0={'uniform':np.ones(N),'power':np.arange(1,N+1.)**.4,'random':rng.uniform(.5,2,N)}[typ]
   for scale in [.02,.2,.8]:
    I=scale*ic*I0;M=M0/(3*scale)
    H,J,l,g,a,A,d,_,F=model(N,I,M,K,kap);ev,U=eigh(H);assert ev[0]>0
    S=(U*np.sqrt(ev))@U.T;v=solve(S,l,assume_a='pos');Q=S@J@S;w,V=eigh(1j*Q);weight=abs(V.conj().T@v)**2
    chi=N/(a+N*kap*np.cos(F));m2=np.sum(1/I)
    e0=abs(weight.sum()/chi-1);e2=abs(np.dot(weight,w*w)/m2-1);max0=max(max0,e0);max2=max(max2,e2);assert max(e0,e2)<2e-9
    ec=abs(g@solve(H,l,assume_a='pos')-a*chi)/max(1,abs(a*chi));maxcurrent=max(maxcurrent,ec);assert ec<1e-9
    for z in [.13,.7,3.]:
     x=solve(z*np.eye(4*N)-J@H,-J@l);p=l@x;pred=np.dot(weight,w*w/(z*z+w*w));ed=abs(p-pred)/max(1,abs(p));maxdyn=max(maxdyn,ed);assert ed<1e-9
     ec=abs(g@x-(N-N*kap*np.cos(F)*p-z*np.sum(x[N:2*N])))/max(1,N);maxcurrent=max(maxcurrent,ec);assert ec<1e-9
     if typ=='uniform':
      pred=N*(K+M[0]*z*z)/((A+I[0]*z*z)*(K+M[0]*z*z)-d*d);eu=abs(p-pred)/max(1,abs(p));maxuni=max(maxuni,eu);assert eu<1e-9
    if typ=='uniform':
     om=np.sqrt(K/M[0]);xz=solve(1j*om*np.eye(4*N)-J@H,-J@l);ez=abs(l@xz)/chi;maxzero=max(maxzero,ez);assert ez<1e-7
     uniform+=1
    rows+=1
  mins=[]
  for tau in [1,.1,.01,.001]:
   H,J,l,g,a,A,d,_,F=model(N,np.full(N,.3*ic*tau),np.full(N,tau),K,kap);e,U=eigh(H);S=(U*np.sqrt(e))@U.T;w=eigh(1j*S@J@S,eigvals_only=True);mins.append(w[2*N])
  assert mins[-1]>10*mins[0];scaling.append(mins[-1]/mins[0])
print('rows',rows,'uniform',uniform,'max_rel_static',max0,'max_rel_m2',max2,'max_dynamic',maxdyn,'max_current',maxcurrent,'max_uniform',maxuni,'max_zero',maxzero,'minimum frequency growth factors',min(scaling),max(scaling))
~~~

Physical discriminator: prepare the same winding state and measure the independent loop flux, matter circulation and small applied torque. Vary inertia while holding the elastic and magnetic potential calibration fixed. The static flux response and current stay fixed but full bright resonances move; in uniform material the flux notch moves exactly with inverse square root of elastic mass. Fit no arithmetic targets; compare absolute frequency and ratios separately. Real damping broadens the lossless spectral lines and may lift the exact notch; no claim for damped response. This is a falsification of inferring a unique absolute logarithmic spectrum from signed neutrality and energy positivity in this class, not of RH as physics.

RESUME HERE: manager audit requested. PCE41 pays M42 rotor observable/exclusion handoff. Do not repeat parameter sweeps on this ring absent a new independent dynamical scale. Next distinct candidate: independently generated scale from a locally conserving continuum field with a fixed physical clock and nontrivial closed-path composition, after checking other lanes; or manager's latest assignment. No user-facing routine notification. P1/G1 OPEN.
