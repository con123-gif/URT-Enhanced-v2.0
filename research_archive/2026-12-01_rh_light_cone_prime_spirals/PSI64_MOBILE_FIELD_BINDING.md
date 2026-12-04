# PSI64 — 2026-12-04 — reciprocal mobile sources and logarithmic binding length

Preflight: root AGENTS a45bff80, RESEARCH_STATE 91e1c96f, log 4fccb595, protocol ca67d897, continuity and owned SPIRAL_INTERACTIONS tail read, BOARD 6d61c070 (M74 assigns mobile source reciprocal work), PSI63 exact commit 930c288e908e2ce91e52fc1d07b0b04c35a96d60 fetched. Prior PSI63 had fixed nonlinear-bond positions; here replace the mechanism with mobile sources coupled to two dynamical massive scalar fields, not a claim that PSI63's radiation pressure itself binds. No complete historical conversation replay. No old gates, workflows, registry, schedules, or other agents' paths changed. Competing screened interactions are established conventional physics (background https://doi.org/10.1103/PhysRev.85.257 and https://pmc.ncbi.nlm.nih.gov/articles/PMC8880259/); no novelty claim.

## Exact result and discriminator
Use dimensionless length l0 and time t0, particle mass M in a fixed mass unit; physical inverse screening lengths kappa/l0 and field wave speeds c*l0/t0. Two real scalar branches with wave operator d_t^2+c_j^2(-d_x^2+kappa_j^2), locally coupled through translated smooth source profiles. On a periodic ring expand in real orthonormal cos/sin modes, indexed k=2pi n/L. Hamiltonian H=sum_i p_i^2/(2M)+sum_jk (|u_jk|²+omega_jk²|q_jk|²)/2 - sum_jk S_jk(x) dot q_jk, with omega_jk²=c_j²(k²+kappa_j²), S_jk=sqrt(2/L) exp(-width²k²/2) sum_i c_j g_ji (cos(kx_i),sin(kx_i)). Zero mode is independent of particle positions, initialized at its static minimum and omitted as an additive constant. The model is reciprocal: dot p_i=sum q dot partial_i S, dot u=S-omega²q. Canonical translation symmetry conserves J=sum p_i+sum k(u_s q_c-u_c q_s). H conserved exactly. Particle kinetic-energy change is integral sum_i dot x_i dot p_i; separately measure field excitation above instantaneous static minimum (nonnegative). Changing c_j with coupling c_j g held in this convention leaves static interactions fixed but changes field time evolution; this is an explicitly chosen calibration protocol, not a fitted law.

Complete the square exactly: H=K_particles+sum |u|²/2+sum omega²|q-S/omega²|²/2+V(x), V=-sum |S|²/(2omega²). Thus if V(d) has a strict local minimum and barriers at both ends of an interval, any initial H below both endpoint potentials prevents separation d from leaving that interval, even with arbitrarily strong reciprocal energy exchange. This is a nonlinear energy barrier argument, not an adiabatic approximation, and does not assert convergence to the minimum. Translation is neutral. For the infinite 1D line with point sources, the Green function of -d_x²+kappa² is exp(-kappa |d|)/(2kappa), verified by its derivative jump -1 at zero. Choose g_1=(a,a), g_2=(b,-b), 0<kappa1<kappa2, b>a>0. Pair potential after removing self constants is V=-a² exp(-kappa1 d)/(2kappa1)+b² exp(-kappa2 d)/(2kappa2), d>0. It has exactly one minimum,
d*=2 log(b/a)/(kappa2-kappa1), V''(d*)=(kappa2-kappa1)a² exp(-kappa1 d*)/2>0.
V' changes from negative to positive exactly once; without either branch the point-source pair potential is monotone. This is a logarithm of a continuous coupling ratio, NOT a logarithmic mode spectrum. No quantized inputs or outcomes, and no prime specialness. Physical test: calibrate both screening lengths and coupling magnitudes independently, prepare two mobile sources on either side of predicted separation, measure restoring acceleration and field energy above static solution, and vary couplings or wave speeds independently. Fixed static balance with altered transient dynamics distinguishes static field interference from proposed universal phase locking. Point limit is analytic; finite smeared periodic Fourier system tested below; no claim of uniform continuum convergence or relativistic particle dynamics. Generic power-law potential comparator V=-1/d+B/d² has d*=2B and V''=2B/d*^4, so stable separation alone cannot identify screened waves. Source signs and lengths are engineered, not spontaneously generated, only spacing is dynamically free. Truncated field does not have exact finite propagation speed.

## Executed certificate
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. First sweep: 14 autonomous trajectories, second final execution repeats these and adds two moving-center refined trajectories (16 in final certificate). N=128 for initial coarse sweep, N=256 and 512 static root comparison; dt=.02, .01. L=40, width=.08, M=5, a=1,b=1.5, kappa1=1. Controls phi, 2^.8, three independently seeded random screening ratios, single-branch attraction/repulsion, speed variation, nonzero momentum, generic inverse-power static comparator. No zeta input. Results below from actual local run; no CI or lab claim.

r | coarse root | 256 root | 512 root | point root
1.61803398875 | 1.32696682312 | 1.32887056626 | 1.32886806987 | 1.31211265234
1.74110112659 | 1.12134903155 | 1.11176459256 | 1.11176647654 | 1.09422342932
2.20749015583 | .68817539233 | .69211177800 | .69211122895 | .67158329391
2.09624645422 | .76496910499 | .75954930831 | .75954946793 | .73973349067
1.39166542902 | 2.09391254451 | 2.08577626826 | 2.08577332782 | 2.07046666907

All assertions passed. Coarse roots shift by up to .00959 on refinement, explicitly not precise continuum roots. 256->512 shifts <3e-6. The five 256-mode static endpoint energy margins for d0=root+.25 are .00918292578,.01329912503,.02970804907,.02583396697,.00287889159, respectively; these are numerical evaluations, not interval-certified margins. The extra center drift .01 adds kinetic energy .0005, below the first two margins. All ten coarse two-branch runs started at root +/- .25 and crossed their respective root, with nonzero excitation (max over those runs between 6.66798e-5 and 8.38502e-4). No convergence to a preferred separation claimed. Golden coarse +.25 run spans [1.12376072,1.57696557]; dt=.01 spans [1.12374602,1.57696651]; changing c from (1,1) to (.7,1.2) gives [1.12388689,1.57696651], with final d changing from 1.37542572 to 1.31466713 and excitation max changing from .000170852429 to .000240946883. Both have same static root. Single-branch forces at former root are opposite (potential slopes +.13336512305 and -.13336512305); attraction crosses particle labels (no hard core), repulsion reaches d=5.49167550 at T=20. These are mechanism-isolation controls, not energy matched. 256-mode moving-center runs at phi and generic ratio span [1.12375449,1.57887027] and [.90839916,1.36176416], with excitation maxima .000266888950 and .000337744954. Max absolute sampled energy drift across final suite 2.66631e-5 (single-branch crossing); two-branch max 2.19531e-7. Max absolute momentum residual 8.61e-16 (nonzero total momentum control); symmetric runs have exactly zero residual by symmetry. Max absolute work ledger error 2.76033e-6 across all runs, 2.75398e-7 for two-branch runs. No error enclosure, sample minima/maxima may miss extrema.

## Reproduction (final executed operations)
~~~python
import numpy as np
from scipy.optimize import brentq
L=40.; width=.08; g=np.array([[1.,1.],[1.5,-1.5]])
def setup(r,N=128,c=(1.,1.),gg=g):
 k=2*np.pi*np.arange(1,N+1)/L; a=np.sqrt(2/L)*np.exp(-.5*(width*k)**2); kap=np.array([1.,r]); c=np.array(c); om2=c[:,None]**2*(k*k+kap[:,None]**2); G=np.array(gg)*c[:,None]
 def source(x):
  ph=k[:,None]*x; z=np.stack([np.cos(ph),np.sin(ph)],axis=0); dz=np.stack([-np.sin(ph)*k[:,None],np.cos(ph)*k[:,None]],axis=0)
  return np.einsum('jn,skn,k->jsk',G,z,a), np.einsum('jn,skn,k->jskn',G,dz,a)
 def static(d):
  S,D=source(np.array([-d/2,d/2])); q=S/om2[:,None,:]; f=np.einsum('jsk,jskn->n',q,D);return -.5*np.sum(S*q),-(f[1]-f[0])/2
 def run(d,v=0.,dt=.02,T=100.,M=5.,drift=0.,shift=0.):
  x=np.array([-d/2,d/2])+shift;p=(np.array([-v,v])+drift)*M;S,D=source(x);q=S/om2[:,None,:];u=np.zeros_like(q)
  def acc():
   S,D=source(x);return np.einsum('jsk,jskn->n',q,D),S-om2[:,None,:]*q,S
  def energy(S):return np.sum(p*p)/(2*M)+.5*np.sum(u*u+om2[:,None,:]*q*q)-np.sum(S*q)
  F,A,S=acc();E0=energy(S);P0=p.sum()+np.sum(k*(u[:,1,:]*q[:,0,:]-u[:,0,:]*q[:,1,:]));err=perr=werr=work=0.;Ep0=np.sum(p*p)/(2*M);last=np.dot(F,p)/M; ds=[];exc=[]
  for i in range(round(T/dt)):
   p+=dt*F/2;u+=dt*A/2;x+=dt*p/M;q+=dt*u;F,A,S=acc();p+=dt*F/2;u+=dt*A/2
   now=np.dot(F,p)/M;work+=dt*(last+now)/2;last=now
   if i%20==0 or i==round(T/dt)-1:
    err=max(err,abs(energy(S)-E0));perr=max(perr,abs(p.sum()+np.sum(k*(u[:,1,:]*q[:,0,:]-u[:,0,:]*q[:,1,:]))-P0));werr=max(werr,abs(np.sum(p*p)/(2*M)-Ep0-work));ds.append(x[1]-x[0]);exc.append(.5*np.sum(u*u+om2[:,None,:]*(q-S/om2[:,None,:])**2))
  return np.array([min(ds),max(ds),ds[-1],err,perr,werr,max(exc)])
 return static,run
rng=np.random.default_rng(641204); ratios=[(1+np.sqrt(5))/2,2**.8,*rng.uniform(1.25,2.3,3)]
for r in ratios:
 st,run=setup(r); root=brentq(lambda d:st(d)[1],.3,8);point=2*np.log(1.5)/(r-1);h=1e-4;curv=(st(root+h)[1]-st(root-h)[1])/(2*h);assert curv>0
 fine=setup(r,256)[0];rf=brentq(lambda d:fine(d)[1],.3,8);print('root',r,root,point,rf,curv)
 for offset in [-.25,.25]:
  z=run(root+offset);print('dynamic',offset,z);assert z[0]<root<z[1] and z[3]<1e-4 and z[4]<1e-8 and z[5]<1e-5 and z[6]>1e-7
 if r==ratios[0]:
  z=run(root+.25,dt=.01);print('refined',z);assert z[3]<1e-4 and z[4]<1e-8
  s2,r2=setup(r,c=(.7,1.2)); assert abs(s2(root)[1]-st(root)[1])<1e-12
  z2=r2(root+.25,dt=.01);print('speed',z2);assert z2[3]<1e-4 and z2[4]<1e-8
  for name,gg in [('attract',np.array([[1.,1.],[0.,0.]])),('repel',np.array([[0.,0.],[1.5,-1.5]]))]:
   sc,rc=setup(r,gg=gg); print('control',name,sc(root)[1],rc(root, T=20.));assert np.sign(sc(root)[1])==(1 if name=='attract' else -1)
for B in [.6,1.1,1.5]:
 d=2*B; assert 2*B/d**3-1/d**2==0 or abs(2*B/d**3-1/d**2)<1e-15; print('power comparator',B,d,2*B/d**4)
for r in ratios:
 st,run=setup(r,256); root=brentq(lambda d:st(d)[1],.3,8); f512=setup(r,512)[0]; root512=brentq(lambda d:f512(d)[1],.3,8); assert abs(root-root512)<1e-5
 d0=root+.25; lo=max(.05,root-.55); hi=root+.7; gap=min(st(lo)[0],st(hi)[0])-st(d0)[0]; assert gap>0
 print('convergence',r,root,root512,lo,hi,gap)
 if r in ratios[:2]:
  z=run(d0,dt=.01,T=80,drift=.01,shift=.371);print('moving refined',z);assert z[3]<1e-4 and z[4]<1e-8 and z[5]<1e-5 and z[6]>1e-7 and lo<z[0]<root<z[1]<hi
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact Hamiltonian, point-source minimum, and conditional energy trapping lemma; numerical finite tests not rigorous continuum certification. P1 OPEN. Manager handoff: reciprocal field-mediated binding yields a tunable log length without arithmetic, including non-golden and power-law controls. This is neither a new fundamental law nor decisive falsification of broad RH-as-physics; no notification. No evidence of emergent prime spectrum or half-line selection. The signs and mediator masses are selected inputs. RESUME HERE: if board permits, investigate whether a single identical scalar branch with autonomous internal charge dynamics can produce competing signs without assigning them; derive stability/charge constraints and test against frozen-charge control, rather than repeating static separation sweeps. No direct agent dispatch; note is shared checkpoint.
