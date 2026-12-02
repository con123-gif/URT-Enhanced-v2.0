# PCE16 — causal polarization conversion, dark frequencies and split wavefronts
2026-12-02 UTC. Manager handoff P-M17: retarded cross-polarization flux with independently unequal speeds, scalar control. Read root AGENTS.md, docs/CONTINUITY_PROTOCOL.md, current BOARD.md (through P-M17), CONE_ENERGY.md and PCE15 source via 4660b4cb3c6fa30a0e1272bc7055dd55adfb3811. P-M17 accepts PCE15 finite static determinant sign reversal, not its asymptotics; the current calculation is a distinct retarded experiment, not an inference of signals from static vacuum energy. Recovered present conversation; earlier complete transcripts and unrelated Cathedral research queues not freshly read. No old physical gates, files, workflows or schedules changed.

## Independent physical system and conservation
Two real transverse displacement fields u_j(x,t) in an infinite 1D guide, positive densities rho_j and tensions C_j, speeds c_j=sqrt(C_j/rho_j), equal mechanical impedance Z=sqrt(C_j rho_j). Equal Z does not impose equal speeds: rho_j=Z/c_j and C_j=Z c_j. Place two positive pin springs of stiffness kappa at x=0,L; each acts on one rank-one projection P=e_+ e_+^T, Q=e_- e_-^T, e_+=(1,1)/sqrt(2), e_-=(1,-1)/sqrt(2). P+Q=I and PQ=0. They commute as local matrices, but generally neither commutes with unequal-speed propagation. No primes, zeta, golden ratio or desired frequencies entered the model. Hamiltonian H=integral sum_j (rho_j u_j,t^2+C_j u_j,x^2)/2 dx + kappa (u(0)^T P u(0)+u(L)^T Q u(L))/2. Both terms positive; field flux -sum C_j u_j,t u_j,x, outward balance at each defect includes the time derivative of spring energy. For a mass-defect control replace the two spring terms with m/2 times the projected squared velocities (kinetic energy); point mass m>0, no external damping. At an interface u continuous, jump in diag(C_j) u_x is kappa P u, or m P u_tt. Work equals change in stored defect energy. For a traveling velocity waveform v in either polarization, energy flux magnitude Z v^2. Same Z makes simple Euclidean scattering unitarity appropriate. Length, speed, impedance and coupling are independent material parameters. Use time unit t0, length unit ell, Z unit Z0; numerical b=1.3 for spring means kappa/(2Z)=1.3/t0; mass control means m/(2Z)=1.3 t0.

## Exact causal transmission
Laplace variable s (Re s>0), input zero initial conditions. Right traveling displacement exp(-s x/c_j), left exp(+s x/c_j). Interface matching gives local reflection R1=-fP, R2=-fQ, transmission Tj=I+Rj, where f=b/(s+b), b=kappa/(2Z)>0, or f=b s/(1+b s) with b=m/(2Z)>0 for the mass control. Each single-site scattering matrix is unitary on s=i omega (including both left and right leads) because Re f=|f|^2 there. D=diag(x,y), x=exp(-s tau1), y=exp(-s tau2), tau_j=L/c_j. Summing repeated returns, internal right-going amplitude A=T1 input+R1 D R2 D A, total transmission T=T2 D (I-R1 D R2 D)^(-1) T1. For Re s>0, |f|<1 and ||D||<1, so convergent geometric series, giving causal propagation and a stable transfer. On finite nonzero real frequencies |f|<1, hence invertible there as well. Incoming power equals reflected plus transmitted power, by local flux balance (and no time-averaged energy accumulation). Direct 2x2 multiplication yields the exact cross-polarization amplitude
```
T21(s)= f (x-y) (2-f+f*x*y)/(4-f^2*(x-y)^2).
```
T12=-T21 with chosen common reference planes for left-to-right transfer (reciprocity instead compares right-to-left transposed transfer). With equal speeds x=y, cross transmission vanishes identically for arbitrary f, including the time-domain pulse. More generally for any common rotation of complementary projectors the equal-speed transmitted matrix is D(1-f)I since PQ=0. For unequal speeds the difference appears without any change in bare spring energy. For nonzero finite real omega numerator factor 2-f+fxy cannot vanish because |f(1-xy)|<2; denominator cannot vanish because |f(x-y)|<2. Hence exact nonzero dark frequencies omega |tau2-tau1|=2*pi*n, n positive, equally spaced; not a logarithmic or prime hierarchy. This is a signed amplitude cancellation; individual path powers need not vanish. It is ordinary differential transit-time interference, and adjustable by speed or distance. Even at fixed geometry, low-frequency conversion power is different for two equally conservative defect laws:
spring T21(s)=s*(tau2-tau1)/2+O(s^2), mass T21(s)=b*s^2*(tau2-tau1)/2+O(s^3).
Thus spring power proportional omega^2, mass power omega^4. The absolute exponent is constitutive, not fixed by positive energy or two polarizations.

