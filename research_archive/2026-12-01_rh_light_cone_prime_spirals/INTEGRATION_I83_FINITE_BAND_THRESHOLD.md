# P-I83 — finite-band optical conversion under mixed mass and spring redistribution (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for fixed-support analytical limit and executed local certificate; manager audit requested. P1/G1 OPEN. Preflight AGENTS a45bff80; state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd (opening sections); BOARD a53e602e789107792aab2aa4dd970a1765009083 M83 audit of I82; I82 commit 5358fb84685e2cff665740c9654b8a623c1857be; manuscript 27e22f66. Current chat and relevant prior records checked, historical retrieval incomplete. Distinct from M82 local passive resonator packet and M83 matched continuum. No literature priority claim.

Use I82 autonomous positive Hamiltonian with differential masses 1±g f_j and longitudinal spring stiffnesses 1±g h_j, exact local total mass and bond stiffness fixed; rung coupling Delta/2; 0<Delta<4; fixed finite support. Physical time sqrt(M/K), E=omega² in dimensionless units, group velocity ell sqrt(K/M) sin(k)/sqrt(E). All masses/stiffnesses positive for small g. Energy and joint translation momentum conserved for localized motion. No arithmetic input. Parity interaction F(E)=-E diag(f)+B^T diag(h)B, B forward difference. At optical opening E=Delta+epsilon, v=2 sin k1=2 sqrt(epsilon)(1+O(epsilon)), acoustic v0->v_*>0. G0(j,l)=exp(i k0|j-l|)/(i v0); G1=11^T/(iv)+R, R bounded with threshold limit |j-l|/2. F1=b=-E f, bond term annihilates constant. Write p=e+g G0 Fq, q=g G1 Fp, e_j=exp(i k0 j). Set C=I-g² G0 F R F, E0=C^-1 e, Z=C^-1 G0 b, Lg=b^T Z, Bg=b^T E0. Exact rank-one elimination:
p=E0+g² Z Bg/(iv-g² Lg),
q=g R Fp+g 1 Bg/(iv-g² Lg).
As g,epsilon->0, C->I, Lg->L=b_*^T G_* b_*, Bg->a=b_*^T e_*, Im L=-A=-|a|²/v_* by cosine kernel. Assume A>0, no overlap node. Then |iv-g² Lg|>=c(v+g²) uniformly, p bounded, q at either face has leading common term g Bg/(iv-g² Lg) with relative error O(v+g²). Coefficients converge uniformly, giving outgoing optical energy fraction
P_g(epsilon)=(1+o(1)) 2g² v A / ((g² Re L)²+(v+g² A)²)
with o(1) uniform as max(g,epsilon)->0. Extends I81 compact positive y=v/g² result to endpoint regimes for nonzero overlap. Bond redistribution changes neither leading A nor L; pure bond b=0 retains I82 P=O(g²v). Excludes tuned overlap zero, growing support, common drift, dissipative materials.

Prepare acoustic packet with flux-normalized energy density in squared-frequency detuning epsilon equal to w(epsilon/g^alpha)/g^alpha, supported 0<epsilon<g^alpha, w bounded nonnegative normalized on [0,1]. This is a source choice, not a law. Stationary lossless scattering diagonal in frequency; Parseval for separated outgoing channels gives converted fraction J_g=integral_0^1 w(x) P_g(g^alpha x) dx. For alpha>0:
- alpha<4: J_g/g^(2-alpha/2) -> A integral w(x)/sqrt(x) dx.
- alpha=4: J_g -> integral w(x) 4 sqrt(x) A / [(Re L)^2+(2 sqrt(x)+A)^2] dx.
- alpha>4: J_g/g^(alpha/2-2) -> (4A/|L|²) integral w(x) sqrt(x) dx.
Proof: insert v~2g^(alpha/2)sqrt(x); broad normalized integrand bounded by C/sqrt(x) via denominator >=v², narrow by C sqrt(x) via denominator >=g^4 A²; critical bounded. Dominated convergence. Even narrowing a packet below the g^4 edge window suppresses conversion; shrinking to the edge differs from tuning finite-y peak. Order-one integrated conversion requires matching bandwidth scaling for this fixed rescaled source family. Physical frequency width sqrt(K/M)g^alpha/(2 sqrt(Delta)); observation time grows reciprocally. No claim for packets centered away from edge, time-resolved shapes or universal threshold.

Executed local Python/NumPy OPENBLAS_NUM_THREADS=1 python /tmp/i83.py exit 0. Seven profiles (point, quadratic power, golden, four seeded random), three mixed spring controls h=0,+f,-f, three bandwidth powers 2,4,6, five g values, paired 32/64 node quadrature x=z², w=2(1-x); original block equations with scaled optical unknown versus rank-one elimination. 30,240 paired evaluations (60,480 linear-system formulations, two RHS in elimination). Max flux discrepancy 1.4432899320127035e-15, scaled field difference 5.4150407052845484e-11, relative quadrature discrepancy .00011931367688688965, relative limit error .01765659059731728 at g=.0025. All programmed assertions passed. h=f predicted alpha=4 fractions: point .454725954883759; power .372897170286468; golden .296965518023494; random .2080956770 to .2875799582. Both alpha=2 and 6 suppress by g in this test. Controls externally chosen; no fitting or arithmetic data, interval certification, lab validation, autonomous assembly, time-domain propagation or independent CI replay.

