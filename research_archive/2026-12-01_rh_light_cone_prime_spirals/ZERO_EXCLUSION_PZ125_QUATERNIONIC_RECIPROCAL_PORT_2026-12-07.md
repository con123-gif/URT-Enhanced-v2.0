# P-Z125 — 2026-12-07 — Fourfold protected mechanical modes, reciprocal exchange and polarization-resolved transfer

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite ideal mechanical model; P1/G1 OPEN. Manager audit requested. Preflight root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, current unrelated native CI summary 0c23a5f5 (PASS at da9a93e); BOARD 89d05835 through M132, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999 and CONE_ENERGY 66f5f61a inspected. P-Z124 predecessor 7e3ee2643ff1129443d5455fc3cf20a77f415b75 excludes stable orthogonal co-rotation in that rotor model; retire it. Board M125 already studied Kohn clocks, M101 dark branch resonances; own main file already studied BIC and dark modes. Searched board and own main for quaternion/Kramers/fourfold and local anisotropy; no matching theorem located. Not exhaustive auxiliary or full historical retrieval. This is a distinct protected-degeneracy/reciprocal-exchange lane, not a claim of literature novelty. No primes, zeta amplitudes, measured constants, fits or golden ratio in inputs. Existing schedules and protected files untouched.

## Physical model and exact prediction

N equal masses with four real generalized displacement coordinates x_i in R^4 at each node (e.g. four mechanically coupled linear modes, not four spatial dimensions). Dimensionless time omega_ref*t_phys, length ell; energy m ell^2 omega_ref^2. Define
H = (sum_i [|v_i|² + b_i |x_i|²] + sum_edges k_ij |x_i-U_ij x_j|²)/2,
b_i>0,k_ij>0, U_ij left multiplication by a unit quaternion on R^4, and U_ji=U_ij^T. The spring energy is reciprocal in the generalized coordinates, and K is the real symmetric positive stiffness matrix, x''=-Kx. The U matrices are fixed mechanical cross couplings (would need independently calibrated multi-axis transducers or passive mechanical couplers); no claim of an emergent physical gauge field. Energy exactly conserved. Ordinary lab linear momentum is not conserved in the presence of traps and these generalized couplers.

Right multiplication by each unit quaternion is a common orthogonal symmetry of K because it commutes with every left multiplication and preserves norm. For any real normalized eigenvector u, u, u*i, u*j, u*k are orthonormal eigenvectors of the same eigenvalue (right multiplication by imaginary quaternion is skew and products are imaginary). The orthogonal complement of this span is invariant under all right multiplications. Iteration proves every eigenvalue has multiplicity divisible by four. Noncommuting edge holonomies and arbitrary positive edge weights or scalar traps do not remove this protection. But values of frequencies need not be invariant: K scaled by c>0 gives omega scaled by sqrt(c); independent b_i and k_ij also alter ratios in general. No exact arithmetic spectral spacing follows.

Let P embed the four coordinates of node 0 into full space. For Re s>0 the causal impulse response for a local unit velocity kick is P^T sin(sqrt(K)t)/sqrt(K) P, with Laplace transform G(s)=P^T(s² I+K)^(-1)P. Each spectral projector Pi_lambda commutes with common right quaternion multiplication; its local block P^T Pi_lambda P is real symmetric and commutes with all three imaginary quaternion right multiplications. Such a block is scalar: any commuting map on H has the form x -> a*x, since x=1*x; symmetry forces imaginary components of a to vanish. Hence G(s)=g(s) I4, g(s)=sum_lambda a_lambda/(s²+lambda), a_lambda>=0, sum a_lambda=1. Local isotropic protection is an observable, not an assertion that the system cannot exchange energy: at other nodes impulse matrices need not be scalar.

Break symmetry at just this node by adding a positive calibrated rank-one trap epsilon ee^T, e=P e0 and e0 a unit real polarization. Resolvent rank-one formula gives exact transfer
G_epsilon(s) = g(s) (I4-e0 e0^T) + [g(s)/(1+epsilon*g(s))] e0 e0^T.
The three perpendicular polarization responses stay identical to the unperturbed response at every time, including across nonlocal energy exchange. The parallel response shifts. For each original quartet with a_lambda>0, precisely three independent eigenvectors are perpendicular to e and remain; on the remaining cyclic subspace spanned by projected e the rank-one positive perturbation shifts exactly one eigenvalue strictly into each interval between successive distinct old eigenvalues, with the final one above the largest. Proof: determinant lemma in cyclic subspace, function 1+epsilon sum a_lambda/(lambda-z) strictly increasing between poles, from minus infinity to plus infinity (final interval from minus infinity to 1). If old multiplicity exceeds four or local residue vanishes, count must be stated as multiplicity minus one only for nonzero residue, not generic quartet claim.

