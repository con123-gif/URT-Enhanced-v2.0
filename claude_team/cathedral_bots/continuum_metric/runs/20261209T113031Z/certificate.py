"""
Conditional full-spin neutral pair via FFT screening and positive transfer — 20261209T113031Z.
Manager independent replay requested. Not established physical gate closure. No RH work.
Provenance: AGENTS, STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and opening
RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd read; seven requested Dec8
archives materialized, native v61 Hamiltonian sections inspected. Prior continuum
102735Z private checkpoint recovered; public blob 3827b96c51eba1545185b001115e551e79803710.
Manager 101439Z blob 2852d52cbae17c65b4925249a90d7fd16f62d1eb,
source_interactions 111930Z blob 57421b28bcd5fa045d2582f7bb0ea2c9fe985cc4,
gauge_pole 101703Z blob 00632b5313bb02a4f01cfadbcbbb4615019ada0d consulted.
Not exhaustive historical/CI reconciliation. Do not combine distinct actions.
Inherited conditional source masses, r, unit charge, canonical time, Maxwell
Gauss kernel; no measured constants, target insertion or new adjustable parameter.
No new native source minimization or derivation of these premises.

Construction: H(p)=d.Gamma, n=d/E. Predecessor static independent-band susceptibility
chi(q)=4 sum_b mean_p (1-n(p).n(p+q))/(E(p)+E(p+q)).
Use 1/(E+E')=integral_0^infty exp[-t(E+E')]dt; a_t=exp[-t(E-m)],
C[f](q)=mean_p f(p)f(p+q). Then chi=4 sum_b integral exp(-2mt)
[C[a_t]-sum_j C[a_t n_j]]dt. Each C is IFFT |FFT f|^2 / N^3.
This computes all q at O(order*N^3 log N), including Nyquist. Gauss-Laguerre
orders 20,32 checked against direct shifted sums. Numerical, not interval certification.
W(q)=1/(Q^2+chi(q)), Q_i=2 sin(q_i/2), W(0)=0 by neutrality. w=IFFT W,
w0=w(0). Since W>=0 and even, w0-w(x)>=0.
Full four-spin amplitude f(p) embeds as U f V*, U,V isometric positive/negative
energy frames at p+K/2,p-K/2. Conditional static no-pair operator
H_K=E(p+K/2)+E(p-K/2)+P_K(w0-w(x))P_K on the range of P_K.
H_K>=min(E+E') exactly. Positive transfer exp(-H_K) has these spectral energies
in declared unit time. Unlike prior radial rank-one trial, uses every momentum
and both spin states. No identification with native Wilson-dressed correlator.
Finite K is a twist, not necessarily ordinary untwisted torus sector.
Finite eigenvalue below min(E+E')+w0 is not infinite-volume binding proof;
this is separated-pair reference, not finite-volume scattering continuum.
Previous continuum variational bound remains separate.

Reproduce: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u certificate.py 8 12 16
then 24 32 with longer runtime. NumPy SciPy. Original executed code follows
(docstring and stdout appended for public readability).
"""
import numpy as np
from scipy.fft import fftn,ifftn
from scipy.special import roots_laguerre
from scipy.sparse.linalg import LinearOperator,eigsh
import sys
ms=np.array([1.71813132,3.43624633,3.43627896]);m=ms[0];r=.355508034923519
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1.,-1.]);I=np.eye(2)
G=np.array([np.kron(sx,sx),np.kron(sx,sy),np.kron(sx,sz),np.kron(sy,I),np.kron(sz,I)])
assert max(np.linalg.norm(G[i]@G[j]+G[j]@G[i]-2*(i==j)*np.eye(4)) for i in range(5) for j in range(5))<1e-12
axes=(0,1,2)
def mesh(N,shift=0):
 a=2*np.pi*(np.fft.fftfreq(N)+shift/N);return np.stack(np.meshgrid(a,a,a,indexing='ij'),axis=-1)
def d(p,m):return np.concatenate([np.sin(p),r*np.sum(1-np.cos(p),axis=-1)[...,None],np.full(p.shape[:-1]+(1,),m)],axis=-1)
def corr(f):return ifftn(abs(fftn(f,axes=axes))**2,axes=axes).real/np.prod(f.shape[:3])
def chi_fft(N,order):
 p=mesh(N,.5);chi=np.zeros(p.shape[:-1]);t,w=roots_laguerre(order)
 for mass in ms:
  D=d(p,mass);E=np.linalg.norm(D,axis=-1);n=D/E[...,None]
  for tj,wj in zip(t,w):
   a=np.exp(-tj*(E-mass)/(2*mass));chi+=4*wj/(2*mass)*(corr(a)-np.sum(corr(a[...,None]*n),axis=-1))
 assert abs(chi.flat[0])<1e-12 and chi.min()>-1e-12
 chi.flat[0]=0;return chi
