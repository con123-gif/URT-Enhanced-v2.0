# P-U113 — full wave-field test of Gaussian orbital equilibria
2026-12-07. Manager handoff. Local numerical experiment, PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Preflight root AGENTS, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 31df415d (prior PASS only), BOARD bc5aad6b (M125 retained screened nonlocal orbital lane; M126 latest manager result). U112 commit 11183839355dd97a7e3ad7dcd2b7b1eb34ec822b establishes a positive fixed-angular-momentum Gaussian Hessian, not PDE stability. U111 used prepared fields, U110 fixed shape. This run specifically tests U112's independently optimized initial data against unrestricted field evolution, not a repeat of U111. Full historical retrieval and targeted archive-wide duplication search incomplete; no priority claim.

Hypothesis: the stable reduced orbit may survive unrestricted conservative field dynamics. Model in units L0, m L0^2/hbar, with independent dimensionless powers P_j, i psi_j,t = -laplacian psi_j/2 - [K*(rho1+rho2)] psi_j, Fourier multiplier (1+k^2)^(-q), rho_j=|psi_j|^2. Hamiltonian E= sum integral |grad psi_j|^2/2 - integral rho K*rho/2; on infinite plane rotational invariance conserves angular momentum Lz and translation invariance conserves momentum. Each norm is separately conserved. Periodic numerical square does not have exact continuous rotation symmetry. U112 Gaussian roots w_j,d are found independently by quadrature and gradient root solve; centroids at -P2*d/(P1+P2), +P1*d/(P1+P2) and boosts v_y=Omega*c_j, Omega=L/(mu*d^2). No prime or zeta data, no forced trajectory. A rigid relative equilibrium in rotating frame requires (H[psi]-Omega Lz)psi_j=mu_j psi_j; residual per norm computed by subtracting the real expectation mu_j. This tests stationarity of the Gaussian seed, not absence of other stationary states.

Executed local SciPy FFT Strang splitting. Nine half-orbit profiles, including three baseline resolutions/domain tests and golden, sqrt2, q=2, seeded random multiplier, no-boost, decoupled cross-interaction controls. For baseline P1=P2=8,L=4,q=1, w=2.04210797,d=2.06715864,Omega=.23401968. Initial rotating residual .06530396 per sqrt norm (dimensionless energy). At half predicted period, centroid separation shrank to .29032549 of initial, widths expanded to 1.53973 and 1.53972 of initial, unwrapped centroid phase / predicted phase=1.19646. Refined N=160 dt=.02 (B=48) gives .29073161, widths 1.53841 and 1.53840, phase ratio 1.19510. Larger domain B=60,N=160,dt=.04 gives .28967647, widths 1.54003 and 1.54003, phase ratio 1.19571. Thus the particular Gaussian orbit is not a rigid full-field solution; a positive reduced Hessian is insufficient to certify even persistence of its prepared separation. This is NOT an instability proof for any exact PDE relative equilibrium, because initial residual is nonzero. It does not falsify broader RH-as-physics.

Half predicted period (different physical time per profile); final separation / seed separation; max width / seed width; residual per sqrt norm:
baseline .29032549; 1.53973,1.53972; .065304,.065304
golden P2/P1 .55491041; 1.58142,1.26369; .146526,.116807
sqrt2 .50001606; 1.57646,1.31782; .119326,.099828
power q=2 .41147186; 1.50641,1.50624; .026979,.026979
random seed112 .45693589; 1.49806,1.49805; .054582,.054582
no boost .41907066 (minimum .00041876); 1.31895,1.31895; .134015,.134015
uncoupled 3.29945923; 1.86239,1.86249; .096367,.096367.
No special golden protection; not a matched-energy or matched-time experiment, golden population ratio not genuine spiral geometry. Phase is unreliable for almost coincident centroids (no-boost control). No frequency spectrum inferred.