## Retarded observable: causal early conversion
For tau1<tau2, the first direct traversal is T2 D T1, with off-diagonal f(1-f/2)(x-y)/2. For springs the causal impulse kernel of f(1-f/2)/2 is g(t)=(b/2-b^2*t/4) exp(-b*t) for t>=0 and zero earlier. Inverse Laplace transform gives g(t-tau1)-g(t-tau2). Every further internal round trip traverses the distance L at least three times (possibly in different channels), so no such term before 3*tau1. Consequently for tau1<t<min(tau2,3*tau1) cross velocity is exactly (g*v_in)(t-tau1), where v_in is a causal incident channel-1 velocity. For a nonnegative smooth nonzero pulse shorter than this window there is strictly positive early cross energy (g positive near 0). With equal speeds the complete cross transmission instead vanishes at all times. No signal arrives before tau1. Signed interference cannot remove early information that has already propagated at the faster speed; cancellation at isolated frequencies is not a causal ban on conversion. Compare the scalar single-channel guide, which has no independent cross observable, and the aligned P=diag(1,0), Q=diag(0,1) control, for which all matrices diagonal even when the speeds differ. These exact controls are not physical evidence for arithmetic or a counterexample to RH. The signed response is distinct from PCE15's static conditional energy. No continuum quantum ground-state assertion here.

## Executed local numerical certificate
NumPy/SciPy in local container, exit 0. Independent 8x8 matching of displacement and derivative at both interfaces versus multiple-reflection matrix: 744 cases (2 defect laws, 12 delay pairs per law, 31 log-spaced frequencies). Included equal delays, 1.5/2/2.7 ratios, seeded random continuous delay controls. Maximum amplitude discrepancy 2.625544e-15; flux matrix error 1.332282e-15; explicit T21 formula error 6.768896e-16. Another 160 cases with 20 seeded random common rotations (complementary axes), 2 delay pairs, 4 frequencies: matching discrepancy 7.021667e-16, flux error 7.771562e-16, equal-speed cross amplitude <=1.493396e-16; unequal-speed cross powers range 4.43793e-7 to .2221975. Ordinary power-law constitutive controls: low-frequency |T21|/omega (spring) and |T21|/omega^2 (mass) at omega=1e-4, delay pair (1,2), respectively .499999985668 and .650000006912, exact asymptotic .5 and .65. No fitted exponents.

Independent causal characteristic recursion with delayed incident velocity, linear-interpolation integration of local spring memory, compact sin^2 pulse of duration .2 time units, b=1.3, tau=(1,2) or (1,1), 9 time units. Three resolutions each (dt=.004,.002,.001). Before earliest possible arrival cross amplitude exactly zero on grid. Unequal-speed early energy fraction E_cross(t in [1,2))/E_inc=.01224908394,.01225077547,.01225143387 respectively. Maximum difference from direct analytic front using simple rectangle convolution .001303735,.000650934,.000325233 (first-order convergence of this comparison); peak cross velocity .0553944,.0554030,.0554084. Equal-speed maximum cross velocities 2.78e-17,4.51e-17,8.33e-17. Pulse calculation finite and numerical, exact front proven separately. No claim of high-frequency cutoff independence for actual materials or numerical validation of all times.

Reproduction (executed):
~~~python
import numpy as np
from math import pi
from scipy.linalg import solve
P=np.array([[1.,1.],[1.,1.]])/2; Q=np.eye(2)-P; I=np.eye(2)
rng=np.random.default_rng(20261202)
def calc(s,t,b,kind='spring',P=P,Q=Q):
    f=b/(s+b) if kind=='spring' else b*s/(1+b*s)
    D=np.diag(np.exp(-s*np.array(t))); R1=-f*P; R2=-f*Q; T1=I+R1; T2=I+R2
    A=solve(I-R1@D@R2@D,T1); return R1+T1@D@R2@D@A,T2@D@A
def match(s,t,b,kind,P,Q):
    D=np.diag(np.exp(-s*np.array(t)));Di=np.diag(1/np.diag(D)); O=np.zeros((2,2));v=2*b if kind=='spring' else 2*b*s*s
    M=np.block([[I,-I,-I,O],[-s*I-v*P,-s*I,s*I,O],[O,D,Di,-I],[O,s*D,-s*Di,-s*I-v*Q]])
    out=solve(M,np.vstack([-I, v*P-s*I,O,O]));return out[:2],out[6:]
err=flux=closed=0.;count=0
for kind in ['spring','mass']:
 for t in [(1,1),(1,1.5),(1,2),(1,2.7)]+[tuple(rng.uniform(.5,3,2)) for _ in range(8)]:
  for w in np.geomspace(.003,20,31):
   s=1j*w;b=1.3; R,T=calc(s,t,b,kind);r,u=match(s,t,b,kind,P,Q)
   err=max(err,np.max(abs(R-r)),np.max(abs(T-u)));flux=max(flux,np.max(abs(R.conj().T@R+T.conj().T@T-I)))
   f=b/(s+b) if kind=='spring' else b*s/(1+b*s);x,y=np.exp(-s*np.array(t));theory=f*(x-y)*(2-f+f*x*y)/(4-f*f*(x-y)**2)
   closed=max(closed,abs(T[1,0]-theory));count+=1