def direct(N,idx):
 p=mesh(N,.5);q=mesh(N)[idx];z=0.
 for mass in ms:
  a=d(p,mass);b=d(p+q,mass);ea=np.linalg.norm(a,axis=-1);eb=np.linalg.norm(b,axis=-1)
  z+=2*np.mean(np.sum((a/ea[...,None]-b/eb[...,None])**2,axis=-1)/(ea+eb))
 return z
def pair(N,chi,K,screen=True):
 p=mesh(N);kv=np.array([K/2,0,0]);a=d(p+kv,m);b=d(p-kv,m);ea=np.linalg.norm(a,axis=-1);eb=np.linalg.norm(b,axis=-1)
 P=(np.eye(4)+np.einsum('...a,aij->...ij',a/ea[...,None],G))/2;M=(np.eye(4)-np.einsum('...a,aij->...ij',b/eb[...,None],G))/2
 U=P[...,:,:2];V=M[..., :,2:];U/=np.sqrt((1+a[...,4]/ea)/2)[...,None,None];V/=np.sqrt((1+b[...,4]/eb)/2)[...,None,None]
 assert np.max(abs(U.conj().swapaxes(-1,-2)@U-np.eye(2)))<1e-12 and np.max(abs(V.conj().swapaxes(-1,-2)@V-np.eye(2)))<1e-12
 Q2=np.sum(4*np.sin(p/2)**2,axis=-1);W=np.zeros_like(Q2);mask=Q2>0;W[mask]=1/(Q2[mask]+(chi[mask] if screen else 0));w0=W.mean();wr=ifftn(W).real;assert wr.max()<=w0+1e-13
 kin=ea+eb-2*m;shape=(N,N,N,2,2);Ud=U.conj().swapaxes(-1,-2);Vd=V.conj().swapaxes(-1,-2)
 def mv(x):
  f=x.reshape(shape);z=U@f@Vd;z=fftn(ifftn(z,axes=axes)*wr[...,None,None],axes=axes);return (kin[...,None,None]*f-Ud@z@V).ravel()
 dim=4*N**3;op=LinearOperator((dim,dim),matvec=mv,dtype=np.complex128)
 v0=np.zeros(shape,complex);v0[...,0,0]=np.exp(-np.sum(p*p,axis=-1)/(2*.08**2));v0=v0.ravel();v0/=np.linalg.norm(v0)
 rng=np.random.default_rng(2);x=rng.normal(size=dim)+1j*rng.normal(size=dim);y=rng.normal(size=dim)+1j*rng.normal(size=dim)
 assert abs(np.vdot(x,mv(y))-np.vdot(mv(x),y))<1e-9*np.linalg.norm(x)*np.linalg.norm(y)
 ev,vec=eigsh(op,k=1,which='SA',v0=v0,tol=2e-9,maxiter=1500,ncv=12);e=ev[0];f=vec[:,0];res=np.linalg.norm(mv(f)-e*f);assert res<1e-7
 threshold=np.min(ea+eb)-2*m;assert e<threshold+1e-9
 z=U@f.reshape(shape)@Vd;z=ifftn(z,axes=axes)*np.sqrt(N**3);prob=np.sum(abs(z)**2,axis=(-1,-2));assert abs(prob.sum()-1)<1e-10
 coords=mesh(N)*N/(2*np.pi);rms=np.sqrt(np.sum(prob*np.sum(coords**2,axis=-1)))
 print('pair',N,K,'screen',screen,'energy',2*m+w0+e,'binding',threshold-e,'self',w0,'rms',rms,'res',res,flush=True);return 2*m+w0+e
