# PCE36 — transverse instability of autonomous nonzero-flux branches
2026-12-03, Cone Energy lane. Manager handoff. Read root AGENTS (8db0201d), CONTINUITY_PROTOCOL, BOARD through M37, and exact PCE35 commit 35b0e6a8c89f5491c70b32c857ff3803cdf3e37f including full certificate. PCE35 established reduced-sector stationary flux but explicitly left transverse stability open. This pays that obligation in part, with exact all-branch energetic exclusion and two dynamical instability regimes. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped results; P1/G1 OPEN. No claim of literature priority or lab verification. Earlier conversations, other lane auxiliary records and older Cathedral gates not exhaustively retrieved; no changes to those or manager's board. No arithmetic input.

## Model, exact calculation

Use PCE35 uniform cycle of L divisible by 4, action units hbar=1, positive g,k_s,I,M,kappa, total wave norm N, signed springs x_j, momenta p_j, collective flux F and P. Hamiltonian
 H = sum_j[p_j²/(2I_j)+k_s x_j²/2 - 2g x_j Re(a_j* a_(j+1) exp(iF/L))] + P²/(2M)+kappa F²/2.
The common statics g,k_s need not imply common mechanical inertia unless specified. PCE35 nonzero branch has a_j=r exp(i pi j/2) times a common phase, r²=N/L, F=Lu, x0=-2g r² sin(u)/k_s, momenta zero, u in (0,pi/2) solving kappa/kappa_c=sin(2u)/(2u), kappa_c=4(g²/k_s)N²/L³. Frequency omega=2g x0 sin u in i adot=omega a. Use rotating frame. This is an exact relative equilibrium even with heterogeneous inertias. N and H conserved. Use the positive branch (the negative branch is symmetry-related). No fit.

Write a_j=r sqrt(1+d_j) exp(i(pi j/2+theta_j)), sum d_j=0. Actual occupation variation n_j=r² d_j is canonically paired with theta_j with ndot=H_theta, thetadot=-H_n. Let Dtheta_j=theta_(j+1)-theta_j, Sd_j=d_j+d_(j+1); y=x-x0. At fixed F the quadratic energy per sum is
 H2 = sum [A/4 (Dd)^2 + A (Dtheta)^2 + B Sd Dtheta + g r² sin u y Sd + 2g r² cos u y Dtheta + k_s y²/2 + p²/(2I_j)],
 A=-g x0 r² sin u>0, B=g x0 r² cos u.
This follows by expanding sqrt((1+d_j)(1+d_(j+1)))=1+Sd/2-(Dd)^2/8+O(d³), sin(u+Dtheta) to second order, and H_hop=2g(x0+y)r² sqrt(...)sin(...). The rotating-frame correction is linear in occupations and has zero constrained Hessian. To include the collective coordinate in H2 replace Dtheta by Dtheta+f/L (f=F-Lu), add kappa f²/2 + P²/(2M). No phase or density normalization chosen to match arithmetic.

Static elimination y minimizes a strictly positive elastic quadratic, and reproduces second variation of the exact reduced energy -2w r⁴ sum (1+d_j)(1+d_(j+1)) sin²(u+Dtheta), w=g²/k_s:
 H2_eff = -2w r⁴ sum [sin²u d_j d_(j+1) + sin(2u) Sd_j Dtheta_j + cos(2u)(Dtheta_j)²].
For k=pi/2 available on every L divisible by four, the density quadratic vanishes since cos k=0, while the mixed density-phase Fourier Hessian element is -4i w r⁴ sin(2u) sin k, nonzero for every interior branch point. (Use Fourier e^(ikj), D=e^(ik)-1, S=1+e^(ik), and normalized complex coefficient convention with H2=1/2 v* Hess v.) The 2x2 Hermitian determinant is strictly negative. Equivalently choose real cosine/sine density and phase patterns so the mixed term is nonzero and scale density to dominate. The perturbations have zero mean, and set f=P=p=0, y at its optimizing first-order value; they are legitimate fixed-N perturbations. Hence **every nonzero uniform branch is a constrained energetic saddle**, for arbitrary positive inertias. This is not by itself a dynamical instability theorem: indefinite Hamiltonian energy can coexist with spectrally stable modes.

### Exact dynamical instability independent of uniform mechanical inertia near onset

For common inertia I, take alternating mode d_j=d(-1)^j, theta_j=t(-1)^j, y_j=y(-1)^j. It decouples from flux and other Fourier modes at linear order. Per-site H2 = A d² + 4A t² - 4g r² cos u y t + k_s y²/2 + p²/(2I). Using canonical signs above,
 tddot = -16g² x0² sin²u t -8g² x0 sin u cos u y,
 yddot = (4g r² cos u/I)t - (k_s/I)y.
