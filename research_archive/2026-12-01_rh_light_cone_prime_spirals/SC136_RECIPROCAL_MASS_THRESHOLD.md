# SC136 — reciprocal two-field broadband conversion: invariant mass threshold and phase-independent secular coefficient

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite Galerkin identities and local numerical experiment. P1/G1 OPEN. Manager handoff in this computation-owned file, no board edit. Preflight AGENTS, continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897, BOARD 8939bc66, SPIRAL_COMPUTATION b5cf0ec0, and SC135 74e87728d202df8105a997812968202e50950dc5 inspected. Prior SC133–135 diatomic conversion, M109 spatial phase matching and M136 scalar field onset adjacent; here two distinct massive fields with common characteristic speed and no optical pump, and a secular temporal conversion coefficient fixed by invariant mass. Avoid retired delay, Fibonacci mass-ordering and diatomic rectification routes. Not a literature-priority claim. Full historical transcripts and auxiliary records not exhaustively recovered; no native CI claim.

## Model and analytic prediction

Use dimensionless x,t with light-field rest frequency and common wave speed set to one (physical time unit 1/omega0, length c/omega0). Field amplitudes in a fixed reference unit, energy density in the corresponding calibrated stiffness unit. In the continuum the reciprocal real-field Hamiltonian per length is

H = mean[(U_t²+V_t²+U_x²+V_x²+V²+M²(U+g V²/M²)²)/2].

M>0 is a dimensionless ratio of rest angular frequencies; g is a dimensionless cubic interaction coefficient, not a fit. Square completion ensures nonnegative energy. Equations U_tt=U_xx-M²U-g V², V_tt=V_xx-V-2gUV-2g²V³/M². Periodic Galerkin version orthogonally projects every nonlinear force and exactly conserves the restricted H. In the continuum energy current is -U_t U_x-V_t V_x; direct substitution yields local continuity. Galerkin projection is not local, so no strict finite-cutoff local flux assertion. No prime or zeta frequencies in model.

Prepare U=U_t=0 and a broadband right-traveling light field at g=0:
V0=sum_(k in S) A_k cos(kx-omega_k t+theta_k), omega_k=sqrt(1+k²).
For fixed finite S, cutoff and observation time, finite ODE smooth analytic dependence on g near zero and symmetry (g,U)->(-g,-U) imply U=g U1+O(g³), V=V0+O(g²), also for velocities. H_heavy/g² approaches E1=mean[(U1_t²+U1_x²+M²U1²)/2]. U1 solves forced linear Klein-Gordon equation with source -V0², zero initial data. This is a perturbation of autonomous reciprocal equations, not an externally driven nonlinear simulation. Fixed-time expansion only; cannot exchange g->0 and t->infinity.

For positive frequency waves with momenta k,l, write k=sinh a, l=sinh b, omega_k=cosh a, etc. The sum-frequency invariant mass squared is
(omega_k+omega_l)²-(k+l)²=2+2cosh(a-b)>=4.
The difference-frequency invariant is 2-2cosh(a-b)<=0. Hence no quadratic on-shell conversion into the heavy field for M<2, regardless of initial phases. At M=2 only equal momenta can generate an on-shell heavy wave, with momentum 2k. For M>2 relative rapidity is fixed by cosh(a-b)=(M²-2)/2, not by golden ratio, log primes or fitted data. For a fixed finite input support, nonresonant forced response is bounded for all time at leading order, but the detuning can shrink with cutoff; no uniform bound claimed. In continuum the equality threshold is Lorentz invariant before periodic boundary and truncation. At M>2 a suitable pair is possible, but a discrete finite support need not contain one.

At M=2 the source for each distinct k has resonant term -A_k² cos(2kx-2omega_k t+2theta_k)/2. The resonant heavy field is A_k² t sin(2kx-2omega_k t+2theta_k)/(4 Omega_(2k)) plus bounded homogeneous corrections, with Omega_(2k)=2omega_k. (Sign follows from differentiation; equivalently complex amplitude C=t exp(-iOmega t)/(4iOmega) times A_k², plus homogeneous term.) Orthogonality of distinct positive k yields
lim_(t->infinity) E1(t)/t² = sum_k A_k⁴/32.
The finite sum of nonresonant terms and homogeneous correction contributes O(t) or O(1) to E1, not its t² coefficient. Thus golden and phase-scrambled matched amplitudes have exactly identical leading secular conversion, even when transient heavy energies differ substantially due to near resonance. The coefficient is controlled by concentration of initial amplitudes, not by arithmetic. For M<2 all E1 bounded. For M>2 and no matched pair, same statement at fixed S. This secular prediction concerns the order-g coefficient system, not indefinite t² growth of the exact conserved Hamiltonian. Exact dynamics must eventually depart from this approximation at nonzero g.