Initial attempt used two periods; baseline/refined/box completed, but final centroid separation and widths were domain-sensitive (final separation fractions .53967 vs .65655 and max widths 2.9155 vs 3.3170); angular momentum drift .919 vs .420, edge populations .0256 vs .0203. Unbounded root search then admitted a spurious asymptotically small gradient at huge width/distance for golden control, underflowed initial field and timed out. Corrected root acceptance to bounded finite compact roots with multiple starts; shortened all primary runs to half predicted orbit to limit wraparound. No claim of long-time stability. Final run completed nine profiles, all numerical guards passed; max absolute norm error 1.372e-12, max absolute sampled E drift 4.795e-4 (golden); baseline dt-halving reduces E error 5.522e-5 to 1.381e-5. Baseline enlarged-domain angular momentum drift 1.666e-6 vs 1.959e-4 smaller domain. Power control has angular momentum error .01963 and edge fraction .00327; needs larger domain before quantitative interpretation. Box and timestep/mesh refinements only for baseline; random kernel seed is one control only; nonlocal instantaneous material response and finite time; no CI or laboratory replay. Physical prediction: in a two-envelope screened attractive medium prepared with Gaussian widths and boosts at the reduced minimum, simultaneous imaging of centroids and widths should detect appreciable departure from the predicted rigid orbit within half its predicted period, even with approximate energy and angular momentum conservation. Material calibration and validity of envelope approximation required.

## Executed replay
Run OPENBLAS_NUM_THREADS=1 python u113.py using NumPy/SciPy. 
~~~python
import numpy as np
from scipy.special import j0,j1
from scipy.optimize import root
from numpy.polynomial.legendre import leggauss
from scipy.fft import fft2,ifft2,fftfreq
phi=(1+np.sqrt(5))/2

def kernel(k,q,seed):
 K=(1+k*k)**(-q)
 if seed is not None:
  a=np.random.default_rng(seed).uniform(-.25,.25,4);K*=np.exp(sum(a[i]*np.cos((i+1)*k) for i in range(4)))
 return K

def equilibrium(ratio,q,L,seed):
 P=np.array([8.,8.*ratio]);mu=np.prod(P)/sum(P)
 k,W=leggauss(160);k=8*(k+1);W=8*W;b=W*k*kernel(k,q,seed);c=np.prod(P)/(2*np.pi);pref=P**2/(4*np.pi)
 def grad(x):
  w=x[:2];d=x[2];A=b[:,None]*np.exp(-k[:,None]**2*w**2/2);C=b*np.exp(-k*k*sum(w*w)/4);J=j0(k*d)
  return np.r_[-P/w**3+pref*np.sum(A*k[:,None]**2*w,axis=0)+c*np.dot(C*J,k[:,None]**2*w/2),c*np.dot(C,k*j1(k*d))-L*L/(mu*d**3)]
 sols=[]
 for d0 in [.5,1.,2.,4.,6.]:
  z=root(lambda x:grad(np.exp(np.clip(x,-5,5))),np.log([1.5,1.5/ratio**.5,d0]));x=np.exp(np.clip(z.x,-5,5))
  if np.min(x)>.1 and np.max(x)<20 and np.linalg.norm(grad(x))<1e-8:sols.append(x)
 assert sols, (ratio,q,L,seed)
 x=min(sols,key=lambda x:x[2])
 return P,x,L/(mu*x[2]**2)

