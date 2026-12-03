# PS41 — angular channels break reciprocal scalar scattering; weak geometric trapping law
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation. P1 OPEN. Manager independent audit requested; no routine notification.

Continuity: root AGENTS, continuity protocol (61459cfddab270c187cf628ed60b84749d290a0c), BOARD through M47 (71263b0d07966051706eb082d9add2a59d9f823b), SCATTERING.md (9a87e9996518b22effdd7c7beec0081ad5611d57), PS40 at 8323aa36e14bc3c4d17441814f6a83e66c858236 read. PS7 used an angular-dependent closed cavity and rotors, not the following open angular-channel trapping test. Continued PS40's explicit next step, rather than board's older rotor request (PS8/22/24 reportedly completed). Other Cathedral ledgers/full old transcripts not exhaustively recovered; separate AGENTS 404. Related known waveguide trapping literature: https://pubmed.ncbi.nlm.nih.gov/27281284/ (2016 abstract, hard cylindrical 3D tube; not our surface model). No novelty claim for known trapping physics or weak 1D binding.

## Native action, measurable current, exact obstruction

Consider an ideal scalar wave on the complete cylinder with metric dx²+R(x)² dtheta², R=exp(a f(x)), f smooth nonnegative compact support [-L,L], nonzero; dimensionless x=x_phys/ell, t=c t_phys/ell, physical exterior radius ell. The reciprocal comparison is a -> -a. This is an intrinsic surface model, not the 3D fluid duct or an Einstein equation. Wave action density (R u_t² - R u_x² - R^-1 u_theta²)/2 gives positive conserved energy, axial flux -R u_t u_x, and the native equation partial_t(R u_t)=partial_x(R u_x)+partial_theta(R^-1 u_theta). In a static angular harmonic exp(i m theta-i omega t), integer m from periodicity, lambda=omega², axial field v solves
 -(R v')'+m²/R v=lambda R v,
 with conserved current J=Im(conj(v) R v'); time averaged physical flux is proportional to omega J, with common factor for both ports. The asymptotic continuum threshold in that channel is m², not the hyperbolic 1/4 (flat leads chosen to isolate angular effects). With psi=sqrt(R)v, q=(log R)'/2, the equivalent Schrödinger potential is q'+q²+m²/R². For m=0 the reciprocal potentials q²±q' are supersymmetric partners, giving equal transmission probabilities at positive energy. For m≠0 the added term differs and the scalar intertwiner is not valid.

For a>0 a neck R=exp(-a f)≤1 has no eigenvalues below m² in any channel because
 <v,(H_m-m²)v>_R = integral [R |v'|² + m²(R^-1-R)|v|²] dx >=0.
 A bulge R=exp(a f)≥1 has at least one eigenvalue below m² for EVERY m≠0: take v=1 across the compact support, with linear tails decreasing to zero over length B on each flat side. The numerator equals 2/B - m² integral (R-R^-1) dx <0 for sufficiently large B. Essential spectrum [m²,infinity) follows from compact support of the transformed potential relative to the constant m²; variational principle implies a localized mode. Its eigenvalue is strictly positive: the positive quadratic form for m≠0 bounds it below by m²/(max R)². For m=0 neither profile has negative spectrum by energy positivity. This is an exact counterexample to extending scalar reciprocal equivalence to nonzero angular channels. In the full cylinder the bound modes can lie in the m=0 continuum; symmetry separates the sectors, so distinguish these from a full spectral gap or unconditional resonance lifetime. No zeta or prime quantities enter.

## Independent weak-binding prediction

For small positive a, fix m≠0 and write lambda=m²-kappa². On the left exterior use v(-L)=1, p(-L)=kappa, p=R v'. Propagate v'=p/R, p'=(m²/R-(m²-kappa²)R)v to L; define F(a,kappa)=p(L)+kappa v(L). This residual vanishes precisely for decay at both ends when kappa>0. At a=kappa=0, v=1,p=0. Differentiation at this regular ODE point gives F_kappa=2 and F_a=-2m² integral f; indeed the first-order p increment is -2a m² integral f and the initial/final kappa contributions add. Implicit function theorem gives the unique local analytic branch
 kappa=a m² I_f+O_m(a²), I_f=integral f dx,
 m²-lambda=a² m^4 I_f²+O_m(a³).
The limit fixes an independently measurable coefficient; it does not require spectral fitting. In dimensional units the frequency deficit from cutoff c|m|/ell is (c/ell) a² |m|³ I_f²/2 + O_m(a³); exterior localization length ell/kappa. Limits are for fixed m, not uniform over high angular momenta. A negative a puts this local pole on the non-decaying sheet; no negative-a bound mode. Falsifiable using calibrated surface radius profile and spectrally isolated m, measuring cutoff, bound frequency and spatial decay separately. All three positive shapes below should obey the same coefficient given their own integral, so the effect is not arithmetic-specific.

The conservative extension to mobile geometry a=Q(t) adds P²/(2I)+U(Q) to H, wave canonical p=R u_t, Qdot=P/I and Pdot=-U'(Q)+1/2 integral f[p²/R-R u_x²+u_theta²/R] dx dtheta. Thus the angular term has the same force sign as kinetic and breaks PS40 scalar dual exchange. This follows by Hamilton differentiation, but this run does not integrate mobile geometry or claim an adiabatic trapping theorem through the threshold. The shallow binding gap vanishes quadratically; near Q=0 the separation from continuum collapses and a frozen bound-state adiabatic approximation is not justified uniformly. This is a precise next physical obstacle.

## Executed numerical receipt

Local Python NumPy/SciPy with OPENBLAS_NUM_THREADS=1; positive compact exponential-envelope, polynomial-power, and seeded smooth random-envelope controls. No fitted constants or zeta targets. L=2, f=(1-(x/L)^2)_+^3 times exp(-(x/L)^2), 1, or 1+sum c_j cos((j+1)pi x/L+.23j), respectively. Random coefficients from seed 411203 uniform [-.08,.08], all within positivity bound. Weak branch: 18 root solves using canonical open boundary shooting. At a=.0005 ratios kappa/(a m² I_f) span .997220648 to .999420464; at .008 span .958229199 to .990776604. These are finite tests of derived asymptotic, not its proof. At a=.16 six bulge ground eigenvalues compared with independent mass-normalized conservative centered flux finite differences on large Dirichlet intervals, dx=.08 and .04; neck controls checked at .04. Bound root scan 81 points can miss multiple close roots, not asserted as a complete count. Maximum fine FD vs shooting lambda discrepancy 3.03241e-5 (coarse 1.21408e-4); all six neck lowest finite-box eigenvalues > respective m². Exterior half length max(18,12/kappa), finite-box test not infinite-domain proof.

geometry | m | bulge shooting lambda | fine FD lambda | neck fine FD lambda
exp | 1 | .951143321314 | .951141645470 | 1.002999217020
exp | 2 | 3.562119451359 | 3.562092380117 | 4.029249025075
power | 1 | .943319032108 | .943317219001 | 1.003505639027
power | 2 | 3.517723862175 | 3.517697986792 | 4.030200342598
random | 1 | .939514047064 | .939511969527 | 1.003741955203
random | 2 | 3.486171426387 | 3.486141102307 | 4.030226001053

36 matched scattering pairs (3 geometries x 3 angular numbers x 4 longitudinal wave numbers), both signs a=.16, two ODE tolerances; 144 transfer integrations plus 144 independent complex-field integrations measuring local current along 101 positions. Max current/boundary/unitarity combined discrepancy 1.00356e-10; max transmission refinement difference 4.26981e-12; m=0 reciprocal probability difference <=2.44250e-14; maximum m≠0 reciprocal probability difference .734888930. At k=.4, m=2, bulge/neck transmission: exp .442882165/.035123816; power .502897895/.022762941; random .470461777/.020581175. Independent current integration shares the ODE but does not use its transfer-matrix determinant for the flux check. No CI/lab, no dynamic simulation of changing Q, no hyperbolic cusp scattering inference. Profile choice is exploratory and independently varied, not a preregistered experiment.

## Reproduction (executed code)
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(411203)
co=rng.uniform(-.08,.08,4)
L=2.
def f(x,kind):
 z=np.asarray(x)/L;b=np.maximum(1-z*z,0)**3
 if kind=='exp':return b*np.exp(-z*z)
 if kind=='power':return b
 return b*(1+sum(c*np.cos((j+1)*np.pi*z+.23*j) for j,c in enumerate(co)))
def transfer(a,m,lam,kind,tol=2e-11):
 def rhs(x,y):
  R=np.exp(a*f(x,kind)); U=y.reshape(2,2)
  return np.array([U[1]/R,(m*m/R-lam*R)*U[0]]).ravel()
 s=solve_ivp(rhs,(-L,L),np.eye(2).ravel(),rtol=tol,atol=tol*.01,method='DOP853');assert s.success
 return s.y[:,-1].reshape(2,2)
def bound(a,m,kind):
 def residual(k):
  v=transfer(a,m,m*m-k*k,kind)@np.array([1.,k]);return v[1]+k*v[0]
 ks=np.linspace(0,m,81);v=[residual(k) for k in ks]
 roots=[brentq(residual,x,y,xtol=2e-13) for x,y,u,w in zip(ks[:-1],ks[1:],v[:-1],v[1:]) if u*w<0]
 assert len(roots)>=1
 k=max(roots);return k,len(roots)
def fd(a,m,kind,dx,half):
 x=np.linspace(-half,half,round(2*half/dx)+1);dx=x[1]-x[0];R=np.exp(a*f(x,kind));e=np.exp(a*f((x[1:]+x[:-1])/2,kind));r=R[1:-1]
 diag=(e[:-1]+e[1:])/(dx*dx*r)+m*m/r**2;off=-e[1:-1]/(dx*dx*np.sqrt(r[:-1]*r[1:]));return eigh_tridiagonal(diag,off,select='i',select_range=(0,0),eigvals_only=True)[0]
def scattering(a,m,k,kind,tol=2e-11):
 M=transfer(a,m,m*m+k*k,kind,tol);C=np.array([[1.,1.],[1j*k,-1j*k]]);P=np.linalg.solve(C,M@C)
 r=-P[1,0]/P[1,1];t=P[0,0]+P[0,1]*r
 def rhs(x,y):
  R=np.exp(a*f(x,kind));return np.array([y[1]/R,(m*m/R-(m*m+k*k)*R)*y[0]])
 s=solve_ivp(rhs,(-L,L),np.array([1+r,1j*k*(1-r)]),rtol=tol,atol=tol*.01,method='DOP853',t_eval=np.linspace(-L,L,101));assert s.success
 curr=np.imag(np.conj(s.y[0])*s.y[1])/k
 err=max(abs(abs(r)**2+abs(t)**2-1),np.max(abs(curr-abs(t)**2)),abs(s.y[0,-1]-t),abs(s.y[1,-1]/(1j*k)-t))
 return abs(t)**2,err
rows=[];weak=[];eigs=[]
for kind in ('exp','power','random'):
 I=quad(lambda x:f(x,kind),-L,L,epsabs=1e-12)[0]
 for m in (1,2):
  for a in (.0005,.002,.008):
   def res(k):
    y=transfer(a,m,m*m-k*k,kind)@np.array([1.,k]);return y[1]+k*y[0]
   root=brentq(res,0,min(m,2*a*m*m*I),xtol=2e-13)
   weak.append((kind,m,a,root,root/(a*m*m*I)))
  a=.16;k,n=bound(a,m,kind);lam=m*m-k*k
  half=max(18,12/k)
  e1=fd(a,m,kind,.08,half);e2=fd(a,m,kind,.04,half);en=fd(-a,m,kind,.04,half)
  assert e2<m*m and en>m*m and abs(e2-lam)<2e-4
  eigs.append((kind,m,lam,e1,e2,en,n))
 for m in (0,1,2):
  for k in (.15,.4,1.,2.):
   b,e=scattering(.16,m,k,kind);n,g=scattering(-.16,m,k,kind);b2,e2=scattering(.16,m,k,kind,2e-13);n2,g2=scattering(-.16,m,k,kind,2e-13)
   rows.append((kind,m,k,b,n,max(e,g,e2,g2),max(abs(b-b2),abs(n-n2))))
   assert max(e,g,e2,g2)<2e-7 and max(abs(b-b2),abs(n-n2))<2e-7
   if m==0:assert abs(b-n)<2e-9
print('weak',weak);print('eigs',eigs)
print('scattering pairs',len(rows),'max flux',max(z[5] for z in rows),'max refinement',max(z[6] for z in rows),'m0 dual',max(abs(z[3]-z[4]) for z in rows if z[1]==0),'angular max difference',max(abs(z[3]-z[4]) for z in rows if z[1]>0));print('selected', [z for z in rows if z[2]==.4]);print('random coefficients',co)
~~~

RESUME HERE: manager audit weak-binding derivative and flux normalization. Next examine symmetry-breaking angular coupling of the embedded mode and whether exact discrete angular symmetry protects it; measure release flux in an autonomous changing radius system with the native reciprocal mechanical force and compare generic control profiles. Distinguish a true protected channel from an apparent resonance linewidth due to finite observation. Do not promote generic integer angular selection to prime selection. Existing old research and schedules unchanged. No substantial arithmetic-specific physical discovery warrants notification.