Local energy ledger: E_i= (|v_i|²+b_i |x_i|²)/2 + sum incident k |x_i-U_ij x_j|²/4, plus anisotropy energy at node 0. Its derivative is sum of directed bond fluxes J_(j->i)=-k/2 (x_i-U_ij x_j) dot (v_i+U_ij v_j); antisymmetry follows U_ji=U_ij^T. This verifies local exchange rather than only global conserved norm. A port kick can transmit a large fraction of energy to other nodes while the local transfer retains exact polarization degeneracy.

Falsifiable prediction: calibrate all four local trap stiffnesses and the passive reciprocal edge matrices independently; excite one local polarization with an impulse and measure all four displacements there and kinetic energy elsewhere. Add a rank-one spring of measured stiffness. Perpendicular local impulse responses must be unchanged, the parallel one must obey the above rational transform and interlacing, and directed bond work must balance the local energy change. Uniform, power and randomized positive scalar weights preserve the result; departure from quaternionic structure need not. Imperfections, friction, nonideal transducers, unequal masses and finite pulse widths must be measured; no laboratory experiment performed. The underlying degeneracy is engineered symmetry, not a derivation of why nature chooses this symmetry. It protects multiplicity, not a logarithmic distribution or arithmetic tail. In particular the finite positive port impulse is oscillatory and not L² in infinite time if g has a nonzero residue; distinct frequencies have positive mean-square amplitude by long-time averaging. It is not the arithmetic H(s) which has a finite L² impulse. No inference about open continuum systems or RH.

