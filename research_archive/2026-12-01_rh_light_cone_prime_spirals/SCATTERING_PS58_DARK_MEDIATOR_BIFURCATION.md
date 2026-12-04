# PS58 — 2026-12-04 — autonomous dark-mediator instability and exact impedance boundary

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for analytic onset and scoped numerical checks; nonlinear saturation, physical identification and arithmetic generation OPEN. Manager audit requested. Read current AGENTS.md, continuity protocol 61459cfd, BOARD.md 808150cf through M64, SCATTERING.md 9a87e999, PS54 and PS57 (prior commit f42e45f6c50d362a2f1d4502d3140c2ce4d12a63). This follows PS57's dark-family question, not a duplicate of PS56 (which linearized a two-wave relative equilibrium rather than the wave-free mediator). Full historical discussions and unrelated Cathedral state/CI not exhaustively recovered. No edits to prior records, workflows, gates or schedules.

## Exact autonomous threshold

Retain PS54/57 positive completed-square Hamiltonian: two complex unit-mass chains, positive onsite frequencies w_j, positive springs k_j,l constant beyond finite prefix, and mediator q with energy (|qdot|²+Omega²|q+g conj(a)b/Omega²|²)/2, a=u1(0), b=u2(0). Two charges C1=L1-Lq,C2=L2+Lq, L=Im sum conj(u)udot. Choose g>0, 0<Omega<w1+w2. Exact wave-free rotating family q=Q exp(i Omega t), u1=u2=0, Q>=0. No forcing or prescribed arithmetic frequencies: Omega is the independently defined physical mediator frequency. Its energy is Omega² Q². The one-channel subspaces q=u2=0 or q=u1=0 also are invariant and linear; they are not automatically localized. Wave-free orbit is exact at any Q but existence is not stability.

Linearize in u1,u2: uddot1+Lop1 u1+gQ exp(-i Omega t) b e0=0 and uddot2+Lop2 u2+gQ exp(i Omega t) a e0=0; mediator perturbation decouples at first order. Lop_j is onsite w_j² plus positive spring Laplacian. Try u1=A s1 exp(i nu t), u2=B s2 exp(i(nu+Omega)t) with complex nu, normalized surface profiles s_j(0)=1. The surface matrix is [[D1(nu),gQ],[gQ,D2(nu+Omega)]]. For a frequency f in (-w_j,w_j), D_j(f) is the positive scalar Dirichlet-to-Neumann load from PS54, computed by z=w_j²-f², Y=(z+sqrt(z²+4 k_j z))/2 at the uniform tail, then Y_l=z+k_j,l Y_(l+1)/(k_j,l+Y_(l+1)). The analytic branch near a real interior gap continues the exponentially decaying tail r=k_j/(k_j+Y). Define I=(-w1,w1) intersect (-Omega-w2,-Omega+w2), F(nu)=D1(nu)D2(nu+Omega). Then:

    c_*² = max_{nu in I} F(nu), c=gQ.
    Q_* = c_*/g, E_* = Omega² c_*²/g².

Proof that this is the first linear-instability boundary, locally on the supercritical side: D_j(f) is the infimum over complex square-summable profiles with boundary value 1 of <s,Lop_j s>-f²||s||². Hence it is strictly concave in f: each quadratic is at least 2-strongly concave (||s||²>=1), and infimum preserves strong concavity. It is positive and real analytic in its gap, even, and tends to zero at either endpoint, by a long slowly decaying trial profile (or the exact recursion). Consequently log F is strictly concave, tends to -infinity at both endpoints of I, and its unique maximum nu_* is interior, with F''(nu_*)<0. Analyticity follows also from explicit loads and positive denominators.

For c<c_* choose frame rates nu_*, nu_*+Omega, transform each wave by its rotating phase. Quadratic conserved rotating-frame energy has kinetic term sum ||dot U_j||²/2 and potential form sum <U_j,(Lop_j-f_j²)U_j>/2+c Re(conj(U1(0))U2(0)). Completing the square by the unique minimizing surface profiles, the boundary 2x2 form is strictly positive definite since c²<F(nu_*); remainder bulk form has strict gap w_j²-f_j²>0. This controls the entire wave energy Hilbert norm (surface profiles have finite norm, remainder controls the residual). Gyroscopic terms are skew with respect to real inner product and do no work. Thus no exponentially growing linear wave mode anywhere below c_*. Free mediator perturbations in inertial frame are bounded harmonic motions; no hidden unstable mediator branch. This is not merely absence of roots in a selected gap.

