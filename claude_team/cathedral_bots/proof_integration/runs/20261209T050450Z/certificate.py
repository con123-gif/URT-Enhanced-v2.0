#!/usr/bin/env python3
"""
Conditional proof integration: gauge-covariant nonlocal displacement.
20261209T050450Z. Local numerical execution, independent manager review required.
No measured inputs, frozen targets or adjustable Hamiltonian coefficients selected.
No RH work. Neither physical gate closed.

PROVENANCE: AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d;
STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00; opening RESEARCH_STATE.md
3e308e61b16e9b270f3ad036d564d14143ebaafd read. All seven named Dec8 packages
materialized and principal report sections inspected; original NOV7 blob verified.
Prior integration 040145Z private checkpoint and manager 041945Z report recovered.
Manager's selective-squeezing construction is complementary, not independently
replayed here. Sibling hidden_selector 043804Z and energy_exchange 045320Z reports
read: their restricted collision models do not determine the vacuum. Full history
and CI audit incomplete. Source is original NOV7 blob
7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Prior certificate SHA256
aafe67fab203a9ffe61d13b620952c0ff73456644c9fdc32ecb281751105d678.

DERIVATION: continue same explicitly hypothetical canonical positive kinetic
Hamiltonian with 24 compact links, charge-one z and charge-two y, both gains unity,
positive native quartic, no entropy feedback. Field/clock kinetic units remain
postulates; variational widths and shifts are state coordinates, not fitted law.
Keep all 190+64 modes, including 49 onsite null modes. On each hidden sector
replace local shift t_s h_s by T_s(A) h_s, with h_s=P_s(Bz)^2 (history isometry
understood), Lambda_s=E_s I+r^2 L_2(A), E_s=18,16, and
T_s=t_s I+b_s(E_s Lambda_s^-1-I).
Lambda positive uniformly. Functional calculus transforms covariantly under
every local U(1) gauge transform, so the shifted normalized Gaussian remains
exactly Gauss-invariant; y translation has unit Jacobian. Large gauge shifts
reindex Fourier modes. This extends, rather than changes, the previous H.

For fixed rotor envelope, widths, and uniform representative A=Phi/N, let
S_sm=E|h_sm|^2, W_sm=history Gaussian widths, J_s=E Tr(Jac h_s^* Jac h_s)
per site. Original local Jacobian has no cross-site derivatives, so trace of
T^* W T times its expected block diagonal covariance is
sum_m W_sm T_sm^2 J_s. Wick gives S from Fourier transform of 2 Tr(P_s C_d^2)
(entrywise square), and J_s from native B B^T contracted with C_0.
Mean interaction and vertex translation derivative contribute
sum_m [S/4-T S+(Lambda S+W J_s)T^2/2].
For link derivative j, T'=-b E Lambda^-1 Lambda' Lambda^-1.
Gaussian differentiation of the displacement adds exactly
(1/4) E (T'h)^* W (T'h) to the kinetic energy. Cross terms with width
derivative vanish by centered Gaussian odd moments; no Berry term for real
positive normalized fiber. Thus add
N/4 sum_mn W_m |b E Lambda'_{mn}/(Lambda_m Lambda_n)|^2 S_n
to Rayleigh potential, where |Lambda'|^2 from original ring; all N local
derivatives included, not merely uniform holonomy derivative. No approximation
to gauge covariance is made. Remaining positive width metric as previous.
The holonomy rotor projected onto this normalized bundle has kinetic N/2
times -partial_Phi^2; this is not a new derivation of physical clock inertia.

At fixed widths and rotor probability the shift functional is exactly quadratic:
let f_m=E/Lambda_m-1, D_m=Lambda_m S_m+W_m J_s,
M=[[<sum D>,<sum D f>],[<sum D f>,<sum D f^2>+2C]],
v=(<sum S>,<sum S f>), C=link cost for b=1.
Minimizer M^-1 v where positive definite. Relative to optimal local shift
the gain equals (v_2-M_21 v_1/M_11)^2/[2(M_22-M_21^2/M_11)].
This supplies constructive algebraic state selection inside trial family.
Executed fixed uniform Haar block gives strictly positive eigenvalues and gains
in both hidden sectors; floating quadrature, not rigorous interval enclosure.
The enlarged state lowers energy by .01634497156 relative to optimized local
family. 64/128 mesh agreement. L3^2=.28394411,L5^2=.04544718; these angular
variances are not physical population or reverse probability. Ring Wilson
expectation 2.34551084e-5, projected frozen-bundle susceptibility .08333333348
in conditional units; not Q161 4D charge-one coupling. Projected gap ~12 is
not exact joint gap. Optimizer gradient .000244 is nonzero, no global minimum
claim. Numerical values and state initialization are not physical inputs.
Prior massive-only dynamical kernel remains conditional and soft modes require
explicit retention. No new clock inertia or time generator derived.

NEXT: enlarge T_s to polynomial/rational Krylov basis, solve exact Gram systems,
then combine with manager's source-visible selective widths and generalized
joint excitation Ritz (including derivatives of the normalized fibers).
Manager please independently verify link shift derivative factor and fixed
Haar Schur gain. No promotion before independent review. Original sources,
RH archives, workflows and schedules untouched.

REPRODUCE: extract previous public bundle at
claude_team/cathedral_bots/proof_integration/runs/20261209T040145Z/certificate_bundle.py
with python certificate_bundle.py prior_dir.
git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u certificate.py nov7.py prior_dir/certificate.py
Requires Python3, NumPy, SciPy. Local final stdout:
native nullities 47 2 active 8
resolvent derivative residual 18.0 1.1348407998175831e-14
resolvent derivative residual 16.0 2.6128139811764054e-15
local reduction 0.0 [1.11022302e-16 0.00000000e+00]
fit 64 False True grad 1.5434636905829548e-05 x [-0.60962568 -0.13251433  0.02421387  0.02528002  0.          0.        ]
{'E': np.float64(17433.95850758802), 'gap': np.float64(11.999999980821253), 'L2': array([0.28137461, 0.04500206]), 'shift': array([0.12404388, 0.02087806]), 'link': array([0., 0.]), 'Wilson': np.float64(2.345510676413958e-05), 'susceptibility': np.float64(0.08333333347580271)}
fit 64 True True grad 0.0002503606161054332 x [-0.60962569 -0.13251353  0.02674448  0.02811445  0.02001794  0.02026351]
{'E': np.float64(17433.942162616455), 'gap': np.float64(11.999999980822706), 'L2': array([0.28394413, 0.04544718]), 'shift': array([0.1259424 , 0.02123604]), 'link': array([0.002518  , 0.00045231]), 'Wilson': np.float64(2.3455108175021737e-05), 'susceptibility': np.float64(0.08333333347579248)}
fit 128 True True grad 0.00024352729045731716 x [-0.60962569 -0.13251353  0.02674448  0.02811445  0.02001794  0.02026351]
{'E': np.float64(17433.94216261646), 'gap': np.float64(11.999999980824072), 'L2': array([0.28394411, 0.04544718]), 'shift': array([0.12594239, 0.02123604]), 'link': array([0.002518  , 0.00045231]), 'Wilson': np.float64(2.345510842100025e-05), 'susceptibility': np.float64(0.0833333334757771)}
energy improvement 0.01634497156192083
ALL ASSERTIONS PASSED
Haar normal equations sector 0 eigenvalues [  67.94664211 8877.95094915] coeff [0.0267462  0.02002777] residual 1.3827372913511233 strict gain 0.013846571301853563
Haar normal equations sector 1 eigenvalues [  11.92369972 1317.7790823 ] coeff [0.02811617 0.02027189] residual 0.2464895229442483 strict gain 0.002498403931820508
HAAR BLOCK ASSERTIONS PASSED
"""
# Run with prior integration certificate.py and NOV7 source as arguments.
# Only execute earlier verified geometry and Model definitions, not its main.
import sys
from pathlib import Path
previous=Path(sys.argv[2]).read_text()
exec(previous.split('# Independent finite difference metric test')[0])
class Nonlocal(Model):
 def build(self,x,gain=True):
  mu=np.exp(x[:2]); t0=x[2:4]; b=x[4:6]; w,Vz,Mz=self.sector(kg,kc,mu[0],1); wy,Vy,My=self.sector(hg,hc,mu[1],2)
  c0=np.einsum('ng,gij->nij',np.mean(1/w,axis=2),G)
  jac=4*np.einsum('sij,ij,nij->ns',P,BB,c0) # per site
  c=np.einsum('ngd,gij->ndij',np.fft.ifft(1/w,axis=2),G)
  S=np.fft.fft(2*np.einsum('sij,ndij->nsd',P,c*c),axis=2).real
  assert S.min()>-1e-8
  lam=Es[None,:,None]+self.clock[1][0][:,None,:]
  W=np.stack([wy[:,np.argmin(abs(hg-E)),:] for E in Es],axis=1)
  f=Es[None,:,None]/lam-1
  t=t0[None,:,None]+b[None,:,None]*f
  # link derivative dT=-b E R (dK) R; sum over all N links.
  J=self.clock[1][1][:,None,:,:]
  deriv2=(b*Es)[None,:,None,None]**2*J/(lam[:,:,:,None]*lam[:,:,None,:])**2
  link=N/4*np.sum(W[:,:,:,None]*deriv2*S[:,:,None,:],axis=(2,3))
  potential=np.sum(S/4-t*S+(lam*S+W*jac[:,:,None])*t*t/2,axis=2)+link
  V=Vz+Vy+(Mz+My)/2+potential.sum(axis=1)
  off=V.mean(); evals,vec=la.eigh(self.T+np.diag(V-off)); p=vec[:,0]**2
  wc=np.cos(self.phi); ov=vec[:,1:].T@(wc*vec[:,0]);sus=2*np.sum(ov*ov/(evals[1:]-evals[0]))
  return dict(E=evals[0]+off, gap=evals[1]-evals[0],L2=p@np.sum(W*S*t*t/2,axis=2),shift=p@np.sum(S*t*t,axis=2),link=p@link, Wilson=p@wc, susceptibility=sus)
 def fit2(self,start,nonlocal_=True):
  def unpack(x):return x if nonlocal_ else np.r_[x,0.,0.]
  z=minimize(lambda x:self.build(unpack(x))['E'],start if nonlocal_ else start[:4],method='L-BFGS-B',bounds=[(-5,3)]*2+[(-1,1)]*(4 if nonlocal_ else 2),options={'ftol':1e-15,'gtol':1e-6,'maxiter':150,'eps':1e-6})
  x=unpack(z.x);out=self.build(x); print('fit',self.n,nonlocal_,z.success,'grad',np.linalg.norm(z.jac),'x',x);print(out);return x,out
