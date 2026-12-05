# P-I93 — local protection of the gyroscopic radiation threshold (2026-12-05)

Status: scoped analytical candidate with local executed numerical certificate, pending manager audit; P1/G1 OPEN. Sources: BOARD M93 blob 68e3e89959a4a9571252189ba066bd9f8a5663b2 accepts I92 actual outgoing theorem; I92 auxiliary a640b2b1fa0c6b1b036adffc37e412212f48c562, commit 0ecca4c6a437370b7f76f70b7d5705e6beb69456; I91 auxiliary 6bece38af1fdcd7f1f8b0a20fef8fb1dd5811b10; MANUSCRIPT 64a60dcfb5dd90ae0d98e860a8b8329ba68f0761; OBLIGATIONS f1b44be5ee2c7b0fa229a4c16d5741637a84dc4b (opening ledger checked). Root AGENTS a45bff80, state 91e1c96f, protocol ca67d897, continuity 61459cfd checked (large state/protocol excerpts). Current conversation provides I83–I92 reported history; historical transcripts, current old Cathedral queue/CI and auxiliary specialist records not exhaustively retrieved. No old project changes. No claim of literature novelty.

## Discriminator: preserve the uniform displacement mode, or break it locally

Use I92's energy-conserving gyrator source and two infinite rails, initial source velocity 1, zero other initial data. Source stiffness D, high rail K_o=D+L with unit nearest-neighbor springs, source contact e_0. Low rail K_a=Da+2L, independently specified finite contact b with B=-Im Q_a(D+i0)>0. Take 0<Da<D<D+4<Da+8 so the low rail has no band endpoints on the closed high band. The latter is an investigator-selected control change from I92, allowing an elementary uniform domination proof. Units reference mass and frequency as I92; v is normalized stiffness perturbation, g normalized gyroscopic frequency. Compare independently calibrated changes to one existing spring, v times (e_0-e_1)(e_0-e_1)^T, v>-1, versus a change to one ground spring, v e_0 e_0^T, v!=0, requiring K_o>0 (e.g. |v|<D). Both are conservative, finite-rank microscopic defects, no time-dependent drive. A spring change preserves the zero-row-sum Laplacian, hence bottom of K_o is D: positivity gives lower bound and arbitrarily long far-away almost-constant wave packets give upper bound. A ground spring change preserves the essential band edge but may produce a discrete defect mode below/above it. It breaks uniform-displacement invariance. Equality between source stiffness and high bulk onsite stiffness is still a selected construction, not protected against arbitrary independent source or ground spring changes. Common changes to D in both components preserve alignment if low band still contains high band.

For z=E-D, s=sqrt(z)sqrt(z-4) with upper-half-plane boundary values, r=(2-z+s)/2, free rail resolvent G_nm=r^|n-m|/s. The two exact rank-one resolvent identities at source contact are

 Q_bond(E)=1/s+v d^2/(1-2v d), d=(1-r)/s=z/(2s)-1/2,
 Q_site(E)=1/(s-v).

They follow by the rank-one inverse formula; for the bond, u^T G u=2d, e_0^T G u=d. Near the lower edge, d=-1/2+O(sqrt(|z|)), so for fixed v>-1 the bond correction is bounded, leaving the same leading 1/s. This invariance is not a coincidence of fitted constants: uniform displacement annihilates the changed bond. The gyroscopic diagonal remains zero. Thus the I91 proof of two disjoint spectral windows applies with A=1 and C=(D/2)^(2/3), and I92 identifies them with outgoing energy fractions 1/3 high and 2/3 low as g tends to zero, independent of bond v. The proof only needs local edge expansions and total source spectral probability, not absence of finite-g remote defect states.

In contrast for a fixed nonzero onsite v, Q_site(D+z+i0)= -1/v - 2i sqrt(z)/v^2 + O(z) for z>0. Below edge Q_site=-1/v+O(sqrt(-z)), sufficiently close to edge away from discrete defect pole. Write F=E-D-g^2 E(Q_site+Q_a), Q_a(D+i0)=R-iB. On the g^2 scale E=D+g^2 y, F/g^2 -> y+D/v-D R+i D B. R need not vanish for an extended contact! Accordingly define a=D(1/v-R), c=D B. The low outgoing density times g^2 converges for all finite real y to c/[pi((y+a)^2+c^2)], mass one. By positivity and compact exhaustion, low outgoing energy ->1 and all other energy ->0. The high-band fraction has a sharper prediction:

 lim_(g->0+) P_high/g = (2D/(pi v^2)) integral_0^infty sqrt(y)/((y+a)^2+c^2) dy
 = 2D Im sqrt(a+i c)/(v^2 c).

