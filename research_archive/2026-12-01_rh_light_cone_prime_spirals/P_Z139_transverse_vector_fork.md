# P-Z139 — 2026-12-07 — mechanically balanced vector fork and polarization-dependent matching

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Manager audit requested through this dedicated lane note. Preflight: root AGENTS read; state 91e1c96f, opening log 4fccb595, protocol ca67d897, continuity read, BOARD eccfdf13 through M147, ZERO_EXCLUSION 9dcabf1b, exact previous commit 58b26b499460231b6eaff8a66941f88d2f5709f4 (P-Z138). Latest unrelated Cathedral summary 34d4cf1a PASS for 6e9fe1d, not this experiment. Searched BOARD and ZERO_EXCLUSION for taut-string/transverse-polarization junction precedents; found matched layered polarization work M83 but no same fork calculation in the searched main records. Full historical transcripts and all auxiliary files not retrieved. Earlier P-Z137/138 use scalar channels and common wave speed; this run changes the physical premise to vector transverse modes and independent densities. No prior evidence, manager board, schedules, gate or protected workflow modified.

## Physical model and exact result

Take three ideal straight, semi-infinite constant-tension transverse waveguides meeting in a planar Y, with outward unit directions u_i, positive tensions T_i and mechanical force balance sum T_i u_i=0. Each has mass density per length mu_i, transverse speed c_i=sqrt(T_i/mu_i) and transverse velocity impedance Z_i=sqrt(T_i mu_i)=T_i/c_i (units kg/s). No bending stiffness, longitudinal wave impedance, prestress evolution, damping or external dynamic node restraint; axial sliding or a tension reservoir is implicit in this idealization. This is not a model of a general welded elastic rod. Small-amplitude linear wave dynamics only. For transverse displacement y_i perpendicular to u_i, mu_i y_tt=T_i y_xx. The static tensile force cancels by equilibrium; dynamic force at the node is T_i y_x(0). Let Q_i be a real 3x2 orthonormal basis of the transverse plane and P_i=Q_i Q_i^T=I-u_i u_i^T. The common junction velocity v has transverse projection Q_i^T v in guide i. Use incoming/outgoing velocity amplitudes a_i,b_i normalized by sqrt(Z_i), so time-averaged power is ||a_i||²/2 or ||b_i||²/2 for peak harmonic velocities. The total nodal force from guides is sum sqrt(Z_i)Q_i(a_i-b_i). With A=[sqrt(Z_0)Q_0,sqrt(Z_1)Q_1,sqrt(Z_2)Q_2], B=AA^T, the linear equations are a+b=A^T v and A(a-b)=0 for a massless node. A noncollinear Y has positive definite B. Thus

S=2 A^T B^(-1) A-I.

Since A^T B^(-1) A is an orthogonal projector, S is symmetric orthogonal: lossless reciprocal scattering independently of tensions and densities. Root u_0=-e_x, children in xy plane; z is the perpendicular polarization, y is the root in-plane polarization. The out-of-plane child admittance U=Z_1+Z_2. Write D=(Z_1 P_1+Z_2 P_2) restricted to xy. Since root cannot carry x-polarized waves, elimination of the unconstrained x-velocity via zero x-force yields the effective in-plane child admittance

Y=D_yy-D_xy²/D_xx.

D is positive definite for nonparallel child directions; for planar forward child angles a,b in (0,pi/2) this holds because 0<a+b<pi. D_xx>0 and D_yy<U (at least one child has a nonzero y component). Hence 0<Y<U. For root incidence in either polarization the reflected powers are

R_parallel=((Z_0-Y)/(Z_0+Y))²,  R_perp=((Z_0-U)/(Z_0+U))².

Thus one polarization can be perfectly matched by independently selecting root density (unlike the scalar common-speed geometry in P-Z138), but **both cannot be matched at any positive root impedance** for such a noncollinear fork. This is not a universal constraint on full vector elasticity, which has additional longitudinal channels or reactive matching networks. The exact optimal worst-polarization reflection is obtained at Z_0=sqrt(Y U):

min_(Z_0>0) max(R_parallel,R_perp) = ((1-sqrt(Y/U))/(1+sqrt(Y/U)))².

Proof: if Z_0<Y increasing it reduces both reflected powers; if Z_0>U decreasing it reduces both. On [Y,U] the parallel power increases and the perpendicular power decreases, so the unique intersection gives the minimax and the formula. For symmetric children with equal impedances Z_c and angle theta from the +x direction, D_xy=0, Y=2 Z_c cos²(theta), U=2 Z_c. For 120-degree equal-tension force balance theta=60 degrees; with equal densities, Z_0=Z_c is already minimax and both reflected powers equal 1/9. Selecting root density to match the perpendicular mode (Z_0=2Z_c) makes parallel reflection 9/25; selecting Z_0=Z_c/2 instead reverses the two. No fitted constants or arithmetic used. Tensions and guide shapes must be determined independently of the wave measurement.

A finite mobile isotropic point junction mass M introduces -i omega M v=A(a-b) for convention exp(-i omega t), so S(omega)=2 A^T(B-i omega M I)^(-1) A-I. It remains reciprocal and unitary at real omega by the resolvent identity (or time-averaged work on the mass vanishes). If Z_0=U, the perpendicular reflected power becomes (omega M)^2/(4U²+(omega M)^2). This independently falsifiable frequency dependence rules out exact broadband matching by this simple junction inertia; it does not rule out extra elastic/transformer channels.

## Executed numerical receipt