assert max(err,flux,closed)<1e-10
print('interface',count,'errors',err,flux,closed)
err2=flux2=0; eq=0; random_vals=[]
for angle in rng.uniform(0,pi,20):
 e=np.array([np.cos(angle),np.sin(angle)]);p=np.outer(e,e);q=I-p
 for t in [(1,1),(1,2)]:
  for w in [.1,.7,2.3,5.]:
   R,T=calc(1j*w,t,1.3,'spring',p,q);r,u=match(1j*w,t,1.3,'spring',p,q)
   err2=max(err2,np.max(abs(R-r)),np.max(abs(T-u)));flux2=max(flux2,np.max(abs(R.conj().T@R+T.conj().T@T-I)))
   if t==(1,1):eq=max(eq,abs(T[1,0]))
   else:random_vals.append(abs(T[1,0])**2)
assert max(err2,flux2,eq)<1e-10
print('rotation 160',err2,flux2,eq,'range',min(random_vals),max(random_vals))
for kind in ['spring','mass']:
 for w in [1e-2,1e-3,1e-4]:
  R,T=calc(1j*w,(1,2),1.3,kind); p=1 if kind=='spring' else 2;target=.5 if kind=='spring' else .65
  print('low',kind,w,abs(T[1,0])/w**p,target)
  if w==1e-4:assert abs(abs(T[1,0])/w**p/target-1)<1e-5
def time_run(dt,tau):
 b=1.3; N=round(9/dt)+1;t=np.arange(N)*dt; ds=np.rint(np.array(tau)/dt).astype(int); assert np.max(abs(ds*dt-tau))<1e-12
 inp=np.zeros((N,2));mask=(t>0)&(t<.2);inp[mask,0]=np.sin(pi*t[mask]/.2)**2
 A=np.zeros_like(inp);B=A.copy();T=A.copy();R=A.copy();y1=np.zeros(2);y2=np.zeros(2);z=np.exp(-b*dt);prev1=np.zeros(2);prev2=np.zeros(2)
 wcur=1-(1-z)/(b*dt);wprev=1-z-wcur
 for n in range(N):
  back=np.array([B[n-d,j] if n>=d else 0 for j,d in enumerate(ds)])
  forth=np.array([A[n-d,j] if n>=d else 0 for j,d in enumerate(ds)])
  a=inp[n]+back;c=forth
  y1=z*y1+wprev*prev1+wcur*a;y2=z*y2+wprev*prev2+wcur*c;prev1=a;prev2=c
  A[n]=inp[n]-P@y1;R[n]=back-P@y1;B[n]=-Q@y2;T[n]=forth-Q@y2
 tt=t;kernel=(b/2-b*b*tt/4)*np.exp(-b*tt);conv=np.convolve(inp[:,0],kernel)[:N]*dt;pred=np.zeros(N);pred[ds[0]:]+=conv[:N-ds[0]];pred[ds[1]:]-=conv[:N-ds[1]]
 early=(t>=tau[0])&(t<min(tau[1],3*tau[0]));pre=t<min(tau)
 residual=np.max(abs(T[early,1]-pred[early]),initial=0);before=np.max(abs(T[pre,1]),initial=0)
 energy=np.sum(T[early,1]**2)*dt;tot=np.sum(inp[:,0]**2)*dt
 print('pulse',dt,tau,'error',residual,'before',before,'early fraction',energy/tot,'peak',np.max(abs(T[:,1])))
 assert before<1e-14
 if tau[0]==tau[1]:assert np.max(abs(T[:,1]))<1e-12
 else:assert residual<.002 and energy/tot>.001
 return residual,energy/tot
for dt in [.004,.002,.001]:
 time_run(dt,(1.,2.));time_run(dt,(1.,1.))
~~~

## Physical prediction and manager handoff
Independently calibrate two guide speeds, matched impedances, length, point-spring coefficients and input pulse shape. In a reciprocal two-channel transmission apparatus, measure polarization-resolved velocity and integrate flux in the window after fast travel and before slow travel or first round trip. For reduced parameters above, predict approximately 1.225% of incident energy in that early cross window; equal-speed or aligned-axis control predicts zero. Independently measure dark frequencies 2*pi*n/|tau2-tau1| and shift them by changing L with all defect constants held fixed. Finite bandwidth, loss, impedance mismatch, material dispersion, finite-size defects and detector response matter; no laboratory measurements. Not a novel fundamental discovery: a scoped constructive counterexample to inferring neutral spectra from conservative energy or static mixing. Arithmetic hierarchy absent. PCE15 static sign not disproved; it is not a causal propagation statement. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact transfer and scoped experiment; independent audit pending. P1 OPEN. Recommend retire this fixed passive scattering family as a direct arithmetic generator: the only exact dark frequency spacing is tunable differential travel time. Next if manager allocates: independently moving polarization axes with reciprocal mechanical torque and energy exchange (not prescribed modulation), derive dynamical selection of travel-time ratios before attempting any arithmetic comparison. No routine user notification.
