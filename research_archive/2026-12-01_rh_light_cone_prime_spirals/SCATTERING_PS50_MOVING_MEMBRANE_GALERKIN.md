# PS50 — 2026-12-04: reciprocal moving membrane, higher-mode leakage through a turn

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite variational construction; numerical receipt partial (15 of 18 final planned trajectories completed, each passed its own assertions). P1/G1 OPEN; manager independent audit requested. No substantial arithmetic-specific discovery; no user notification.

Continuity: read root AGENTS, continuity protocol blob 61459cfddab270c187cf628ed60b84749d290a0c, BOARD blob 7472afc10b3bd8886d84a46097fa60a5496598a6 through M56, SCATTERING blob 9a87e9996518b22effdd7c7beec0081ad5611d57 and PS49 at fc3f51e2778be9a26a668120d80a76665c20f627. M56 retains moving-geometry torque/work lane. PS49 static domain derivative and exact continuum traction are the prior evidence, not new findings. This extends to a time-dependent mapped Galerkin system. Did not exhaustively retrieve old Cathedral queues, CI, all peer auxiliary reports or full historical conversations; no novelty assertion. No changes to old records, manager board, gates or workflows.

## Exact finite variational dynamics

Use unit disk coordinates z=(r,theta), boundary R(theta)=1+q g(theta). Map F_q(z)=(r(1+q r^k g(theta)),theta) in polar coordinates, k positive, require both radial factors positive. Unit radius, wave speed and density in the simulation. Restore time unit R0/c, energy unit E0, mechanical shape inertia unit E0 R0²/c²; q dimensionless. Let h=r^(k+1)g(theta), J=DF_q in orthonormal polar frames, det J>0. For the physical Dirichlet wave u(x,t)=sum_i a_i(t) phi_i(F_q^-1(x)), physical time derivative at fixed x is sum_i v_i phi_i - w sum_i a_i h e_r dot J^-T grad phi_i, where v=adot and w=qdot. Thus this is not a static mass/stiffness oscillator with time-varying coefficients only.

Write Phi for the row of basis functions, V for row h e_r dot J^-T grad phi_i, dmu=det J dz. Define M=int Phi^T Phi dmu, C=int Phi^T V dmu, D=int V^T V dmu, K=int (J^-T grad Phi)^T(J^-T grad Phi) dmu. Positive I and U(q)=I Omega² q²/2. The exact pullback Galerkin Lagrangian is
L = (v^T M v - 2w v^T C a + w²(a^T D a+I) - a^T K a)/2 - U(q).
Kinetic block G=[[M,-Ca],[-a^T C^T,I+a^T D a]] is positive definite when the basis is independent: kinetic quadratic form is integral |Phi v-w V a|² dmu+I w². Schur complement I+a^T(D-C^T M^-1 C)a>=I by projection. Canonical p=G(v,w), H=p^T G^-1 p/2+a^T K a/2+U(q). This is an autonomous, conservative, finite variational approximation to a proposed moving Dirichlet membrane, not a theorem of free-boundary PDE existence.

Direct Euler-Lagrange differentiation gives G (vdot,wdot)=(b,bq), where primes denote q derivatives:
b=-K a+w(C-C^T-M')v+w²(C'+D)a,
bq= v^T M' v/2+v^T C v-2w v^T D a-w² a^T D' a/2-a^T K' a/2-U'.
This includes velocity and acceleration coupling. H=Ew+I w²/2+U exactly conserved in continuous finite ODE; Ew=(v^T M v-2w v^T C a+w² a^T D a+a^T K a)/2. Hence wave/mechanics exchange equal and opposite. Energy conservation of the interpolated numerical ODE does not independently prove accuracy of the continuum wave or the boundary traction.

