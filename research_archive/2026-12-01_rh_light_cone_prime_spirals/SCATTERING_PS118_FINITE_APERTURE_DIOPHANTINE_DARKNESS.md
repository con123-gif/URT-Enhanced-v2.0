# PS118 — geometric finite-aperture coupling and Diophantine dark bands
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped two-port, one-doublet model and local experiment. P1/G1 OPEN. Manager audit requested. No notification-level discovery. Continuity: root AGENTS read, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI f2f22d18 (PASS at 4c0c22d, unrelated), board 05e57ffc (tail M129), SCATTERING 9a87e999, PS117 at 0e82546734e45e1db416ffa27443cf3a99985ef0 read. PS113 dark mode, PS116 horn transverse count, PS117 passive port phase count and PS115 continuum tails are inputs, not new results. Board M128 considered receiver-dependent densities; M129 directs scattering to metric eigenbranch torque, consistent with investigating the physical overlap rather than arbitrary residues. Recovered conversation summaries report golden-angle Diophantine near-recurrence (Nov 26), golden-tunnel frequency scan (Dec 1; middle of controls), but no finite-width two-aperture result recovered. Not exhaustive historical recovery; no priority claim. User's separate mission supersedes native queue/registration; no old files or protected gates/workflows edited.

## Physical model and exact aperture rank