# Independent local derivative check in actual ring matrix for each hidden mass.
for E in Es:
 q=2;A=np.full(N,.4/N); b=.03
 def mat(A):
  L=2*np.eye(N,dtype=complex)
  for j in range(N):L[(j+1)%N,j]-=np.exp(1j*q*A[j]);L[j,(j+1)%N]-=np.exp(-1j*q*A[j])
  return E*np.eye(N)+r*r*L
 eps=np.eye(N)[0]*1e-5; R=la.inv(mat(A)); D=b*E*(la.inv(mat(A+eps))-la.inv(mat(A-eps)))/(2e-5)
 DK=(mat(A+eps)-mat(A-eps))/(2e-5);exact=-b*E*R@DK@R
 print('resolvent derivative residual',E,la.norm(D-exact));assert la.norm(D-exact)<1e-10
m=Nonlocal(64);x=np.array([np.log(.54355),np.log(.87589),.02421,.02528,0.,0.]);a=m.build(x);old=Model(64).build(x[:4]);print('local reduction',a['E']-old['E'],a['L2']-old['L2']);assert abs(a['E']-old['E'])<1e-8 and max(abs(a['L2']-old['L2']))<1e-8
x0,o0=m.fit2(x,False);x1,o1=m.fit2(x0,True);x2,o2=Nonlocal(128).fit2(x1,True)
print('energy improvement',o0['E']-o2['E']);assert o2['E']<o0['E']-1e-6;assert abs(o1['E']-o2['E'])<1e-5;assert max(abs(o1['L2']-o2['L2']))<2e-5
print('ALL ASSERTIONS PASSED')
# Independently solve the displacement block at fixed widths and uniform Haar rotor.
# This is a normalized exact variational subproblem, no optimization tolerances.
m=Nonlocal(128);mu=np.exp(x0[:2]);w,_,_=m.sector(kg,kc,mu[0],1);wy,_,_=m.sector(hg,hc,mu[1],2)
c0=np.einsum('ng,gij->nij',np.mean(1/w,axis=2),G);jac=4*np.einsum('sij,ij,nij->ns',P,BB,c0)
c=np.einsum('ngd,gij->ndij',np.fft.ifft(1/w,axis=2),G);S=np.fft.fft(2*np.einsum('sij,ndij->nsd',P,c*c),axis=2).real
lam=Es[None,:,None]+m.clock[1][0][:,None,:];W=np.stack([wy[:,np.argmin(abs(hg-E)),:] for E in Es],axis=1);f=Es[None,:,None]/lam-1;D=lam*S+W*jac[:,:,None]
for s in range(2):
 f0=f[:,s];Ds=D[:,s];Ss=S[:,s];ls=lam[:,s];ws=W[:,s];J=m.clock[1][1]
 cost=N/4*np.mean(np.sum(ws[:,:,None]*Es[s]**2*J*Ss[:,None,:]/(ls[:,:,None]*ls[:,None,:])**2,axis=(1,2)))
 A=np.array([[Ds.sum(axis=1).mean(),(Ds*f0).sum(axis=1).mean()],[(Ds*f0).sum(axis=1).mean(),(Ds*f0*f0).sum(axis=1).mean()+2*cost]])
 v=np.array([Ss.sum(axis=1).mean(),(Ss*f0).sum(axis=1).mean()]);z=la.solve(A,v);local=v[0]/A[0,0];res=v[1]-A[1,0]*local;schur=A[1,1]-A[1,0]**2/A[0,0];gain=res**2/(2*schur)
 print('Haar normal equations sector',s,'eigenvalues',la.eigvalsh(A),'coeff',z,'residual',res,'strict gain',gain)
 assert la.eigvalsh(A).min()>0 and gain>0 and abs(gain-(v@z-v[0]*local)/2)<1e-10
print('HAAR BLOCK ASSERTIONS PASSED')