At q=0 the field is again on a physical disk, enabling a coordinate-independent comparison of projection energies. Physical velocity is Phi v-w V a; project onto orthonormal disk basis p_i=int phi_i u_t. Disk modal energy E_i=(p_i²+lambda_i a_i²)/2. Unrepresented physical kinetic energy is residual (int u_t² - sum p_i²)/2>=0 in exact quadrature. Initial v=w M^-1 C a cancels the retained velocity projections, NOT all physical velocity, so record residual separately. Compare all modes outside the original radial/angular doublet and angular orders different from m. This is NOT open-boundary radiation or angular momentum measurement: a single fixed-orientation deformation does not have continuous rotational symmetry; two-coordinate angular-momentum dynamics deferred.

For pure g=cos(2m theta), exact geometry and all variational forms respect rotation by pi/m. Complex Fourier modes couple only within residue class modulo 2m; starting with ±m gives allowed orders m,3m,5m,..., independent of whether m is prime. Arbitrarily high radial modes of m remain allowed. A finite truncation below 3m may therefore spuriously suggest no angular leakage. Generic additional Fourier orders 1 and 3 remove that protection. This selection argument assumes exact rotation-invariant continuum/orthogonal Fourier discretization; finite quadrature can alias. Lab test: independently calibrate wave speed, radius, mechanical stiffness and inertia; prepare m=2,3,4 disk mode, launch small shape velocity, measure modal field and physical velocity at the first return through the round shape after a turn. Compare same shape using alternate interior maps as numerical convergence control, and physical shape with small random-phase additional harmonics. Measure signed total mechanical energy change, not just wave intensity. Predicted allowed angular classes and relative leakage contrast are geometric, not a prediction of RH.

## Executed local receipt

NumPy/SciPy, local container, OPENBLAS_NUM_THREADS=1, no CI/laboratory test. Fixed I=1, Omega=1.5, initial shape speed .045, nominal wave energy .01, peak doublet polarization (.8,.6). Random extras (1,.17,1.9986161282266286),(3,.21,2.582841237108122). Base k=2m, power k=2m+2 are different interior coordinates of identical physical boundary, NOT distinct material profiles. Random k=2m+2 adds physical harmonics. Initial residual differs between maps, so preparations only agree up to that finite projection error. Interpolated exact quadrature matrices on q in [-.045,.045] using 25 Chebyshev nodes, differentiate same interpolant. Five independent matrix checks per completed case. DOP853 to first downward q=0 crossing, detect first w=0 turn. Initial speed and wave excitation are declared model parameters, not fitted to any arithmetic targets.

Initial attempt with interpolation radius .065 failed an interpolation accuracy assertion for coarse randomized m=4; narrowed domain to .045 and restarted with angular cutoffs 9 and 13. Final run completed all 9 coarse (38 modes) and 6 refined (81 modes) cases, then hit execution time limit before refined m=4 completion. Do not claim 18 integrations or global PASS. Each of the 15 finished cases passed interpolation, integration event, energy drift and final physical modal ledger assertions. Max relative total energy drift 5.8456573e-11; max absolute interpolation error 2.32e-12 over completed cases. Observed qturn .03014-.03042. No derivative interpolation error enclosure, and no convergence theorem.

Rows below: m, control, first-return outside-doublet energy, different-angular-order energy, residual unrepresented kinetic energy (absolute dimensionless energies, divide by initial energy near .01 for fractions).
Coarse:
2 base 1.8888111e-5 1.3830489e-6 2.9527762e-8
2 power 1.8800836e-5 1.3836308e-6 2.7862351e-8
2 random 4.1362861e-5 2.3934755e-5 3.1517368e-8
3 base 1.9328980e-5 4.9191956e-7 3.7791840e-7
3 power 1.9482266e-5 4.9147646e-7 3.4449967e-7
3 random 3.9506506e-5 2.0562656e-5 3.9116451e-7
4 base 1.9842823e-5 6.7541365e-32 8.4684914e-7
4 power 2.0319568e-5 6.6361200e-32 7.3979646e-7
4 random 4.3654514e-5 2.3264128e-5 7.9308239e-7
Refined:
2 base 2.0474378e-5 1.6192096e-6 2.0756015e-8
2 power 2.0427524e-5 1.6234459e-6 1.9981471e-8
2 random 4.3238090e-5 2.4421806e-5 2.2245852e-8
3 base 2.0607348e-5 7.0998029e-7 3.0538697e-7
3 power 2.0668217e-5 7.0601536e-7 2.8564291e-7
3 random 4.9199080e-5 2.9300678e-5 3.2061393e-7