Integral identity follows from subtracting the two complex resolvents (or partial fractions after y=t^2), principal square roots. Uniform domination: on 0<=z<=4, Q_site bounded by 1/|v| and Q_a bounded because low band strictly contains the high closed band. For y>=Y sufficiently large, |F|>=z/2; for y bounded and g small, Im F>=g^2 times a strictly positive constant from B>0. Since -Im Q_site=sqrt(z(4-z))/(v^2+z(4-z))<=2sqrt(z)/v^2, the scaled high integrand divided by g is dominated by C sqrt(y)/(1+y^2) after extending by zero outside y<=4/g^2. Dominated convergence yields the formula. This is outgoing energy by I92's argument extended to perturbed free rails: use H0 containing the static defect, project onto its free rail ac subspace in Abel identification (defect point modes are not outgoing), and apply trace-class finite-rank gyro difference. Scalar initial-source measure remains algebraic with finitely many exceptional points, no singular continuous part. Contact ac density still given by boundary imaginary part. Free perturbed-rail exterior limit follows as in I92, with pure point excluded, bounded positive K and local energy allocation. No claim of arbitrary disorder robustness.

IMPORTANT numerical audit: initial script used a=D/v in the coefficient, omitting D R for extended low contacts. This is not the analytic prediction above; the first output happened to meet a loose 8% check, so this check alone could not detect the omitted real self-energy. Corrected script below will be replayed before promotion, and old receipt preserved explicitly. Initial 60 high-energy integrals gave finest-g relative discrepancy 0.05522380313199027 against the INCORRECT coefficient, 15 independent N=121 complex resolvent comparisons max 9.191892206556706e-10. B values .256563649083986,.27566693552016813,.2846104453046045,.20036272623096976. At g=.001 high outgoing weights free .3329449–.3334107, bond .3315724–.3337956, site negative .0447725–.0627057, site positive .0033021–.0033315. No direct finite-time replay this run; audited I92 theorem is the basis for the outgoing interpretation, extension pending audit. Numerical quadrature not interval certified. Local defect, single-site high contact, ideal infinite rails and imposed base onsite equality. No arithmetic spectrum or fundamental RH law established.

Lab discriminator: independently calibrate bulk gap and local ground stiffness; compare a change to one intersite spring with a change to one ground spring at the source contact, without changing the source oscillator or gyroscopic coupling. Release identical source-only velocity, measure integrated outgoing exterior flux in both rails before recurrence. As coupling is reduced, bond defect leaves the limiting 1/3 high fraction, onsite defect suppresses it linearly in g with independently measured coefficient (including low-rail real self-energy). Distinguishes local uniform-displacement symmetry from mere shared bulk band edge. Finite rail length, loss, defect-localized modes and physical gyro parasitics matter. No experimental realization.

RESUME HERE: correct coefficient in replay, then manager audit. Next physical question after audit: whether uniform-displacement symmetry can be generated without imposed identical onsite elements, or whether passive translation symmetry with gapless branches supplies an independent alternative. Do not repeat stationary spectral sweeps without a new physical mechanism. P1/G1 OPEN. No substantial fundamental discovery or decisive broad falsification. No notification.

## Corrected executed replay, appended without deleting initial mistake

Local OPENBLAS_NUM_THREADS=1 python /tmp/i93.py, exit 0. 60 optical outgoing reference integrals, 15 independently assembled finite resolvent checks, four low contact profiles (uniform, inverse power, golden, seeded random), three g values, five defect configurations. Corrected a=D(1/v-Re Q_a(D+i0)). Maximum finest-g relative deviation 0.06328228212749132, including slow convergence for negative onsite perturbations; all original 8% comparison assertions passed. Corrected predicted coefficient ranges: positive v .5, 3.3404268712–3.3696439205; negative v -.5, 46.9087761903–66.9419170017. Finest-g free/bond fractional deviations <=.00528266049. Finite resolvent max discrepancy 9.191892206556706e-10. No independent quadrature refinement or time trajectory in this run. Earlier coefficient error remains visible. Exact replay:

