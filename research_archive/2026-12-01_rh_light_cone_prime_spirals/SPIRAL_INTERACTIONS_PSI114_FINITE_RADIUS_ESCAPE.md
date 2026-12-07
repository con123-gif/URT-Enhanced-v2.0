# PSI114 — finite-radius persistence of escape sideband singularities

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the uniform survival sandwich and boundary singularity theorem; numerical examples only, independent audit pending. P1/G1 OPEN. Manager handoff, no fundamental-discovery notification.

Preflight: root AGENTS.md; opening RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd; BOARD 84860041 tail M128, SPIRAL_INTERACTIONS 63cdcb79 opening; CI summary 0547852c reports PASS for 7d51fa4 at 02:02Z, not this result. Exact PSI113 patch 8643d830bccc1d109250b6eec543a0a948f58f0a fetched; its resume question is precisely uniform-in-time finite-radius survival. Recovered conversations corroborate PSI113 (small-detector theorem only), PSI112 (real-only poles for independent reservoir), AS63/64 (log saddle times and reciprocal shortening), I110/111 (stationary vs reset ensembles), no previous finite-radius uniform theorem recovered. Complete historical retrieval remains incomplete. User's separate research mandate supersedes Cathedral queue and native registration for this work. No named native operator used. No prime frequencies or zeta data in model.

## Exact physical setting and uniform bound

Use PSI113 verbatim: unit masses, Hamiltonian H= sum_i (p_i^2-lambda_i^2 x_i^2)/2 + [v^2+(w^2+sum_i g_i x_i^2)y^2]/2; x_i'=p_i, p_i'=(lambda_i^2-g_i y^2)x_i, y'=v, v'=-(w^2+sum_i g_i x_i^2)y. All g_i>=0, lambda_i,w,A,U positive. Reset x=0, p_i=R u_i, independent u_i uniform [-U,U], y=A cos(w theta), v=-Aw sin(w theta), theta uniform on [0,pi/w]. Exit when any |x_i|=R. Reset ensemble is not fixed total energy or stationary. All units as in PSI113: length for x,y,R,A, inverse time for lambda,w,U, inverse length squared inverse time squared for g. The Hamiltonian exactly conserved. For R<=R0 choose
Y^2=A^2+R0^2 sum_i(U^2+lambda_i^2)/w^2,
a^2=min_i(lambda_i^2-g_i Y^2)>0, G=sum_i g_i.
Indeed while surviving, w^2 y^2/2 <= H+sum lambda_i^2 R^2/2 <= w^2 Y^2/2, using positivity of kinetic and cross energies. This is an explicit sufficient small-radius condition, not fitted.