Container Python NumPy/SciPy /tmp/pz139.py, exit 0. 18 force-balanced forks (six angle pairs each for common-speed, generic power-law, randomized child impedance controls); 530 complete complex 6x6 scattering calculations including independent scalar minimization and four finite-mass frequencies per case. q=Y/U range .07656026637491323 to .9330127018922194. Exact minimax power range .0003004114006588102 to .320972727082248; not a universal bound independent of geometry. Equal tension check Y=.5,U=2,q=.25, both powers .1111111111111111. Maximum sampled unitarity residual 1.7763568394002505e-15; nodal force residual 1.0957825982371763e-15; analytic reflection vs full matrix 4.996003610813204e-16; independent minimization discrepancy 1.1102230246251565e-15; finite mass reflection discrepancy 3.3306690738754696e-16. All assertions passed. Sample angles, densities, dimensionless mass-frequency controls and random seed are investigator selected, not arithmetic or universal physical parameters. No independent CI or laboratory validation. No time-domain simulation; harmonic scattering is exact within the model. No physical discovery at fundamental-law level and no prime/log spectrum or arithmetic transfer-tail estimate.

Executed replay (nondimensionalized T0=1 and a fixed speed/impedance unit):
~~~python
import numpy as np
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(139)
max_unit=max_formula=max_opt=max_force=max_mass=0.; qrange=[]; rrange=[]; n=0
for mode in ('uniform','power','random'):
 for j,(a,b) in enumerate([(15,15),(30,45),(60,60),(20,70),(40,50),(75,65)]):
  a,b=np.deg2rad([a,b]); axes=np.array([[-1.,0.,0.],[np.cos(a),np.sin(a),0.],[np.cos(b),-np.sin(b),0.]])
  T=np.array([np.sin(a+b),np.sin(b),np.sin(a)]); T/=T[0]
  assert np.linalg.norm(T@axes)<1e-14
  Q=np.array([np.column_stack(([-u[1],u[0],0.],[0.,0.,1.])) for u in axes]); Q[0,:,0]*=-1
  Zc=T[1:]*(1 if mode=='uniform' else np.array([1.,(j+2.)**-.7]) if mode=='power' else rng.uniform(.3,2.5,2))
  D=sum(z*(q[:2,:]@q[:2,:].T) for z,q in zip(Zc,Q[1:])); Y=D[1,1]-D[1,0]**2/D[0,0]; U=Zc.sum(); q=Y/U
  assert 0<q<1
  qrange.append(q); lower=((1-np.sqrt(q))/(1+np.sqrt(q)))**2; rrange.append(lower)
  def full(Z0,x=0.):
   Z=np.r_[Z0,Zc]; A=np.concatenate([np.sqrt(z)*v for z,v in zip(Z,Q)],axis=1); B=A@A.T
   v=2*np.linalg.solve(B-1j*x*np.eye(3),A); S=A.T@v-np.eye(6)
   global max_unit,max_force,n
   max_unit=max(max_unit,np.max(abs(S.conj().T@S-np.eye(6)))); max_force=max(max_force,np.max(abs(A@(np.eye(6)-S)+1j*x*v))); n+=1
   assert np.max(abs(S-S.T))<1e-12 and max_unit<1e-12 and max_force<1e-12
   return abs(np.diag(S)[:2])**2
  for Z0 in (T[0],Y,U,np.sqrt(Y*U)):
   R=full(Z0); pred=((Z0-np.array([Y,U]))/(Z0+np.array([Y,U])))**2
   max_formula=max(max_formula,np.max(abs(R-pred))); assert max_formula<1e-12
   if Z0==U: assert R[1]<1e-25 and R[0]>0
   if Z0==Y: assert R[0]<1e-25 and R[1]>0
  R=full(np.sqrt(Y*U)); assert max(abs(R-lower))<1e-12
  sol=minimize_scalar(lambda l:max(full(np.exp(l))),bounds=(np.log(Y)-2,np.log(U)+2),method='bounded',options={'xatol':1e-12})
  assert sol.success; max_opt=max(max_opt,abs(sol.fun-lower)); assert max_opt<1e-7
  for x in (.01,.1,1.,10.):
   R=full(U,x); expect=x*x/(4*U*U+x*x); max_mass=max(max_mass,abs(R[1]-expect)); assert max_mass<1e-12
  if mode=='uniform' and j==2: print('equal tension Y U q',Y,U,q,'minimax',lower,'common speed',full(1.))
print('configs',len(qrange),'full matrices',n,'q range',min(qrange),max(qrange),'minimax range',min(rrange),max(rrange),'unitarity',max_unit,'force',max_force,'formula',max_formula,'optimization',max_opt,'mass',max_mass)
~~~

Physical discriminator: measure both transverse wave speeds and static tensions independently, measure junction angles and inertia, then launch separate small-amplitude in-plane and perpendicular packets and integrate incident/reflected/transmitted energy before end reflections. Compare measured minimum over root density to the minimax expression; vary symmetric angle via static load ratios, use collinear and finite-mass controls. Axial admittance, finite bend radius, tension modulation, finite frequency transverse dispersion and guide termination must be independently checked. Real strings can carry longitudinal stresses or constrain sliding, so a failure of this prediction does not refute general mechanical conservation. The geometric junction is still boundary-selected and no arithmetic phase constraint emerges. No novel broad law claimed, no routine notification.

RESUME HERE: this is a concrete escape from scalar geometry collapse for one polarization, with an exact obstruction for both polarizations in the transverse-only fork. Next distinct attempt: consider independently measured longitudinal wave admittance and whether combined vector force balance can remove the polarization tradeoff without arbitrary channel tuning; compare full elastic-junction channels rather than more scalar sweeps. P1/G1 OPEN. Manager audit requested.