## Executed certificate

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. N=5,9,15, three scalar weight profiles, independently sampled unit quaternion couplings (seed 125), two perturbations .05,.5, two kick polarizations: 36 trajectories. 9 unperturbed eigensystems, 18 perturbed eigensystems, 54 pairs of complex resolvent solves, 36 sampled flux quadratures. Each run normalized initial energy .5. All assertions passed. Maximum quartet spread 2.132e-14, max block/resolvent discrepancy 1.6762721624084662e-15, minimum tested distinct squared-frequency gap .08580351280741061, max upward splitting .17313522093122735, max absolute energy drift 3.24714477528687e-10, max integrated local flux discrepancy 2.3245558811169076e-09, minimum across runs of peak other-node kinetic fraction .6776594204832056. Min local spectral weights per size/profile (5 flat,power,random;9 flat,power,random;15 flat,power,random): .08394591,.12020493,.07491679,.05381046,.02315879,.01429123,.01051567,.01257339,.0000255924. Each profile has a different sampled edge orientation set; this does not isolate the effect of scalar weight variation on individual frequency values. Only one seed and one solver; flux quadrature is sampled, no interval bounds. No claim of laboratory or independent CI validation.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp, simpson
rng=np.random.default_rng(125)
def L(q):
 a,b,c,d=q
 return np.array([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
def R(q):
 a,b,c,d=q
 return np.array([[a,-b,-c,-d],[b,a,d,-c],[c,-d,a,b],[d,c,-b,a]])
err=[];gaps=[];shifts=[];eerr=[];ferr=[];arrivals=[];runs=0
for N in [5,9,15]:
 edges=[(i,i+1) for i in range(N-1)]+[(0,2),(1,N-1),(0,N-1)]
 for kind in ['flat','power','random']:
  n=4*N;P=np.eye(n)[:,:4];e=P[:,0];E=np.eye(n)
  w={'flat':np.ones(len(edges)),'power':(1+np.arange(len(edges)))**(-.7),'random':rng.uniform(.3,1.7,len(edges))}[kind];w*=len(w)/w.sum()
  K=np.diag(np.repeat(1+np.arange(N)/N,4));terms=[]
  for (i,j),k in zip(edges,w):
   q=rng.normal(size=4);q/=np.linalg.norm(q);U=L(q);D=E[4*i:4*i+4]-U@E[4*j:4*j+4];K+=k*D.T@D;terms.append((i,j,k,U))
  for q in np.eye(4)[1:]:assert np.max(abs(K@np.kron(np.eye(N),R(q))-np.kron(np.eye(N),R(q))@K))<1e-12
  val,V=eigh(K);quad=val.reshape(-1,4);spread=np.max(np.ptp(quad,axis=1));assert spread<1e-11 and val[0]>=1-1e-12
  lam=quad.mean(axis=1);assert min(np.diff(lam))>1e-6
  W=np.array([P.T@V[:,4*j:4*j+4]@V[:,4*j:4*j+4].T@P for j in range(N)]);a=np.trace(W,axis1=1,axis2=2)/4
  assert a.min()>1e-10 and abs(a.sum()-1)<1e-12
  err.append(np.max(abs(W-a[:,None,None]*np.eye(4))));assert err[-1]<1e-11
  for eps in [.05,.5]:
   Kp=K+eps*np.outer(e,e);v,Q=eigh(Kp);fixed=v.reshape(-1,4)[:,:3];moved=v.reshape(-1,4)[:,3];assert np.max(abs(fixed-lam[:,None]))<1e-11 and np.all(moved>lam) and np.all(moved[:-1]<lam[1:]);shifts.append(np.max(moved-lam));gaps.append(min(np.diff(lam)))
   for s in [.1+.3j,1+2j,.2+3j]:
    G=P.T@np.linalg.solve(K+s*s*E,P);Gp=P.T@np.linalg.solve(Kp+s*s*E,P);g=np.sum(a/(lam+s*s));expected=np.diag([g/(1+eps*g),g,g,g]);err.append(max(np.max(abs(G-g*np.eye(4))),np.max(abs(Gp-expected))));assert err[-1]<1e-10
   for pol in [0,1]:
    times=np.linspace(0,20,2001);init=np.r_[np.zeros(n),P[:,pol]]
    def rhs(t,z):return np.r_[z[n:],-Kp@z[:n]]
    sol=solve_ivp(rhs,(0,20),init,t_eval=times,rtol=1e-10,atol=1e-12,method='DOP853');assert sol.success
    x,v=sol.y[:n],sol.y[n:];en=.5*(np.sum(v*v,axis=0)+np.sum(x*(Kp@x),axis=0));eerr.append(np.max(abs(en-.5)));assert eerr[-1]<1e-8
    loc=.5*(np.sum(v[:4]**2,axis=0)+np.sum(x[:4]**2,axis=0)+eps*x[0]**2);flux=np.zeros(times.size)
    for i,j,k,U in terms:
     if i==0:
      d=x[:4]-U@x[4*j:4*j+4];loc+=k*np.sum(d*d,axis=0)/4;flux-=k*np.sum(d*(v[:4]+U@v[4*j:4*j+4]),axis=0)/2
    ferr.append(abs(loc[-1]-loc[0]-simpson(flux,x=times)));assert ferr[-1]<1e-7
    other=np.delete(x[:4],pol,axis=0);assert np.max(abs(other))<1e-9
    arrivals.append(np.max(np.sum(v[4:]**2,axis=0)));assert arrivals[-1]>.01
    runs+=1
  print(N,kind,'quartet spread',spread,'min weight',a.min(),'range',lam[0],lam[-1])
print('runs',runs,'matrix error',max(err),'min gap',min(gaps),'max splitting',max(shifts),'max energy error',max(eerr),'flux error',max(ferr),'min other-node kinetic fraction',min(arrivals))
~~~

RESUME HERE: P1/G1 open. Manager audit requested of quartet proof, projected port scalar identity, rank-one cyclic interlacing and reciprocal flux ledger. Distinguish protected degeneracy from a protected set of spectral positions, and local response from global energy. No substantial new fundamental discovery or decisive falsification of broad RH-as-physics; no routine notification. Next distinct test: whether an independently specified reciprocal dynamical degree of freedom can enforce such symmetry rather than imposing quaternionic edge matrices, with symmetry-breaking matched-energy control, or retire if already covered by peers. Arithmetic transfer tail estimate remains unpaid. No historical research, gates, workflows or schedules changed.
