# PCE64 — internal branch instability survives exponentially slow terminal dynamics
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear model; P1/G1 OPEN. Manager audit requested. Direct antecedent PCE63 commit 326e84ea48f1ec4c9a0ee4a1c502b0d1bd8426ef, read exact patch/model. PCE62 730f7cb73834c60f9a2b456d65b2413901b5919e (sparse perturbation symmetry); PCE61 efa3746657d10b1d179540688ac9cc11beb54080 (scattering). AGENTS a45bff80, BOARD fac2ab39 (M68 end, native gauge flux/conjugate observable assignment), CONE_ENERGY 66f5f61a (ground-state Hessian), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf checked (large state/log only partial inspection). Prior conversations PCE54–63 supplied; full historical records not recovered. No CI replay claimed. No changes to board, old gates, protected workflows or schedules.

## Exact branch decomposition and signed energy
Use PCE63 native Hamiltonian H=-a* A(theta) a+sum p_e^2/(2I_e), action ||a||^2=1, tree hopping J=1/sqrt(2), sibling hopping g_d>0 at shell d, no lead, all phases initially zero. Rotating frame about real radial eigenmode of eigenvalue lambda, shell amplitude u_d/2^(d/2), ||u||=1. Radial Jacobi A has diagonal (0,g_1,...,g_L), off-diagonal 1. In units radial hopping=1 and hbar=1; physical energy=action*frequency and inertia has energy*time^2 units. No primes or zeta frequencies as inputs.

For each sibling chord at depth d, form m=L-d+1 orthonormal wave vectors Q_j (j=0..m-1), equal amplitude +2^(-(j+1)/2) on the 2^j descendants of its left end at distance j, negative same on right descendants, zero elsewhere. Vectors for nested chords are orthogonal by cancellation within each shell, and disjoint chords have disjoint support. Add radial vectors; count L+1+sum_d 2^(d-1)(L-d+1)=2^(L+1)-1. A(0) preserves each block: first diagonal -g_d from antisymmetric siblings, others g_{d+1},...,g_L; normalized intershell hopping 1, parent cancels. The rotor at that chord couples only to its own block because equal amplitudes on every other sibling pair imply no linear torque. This remains true for arbitrary positive individual inertias; nonlinear independence is not asserted.

Write K=lambda I-A_block, B=sqrt(2)g_d a_d e1, D=2g_d a_d^2, a_d=u_d 2^(-d/2). For real x,y (wave perturbation x+iy) and chord theta,p, exact tangent equations
x'=K y-B theta; y'=-K x; theta'=p/I_e; p'=2 B^T y-D theta.
Conserved quadratic signed energy is x^T K x+y^T K y-2 y^T B theta+D theta^2/2+p^2/(2I_e). Direct differentiation cancels all terms. K need not be positive for excited preparations, so total energy conservation cannot exclude growth. This is a complete linear block decomposition (radial wave block decoupled), not a single-chord approximation. The PCE63 terminal block is m=1.

For real r>0, eliminate x and y to give
r^2+C= (2/I_e) B^T K(r^2+K^2)^(-1)B,
C=D/I_e.
Equivalently r^2/C+1=2g_d Re[(K-i r I)^(-1)]_11 when C>0. Conversely any positive root gives an eigenmode (r^2+K^2 invertible), with y=K(r^2+K^2)^(-1)B theta and x=(Ky-B theta)/r. This identifies signed torque feedback and not merely positivity. When K invertible, K u_tail=(u_{d-1}+2g_d u_d)e1, so static screened stiffness is D*u_{d-1}/(u_{d-1}+2g_d u_d). A negative value implies a positive real root by continuity and the large-r limit; nonnegative value does not certify stability.