For c just above c_* the complex analytic equation F(nu)=c² splits the double real root into conjugates:
    nu = nu_* +/- i sqrt(2(c²-c_*²)/(-F''(nu_*))) + O(c²-c_*²).
One way to rigorously obtain it is to use analytic local coordinate h=(nu-nu_*) sqrt((F(nu)-F(nu_*))/(nu-nu_*)² / (F''/2)), h'(nu_*)=1, then h²=2(c²-c_*²)/F''. Negative Im nu gives growing square-summable mode, since the two tail ratios remain strictly inside the unit disk by continuity. This is a true infinite-chain localized linear instability, not a finite reflecting-box effect. At equality no assertion of bounded linear dynamics, and far above threshold no claim that this branch persists. Growth rate scales as square root of excess pump energy. Full nonlinear energy is positive and conserved: growth must eventually deplete or redistribute the mediator energy, not diverge indefinitely at fixed energy. Initial exact zero waves remain zero by uniqueness, so a perturbation is essential. No arithmetic amplitudes enter.

Further nonlinear below-threshold orbital-stability observation (analytic argument; independent audit pending): the full conserved H-f1 C1-f2 C2 in rotating coordinates is exactly the above wave quadratic form with c replaced by g|q| (cross term has q's phase), plus |dot q|²/2 and the nonnegative quartic g²|ab|²/(2 Omega²); mediator quadratic potential cancels because f2-f1=Omega. It vanishes on the dark family. For initial data close to a fixed Q<c_*/g, choose a neighborhood of its radius staying strictly below threshold. Uniform coercivity there bounds waves and rotating dot q by O(initial distance). The conserved charge C2=L2+Lq and Lq=Omega|q|²+Im conj(q)dot q then bound |q|²-Q² by O(initial distance), since wave L2 is quadratic in wave phase-space variables. By continuity these bounds prevent leaving a sufficiently small chosen radius neighborhood (for Q=0 use the squared-radius bound; stability still follows with weaker modulus). Thus stability modulo constant mediator phase follows for sufficiently small perturbations in the energy Hilbert norm. No convergence, capture, or asymptotic stability asserted. This argument assumes fixed positive Omega and g, and bounded positive spring profiles as above.

## Radiation discriminator

For tail lattice spacing one, harmonic frequency f, dispersion f²=w_j²+4k_j sin²(theta/2). Strict interior of a band has unit-modulus roots; outward choice s_(l+1)/s_l=exp(-i sign(f) theta), 0<theta<pi with convention exp(i f t). Positive time-independent energy current through the uniform tail bond is k_j |f| sin(theta)|A_tail|² (from -Re conj(udot_l) k_j(u_(l+1)-u_l)). Nonzero outgoing tail thus radiates except at edges; zero outgoing and zero incoming implies zero tail by second-order recurrence, hence zero boundary wave in the linear tail problem with positive bonds and no interior forcing. For a single-frequency relative equilibrium each nonzero channel must avoid the interior of its band for exact finite-energy localization; edge bounded or linearly growing tails also fail square summability. The two-channel relative equilibrium obeys shifted frequencies nu,nu+Omega; multiple-frequency nonlinear motions may have other sidebands and are not covered by this single-frequency exclusion. The unstable modes found here are genuinely decaying in space, not a radiating sideband. No zeta poles, logarithmic mode hierarchy or RH connection follows. Generic parametric instability is known; no literature novelty claim.

## Executed experiments

Local Python NumPy/SciPy, same physical coefficients w=(2,3), k=(3,4), Omega=1.5, g=2, same 12-bond PS54 power and seeded random controls. Nine complex root solves near critical (relative c excess .0001,.001,.01); all residual assertions <1e-9 and both tail moduli <1. Three profiles gave respectively (nu_*,c_*,Q_*,F''):
base (-.4982081294,7.9046337535,3.9523168767,-42.69232576);
power (-.4975711898,7.8905578115,3.9452789057,-42.73085565);
random (-.4934084082,7.9477842613,3.9738921307,-42.77602699).
Measured growing eigenvalue rates at the three relative excesses:
base .02419593634,.07652311277,.24226504032;
power .02414195998,.07635246643,.24172674268;
random .02430420058,.07686537506,.24334417207.
Ratios to leading square-root prediction .99876215.. .99998794. At 1% above threshold all tail moduli <.342, except this bound is only for the reported 1% cases (max .34133). The maximization and curvature are ordinary floating-point numerics, not interval certification; analytic proof of local onset is independent of them.

12 full reciprocal nonlinear integrations (3 profiles x four cases): above threshold eigenmode seed 1e-8, generic localized first-channel seed 1e-8, refined eigenmode seed; subcritical local seed at .95 c_*. No external pump: mediator q and its backreaction evolved. Time 0..30. Fitted late-time log wave norm slope for generic seeds .2422887072,.2417499383,.2433702800; all within .011% of independent root growth rates, eigenmode slopes within 1.6e-11 absolute. Local seed growth factors 2037.16,2003.66,2106.65. Subcritical growth factors .93892,.95796,.93257. Refined runs N=192 and tighter tolerance (base N=128) reproduce rates within 2e-15. Maximum absolute sampled energy/charge drift 1.9185e-13, max tail norm 1.603e-61, max mediator radius change 2.914e-11. The latter is tiny because experiments remain in linear regime; no depletion/saturation observed. Root certificate initially failed due to abs(list) Python TypeError; corrected and all programmed assertions passed on rerun. No CI or laboratory replay.

Reproduction (executed local script):
~~~python
import numpy as np
from scipy.optimize import minimize_scalar,root
from scipy.integrate import solve_ivp
w=np.array([2.,3.]);k=np.array([3.,4.]);Om=1.5;g=2.;M=12
rand=np.random.default_rng(541204).uniform(.75,1.25,(2,M))
def bonds(name):
 f=np.ones((2,M))
 if name=='power':f[:]=(1+np.arange(M)/5)**(-.4)
 if name=='random':f[:]=rand
 return k[:,None]*f
def loads(nu,b):
 z=w*w-np.array([nu,nu+Om])**2
 Y=(z+np.sqrt(z*z+4*k*z))/2
 for j in range(M-1,-1,-1):Y=z+b[:,j]*Y/(b[:,j]+Y)
 return Y
def F(nu,b):return np.prod(loads(nu,b))
def exactmode(nu,b,N):
 z=w*w-np.array([nu,nu+Om])**2;Y=(z+np.sqrt(z*z+4*k*z))/2;r=k/(k+Y)
 ys=np.zeros((2,M+1),complex);ys[:,-1]=Y
 for j in range(M-1,-1,-1):ys[:,j]=z+b[:,j]*ys[:,j+1]/(b[:,j]+ys[:,j+1])
 s=np.ones((2,M+1),complex)
 for j in range(M):s[:,j+1]=s[:,j]*b[:,j]/(b[:,j]+ys[:,j+1])
 s=np.c_[s[:,:M],s[:,-1,None]*r[:,None]**np.arange(N-M)]
 return s,r
def dyn(nu,c,b,seed,N=128,tol=1e-9,T=50.):
 vshift=np.array([nu.real,nu.real+Om]);spr=np.c_[b,np.broadcast_to(k[:,None],(2,N-1-M))]
 if seed=='eigen':
  ss,r=exactmode(nu,b,N);D=loads(nu,b);ss[1]*=-D[0]/c
  u=1e-8*ss;v=1j*(nu-vshift[0])*u
 else:
  u=np.zeros((2,N),complex);u[0,0]=1e-8;v=np.zeros_like(u)
 z=np.r_[u.ravel(),v.ravel(),c/g+0j,0j]
 def unpack(z):return z[:2*N].reshape(2,N),z[2*N:4*N].reshape(2,N),z[-2],z[-1]
 def rhs(t,z):
  u,v,q,p=unpack(z);a,B=u[:,0];df=np.diff(u);F=-(w*w-vshift*vshift)[:,None]*u-2j*vshift[:,None]*v
  F[:,:-1]+=spr*df;F[:,1:]-=spr*df
  F[0,0]-=g*q.conjugate()*B+g*g/Om**2*abs(B)**2*a;F[1,0]-=g*q*a+g*g/Om**2*abs(a)**2*B
  return np.r_[v.ravel(),F.ravel(),p,-2j*Om*p-g*a.conjugate()*B]
 def obs(z):
  u,v,q,p=unpack(z);vv=v+1j*vshift[:,None]*u;pp=p+1j*Om*q
  E=.5*(np.sum(abs(vv)**2+w[:,None]**2*abs(u)**2)+np.sum(spr*abs(np.diff(u))**2)+abs(pp)**2+Om**2*abs(q+g*u[0,0].conjugate()*u[1,0]/Om**2)**2)
  L=np.imag(np.sum(u.conjugate()*vv,axis=1));Lq=np.imag(q.conjugate()*pp)
  return np.r_[E,L[0]-Lq,L[1]+Lq,np.linalg.norm(u),abs(q),np.linalg.norm(u[:,-8:])]
 ts=np.linspace(0,T,201);sol=solve_ivp(rhs,(0,T),z,t_eval=ts,rtol=tol,atol=tol*1e-5,max_step=.1,method='DOP853');assert sol.success
 oo=np.array([obs(zz) for zz in sol.y.T]);dr=np.max(abs(oo[:,:3]-oo[0,:3]));fit=np.polyfit(ts[100:],np.log(oo[100:,3]),1)[0];growth=oo[-1,3]/oo[0,3]
 return fit,growth,dr,np.max(oo[:,5]),np.max(abs(oo[:,4]-oo[0,4]))
if __name__=='__main__':
 for name in ['base','power','random']:
  b=bonds(name);opt=minimize_scalar(lambda x:-F(x,b),bounds=(-2+1e-10,1.5-1e-10),method='bounded',options={'xatol':1e-13});x=opt.x;c0=np.sqrt(-opt.fun)
  h=1e-4;fpp=(F(x+h,b)-2*F(x,b)+F(x-h,b))/h**2
  print(name,'nu*',x,'c*',c0,'Q*',c0/g,'curv',fpp,flush=True)
  for rel in [.0001,.001,.01]:
   c=c0*(1+rel);pred=np.sqrt(2*(c*c-c0*c0)/(-fpp))
   def rr(z):
    d=F(z[0]+1j*z[1],b)-c*c;return [d.real,d.imag]
   rt=root(rr,[x,-pred],tol=1e-11);nu=complex(*rt.x);s,r=exactmode(nu,b,128)
   assert max(np.abs(rr(rt.x)))<1e-9 and nu.imag<0 and max(abs(r))<1
   print('root',rel,nu,'ratio',-nu.imag/pred,'tail ratio',abs(r),flush=True)
   if rel==.01:
    for seed,N,tol in [('eigen',128,1e-9),('local',128,1e-9),('eigen',192,1e-11)]:
     out=dyn(nu,c,b,seed,N,tol,T=30.);print('dynamic',seed,N,out,flush=True)
     assert out[2]<1e-8
     if seed=='eigen':assert abs(out[0]/(-nu.imag)-1)<.002
  out=dyn(complex(x,0),.95*c0,b,'local',128,1e-9,T=30.);print('subcritical',out,flush=True);assert out[2]<1e-8
~~~

Physical prediction: calibrate static frequency-dependent loads of the two waveguides and the free mediator, independently measure g from reciprocal coupling, then compute c_* by a one-variable maximum before dynamics. Launch a circular mediator orbit and a tiny localized perturbation with no maintained drive; measure wave growth, tail localization, signed phase charges and mediator depletion. Compare with a below-threshold orbit and modulated/random spring prefixes. Near onset measured growth rate should be proportional to sqrt(E_pump-E_*), with coefficient determined by measured curvature and g/Omega. Units: loads and gQ have stiffness per unit mass, frequencies and growth have inverse time units; all reported numerical coefficients use unit masses and the prior dimensionless model. This is ordinary wave mixing, not an arithmetic-specific prediction; the chosen system is an elastic lattice, not hyperbolic continuum. No broad decisive falsification or substantial fundamental physical discovery, so no notification. No claim of experimental or external novelty.

RESUME HERE: evolve generic localized seeds far enough to reach mediator depletion (use nonzero seed amplitudes and compare independent onset prediction), then test whether the unstable branch saturates into a persistent two-wave state, or releases radiation through independently measured sidebands. Track energy/charges and finite-length reflections; no finite-time confinement claim. Manager audit requested for analytic strict-concavity and coercivity proofs and distinction from PS56. P1/G1 OPEN.