The squared-frequency matrix C in (t,y), defined by vddot=-C v, is
 [[16g² x0² sin²u,8g² x0 sin u cos u],[-4g r² cos u/I,k_s/I]].
The offdiagonal product is positive, so eigenvalues real. Trace positive and determinant = (16g² x0² sin²u k_s/I)(1-cot²u). For 0<u<pi/4 exactly one negative squared frequency, so a positive real growth exponent exists for every common I>0, M>0. At u=pi/4 the alternating mode softens; above pi/4 this particular sector is spectrally neutral. In stiffness ratio a=kappa/kappa_c, the instability is 2/pi<a<1. This eliminates the proposed stable uniform flux selection close to its emergence even without dissipation; the numerical threshold 2/pi is from the quarter-turn sinusoidal constitutive law, not prime arithmetic.

### Distinct dynamical instability at fast mechanical response on the larger-flux branch

Let I_j=epsilon m_j with arbitrary fixed m_j>0. For finite complex exponent lambda, mechanical displacement elimination in the linearized problem uses (k_s+epsilon m_j lambda²)^(-1); it converges uniformly on bounded lambda sets to static elimination. Eliminate in the eigenvalue determinant after dividing out the elastic block (nonzero near any finite lambda as epsilon->0). The limiting slow problem is the wave and collective flux Hamiltonian with H2_eff, with inertia M held fixed; uniform statics separate nonzero Fourier modes from the collective flux. Use the Hessian elements in fractional density and phase:
 hdd=-4w r⁴ sin²u cos k,
 htt=-4w r⁴ cos(2u)|D|²,
 hdt=-4i w r⁴ sin(2u) sin k.
The reduced canonical eigenvalues are i 4w r² sin(2u) sin k ± sqrt(-hdd htt)/r² (with both signs of k; the imaginary sign depends on Fourier convention). For L>=8, k=2pi/L has cos k>0. For pi/4<u<pi/2, cos(2u)<0, so real positive growth rate
 lambda_R = 4w r² sqrt(-sin²u cos k cos(2u)|exp(ik)-1|²).
By continuity of polynomial roots, or a small contour around a right-half-plane zero of the limiting analytic Schur determinant, at least one root with positive real part persists at sufficiently small positive epsilon, including arbitrary fixed heterogeneous positive mass shapes. No uniform epsilon bound claimed. At equality u=pi/4 this argument has zero growth rate and does not resolve stability. L=4 large-u finite-inertia regime not covered by this second argument. For intermediate/large masses above pi/4 no general dynamical claim. These distinctions matter: all-branch energetic saddle is proved, not all-branch dynamical instability.

## Physical discrimination and outcome
Prepare coherent quarter-turn winding as in PCE35, then actively prepare one of its nonzero-flux stationary branches. Independently measure k_s, g, total N, collective field stiffness and masses. Seed an alternating phase/spring perturbation at matched occupation for 2/pi<kappa/kappa_c<1 and observe exponential transverse departure, despite apparent stability of the uniform flux coordinate. Test the second instability on L=8,12,16 by reducing mechanical masses with g,k_s,M,N fixed; measure complex growth of k=2pi/L mode. Power-law and random inertia shapes are controls, not fitted inputs. An equilibrated weak energy-lowering bath (if independently established) could exploit the energetic saddle, but no bath, spontaneous convergence, or late-time flux destruction modeled here. No fundamental arithmetic-specific discovery. Retire this branch as an energetic-minimum selector, not all nonzero flux excited states or all field models. Manager should audit canonical signs and scope before promotion. No routine notification warranted.

## Executed local certificate
Native dimensionless g=k_s=N=M=1; parameters selected by investigator without fitting. Python NumPy/SciPy local sandbox (no CI claim). 120 uniform-mass full reduced eigensystems (L=4,8,12,16, six branch angles and five masses); all alternating eigenvalues matched, max absolute error 3.273631365985352e-13. Static spring Schur Hessian always had a negative eigenvalue, minimum observed -3.518741387190401. 24 independent directional finite-difference checks of the actual rotating Hamilton equations, max absolute Jacobian discrepancy 2.6741831665733073e-10. 81 fast-mass full eigensystems (three sizes, three angles, uniform/power/random inertia shapes, three common scale factors), max absolute error in complex slow eigenvalue .000316836403621174, 3.1489909941652756e-6, 3.14879970465354e-8 at scales 1e-2,1e-4,1e-6 respectively. Six full nonlinear integrations, initial amplitude 1e-6 in numerically computed growing eigenmode, three e-foldings; max sampled absolute energy drift 2.220446049250313e-16, norm drift 6.661338147750939e-16; all assertions passed. (L,u,I,linear growth,measured growth):
 (4,.5,1,.5688824823222486,.5688822209767977)
 (8,.75,2,.3010866906886123,.30108682245379836)
 (12,.2,.3,.12679266120713223,.1267926611828027)
 (8,1.05,.01,.1985552739465776,.1985552739584748)
 (12,1.35,.01,.21865302170682915,.21865302168830292)
 (16,.82,.01,.033013910263453204,.033013910274776126).
