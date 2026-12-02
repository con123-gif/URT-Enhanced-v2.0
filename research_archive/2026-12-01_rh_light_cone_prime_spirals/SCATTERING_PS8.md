# PS8 — 2026-12-02: independently calculated wave-action trapping, matched geometry controls

Manager checkpoint P1 OPEN; continuation of SCATTERING.md PS7, not an RH proof. Read root AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), current BOARD.md (4dc838a31eb7c98e4e7b644fe98684870863676f), SCATTERING.md PS6/PS7. Earlier full conversations and old Cathedral queue not reread; separate physics-first lane supersedes old queue, no modifications to protected files. PS7 found no robust new phase locking in a weakly coupled broad initial preparation. This run changes the preparation to a single instantaneous eigenmode, tests an independently predicted trapping boundary, and includes matched power-law, uncoupled and randomized orientation controls. No prime or zeta input.

## Model and prediction

Use exactly PS7's closed scalar-wave metric a(x,theta;q)=a0(x)[1+eps sum_j f_j(x)cos(theta+q_j)], 0<=x<=2, periodic theta, Dirichlet ends, f_j=sin^4(pi(x-j)) on [j,j+1]. a0=e^-x or (1+x/2)^-2. Energy H=P^2/(2I)+p^T M^-1 p/2+u^T K u/2 with diagonal positive M and edge stiffness K from PS7. Each independently frozen lowest eigenpair solves Kv=omega^2 Mv, v^TMv=1. No spectral fit or measured constants. Dimensionless units x=x_phys/ell, t=c t_phys/ell, H=H_phys/E0, I=I_phys c^2/(E0 ell^2), omega_phys=(c/ell)omega. Model values eps=.3, I=.02, wave energy 1; these are experimental design choices not fundamental constants.

For one frozen normal oscillator J=E_wave/omega is the action (action integral divided by 2pi). For slowly varying q and an isolated positive eigenfrequency, leading adiabatic averaged energy is J omega(q), giving the rotor force -J partial_q omega. This follows from differentiating the generalized eigenproblem:
2 omega partial_q omega=v^T(K_q-omega^2 M_q)v. Cycle averages of the wave potential and kinetic forces with fixed action give exactly -J/(2 omega) times this expression. Neglect mode conversion, geometric velocity-dependent corrections and numerical angular lattice symmetry breaking; not an exact conservation law of the full dynamic system. Classical adiabatic reference: Wells and Siklos, https://arxiv.org/abs/physics/0610084.

Continuum simultaneous rotation gives omega(q)=omega(delta), delta=q1-q0; with zero total bare rotor momentum the relative kinetic energy is I delta_dot^2/4. The leading reduced Hamiltonian H_rel=I delta_dot^2/4+J omega(delta) predicts trapping if the initial energy is below both neighboring potential maxima, with critical initial relative speed at the minimum 2 sqrt(J Deltaomega/I). Small-amplitude period is 2pi sqrt(I/(2J omega''(delta_min))). This is a concrete wave-action mechanical prediction, not the zeta critical line. The finite angular grid has only discrete rotation invariance; the calculation of omega(delta) fixes q0=0, so this is an approximation to the continuum symmetry in full dynamics. No claim of uniform adiabatic error or exact separatrix. Physical experiment would independently measure static cavity eigenfrequency versus relative orientation, prepare one mode at known action, then release two free equal-inertia deformers at calibrated relative speed and compare trapping/winding. Ordinary wave mechanics predicts the threshold without prime inputs.

## Executed local NumPy/SciPy receipts (not CI/laboratory)

