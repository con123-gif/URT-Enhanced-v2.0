# PCE42 — signed spectral-load interaction, inertia-independent relative product
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped to stable finite Hamiltonian systems and the specified ring. Manager handoff, no BOARD edits. Preflight AGENTS 8db0201d, continuity 61459cfd, protocol ca67d897, state f6d32134, log 4124ec61, BOARD 2ab28b6e (M43 still assigns inertia-independent observable), CONE_ENERGY 66f5f61a, SCATTERING 9a87e999, LOG_TIME 0e476ebd, PRIME_GEOMETRY b274f68a, PCE41 full commit 5cfe83b2f450663fe0d85feaa1f08ab00896eb53. Earlier CE absolute frequency product changes with inertia; PCE41 fixes static flux susceptibility but not frequencies. Here a dimensionless *relative* spectral product and a signed cross-load defect are protected, with no claim of arithmetic specificity or literature priority. M43 counterflow is manager-owned, not duplicated. Historical auxiliary notes and separate CI not exhaustively recovered; board reports separate Cathedral CI failure; no changes to its queue or workflows. No claim of CI acceptance.

## Exact signed energy result
Let H be any real symmetric positive definite finite canonical Hamiltonian Hessian (2m dimensions), J canonical symplectic matrix, omega_j>0 its m normal frequencies, counting multiplicity. det(J)=1 and JH is similar to H^(1/2) J H^(1/2), so prod_j omega_j²=det H. Add separately calibrated passive quadratic probe energies k_i (l_i^T x)^2/2 with k_i>=0 and zero preload. The reference equilibrium is unchanged, linear energetic stability preserved. Define
 L(S)=sum_j log[omega_j(H+sum_{i in S} k_i l_i l_i^T)/omega_j(H)].
Then EXACTLY
 L(S)= (1/2) log det(Id + D^(1/2) X D^(1/2)),
 X_ij=l_i^T H^(-1) l_j, D=diag(k_i).
Proof: determinant lemma plus positive canonical normal frequencies. X is the static susceptibility matrix measured independently by applying each conjugate force and observing each coordinate. Units cancel in D^(1/2) X D^(1/2); L is dimensionless even when the probes have different units.

For two probes put q_i=1+k_i X_ii and r²=k_1 k_2 X_12²/(q_1 q_2). Then
 L(12)-L(1)-L(2) = (1/2) log(1-r²)<=0.
Strict when both stiffnesses positive and X_12 !=0. Cauchy-Schwarz in the positive inverse-H metric ensures r²<1. Sign cannot be inferred from signs of l components; it is a square of a measurable static cross-response. For any number of probes Hadamard yields L(S)<=sum L(i), equality precisely when the positively loaded probe cross-responses vanish. More locally, d² L/dk_i dk_j = - (1/2) [l_i^T H_loaded^(-1) l_j]². Differentiate inverse H to obtain this identity; L is monotone with nonpositive mixed second derivatives (also each own second derivative nonpositive). This is signed spectral nonadditivity, not a negative physical stored energy and not a zeta criterion. Repeated loads add as stiffnesses, not multiply independently; an Euler-product interpretation is unwarranted unless the appropriate measured cross-responses vanish. Even then the factors remain tunable.

Independent interlacing prediction for one passive load: PCE41 collocated response chi(z)=sum w_j omega_j²/(z²+omega_j²), w_j>=0. Characteristic determinant changes by factor 1+k chi(z). For real x=omega², this factor is strictly increasing between distinct bright poles; it runs from negative to positive infinity in every consecutive bright-pole interval and from negative infinity to 1 after the last bright pole. Below the first bright pole it is positive. Thus one new bright squared frequency lies strictly between each pair of old bright squared frequencies and one beyond the final bright frequency (k>0, nonzero observable). Dark modes remain; in degenerate eigenspaces only one linear combination couples. Combining the unchanged dark multiplicities gives ordinary weak full-spectrum interlacing omega_j<=omega'_j<=omega_(j+1) for j<m and omega_m<=omega'_m. No implication of integer or prime spacing.

## Inertia-independent observable in native PCE40/41 prepared ring
Use same canonical Hessian, winding-one equilibrium, N>=8, n=1/N, beta=(2pi+F)/N, t=2n cos(beta)/K, F in (-pi/2,0) solves 4n² cos(beta)sin(beta)/K+kappa sin F=0. Assume kappa>2/(N²K), positive elastic masses M_j and rotor inertias I_j in PCE40 sufficient stable range. The two conjugate probe observables are total unwrapped gauge-invariant bond-angle displacement delta F and sum of elastic hopping displacements delta R=sum delta t_j. Both are calibrated around the same equilibrium, not independent external preparation of a new winding. Coordinate units as PCE41 (time hbar/E0, hopping E0, angle dimensionless), spring coefficient for delta R has inverse energy units, for delta F energy units. In dimensionless variables use columns U=(l_F,l_R) of unnormalized ones in b and t coordinates respectively.

