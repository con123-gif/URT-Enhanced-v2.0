# PS40 — exact dynamical reciprocal-horn duality and open-packet spectral flux
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities; P1 OPEN. Manager audit requested; no routine notification.

Continuity: root AGENTS read; separate AGENTS absent (404); CONTINUITY_PROTOCOL blob 61459cfddab270c187cf628ed60b84749d290a0c; BOARD through M46 blob 658432106d71ba5f5d25c678ebd32267133d892e; SCATTERING.md tail 9a87e9996518b22effdd7c7beec0081ad5611d57; PS39 at commit 0e196c4d453133a572be0484da4ffef275967087. Follow PS39's explicitly open time-dependent wave packet question, rather than board's older adiabatic rotor (reported done in PS8/22/24). Other Cathedral ledgers and full old transcripts not exhaustively recovered; no edits to them or protected workflows. Background for stationary Webster approximation: https://pmc.ncbi.nlm.nih.gov/articles/PMC3316681/ equations 4–7 (HTML checked). The moving area model here is an ideal reciprocal scalar action, not derived moving-wall fluid mechanics; no novelty claim for standard acoustic pressure/velocity duality.

## Exact result — beyond frozen phase ratios

Use dimensionless x=x_phys/ell, t=c t_phys/ell, energy in E0. Let A=A0(x) exp(Q f(x)) positive and B=1/A. On the real line let
H_A=P²/(2I)+U(Q)+1/2 integral [p²/A+A u_x²] dx,
p=A u_t, p_t=(A u_x)_x, Qdot=P/I,
Pdot=-U'(Q)+1/2 integral f[p²/A-A u_x²] dx.
Assume smooth finite-energy solutions with sufficient localization/decay, and compactly supported f. The exact first-order dual map is v_x=p, v_t=A u_x (unique up to a constant on simply connected spacetime). Compatibility is exactly the original wave equation. Consequently B v_t=u_x and (B v_t)_t=(B v_x)_x. The dual momentum is p_B=B v_t=u_x, and its strain is v_x=p. The dual area has log derivative with respect to Q equal to -f; its mechanical force is
-U'(Q)+1/2 integral (-f)[p_B²/B-B v_x²] dx = Pdot.
Thus the *same* Q,P trajectory solves both autonomous reciprocal actions for mapped initial data. No externally imposed drive or frozen-Q step required. Applying duality twice recovers the original field up to constants. Pointwise wave energy density and axial energy flux are identical:
e_A=(p²/A+A u_x²)/2=e_B,
F_A=-u_t A u_x=-v_t B v_x=F_B.
Local balance e_t+F_x=-(Qdot f/2)(p²/A-A u_x²); mechanical exchange cancels the spatial integral. Total energy conserved where endpoint flux vanishes. These identities need no RH, primes, scale selection or spectral gap. They are conditional on regular solution existence, not a PDE global existence result.

Stationary exterior channel clarification: for a strictly exponential exterior with q=(log A)'/2 constant, a monochromatic normalized field psi=sqrt(A)u proportional to exp(i k x-i omega t) maps to sqrt(B)v=(ik-q)psi/(-i omega), with omega²=k²+q², hence unit modulus at propagating real k. For an opposite direction use -k. For a frequency-converting pulse each outgoing channel has its own omega and k; do not reuse a single frozen transmission factor. The equality of flux is stronger than a frozen ratio and holds even before decomposition. Under matched mapped data it prohibits distinguishing reciprocal area systems by the energy-flux trace, even with arbitrary autonomous deformation and frequency mixing in this model. An amplitude/phase observable referenced to independently calibrated port variables can differ. For q=.5 the exterior threshold is 1/4; not a claim about resonance decay or arithmetic. Numerical horn below has asymptotic q=±.5, not strictly constant q at finite detector distance. For flat controls q=0. No unique arithmetic mechanism follows.

## Executed packet experiment

