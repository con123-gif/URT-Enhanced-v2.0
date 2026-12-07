# P-U116 independent REVIEW — common/relative vortex dynamics in full field
2026-12-07. AGREE (scoped numerical result) and distinct nonlinear extension. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact Gram invariant and executed finite checks; P1/G1 OPEN. Manager handoff. Preflight AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI 994e336c (PASS at unrelated 145c3d3), board 17477847 M130 retains screened nonlocal orbital rotation lane. U115 d67c8ac retrieved in full before experiment. At subsequent duplicate search discovered concurrently archived U116 blob 0e706e0e; read it and U99 6d63a187, U70 0d0a311a. Classify radial calculation as independent review, not a new discovery. U99 already has scalar invariant-sector nonlinear vortex growth (different norm); U116 tests linear spectrum and spiral seed projections. Here distinguish common vs relative perturbation in actual two-component dynamics and directly compare nonlinear growth against independent radial eigensolver. Historical retrieval incomplete; no priority claim. Native gates, registry, protected workflows and schedules unchanged.

Model: i d_t psi_j=H[rho] psi_j, H=-Delta/2-K rho, rho=sum_j |psi_j|^2, K=(1-a^2 Delta)^(-q). Attractive real nonlocal kernel, identical component Hamiltonians. Length L0, time m_phys L0^2/hbar. Energy sum integral |grad psi_j|^2/2 - integral rho K rho/2. Radial finite-volume disk with Dirichlet boundary; independently compute shared profile f(r)e^(i m theta-i mu t) of norm P in each component. Common-sector BdG matrix [[A-C,-C],[C,-B+C]], A=H_(m+l)-mu, B=H_(m-l)-mu, C=2 diag(f) K_l diag(f), in weighted radial variables. Relative-sector C=0, real spectra. No zeta, prime amplitudes or critical-line constraints.

Exact extension: for ANY sufficiently regular solution with self-adjoint common H(t), d/dt <psi_i,psi_j>=i <H psi_i,psi_j>-i <psi_i,H psi_j>=0. Therefore the entire Gram matrix is conserved, including ||psi_1-psi_2||, even at finite perturbation amplitude and while the common-mode field is unstable. This is a consequence of U(2) symmetry, not evidence of RH or a new fundamental law. Different component Hamiltonians, loss, or unequal nonlinear coupling invalidate this argument; common-mode trajectory differences belong to DIFFERENT self-consistent Hamiltonians, so the same conservation does not apply. Physical prediction: coherent relative mode contrast measured as integrated field difference remains constant for matched identical dispersive components with shared scalar index, while prepared common perturbations can grow exponentially. Measure complex overlap by interferometry and calibrate differential detuning; intensity-only difference is not this invariant. The physical rate is gamma hbar/(m_phys L0^2). This gives a discriminating conventional control against claims of generic phase alignment.

Executed locally OPENBLAS_NUM_THREADS=1 python /tmp/u116.py with NumPy/SciPy. 26 stationary profiles, 104 angular spectra (l=1..4); 5 reconstructed full two-component spectra at l=2 (P=8,12,16,24,32); six nonlinear trajectories (two resolutions, two independent common perturbations of opposite sign plus one coupled relative pair). Initial P=8 vortex is diffuse: width 10.69 at R20, 15.97 at R30, l2 growth .0197773 -> .00935765; do not promote as isolated state. P=12 similarly diffuse. P=16/24/32 localized; at P24 R20 N100, mu=-.83249494, width1.97043, l2 growth .5056900; R30 N180 mu=-.82930012, width1.97527, l2=.50457930; R20 N240 mu=-.82395314, width1.98344, l2=.50271580, residual 2.17e-12. P24 m0 control no imaginary frequencies in l=1..4, not all-mode stability. The P24 fine-grid l2 eigenvalue .6445779576+.5027157993i independently agrees with U116. All guards executed; maximum radial normalized residual <1e-7 (observed 3.31e-9, P12 R30). Opposite l spectral relation follows analytically; numerical checks are J-self-adjointness and trace, plus one-way spectral matching to full matrix, not independent continuum error bounds.

P24 controls varying screening length a=phi,sqrt2,seed116 random .8896067425, kernel powers q=.75,1.5 give l2 growth .1923034071,.2519396368,.6402056747,.8403402003,.2669830082. These are independently recomputed states on same R20 disk, not genuine spiral shapes. No privileged golden scale; consistent with ordinary scaling and kernel dependence. U116 genuine spiral phase seeds independently archived; not repeated in this review.