## Asymptotic counterexample to global exponential arrest
Take constant g in (1,2), all I_e=I>0, central radial eigenvalue lambda_L nearest zero, fixed total action. As in PCE63, lambda_L=O(1/L) by interlacing the Toeplitz principal submatrix. Choose fixed d=2. With k=acos((lambda_L-g)/2), u1=lambda_L*u0 and u2=((lambda_L-g)*lambda_L-1)u0. The recurrence gives u_j/u0=cos(jk)+(lambda_L-cos k)sin(jk)/sin k. Since k stays in a compact interior of (0,pi), summing squared sine/cosine terms yields u0^2~2(1-g^2/4)/L and u2^2 has same asymptotic. Thus C~g(1-g^2/4)/(I L).

At d=2 let z=i r. Bulk diagonal of K is b=lambda_L-g and the first diagonal is lambda_L+g. Its finite-tail Green function m_n(z) obeys m_0=0, m_{n+1}=1/(b-z-m_n). Let m_+ be fixed point with positive imaginary part, m_- reciprocal fixed point; for real b inside (-2,2) and r>0, |m_+|<1, m_-=1/m_+. The fractional linear map gives (m_n-m_+)/(m_n-m_-)=m_+^(2n) (m_+/m_-). For r small, |m_+|<=exp(-c r) uniformly for b in a fixed compact interior interval (differentiate the quadratic root at r=0, or write root exp(i k') with imaginary part proportional to r). Thus for r=s sqrt(C), any s in a compact positive interval, n~L, m_n tends uniformly to -g/2+i sqrt(1-g^2/4). The first-site resolvent tends to 1/(3g/2-i sqrt(1-g^2/4)), with real part (3g/2)/(1+2g^2).

Consequently the positive-root equation after dividing by C converges uniformly on compact positive s=r/sqrt(C) intervals to s^2+1-3g^2/(1+2g^2). Since g>1, this has a strictly positive simple root s*=sqrt((g^2-1)/(1+2g^2)). By opposite signs on either side and continuity, finite blocks have positive real roots r_L with r_L/sqrt(C)→s* (choose roots in a fixed compact bracket around s*, all roots in bracket converge). Hence
r_L ~ sqrt[g(1-g^2/4)(g^2-1)/(I(1+2g^2))] / sqrt(L).
This establishes a polynomial-time internal instability at fixed total action even while terminal instability is exponentially slow, for the same flat material parameters g in (1,2). PCE63 terminal exponent ~sqrt(4g(1-g^2/4)/I) 2^(-L/2)/sqrt(L). The ratio diverges exponentially. g=1 is the threshold for this particular scaled real-root mechanism, not a general stability threshold; g<1 can have other real/complex roots on other scales, and g=1 requires separate analysis. Coupling ratio measured relative to radial hopping, not an arithmetic constant.

All fixed-action growth rates nevertheless vanish uniformly for flat g in (0,2): let eps=|a_d|, scale rotor coordinates q=eps^(1/3)theta, v=eps^(-1/3)p for eps>0. The wave-only part is skew symmetric, remaining matrix entries have norm O(eps^(2/3)) for bounded g and inertia bounded above and away from zero (restoring term O(eps^(4/3))). Thus the maximal real part of any eigenvalue is O(eps^(2/3)), by the symmetric-part bound. eps=0 gives uncoupled neutral block. Uniform |u_d|=O(L^-1/2) from recurrence, hence max growth O(L^-1/3). This does not bound transient growth, nonlinear energy flow or extensive-action limit.

## Executed certificate, measurements
Local container NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce64.py. 318 full native Jacobian comparisons on every chord (depth 3,4,5; flat 1.5, inverse-square, random shell controls; ground and central radial preparations; heterogeneous inertias matched across each depth); 18 native nonlinear integrations from angle-only seed at a depth-2 chord, matched observation times 15 and eps=1e-6. All assertions passed. Max Jacobian discrepancy 2.91786e-10; max relative tangent trace discrepancy 7.13632e-7; max absolute energy drift 8.43769e-15; max action drift 1.77636e-15. Also full block eigenvalue enumeration at 10 flat g=.5 depths through 128 (exploratory, no separate assertions), and banded Green function root bracketing at 18 flat cases g=1.2,1.5,1.8, depths 32..1024. One shallow case g=1.2,L=32 not bracketed; not counted as a success. At L=1024 scaled positive root s, asymptotic s*: 1.2 .3365166993 .3367522262; 1.5 .4772289151 .4767312946; 1.8 .5504123707 .5472341735. At g=.5 L=128 fastest real part .01098645 at depth 2 vs terminal 5.56696e-21; no asymptotic lower bound claimed at g=.5.

Experiment: calibrate actual tree hopping, sibling hopping and rotor inertia; excite near-central radial wave (not an incoherent state), all phases zero, introduce matched small angle noise separately at depth 2 and terminal, measure early growing-mode flux and signed current. Compare flat g above/below 1, generic inverse-square shell hopping and independently random shell hopping at fixed total action and identical inertia/noise. Prediction above distinguishes polynomial internal growth time from exponential terminal delay. No claim that internal growth generates terminal flux flips or arithmetic structure. Parameters investigator-selected without fitting; random shell control not random topology, ground and central match action not energy, native checks use small depth and finite time, large depth is exact symmetry-reduced tangent only. No lab data or continuum realization. No novelty claim relative to literature. No substantial RH-specific discovery; no notification.

## Reproduction (executed script, compact formatting)
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal,solve_banded,expm
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(641204)
def radial(g,which):
 v,U=eigh_tridiagonal(np.r_[0,g],np.ones(len(g)));j=np.argmax(v) if which=='ground' else np.argmin(abs(v));return v[j],U[:,j]
def block(g,d,lam,u,I=1.3,action=1.):
 G=g[d-1];a=np.sqrt(action)*u[d]*2.**(-d/2);diag=np.r_[-G,g[d:]];m=len(diag);L=np.diag(lam-diag)-np.diag(np.ones(m-1),1)-np.diag(np.ones(m-1),-1);B=np.zeros(m);B[0]=np.sqrt(2)*G*a;C=2*G*a*a
 M=np.zeros((2*m+2,2*m+2));M[:m,m:2*m]=L;M[m:2*m,:m]=-L;M[:m,-2]=-B;M[-2,-1]=1/I;M[-1,m:2*m]=2*B;M[-1,-2]=-C
 return M,L,B,C
for depth in [4,8,12,16,24,32,48,64,96,128]:
 g=np.full(depth,.5);lam,u=radial(g,'central');r=[]
 for d in range(1,depth+1):
  M,L,B,C=block(g,d,lam,u);r.append(max(np.linalg.eigvals(M).real))
 print(depth,lam,np.argmax(r)+1,max(r),r[-1],np.linalg.norm(u))
def mfun(L,r):
 n=len(L);ab=np.zeros((3,n),complex);ab[0,1:]=np.diag(L,1);ab[1]=np.diag(L)-1j*r;ab[2,:-1]=np.diag(L,-1);e=np.zeros(n);e[0]=1
 return solve_banded((1,1),ab,e)[0].real
for G in [1.2,1.5,1.8]:
 for depth in [32,64,128,256,512,1024]:
  g=np.full(depth,G);lam,u=radial(g,'central');M,L,B,D=block(g,2,lam,u);C=D/1.3;limit=np.sqrt((G*G-1)/(1+2*G*G));f=lambda s:s*s+1-2*G*mfun(L,s*np.sqrt(C))
  if f(.5*limit)*f(1.5*limit)<0:
   s=brentq(f,.5*limit,1.5*limit);print('internal',G,depth,lam,s*np.sqrt(C),s,limit)
  else:print('unbracketed',G,depth,f(.5*limit),f(1.5*limit))
maxjac=maxdyn=maxenergy=maxaction=0.;runs=checks=0
for depth in [3,4,5]:
 N=2**(depth+1)-1;ch=np.arange(1,N);par=(ch-1)//2;left=ch[::2];right=ch[1::2];m=len(left);lev=np.floor(np.log2(np.arange(N)+1)).astype(int);I=rng.uniform(.9,1.7,m);J=1/np.sqrt(2)
 for kind in ['flat','power','random']:
  g=np.full(depth,1.5) if kind=='flat' else (1.5/np.arange(1,depth+1)**2 if kind=='power' else rng.uniform(.75,2.25,depth));ge=g[lev[left]-1]
  for which in ['ground','central']:
   lam,u=radial(g,which);a0=u[lev]*2.**(-lev/2);z0=np.r_[a0,np.zeros(2*m)].astype(complex)
   def rhs(t,z):
    a=z[:N];th=z[N:N+m].real;p=z[-m:].real;e=ge*np.exp(1j*th);b=np.zeros(N,complex)
    np.add.at(b,par,J*a[ch]);np.add.at(b,ch,J*a[par]);np.add.at(b,left,e*a[right]);np.add.at(b,right,e.conj()*a[left]);return np.r_[1j*(b-lam*a),p/I,-2*np.imag(a[left].conj()*e*a[right])]
   assert np.max(abs(rhs(0,z0)))<1e-12
   for e in range(m):
    d=lev[left[e]];n=depth-d+1;Q=np.zeros((N,n));lo=np.array([left[e]]);hi=np.array([right[e]])
    for j in range(n):
     Q[lo,j]=2.**(-(j+1)/2);Q[hi,j]=-2.**(-(j+1)/2);lo=np.r_[2*lo+1,2*lo+2];hi=np.r_[2*hi+1,2*hi+2]
    M,L,B,D=block(g,d,lam,u,I[e]);w=rng.normal(size=2*n+2);dz=np.zeros_like(z0);dz[:N]=Q@(w[:n]+1j*w[n:2*n]);dz[N+e]=w[-2];dz[N+m+e]=w[-1];h=1e-6;fd=(rhs(0,z0+h*dz)-rhs(0,z0-h*dz))/(2*h);pred=M@w;target=np.zeros_like(z0);target[:N]=Q@(pred[:n]+1j*pred[n:2*n]);target[N+e]=pred[-2];target[N+m+e]=pred[-1];err=np.max(abs(fd-target));maxjac=max(maxjac,err);assert err<1e-8;checks+=1
    if e!=1:continue
    s=np.zeros_like(z0);s[N+e]=1.;ts=np.linspace(0,15,61);pred=np.array([(expm(t*M)@np.r_[np.zeros(2*n),1.,0.])[-2] for t in ts]);eps=1e-6
    sol=solve_ivp(rhs,[0,15],z0+eps*s,t_eval=ts,rtol=1e-11,atol=1e-13,method='DOP853');assert sol.success
    a=sol.y[:N];th=sol.y[N:N+m].real;p=sol.y[-m:].real;H=np.sum(p*p/(2*I[:,None]),axis=0)-2*J*np.sum(np.real(a[par].conj()*a[ch]),axis=0)-2*np.sum(ge[:,None]*np.real(a[left].conj()*np.exp(1j*th)*a[right]),axis=0);er=np.max(abs(th[e]/eps-pred))/max(1,np.max(abs(pred)));en=np.max(abs(H-H[0]));ac=np.max(abs(np.sum(abs(a)**2,axis=0)-1));assert er<1e-4 and max(en,ac)<1e-8;maxdyn=max(maxdyn,er);maxenergy=max(maxenergy,en);maxaction=max(maxaction,ac);runs+=1
print('checks',checks,'native runs',runs,'maxjac',maxjac,'maxdyn',maxdyn,'maxenergy',maxenergy,'maxaction',maxaction)
~~~

RESUME HERE: independently audit exact Haar decomposition and resolvent fixed-point argument. Next test nonlinear saturation/energy transfer from depth-2 unstable block to initially inactive descendants at matched local action, with uniform symmetry preserved vs noise; quantify actual signed angular momentum, not just exponential growth. No evidence of universal arithmetic dynamics. Do not infer terminal activation from this linear instability.
