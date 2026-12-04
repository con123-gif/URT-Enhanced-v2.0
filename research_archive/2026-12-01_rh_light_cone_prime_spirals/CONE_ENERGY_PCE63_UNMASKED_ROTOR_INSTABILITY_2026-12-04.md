# PCE63 — unmasked terminal rotor instability and its depth-dependent rate
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped finite graph and linear instability; P1/G1 OPEN. Manager audit requested. Direct antecedent PCE62 commit 730f7cb73834c60f9a2b456d65b2413901b5919e, blob b014b4d9, exact native model; prior PCE61 efa3746657d10b1d179540688ac9cc11beb54080. Read AGENTS a45bff80, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf, CONE_ENERGY 66f5f61a (prior ground-state Hessian), BOARD f7429cea (M67 and prior rotor references). Cathedral CI summary c43671a5 reports unrelated PASS run 47343346388; no CI replay of this certificate claimed. Prior conversation summaries PCE53–62 in context, not complete historical auxiliary records. User-directed independent lane supersedes Cathedral queue/registry; no edits to old records, board or workflows.

## Native autonomous instability
Remove lead and all static onsite marks from PCE62 (closed finite tree); set ALL initial chord phases zero, all rotor momenta zero. No prepared pi phase mask. Use dimensionless H=-a* A(theta) a+sum p_e^2/(2I_e), i a'=-A a, theta'=p/I, p'=-2g Im(conj(a_u) exp(i theta) a_v). Parent-child hopping J=1/sqrt(2), chord hopping g_d>0 at depth d. Wave action ||a||²=1; units hbar=1 and radial hopping sets inverse-time unit; physical energy has units of action times frequency, I has energy*time² units. Both H and action conserved. Pick a radial real eigenvector of A(0) of eigenvalue lambda. On each shell d its amplitude per site is u_d/2^(d/2), where u is a unit eigenvector of the (L+1)-dimensional Jacobi matrix with off-diagonal 1 and diagonal (0,g_1,...,g_L). All rotor torques vanish exactly on this state. It is an equilibrium in rotating frame a -> exp(-i lambda t)a. This is a prepared excited wave, not an initially incoherent ensemble.

For a terminal sibling pair let a denote its equal real equilibrium amplitude (signed); G=g_L, Omega=lambda+G, B=sqrt(2)G a. The terminal antisymmetric wave perturbation d=(delta a_u-delta a_v)/sqrt(2)=x+iy cancels at the parent. All other wave and rotor variations may be zero in this exact linear invariant block. Direct linearization yields x'=Omega y-B theta; y'=-Omega x; theta'=p/I; p'=2B y-2G a² theta. Hence y''=-Omega² y+Omega B theta; theta''=2B y/I-2G a² theta/I. Distinct terminal pairs have disjoint blocks, even with unequal I. The characteristic polynomial for growth exponent r is
r^4+(Omega²+C)r²+C Omega(Omega-2G)=0, C=2G a²/I.
For -G<lambda<G, Omega>0 and determinant negative, hence a positive real exponent and its negative, plus an imaginary pair. For lambda>G the matrix of squared-frequency coefficients is similar to a symmetric positive definite matrix by positive diagonal scaling, so this block has bounded oscillations. For lambda<-G the sign test alone is insufficient; complex roots can occur. No claim of full excited-state stability outside the indicated interval. Ground state of H has lambda=max eigenvalue>G (trial vector on terminal symmetric pair plus parent increases Rayleigh quotient), hence stable terminal block. At lambda=±G the zero root requires separate treatment.

The signed torque feedback, not positive energy alone, destabilizes an entirely unmasked configuration. Any infinitesimal perturbation with growing-mode projection can amplify; exact unperturbed initial state stays stationary. A single pure rotor displacement with other variables zero has growing projection when -G<lambda<G and a nonzero (the two coupled second-order eigenvectors have nonzero components; initial displacement not aligned with stable eigenvector). This tests mechanical instability without externally imposed logarithmic frequencies. It does not prove nonlinear saturation, persistent flux flips, thermal generation, or global transport.

## Exact large-depth asymptotic (constant g, fixed total action)
Take all g_d=g in (0,2), fixed terminal inertia I. Choose radial eigenvalue lambda_L nearest zero. The principal L×L Toeplitz block on shells 1..L has eigenvalues g+2 cos(j pi/(L+1)); interlacing shows lambda_L=O(1/L) since zero is strictly interior to its limiting band and adjacent principal eigenvalues bracket an eigenvalue within O(1/L) of zero. Let k=acos((lambda_L-g)/2). Terminal Dirichlet recurrence gives u_d=A sin((L+1-d)k) for d=0..L; root equation chooses k, not the form. Since k stays away from 0 and pi, sum_{j=1}^{L+1} sin²(jk)=(L+1)/2+O(1) by the geometric sum bound. Thus a²=2^-L u_L² ~ 2(1-g²/4) 2^-L/L. The positive squared exponent has cancellation-free expression r²=-2F/(D+sqrt(D²-4F)), D=Omega²+C, F=C Omega(Omega-2g). Since lambda_L→0, Omega→g and C→0, r²~C. Consequently
r_L ~ sqrt(4g(1-g²/4)/I) * 2^(-L/2)/sqrt(L).
The terminal unstable subspace has 2^(L-1) independent positive real exponents (one per terminal pair) for sufficiently large L, yet at fixed total action their characteristic growth time increases exponentially in depth. For heterogeneous I in a fixed compact positive interval the rate bounds are uniform up to constant factors. Equivalently the rate scales as inverse square root of the number of sites times an inverse square root logarithmic correction, rather than a prime-specific frequency. This is a terminal linear result only; internal modes may grow faster and feed the boundary at nonlinear order. Fixed action per site instead of total action changes the scaling and is not tested. Order of limits (noise amplitude, time, depth) matters. No inference from finite numeric samples needed for the asymptotic.

