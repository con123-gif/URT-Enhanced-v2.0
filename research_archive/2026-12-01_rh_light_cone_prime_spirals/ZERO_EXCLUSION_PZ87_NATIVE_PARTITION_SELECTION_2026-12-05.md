# P-Z87 — autonomous receiver decay selects preparation-dependent daughter partitions
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the fixed-partition limiting growth formula. P1/G1 OPEN. Manager audit requested here. No fundamental discovery notification warranted.

Continuity: root AGENTS, openings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, ZERO_EXCLUSION Z1/Z2 and latest BOARD M89 read; P-Z86 commit 39dddd7ac5aa34f9ce7d4115681ba414959ccc61 read in full. M89 assigns protected degeneracy/local reciprocal exchange to this lane and broadband mixing to Spiral Computation. Prior P-Z86 exact finite threshold is the baseline, not new here. Full historical conversation and all auxiliary records not exhaustively retrieved. No old file, gate, registry, workflow or schedule changes.

## Derivation
Use P-Z86's positive autonomous Hamiltonian E=(||u_dot||²+||v_dot||²+||Du||²+||Dv-G(Du)²||²)/2 on a periodic complex two-displacement ring; D forward difference. Initial receiver v=B exp(i(Kj+nu t)), u=0, nu=2sin(K/2), 0<K<pi. Units are normalized lattice spacing, mass and stiffness as previously, GB dimensionless. Set daughter wave numbers xK,(1-x)K for fixed 0<x<1, a=2sin(xK/2), b=2sin((1-x)K/2), r=x(1-x), delta=a+b-nu. Let c=GB/K. Consider K→0 along commensurate wave numbers, holding x,c fixed; c is a preparation parameter, not a fitted arithmetic constant. Dispersion gives delta=K³r/8+O(K⁵), ab=K²r+O(K⁴). Linear P-Z86 determinant is [(z+i nu/2)²+a²][(z-i nu/2)²+b²]-4G²B²a²b²nu²=0.

Shift z=i(a-b)/2+K³w. First factor is a delta-delta²/4+2i(a-delta/2)K³w+K⁶w²; second is b delta-delta²/4-2i(b-delta/2)K³w+K⁶w². Divide determinant by 4abK⁶. On bounded w this tends uniformly (for fixed x,c) to w²+r²/256-c²r. Away from the marginal double root, continuity of simple roots (or Rouche on small circles) gives convergence of the two near-crossing roots; the other two stay imaginary by real-root continuation in y=-iz from isolated outer roots, as in P-Z86. At equality the near-crossing roots converge to zero in scaled coordinates, using a circle enclosing the double root. Thus the maximal positive growth g obeys
g/K³ → sqrt(max(0,c²r-r²/256)).
Threshold ccrit→sqrt(r)/16; directly from P-Z86: in overlap y=(a-b)/2+delta t/2, F(y)=delta²(1-t²)(a-delta(1-t)/4)(b-delta(1+t)/4), so max F~ab delta² and GBcrit=delta/(2nu sqrt(ab)) (1+O(K²)) for fixed x. The result is uniform on compact x-subintervals of (0,1) at the level of the determinant; no uniform convergence rate claimed near the marginal root or x=0,1. For equal partition r=1/4, ccrit=1/32, consistent with P-Z86's k=K/2 convention.

Continuum maximum of the limiting squared rate over 0<=r<=1/4 is at r*=min(128c²,1/4) for c>0, giving daughters x*=(1±sqrt(1-4r*))/2. This is an optimization of the limiting expression, not a theorem of uniform global finite-lattice maximizers, nor a nonlinear energy partition. Below c=1/sqrt(512), fastest fractions vary continuously with preparation, approaching asymmetric fractions for weak c. Above it, symmetric halves are preferred. On a discrete finite ring only commensurate x are available, and some weak pumps have no unstable partition. If the ratio were to repeat in a cascade it would be preparation-dependent, not universally golden, prime-log or arithmetic. Further, a single donor u plane wave with v=0 does not furnish the same pure receiver orbit: v_ddot=G D†(Du)² is nonzero except zero derivative or the special aliased spatial zero at double wave number. The branches are dynamically distinct. One cannot iterate the receiver decay law as a self-similar branching rule without an additional autonomous mechanism returning energy into pure receiver modes. No such mechanism is proved here. Total E remains conserved; early growth draws on prepared receiver energy, not an external driven resonance.