No numerical enclosure, independent time-step sweep, lab validation, or generic nonlinear basin conclusion. All comparisons finite; the analytic statements do not depend on them.

### Reproduction (executed script)
~~~python
import numpy as np
from scipy.linalg import eig
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(361203)
def setup(L,u,I,M=1.):
 r2=1/L; x0=-2*r2*np.sin(u); kap=4/L**3*np.sin(2*u)/(2*u)
 I=np.broadcast_to(I,(L,)).copy(); D=np.roll(np.eye(L),-1,axis=0)-np.eye(L); S=D+2*np.eye(L)
 A=-x0*r2*np.sin(u); B=x0*r2*np.cos(u)
 H=np.zeros((4*L+2,4*L+2)); d,t,y,p=[slice(j*L,(j+1)*L) for j in range(4)]; f=4*L; P=f+1
 def block(a,b,v):
  H[a,b]=v;H[b,a]=np.asarray(v).T
 H[d,d]=A/(2*r2*r2)*(D.T@D); H[t,t]=2*A*(D.T@D)
 block(d,t,B/r2*S.T@D); block(d,y,np.sin(u)*S.T);block(t,y,2*r2*np.cos(u)*D.T)
 H[y,y]=np.eye(L);H[p,p]=np.diag(1/I);H[f,f]=kap+2*A/L;H[P,P]=1/M
 block(y,f,2*r2*np.cos(u)/L*np.ones(L));block(d,f,2*B/(L*r2)*np.ones(L))
 J=np.zeros_like(H);J[d,t]=np.eye(L);J[t,d]=-np.eye(L);J[y,p]=np.eye(L);J[p,y]=-np.eye(L);J[f,P]=1;J[P,f]=-1
 Q=np.linalg.qr(np.column_stack([np.ones(L),np.eye(L)[:,:L-1]]))[0][:,1:]
 R=np.zeros((4*L+2,4*L));R[d,:L-1]=Q;R[t,L-1:2*L-2]=Q;R[2*L:,2*L-2:]=np.eye(2*L+2)
 Hr=R.T@H@R; Jr=R.T@J@R; Ar=Jr@Hr
 return x0,kap,I,H,J,R,Hr,Ar

def rhs(z,L,I,kap,omega):
 a=z[:L]+1j*z[L:2*L];x=z[2*L:3*L];p=z[3*L:4*L];F,P=z[-2:];phase=np.exp(1j*F/L);hop=x*phase;coh=a.conj()*np.roll(a,-1)*phase
 da=1j*(hop*np.roll(a,-1)+np.roll(hop.conj()*a,1)+omega*a)
 return np.r_[da.real,da.imag,p/I,2*coh.real-x,P,-kap*F-2*np.dot(x,coh.imag)/L]

def state(v,L,u,x0):
 r2=1/L; dn,th,y,p=np.split(v[:-2],4);a=np.sqrt(r2+dn)*np.exp(1j*(np.pi/2*np.arange(L)+th));return np.r_[a.real,a.imag,x0+y,p,L*u+v[-2],v[-1]]

def energy(z,L,I,kap):
 a=z[:L]+1j*z[L:2*L];x=z[2*L:3*L];p=z[3*L:4*L];F,P=z[-2:];return np.sum(p*p/(2*I)+x*x/2-2*x*np.real(a.conj()*np.roll(a,-1)*np.exp(1j*F/L)))+P*P/2+kap*F*F/2