33-point periodic frozen-angle sweep, eps=.3, eigenfrequency barrier Deltaomega and minimum gap to second mode (dimensionless):
exp n=12,24,48: barriers 1.39827824e-5,3.76639930e-5,4.37991970e-5; gaps 1.26889115,1.28611113,1.29043291.
power n=12,24,48: barriers 5.56907854e-5,8.11296806e-5,8.79369397e-5; gaps 1.04692565,1.06084312,1.06433832.
Both minima at sampled aligned orientation, maxima at pi. n48 lowest min/max exp 1.64346535844/1.64350915763, power 1.63746779844/1.63755573538. Curvature exp 2.38307299e-5, power 4.87545118e-5; maximum departure from endpoint cosine interpolation exp 9.17278e-7, power 2.28698e-6. Finite grid convergence not rigorous continuum enclosure; exp barrier changes ~16% from n24 to n48. At eps=.15,n24 barriers 8.01158604e-6 and 1.72861745e-5; at eps=0 both exactly zero in sweep. No arithmetic inputs.

Full reciprocal symplectic split evolution, initialized at aligned minimum with instantaneous lowest eigenmode and wave energy 1. Two independent oscillator phases (0,pi/2) for each of two initial kinetic/barrier ratios r=.5,2. Opposite rotor momenta, positive initial delta_dot. Independent reduced Verlet comparison. At n16, dt~.01, I=.02, T=1.2 small-amplitude periods: exp below barrier max delta [1.47317,1.46766], above first pi crossing [47.03967,47.23967], reduced crossing 45.42968; power below [1.47058,1.45975], above crossing [29.71819,29.96817], reduced 28.45827. Relative H defects ~6.75e-5 and 6.70e-5 exceed the small barrier in this coarse run; use only as exploratory.

Refined n24, dt~.0025, T=.8 periods (exp 141.5783, power 95.6949):
exp barrier energy 2.29173543e-5, max relative H defect 4.22022833e-6; max action proxy |E_wave/(J omega(delta))-1| 9.25597351e-6. Below-barrier max delta [1.49153749,1.48503509], reduced 1.52314398; above-barrier first pi crossing [40.23700679,40.43450437], reduced 38.89202327. Above-barrier max delta [10.87398197,10.82308798]; min relative speed positive [.06295914,.06171506].
power barrier energy 4.95508824e-5, max relative H defect 4.18877780e-6; action proxy error 2.30022948e-5. Below-barrier max delta [1.47718092,1.46578841], reduced 1.51655140; above crossing [27.62247789,27.86997769], reduced 26.46497881. Above max delta [10.69996935,10.60884026]; min relative speed positive [.09111213,.09016797].
Below-barrier trajectories turned, never crossed pi, and reached negative delta; above ones crossed pi and kept positive relative speed throughout the observation. All eight refined outcomes agree qualitatively with independently predicted side of separatrix. Running times differ from reduced predictions by ~3–5%; no exact threshold established, only separated test points; action proxy errors comparable to barrier, so do not infer close-to-threshold accuracy. Energy defects smaller than barrier but not rigorous error bounds. No asymptotic locking/attractor claim.

Random control: 100000 seeded uniform relative orientations applied to the n48 static spline, at fixed initial relative kinetic energy equal to half of each barrier energy. Reduced model normalized potential mean/std exp .50962718/.35339511, power .51216249/.35342776. Predicted fractions below barrier .48871 and .48570 (not 100000 full PDE runs). Uncoupled control at any nonzero relative speed drifts exactly, no barrier, hence zero trapped fraction; eps=0 frozen sweep confirms no variation. Both geometries show practically identical normalized phase selection and generic wave-action mechanism, power control has roughly twice hyperbolic barrier. No prime statistics or zeta modes emerge; no reason to claim fundamental arithmetic law. This is a model-specific negative discriminator, not decisive falsification of broad RH-as-physics. No user notification requested.

## Reproduction code

Run spectrum sweeps and dynamics separately with OPENBLAS_NUM_THREADS=1 and adequate time. Executed locally; no CI or interval validation. 

~~~python
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.interpolate import CubicSpline