Use dimensionless geodesic x and time tau=ct/R (curvature radius R, wave speed c). Horn metric R^2(dx^2+f(x)^2 dtheta^2), theta modulo 2pi; f=exp(-x) yields curvature -1/R^2. On finite 0<x<L, Dirichlet radial walls, angular doublet cos(j theta)/sqrt(pi), sin(j theta)/sqrt(pi), j>=1, radial normalized transformed eigenfunction v_j in L2(dx), physical profile v_j/sqrt(f). The radial positive Laplacian in squared dimensionless angular-frequency variable E is
 A_j=-d²/dx²+j²/f²+(log f)''/2+((log f)')²/4.
Pick a fixed radial receiver envelope p(x) proportional to exp(-x) 1_(0,1)(x), unit L2(dx), corresponding to profile p/sqrt(f). Its ground-mode overlap r_j=<p,v_j> is nonzero by positivity; higher radial states may have extra zeros. Two identical angular top-hat receivers of width 2pi alpha (0<alpha<1/2), centered at 0 and 2pi alpha, have disjoint interiors and touch at one endpoint. Uniform angular average is divided by 2pi alpha. This is an ideal distributed reciprocal transducer model (not exact open-wall PDE matching). The widths and center spacing are fabrication choices, independent of mode index. No prime/zeta amplitudes, no fitted couplings.

For isolated doublet lambda_j the two real port rows in the orthonormal angular basis are exactly
 G_j=(r_j/sqrt(pi)) sinc(j alpha) [[1,0],[cos(2pi j alpha),sin(2pi j alpha)]],
 where sinc(u)=sin(pi u)/(pi u). Unit overall dimensionless contact selected; an arbitrary fixed strength multiplies G_j and squares the eigenvalues below. Integrating cos and sin over each top hat gives the formula without an assumed mode-by-mode residue. A finite aperture produces both its own Fourier cancellation and a relative-angle cancellation. The squared singular values mu_+>=mu_- are
 mu_±=(r_j²/pi) sinc²(j alpha) [1 ± |cos(2pi j alpha)|].
Consequently alpha=1/3 has BOTH modes exactly dark at every j divisible by 3, and rank two at other j (for nonzero r_j). More generally rational alpha=a/b in lowest terms has both dark at multiples of b, and an extra rank-one family when j alpha is a half-integer but not an integer. Irrational alpha has rank two for every j, but there is no uniform positive visibility. This angular selection is independent of radial curvature and applies to exact angular degeneracies. Changing physical aperture location and width changes the observable spectrum without changing the isolated horn's frequencies. In a full separable horn, the exact zero angular overlaps remain zero even when all radial modes couple to the same port; the near-dark isolated-doublet widths below are not automatically the full system's widths.

## Conservation and measurable linewidth

Attach two independent identical semi-infinite massive leads u_l with u_tt=u_xx-(1/4)u, boundary contact energy h||u(0)||²/2+u(0)^T G_j q, core energy (||q_t||²+lambda_j||q||²)/2. h=1 in experiment, h>||G_j||²/lambda_j ensures total positive energy by completing square. Variation gives q_tt=-lambda_j q-G_j^T u(0), u_x(0)=h u(0)+G_j q. Direct differentiation cancels the boundary flux and contact work exactly. Equal lead dynamics and equal doublet frequency permit independent real orthogonal rotations into the two singular channels. For each mu the outgoing pole obeys
 (E-lambda_j)(ik-h)=mu, k²=E-1/4,
 outgoing branch near positive k0=sqrt(lambda_j-1/4). If mu=0 the uncoupled core eigenmode does not create a scattering pole. For small positive mu, analytic implicit function at lambda_j yields
 E=lambda_j+mu/(ik0-h)+O(mu²),
 Gamma_E=-2 Im E=2 mu k0/(h²+k0²)+O(mu²).
 Angular-frequency linewidth Gamma_Omega=(c/R) Gamma_E/(2 sqrt(lambda_j))+O((c/R)mu²) at fixed lambda_j. Reflection matrix S=(ik I-B)^(-1)(ik I+B), B=h I+G_j G_j^T/(E-lambda_j), is unitary for real E>1/4 off lambda_j, by real symmetric B. No intrinsic dissipation; emitted radiation carries conserved energy. A spectral gap does not determine pole widths, nor does an E linewidth equal a physical time decay rate. At fixed h and large lambda, relative small-mu error tends to zero for bounded mu: from k=k0+O(mu/k0²), the denominator changes by O(mu/k0²), and the relative imaginary shift tends to zero. This follows also directly by expanding the cubic in k near k0. Thus in the large-j isolated doublet model Gamma_Omega/(c/R) asymptotically mu/lambda_j.

## Golden versus nongolden aperture recurrence

Let delta_j=j alpha-nearest_integer(j alpha). Along a sequence with delta_j->0,
 D_j := pi mu_-/r_j² = sinc²(j alpha)(1-|cos(2pi j alpha)|)
 = (2pi²/alpha²) delta_j^4/j² [1+O(delta_j²)].
For alpha=(3-sqrt(5))/2=phi^-2, take j=F_n; Binet gives |delta_j|=phi^-n for n>=2, hence j|delta_j|->1/sqrt(5). Then
 lim_(n->infty) F_n^6 D_(F_n)=2pi²/(25 alpha²).
For alpha=sqrt(2)-1, take j=P_n Pell denominators, P_0=0,P_1=1,P_(n+1)=2P_n+P_(n-1). The identity P_n sqrt(2)-Q_n=-(1-sqrt(2))^n for integer Q_n=( (1+sqrt(2))^n+(1-sqrt(2))^n )/2 gives j|delta_j|->1/(2sqrt(2)), hence limit 2pi²/(64 alpha²). Both have lower bound D_j>=C(alpha) j^-6 for all j>=1: for a quadratic irrational algebraic integer alpha, the product (j alpha-m)(j alpha'-m) is a nonzero integer for nearest integer m, so distance(j alpha,Z)>=c/j. Apply also to 2j. The sine squared factor is bounded below by a positive constant times j^-4, and 1-|cos(2pi j alpha)| is bounded below by a positive constant times distance(2j alpha,Z)^2>=c'/j². The golden sequence attains this power, but the silver sequence does as well. The coefficient is a receiver parameter, not a universal law. No prime-log spectrum.

For the monotone horn profiles used below f(0)=1, f decreases, W bounded. Variational lower bound lambda_j>=j²-inf|W|. Trial function supported at distance O(j^-2/3) from the wall with width O(j^-2/3) has kinetic cost O(j^(4/3)) and potential j²/f²=j²+O(j^(4/3)); thus lambda_j/j²->1. Combined with normalized dark strength D_j~const*j^-6, the isolated weak-channel angular-frequency linewidth is of order (c/R)r_j² j^-8 along either convergent sequence; the unknown radial overlap is retained explicitly, not assigned a constant. Finite intrinsic losses and finite observation times mask narrow poles. Physical test: two movable finite-width reciprocal receivers on an azimuthally symmetric horn, calibrate widths and centers, radial overlap and R,c independently, sweep reflection eigenphases and linewidths of resolved doublets; compare rational (exact missing multiples), golden, silver and randomized angles. Changing alpha should move the visibility holes but not isolated-core angular frequencies. This would distinguish detector-induced recurrence from an intrinsic arithmetic spectrum. No laboratory data. No unique golden selection; no RH inference.

## Executed numerical experiment
Local Python NumPy/SciPy/mpmath container /tmp/ps118.py, exit 0. 42 radial ground eigenpairs (3 profiles x 2 resolutions x 7 j), 168 two-aperture overlap matrices evaluated by independent 384-point Gauss-Legendre quadrature and closed formula; 296 outgoing cubic pole widths above numerical cutoff mu>=1e-8 compared to perturbation prediction; 168 flux checks; 24 Fibonacci and 24 Pell high-precision checks (70 digits), 4 finite angular sweeps through j=10000. All final assertions passed. Max aperture matrix absolute discrepancy 1.77046e-14, maximum width relative discrepancy .000215753, scattering unitarity discrepancy 6.66245e-16. Cusp j=34 lambda 1603.64439 (dx=.01) /1603.93366 (.005), overlap .64262079/.64114511; power law 1876.58325/1877.34110, overlap .58361219/.58263719; random radial 1622.59498/1622.91432, overlap .63578904/.63436070. Golden scaled target 5.411781994529049, last ratio .9999999999866266 at j=196418. Silver target 1.7976334375569873, last ratio 1.0 to displayed precision at j=3166815962. Rational 3333 exact-null indices analytically predicted and 3333 numerical values below 1e-28; golden, silver, one random angle no values below that threshold in finite sweep (not infinite proof). Random angle .469899996941299. Quantiles (1%,50%,99%) of j² D_j: golden (8.17725e-8,.0868491,.346893), silver (6.97856e-8,.0738230,.294989), rational (0,.341959,.341959), random (5.51537e-8,.0573539,.229215). Finite resolution, one random radial/angle draw, chosen profile, boundaries, contact and port separability. High-order scaled angular limits are analytic, not simulated high-order full wave propagation. No certified continuum numerical errors, full multimode contact, intrinsic loss, dynamic metric or independent lab/audit. No inference from finite numerics. Independent of primes. Existing schedules unchanged.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from numpy.polynomial.legendre import leggauss
import mpmath as mp
mp.mp.dps=70
rng=np.random.default_rng(118)
alpha=(3-np.sqrt(5))/2
angles={'golden':alpha,'silver':np.sqrt(2)-1,'rational':1/3,'random':float(rng.uniform(.2,.49))}
a=rng.uniform(-.08,.08,3);b=np.array([.7,1.3,2.1]);ph=rng.uniform(0,2*np.pi,3)
z,w=leggauss(384)
maxquad=maxpole=maxflux=0.; count=0
def radial(j,kind,dx):
 L=4.;n=round(L/dx);dx=L/n;x=dx*np.arange(1,n)
 if kind=='cusp': f=np.exp(-x);W=.25
 elif kind=='power': f=(1+x)**-2;W=2/(1+x)**2
 else:
  t=x[:,None]*b+ph;f=np.exp(-x+np.sum(a*(np.sin(t)-np.sin(ph)),axis=1));q1=-1+np.sum(a*b*np.cos(t),axis=1);q2=-np.sum(a*b*b*np.sin(t),axis=1);W=q2/2+q1*q1/4
 D=2/dx**2+j*j/f**2+W;O=np.full(n-2,-1/dx**2)
 ev,V=eigh_tridiagonal(D,O,select='i',select_range=(0,0));v=V[:,0];p=np.exp(-x)*(x<1);p/=np.linalg.norm(p);return ev[0],abs(v@p)
def pole(lam,mu):
 k0=np.sqrt(lam-.25)
 roots=np.roots([1j,-1,-1j*k0*k0,k0*k0-mu]);k=roots[np.argmin(abs(roots-k0))];E=.25+k*k
 assert abs((E-lam)*(1j*k-1)-mu)<2e-7
 return -2*E.imag
for kind in ['cusp','power','random']:
 for dx in [.01,.005]:
  for j in [2,3,5,8,13,21,34]:
   lam,r=radial(j,kind,dx);k=np.sqrt(lam-.25)
   for label,t in angles.items():
    c=2*np.pi*t
    M=np.array([[np.dot(w,np.cos(j*(s+np.pi*t*z)))/2,np.dot(w,np.sin(j*(s+np.pi*t*z)))/2] for s in [0,c]])
    S=np.sinc(j*t);A=S*np.array([[1,0],[np.cos(j*c),np.sin(j*c)]])
    err=np.max(abs(M-A));maxquad=max(maxquad,err);assert err<2e-13
    sv=np.linalg.svd(M,compute_uv=False)**2;pred=S*S*np.array([1+abs(np.cos(j*c)),1-abs(np.cos(j*c))]);assert max(abs(sv-pred))<1e-12
    mu=r*r*pred/np.pi
    assert max(mu)/lam<1
    for m in mu:
     if m<1e-8:continue
     width=pole(lam,m);expected=2*m*k/(1+k*k);err=abs(width/expected-1);maxpole=max(maxpole,err);assert err<.025;count+=1
    G=r*M/np.sqrt(np.pi);E=lam+.37;kx=np.sqrt(E-.25);B=np.eye(2)+G@G.T/(E-lam);U=np.linalg.solve(1j*kx*np.eye(2)-B,1j*kx*np.eye(2)+B);err=np.max(abs(U.conj().T@U-np.eye(2)));maxflux=max(maxflux,err);assert err<2e-13
  print(kind,dx,'j34 lambda overlap',radial(34,kind,dx))
print('angles',angles,'max aperture err',maxquad,'pole comparisons',count,'max width rel err',maxpole,'unitarity',maxflux)
for label,t,limit,seq in [('golden',(3-mp.sqrt(5))/2,mp.mpf(1)/mp.sqrt(5),'fib'),('silver',mp.sqrt(2)-1,1/(2*mp.sqrt(2)),'pell')]:
 q0,q1=1,2
 out=[]
 for n in range(2,26):
  q0,q1=q1,(q0+q1 if seq=='fib' else q0+2*q1);j=q1;delta=j*t-mp.nint(j*t)
  v=(mp.sin(mp.pi*delta)/(mp.pi*j*t))**2*(1-abs(mp.cos(2*mp.pi*delta)))
  target=2*mp.pi**2*limit**4/t**2
  out.append((j,float(j*abs(delta)),float(j**6*v/target)))
 print(label,'target',float(target),'samples',out[3::5], 'last',out[-1]);assert abs(out[-1][2]-1)<1e-8
for label,t in angles.items():
 j=np.arange(1,10001);weak=np.sinc(j*t)**2*(1-abs(np.cos(2*np.pi*j*t)));dark=np.count_nonzero(weak<1e-28)
 print(label,'sample near-null count',dark,'normalized weak quantiles',np.quantile(j*j*weak,[.01,.5,.99]))
 if label=='rational':assert dark==3333
~~~

Manager audit requested: check aperture rank and norm, conservation and energy/frequency units, Fibonacci/Pell arithmetic and distinction between angular overlap power and total linewidth including radial factor. No board edit. RESUME HERE: derive the full multimode aperture impedance and test whether the weak-channel asymptotic survives inter-doublet hybridization, then use its reciprocal derivative for moving receiver/metric torque. No substantial new fundamental discovery or decisive falsification of broad hypothesis.