Local NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1. Staggered finite line [-64,64], open-like observation interval t in [0,36] before appreciable edge energy arrives, zero endpoint flux at computational boundary; not an exact infinite-domain solve. Initial carrier k=5 packet centered at -18, approximate one-way strain/velocity (not exact for tapered lead), energy .2. Geometry oscillator I=1, U=2Q², Q(0)=.5, P(0)=0; independent static control Q=P=0. Two compact support widths (4 pilot and 1 additional test); dx=.125,.0625, three baseline geometries: asymptotically exponential horn, compact quadratic-power shape, seeded random smooth Fourier shape. No values tuned to zeta. Narrowed support to improve resolvability after broad pilot; this is exploratory, not preregistered. Initial [-48,48] attempt failed combined assertions; expanded domain, did not retain separate failed metric. 36 completed integrations in final two batches (18 each); dual runs are reordered native staggered equations, not independent continuum algorithms. The exact lattice symmetry is enforced by reciprocal mass/stiffness and staggered dual boundary placement; the tiny dual error checks implementation consistency rather than independently discovering duality.

For each cut after node i but before edge i, right energy includes edge i onward and nodes i+1 onward. Its derivative is F=-L_i u_i v_i, where u_i,v_i denote the normalized velocity and normalized stress variables in code (not the continuum dual potential). The left cut uses the same convention with opposite outward sign. Integrated flux is evolved as additional ODE variables and checked against region energy at all sample times. No forcing in detector regions. Spectral diagnostic is signed cross-spectrum of velocity and stress over full finite receiver window, outside angular frequency [3.5,6.5] divided by total signed net spectral sum; not a positive probability or resolved individual sideband intensity. Initial finite packet bandwidth and window leakage are controlled by static case. Reflected and residual interior energy mean transmitted energy is not total final wave energy. No fitted constants. Mechanical energy exchange computed from wave energy difference, not externally prescribed modulation. Results:

Across all completed batches max relative total energy drift 3.19627924e-9, max regional energy/flux ledger discrepancy 3.72998882e-10, max sampled boundary-near energy 6.35637436e-14, max mapped dual discrepancy 9.25282529e-15. Fine dx=.0625, narrow support:
geometry | static net transmitted flux | moving net transmitted flux | static outside-band fraction | moving outside-band fraction | final wave-energy change
horn | .199508505 | .199435820 | 1.31792983e-6 | 5.63637478e-5 | -2.44100374e-5
power | .199998711 | .199931015 | 1.98620781e-6 | 7.57356282e-6 | -2.17183950e-5
random | .199999998 | .199924207 | 1.98391421e-6 | 8.87167394e-5 | -2.92156003e-5

Coarse narrow support moving outside-band fractions respectively 5.71335604e-5, 8.12528473e-6, 8.28288693e-5; fine broad support 2.44257765e-5, 4.90942778e-6, 9.55219816e-6 (coarse broad 1.44928234e-5, 4.37661511e-6, 1.23464666e-5). Broad support net exchange shows appreciable refinement variation; no precision continuum inference from two grids. Narrow support results demonstrate measurable spectral redistribution in finite model above static leakage, present in both controls. Negative final wave energy changes indicate net transfer into oscillator, not decay of total energy. No prime-log statistics generated or matched. This is a scoped generic-mechanism exclusion, not decisive falsification of RH physical-law hypothesis.

Physical test: calibrate area profile, reciprocal reference area, wave speed, deformation inertia and restoring potential separately, prepare mapped velocity/strain packets, record mechanical Q and energy plus port velocity and stress. Predict identical energy density and net flux traces for reciprocal devices, including resolved spectral flux if lossless scalar model valid; random and power controls should also satisfy it. Real fluid motion, extra transverse channels, dissipation, geometry-induced background flows, mismatched port preparation and finite exterior length can break ideal mapping. No laboratory or CI validation.

## Reproduction
Executed narrow-support code (for broad pilot replace bump(4*x),bump(4*z) with bump(x),bump(z); pilot last Q excursion diagnostic used final Q reference by mistake, not used in above conclusions). The first failed boundary attempt used [-48,48], no failed values retained.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(401203)
coeff=rng.normal(size=4)*.12