def setup(kind,nx,nt,eps):
 x=np.linspace(0,2,nx+1);dx=x[1];dth=2*np.pi/nt;vol=dx*dth;th=np.arange(nt)*dth
 a0=np.exp(-x) if kind=='exp' else (1+x/2)**-2
 f=np.stack([np.where((x>=j)&(x<=j+1),np.sin(np.pi*(x-j))**4,0.) for j in [0,1]])
 def geom(q):
  z=th[None,None,:]+q[:,:,None];a=a0[None,:,None]*(1+eps*np.einsum('jx,bjt->bxt',f,np.cos(z)))
  da=-eps*a0[None,None,:,None]*f[None,:,:,None]*np.sin(z)[:,:,None,:];return a,da
 def potential(u,a):
  A=(a[:,1:]+a[:,:-1])/2;B=(a+np.roll(a,-1,axis=2))/2
  du=np.diff(u,axis=1);dv=np.roll(u,-1,axis=2)-u;kx=vol/dx**2;kt=vol/dth**2
  E=.5*(kx*np.sum(A*du**2,axis=(1,2))+kt*np.sum(dv**2/B,axis=(1,2)))
  gu=np.zeros_like(u);ga=np.zeros_like(a);w=kx*A*du;gu[:,1:]+=w;gu[:,:-1]-=w
  w=kt*dv/B;gu+=np.roll(w,1,axis=2)-w;w=.25*kx*du**2;ga[:,1:]+=w;ga[:,:-1]+=w
  w=-.25*kt*(dv/B)**2;ga+=w+np.roll(w,1,axis=2);gu[:,[0,-1]]=0;return E,gu,ga
 def eig(d):
  a=geom(np.array([[0.,d]]))[0][0];ids=np.arange((nx+1)*nt).reshape(nx+1,nt)
  i=np.r_[ids[:-1].ravel(),ids.ravel()];j=np.r_[ids[1:].ravel(),np.roll(ids,-1,axis=1).ravel()]
  w=np.r_[(vol/dx**2*(a[1:]+a[:-1])/2).ravel(),(vol/dth**2/((a+np.roll(a,-1,axis=1))/2)).ravel()]
  mat=coo_matrix((np.r_[w,w,-w,-w],(np.r_[i,j,i,j],np.r_[i,j,j,i])),shape=(ids.size,ids.size)).tocsc()[nt:-nt,nt:-nt]
  m=vol*a[1:-1].ravel();D=diags(1/np.sqrt(m));mat=D@mat@D
  l,v=eigsh(mat,k=2,sigma=0,which='LM',v0=np.ones(len(m)));idx=np.argsort(l);l=l[idx];v=v[:,idx];u=np.zeros_like(a);u[1:-1]=(v[:,0]/np.sqrt(m)).reshape(nx-1,nt)
  return np.sqrt(l),u
 return geom,potential,eig,vol

def spectrum(kind,nx,nt,eps):
 _,_,eig,_=setup(kind,nx,nt,eps);ds=np.linspace(0,2*np.pi,33);vals=np.array([eig(d)[0] for d in ds]);vals[-1]=vals[0]
 s=CubicSpline(ds,vals[:,0],bc_type='periodic');lo=ds[np.argmin(vals[:,0])];hi=ds[np.argmax(vals[:,0])];bar=np.ptp(vals[:,0])
 print('SPEC',kind,nx,eps,'min phase',lo,'max phase',hi,'min,max',vals[:,0].min(),vals[:,0].max(),'barrier',bar,'gap',np.min(vals[:,1]-vals[:,0]),'curvature',s(lo,2),'cos fit residue',np.max(abs(vals[:,0]-(vals[0,0]+vals[16,0])/2-(vals[0,0]-vals[16,0])/2*np.cos(ds))),flush=True)
 return s,lo,hi,bar