~~~python
import numpy as np
from scipy.integrate import quad
from scipy.linalg import solve
D,Da=1.25,.5
rng=np.random.default_rng(931205)
phi=(1+np.sqrt(5))/2
profiles=[np.ones(4),1/np.arange(1,5),phi**-np.arange(4),rng.uniform(.2,2,4)]
profiles=[b/b.sum() for b in profiles]
def free(E,c,h=1):
 z=complex(E-c);s=np.sqrt(z)*np.sqrt(z-4*h);r=(2*h-z+s)/(2*h);return s,r
def Qlo(E,b):
 s,r=free(E,Da,2);return b@(r**abs(np.arange(len(b))[:,None]-np.arange(len(b))[None,:]))@b/s
def Qhi(E,kind,v):
 s,r=free(E,D);q=1/s
 if kind=='site':return 1/(s-v)
 if kind=='bond':
  d=(1-r)/s;return q+v*d*d/(1-2*v*d)
 return q
def F(E,g,b,kind,v):return E-D-g*g*E*(Qhi(E,kind,v)+Qlo(E,b))
def calc(g,b,kind,v):
 scale=(D/2)**(2/3)*g**(4/3) if kind!='site' else g*g
 def fun(t):
  E=D+4*np.sin(t)**2
  return -g*g*E*Qhi(E,kind,v).imag/(np.pi*abs(F(E,g,b,kind,v))**2)*4*np.sin(2*t)
 pts=[0,np.pi/2]+[np.arcsin(np.sqrt(scale*x/4)) for x in [.001,.01,.1,1,10,100,1000] if scale*x<4]
 if kind=='site' and v<0:
  z=-D/v*g*g;pts += [np.arcsin(np.sqrt(z/4))] if z<4 else []
 pts=sorted(set(pts));return sum(quad(fun,l,r,epsabs=2e-10,epsrel=2e-8,limit=120)[0] for l,r in zip(pts[:-1],pts[1:]))
def coeff(b,v):
 B=-Qlo(D,b).imag
 a=D*(1/v-Qlo(D,b).real);c=D*B
 return 2*D*np.sqrt(complex(a,c)).imag/(v*v*c)
rows=[]
cases=[('free',0),('bond',-.6),('bond',.7),('site',-.5),('site',.5)]
for i,b in enumerate(profiles):
 for kind,v in cases:
  vals=np.array([calc(g,b,kind,v) for g in [.02,.005,.001]])
  target=coeff(b,v) if kind=='site' else 1/3
  scaled=vals/np.array([.02,.005,.001]) if kind=='site' else vals
  rows.append((i,kind,v,*vals,target,abs(scaled[-1]/target-1)))
  print(rows[-1])
  assert abs(scaled[-1]/target-1)<.08
print('max finest relative',max(r[-1] for r in rows))
errs=[]
for kind,v in cases:
 N=121;j=N//2;K=np.diag(np.full(N,D+2))+np.diag(-np.ones(N-1),1)+np.diag(-np.ones(N-1),-1);e=np.eye(N)[j];u=e-np.eye(N)[j+1]
 if kind=='bond':K+=v*np.outer(u,u)
 if kind=='site':K+=v*np.outer(e,e)
 assert np.linalg.eigvalsh(K)[0]>0
 for E in [D+.1+.2j,D-.2+.1j,D+3+.3j]:
  errs.append(abs(e@solve(E*np.eye(N)-K,e,assume_a='gen')-Qhi(E,kind,v)))
print('direct finite resolvent max',max(errs));assert max(errs)<1e-6
print('B values',[-Qlo(D,b).imag for b in profiles])
~~~

RESUME HERE (supersedes earlier resume only): corrected replay executed. Manager audit requested of rank-one formula, protected bond edge, onsite coefficient including real self-energy, uniform domination and scattering extension to defect rail ac projection. No promotion of I93 before audit. Next native construction should remove imposed common onsite gap, not another defect sweep. No change of schedules or protected records.
