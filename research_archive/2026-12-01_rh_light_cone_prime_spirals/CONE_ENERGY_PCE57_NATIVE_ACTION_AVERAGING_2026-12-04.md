# PCE57 — finite native string: action confinement on nonlinear timescales

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the fixed-cutoff averaging result; local numerical certificate executed; independent audit pending. P1/G1 OPEN. Direct continuation of PCE56, commit aeb16fa9f2d095e55356d4dd193323547d2cd60a, full diff read, and its PCE55 source 4700a2ca94e7158b735609e747d5cd3f3d9ee9b3. Preflight AGENTS, continuity, research state/log/protocol, CONE_ENERGY blob 66f5f61a, BOARD d2a59d12 (M60 native rotor/action leakage assignment), separate Cathedral CI summary 8b7a8451 (not this certificate). Recovered conversation summaries from 30 Nov–1 Dec on cone coordinates and echo, and later geometry/action experiments; full historical raw receipts and auxiliary records incomplete. Use native modal oscillator actions rather than adding an independent rotor system. All parameters are investigator-selected controls, not fitted. No old gates, queue, schedules or protected files changed. Manager: audit fixed-time averaging and action bound below. No literature novelty claim.

## Exact model and finite-time averaging theorem

Same normalized extensible string as PCE56, x in [0,pi], H=< (u_t²+mu*w_t²+u_x²+kappa*(w_x+u_x²/2)²)/2 > with <>=2/pi integral. Fixed odd transverse sine indices j<=N, all even axial indices through 2N, mu=kappa/c², c>2N fixed, kappa>0. Native optional bending coefficient A² B, B>=0 fixed (B=0 for bound). Write u=A sum q_j sin(jx), w=A² sum y_m sin(mx), epsilon=A², z_j=e^(ijt)(q_j+i q'_j/j), S=(sum j q_j cos(jx))²/2, e=sum m y_m cos(mx)+S. Then

q_j''+j²q_j=epsilon F_j, F_j=-kappa j <cos(jx)e sum k q_k cos(kx)> - B j^4 q_j;
y_m''+c²m² y_m=-c²m S_m;
z'_j=epsilon i exp(ijt) F_j/j.

Here S_m is the cosine coefficient (m>0). For frozen z, S_m has finite fast Fourier support l with |l|<=2N. The exact forced particular solution is
Y_m(t,z)=sum_l [-c²m/(c²m²-l²)] S_{m,l}(z) exp(-ilt).
Define the free rotating coordinate
b_m=e^(i omega_m t)[y_m-Y_m+i(y'_m-partial_t Y_m)/omega_m], omega_m=cm.
Partial_t is at fixed z. Direct differentiation using the axial ODE gives
b'_m=-e^(i omega_m t)[D_z Y_m+i D_z(partial_t Y_m)/omega_m] z',
where real derivatives act on real and imaginary parts of z. Thus (z,b)'=epsilon f(t,z,b), a polynomial in real coordinates with a finite set of fast frequencies. Reconstruct y=Y+Re(b exp(-i omega_m t)). No adiabatic axial assumption was made in this change of coordinates.

For the z equation the free b terms have frequencies j +/- k +/- omega_m, none zero since omega_m>2N; their mean is exactly zero. The zero-frequency part of z' is therefore precisely PCE56's envelope with R_{0,l}=1, R_{m,l}=-l²/(c²m²-l²) for m>0, including weak bending if B nonzero. No random-phase assumption. The averaged b equation is affine linear in b with polynomial coefficients in z because F is affine linear in b and D_zY is independent of b. Its solution is bounded on each finite slow-time interval since the averaged z conserves E=sum j²|z_j|² and hence is bounded. All exact zero-frequency terms in b must be retained; no Diophantine assumption on c.

For fixed c,N,kappa,B and bounded initial b, with z(0) fixed, and any finite tau_max, standard finite-Fourier averaging can be justified directly: on a compact neighborhood of the bounded averaged solution let G(t,U)=sum_{nu!=0} f_nu(U) exp(i nu t)/(i nu), U=(z,b). G and D_U G are bounded there (finite nonzero denominators for these fixed parameters). Integrating the oscillatory term along the exact trajectory gives epsilon[G(t,U(t))-G(0,U(0))]-epsilon integral D_U G U' dt, bounded by C epsilon for t<=tau_max/epsilon. Gronwall on slow time then gives sup norm |U(t)-Ubar(epsilon t)|<=C' epsilon. A compact-neighborhood first-exit bootstrap closes the estimate for sufficiently small epsilon. In particular native rotating amplitudes differ uniformly from the PCE56 envelope by O(A²) over t<=tau_max/A², for any bounded free scaled axial preparation, not just the particular solution. The constants are not uniform in N,c or tau_max; no infinite-time averaging assertion.

For B=0 and z_1(0)=1, others zero, PCE56 signed V conservation yields Lbar=sum_{j>=3} j²|zbar_j|² <= Lstar=(1-sqrt(1-1/(c²-1)))/2. Consequently native fractional off-fundamental quadratic energy obeys limsup_{A->0} sup_{0<=t<=tau_max/A²} L_native <= Lstar. Here L_native divides the off-fundamental quadratic transverse energy by the total quadratic transverse energy; the denominator is 1+O(A²) in normalized units. Each individual physical oscillator action is I_j=A² j|z_j|²/2 (frequency j in these dimensionless units). For the envelope, the off-fundamental action fraction f <= (L/3)/(1-L+L/3)=L/(3-2L). Thus native f <= Lstar/(3-2Lstar)+O(A²); effective action participation 1/sum (I_j/sum I)^2 <= (1-f)^(-2) (and exactly 1/[(1-f)^2+f²] for two modes). These are bounds on measured modal action, not claims of its independent conservation. Observable: measure displacements and velocities, infer calibrated quadratic modal actions and compare fixed nonlinear time window at two excitation scales; free axial phase and weak bending are controls. Arbitrary initial axial energy of order A² rather than A^4 is not covered. Laboratory verification, full continuum and uniform large-time bounds remain open.

## Native executed numerical certificate

Two transverse modes 1,3, axial 2,4,6; kappa=1, c=7 or seeded random c=8.710305231, tau 0..24, A=.4,.28,.2. 12 native integrations and four independent envelope integrations, each at 961 common slow-time sample points; cosine midpoint quadrature exact for retained polynomial projections. Free axial controls: slaved, zero, random displacement/velocity; weak positive bending j^4 dispersion control. Python NumPy/SciPy/Numba local execution, OPENBLAS_NUM_THREADS=1. Initial script failed because RHS time argument shadowed Fourier sign index; renamed argument, full final run passed without relaxing assertions. Reported weighted amplitude errors for each A in descending order:
- c=7 slaved: .02994536327, .01486165621, .007427452922; maximum sampled leakage .000326645796, .000319849012, .0003148301661, envelope .0003117909889, exact ceiling .005235746373.
- c=7 zero: .03035263555, .01500302554, .00732986446; leakage .0004269779522, .0003500670619, .0003253977556.
- random c/free: .02926245335, .01448604547, .007266349938; leakage .0002090821447, .0001726644792, .0001449006689, envelope .0001345081865, ceiling .003350372129.
- c=7 slaved B=.03: .03683878562, .01833286944, .009291188537; leakage .00006922174128, .00006375646953, .00006123376063, envelope .00005887961795. No use of B=0 ceiling as a theorem in bending case.
Maximum native relative Hamiltonian drift 2.24e-8; error ratios between consecutive amplitudes 1.973 to 2.047, consistent with A² (amplitude squared ratios 2.041 and 1.96). Nine unbent cases below envelope ceiling at all sampled times; this finite observation is separate from averaging theorem. Sampled maxima not continuous-time certificates, no tolerance convergence scan. No prime, zeta or golden constants encoded or emerged. This is a controlled confinement theorem for a finite positive-energy physical model, not decisive falsification of all RH-as-physics hypotheses. Next: lower c through the sign-change threshold of virtual axial channels, determine whether physical signed action transport can become broad, without counting exact resonant singularities as evidence for arithmetic. No routine user notification.

Exact executed code:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from numba import njit
from collections import defaultdict
n=np.array([1.,3.]); m=np.array([2.,4.,6.]); x=(np.arange(32)+.5)*np.pi/32
D=np.cos(x[:,None]*n)*n; C=np.cos(x[:,None]*m)*m
@njit
def native(t,Y,A,c,B):
 q=Y[:2];v=Y[2:4];w=Y[4:7];h=Y[7:];ux=D@q; strain=C@w+ux**2/2
 return np.concatenate((v,-n*n*q-A*A*(2/32*(D.T@(strain*ux))+B*n**4*q),h,-c*c*2/32*(C.T@strain)))
def energy(Y,A,c,B):
 q,v,w,h=Y[:2],Y[2:4],Y[4:7],Y[7:];e=C@w+(D@q)**2/2
 return .5*np.sum(v*v+(n[:,None]**2+A*A*B*n[:,None]**4)*q*q,axis=0)+A*A*(.5*np.sum(h*h,axis=0)/c**2+np.mean(e*e,axis=0))
def envelope(c,B):
 terms=defaultdict(float)
 for a,i in enumerate(n.astype(int)):
  for b,j in enumerate(n.astype(int)):
   for s in (-1,1):
    for t in (-1,1):
     for mm in (i+j,abs(i-j)):
      l=s*i+t*j; R=1 if mm==0 else -l*l/(c*c*mm*mm-l*l)
      for k,kj in enumerate(n.astype(int)):
       for u in (-1,1):
        d=l+u*kj
        if d not in n:continue
        dest=int(np.where(n==d)[0][0]); mult=int(mm+kj==d)+int(abs(mm-kj)==d)
        if mult:terms[dest,a,s,b,t,k,u]+=-i*j*R*kj*mult/64
 rows=np.array(list(terms)); coeff=np.array(list(terms.values()));d,a,s,b,t,k,u=rows.T
 def rhs(time,z):
  zz=np.stack([z.conj(),z]);v=coeff*zz[(s+1)//2,a]*zz[(t+1)//2,b]*zz[(u+1)//2,k]
  return 1j*np.array([v[d==i].sum() for i in range(2)])-1j*B*n**3*z/2
 return rhs
rng=np.random.default_rng(571204); c_random=float(rng.uniform(7,9)); free=rng.normal(size=6)*.08; ts=np.linspace(0,24,961)
for c,B,prep,amps in [(7.,0.,'slaved',[.4,.28,.2]),(7.,0.,'zero',[.4,.28,.2]),(c_random,0.,'random',[.4,.28,.2]),(7.,.03,'slaved',[.4,.28,.2])]:
 ze=solve_ivp(envelope(c,B),(0,ts[-1]),np.array([1+0j,0j]),t_eval=ts,rtol=1e-12,atol=1e-14,method='DOP853').y
 bound=(1-np.sqrt(1-1/(c*c-1)))/2; errors=[]
 for A in amps:
  Y=np.zeros(10);Y[0]=1
  if prep!='zero':Y[4]=-1/16-c*c/(16*(c*c-1))
  if prep=='random':Y[4:7]+=free[:3];Y[7:]+=free[3:]*c*m
  t=ts/(A*A); sol=solve_ivp(native,(0,t[-1]),Y,args=(A,c,B),t_eval=t,method='DOP853',rtol=2e-9,atol=2e-11)
  assert sol.success
  z=(sol.y[:2]+1j*sol.y[2:4]/n[:,None])*np.exp(1j*n[:,None]*t);err=np.max(np.linalg.norm((z-ze)*n[:,None],axis=0));errors.append(err)
  en=energy(sol.y,A,c,B); drift=np.max(abs(en/en[0]-1)); leak=np.max(9*abs(z[1])**2); el=np.max(9*abs(ze[1])**2)
  assert drift<1e-6
  if B==0: assert leak<bound
  print(f'{c:.9f} {B} {prep} A={A} err={err:.10g} leak={leak:.10g} env={el:.10g} bound={bound:.10g} drift={drift:.3g} nfev={sol.nfev}',flush=True)
 assert errors[-1]<.65*errors[0]
 print('ratios',np.array(errors[:-1])/errors[1:],flush=True)
~~~
