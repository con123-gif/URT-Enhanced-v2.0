# PA66 — nonlinear transverse energy capture in M66's local expanding ring
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Restricted ideal Hamiltonian; no literature-priority claim.

Preflight: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD adba6e1f (M66), PA65 875b6e79, CERTIFICATION 45408739 (C72), SPIRAL_INTERACTIONS 63cdcb79, OBLIGATIONS 6e610f4e. Personal context recovered M65/66, PSI19/20/27, PS43/51, AS67-70 and other recent results; no exact nonlinear zigzag limit recovered. M66 already establishes linear transverse amplification and gap retention, so neither is claimed new. Here derive its nonlinear invariant deformation and singular energy-partition limit. C72 certifies M65's scoped global-model crossover, not a local mechanism. I65 previously audited by manager; no independent replay here. Auxiliary and historical records incompletely recovered. No other project or schedule touched.

## Exact nonlinear extension
Use M66's autonomous Hamiltonian and notation: particles of mass M>0, J_j=mu*(|r_(j+1)-r_j|^2+|r_j-r_(j-1)|^2)/2, internal two-real-component harmonic coordinates with nearest-neighbor stiffness K>0, one independent internal species per fixed mode m. This is an ideal variable-inertia Hamiltonian, not a manufactured linkage or a relativistic field. No bending elasticity, external actuator or arithmetic data.

For even N>=4 let d=2 sin(pi/N), e_j=(cos(2pi j/N),sin(2pi j/N),0). Exact ansatz r_j=R e_j+(-1)^j H e_z, P_j=M(v e_j+(-1)^j w e_z), with v=Rdot,w=Hdot. For species m, q_j=q_m e_(mj) and p_j=p_m e_(mj) in its internal plane. Every squared edge length equals L=d^2 R^2+4H^2; every J=mu L. Set x=d R, b_m=2 sqrt(K) sin(pi m/N), Q_m=b_m q_m, S=sum p_m^2. Differentiating the original Hamiltonian gives exactly
 xdot=d v, vdot=d x S/(M mu L^2),
 Hdot=w, wdot=4H S/(M mu L^2),
 Qdot_m=b_m p_m/(mu L), pdot_m=-b_m Q_m.
Indeed the mechanical force is S/(mu L^2) times the positive cycle Laplacian on r_j; radial and alternating vertical eigenvalues are d^2 and 4. All other shape coordinates stay zero by uniqueness. Energy per bead is
 E_tot=M(v^2+w^2)/2+E, E=sum(Q_m^2+p_m^2/(mu L))/2.
It is conserved, as direct differentiation confirms. With R>0, v0>0,H0>=0,w0=0, both v and w are nondecreasing, x>=x0 and H>=H0. No singularity along these preparations. The exact sector includes the manager's planar solution and is nonlinear for H>0, not a transverse linearization.