Bench discriminator: independently calibrate two field dispersion branches with common c, rest frequencies, cubic coupling, and launch matched-energy right-traveling broadband pulses (periodic resonator approximates the model). Measure generated heavy-branch second-harmonic mode and initial weak-conversion coefficient versus independently varied rest-frequency ratio; below 2 no exactly resonant pair; at 2 same-momentum doubling; above 2 only pairs satisfying invariant mass matching. Finite linewidth, preparation, dispersion deviations, finite duration, losses and nonlinear frequency shifts can blur threshold. Vary power envelope and scramble phases separately. No inference about primes or RH.

## Executed results

Local Python NumPy/SciPy /tmp/sc136.py; 14 full reciprocal velocity-Verlet integrations (7 controls times two steps), with corresponding driven leading-order integrations, and 48 direct finite-sum evaluations plus independent DOP853 single-mode forced benchmark. Ran first integration batch twice; same deterministic output, not independent replication. N=64, Galerkin K=8, T=40, m=1, input k=1..4, g=.005 or .0025, dt=.02,.01. Dealiasing for energy and projected nonlinear force: product degree <=4K=32<N, so discrete grid mean equals exact periodic integral and retained nonlinear coefficients are unaliased. Input free light energy exactly 1 by normalization, full energy differs by positive quartic preparation term (max 5.68e-7). All programmed assertions succeeded. One random seed, finite bandwidth, finite simulation times, selected material coefficients and prepared traveling waves; no lab, infinite-bandwidth theorem, or independent full nonlinear integrator. Full equations time-step error does not vanish on halving coupling; scaled leading approximation error here dominated in part by propagation phase discretization, so no g² error scaling claimed from these runs.

Fine endpoint energies, peak, relative drift and endpoint refinement (coarse vs fine):
golden M2 g.005: endpoint/peak 6.745308183e-5, drift 5.42903e-8, refinement 6.70768e-7
non-golden M2: 8.147514606e-5, drift 5.42741e-8, refinement 6.10152e-7
random M2: 9.638986089e-5, drift 5.42606e-8, refinement 1.02622e-6
power M2: .0003659453434, drift 2.54049e-8, refinement 1.87462e-6
random M1.5: endpoint 2.653355260e-6, peak 8.897922425e-6, drift 5.42841e-8, refinement 3.85859e-7
random M3: endpoint 8.031991912e-7, peak 2.389735553e-6, drift 5.49046e-8, refinement 3.11386e-8
random M2 g.0025: endpoint/peak 2.409984117e-5, drift 5.44074e-8, refinement 2.56569e-7.
Maximum independent single-mode analytic vs DOP853 amplitude difference 1.3310121713e-10.

Direct finite sum E1/t² at t=40,400,4000,40000 (not full nonlinear simulations):
golden M2 .001680374983,.000705636267,.000434452536,.000431880003
non-golden M2 .002031417092,.000750334286,.000436275800,.000432678850
random M2 .002400794552,.000776733808,.000438297849,.000433325343
power M2 .009136623720,.004729937569,.004592839174,.004585101225.
Exact secular coefficients .0004325259515570934 (first three), .004584104557504496 (power). At t=40000 all threshold rows within 1%; detuned rows E1/t² <2.24e-10. Minimum nonresonant |Omega-|nu|| = .1068009532 (M1.5), .005273396506 (M2), .2936327069 (M3), explaining why transient M2 energies do not yet exhibit the limiting coefficient at t=40. These results demonstrate ordinary relativistic dispersion phase matching, not spontaneous arithmetic or a fundamental discovery.

## Exact replay source

~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=64; K=8; T=40.; x=2*np.pi*np.arange(N)/N; k=np.fft.fftfreq(N,1/N); keep=abs(k)<=K
phi=(1+np.sqrt(5))/2; modes=np.arange(1,5); w=np.sqrt(1+modes*modes)

def project(a): return np.fft.ifft(np.fft.fft(a)*keep).real

def lap(a): return np.fft.ifft(-k*k*np.fft.fft(a)*keep).real

def initial(kind):
    phases={'golden':2*np.pi*modes*modes/phi**2,'non-golden':2*np.pi*modes*modes/np.sqrt(2),'random':np.random.default_rng(136).uniform(0,2*np.pi,4),'power':np.random.default_rng(136).uniform(0,2*np.pi,4)}[kind]
    a=np.ones(4) if kind!='power' else 1/modes.astype(float)
    a=a/np.sqrt(np.sum(a*a*w*w)/2)
    q=modes[:,None]*x+phases[:,None]
    return a, (a[:,None]*np.cos(q)).sum(0),(a[:,None]*w[:,None]*np.sin(q)).sum(0)