The two uniform coordinate vectors span an H-invariant plane even with arbitrary heterogeneous masses and inertias: mixed momentum derivatives vanish on the constant vector by B 1=B^T 1=0 for the ring difference B, and masses occur only in momentum blocks. H restricted to the orthonormal constant-coordinate plane is S=[[A,d],[d,K]], A=4n² cos²(beta)/K+N kappa cos F, d=2n sin beta. Consequently X=N S^(-1), independent of I_j,M_j exactly. Both probes together give L(12)=1/2 log[det(S+N diag(k_1,k_2))/det S]. X_12=-N d/(AK-d²) is nonzero here, so the negative signed cross-load defect survives arbitrary admissible inertial disorder; neither its magnitude nor the single factors are universal across K,kappa,N and probe stiffness. Individual frequencies and local compliance need not be protected. The probe changes potential calibration intentionally; unlike PCE41 mass-only experiment this measures a relative full-spectrum observable with the same inertial profile before and after each load. No arithmetic amplitudes, zeta data or golden constants in equations, probes or numerical controls.

Physical measurement: independently measure both static susceptibilities and cross-response by weak torque and hopping force. Measure complete small-amplitude spectrum by multiple local drives/receivers (a global single drive misses dark modes); repeat with each centered spring alone and both together. Compare relative log-products and signed defect with static measurements and repeat after changing inertias only. A static local single-bond response is a negative control for universal inertia independence. Finite-dimensional stable linear approximation, fixed equilibrium, complete frequency identification and unchanged underlying potential are required. Thermal noise, damping, inaccessible dark modes, large loads outside harmonic regime, nonlinear dynamics and lab validation are not covered. The logarithmic observable is generated by relative spectral composition but not a logarithmic mode hierarchy or physical RH law. No external fit.

## Executed local certificate
Python NumPy/SciPy with OPENBLAS_NUM_THREADS=1. 81 stable native Hessians, 243 paired loading comparisons, 810 eigensystems (one baseline per model plus three per pair), uniform/power-law/seeded random mass profiles. Maximum absolute log-product error 8.209211088683332e-12; maximum global static relative entry error 4.398663124825172e-16; max signed-defect error 5.848543437741993e-12; max weak interlacing violation 1.1368683772161603e-13. All final assertions passed. Defects ranged -0.0033008513650922833 to -8.192822769093056e-07. Within fixed N,K,kappa groups, max/min local compliance varied from 1.4891112978492678 to 2.5058956270006485; max/min lowest frequency from 3.9332232579167474 to 16.067319776763757. Initial eigensolver via symmetric matrix square root failed the 1e-8 cross-inertia agreement tolerance (example max error 1.5612767301220742e-08 at N=8,K=.7,kappa=.8); switched to equivalent Cholesky skew similarity, retaining the tolerance, and reran. Parameters, probe loads and seed investigator-selected without fitting. No independent CI or experimental measurement. Reproduction:
~~~python
import numpy as np
from scipy.linalg import eigh, solve, cholesky
from scipy.optimize import brentq
rng=np.random.default_rng(421203)
def model(N,I,M,K,kap):
    n=1/N;k=2*np.pi/N
    F=brentq(lambda f:4*n*n*np.cos(k+f/N)*np.sin(k+f/N)/K+kap*np.sin(f),-np.pi/2,0)
    b=k+F/N;c=np.cos(b);s=np.sin(b);E=np.eye(N);B=E-np.roll(E,1,axis=0);R=np.roll(E,-1,axis=0)
    a=4*n*n*np.cos(2*b)/K;d=2*n*s;A=4*n*n*c*c/K+N*kap*np.cos(F)
    bb=a*E+kap*np.cos(F)*np.ones((N,N));bp=2*n*np.sin(2*b)/K*(E+R)@B
    pp=np.diag(1/I)-2*c*c/K*B.T@(R+R.T)@B
    Hr=np.block([[bb,bp],[bp.T,pp]]);L=np.c_[-d/K*E,c/K*(E+R)@B]
    H=np.zeros((4*N,4*N));H[:2*N,:2*N]=Hr+K*L.T@L;H[:2*N,2*N:3*N]=-K*L.T;H[2*N:3*N,:2*N]=-K*L;H[2*N:3*N,2*N:3*N]=K*E;H[3*N:,3*N:]=np.diag(1/M)
    Z=0*E;J=np.block([[Z,E,Z,Z],[-E,Z,Z,Z],[Z,Z,Z,E],[Z,Z,-E,Z]])
    q=2*np.pi*np.arange(1,N)/N;AA=(2-2*np.cos(q))*(2*c*c/K*np.cos(q)+np.sin(2*b)**2/(2*K*np.cos(2*b))*(2+2*np.cos(q)))
    ic=1/(2*AA.max());return H,J,np.array([[A,d],[d,K]]),ic