Coarse m=4 pure angular leakage near zero is a truncation artifact in the sense that no other allowed angular order exists in that basis (3m=12>9); not evidence that continuum leakage is zero. Even that case has higher radial mode leakage. Refined m=2 and m=3 show increased off-doublet leakage vs coarse and randomized controls greater than base. No converged quantitative leakage claim. Initial kinetic residual 6.68e-7 to 1.07e-6; initial retained outside-doublet energy below 2e-36; not exactly pure continuum initial velocity. Maximum observed wave excursion from initial wave energy about 2.84e-5. No prime statistical emergence or fundamental physical claim.

## Reproduction code (final attempted run, can require longer than 200 s)

~~~python
import numpy as np
from scipy.special import jn_zeros,jv,jvp
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
from numpy.polynomial.chebyshev import chebfit,chebval,chebder
from scipy.linalg import solve

def basis(M,N,nr,nt):
 x,w=leggauss(nr);r=(x+1)/2;theta=2*np.pi*np.arange(nt)/nt;R,T=np.meshgrid(r,theta,indexing='ij');R=R.ravel();T=T.ravel();W=np.repeat(w*r/2,nt)*2*np.pi/nt
 U=[];Dr=[];Dt=[];L=[];labels=[]
 for m in range(M+1):
  for n,z in enumerate(jn_zeros(m,N),1):
   for kind in range(1 if m==0 else 2):
    C=np.cos(m*T) if kind==0 else np.sin(m*T);D=-m*np.sin(m*T) if kind==0 else m*np.cos(m*T)
    norm=np.sqrt((np.pi if m==0 else np.pi/2)*jv(m+1,z)**2)
    U.append(jv(m,z*R)*C/norm);Dr.append(z*jvp(m,z*R)*C/norm);Dt.append(jv(m,z*R)*D/(norm*R));L.append(z*z);labels.append((m,n,kind))
 return R,T,W,np.array(U).T,np.array(Dr).T,np.array(Dt).T,np.array(L),labels