if __name__=='__main__':
 for N in map(int,sys.argv[1:] or ['8','12','16']):
  c=chi_fft(N,20);c2=chi_fft(N,32);err=np.max(abs(c-c2));checks=[(1,0,0),(1,1,0),(N//2,0,0),(N//2,N//2,N//2),(2,1,3)];err2=max(abs(c2[idx]-direct(N,idx)) for idx in checks);print('screen',N,'order error',err,'direct error',err2,flush=True);assert max(err,err2)<1e-9
  E=[pair(N,c2,K) for K in [0.,2*np.pi/N]];print('finite twist slope squared',N,(E[1]**2-E[0]**2)/(2*np.pi/N)**2,flush=True);pair(N,c2,0.,False)
 print('ALL ASSERTIONS PASSED',flush=True)

"""
Exact stdout, completed first run and partial second:
screen 8 order error 9.992007221626409e-16 direct error 2.220446049250313e-16
pair 8 0.0 screen True energy 3.6476614506660225 binding 0.00033783849001421207 self 0.21173664915603702 rms 4.00791756630573 res 2.4703530769994722e-14
pair 8 0.7853981633974483 screen True energy 3.7322325439937427 binding 0.00038704192020308503 self 0.21173664915603702 rms 3.998985361397959 res 2.639729873195759e-11
finite twist slope squared 8 1.0117944807630401
pair 8 0.0 screen False energy 3.660483844339668 binding 0.0003844210506088698 self 0.2246056253902771 rms 4.0041660108364034 res 1.7115172295797446e-14
screen 12 order error 7.771561172376096e-16 direct error 4.440892098500626e-16
pair 12 0.0 screen True energy 3.656500835041028 binding 0.0002769580008073039 self 0.2205151530418359 rms 5.932273351276087 res 2.8234680597326833e-13
pair 12 0.5235987755982988 screen True energy 3.6953370087924107 binding 0.0002949890235701552 self 0.2205151530418359 rms 5.924830545948425 res 1.5905385440482644e-11
finite twist slope squared 12 1.0414420528435016
pair 12 0.0 screen False energy 3.669889041672725 binding 0.00031572260471646326 self 0.23394212427744152 rms 5.924516389835496 res 9.033901853141671e-14
screen 16 order error 1.1102230246251565e-15 direct error 3.3306690738754696e-16
pair 16 0.0 screen True energy 3.660923113327631 binding 0.0002624566040832116 self 0.22492292993171448 rms 7.84053059493983 res 2.449772658039474e-13
pair 16 0.39269908169872414 screen True energy 3.6830214153324135 binding 0.00027230379787972214 self 0.22492292993171448 rms 7.833232323406787 res 2.300604806698139e-11
finite twist slope squared 16 1.0523701498408737
pair 16 0.0 screen False energy 3.674593180083997 binding 0.0002997785210216983 self 0.2386303186050185 rms 7.826591192117996 res 3.653180035180085e-13
ALL ASSERTIONS PASSED
screen 24 order error 1.1102230246251565e-15 direct error 2.220446049250313e-16
pair 24 0.0 screen True energy 3.6653375099315015 binding 0.0002633154817375325 self 0.22933818541323922 rms 11.579449025909385 res 3.074281789517744e-13
pair 24 0.2617993877991494 screen True energy 3.675240012238098 binding 0.00026797157985502043 self 0.22933818541323922 rms 11.571609338169795 res 1.8363013023786198e-11
finite twist slope squared 24 1.0605665573110308
pair 24 0.0 screen False energy 3.679286952972851 binding 0.00030214481804250744 self 0.24332645779089368 rms 11.544937796157535 res 3.9844827454596377e-13
screen 32 order error 8.881784197001252e-16 direct error 2.220446049250313e-16
pair 32 0.0 screen True energy 3.6675341754155477 binding 0.00027618208344581334 self 0.23154771749899344 rms 15.185634288137457 res 1.8947297034715005e-13
pair 32 0.19634954084936207 screen True energy 3.6731201501006723 binding 0.00027911739672472225 self 0.23154771749899344 rms 15.176802643228191 res 8.31483389391914e-12
finite twist slope squared 32 1.0635892926868118

N32 unscreened control timed out; no all-run PASS. Direct discrepancy <=4.45e-16;
order difference <=1.12e-15. All reached assertions passed. Residual <=2.64e-11
does not give rigorous lowest-eigenvalue enclosure. RMS radius grows with box:
still delocalized, no continuum extrapolation. Slopes not locked to conditional
unit bare photon. No scalar or transverse exchange/self, fluctuation re-minimization,
annihilation, full local Gauss transport or native physical pole. No independent
review or CI. Next: precondition or restrict nested momentum boxes with controlled
Schur complement of omitted kinetic sector, resolve L>=128; apply full projected
transverse operator from same screened bath; construct gauge-invariant correlator
and derive native time/current normalization. Manager replay FFT/direct identity
and full spin operator. No qualifying breakthrough.
Private original code SHA256 e088ffeae9a7a34eeada4506e6d7d251c51b563827eb297fe62de60909414c3c.
"""