## Executed local receipt
Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, /tmp/pz87.py, exit 0. 16 finite partition sweeps, 63 fractions each (1008 quartic root/threshold cases); 12 randomized independent laboratory-frame linear propagator integrations; 8 full nonlinear ring integrations including flat, inverse-index power and seeded random perturbation amplitudes, two tolerance refinements. At J=64, N=4096, the smaller fastest fractions for c=.015,.025,.035,.06 were .03125,.09375,.1875,.5; symmetry-related maxima can differ by floating roundoff. Corresponding scaled gains .0017963645,.0049869705,.0097901747,.0255988379. Maximum absolute limiting scaled growth discrepancy at N=4096 was 1.09138e-5 across sampled fractions and c; threshold coefficient discrepancy 6.27644e-6. Halving K reduced threshold discrepancy approximately fourfold. Randomized independent linear propagator max absolute rate discrepancy 3.154e-13.

Full site-space N=96,J=12, observation 8/max(linear growth), seed amplitude 1e-6 with seed phases from RNG 123, pure receiver B=c, G=K. All three seed profiles selected the predicted pair (1,11) at c=.025 and (6,6) at c=.06 by relative pair-energy gain. Pair gain is harmonic donor energy at final time divided by its initial value, not pump-to-daughter conversion fraction. Flat gains ~6.184e6 and 7.506e6; power gains ~3.438e7 and 7.534e6; random gains ~6.776e6 and 7.490e6. Largest final total donor harmonic energy fraction .008493, so this is early growth rather than nonlinear saturation. Max energy relative discrepancy 2.511e-7 coarse and 1.384e-9 refined. Refined pair-energy vector relative discrepancies 2.186e-6 and 2.623e-7. All programmed assertions passed. Seed controls test preparation sensitivity, not independent material disorder; the model, c, N and observation window were investigator-selected. No physical measurements, no interval certification, no long-time cascade test, no arithmetic inputs, no claim of literature novelty. Explicit laboratory discriminator: scan independent receiver amplitude and wavelength at fixed calibrated coupling, measure daughter pair growth and onset, compare unequal and equal fractions and controls; at long wavelengths the fastest partition changes with GB/K, rather than universally selecting a scale ratio. Real damping, disorder and finite amplitude saturation remain untested.

## Replay (exact executed script)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

def modes(N,J,c):
 K=2*np.pi*J/N; G=K; B=c; nu=2*np.sin(K/2)
 l=np.arange(1,J); x=l/J; a=2*np.sin(K*x/2); b=2*np.sin(K*(1-x)/2)
 delta=a+b-nu; C=2*G*B*a*b*nu
 rates=[];threshold=[]
 for A,D,d,C0 in zip(a,b,delta,C):
  p=np.polymul([d*d,2j*d*(A-d/2),d*(A-d/4)],[d*d,-2j*d*(D-d/2),d*(D-d/4)])
  p[-1]-=C0*C0
  rates.append(d*max(np.roots(p).real))
  f=lambda t:(1-t*t)*(A-d*(1-t)/4)*(D-d*(1+t)/4)
  peak=-minimize_scalar(lambda t:-f(t),bounds=(-1,1),method='bounded').fun
  threshold.append(d*np.sqrt(peak)/(2*A*D*nu*K))
 r=x*(1-x); predicted=np.sqrt(np.maximum(c*c*r-r*r/256,0)); th=np.sqrt(r)/16
 return K,x,np.array(rates),predicted,np.array(threshold),th

