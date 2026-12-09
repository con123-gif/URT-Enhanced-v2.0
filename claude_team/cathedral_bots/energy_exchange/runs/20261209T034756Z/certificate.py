"""
Cathedral energy exchange 2026-12-09T034756Z: coupled creation/decay kinetics
and coherent pair selector. Conditional constructive calculation, local
execution, manager reproduction pending. No target gain or measured input.

PROVENANCE: AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d;
claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00;
docs/RESEARCH_STATE.md 3e308e61b16e9b270f3ad036d564d14143ebaafd
(relevant opening). Original NOV7 source:
research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, hash verified.
All seven Dec8 packages recovered and relevant report sections inspected.
Prior certificate energy_exchange/runs/20261208T135100Z/certificate.py
ec0f447856af23cbac8b2ca415e5653d34821e19 and attached private checkpoints
read after Library search returned no matches. Sibling source_interactions
131933Z blob 74a0242e1df2390118f80a76ae12ba68269018e6 read; guessed sibling
manager 130815Z and hidden_selector 134351Z REPORT/certificate paths returned
404; prior certificate describes their OCT28 pair annihilation and NOV7 clock
measure. Not exhaustive history.

PROOF AND SCOPE
The NOV7 potential has -Re(y* (h3+g5 h5)), where archived g5 already inserts
the desired gain. Strip target-dependent terms. Assume canonical Lorentzian
complex fields z=sqrt(2) phi, y=sqrt(2) chi, native mass unit, 3D continuum,
weak tree-level positive-charge particles only, clock as internal ring.
These are additional physical hypotheses, not selected by NOV7. Test both
reduced coefficients unity, a symmetric replacement NOT a derived gain.
Common overall small coupling rescales time. Inactive modes, antiparticles,
Bose factors, quartic scattering, interaction energy and derivation of
intrasector thermalization omitted. Momentum isotropic in bath frame.
For parent mass M and daughters a,b at clock indices k=m+n mod24,
q=sqrt((M^2-(a+b)^2)(M^2-(a-b)^2))/(2M).
Invariant two-body phase space q/(4 pi M) independently checked by radial
delta Jacobian q^2/(4 pi E_a E_b)/(q/E_a+q/E_b).
Cubic amplitude 2sqrt(2) g_s T/sqrt(24), T native pair tensor. Ordered
enumeration with 1/2 symmetry and parent flux 1/(2M) gives rest width
Gamma_s(k)=g_s^2 W_s(k)/(4 pi), W previous certificate's native phase-space
weight. Inverse uses identical matrix element. For dilute MB distributions
f_v=u_v exp(-E_v/T), f_s=u_s exp(-E_s/T), energy delta implies
f_a f_b=u_v^2 exp(-E_parent/T). Integrated net flux exactly within closure:
F_s=A_s(T)[Z_s(T)(n_v/Z_v)^2-n_s], where Z_s=sum d*m^2*T*K2(m/T)/(2pi^2),
A_s=Z-weighted mean of Gamma_s(k)*K1/K2 from Lorentz time dilation.
No independent inverse coefficient. 744 active daughter clock degrees and
96 parent degrees per family. Both directions computed.
Q=n_v+2(n3+n5); E=sum n_i epsilon_i(T), epsilon_i=T^2 dlog Z_i/dT.
Set n_v=Q-2 sum n_s; Tdot=-sum (epsilon_s-2epsilon_v) F_s/C,
C=sum n_i d epsilon_i/dT>0. Thus exact energy conservation in the model,
not external thermostat. At equilibrium n_s=Z_s u^2,n_v=Z_v u, unique
positive u from Q quadratic. Let v_s=epsilon_s-2epsilon_v,
H0=diag(1/n_s)+4/n_v 11^T. Equilibrium n'(T)=H0^-1 v/T^2, therefore
E'(T)=C+v^T H0^-1 v/T^2>0. At most one equilibrium at fixed E,Q.
Entropy S=E/T+sum n_i[1-log(n_i/Z_i)] has constrained gradient
-log(n_s/Z_s)+2log(n_v/Z_v). With b_s=Z_s(n_v/Z_v)^2,
Sdot=sum A_s(b_s-n_s)log(b_s/n_s)>=0, strictly away from fixed point.
Negative Hessian H=H0+vv^T/(T^2 C)>0. Linearization J=-diag(A_s n_s) H
similar to symmetric negative definite, proving local stability.
Global convergence not asserted; six numerical starts confirm attraction.
Approximate correlations via system-size expansion at fixed macro E,Q
with instantaneous thermal redistribution: S_cov=V Cov(n3,n5),
Sdot_cov=J S_cov+S_cov J^T+diag(A_s(b_s+n_s)), J derivative on energy
surface. At equilibrium S_cov=H^-1 solves Lyapunov equation. This is
not exact microscopic or quantum correlation dynamics. Bath covariance
follows via conservation. Initial conditions Q=.001, E/Q=3,4 and three
compositions each are controls, not physical constants. P5 majority at
these energies despite slower kinetics. Nonzero coupling asymmetry alone
cannot change fixed point. First covariance tolerance failed at scaled
duration 200; extended to 600 with tolerances unchanged; all final tests pass.

DIFFERENT CONSTRUCTIVE ROUTE
Mixed dipole/quadrupole bilinear in actual Iico source projects to P3 only
by inversion parity (numeric check). K mixes these shared-coordinate
preimages, so instead use exact free pair eigenspace from two lowest
distinct vertex branches (dimension 5*3=15). On this polarization space,
Tpair=(R u_i)*(R u_j). Find N5=null(P5 Tpair); choose unit top right
singular vector of P3 Tpair N5. Numerically N5 has dim11, three large
singular values 1.03754062; prepared state sources P3, cancels P5.
At fixed daughter clocks and spatial momenta, all polarizations share
free energy, so free evolution preserves this state up to phase, unlike
simple portal preimage. Numerical rank/degeneracy only, not exact
certificate; not an interacting attractor or all-orders dark state.
P5 parent also off shell when masses differ at fixed P3 shell; tensor
cancellation checked independently of kinematics. Next: derive
collision/pump operator that dynamically selects coherent nullspace without
preparation, certify singular spaces algebraically, include inverse
production and actual pair coherence. Both physical gates OPEN. No RH or
original source/workflow edits. Independent manager review required.

REPRODUCE: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/nov7.py
Python3 numpy scipy mpmath git. Original hash checked. Actual local stdout:
active branches 8 vertex clock degeneracy 744 parent degeneracy 192
rest width ranges [0.01465661 0.00110621] [0.01838403 0.00123038]
phase-space channels and max residual 5915 8.881784197001252e-16
E/Q 3.0 T* 0.44904528665558396 n*/Q [1.12674523e-05 1.75499826e-05] P5 fraction 0.609005717038435 corr* -7.168379710699282e-05
equilibrium scaled decay and inverse flux / Q [8.29954762e-06 9.79230164e-07] fugacity vertex 0.0034850934731538662
 start [0.42, 0.02] T0 0.7262959875940895 E drift 2.6543151212856293e-08 n err/Q 1.3403969425655495e-11 T err 2.191991244071545e-08 cov err 6.448324393877013e-07 n steps 311
 start [0.02, 0.42] T0 0.7971926341531506 E drift 2.4795675495487002e-08 n err/Q 1.0234359620132874e-11 T err 2.0485075746812242e-08 cov err 4.925174372595739e-07 n steps 286
 start [0.1, 0.15] T0 0.5539533718220071 E drift 1.0321732184237487e-08 n err/Q 4.284474699738907e-11 T err 8.53851839233144e-09 cov err 2.0542586008983963e-06 n steps 291
E/Q 4.0 T* 0.7720512050988921 n*/Q [3.09402863e-06 3.90292871e-06] P5 fraction 0.5578037024240627 corr* -2.4464565002245532e-05
equilibrium scaled decay and inverse flux / Q [2.09709464e-06 1.97108001e-07] fugacity vertex 0.00014227150622867602
 start [0.42, 0.02] T0 1.5086960803713394 E drift 2.3758929719452926e-08 n err/Q 3.01245008362954e-11 T err 3.425950545477008e-08 cov err 6.0602555153707445e-06 n steps 304
 start [0.02, 0.42] T0 1.5687404549856718 E drift 2.6074099910428084e-08 n err/Q 2.409260598643231e-10 T err 3.783063184936708e-08 cov err 4.8371948152365155e-05 n steps 280
 start [0.1, 0.15] T0 1.0749350576101977 E drift 1.4794431738712754e-08 n err/Q 6.205826336302044e-12 T err 2.13541170301923e-08 cov err 1.2462106753023278e-06 n steps 286
mixed source Frobenius P3,P5 3.3714333963463505 1.921000584396867e-15
free mixing norms dipole->quadrupole / reverse 0.31034049025872357 0.3103404902587242
portal leakage 4.919688885015709
free degenerate pair domain, P5-null dim, selective P3 singular values 15 11 [1.03754062e+00 1.03754062e+00 1.03754062e+00 7.40324916e-15
 8.03812460e-16 4.44200198e-16 1.98369528e-16 1.71147370e-16
 8.16050186e-17 5.53802001e-17 4.69048888e-17]
normalized pair output P3/P5 norms 1.037540617307444 2.3996395411683426e-16
ALL ASSERTIONS PASSED
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.special import kv
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
raw=p.read_text().split('# For any 50-component complex vertex scalar')[0]
ns={};exec('\n'.join(x for x in raw.splitlines() if not x.startswith(('Delta=','eta='))),ns)
assert 'Delta' not in ns
K=ns['D']@ns['D']+ns['Cbridge']; ids=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
w,U=np.linalg.eigh(K[np.ix_(ids,ids)]); R=ns['C']@ns['Plinear']; groups=[]
for i,a in enumerate(w):
    if not groups or abs(a-w[groups[-1][0]])>1e-8:groups.append([i])
    else:groups[-1].append(i)
B=[]
for g in groups:
    Z=R@U[:,g]; H=Z@Z.T
    if np.trace(H)>1e-10:B.append((w[g[0]],len(g),H))
l=np.array([a for a,d,H in B]); d=np.array([d for a,d,H in B]); P=[ns['P3'],ns['P5']]
G=np.array([[[np.trace(q@(H*J))/4 for _,_,J in B] for _,_,H in B] for q in P]); assert G.min()>-1e-12
N=ns['N']; r=ns['r']; theta=ns['theta']; k=np.arange(N)
sh=lambda q:r*r*(2-2*np.cos(q*theta-2*np.pi*k/N))
m=np.sqrt(l[:,None]+sh(1)); M=np.sqrt(np.array([18,16])[:,None]+sh(2)); W=np.zeros_like(M)
for s in range(2):
 for j in k:
  for n in k:
   a=m[:,n,None]; b=m[None,:,(j-n)%N]; z=M[s,j]; ok=a+b<z
   W[s,j]+=np.sum(G[s][ok]*np.sqrt(np.maximum(0,(z*z-(a+b)**2)*(z*z-(a-b)**2)))[ok])/(N*z**3)
assert np.all(W>0)
# canonical complex fields z=sqrt(2) phi, y=sqrt(2) chi; ordered pairs, factor 1/2.
# Both reduced couplings unity is a test hypothesis; not the original P5 coefficient.
Gamma=W/(4*np.pi)
print('active branches',len(B),'vertex clock degeneracy',int(d.sum()*N),'parent degeneracy',8*N)
print('rest width ranges',Gamma.min(axis=1),Gamma.max(axis=1))
# Check two-body phase space independently from a radial delta-function Jacobian.
err=0.; count=0
for s in range(2):
 for j in k:
  for n in k:
   for i in range(len(l)):
    for h in range(len(l)):
     z,a,b=M[s,j],m[i,n],m[h,(j-n)%N]
     if z<=a+b:continue
     q=np.sqrt((z*z-(a+b)**2)*(z*z-(a-b)**2))/(2*z)
     ea,eb=np.hypot(a,q),np.hypot(b,q)
     # integral dPhi2 = q^2/(4 pi ea eb) / (q/ea+q/eb)
     phase=q*q/(4*np.pi*ea*eb)/(q/ea+q/eb)
     err=max(err,abs(phase-q/(4*np.pi*z)),abs(ea+eb-z));count+=1
print('phase-space channels and max residual',count,err);assert err<1e-12
# MB kinetic closure: common T, independent chemical fugacity for each family.
# Use actual massive active vertex branches only; inactive modes and antiparticles omitted.
masses=[m.ravel(),M[0],M[1]]; degs=[np.repeat(d,N),np.full(N,4),np.full(N,4)]
def therm(T):
 Z=[]; e=[]; cv=[]; rates=[]
 for i,(a,g) in enumerate(zip(masses,degs)):
  x=a/T; z=g*a*a*T*kv(2,x)/(2*np.pi**2); norm=z.sum(); w=z/norm
  R=kv(1,x)/kv(2,x); ep=3*T+a*R; c=3-x*x*(R*R+3*R/x-1)
  Z.append(norm); e.append(w@ep); cv.append(w@c+(w@(ep**2)-(w@ep)**2)/T**2)
  if i:rates.append(w@(Gamma[i-1]*R))
 return np.array(Z),np.array(e),np.array(cv),np.array(rates)
# dimensionless density Q = charge density in native mass units; controls only.
Q=.001
# t_scaled = t * max rest width; covariance is V Cov(n3,n5), linear-noise approximation.
scale=Gamma.max()
def numbers(n):return np.r_[Q-2*n.sum(),n]
def kinetic(n,T):
 Z,e,c,A=therm(T); nv=Q-2*n.sum(); inv=Z[1:]*(nv/Z[0])**2
 F=A*(inv-n)/scale; D=np.diag(A*(inv+n)/scale)
 Tdot=-(e[1:]-2*e[0])@F/(numbers(n)@c)
 return F,Tdot,D,e,c
def rhs(t,y):
 n=y[:2]; T=y[2]; F,Tdot,D,e,c=kinetic(n,T)
 # derivative at fixed E and Q: dT/dn = -(e_s-2e_v)/C
 tgrad=-(e[1:]-2*e[0])/(numbers(n)@c)
 J=np.empty((2,2)); h=Q*1e-6
 for i in range(2):
  dn=np.eye(2)[i]*h
  J[:,i]=(kinetic(n+dn,T+tgrad[i]*h)[0]-kinetic(n-dn,T-tgrad[i]*h)[0])/(2*h)
 S=y[3:].reshape(2,2); Sd=J@S+S@J.T+D
 return np.r_[F,Tdot,Sd.ravel()]
def equilibrium(E):
 def eq(T):
  Z,e,c,A=therm(T); a=2*Z[1:].sum(); fug=2*Q/(Z[0]+np.sqrt(Z[0]**2+4*a*Q))
  n=Z[1:]*fug**2
  return numbers(n)@e-E,n
 T=brentq(lambda T:eq(T)[0],.03,5,xtol=1e-13);return eq(T)[1],T
for EperQ in [3.,4.]:
 E=EperQ*Q; nstar,Tstar=equilibrium(E); Z,e,c,A=therm(Tstar)
 # constrained entropy Hessian: 1/n_s + 4/n_v cross term + energy constraint.
 ns0=numbers(nstar); v=e[1:]-2*e[0]; H=np.diag(1/nstar)+4/ns0[0]+np.outer(v,v)/(Tstar**2*(ns0@c)); Sstar=np.linalg.inv(H)
 print('E/Q',EperQ,'T*',Tstar,'n*/Q',nstar/Q,'P5 fraction',nstar[1]/nstar.sum(),'corr*',Sstar[0,1]/np.sqrt(Sstar[0,0]*Sstar[1,1]))
 print('equilibrium scaled decay and inverse flux / Q',A*nstar/(scale*Q),'fugacity vertex',ns0[0]/Z[0])
 for f in [[.42,.02],[.02,.42],[.10,.15]]:
  n=Q*np.array(f); T=brentq(lambda T:numbers(n)@therm(T)[1]-E,.03,5)
  y0=np.r_[n,T,np.zeros(4)]; sol=solve_ivp(rhs,[0,600],y0,rtol=2e-9,atol=1e-12,method='BDF');assert sol.success
  n1=sol.y[:2,-1]; t1=sol.y[2,-1]; S1=sol.y[3:,-1].reshape(2,2)
  ener=max(abs(numbers(y[:2])@therm(y[2])[1]-E)/E for y in sol.y.T)
  assert np.min(sol.y[:2])>=0 and np.max(sol.y[:2].sum(axis=0))<=Q/2+1e-12
  ne=np.max(abs(n1-nstar))/Q; se=np.linalg.norm(S1-Sstar)/np.linalg.norm(Sstar)
  print(' start',f,'T0',T,'E drift',ener,'n err/Q',ne,'T err',abs(t1-Tstar),'cov err',se,'n steps',len(sol.t))
  assert ener<1e-6 and ne<2e-6 and se<2e-4
# Alternative constructive route: coherent dipole-quadrupole bilinear can create P3 exclusively
# before kinetics. Use right-inverse of shared portal, and parity on actual ico faces.
I=ns['Iico']; Eglobal=ns['Eglobal']; C=ns['C'];
odd=C@I[:,:3]; even=C@I[:,3:]; mixed=np.einsum('fi,fj->fij',odd,even).reshape(20,-1)
# Whitening can mix odd/even globally, but Iico itself parity separates. Verify using face projector.
print('mixed source Frobenius P3,P5',*[np.linalg.norm(q@mixed) for q in P])
assert np.linalg.norm(P[0]@mixed)>1 and np.linalg.norm(P[1]@mixed)<1e-10
# Control: can such a coherent pure source be generated by free K? build preimages of pure columns.
A=Eglobal[:,:3]; B0=Eglobal[:,3:];
print('free mixing norms dipole->quadrupole / reverse',np.linalg.norm(B0.T@K[np.ix_(ids,ids)]@A),np.linalg.norm(A.T@K[np.ix_(ids,ids)]@B0))
# Also verify native K leaves portal subspace invariant or measure leakage (not asserted).
V=K[np.ix_(ids,ids)]; print('portal leakage',np.linalg.norm((np.eye(50)-Eglobal@Eglobal.T)@V@Eglobal))
# Exact free-eigenspace polarized pair: lowest two active branches, distinct species.
g0=next(g for g in groups if abs(w[g[0]]-l[0])<1e-8)
g1=next(g for g in groups if abs(w[g[0]]-l[1])<1e-8)
Tpair=np.einsum('fi,fj->fij',R@U[:,g0],R@U[:,g1]).reshape(20,-1)
from scipy.linalg import null_space
N5=null_space(P[1]@Tpair,rcond=1e-10)
a3=P[0]@Tpair@N5; sv=np.linalg.svd(a3,compute_uv=False)
_,_,vh=np.linalg.svd(a3,full_matrices=False); pair=N5@vh[0]
print('free degenerate pair domain, P5-null dim, selective P3 singular values',Tpair.shape[1],N5.shape[1],sv)
print('normalized pair output P3/P5 norms',np.linalg.norm(P[0]@Tpair@pair),np.linalg.norm(P[1]@Tpair@pair))
assert np.linalg.norm(pair)>1-1e-10 and sv[0]>0.1 and np.linalg.norm(P[1]@Tpair@pair)<1e-10
print('ALL ASSERTIONS PASSED')
