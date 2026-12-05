# PCE89 — protected breathing is not protected shape: independent mass loading in a nonlinear three-body system
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities; P1/G1 OPEN. Manager audit requested in this owned note. Root AGENTS read; state 91e1c96f, continuity 61459cfd, protocol ca67d897 and research log 4fccb595 inspected. BOARD blob 68e3e899 (M93 latest at preflight), CONE_ENERGY 66f5f61a, PCE88 exact commit bb50db4110ddc5fc17b161349dc9860e03108958. Board and own main file searched for Calogero/inverse-square shape/Ermakov. Board identifies arithmetic 9871be57 trapped inverse-square breathing gap; abbreviated commit lookup failed, but ARITHMETIC_SPECTRUM e3034a7c read for inverse-square references: AS19 regulated quantum breathing and AS Calogero harmonic ladder are related. No priority claim for conformal breathing. Here the new lane-specific question is *independent mass sensitivity of the internal shape-to-breathing ratio* in a native classical nonlinear three-body system, not a repeat of the breathing-gap derivation. Full historical and auxiliary records not exhaustively retrieved. No prior evidence or protected files changed.

## Independent model and exact separated dynamics
Three ordered classical particles on a line with positive masses m_i, static common angular trap frequency w>0 and reciprocal repulsive pair interactions g_ij/|x_j-x_i|^p (g>0, p>0). Physical g has units energy*length^p. No arithmetic labels, externally maintained oscillatory drive or frequency fitting. Center of mass decouples. Mass-weighted Jacobi coordinates q=(sqrt(mu12)(x2-x1),sqrt(mu3)(x3-COM12)), mu12=m1*m2/(m1+m2), mu3=m3*(m1+m2)/sum(m). Relative kinetic energy |qdot|²/2; pair distances are d_ij dot q as in code. In polar q=r e(theta), r has units sqrt(mass)*length. H=|qdot|²/2+w²r²/2+V, V=sum g/(d dot q)^p. Collision forbidden at finite energy. For p=2, V=U(theta)/r² and J=p_theta²/2+U is exactly conserved, as H=p_r²/2+w²r²/2+J/r², {J,H}=0. The angle evolves autonomously in a time-change tau=integral dt/r²: dtheta/dtau=p_theta, dp_theta/dtau=-U'. No logarithmic clock imposed.

For I=r², the virial identity for any p is
I''+4w² I=4H+(2p-4)V.
Derivation I''=2|qdot|²+2q dot qddot, Euler homogeneity q dot grad V=-pV. Therefore exactly for p=2, I=H/w²+B cos(2wt+phase), nonstationary breathing frequency 2w independent of *all* masses and g. B²=(H²-2Jw²)/w^4. For a radial period P=pi/w, using the ordinary integral of reciprocal offset cosine yields Delta_tau=pi/sqrt(2J). The signed shape energy E_s=J/r² obeys E_s_dot=-2J rdot/r³; H-E_s has the opposite signed flux and both return exactly each radial period. This zero mean signed exchange is independent of angular orbit and frequency ratio.

For nonstationary shape oscillations between turning points theta_-,theta_+, define P_s=2 integral_{theta_-}^{theta_+} dtheta/sqrt(2(J-U(theta))). This is the exact shape period in tau. Because tau(t)=t Delta_tau/P + a bounded periodic remainder, the long-time mean physical shape cycle frequency divided by breathing frequency is R=Delta_tau/P_s, not a claim of a single Fourier line or instantaneous frequency. The integrable dynamics has an open set of nonzero radial and shape actions, no attraction or phase preparation needed for this identity.

Equal masses m and equal pair g give U=(9mg/2) sec²(3(theta-pi/3)), by the elementary sum of three secant-squared functions at pi/3 offsets. Put u=sin(3(theta-pi/3)); (du/dtau)²=18[J(1-u²)-9mg/2]. Thus nonconstant u oscillates at 3 sqrt(2J), P_s=2pi/(3 sqrt(2J)), R=3/2 on the entire open set. This is conventional classical Calogero-type dynamics, not arithmetic discovery. It evades linear fixed-stiffness inertia arguments because the physical equilibrium and inertia both vary, but is not protected against arbitrary local mass variation.