For a trajectory surviving up to t (including first exit equality), each nonzero |x_i| increases strictly with |x_i|''>=a^2 |x_i|, and (|x_i|'^2-a^2|x_i|^2)' >=0. Thus |x_i|' >= a |x_i|, so |x_i(s)|<=R exp[-a(t-s)] for 0<=s<=t; identically zero channels also satisfy the bound. In particular long survival means exponentially small perturbation of the oscillator until near the observation endpoint, not a small constant perturbation accumulated over arbitrarily long times.

Let y0(s)=A cos(w(theta+s)). Duhamel gives
|y(s)-y0(s)| <= (R^2 Y G/(2aw)) exp[-2a(t-s)].
Use the causal sine kernel bounded by 1/w and integrate exp[-2a(t-r)] for r in [0,s]. Consequently for q_i=lambda_i^2-g_i y^2 and q_i0=lambda_i^2-g_i y0^2,
integral_0^t |q_i-q_i0| ds <= g_i(Y+A)R^2 YG/(4a^2 w).
No limit in t or appeal to ergodicity.

For any q>=a^2 let F_q solve F''=qF, F(0)=0,F'(0)=1. Then F(s)>0 and F'(s)>=a F(s). Along interpolation q_eta=(1-eta)q_i0+eta q_i (the actual trajectory coefficients fixed as functions of time), variation of constants yields
d_eta log F_qeta(t)=integral_0^t (q_i-q_i0)(s) F_qeta(s)^2 [integral_s^t F_qeta(r)^(-2) dr] ds.
Proof: the retarded Green function is F(t)F(s) integral_s^t F(r)^(-2)dr for s>0, by reduction of order and derivative normalization at s. The multiplier is <=integral_s^t exp[-2a(r-s)]dr<=1/(2a). Endpoint s=0 is negligible. Integrate eta on [0,1]. With B_i=g_i(Y+A)YG/(8a^3 w),
|log(F_qi(t)/F_qi0(t))|<= B_i R^2.
B_i has units inverse length squared. For actual nonzero launches x_i(t)=R u_i F_qi(t), exactly, even though q_i depends on the nonlinear trajectory. The bound also applies at any earlier exit endpoint with that endpoint as t.

Write F_i=F_qi0 and B=sum_i B_i. At fixed theta, surviving launches necessarily satisfy |u_i| F_i(t)<=exp(B_i R^2) for all i. Conversely the strict rectangle |u_i| F_i(t)<exp(-B_i R^2) lies inside survival: if a first exit tau<=t occurred, comparison at tau would imply |u_i|F_i(t)>=|u_i|F_i(tau)>=exp(-B_i R^2) for its exiting channel, contradiction. No assumption of a rectangular nonlinear survivor set. Intersect with launch cube [-U,U]^2; each uniform coordinate contributes min(1, threshold/U). Since min(1,c z) lies between min(1,z) and c min(1,z) for c>=1 (reverse for c<=1), we obtain for every t>=0 and theta, and also after averaging,
exp(-B R^2) S_0(t) <= S_R(t) <= exp(B R^2) S_0(t).
Here S_0 is PSI113 exact linear-limit survival, with product min(1,1/(UF_i)); at t=0 set S_0=1. This is a uniform relative error estimate for arbitrarily long observations. It is not a finite-time ODE convergence claim or an assumed limit interchange.

## Finite positive detector: true nonremovable boundary singularity

PSI113 gives S_0(t)=C exp(-gamma t)[Gper(t)+O(exp(-delta t))], with gamma=sum mu_i>0, delta=2 min mu_i>0, C=product W_i/U^2 for two channels (i.e. W_1 W_2/U^2), Gper positive periodic of period P=pi/w, Fourier coefficients G_n=a_{-n}b_n of the circular correlation. For clarity Gper is distinct from G=sum g_i above. For small positive h with g_i=2h b_i/A^2 (here b_i are the positive coupling weights, distinct from Fourier coefficients), PSI113 proves G_1/G_0=h^2 L^2/4+O(h^3), where L=sum_i b_i/[(2w)^2-2i lambda_i(2w)] has positive real part. Thus G_1 nonzero for sufficiently small h>0. No empirical h selection.

Let L_R(s)=integral_0^infinity exp(-st) S_R(t) dt. It is analytic for Re s> -gamma by the sandwich. For s_n=-gamma+i n 2w and epsilon>0, triangle inequality and relative sandwich give
|epsilon (L_R(s_n+epsilon)-L_0(s_n+epsilon))| <= (exp(BR^2)-1) epsilon L_0(-gamma+epsilon).
The periodic Abel limit, obtained by splitting into full periods, is lim epsilon L_0(s_n+epsilon)=C G_n. At n=0 the limit is C G_0>0. Therefore
liminf_(epsilon->0+) |epsilon L_R(s_n+epsilon)| >= C[|G_n|-(exp(BR^2)-1)G_0].
Whenever exp(BR^2)-1<|G_n|/G_0, the transform is unbounded approaching s_n from its analytic half-plane. This proves nonremovable boundary singularities at BOTH conjugate n=+-1 for sufficiently small but strictly positive detector radius, without taking R->0 first. The same comparison shows asymptotic exponential decay rate exactly gamma for every R<=R0, since Gper bounded above and below by positive constants. A sufficient radius for n=1 is R<sqrt(log(1+|G_1|/G_0)/B), with R<=R0 and B>0. If a meromorphic continuation exists locally, the singularity is a simple pole, since growth along the inward ray is bounded above and below by positive constants times 1/epsilon. We have NOT proved existence of such a continuation, a residue limit or an exact finite-R periodic profile. For g=0, B=0 and S_R=S_0 exactly; there is no nonzero leading sideband in this uncoupled analytic control.

Physical discriminator: calibrate curvatures, oscillator frequency, launch distribution and local quartic coupling independently. Use small nonzero detector radius and compare phase-averaged escape spectrum to the linear Floquet prediction. Vary w to shift boundary frequency 2w without selecting any arithmetic data; vary lambda to move gamma. This gives a sufficient absolute radius constraint and a late-time relative error guarantee, though actual rare-event detection and finite noise are difficult. Since h small gives G_1/G_0=O(h^2) and B=O(h^2) at fixed nondegenerate parameters, their ratio need not shrink to zero with h. Zero coupling eliminates these boundary sidebands. Golden and non-golden controls below give the same qualitative mechanism, no prime hierarchy. This is conventional Hamiltonian/Floquet physics and a scoped extension, not a claim of novelty in the literature or fundamental RH law.

## Executed local certificate

Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, seed 11407, final exit 0. Four profiles equal, golden, square-root power, seeded random; eight Floquet monodromies and 96 full nonlinear trajectories plus eight refined reruns (104 total). Two launch phases, four horizons 2,8,20,40 time units, three radii .04,.12,.24; scaled launches chosen from exact linear target to resolve rare survivors (not a Monte Carlo survival estimate). All assertions passed. Maximum observed logarithmic endpoint ratio divided by B_i R^2 = .05101106573747561; maximum absolute energy drift 1.1213252548714081e-14; maximum refined endpoint discrepancy 3.9812597663058114e-13. Numerical |G_1|/G_0 and conservative sufficient radius using half the estimated ratio: equal 3.462882886195233e-05, .05353785940822718; golden 2.5402697143953197e-05, .020053327575704393; power 3.992603372920372e-05, .051946310022516096; random 1.2440382342206823e-05, .03786709315093995. These radii are numerical illustrations of the rigorous formula, not certified enclosures of Fourier coefficients. Some trajectory radii exceed these stricter sideband thresholds; all are within the uniform comparison regime. No direct numerical transform continuation or long-time survival probability measurement. The theorem, not finite samples, establishes the singularity. Investigator-selected model, parameters, controls and local continuation; laboratory validation, independent audit, rigorous numerical error enclosures and complete historical retrieval outstanding.

Executed replay:

~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(11407); phi=(1+np.sqrt(5))/2
profiles=[('equal',np.ones(2),1.),('golden',np.array([1/phi,phi]),1.1),('power',np.sqrt(np.arange(1,3)),.9),('random',rng.uniform(.8,1.5,2),1.3)]
h=.04; b=np.array([1.,.65]); g=2*h*b; A=U=1.; R0=.25
maxrel=maxenergy=maxref=0.; n=0
for name,lam,w in profiles:
 Y=np.sqrt(A*A+R0**2*np.sum(U*U+lam*lam)/w**2)
 a=np.sqrt(np.min(lam*lam-g*Y*Y)); B=g*(Y+A)*Y*g.sum()/(8*a**3*w)
 P=np.pi/w; grid=np.arange(512)*P/512; Ap=np.ones(512); Bp=np.ones(512)
 for l,gi in zip(lam,g):
  def rhs(t,z):return (np.array([[0.,1.],[l*l-gi*np.cos(w*t)**2,0.]])@z.reshape(2,2)).ravel()
  sol=solve_ivp(rhs,(0,P),np.eye(2).ravel(),dense_output=True,method='DOP853',rtol=2e-13,atol=2e-15,max_step=P/60);assert sol.success
  M=sol.y[:,-1].reshape(2,2);assert abs(np.linalg.det(M)-1)<1e-8
  val,V=np.linalg.eig(M);j=np.argmax(val);mu=np.log(val[j])/P; Z=sol.sol(grid).T.reshape(-1,2,2)
  pp=(Z@(V[:,j]/V[0,j]))[:,0]*np.exp(-mu*grid);pm=(Z@(V[:,1-j]/V[0,1-j]))[:,0]*np.exp(mu*grid)
  assert min(pp)>0 and min(pm)>0;Ap/=pm;Bp/=pp
 ac=np.fft.fft(Ap)/512;bc=np.fft.fft(Bp)/512;ratio=abs(ac[1].conjugate()*bc[1]/(ac[0]*bc[0])); Rcert=min(R0,np.sqrt(np.log1p(ratio/2)/B.sum()))
 assert np.expm1(B.sum()*Rcert**2)<ratio
 print(name,'a',a,'B',B,'sideband',ratio,'Rcert',Rcert)
 for theta in [.11,.73]:
  for t in [2.,8.,20.,40.]:
   def lin(s,z):return np.r_[z[2:],(lam*lam-g*np.cos(w*(theta+s))**2)*z[:2]]
   fl=solve_ivp(lin,(0,t),np.r_[np.zeros(2),np.ones(2)],method='DOP853',rtol=2e-13,atol=2e-15,max_step=.08);assert fl.success
   F=fl.y[:2,-1]; target=np.array([.71,-.84]); u=target/F;assert np.max(abs(u))<U
   for R in [.04,.12,.24]:
    def rhs(s,z):
     X,p=z[:2],z[2:4];y,v=z[4:];return np.r_[p,(lam*lam-g*y*y)*X,v,-(w*w+R*R*np.dot(g,X*X))*y]
    z0=np.r_[np.zeros(2),u,np.cos(w*theta),-w*np.sin(w*theta)]
    atol=np.r_[np.full(4,1e-70),np.full(2,2e-15)]
    sol=solve_ivp(rhs,(0,t),z0,method='DOP853',rtol=2e-12,atol=atol,max_step=.08);assert sol.success;n+=1
    X,p=sol.y[:2],sol.y[2:4];y,v=sol.y[4:];assert np.max(abs(X))<1
    q=lam[:,None]**2-g[:,None]*y*y;assert np.min(q)>=a*a-1e-12
    en=(R*R*np.sum(p*p-lam[:,None]**2*X*X,axis=0)+v*v+(w*w+R*R*np.sum(g[:,None]*X*X,axis=0))*y*y)/2
    drift=np.max(abs(en-en[0]));maxenergy=max(maxenergy,drift);assert drift<2e-10
    err=abs(np.log(X[:,-1]/target));rel=max(err/(B*R*R));maxrel=max(maxrel,rel);assert rel<1
    if t==40 and R==.24:
     fine=solve_ivp(rhs,(0,t),z0,method='DOP853',rtol=3e-13,atol=atol/4,max_step=.04);assert fine.success;n+=1
     diff=max(abs(fine.y[:,-1]-sol.y[:,-1]));maxref=max(maxref,diff);assert diff<1e-8
 print('running max',maxrel,maxenergy,maxref,n)
print('FINAL',maxrel,maxenergy,maxref,n)
~~~

Manager handoff: uniform small-radius relative error closes PSI113's limit-order gap for existence of nonreal boundary singularities in a genuine reciprocal nonlinear reset model. No prime statistics; generic oscillator frequencies remain continuously tunable, including golden control. Please audit comparison kernel, energy bound and Abel argument; do not promote boundary singularities to poles absent continuation. RESUME HERE: retire this single-reservoir harmonic family as a direct arithmetic generator; next derive a physical primitive-event composition model or a multi-reservoir escape system with independently predicted combination spectrum, requiring evidence beyond prescribed frequencies. Prior records, board, native gates/workflows and schedules unchanged.