def run(dx,kind,moving,dual):
 x=np.linspace(-64,64,round(128/dx)+1); z=(x[:-1]+x[1:])/2; dx=x[1]-x[0]; n=len(x)
 def bump(x): return np.maximum(1-(x/4)**2,0)**3
 def base(x):
  if kind=='horn':return -np.sqrt(x*x+1)
  if kind=='power':return .7*bump(x)**(2/3)
  return bump(x)*sum(a*np.cos((j+1)*np.pi*x/4) for j,a in enumerate(coeff))
 f,g=bump(4*x),bump(4*z); a,b=base(x),base(z)
 L=np.exp((b-a[:-1])/2); R=np.exp((b-a[1:])/2)
 i=np.argmin(abs(x-8)); j=np.argmin(abs(x+8))
 def pulse(x):return np.exp(-((x+18)/2.5)**2/2)*np.cos(5*(x+18))*np.maximum(1-((x+18)/8)**8,0)**2
 p=-pulse(x); r=pulse(z); scale=np.sqrt(.2/(.5*dx*(p@p+r@r)));p*=scale;r*=scale
 Q=.5 if moving else 0.; P=0.; y0=np.r_[Q,P,r,p,0.,0.] if dual else np.r_[Q,P,p,r,0.,0.]
 def fields(y):
  Q,P=y[:2]
  if dual:r=y[2:n+1];p=y[n+1:2*n+1]
  else:p=y[2:n+2];r=y[n+2:2*n+1]
  return Q,P,p,r
 def rhs(t,y):
  Q,P,p,r=fields(y); u=p*np.exp(-Q*f); v=r*np.exp(Q*g)
  if not dual:
   pd=np.r_[L*v,0.]-np.r_[0.,R*v];rd=R*u[1:]-L*u[:-1]
  else:
   rd=R*u[1:]-L*u[:-1];pd=np.r_[L*v,0.]-np.r_[0.,R*v]
  force=-4*Q+.5*dx*(np.dot(f*p,u)-np.dot(g*r,v)) if moving else 0.
  fluxR=-L[i]*u[i]*v[i];fluxL=-L[j]*u[j]*v[j]
  return np.r_[P if moving else 0.,force,(rd if dual else pd)/dx,(pd if dual else rd)/dx,fluxR,fluxL]
 ts=np.linspace(0,36,1801);sol=solve_ivp(rhs,(0,36),y0,t_eval=ts,rtol=2e-10,atol=2e-12,method='DOP853');assert sol.success
 H=[];W=[];right=[];left=[];vtrace=[];ftrace=[];tail=[]
 for y in sol.y.T:
  Q,P,p,r=fields(y);u=p*np.exp(-Q*f);v=r*np.exp(Q*g);en=.5*dx*p*u;er=.5*dx*r*v
  H.append(en.sum()+er.sum()+P*P/2+2*Q*Q);W.append(en.sum()+er.sum());right.append(en[i+1:].sum()+er[i:].sum());left.append(en[:j+1].sum()+er[:j].sum());tail.append(en[:20].sum()+en[-20:].sum()+er[:20].sum()+er[-20:].sum());vtrace.append(u[i]);ftrace.append(-L[i]*v[i])
 H=np.array(H);right=np.array(right);left=np.array(left)
 V=np.fft.rfft(vtrace);F=np.fft.rfft(ftrace);S=(V*np.conj(F)).real;S[1:-1]*=2;S[-1]*=2
 omega=2*np.pi*np.fft.rfftfreq(len(ts),ts[1]-ts[0]);outside=(omega<3.5)|(omega>6.5)
 frac=S[outside].sum()/S.sum();flux=sol.y[-2,-1];ledger=max(np.max(abs(right-right[0]-sol.y[-2])),np.max(abs(left-left[0]+sol.y[-1])))
 out=np.array([max(abs(H/H[0]-1)),ledger,flux,frac,W[-1]-W[0],max(tail),max(abs(sol.y[0]-y0[0]))])
 print('check',dx,kind,moving,dual,out[:6],flush=True)
 assert out[0]<2e-7 and ledger<2e-8 and out[5]<1e-9
 return out,sol.y[:2],np.array(vtrace),np.array(ftrace)
for dx in (.125,.0625):
 for kind in ('horn','power','random'):
  static,*_=run(dx,kind,False,False);a,q,v,f=run(dx,kind,True,False);b,q2,v2,f2=run(dx,kind,True,True)
  err=max(np.max(abs(a-b)),np.max(abs(q-q2)),np.max(abs(v-v2)),np.max(abs(f-f2)));assert err<1e-7
  print(dx,kind,'static',static,'moving',a,'dualerr',err,flush=True)
~~~

RESUME HERE: manager audit exact v_x/v_t compatibility, sign of mechanical force, local flux and normalization in stationary exterior. Retire reciprocal scalar duality/sideband invariance as sufficient arithmetic discriminator. Next seek a genuinely multidimensional angular-mode coupling that breaks this scalar duality, with independent flux and threshold controls; do not claim that symmetry breaking alone selects primes. Prior research, gates and schedules unchanged. No user notification warranted.