def run(kind,M,g,dt):
    a,v,p=initial(kind); u=np.zeros(N); q=u.copy(); U=u.copy(); P=u.copy()
    # U is the first-order driven heavy field, driven by exact free light wave
    phase=np.angle(np.fft.fft(v)[modes]);
    def free(t): return (a[:,None]*np.cos(modes[:,None]*x+phase[:,None]-w[:,None]*t)).sum(0)
    def acc(u,v): return lap(u)-M*M*u-g*project(v*v),lap(v)-v-project(2*g*u*v+2*g*g/M**2*v**3)
    def lin(U,t): return lap(U)-M*M*U-project(free(t)**2)
    def en(u,q,v,p): return np.mean(q*q+p*p-u*lap(u)-v*lap(v)+v*v+M*M*(u+g*v*v/M**2)**2)/2
    def he(u,q): return np.mean(q*q-u*lap(u)+M*M*u*u)/2
    e0=en(u,q,v,p); drift=peak=err=0.; t=0.; b,c=acc(u,v); D=lin(U,0)
    for i in range(round(T/dt)):
        q+=dt*b/2; p+=dt*c/2; P+=dt*D/2; u+=dt*q; v+=dt*p; U+=dt*P; t=(i+1)*dt
        b,c=acc(u,v); D=lin(U,t); q+=dt*b/2; p+=dt*c/2; P+=dt*D/2
        if (i+1)%round(.2/dt)==0:
            drift=max(drift,abs(en(u,q,v,p)/e0-1)); peak=max(peak,he(u,q)); err=max(err,np.sqrt(np.mean((u/g-U)**2+(q/g-P)**2)))
    return np.array([e0,drift,peak,he(u,q),he(U,P),err,np.sum(a**4)/32*T*T])

if __name__=='__main__':
    cases=[(s,2.,.005) for s in ('golden','non-golden','random','power')]+[('random',1.5,.005),('random',3.,.005),('random',2.,.0025)]
    for kind,M,g in cases:
        a=run(kind,M,g,.02); b=run(kind,M,g,.01)
        assert b[1]<.003 and abs(a[3]-b[3])<2e-5
        print(kind,M,g,'fine E0 drift peak end leading_end scaled_error secular_prediction',*b,'end refinement',abs(a[3]-b[3]),flush=True)
    # Exact independent single-mode forced field benchmark: resonance k=2, M=2.
    # u1 spatial harmonic amplitude solves complex equation C''+Omega²C=-exp(-iOmega t)/2.
    O=2*np.sqrt(5); t=np.linspace(0,T,401)
    s=solve_ivp(lambda t,y:[y[1],-O*O*y[0]-.5*np.exp(-1j*O*t)],(0,T),[0j,0j],t_eval=t,rtol=1e-11,atol=1e-12,method='DOP853')
    # C=e^-iOt * (t/(4iO)) plus homogeneous correction for zero initial velocity.
    C=t*np.exp(-1j*O*t)/(4j*O)-np.sin(O*t)/(4j*O*O)
    e=max(abs(s.y[0]-C)); print('analytic_vs_DOP853',e); assert s.success and e<1e-8

def exact_leading(kind,M,t):
    a,v,p=initial(kind); phase=np.angle(np.fft.fft(v)[modes]); ks=np.r_[modes,-modes]; ws=np.r_[w,-w]; cs=np.r_[a*np.exp(1j*phase),a*np.exp(-1j*phase)]/2
    u=np.zeros(2*K+1,complex); q=u.copy(); det=[]
    for i in range(8):
      for j in range(8):
        l=ks[i]+ks[j]; nu=ws[i]+ws[j]; O=np.sqrt(M*M+l*l); z=np.exp(-1j*nu*t); den=O*O-nu*nu
        if abs(den)<1e-10:
            F=t*z/(2j*nu)-np.sin(O*t)/(2j*nu*O)
            G=(z-np.cos(O*t))/(2j*nu)-t*z/2
        else:
            det.append(abs(O-abs(nu)))
            F=-(z-np.cos(O*t)+1j*nu/O*np.sin(O*t))/den
            G=-(-1j*nu*z+O*np.sin(O*t)+1j*nu*np.cos(O*t))/den
        u[l+K]+=cs[i]*cs[j]*F; q[l+K]+=cs[i]*cs[j]*G
    E=np.sum(abs(q)**2+(M*M+np.arange(-K,K+1)**2)*abs(u)**2)/2
    return E, E/t**2, np.sum(a**4)/32, min(det)

if __name__=='__main__':
  for kind in ('golden','non-golden','random','power'):
    for M in (1.5,2.,3.):
      vals=[exact_leading(kind,M,t) for t in (40.,400.,4000.,40000.)]
      print('exact',kind,M,'E/t²',[round(v[1],12) for v in vals], 'threshold coef, gap',*vals[-1][2:],flush=True)
      if M==2: assert abs(vals[-1][1]/vals[-1][2]-1)<.01
      else: assert vals[-1][1]<1e-8
~~~

RESUME HERE: distinguish finite-support secular law from continuum threshold where near-collinear rapidity pairs accumulate and there is no uniform detuning gap. Derive continuum packet asymptotic with independently fixed dispersion and matched-energy power/random controls, rather than another parameter sweep of finite prepared spectra. No claim of new RH-related physics; independent audit requested on sign, phase averaging, energy normalization, limits. No user notification warranted. Prior research, protected workflows, board and schedules unchanged.
