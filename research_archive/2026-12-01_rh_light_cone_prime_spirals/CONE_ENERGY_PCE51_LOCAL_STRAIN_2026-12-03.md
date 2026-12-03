# PCE51 — local longitudinal inertia restores modal charge exchange but does not destabilize the fundamental circular wave

2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated leading-strain Hamiltonian and its Fourier Galerkin systems. P1/G1 OPEN. Manager audit requested. Sources: PCE50 commit 8dde7d14668b215132fb7f24e9b5b8f1786c47df (read diff, exact quasistatic model); BOARD blob 941d34f358c61fc341e9a607f35a8ec9d4eb9a51 (M53 assigns native nonlinear leakage, nonoverlap with chiral wave-map lane). Root AGENTS 8db0201d, continuity 61459cfd, state 88bfe9fe, protocol ca67d897, top log b8574ef0 sampled. Historical auxiliary records not exhaustively recovered; no claims of literature priority. Separate Cathedral gates and workflows untouched, CI not independently rerun. No notification: scoped model result, not an arithmetic-specific discovery.

## Model and physical units

Use x in [0,pi] scaled from physical length L_phys by pi/L_phys. Transverse displacement u=(u1,u2) and longitudinal displacement w scaled by L_phys/pi; time in an arbitrary fixed unit t0. For linear mass density rho, tension T0 and axial rigidity EA, a=T0/rho*(pi*t0/L_phys)^2, c2=EA/rho*(pi*t0/L_phys)^2. Native longitudinal inertia factor ell=1; positive ell !=1 is a modified axial mass control. Both displacements have fixed zero endpoints. Let <f>=(2/pi) integral f dx. In units of transverse modal mass times squared displacement/time units, the Hamiltonian is

H=< (|u_t|²+ell*w_t²+a|u_x|²+c2*e²)/2 >,
e=w_x+|u_x|²/2,  a>=0, c2>0, ell>0.

This is the leading geometric strain model with longitudinal kinetic energy, not the exact finite-strain PDE. The equations are u_tt=partial_x[(a+c2*e)u_x], ell*w_tt=c2*e_x. Fixed endpoints eliminate boundary work. Rotational symmetry of the two transverse components gives J=<u cross u_t> exactly conserved; H conserved. The cancellation follows by integration by parts: Jdot=-<u_x cross (a+c2*e)u_x>=0. No zeta, prime, golden-angle or logarithmic parameters are inserted. In the limit of quasistatic axial force balance e is spatially uniform, so every transverse sine mode separately conserves J_n, as in PCE50. This is not true when longitudinal inertia is retained.

## Exact signed angular momentum exchange

For sine expansion u=sum q_n sin(nx), w=sum b_m sin(mx), modal torque
Jdot_n=-sum_m n*m <(a+c2*e)cos(nx)cos(mx)> (q_n cross q_m).
The exchange matrix is symmetric while cross products are antisymmetric, giving cancellation in total J; local modal signs need not vanish. For q1=(A,0), q3=(0,B), other q zero, and w=b2 sin(2x), the exact initial torque is

Jdot_1=-3 c2 A B (b2+A²/8), Jdot_3=-Jdot_1.

Proof: e=2b2 cos(2x)+A² cos²(x)/2+9 B² cos²(3x)/2; only cos(2x) coefficient contributes to the n=1,m=3 offdiagonal overlap (cos(4x) coefficient vanishes). This can reverse sign with axial displacement. Starting with quasistatically relaxed w but nonzero axial velocity immediately makes the uniform-strain assumption dynamical rather than exact. This is actual reciprocal local angular momentum exchange without changing total polarization charge; it is not an assumed resonance-locking term.

## Exact energy-momentum bound and stability

Let Q=<|u|²>>0 and S=<|u_x|²>. Dirichlet Poincare gives S>=Q, Cauchy gives <|u_t|²>>=J²/Q, and Jensen plus fixed w endpoints gives <e²>>=S²/8 (the usual spatial average of e is S/4). Therefore

H >= J²/(2Q) + aQ/2 + c2 Q²/16.

For any nonzero fixed J this strictly convex scalar function has a unique minimum Q=R²>0 where J²=R⁴(a+c2 R²/4). All inequalities simultaneously saturate for the circular fundamental
u=R sin(x)(cos(Omega*t+phase),sin(Omega*t+phase)),
w=-(R²/8)sin(2x), Omega²=C=a+c2 R²/4, signed Omega=J/R².
Equality requires the fundamental spatial sine, uniform strain, zero axial velocity and u_t=(J/Q) rotation90(u). This relative equilibrium is thus a global fixed-J energy minimizer even with finite longitudinal inertia. In a finite sine Galerkin system containing modes 1 and axial 2, bounded sublevel sets (H controls kinetic, S and w_x by e and finite-dimensional transverse gradients) and the unique minimizing rotation orbit imply orbital Lyapunov stability by the usual compactness argument. This statement is not a claim of uniform cutoff-independent nonlinear stability in a specified continuum topology or asymptotic attraction.