if __name__=='__main__':
 for c in [.015,.025,.035,.06]:
  prev=None
  for N in [512,1024,2048,4096]:
   K,x,g,p,t,th=modes(N,64,c);err=np.max(np.abs(g/K**3-p));terr=np.max(abs(t-th));i=np.argmax(g); print('sweep',c,N,'x',x[i],'g/K3',g[i]/K**3,'err',err,'threshold err',terr,flush=True)
   if prev is not None:assert terr<prev*.28
   prev=terr
   if N==4096:assert err<.001 and terr<.0001
 rng=np.random.default_rng(871205)
 for i in range(12):
  N=96;J=12; l=int(rng.integers(1,J));m=J-l; c=float(rng.uniform(.012,.075));K,x,g,p,t,th=modes(N,J,c)
  d=lambda j:np.exp(2j*np.pi*j/N)-1
  a,b,nu=abs(d(l)),abs(d(m)),abs(d(J));C=2*K*c*np.conj(d(l)*d(m))*d(J)
  def rhs(t,y):
   Q,P=y.reshape(2,2,4);A=np.array([[-a*a,C*np.exp(1j*nu*t)],[np.conj(C)*np.exp(-1j*nu*t),-b*b]])
   return np.r_[P.ravel(),(A@Q).ravel()]
  T=2*np.pi/nu;s=solve_ivp(rhs,[0,T],np.eye(4,dtype=complex).ravel(),rtol=2e-11,atol=2e-13,method='DOP853');assert s.success
  rate=np.log(max(abs(np.linalg.eigvals(s.y[:,-1].reshape(4,4)))))/T;err=abs(rate-g[l-1]);print('random',l,c,rate,err,flush=True);assert err<2e-9

def native(c,seedkind,tol):
 N=96;J=12;K,x,g,p,t,th=modes(N,J,c);G=K;B=c;nu=2*np.sin(K/2);j=np.arange(N);l=np.arange(1,J)
 rng=np.random.default_rng(123); phase=rng.uniform(0,2*np.pi,len(l));weights=np.ones(len(l)) if seedkind=='flat' else (l.astype(float)**-1 if seedkind=='power' else rng.uniform(.2,1.8,len(l)))
 f=np.exp(2j*np.pi*np.outer(l,j)/N);h=np.exp(2j*np.pi*J*j/N);amp=1e-6*weights*np.exp(1j*phase);u=amp@f;vel=(1j*2*np.sin(np.pi*l/N)*amp)@f
 D=lambda u:np.roll(u,-1)-u;adj=lambda u:np.roll(u,1)-u
 def rhs(t,z):
  u,p,v,q=z.reshape(4,N);X=D(u);Y=D(v)-G*X*X
  return np.r_[p,-adj(X-2*G*X.conj()*Y),q,-adj(Y)]
 def E(z):
  u,p,v,q=z.reshape(4,N);X=D(u);Y=D(v)-G*X*X
  return .5*np.sum(abs(p)**2+abs(q)**2+abs(X)**2+abs(Y)**2)
 z0=np.r_[u,vel,B*h,1j*nu*B*h]; T=8/max(g);s=solve_ivp(rhs,[0,T],z0,rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(0,T,81));assert s.success
 z=s.y; U=np.fft.fft(z[:N],axis=0)/N;P=np.fft.fft(z[N:2*N],axis=0)/N; a=2*abs(np.sin(np.pi*j/N));modeE=abs(P)**2+a[:,None]**2*abs(U)**2;pairE=modeE[l]+modeE[J-l]; gain=pairE[:,-1]/pairE[:,0];idx=np.argmax(gain); e=max(abs(np.array([E(q) for q in z.T])/E(z0)-1));frac=np.sum(modeE[:,-1])*N/2/E(z0);print('native',c,seedkind,tol,'pred fastest',x[np.argmax(g)],'measured max gain',x[idx],gain[idx],'energy error',e,'u frac',frac,flush=True);assert e<3e-6
 return pairE[:,-1],e
if __name__=='__main__':
 for c in [.025,.06]:
  for kind in ['flat','power','random']:
   A,e=native(c,kind,2e-9)
   if kind=='flat':
    B,f=native(c,kind,2e-11);err=np.linalg.norm(A-B)/np.linalg.norm(B);print('refine',c,err,flush=True);assert err<2e-4
~~~

RESUME HERE: The fixed-partition selection law and preparation dependence are established in the limiting linear model, with finite early-time nonlinear checks. The self-similar repeated splitting argument is not justified by native branch dynamics. Next: derive whether a physical reciprocal donor-to-receiver regeneration process can create a stable dimensionless preparation ratio across stages, rather than simply repeating the linear splitting law. P1/G1 open. Manager audit requested.