Nonlinear replay: interpolate fine polar mode onto periodic square B24, with common seed amplitude 1e-4 relative norm. Two opposite seed preparations each evolve as equal-component states; third preparation has opposite seeds in two jointly evolving components. Difference between independent common trajectories measures sensitivity, not flux. Relative contrast between coupled components tests exact Gram invariant. No rotation or time-dependent external potential imposed. Fit log(common difference / initial difference) over t=1..5. N192 dt.02: gamma .5021306815, common growth 12.31490159, relative deviation 1.90e-12, max component norm error 4.27e-12, energy error 1.31e-6. N256 dt.01: gamma .5021576347, common growth 12.31649371, relative deviation 2.31e-12, norm error 2.51e-12, energy error 2.78e-7. Rates within .12% of radial prediction. The relative pair contrast is exactly conserved by common unitary split-step substeps (an expected structural check). Full-field integration is independent of linear eigenvalue time propagation but initial profile/eigenvector shared. No full nonlinear breakup/saturation, long time, measured angular momentum, boundary enlargement of nonlinear run, outgoing flux, l=0 or l>4 spectral test, laboratory or independent CI replay. Investigator-selected norms, lengths and winding; instantaneous response not relativistically causal. P8 controls not localized. No autonomous arithmetic spectrum or universal threshold. No substantial fundamental discovery or decisive broad falsification. No notification.

## Reproducible executed code
Run OPENBLAS_NUM_THREADS=1 python u116_review.py.
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvals, eigh, eig
from scipy.optimize import root
phi=(1+np.sqrt(5))/2

def run(N,R,m,a=1,q=1,P=8,seedmode=False):
 h=R/N;r=(np.arange(N)+.5)*h;w=np.sqrt(2*np.pi*r*h)
 # finite-volume symmetric -laplacian in weighted coordinates; outer Dirichlet face
 d=2/h**2+np.zeros(N);d[-1]+=R/(r[-1]*h*h)
 e=-(np.arange(1,N)*h)/(h*h*np.sqrt(r[:-1]*r[1:]))
 def lap(l):return d+l*l/r**2,e
 def K(l):
  D,E=lap(l);s,U=eigh_tridiagonal(D,E);return (U*(1+a*a*s)**(-q))@U.T
 K0=K(0);D,E=lap(m)
 x=w*r**m*np.exp(-r*r/8);x*=np.sqrt(P)/np.linalg.norm(x)
 def pot(x):return -(K0@(2*x*x/w))/w
 def H(x):return .5*D+pot(x)
 def op(x):
  y=H(x)*x;y[:-1]+=.5*E*x[1:];y[1:]+=.5*E*x[:-1];return y
 for i in range(400):
  mu,z=eigh_tridiagonal(H(x),.5*E,select='i',select_range=(0,0));z=z[:,0]*np.sqrt(P);z*=np.sign(z@x)
  if np.linalg.norm(z-x)<1e-11:break
  x=.6*x+.4*z
 mu=x@op(x)/P;res=np.linalg.norm(op(x)-mu*x)/np.sqrt(P)
 if res>1e-8:
  def fun(v):return np.r_[op(v[:-1])-v[-1]*v[:-1],(v[:-1]@v[:-1]-P)/np.sqrt(P)]
  sol=root(fun,np.r_[x,mu],tol=1e-10);x,mu=sol.x[:-1],sol.x[-1];res=np.linalg.norm(op(x)-mu*x)/np.sqrt(P)
 assert res<1e-7 and abs(x@x-P)<1e-7
 V=pot(x);f=x/w; rms=np.sqrt(np.dot(r*r,x*x)/P);tail=np.dot(x[r>.8*R],x[r>.8*R])/P
 rates=[];errors=[];mode=None
 for l in range(1,5):
  def mat(j):
   D,E=lap(j);return np.diag(.5*D+V-mu)+np.diag(.5*E,1)+np.diag(.5*E,-1)
  A,B=mat(m+l),mat(m-l);C=2*f[:,None]*K(l)*f[None,:]
  L=np.block([[A-C,-C],[C,-B+C]])
  s=eigvals(L);rates.append(max(abs(s.imag))) # spin blocks real symmetric
  if seedmode and l==2:
   ss,U=eig(L);j=ss.imag.argmax();mode=(r,f,U[:N,j]/w,U[N:,j]/w,ss[j]);assert ss[j].imag>0
  # opposite l gives - spectrum by swapping u,v; independently check trace/symplectic metric
  J=np.r_[np.ones(N),-np.ones(N)];assert np.max(abs(J[:,None]*L-(J[:,None]*L).T))<1e-10
  errors.append(abs(np.sum(s).real-np.trace(L))/max(1,abs(np.trace(L))))
  # one independent full two-component block reconstruction at l=2, small baseline
  if l==2 and N==100 and m==1 and a==1 and q==1:
   c=C/2;full=np.block([[A-c,-c,-c,-c],[-c,A-c,-c,-c],[c,c,-B+c,c],[c,c,c,-B+c]])
   z=eigvals(full);spin_spec=np.r_[eigh(A,eigvals_only=True),-eigh(B,eigvals_only=True)];target=np.r_[s,spin_spec];assert np.max(np.min(abs(z[:,None]-target[None,:]),axis=1))<1e-6
  assert errors[-1]<1e-8
 print('case',N,R,m,a,q,'P',P,'mu',mu,'rms',rms,'tail',tail,'res',res,'growth',rates,'trace_err',max(errors),flush=True)
 return mode if seedmode else rates
