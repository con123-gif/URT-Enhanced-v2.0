# I121 — broken conformal scale-action transfer
2026-12-06. WORK IN PROGRESS / NOT VERIFIED. M122 board 84d9e91d accepts I120; directives: distinct broken conformal transfer and actual energy/action observable. AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, manuscript 25caa48d, obligations 19270988 inspected. M91 anisotropic three-body equilibrium and M92-type axial resonance distinguished: here test angular-action work in finite positive inverse-square quadrant oscillator, with separable beat null versus reciprocal cross potential. Full historical retrieval incomplete. Plan derive exact angular and Cartesian work ledgers, compare anisotropic vs isotropic, uncoupled vs interacting, generic powers/random exponents. No primes or zeta in model. RESUME HERE: execute actual Cartesian dynamics and verify ledger, integrate only manager-audited I120. No old research or gate edits.

## Exact result (pending independent manager audit)
Mass-weighted two-coordinate conservative mechanics in the positive quadrant, physical reference length and time independently chosen. H=(u²+v²)/2+(omega_x² x²+omega_y² y²)/2+V; V=Vx+Vy+Vc=gx/x^sx+gy/y^sy+gc/(x+y)^sc, gx,gy>0,gc>=0,s>0. This is an ideal mechanical analog with reciprocal cross force, not a claim of microscopic pair-force realization. Positive singular onsite barriers prevent finite-energy approach to axes; harmonic confinement bounds coordinates; smooth Hamiltonian away from axes yields global collision-free dynamics. Each g_j has energy times length^s_j units in ordinary coordinates. Set I=x²+y², D=xu+yv, L=xv-yu, K=IV+L²/2, delta=omega_y²-omega_x². K has action² units; mass weighting understood. Decompose kinetic energy into radial D²/(2I) and angular L²/(2I); K/I is angular kinetic plus all inverse-power potential. In the inverse-square case, K is precisely I120 angular Hamiltonian, not a canonical action variable itself. Different coordinate energies are a separate measurable partition.

Direct differentiation: I'=2D; L'= -delta xy - (x V_y-y V_x). Using I p·grad V = D q·grad V + L (x V_y-y V_x) and q·grad V_j=-s_j V_j, obtain
K' = -delta xy L + D sum_j (2-s_j)V_j.
This separates torque-driven loss of angular invariant from nonhomogeneity. No assumption of ergodicity or forcing. Exact radial energy balance with V_tr included in its entirety in H_r=H-K/I: (K/I)'=K'/I-2DK/I²; H_r' is its negative. In isotropic inverse-square case only the compression term remains. Anisotropy therefore supplies angular-invariant work but this is not by itself evidence for energy exchange between independent physical receivers.

Define Ex=u²/2+omega_x² x²/2+Vx, Ey=v²/2+omega_y² y²/2+Vy. With F_c=sc Vc/(x+y), Ex'=u F_c, Ey'=v F_c and Vc'=-(u+v)F_c. Ex and Ey are independently calibrated bare subsystem energies. An equal sharing convention gives A=Ex+Vc/2, B=Ey+Vc/2 and A'=-B'=F_c(u-v)/2. This exchange convention is not unique, so report bare work as well as A and B. In particular uncoupled gc=0 guarantees both bare energies constant even when K varies by torque or power mismatch. Conversely isotropic homogeneous inverse-square gc>0 gives K strictly constant while bare energies generically exchange (nonzero u F_c or v F_c). This exact double dissociation excludes using K change or its conservation as a standalone diagnostic of reciprocal physical energy transfer in this class. It does not exclude arithmetic from an interacting system. No spectral claim is made.

Falsifiable laboratory analog: two independently calibrated low-friction linear oscillators with repulsive end-stop force and a passive reciprocal potential depending on summed positive displacements (a mechanical linkage with calibrated force law), measure simultaneous displacements, velocities and coupling work. Compare same initial launch in common vs anisotropic quadratic traps and linkage removed vs present; generic inverse-power and mixed-power controls. Independently test the work identities and distinguish bare energy changes from interaction storage. Finite core, damping, actuator work, linkage inertia and force-law error would change the prediction; no hardware built. No prime numbers, zeta or golden frequency encoded. This is elementary Hamiltonian work bookkeeping, not a novel fundamental law.