In the co-rotating frame write perturbations (eta,zeta,v) with eta radial, zeta tangential and v longitudinal. The quadratic potential of H-Omega J after completing the velocity square is
K_form/2 = (C/2)<eta_x²+zeta_x²-eta²-zeta²> + (c2/2)<(v_x+R cos(x) eta_x)²>.
Both terms are nonnegative by Poincare. Its kernel consists only of the fundamental tangential phase mode: for eta,zeta fundamental, mean(v_x+R cos x eta_x) forces the radial amplitude to vanish; then v=0 by boundary conditions. Rotating-frame linearization has positive mass M, skew gyroscopic G, and positive semidefinite K. It conserves (dot z* M dot z+z* K z)/2, including for complex eigen-solutions. Any eigenmode with nonzero real growth rate would have exponentially changing quadratic energy, so its energy must be zero; positive kinetic energy then forces zero velocity, a contradiction for nonzero eigenvalue. Thus no exponentially growing eigenmode of the finite Galerkin linearization, even at an axial/transverse resonance or with arbitrary ell>0. Phase secular drift is not excluded. The same quadratic nonnegativity holds for smooth continuum perturbations; no general continuum spectral or nonlinear well-posedness claim is made. The bound does not apply to excited higher harmonic relative equilibria where Poincare cannot cancel the larger centrifugal shift.

Physical discriminator: prepare a circular fundamental on an extensible string with calibrated tension, axial rigidity and mass, measure axial strain profile and polarization-resolved sidebands; then populate orthogonal first and third spatial harmonics and independently vary axial mode 2 displacement about -A²/8. Initial modal torque is predicted linear in b2+A²/8, and opposite in the two occupied modes. Measure total J and energy as independent controls. Fundamental minimal-energy preparation at fixed J is protected against infinitesimal exponential axial-resonant growth in this model, not a mechanism of arithmetic spectral selection. Vary material inertia; do not infer protection of individual irrational frequencies. Full nonlinear experimental constitutive corrections, damping and support torques need measurement.

## Executed certificate

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. N=5 transverse and M=10 longitudinal sine modes, exact trigonometric integration via 128 midpoint nodes (largest product frequencies below alias range), seed 511203. 36 equilibrium/spectral comparisons across four amplitudes, three baseline tensions, three axial inertias; max equilibrium residual 1.9081958235744878e-17, max absolute real rate normalized by carrier 3.327199626923516e-13. 40 analytic initial torque checks max discrepancy 4.336808689942018e-18. 12 nonlinear Hamiltonian integrations, uniform, power-law n^-1.7 and n², three randomized populations, ell=1 and 10; max relative energy drift 2.362554596402333e-13, max relative total-J drift 7.320968605847522e-14. Modal leakage (max absolute change of any J_n divided by sum initial |J_n|) ranges 0.029022607687341356 to 0.7492920519531802. At the initial quasistatic relaxed strain, max absolute modal torque 8.131516293641283e-20. All 2412 sampled energy-bound inequalities passed. This is a model calculation, not a measurement; amplitudes, controls and truncation investigator-selected without fitting, initial axial velocity prepared rather than generated spontaneously. No claim of mode populations approaching a universal attractor. Code below is the executed script.

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
rng=np.random.default_rng(511203)
N=5; M=2*N; x=np.pi*(np.arange(128)+.5)/128; fac=2/len(x)
nn=np.arange(1,N+1); m=np.arange(1,M+1)
D=np.cos(x[:,None]*nn)*nn; L=np.cos(x[:,None]*m)*m
def force(q,b,a,c2):
 u=D@q;e=L@b+.5*np.sum(u*u,axis=1);t=a+c2*e
 return -fac*D.T@(t[:,None]*u),-fac*c2*L.T@e
def energy(q,b,v,d,a,c2,ell):
 u=D@q;e=L@b+.5*np.sum(u*u,axis=1)
 return .5*(np.sum(v*v)+ell*(d@d))+fac*.5*np.sum(a*np.sum(u*u,axis=1)+c2*e*e)
def J(q,v):return q[:,0]*v[:,1]-q[:,1]*v[:,0]
def unpack(z):return z[:2*N].reshape(N,2),z[2*N:2*N+M],z[2*N+M:4*N+M].reshape(N,2),z[4*N+M:]
def pack(q,b,v,d):return np.r_[q.ravel(),b,v.ravel(),d]
def rhs(t,z,a,c2,ell):
 q,b,v,d=unpack(z);f,g=force(q,b,a,c2);return pack(v,d,f,g/ell)