## Executed local certificate and measurements
Container NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce63.py, exit 0. 72 local 4x4 eigensystem comparisons at 12 depths through 128, flat/inverse-square/random shell couplings and ground/nearest-zero radial preparations; max rate discrepancy 2.22e-16. 48 native nonlinear integrations at depths 2,3,4,5 with independent random terminal signs and angle-only noise of total norm 1e-5 or 5e-6, fixed heterogeneous inertias per depth; no pi masks, no initial rotor momentum, no external drive. Compared against analytic block exponential; max relative tangent discrepancy 2.18149e-7, max direct Jacobian discrepancy 6.26746e-11, max absolute energy drift 6.21725e-15, action drift 1.55432e-15. All assertions passed. Absolute rates at extreme depth are tiny; absolute error criterion is not relative high-precision validation there.

Flat central mode fixed I=1.3: L, lambda, terminal occupation, growth exponent:
2 .2575690 .128555758 .161215149
8 -.2155087 .0006867333 .036045144
16 .0982849 1.6400107e-6 .0009203551
32 -.0761187 1.2600284e-11 3.6295462e-6
64 .0136399 1.5485777e-21 3.3584925e-11
128 .0138369 4.2581634e-41 5.5669565e-21
At L=5 native flat central angle-norm gain 7.78483 over t=27.58, random-shell central 7.07960 over t=26.02, inverse-square central .932264 over t=20, flat ground .766694 over t=20. These are not equal-time or energy-matched comparisons; the experiment validates the individual calibrated tangent prediction, not superiority of one material. Inverse-square controls have no terminal growing exponent at L=3,4,5 in sampled native cases; at L=2 they do. Observation windows were capped at 35 and depend on predicted rate. All parameters selected without fitting; random shell strengths, not random graph topology. Ground-state control changes wave energy while matching action. No lab realization or nonlinear saturation measured.

Physical discriminator: build phase-dependent reciprocal sibling couplers with independently measured rotor inertia, hopping and wave action. Initialize unmasked real bonds, choose independently measured radial eigenmode and release from small unbiased rotor angle noise at fixed total action. Measure early exponential rate of individual terminal flux angles and conjugate signed currents, with matched noise norms and same terminal inertia; compare ground mode, generic power-law hopping, random shell hopping, and depth. Vary total wave action separately; measure whether r/sqrt(local terminal occupation) approaches sqrt(2g/I) for central mode as predicted. This is an autonomous instability with no arithmetic input, but the rate is tunable and geometry/preparation-dependent. Noise, dissipation, finite wave coherence, imperfect symmetry, internal nonlinear modes and finite experimental resolution limit the predicted regime. No literature novelty claim or arithmetic-specific law established.

## Exact executed reproduction
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(631204)
J=1/np.sqrt(2)
def radial(L,g,which):
 A=np.diag(np.r_[0,g])+np.diag(np.ones(L),1)+np.diag(np.ones(L),-1)
 v,u=np.linalg.eigh(A);j=np.argmax(v) if which=='ground' else np.argmin(abs(v));return v[j],u[:,j]
def matrix(lam,g,a,I):
 O=lam+g; B=np.sqrt(2)*g*a
 return np.array([[0,O,-B,0],[-O,0,0,0],[0,0,0,1/I],[0,2*B,-2*g*a*a,0.]])
def rate(lam,g,a,I):
 O=lam+g; C=2*g*a*a/I
 D=O*O+C; F=C*O*(O-2*g)
 if F<0: return np.sqrt(-2*F/(D+np.sqrt(D*D-4*F)))
 roots=np.roots([1,D,F]);return max(np.sqrt(roots.astype(complex)).real)
maxrate=0.;count=0;asym=[]
for L in [2,3,4,5,6,8,12,16,24,32,64,128]:
 for kind in ['flat','power','random']:
  g=np.full(L,.5) if kind=='flat' else (.5/np.arange(1,L+1)**2 if kind=='power' else .5*rng.uniform(.6,1.4,L))
  for which in ['ground','central']:
   lam,u=radial(L,g,which);a=u[-1]*2.**(-L/2);I=1.3;G=g[-1];M=matrix(lam,G,a,I);ev=np.linalg.eigvals(M);pred=rate(lam,G,a,I);err=abs(max(ev.real)-pred);maxrate=max(maxrate,err);assert err<1e-7;count+=1
   if which=='ground':assert pred<1e-8
   if kind=='flat' and which=='central':
    assert -G<lam<G and pred>0
    asym.append((L,lam,a*a,pred,pred/abs(a)))