## Executed local certificate
24 integrations, 12 preparations x DOP853/RK45, each 1501 retained time points over dimensionless t in [0,30]. Uniform inverse-square exponents, generic inverse-power one, randomized exponents [1.83906846,1.23622445,2.18366847] (seed121); dimensionless reference strengths [.35,.6,.4]; delta 0 or .35; coupling absent/present. All programmed assertions passed on first executed run. Maximum sampled relative energy discrepancy 1.83320758e-10; absolute integrated-work residual 1.01242836e-9 (mixes dimensionless K and E units, not a dimensionful comparison); max state refinement 3.93028610e-10.
Inverse-square results (delta,c; range K; range A; final A-A0; range Ex; range Ey):
0,0; 1.01338e-9; 2.16189e-10; -2.07245e-10; 2.16189e-10; 2.21559e-10
0,1; 8.12431e-10; .09044996; .02085781; .09229196; .08878761
.35,0; .90187889; 1.25811e-10; -1.16561e-10; 1.25811e-10; 1.88734e-10
.35,1; .88602575; .10233663; .04600097; .12591614; .11327639
Power-one isotropic uncoupled K range 1.27391208, bare energy ranges <=1.64e-10. Random isotropic uncoupled K range .83323034, bare energy ranges <=1.84e-10. Both are null controls for exchange. One selected initial condition, one random profile, selected force laws and controls, finite windows and sample resolution, no independent replay/CI or laboratory validation. No asymptotic mixing or hierarchy, no decisive broad RH falsification. Local code follows verbatim.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(121)
profiles={'inverse-square':np.array([2.,2.,2.]),'power-one':np.ones(3),'random':rng.uniform(.7,2.5,3)}
g0=np.array([.35,.6,.4]); t=np.linspace(0,30,1501)
def run(s,delta,c,method):
 g=g0.copy();g[2]*=c
 def obs(z):
  x,y,u,v=z[:4];I=x*x+y*y;D=x*u+y*v;L=x*v-y*u
  V=g*np.array([x,y,x+y])**(-s);K=I*V.sum()+L*L/2
  Ex=u*u/2+x*x/2+V[0];Ey=v*v/2+(1+delta)*y*y/2+V[1]
  return I,D,L,V,K,Ex,Ey
 def f(_,z):
  x,y,u,v=z[:4];I,D,L,V,K,Ex,Ey=obs(z)
  F=s*V/np.array([x,y,x+y]);dK=-delta*x*y*L+D*np.dot(2-s,V)
  return [u,v,-x+F[0]+F[2],-(1+delta)*y+F[1]+F[2],dK,F[2]*u,F[2]*v,F[2]*(u-v)/2]
 sol=solve_ivp(f,(0,30),[1.3,.8,.15,-.25,0,0,0,0],method=method,t_eval=t,rtol=2e-10 if method=='DOP853' else 3e-11,atol=2e-12 if method=='DOP853' else 3e-13,max_step=.05 if method=='DOP853' else .025)
 assert sol.success and np.min(sol.y[:2])>0
 I,D,L,V,K,Ex,Ey=map(np.array,zip(*(obs(z) for z in sol.y.T)))
 E=Ex+Ey+V[:,2];A=Ex+V[:,2]/2;B=Ey+V[:,2]/2
 er=np.max(abs(E-E[0]))/E[0]
 e=np.max(np.abs(np.array([K-K[0],Ex-Ex[0],Ey-Ey[0],A-A[0]])-sol.y[4:]),axis=1)
 assert er<1e-7 and max(e)<1e-7
 if c==0:assert max(np.ptp(Ex),np.ptp(Ey))<1e-7
 if delta==0 and np.all(s==2):assert np.ptp(K)<1e-7
 return sol.y[:4],er,max(e),np.ptp(K),np.ptp(A),A[-1]-A[0],np.ptp(Ex),np.ptp(Ey)
maxerr=maxwork=maxref=0;rows={}
for name,s in profiles.items():
 for delta in [0.,.35]:
  for c in [0.,1.]:
   a=run(s,delta,c,'DOP853');b=run(s,delta,c,'RK45');ref=np.max(abs(a[0]-b[0]));assert ref<1e-6
   maxerr=max(maxerr,a[1],b[1]);maxwork=max(maxwork,a[2],b[2]);maxref=max(maxref,ref);rows[name,delta,c]=b
   print(name,delta,c,'energy,ledger,Krange,Arange,Afinal,Exrange,Eyrange',b[1:],'ref',ref)
assert rows['inverse-square',.35,0.][3]>.05
assert rows['inverse-square',0.,1.][4]>.05
assert abs(rows['inverse-square',0.,1.][5])>.01
print('exponents',profiles['random'],'max energy, ledger, refinement',maxerr,maxwork,maxref)
~~~
RESUME HERE: P1/G1 OPEN. Manager audit exact torque and homogeneity identity, bare work and sharing convention, units and restricted implication. Retire scale-action surrogate as independent arithmetic observable; a future experiment requires actual measured event or mode spectrum linked to energy redistribution, not more work-identity sweeps. Historical retrieval incomplete. No edits to protected files, prior research, board, physical gates, or schedule. No user notification.