## Exact independent local mass discriminator
Take identical outer mass m, independently varied central mass M, all g equal and w fixed. Equilibrium (-a,0,a), a^4=9g/(4m w²), independent of M. The pair Hessian stiffnesses are k=6g/a^4=(8/3)m w² for adjacent pairs and k/16 for outer pair. Generalized normal mode calculation: breathing eigenvector (-1,0,1), eigenvalue 4w²; relative shape vector (1,-2m/M,1), eigenvalue w²+k(1/m+2/M)=w²(11+16m/M)/3. Common translation mode w is excluded. Consequently the small-excitation shape/breathing ratio is R0=0.5 sqrt((11+16m/M)/3). Its logarithmic mass derivative d ln R0/d ln M = -8(m/M)/(11+16m/M), equal to -8/27 at M=m; dR0/d ln M=-4/9 there. The derivative is of independently calibrated *physical* mass, with trap acceleration w² fixed (requires mass-proportional trap stiffness) and pair potential unchanged. Radial protection survives the perturbation exactly, but the nondegenerate ratio does not. Small nonzero shape/radial action limits are justified by the analytic strictly convex local angular well and exact clock. This separates a genuinely protected spectral line (breathing) from a nonprotected ratio, even with an additional conserved action and no dissipation. It does not rule out symmetry-protected ratios under symmetry-preserving perturbations, other dynamical mechanisms, or RH-as-physics generally.

## Executed local numerical certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pce89.py, exit 0. 21 native mass-weighted Cartesian trajectories, four tighter replays, plus four further native trajectories for central-mass derivatives (29 total). 13 inverse-square primary cases, eight other power-law controls; four of the 13 and two of the eight use seeded randomized parameters. Random radial velocity, radius, trap frequency and amplitude; shape starts at a turning point to facilitate period quadrature, not a generic capture test. Eight radial periods per run, 2001 readouts; angular return events compared with independently integrated endpoint-smoothed shape period. Max relative total energy drift 1.79619208e-10 (primary), normalized virial algebra residual 6.29878193e-15; max J drift 2.52300403e-10, native vs quadrature shape-period relative error 5.19952970e-11, elapsed tau prediction error 2.64976929e-11, four ratio refinement differences <=5.40900658e-13. All programmed assertions passed. Virial residual uses exact acceleration, not finite-difference experimental acceleration; radial waveform independently checked. p!=2 controls differ from inverse-square harmonic radial waveform by relative max 0.113886 to 1.052793 (normalized to each trajectory maximum I). For p=2 equal masses/couplings R=1.5 for all three amplitudes. Central mass doubled: R=1.25878475,1.26452852,1.27252981 as amplitude increases .12,.45,.75 of angular half-well. Unequal coupling [1,2,.7] at same amplitudes: 1.54482773,1.52869826,1.50794535. Four randomized inverse-square controls: 1.40010727,1.28768346,1.58120424,1.43724621. Mass derivative central differences h=.002 in ln M at angular amplitudes .03 and .01: -.44438974681265675 and -.44443846333247494 versus small-amplitude limit -4/9. No posthoc frequency fitting, arbitrary material profiles not physical constants. No laboratory, interval bounds or CI replay.

Exact replay (main script plus separate derivative invocation; script source below):
~~~python
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from scipy.integrate import solve_ivp, quad
rng=np.random.default_rng(891205)
def geometry(m):
 a,b,c=m;u=a*b/(a+b);v=c*(a+b)/sum(m)
 d=np.array([[1/np.sqrt(u),0],[-a/(a+b)/np.sqrt(u),1/np.sqrt(v)],[b/(a+b)/np.sqrt(u),1/np.sqrt(v)]])
 return d,np.arctan(-d[1,0]/d[1,1]),np.pi/2