maxeq=maxreal=0.; count=0
for R in [.02,.06,.15,.3]:
 for a in [0.,.2*R**2,R**2]:
  c2=1.;C=a+R**2/4;om=np.sqrt(C)
  q=np.zeros((N,2));q[0,0]=R;b=np.zeros(M);b[1]=-R**2/8
  f,g=force(q,b,a,c2);err=max(np.max(abs(f+C*q)),np.max(abs(g)));maxeq=max(maxeq,err);assert err<1e-13
  A=np.c_[R*np.cos(x)[:,None]*D,np.zeros_like(D),L]
  K=np.diag(np.r_[C*(nn*nn-1),C*(nn*nn-1),np.zeros(M)])+fac*c2*A.T@A
  assert np.linalg.eigvalsh(K)[0]>-1e-12
  for ell in [0.01,1.,100.]:
   mass=np.r_[np.ones(2*N),np.ones(M)*ell];G=np.zeros_like(K);G[:N,N:2*N]=-2*om*np.eye(N);G[N:2*N,:N]=2*om*np.eye(N)
   Z=np.zeros_like(K);I=np.eye(len(K));E=eigvals(np.block([[Z,I],[-K/mass[:,None],-G/mass[:,None]]]))
   err=np.max(abs(E.real))/om;maxreal=max(maxreal,err);assert err<2e-6,(R,a,ell,err)
   count+=1
print('equilibria and spectra',count,'max equilibrium residual',maxeq,'max normalized real rate',maxreal)
maxT=0.
for _ in range(40):
 A,B,b2=rng.uniform(.01,.15,3);q=np.zeros((N,2));q[0,0]=A;q[2,1]=B;b=np.zeros(M);b[1]=b2;v=q*0;f,g=force(q,b,.02,1.);t=J(q,f);expected=-3*A*B*(b2+A*A/8)
 e=max(abs(t[0]-expected),abs(t[2]+expected),abs(t.sum()));maxT=max(maxT,e);assert e<1e-13
print('analytic torque checks',40,'max discrepancy',maxT)
maxE=maxJ=maxQ=0.; ratios=[]; leaks=[]
for p in [np.ones(N),nn**-1.7,nn**2,*rng.uniform(.2,2,(3,N))]:
 R=.16*np.sqrt(p/p.sum())/nn;ph=rng.uniform(0,2*np.pi,N);q=R[:,None]*np.c_[np.cos(ph),np.sin(ph)]
 v=np.sqrt(.02+np.sum(nn*nn*R*R)/4)*nn[:,None]*np.c_[-q[:,1],q[:,0]]
 u=D@q;h=.5*np.sum(u*u,axis=1);b=-fac*(L.T@h)/(m*m);d=np.zeros(M);d[1]=.03
 f,g=force(q,b,.02,1.);e=np.max(abs(J(q,f)));maxQ=max(maxQ,e);assert e<1e-14
 for ell in [1.,10.]:
  z=pack(q,b,v,d);sol=solve_ivp(rhs,(0,20),z,args=(.02,1.,ell),method='DOP853',rtol=1e-10,atol=1e-12,t_eval=np.linspace(0,20,201),max_step=.06);assert sol.success
  states=[unpack(y) for y in sol.y.T];H=np.array([energy(*s,.02,1.,ell) for s in states]);Js=np.array([J(s[0],s[2]) for s in states]);E=np.max(abs(H/H[0]-1));j=np.max(abs(Js.sum(axis=1)-Js[0].sum()))/np.sum(abs(Js[0]));leak=np.max(abs(Js-Js[0]))/np.sum(abs(Js[0]));maxE=max(maxE,E);maxJ=max(maxJ,j);leaks.append(leak);assert E<1e-8 and j<1e-8 and leak>1e-4
  for qq,bb,vv,dd in states:
   Q=np.sum(qq*qq);bound=Js[0].sum()**2/(2*Q)+.02*Q/2+Q*Q/16
   assert energy(qq,bb,vv,dd,.02,1.,ell)>=bound-1e-12
print('nonlinear runs',len(leaks),'max relative energy drift',maxE,'max relative total J drift',maxJ,'leak min/max',min(leaks),max(leaks),'quasistatic initial max torque',maxQ)
~~~

RESUME HERE: audit native strain and torque coefficients, equality cases and gyroscopic non-growth proof. Next distinct investigation: derive signed angular exchange resonance selection under weak amplitude with independent axial/transverse speeds, including selection-rule and detuning controls. Determine whether the positive energy minimum excludes any excited-mode collective protection; do not repeat ground-state spectral sweeps. Investigate whether logarithmic spacing can arise without arithmetic input; no inference from finite simulation. No schedules, prior files or physical gates changed.