def run(B,m,k,harm,speed,tol):
 R,T,W,U,Dr,Dt,L,labels=B; n=len(L);I=1.; om=1.5; qmax=.045
 g=sum(a*np.cos(j*T+ph) for j,a,ph in harm);gp=sum(-a*j*np.sin(j*T+ph) for j,a,ph in harm);f=R**k; h=R*f*g
 def mats(q):
  A=1+q*(k+1)*f*g; B=1+q*f*g; J=q*f*gp; assert min(A)>0 and min(B)>0
  wt=W*A*B; X=Dr/A[:,None]; Y=Dt/B[:,None]-J[:,None]*Dr/(A*B)[:,None]; V=h[:,None]*X
  return np.array([U.T@(wt[:,None]*U), U.T@(wt[:,None]*V), V.T@(wt[:,None]*V), X.T@(wt[:,None]*X)+Y.T@(wt[:,None]*Y)])
 nodes=np.cos(np.pi*(np.arange(25)+.5)/25); vals=np.array([mats(qmax*x) for x in nodes]); coef=chebfit(nodes,vals.reshape(25,-1),24); dc=chebder(coef,axis=0)/qmax
 def form(q):
  assert abs(q)<qmax
  return chebval(q/qmax,coef).reshape(4,n,n),chebval(q/qmax,dc).reshape(4,n,n)
 err=max(np.max(abs(form(q)[0]-mats(q))) for q in [-.041,-.023,.012,.037,.041]); assert err<2e-7
 def rhs(t,y):
  a=y[:n];v=y[n:2*n];q,w=y[-2:];(M,C,D,K),(Mp,Cp,Dp,Kp)=form(q)
  ca=C@a; G=np.empty((n+1,n+1));G[:n,:n]=M;G[:n,n]=G[n,:n]=-ca;G[n,n]=I+a@D@a
  b=-K@a+w*((C-C.T-Mp)@v)+w*w*((Cp+D)@a)
  bq=.5*v@Mp@v+v@C@v-2*w*v@D@a-.5*w*w*a@Dp@a-.5*a@Kp@a-I*om*om*q
  z=solve(G,np.r_[b,bq],assume_a='pos');return np.r_[v,z[:n],w,z[-1]]
 def energy(y):
  a=y[:n];v=y[n:2*n];q,w=y[-2:];(M,C,D,K),_=form(q)
  ew=.5*(v@M@v-2*w*v@C@a+w*w*a@D@a+a@K@a);return ew+.5*I*(w*w+om*om*q*q),ew
 ix=[labels.index((m,1,j)) for j in [0,1]]; a=np.zeros(n);a[ix]=np.sqrt(.02/L[ix[0]])*np.array([.8,.6]);(M,C,D,K),_=form(0.);v=speed*solve(M,C@a,assume_a='pos');y0=np.r_[a,v,0.,speed]
 def cross(t,y):return y[-2]
 cross.direction=-1;cross.terminal=True
 def turn(t,y):return y[-1]
 turn.direction=-1
 out=solve_ivp(rhs,(0,6),y0,rtol=tol,atol=tol*.01,method='DOP853',events=[cross,turn],dense_output=True,max_step=.035)
 assert out.success and len(out.t_events[0])==1 and len(out.t_events[1])==1
 end=out.y_events[0][0];t=out.t_events[0][0]; H0,E0=energy(y0); hist=np.array([energy(y) for y in out.sol(np.linspace(0,t,101)).T]);drift=max(abs(hist[:,0]/H0-1));assert drift<1e-7
 def leakage(y):
  a=y[:n];v=y[n:2*n];q,w=y[-2:];assert abs(q)<1e-9
  phys=U@v-w*h*(Dr@a);p=U.T@(W*phys); residual=.5*np.dot(W,phys**2)-.5*p@p
  en=.5*(p*p+L*a*a); mask=np.ones(n,dtype=bool);mask[ix]=False
  angular=np.array([l[0]!=m for l in labels]);return en[mask].sum(),en[angular].sum(),residual,en.sum()+residual
 l0=leakage(y0);l1=leakage(end);assert abs(l1[3]-energy(end)[1])<1e-9
 print('case',len(L),m,k,harm,'speed',speed,'tol',tol,'t',t,'qturn',out.y_events[1][0][-2],'drift',drift,'interperr',err,'initial/end leakage',l0,l1,'wave exchange',hist[:,1].min()-E0,hist[:,1].max()-E0,flush=True)
 return np.array([t,out.y_events[1][0][-2],l1[0]/E0,l1[1]/E0,l1[2]/E0,drift])
if __name__=='__main__':
 rng=np.random.default_rng(501204);extras=[(1,.17,float(rng.uniform(0,2*np.pi))),(3,.21,float(rng.uniform(0,2*np.pi)))];results={}
 for M,N,nr,nt,tol in [(9,2,24,64,2e-8),(13,3,32,96,2e-10)]:
  B=basis(M,N,nr,nt)
  for m in [2,3,4]:
   for name,k,harm in [('base',2*m,[(2*m,1.,0.)]),('power',2*m+2,[(2*m,1.,0.)]),('random',2*m+2,[(2*m,1.,0.)]+extras)]:
    results[M,m,name]=run(B,m,k,harm,.045,tol)
 print('summary fine',[(m,name,results[13,m,name].tolist()) for m in [2,3,4] for name in ['base','power','random']]);print('PASS')
~~~

RESUME HERE: manager audit requested of Euler-Lagrange signs and exact discrete Hamiltonian, projection residual and angular truncation. Complete refined m=4 using symmetry-adapted basis or single-run execution; then extend to two independent rotating shape coordinates and test conservation of angular momentum including higher radial/angular channels. No assertion of continuum barrier or physical RH mechanism, no notification.