def simulate(name,ratio=1,q=1,L=4,seed=None,N=128,B=48,dt=.04,periods=.5,boost=1,coupled=True):
 P,x,om=equilibrium(ratio,q,L,seed);w=x[:2];d=x[2];a=B/N;xx=(np.arange(N)-N//2)*a;X,Y=np.meshgrid(xx,xx);k=2*np.pi*fftfreq(N,a);KX,KY=np.meshgrid(k,k);K2=KX*KX+KY*KY;K=kernel(np.sqrt(K2),q,seed);kin=np.exp(-.5j*K2*dt);cen=np.array([-P[1],P[0]])*d/sum(P)
 psi=np.array([np.sqrt(P[j]/np.pi)/w[j]*np.exp(-((X-cen[j])**2+Y*Y)/(2*w[j]**2)+1j*boost*om*cen[j]*Y) for j in range(2)])
 psi*=np.sqrt(P/(np.sum(abs(psi)**2,axis=(1,2))*a*a))[:,None,None]
 def f(z):return fft2(z,axes=(-2,-1))
 def inv(z):return ifft2(z,axes=(-2,-1))
 def potential(rho):
  if coupled:return -np.broadcast_to(inv(K*f(rho.sum(axis=0))).real,rho.shape)
  return -inv(K*f(rho)).real
 def obs(psi):
  rho=abs(psi)**2;ph=f(psi);norm=rho.sum(axis=(1,2))*a*a;dx=inv(1j*KX*ph);dy=inv(1j*KY*ph);lz=-1j*(X*dy-Y*dx);H=inv(.5*K2*ph)+potential(rho)*psi
  e=(.5*np.sum(abs(dx)**2+abs(dy)**2)+.5*np.sum(rho*potential(rho)))*a*a
  ang=(np.conj(psi)*lz).real.sum()*a*a
  cx=(rho*X).sum(axis=(1,2))*a*a/norm;cy=(rho*Y).sum(axis=(1,2))*a*a/norm
  width=np.sqrt((rho*((X-cx[:,None,None])**2+(Y-cy[:,None,None])**2)).sum(axis=(1,2))*a*a/norm)
  r=H-om*lz;mu=(np.conj(psi)*r).sum(axis=(1,2)).real*a*a/norm;r-=mu[:,None,None]*psi
  res=np.sqrt((abs(r)**2).sum(axis=(1,2))*a*a/norm)
  edge=rho[:,(abs(X)>B*.4)|(abs(Y)>B*.4)].sum()*a*a/sum(P)
  return np.r_[e,ang,norm,cx,cy,width,res,edge]
 out=[obs(psi)];t=[0.];steps=int(round(periods*2*np.pi/om/dt));stride=max(1,steps//200)
 for n in range(1,steps+1):
  psi*=np.exp(-.5j*dt*potential(abs(psi)**2));psi=inv(kin*f(psi));psi*=np.exp(-.5j*dt*potential(abs(psi)**2))
  if n%stride==0 or n==steps:out.append(obs(psi));t.append(n*dt)
 o=np.array(out);t=np.array(t);r=(o[:,5]-o[:,4])+1j*(o[:,7]-o[:,6]);rr=abs(r);phase=np.unwrap(np.angle(r));E=max(abs(o[:,0]-o[0,0]));A=max(abs(o[:,1]-o[0,1]));norm=np.max(abs(o[:,2:4]-P));edge=max(o[:,-1]);assert norm<1e-8 and E<.01
 print(name,'N B dt',N,B,dt,'w,d,om',w,d,om,'res0',o[0,10:12],'r min max final /d',np.array([min(rr),max(rr),rr[-1]])/d,'phase / expected',phase[-1]/(om*t[-1]),'width min/max /initial',o[:,8:10].min(axis=0)/w,o[:,8:10].max(axis=0)/w,'E L norm edge',E,A,norm,edge,flush=True)
 return np.r_[min(rr)/d,max(rr)/d,rr[-1]/d,phase[-1]/(om*t[-1]),o[:,8:10].max(axis=0)/w],o
if __name__=='__main__':
 a,_=simulate('base');b,_=simulate('refined',N=160,dt=.02);c,_=simulate('box',N=160,B=60);print('refinement differences',abs(a-b),abs(a-c),flush=True);assert max(abs(a-b))<.01 and max(abs(a-c))<.03
 for name,r,q,s in [('golden',phi,1,None),('sqrt2',np.sqrt(2),1,None),('power',1,2,None),('random',1,1,112)]:simulate(name,r,q,seed=s)
 simulate('no boost',boost=0);simulate('uncoupled',coupled=False)
~~~

Manager handoff / RESUME HERE: U112 reduced minimum does not by itself establish a full-field orbital solution. Next distinct step solve the rotating-frame nonlinear stationary equation (fix norms, allow independent chemical potentials and noncircular shapes, check residual and boundary localization; avoid unconstrained rotating energy descent because rotating-frame energy on infinite plane is unbounded below). Only then measure perturbation eigenmodes or frequency statistics. Do not extend repetitive prepared-Gaussian sweeps. No substantial new fundamental discovery, no user notification. Existing schedules, prior notes, Cathedral gates, registry and workflows unchanged. No independent CI replay of embedded Python.