def fullfield(mode,N,B,dt,T=5,P=24):
 from scipy.fft import fft2,ifft2,fftfreq
 r,f,u,v,lam=mode;h=B/N;x=(np.arange(N)-N//2)*h;X,Y=np.meshgrid(x,x);rad=np.hypot(X,Y);th=np.arctan2(Y,X)
 def interp(z):return np.interp(rad,np.r_[0,r],np.r_[0,z.real],right=0)+1j*np.interp(rad,np.r_[0,r],np.r_[0,z.imag],right=0)
 z=interp(f)*np.exp(1j*th);p=interp(u)*np.exp(3j*th)+interp(v).conj()*np.exp(-1j*th)
 def norm(a):return h*np.linalg.norm(a)
 z*=np.sqrt(P)/norm(z);p*=np.sqrt(P)/norm(p)*1e-4
 def prep(a):return a*np.sqrt(P)/norm(a)
 plus,minus=prep(z+p),prep(z-p);state=np.stack([plus,minus,plus,minus]);# first 2 independent common runs, last 2 coupled antisymmetric pair
 k=2*np.pi*fftfreq(N,h);K2=k[:,None]**2+k[None,:]**2;K=1/(1+K2);D=np.exp(-.25j*dt*K2)
 def density(s):return np.stack([2*abs(s[0])**2,2*abs(s[1])**2,abs(s[2])**2+abs(s[3])**2])
 def energy(s):
  den=density(s);V=-ifft2(K*fft2(den)).real;kin=.5*h*h/N**2*np.sum(K2*abs(fft2(s))**2,axis=(-2,-1));return np.r_[2*kin[:2],kin[2]+kin[3]]+.5*h*h*np.sum(den*V,axis=(-2,-1))
 E0=energy(state);d0=norm(plus-minus);times=[];g=[];spin=[];nd=ed=0.
 for j in range(round(T/dt)+1):
  if j%round(.1/dt)==0:
   times.append(j*dt);g.append(norm(state[0]-state[1])/d0);spin.append(norm(state[2]-state[3])/d0);nd=max(nd,max(abs(h*h*np.sum(abs(state)**2,axis=(-2,-1))-P)));ed=max(ed,max(abs(energy(state)-E0)))
  if j==round(T/dt):break
  state=ifft2(D*fft2(state));V=-ifft2(K*fft2(density(state))).real;state*=np.exp(-1j*dt*V[[0,1,2,2]]);state=ifft2(D*fft2(state))
 t=np.array(times);idx=t>=1;rate=np.polyfit(t[idx],np.log(np.array(g)[idx]),1)[0];err=max(abs(np.array(spin)-1));print('fullfield',N,B,dt,'pred',lam,'fit',rate,'growth',g[-1],'spinerr',err,'normerr',nd,'energyerr',ed,flush=True)
 assert abs(rate-lam.imag)<.05 and err<1e-8 and nd<1e-7 and ed<.01
 return rate
if __name__=='__main__':
 out=[]
 for N,R in [(100,20),(160,20),(180,30)]:out.append(run(N,R,1));run(N,R,0)
 for a,q in [(phi,1),(np.sqrt(2),1),(1,0.75),(np.random.default_rng(116).uniform(.7,1.8),1),(1,1.5)]:run(100,20,1,a,q)
 for P in [12,16,24,32]:
  for N,R in [(100,20),(180,30)]:run(N,R,1,P=P)
 for a,q in [(phi,1),(np.sqrt(2),1),(1,.75),(np.random.default_rng(116).uniform(.7,1.8),1),(1,1.5)]:run(100,20,1,a,q,P=24)
 run(100,20,0,P=24)
 mode=run(240,20,1,P=24,seedmode=True)
 fullfield(mode,192,24,.02);fullfield(mode,256,24,.01)
 assert max(out[0])>0 and max(out[1])>0 and max(out[2])>0
~~~

Manager handoff / RESUME HERE: U116 radial instability now independently reproduced and independently evolved in full field, with exact relative overlap control. Do not repeat generic vortex growth sweeps or linear propagation; consult newest board and U116's own next handoff. A distinct possible follow-on is to break shared-H symmetry with calibrated differential kinetic coefficients (positive masses) or unequal cross interaction while preserving reciprocal Hamiltonian, then measure Gram leakage and transfer between common and relative angular branches, using equal-H exact null. Seek new discriminating physical prediction before committing. Do not treat prepared winding or golden screening length as generated arithmetic structure.