max_pi=0.;max_jac=0.; min_negative=0.; counts=0; fast=[];dyn=[]
for L in [4,8,12,16]:
 for u in [.2,.5,.75,.82,1.05,1.35]:
  for I0 in [.001,.1,1.,10.,100.]:
   x0,kap,I,H,J,R,Hr,Ar=setup(L,u,I0); vals=np.linalg.eigvals(Ar);counts+=1
   C=np.array([[16*x0*x0*np.sin(u)**2,8*x0*np.sin(u)*np.cos(u)],[-4/L*np.cos(u)/I0,1/I0]])
   ev=np.linalg.eigvals(C); pred=np.sqrt(-ev.astype(complex));err=max(min(abs(vals-z)) for z in np.r_[pred,-pred]);max_pi=max(max_pi,err);assert err<2e-8
   assert (min(ev)<0)==(u<np.pi/4)
   l=2*L-2; Y=slice(l,l+L); He=Hr[:l,:l]-Hr[:l,Y]@Hr[Y,:l]; mine=np.linalg.eigvalsh(He)[0];min_negative=min(min_negative,mine);assert mine<-1e-8
   if I0==1.:
    z0=state(np.zeros(4*L+2),L,u,x0);omega=2*x0*np.sin(u);assert np.max(abs(rhs(z0,L,I,kap,omega)))<1e-13
    def coord_rhs(v):
     z=state(v,L,u,x0); dz=rhs(z,L,I,kap,omega);a=z[:L]+1j*z[L:2*L];da=dz[:L]+1j*dz[L:2*L];return np.r_[2*np.real(a.conj()*da),np.imag(da/a),dz[2*L:]]
    eps=1e-6; vv=rng.normal(size=R.shape[1]);vv/=np.linalg.norm(vv);v=R@vv; fd=R.T@(coord_rhs(eps*v)-coord_rhs(-eps*v))/(2*eps); er=np.max(abs(fd-Ar@vv));max_jac=max(max_jac,er);assert er<2e-7
for L in [8,12,16]:
 for u in [.82,1.05,1.35]:
  k=2*np.pi/L; r2=1/L; pred=4*r2*np.sqrt(-np.sin(u)**2*np.cos(k)*np.cos(2*u)*abs(np.exp(1j*k)-1)**2)
  drift=4*r2*np.sin(2*u)*np.sin(k)
  for kind in ['uniform','power','random']:
   shape={'uniform':np.ones(L),'power':np.arange(1,L+1)**1.5,'random':rng.uniform(.2,2,L)}[kind];shape=shape/np.mean(shape)
   for scale in [1e-2,1e-4,1e-6]:
    x0,kap,I,H,J,R,Hr,Ar=setup(L,u,scale*shape);vals,vec=eig(Ar);z=pred+1j*drift;err=min(abs(vals-z));fast.append((L,u,kind,scale,float(err),float(pred)));assert err<.02 if scale==1e-2 else err<.0003 if scale==1e-4 else err<1e-5
for L,u,I0 in [(4,.5,1.),(8,.75,2.),(12,.2,.3),(8,1.05,.01),(12,1.35,.01),(16,.82,.01)]:
 x0,kap,I,H,J,R,Hr,Ar=setup(L,u,I0);vs,vec=eig(Ar);j=np.argmax(vs.real);lam=vs[j].real;assert lam>0; v=R@vec[:,j];v*=np.exp(-1j*np.angle(v[np.argmax(abs(v))]));v=v.real/np.linalg.norm(v.real);eps=1e-6;z0=state(eps*v,L,u,x0);omega=2*x0*np.sin(u)
 vs,vl,vr=eig(Ar,left=True,right=True);j=np.argmax(vs.real);left=vl[:,j].conj()
 def coord(z):
  a=z[:L]+1j*z[L:2*L];phase=np.angle(a*np.exp(-1j*np.pi/2*np.arange(L)));return np.r_[abs(a)**2-1/L,phase,z[2*L:3*L]-x0,z[3*L:4*L],z[-2]-L*u,z[-1]]
 t=np.linspace(0,3/lam,101);sol=solve_ivp(lambda t,z:rhs(z,L,I,kap,omega),(0,t[-1]),z0,t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853');assert sol.success
 proj=np.array([left@(R.T@coord(z)) for z in sol.y.T]);rate=np.log(abs(proj[-1]/proj[0]))/t[-1];en=np.array([energy(z,L,I,kap) for z in sol.y.T]);dr=np.max(abs(en-en[0]));norm=np.max(abs(np.sum(sol.y[:L]**2+sol.y[L:2*L]**2,axis=0)-1));assert abs(rate/lam-1)<.002 and dr<1e-9 and norm<1e-9
 dyn.append((L,u,I0,float(lam),float(rate),float(dr),float(norm)))
print('uniform systems',counts,'max alternating spectrum error',max_pi,'max Jacobian error',max_jac,'min static Hessian eigenvalue',min_negative)
print('fast systems',len(fast),'max errors by scale',[(s,max(r[4] for r in fast if r[3]==s)) for s in [1e-2,1e-4,1e-6]])
print('dynamics',dyn)
~~~

RESUME HERE: uniform branch is not an energetic minimum anywhere, near-onset and fast-response dynamical instabilities established. Do not spend cycles on generic repetitions. Remaining finite-inertia stability window is secondary unless evidence suggests a protected receiver observable; next examine whether native gauge degrees of freedom with physically justified multiple orthogonal wave occupations (fermionic filling or independent conserved species) evade PCE35 ground-zero-flux bound without inserting phase preference or arithmetic. Check earlier lanes before committing. Independent manager audit pending. No protected files, queue, old project, or schedules changed.