def run(m,g,p,amp,r0,vr,w,tol=2e-11):
 d,lo,hi=geometry(m)
 def U(th):return np.sum(g/(d@np.array([np.cos(th),np.sin(th)]))**p)
 thm=minimize_scalar(U,bounds=(lo+1e-7,hi-1e-7),method='bounded',options={'xatol':1e-14}).x
 th0=thm+amp*(hi-thm);e=np.array([np.cos(th0),np.sin(th0)]);q0=r0*e;v0=vr*e
 def f(t,y):
  q,v=y[:2],y[2:4];a=d@q
  return np.r_[v,-w*w*q+p*d.T@(g/a**(p+1)),1/(q@q)]
 def turn(t,y):return np.linalg.det(y[:4].reshape(2,2))
 turn.direction=1
 T=8*np.pi/w
 sol=solve_ivp(f,[0,T],np.r_[q0,v0,0.],rtol=tol,atol=tol/100,method='DOP853',max_step=.025,t_eval=np.linspace(0,T,2001),events=turn)
 assert sol.success and len(sol.t_events[0])>=2
 q,v=sol.y[:2],sol.y[2:4];I=np.sum(q*q,axis=0);P=np.sum(g[:,None]/(d@q)**p,axis=0);E=np.sum(v*v,axis=0)/2+w*w*I/2+P
 L=q[0]*v[1]-q[1]*v[0];J=L*L/2+P*I
 errE=max(abs(E/E[0]-1));assert errE<2e-8
 acc=-w*w*q+p*d.T@(g[:,None]/(d@q)**(p+1));Ipp=2*np.sum(v*v+q*acc,axis=0)
 vir=max(abs(Ipp-4*E+4*w*w*I-(2*p-4)*P))/max(E);assert vir<1e-11
 rad=E[0]/w**2+(I[0]-E[0]/w**2)*np.cos(2*w*sol.t)+(q0@v0/w)*np.sin(2*w*sol.t)
 errI=max(abs(I-rad))/max(I)
 if p!=2:return np.array([errE,vir,errI,np.nan,np.nan,np.nan,np.nan,np.nan])
 errJ=max(abs(J/J[0]-1));assert errJ<2e-8 and errI<2e-8
 J0=J[0];tauR=np.pi/np.sqrt(2*J0)
 left=brentq(lambda th:U(th)-J0,lo+1e-9,thm,xtol=1e-14)
 mid=(left+th0)/2;half=(th0-left)/2
 def intg(z):
  th=mid+half*np.cos(z);return half*np.sin(z)/np.sqrt(2*(J0-U(th)))
 tauS=2*quad(intg,0,np.pi,epsabs=1e-10,epsrel=1e-10)[0]
 dtau=np.diff(sol.y_events[0][:,4]);R=tauR/tauS;errS=max(abs(dtau/tauS-1));assert errS<2e-7
 errTau=abs(sol.y[4,-1]/(8*tauR)-1);assert errTau<2e-8
 return np.array([errE,vir,errI,errJ,errS,errTau,R,tauR/np.mean(dtau)])
rows=[];cases=[]
for label,m,g,p in [('equal',np.ones(3),np.ones(3),2.),('mass',np.array([1.,2.,1.]),np.ones(3),2.),('coupling',np.ones(3),np.array([1.,2.,.7]),2.),('power1',np.ones(3),np.ones(3),1.),('power3',np.ones(3),np.ones(3),3.)]:
 for amp in [.12,.45,.75]:cases.append((label,m,g,p,amp,rng.uniform(1.4,2.7),rng.uniform(-.7,.7),rng.uniform(.8,1.3)))
for i in range(6):
 m=rng.uniform(.7,2.,3);g=rng.uniform(.6,1.8,3);p=2. if i<4 else rng.uniform(.7,3.3)
 cases.append(('random',m,g,p,rng.uniform(.2,.65),rng.uniform(1.4,2.7),rng.uniform(-.7,.7),rng.uniform(.8,1.3)))
for c in cases:
 r=run(*c[1:]);rows.append(r);print(c[0],c[3],c[4],r,flush=True)
 if c[0]=='equal':assert abs(r[6]-1.5)<1e-8
 if c[3]!=2.:assert r[2]>1e-3
R=np.array(rows);print('max errors',np.nanmax(R[:,:6],axis=0),'ratios',R[:,6]);assert np.nanmax(abs(R[:,6]-R[:,7]))<2e-7
ref=[]
for i in [1,4,7,16]:
 r=run(*cases[i][1:],tol=2e-13);ref.append(abs(r[7]-rows[i][7]))
print('runs',len(rows),'refinements',len(ref),'max ratio refinement',max(ref));assert max(ref)<2e-7
# Additional execution, same run function:
for amp in [.03,.01]:
 h=.002
 rr=[]
 for a in [-h,h]:
  rr.append(run(np.array([1.,np.exp(a),1.]),np.ones(3),2.,amp,2.,.2,1.)[7])
 slope=(rr[1]-rr[0])/(2*h);print(amp,rr,slope);assert abs(slope+4/9)<.003
~~~

## Physical discriminator and resume
In a calibrated mechanical simulator of inverse-square repulsion, measure mass-weighted I and internal shape turning events while independently changing central mass and retaining common calibrated trap acceleration and pair force. Predict the unshifted 2w breathing line and the independently measured small-amplitude shape shift with derivative -4/9 in their ratio. Control inverse first/third power forces, random pair strengths, common mass scaling and equal-mass symmetry. Trap anisotropy, retardation, nonideal force law, friction, experimental preparation and calibration uncertainty are outside this ideal model. The exact identity establishes an observable protection mechanism and a scoped counterexample to inferring protected ratios from conserved actions/zero signed cycle flux. It does not produce a logarithmic spectrum or RH modes; no new fundamental physical discovery, no user notification. Manager may audit mass derivative and clock. Next lane experiment: seek whether a dynamically generated *discrete scale* rather than continuous scale symmetry can protect an observable ratio with independent mass/coupling perturbations; check existing manager/other-lane archives to avoid repeating assigned transport or prescribed geometric ladders. Preserve all previous research and schedules.