print('linear comparisons',count,'max rate discrepancy',maxrate)
for row in asym:print(*row)
maxH=maxN=maxerr=maxjac=0.;runs=0
for L in [2,3,4,5]:
 N=2**(L+1)-1;ch=np.arange(1,N);par=(ch-1)//2;u=ch[::2];v=ch[1::2];m=len(u);lev=np.floor(np.log2(np.arange(N)+1)).astype(int);term=np.flatnonzero(lev[u]==L)
 I=rng.uniform(.8,1.2,m)
 for kind in ['flat','power','random']:
  g=np.full(L,.5) if kind=='flat' else (.5/np.arange(1,L+1)**2 if kind=='power' else .5*rng.uniform(.6,1.4,L));ge=g[lev[u]-1]
  for which in ['ground','central']:
   lam,r=radial(L,g,which);a0=r[lev]*2.**(-lev/2);a0=a0.astype(complex)
   def rhs(t,z):
    a=z[:N];theta=z[N:N+m].real;p=z[-m:].real;e=ge*np.exp(1j*theta);b=np.zeros(N,complex)
    np.add.at(b,par,J*a[ch]);np.add.at(b,ch,J*a[par]);np.add.at(b,u,e*a[v]);np.add.at(b,v,e.conj()*a[u]);return np.r_[1j*(b-lam*a),p/I,-2*np.imag(a[u].conj()*e*a[v])]
   z0=np.r_[a0,np.zeros(2*m)].astype(complex);assert np.max(abs(rhs(0,z0)))<1e-12
   theta=rng.choice([-1.,1.],len(term));theta/=np.linalg.norm(theta);s=np.zeros_like(z0);s[N+term]=theta
   from scipy.linalg import expm
   Ms=[matrix(lam,g[-1],a0[u[e]].real,I[e]) for e in term];rates=[rate(lam,g[-1],a0[u[e]].real,I[e]) for e in term]
   rate_max=max(rates);end=min(35.,3./rate_max) if rate_max>1e-7 else 20.;ts=np.linspace(0,end,101)
   pred=np.array([[ (expm(M*t)@np.array([0,0,theta[j],0]))[2] for t in ts] for j,M in enumerate(Ms)])
   e=term[0];w=rng.normal(size=4);dz=np.zeros_like(z0);dz[u[e]]=(w[0]+1j*w[1])/np.sqrt(2);dz[v[e]]=-dz[u[e]];dz[N+e]=w[2];dz[N+m+e]=w[3];h=1e-6;d=(rhs(0,z0+h*dz)-rhs(0,z0-h*dz))/(2*h);dd=(d[u[e]]-d[v[e]])/np.sqrt(2);jac=np.max(abs(np.r_[dd.real,dd.imag,d[N+e].real,d[N+m+e].real]-Ms[0]@w));maxjac=max(maxjac,jac);assert jac<1e-8
   for eps in [1e-5,5e-6]:
    sol=solve_ivp(rhs,[0,end],z0+eps*s,t_eval=ts,method='DOP853',rtol=2e-11,atol=2e-13);assert sol.success
    a=sol.y[:N];th=sol.y[N:N+m].real;p=sol.y[-m:].real
    H=np.sum(p*p/(2*I[:,None]),axis=0)-2*J*np.sum(np.real(a[par].conj()*a[ch]),axis=0)-2*np.sum(ge[:,None]*np.real(a[u].conj()*np.exp(1j*th)*a[v]),axis=0)
    dh=np.max(abs(H-H[0]));dn=np.max(abs(np.sum(abs(a)**2,axis=0)-1));maxH=max(maxH,dh);maxN=max(maxN,dn);assert max(dh,dn)<1e-8
    err=np.max(abs(th[term]/eps-pred))/max(1,np.max(abs(pred)));maxerr=max(maxerr,err);assert err<.002
    if eps==5e-6:print('native',L,kind,which,'rate',rate_max,'time',end,'theta gain',np.linalg.norm(th[term,-1])/eps,'relative tangent error',err)
    runs+=1
print('native runs',runs,'max H,N,relative tangent error,jac error',maxH,maxN,maxerr,maxjac)
~~~

RESUME HERE: terminal instability exists without phase masks in a prepared excited radial mode, but its rate decreases sharply at fixed total action. Next derive internal antisymmetric branch blocks and compare their actual signed energy transfers, or test matched physical time and extensive action to distinguish geometric dilution from genuine dynamical arrest. Do not claim arithmetic selection or spontaneous flux structure from prepared eigenmode/noise. Manager may independently audit quartic characteristic polynomial, interlacing asymptotic and numerical certificate. No routine notification.