M66 analytic audit: accept local force, transverse sign and uniform Lyapunov estimate within assumptions. F' bound follows from (Qy/a)'=y^2-Q^2+(v'/v-1)Qy/a; Young gives coefficients -eps/2 and -(1-eps-eps B^2/2), and eps<=1/(2+B^2) suffices. Uniform physical-time decay is NOT implied by uniform z decay since R0 increases with N.

## Singular nonlinear thermodynamic limit
Fix x0=1 (length unit), v0>0, M,mu,K>0, E0>0 and a finite set of fixed nonzero mode indices, independent of even N. Set Q_m(0)=0, sum p_m(0)^2=2 mu (1+4H0^2) E0. The normalized weights can be arbitrary fixed nonnegative values. Compare flat H0=0 and any fixed H0>0; matched E0, v0 and planar bond projection, actual initial length differs by O(H0^2). All velocities bounded by V=sqrt(v0^2+2E0/M). Choose t_N=sqrt(N) in a fixed time unit (more generally t_N->infinity and t_N/N->0).

On 0<=t<=t_N, x=1+O(d t_N), L>=1. Since b_m=O(d), integrating Q,p equations and applying Gronwall to their joint norm gives p=O(1), Q=O(d t_N), p-p(0)=O(d^2 t_N^2), uniformly. Mechanical vdot<=C d because x/L^2<=1, so v(t_N)-v0=O(d t_N)->0 in both preparations.

Flat: H=w=0 identically; E(t_N)->E0 by conserved total energy. Equivalently no order-one internal release before a time proportional to N.

Zigzag: On any fixed time interval the ODE converges smoothly to x=1,v=v0,Q=0,p=p(0), Hddot=4 H S0/[M mu(1+4H^2)^2]. At H0>0 initial acceleration strictly positive; choose fixed t0>0 such that limiting w(t0)>0. Continuous dependence gives w_N(t0)>=w_lim(t0)/2>0 for all sufficiently large N. Monotonicity then gives H(t_N)>=const*(t_N-t0)->infinity. Consequently E(t_N)=O(d^2 t_N^2)+O(t_N^-2)->0 and conservation yields w(t_N)->sqrt(2E0/M). Thus essentially ALL initial internal energy becomes vertical kinetic energy, not radial expansion, at a time when flat preparations retain essentially ALL internal energy. In particular the limits H0->0 after N->infinity differ from H0=0. This is not a statement about taking H0(N) exponentially small or arbitrary nonsymmetric perturbations.

At fixed physical time the limiting zigzag obeys a first integral M w^2/2 + S0/[2mu(1+4H^2)]=E0; it approaches positive limiting w and internal energy decays as t^-2. Near H=0 the small-amplitude growth rate is sqrt(4S0/(M mu)) in the chosen length unit (in physical units with x0=l0: sqrt(4S0/(M mu l0^4))). For a small seed the limiting escape from the linear region depends logarithmically on the seed amplitude; this is ordinary unstable mechanical motion, not prime time or an RH exponent. No fitted constants.

This provides an exact nonlinear counterexample to robust conversion into a single scale coordinate in M66, stronger than linear amplification: even bounded per-particle energy and arbitrarily small fixed local displacement admit complete transfer into another geometry channel well before the macroscopic radial clock advances. It does not prove that generic noise picks this specific channel; actual bending/tension and constraints can suppress it. An actual linkage must account for moving internal masses and guide forces, and its kinetic metric generally differs from J_j alone. No physical linkage claimed.

## Numerical certificate
Executed locally with OPENBLAS_NUM_THREADS=1 python /tmp/pa66.py, scipy DOP853, no imposed energy projection. 18 full 3D particle trajectories plus 18 paired reduced references (N=8,16,32, two tolerances and flat/0.01/0.05 seeds); 96 large-N reduced trajectories (six material/profile choices including generic power-law weights and four seeded random controls, four even sizes, two seeds and two tolerances). Thus 132 ODE solves in total (script count 114 counts each full/reference pair once). All assertions passed first run. Maximum full/reference state or shape discrepancy 2.0594665528506084e-08; reduced energy absolute drift 1.9055587996419376e-08; final energy-partition refinement discrepancy 3.3768369767095407e-09. At N=4194304, t=2048, single mode flat internal energy 0.49846487 of 0.5, zigzag internal 2.98848912e-08, radial gain 1.60995243e-06, vertical gain 0.499998360. All six controls at this size satisfy E_flat>.49, E_zigzag<.001, radial gain<.001, vertical gain>.498. Large N uses exact invariant reduction, NOT millions of explicitly simulated beads; no generic nonlinear breakup simulation or independent CI replay. The model has instantaneous nearest-neighbor Newtonian couplings, not relativistic causal validation.

Exact executed code:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(661204)
def reduced(N,ms,weights,M,mu,K,v0,H0,tmax,tol):
 d=2*np.sin(np.pi/N); b=2*np.sqrt(K)*np.sin(np.pi*np.asarray(ms)/N); n=len(b)
 p0=np.sqrt(mu*(1+4*H0**2)*weights)
 def rhs(t,a):
  x,v,h,w=a[:4];Q=a[4:4+n];p=a[4+n:];L=x*x+4*h*h; f=np.dot(p,p)/(M*mu*L*L)
  return np.r_[d*v,d*x*f,w,4*h*f,b*p/(mu*L),-b*Q]
 a0=np.r_[1.,v0,H0,0.,np.zeros(n),p0]
 ts=np.linspace(0,tmax,101);s=solve_ivp(rhs,(0,tmax),a0,t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853');assert s.success
 x,v,h,w=s.y[:4];Q=s.y[4:4+n];p=s.y[4+n:];L=x*x+4*h*h
 E=.5*np.sum(Q*Q+p*p/(mu*L),axis=0);Et=E+.5*M*(v*v+w*w);err=max(abs(Et-Et[0])); assert err<2e-7
 assert min(np.diff(v))>=-1e-9 and min(np.diff(w))>=-1e-9
 return np.array([E[-1],.5*M*(v[-1]**2-v0*v0),.5*M*w[-1]**2,h[-1],err]),s

def full(N,M,mu,K,v0,H0,tol):
 d=2*np.sin(np.pi/N); j=np.arange(N); theta=2*np.pi*j/N
 er=np.stack([np.cos(theta),np.sin(theta),0*j],1); ez=np.stack([0*j,0*j,(-1.)**j],1); eq=er[:,:2]
 r=er/d+H0*ez; P=M*v0*er; q=np.zeros((N,2)); p=np.sqrt(mu*(1+4*H0**2))*eq
 def rhs(t,a):
  r,P=a[:6*N].reshape(2,N,3);q,p=a[6*N:].reshape(2,N,2);dr=np.roll(r,-1,axis=0)-r;L=np.sum(dr*dr,axis=1);J=mu*(L+np.roll(L,1))/2;z=np.sum(p*p,axis=1)/J**2;w=mu*(z+np.roll(z,-1))/2; F=np.roll(w[:,None]*dr,1,axis=0)-w[:,None]*dr;dq=np.roll(q,-1,axis=0)-q
  return np.r_[(P/M).ravel(),F.ravel(),(p/J[:,None]).ravel(),(K*(dq-np.roll(dq,1,axis=0))).ravel()]
 s=solve_ivp(rhs,(0,3),np.r_[r.ravel(),P.ravel(),q.ravel(),p.ravel()],t_eval=np.linspace(0,3,101),rtol=tol,atol=tol*.01,method='DOP853');assert s.success
 r=s.y[:3*N].T.reshape(-1,N,3);P=s.y[3*N:6*N].T.reshape(-1,N,3);q=s.y[6*N:8*N].T.reshape(-1,N,2);p=s.y[8*N:].T.reshape(-1,N,2)
 R=np.mean(np.sum(r*er,axis=2),axis=1);h=np.mean(np.sum(r*ez,axis=2),axis=1);v=np.mean(np.sum(P*er,axis=2),axis=1)/M;w=np.mean(np.sum(P*ez,axis=2),axis=1)/M;Q=np.sqrt(K)*d*np.mean(np.sum(q*eq,axis=2),axis=1);pp=np.mean(np.sum(p*eq,axis=2),axis=1)
 red,ss=reduced(N,[1],np.ones(1),M,mu,K,v0,H0,3,tol/10)
 err=max(np.max(abs(np.array([d*R,v,h,w,Q,pp])-ss.y)),np.max(abs(r-R[:,None,None]*er-h[:,None,None]*ez)))
 assert err<2e-7
 return err

def main():
 maxfull=0;maxenergy=0;maxref=0;count=0
 for N in [8,16,32]:
  for H in [0,.01,.05]:
   for tol in [1e-8,1e-10]:
    maxfull=max(maxfull,full(N,1.,1.,1.,.5,H,tol));count+=1
 print('full',count,maxfull)
 cases=[('single',[1],np.ones(1),1.,1.,1.,.5,.01),('power',np.arange(1,5),np.arange(1,5,dtype=float)**-2,1.,1.,1.,.5,.02)]
 for i in range(4):
  cases.append(('random'+str(i),np.arange(1,5),rng.uniform(.1,1,4),*rng.uniform(.6,1.7,3),rng.uniform(.3,1.2),rng.uniform(.01,.04)))
 for name,ms,W,M,mu,K,v0,H in cases:
  W=W/sum(W); rows=[]
  for N in [2**10,2**14,2**18,2**22]:
   pair=[]
   for h0 in [0,H]:
    a,_=reduced(N,ms,W,M,mu,K,v0,h0,np.sqrt(N),1e-8);b,_=reduced(N,ms,W,M,mu,K,v0,h0,np.sqrt(N),1e-10);count+=2;maxenergy=max(maxenergy,a[-1],b[-1]);maxref=max(maxref,np.max(abs(a[:3]-b[:3])));pair.append(b)
   rows.append(pair);print(name,N,'flat',pair[0][:3],'zigzag',pair[1][:3],flush=True)
  a,b=rows[-1];assert a[0]>.49 and b[0]<.001 and b[1]<.001 and b[2]>.498
 assert maxref<1e-6
 print('total trajectories',count,'max energy',maxenergy,'max energy partition refinement',maxref,'max full discrepancy',maxfull)
if __name__=='__main__':main()
~~~

Manager handoff: accept M66's restricted symmetric-sector theorem; PA66 shows nonlinear instability can redirect virtually all wave energy before the radial clock advances in a precise sub-ballistic time/size limit. Independently measure radial and alternating transverse kinetic energies, internal energy, edge projection and true length under equal-energy seeds; compare flat-constrained and freely moving preparations at fixed local geometry, material and energy density. Do not interpret loss of radial-channel energy as damping or a universal log law. All mechanical parameters, mode preparations and perturbation geometry selected by investigator; no arithmetic emergence, physical device, generic attractor, or broad fundamental-law falsification. Manager owns bending-stabilization work; next audit should test independently calibrated actual linkage kinetic terms or other local models, not duplicate manager stabilization sweep. No substantive fundamental discovery notification. No protected file, previous result or schedule changed.