Physical test: independently calibrate total site masses, stiffness, gap and mode velocities; measure acoustic input spectral energy and optical energy from both ends, compare bandwidths g²,g^4,g^6 in E and h=0,±f. Finite lead echoes, losses, below-edge spectral leakage and common drift O(g²) may dominate. Next: independently generated source linewidth and whether autonomous excitation selects g^4 without prescription; otherwise preparation-dependent crossover. Manager audit requested for uniform estimate, Parseval convention, domination and mixed interaction. No RH inference. Previous work, gates, workflows, schedules unchanged. First atomic commit metadata lookup failed before any write; use sequential guarded checkpoint and manuscript integration instead.

## Exact local replay
~~~python
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(831205)
D=1.1;phi=(1+np.sqrt(5))/2;kstar=np.arccos(1-D/2);vs=2*np.sin(kstar)
profiles={'point':np.array([1.]),'power':np.arange(1.,5)**2,'golden':phi**(-np.arange(4))}
for i in range(4):profiles['random'+str(i)]=rng.uniform(.2,1,4)
profiles={k:v/np.linalg.norm(v) for k,v in profiles.items()}
def matrices(f,eps):
 n=len(f)+1;j=np.arange(n);I=np.eye(n);B=np.diff(I,axis=0);d=abs(j[:,None]-j[None,:]); E=D+eps;k0=np.arccos(1-E/2);v0=2*np.sin(k0);k1=2*np.arcsin(np.sqrt(eps)/2);v1=2*np.sin(k1);e=np.exp(1j*k0*j);G=np.exp(1j*k0*d)/(1j*v0);R=np.expm1(1j*k1*d)/(1j*v1) if eps else d/2
 return I,e,G,R,v0,v1,-E*np.diag(np.r_[f,0.]),B.T@np.diag(f)@B
def calc(f,g,eps,mix):
 I,e,G,R,v,u,F,W=matrices(f,eps);F=F+mix*W;one=np.ones(len(e));b=F@one;C=I-g*g*G@F@R@F
 E,Z=np.linalg.solve(C,np.column_stack([e,G@b])).T;L=b@Z;A=b@E;den=1j*u-g*g*L
 p=E+g*g*Z*A/den;q=g*R@F@p+g*one*A/den
 G1=R+np.outer(one,one)/(1j*u);p2,Q2=np.linalg.solve(np.block([[I,-G@F],[-g*g*G1@F,I]]),np.r_[e,np.zeros(len(e))]).reshape(2,-1)
 src=g*F@q;r=e@src/(1j*v);t=1+e.conj()@src/(1j*v);P=u/v*(abs(q[0])**2+abs(q[-1])**2)
 return P,abs(abs(r)**2+abs(t)**2+P-1),max(np.max(abs(p-p2)),np.max(abs(g*q-Q2)))
def constants(f):
 I,e,G,R,v,u,F,W=matrices(f,0);b=F@np.ones(len(e));L=b@G@b;A=abs(b@e)**2/v
 assert A>1e-3 and abs(L.imag+A)<1e-12
 return A,L
def quad(n):
 z,w=leggauss(n);z=(z+1)/2;w=w/2;return z*z,4*z*(1-z*z)*w
maxflux=maxmatch=maxquad=maxerr=0;count=0
for name,f in profiles.items():
 A,L=constants(f);x,w=quad(128)
 for a in [2,4,6]:
  pred=(8*A/3 if a==2 else 4*A/abs(L)**2*8/15 if a==6 else w@(4*np.sqrt(x)*A/(L.real**2+(2*np.sqrt(x)+A)**2)))
  exponent=abs(a-4)/2
  for mix in [0.,1.,-1.]:
   vals=[]
   for g in [.04,.02,.01,.005,.0025]:
    results=[]
    for n in [32,64]:
     x,w=quad(n);out=np.array([calc(f,g,g**a*t,mix) for t in x]);count+=n;results.append(w@out[:,0]);maxflux=max(maxflux,out[:,1].max());maxmatch=max(maxmatch,out[:,2].max())
    maxquad=max(maxquad,abs(results[0]/results[1]-1));vals.append(results[1]/g**exponent)
   err=abs(vals[-1]/pred-1);maxerr=max(maxerr,err);assert err<.035,(name,a,mix,err)
   if mix==1.:print(name,a,pred,vals[-1],err)
print('paired solves',count,'flux',maxflux,'match',maxmatch,'quad',maxquad,'limit error',maxerr)
assert maxflux<1e-9 and maxmatch<1e-5 and maxquad<.01
~~~

RESUME HERE: I83 pending independent audit. Test autonomous source spectrum versus prescribed edge-bandwidth scaling. P1/G1 OPEN.