def freqs(H,J):
    e,U=eigh(H);assert e[0]>0
    S=cholesky(H,lower=True);w=eigh(1j*S.T@J@S,eigvals_only=True)[len(e)//2:];assert w.min()>0
    return w
err=0.;ec=0.;em=0.;inter=0.;nrows=0;npairs=0;deficits=[];localranges=[];freqranges=[]
for N in [8,12,20]:
 for K,kap in [(1.,.4),(.7,.8),(1.5,.25)]:
  _,_,_,ic=model(N,np.ones(N),np.ones(N),K,kap)
  ref=[];local=[];minfreq=[]
  for typ in ['uniform','power','random']:
   I0={'uniform':np.ones(N),'power':np.arange(1,N+1.)**.5,'random':rng.uniform(.5,2,N)}[typ];I0/=I0.max()
   M0={'uniform':np.ones(N),'power':np.arange(1,N+1.)**.4,'random':rng.uniform(.5,2,N)}[typ]
   for scale in [.02,.2,.8]:
    I=scale*ic*I0;M=M0/(3*scale)
    H,J,S,_=model(N,I,M,K,kap);w=freqs(H,J);minfreq.append(w.min())
    U=np.zeros((4*N,2));U[:N,0]=1;U[2*N:3*N,1]=1
    X=U.T@solve(H,U,assume_a='pos');X0=N*np.linalg.inv(S)
    ec=max(ec,np.max(abs(X-X0))/np.max(abs(X0)))
    loc=np.zeros(4*N);loc[0]=1;local.append(loc@solve(H,loc,assume_a='pos'))
    for k1,k2 in [(.03,.04),(.3,.1),(1.,.8)]:
     a,b=U.T
     w1=freqs(H+k1*np.outer(a,a),J);w2=freqs(H+k2*np.outer(b,b),J);w12=freqs(H+k1*np.outer(a,a)+k2*np.outer(b,b),J)
     L=np.array([np.log(w1/w).sum(),np.log(w2/w).sum(),np.log(w12/w).sum()]);q1=1+k1*X[0,0];q2=1+k2*X[1,1];rho2=k1*k2*X[0,1]**2/(q1*q2)
     pred=.5*np.log([q1,q2,q1*q2*(1-rho2)]);err=max(err,max(abs(L-pred)));defect=L[2]-L[0]-L[1];em=max(em,abs(defect-.5*np.log1p(-rho2)));assert defect<0
     deficits.append(defect);ref.append((k1,k2,L.copy()));npairs+=1
     vio=max(0,np.max(w-w1),np.max(w1[:-1]-w[1:]),np.max(w2[:-1]-w[1:]),np.max(w-w2));inter=max(inter,vio)
     assert vio<1e-7*max(1,w.max())
    nrows+=1
  for k1,k2,L in ref:
   base=next(v for a,b,v in ref if a==k1 and b==k2)
   if max(abs(L-base))>=1e-8: print("FAIL",N,K,kap,k1,k2,L,base,"ec",ec,"err",err);raise AssertionError
  localranges.append(max(local)/min(local));freqranges.append(max(minfreq)/min(minfreq))
assert max(err,ec,em)<1e-8
print('models',nrows,'pair loads',npairs,'eigensystems',nrows+3*npairs,'max log-product abs err',err,'max global static rel err',ec,'max defect err',em,'max interlace violation',inter,'defect range',min(deficits),max(deficits),'local compliance max/min range',min(localranges),max(localranges),'min frequency max/min range',min(freqranges),max(freqranges))
~~~

RESUME HERE: M43 request fulfilled with a specific inertia-independent *relative* spectral observable and negative mixed response. Manager audit requested. No further generic rotor sweep. The load parameters are deliberately external probes, so do not mistake them for autonomous arithmetic factors. Next distinct investigation: test whether conserved local coupling dynamics can yield an invariant relative spectral measure without imposed probe strengths, after checking other lanes and the manager's latest handoff. P1/G1 remain OPEN. No routine notification warranted.