def dynamics(kind,nx,nt,I,dt,cycles=1.2,eps=.3):
 s,lo,hi,bar=spectrum(kind,nx,nt,eps);geom,potential,eig,vol=setup(kind,nx,nt,eps)
 w,v=eig(lo);om=w[0];J=1/om;rat=np.repeat([.5,2.],2);phase=np.tile([0.,np.pi/2],2);b=len(rat)
 q=np.zeros((b,2));a,_=geom(q);u=np.sqrt(2)/om*np.cos(phase)[:,None,None]*v[None];p=-np.sqrt(2)*np.sin(phase)[:,None,None]*vol*a*v[None];speed=2*np.sqrt(rat*J*bar/I);P=I/2*speed[:,None]*np.array([-1,1])
 def energy():
  a,_=geom(q);V,_,_=potential(u,a);W=V+.5*np.sum(p*p/(vol*a),axis=(1,2));return W+np.sum(P*P,axis=1)/(2*I),W
 def step(h):
  q[:]+=.5*h*P/I;a,da=geom(q);_,g,ga=potential(u,a);p[:]-=.5*h*g;P[:]-=.5*h*np.einsum('bxt,bjxt->bj',ga,da)
  vel=p/(vol*a);u[:]+=h*vel;P[:]+=.5*h*vol*np.einsum('bxt,bjxt->bj',vel*vel,da)
  _,g,ga=potential(u,a);p[:]-=.5*h*g;P[:]-=.5*h*np.einsum('bxt,bjxt->bj',ga,da);q[:]+=.5*h*P/I
 period=2*np.pi*np.sqrt(I/(2*J*s(lo,2)));T=cycles*period;n=int(np.ceil(T/dt));dt=T/n;H0,_=energy();err=0.;actionerr=0.;maxd=np.zeros(b);mind=np.zeros(b);minvel=np.full(b,np.inf);cross=np.full(b,np.nan)
 d=np.zeros(b);dv=speed.copy();md=np.zeros(b);mc=np.full(b,np.nan)
 for i in range(n):
  step(dt);dv-=dt*J/I*s(d,1);d+=dt*dv;dv-=dt*J/I*s(d,1)
  D=q[:,1]-q[:,0];maxd=np.maximum(maxd,D);mind=np.minimum(mind,D);minvel=np.minimum(minvel,(P[:,1]-P[:,0])/I);md=np.maximum(md,d)
  cross[np.isnan(cross)&(D>=np.pi)]=(i+1)*dt;mc[np.isnan(mc)&(d>=np.pi)]=(i+1)*dt
  if i%50==0 or i==n-1:
   H,W=energy();err=max(err,np.max(abs(H/H0-1)));actionerr=max(actionerr,np.max(abs(W/s(D)/J-1)))
 print('DYN',kind,nx,I,dt,'T',T,'barrier energy',J*bar,'relH error',err,'action proxy error',actionerr,'maxd',maxd,'mind',mind,'minvel',minvel,'cross',cross,'reduced max',md,'cross',mc,flush=True)
 assert err<.002
 return maxd,cross

if __name__=='__main__':
 for kind in ['exp','power']:
  for n in [12,24,48]:spectrum(kind,n,n,.3)
  spectrum(kind,24,24,.15);spectrum(kind,24,24,0.)
 for kind in ['exp','power']:dynamics(kind,16,16,.02,.01)
 for kind in ['exp','power']:dynamics(kind,24,24,.02,.0025,.8)
 rng=np.random.default_rng(20261202);d=rng.uniform(-np.pi,np.pi,100000)
 for kind in ['exp','power']:
  s,lo,hi,b=spectrum(kind,48,48,.3);U=(s(d)-s(lo))/b
  print('RANDOM',kind,'Umean',U.mean(),'Ustd',U.std(),'fraction trapped at fixed K/B=0.5',np.mean(U<.5),'uncoupled fraction',0.)
~~~

## RESUME HERE

Manager: audit qualitative outcome, action approximation and small-energy numerical precision. Retire generic two-deformation wave-action phase trapping as a distinctive arithmetic generator; do not keep varying coupling until preferred answer. Next experiment should discriminate GLOBAL geometric identifications from local curvature: a scalar wave on arithmetic modular surface versus nonarithmetic hyperbolic surface with same cusp asymptotics, both determined by geometric boundary identification, not input prime amplitudes. Derive and measure an independent observable such as scattering phase delay or closed geodesic length degeneracies from geometry before comparing arithmetic; distinguish known modular scattering from genuinely new fundamental law. Preserve PS1–7, all protected workflows/gates, manager board and schedules. No claim of novelty of adiabatic mechanics.
