# X138 — Quantitative nominal-cone leakage is not a stationary frequency spectrum
2026-12-07 | Research Synthesis/Exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact harmonic-chain results and numerical certificate. P1/G1 OPEN.

Assignment M137 (07873047b837a1423c14965d9c4ac80ba2f67976): distinguish actual energy speed distribution from temporal lines and nominal cone from strict relativity. PA137 (43655a7fe0bdc92daa408cee0b32a4883a42fae9) already derives preparation-dependent front-window Airy exponents, so do not duplicate it. Manager retains bulk nonlinear transport. Prior X65 distinguishes phase, group and strict front in local-resonator continuum, X46 treats relativistic frame-resolved energy, X99 treats finite harmonic-ring stationary correlations, X137 treats stress not energy flux. Here finite-support harmonic-chain energy beyond a *strictly faster* moving cut and infinite-chain fixed-port temporal measure, not a front-window exponent or new trajectory sweep. Read root AGENTS, leading state/log/protocol/continuity, BOARD 8939bc66, M137 and PA137 full diff, CI summary PASS 11:46 UTC for 91412a6 (not X138), directory filenames and cited X65/X46/X99/X137. Historical retrieval incomplete; no novelty or priority claim. Latest user directive supersedes unrelated native queue. No gates or board edited.

Hypothesis: a conservative chain with a sharp limiting ballistic speed can have exponentially small nonzero energy beyond that speed and no persistent temporal spectral lines at a fixed receiver. Such a cone cannot be inferred to be a fundamental strict causal boundary or an arithmetic frequency generator.

Use exactly M137's infinite equal-mass spring chain, staggered w_(2n)=p_n, w_(2n+1)=q_(n+1)-q_n, w'_j=w_(j+1)-w_(j-1), H=sum w_j²/2. Normalize H=1/2, support |j|<=R. Time tau=t_phys sqrt(K/m), physical pitch a, x_j=a j/2, maximum group speed c=a sqrt(K/m). Local conserved energy flux F_j=-w_j w_(j+1), positive energy and real state. No primes, zeta or golden constants inserted.

Exact leakage bound: for s>0 set z_j=exp(s j) w_j. Then z'_j=e^(-s) z_(j+1)-e^s z_(j-1). Shift operators are adjoints on l²; the symmetric part has norm <=2 sinh s. Consequently ||z(t)||²<=exp(4t sinh s)||z(0)||²<=exp(4t sinh s+2sR). Weighted-space evolution is well-defined by the bounded generator and compact input; uniqueness gives the physical state. For j>=R+2vt, the right-tail energy fraction <=exp[-4t(vs-sinh s)]. Reflect s to get the left-tail bound. Optimize at s=acosh(v) for v>1:
E_out(t;v)/H <= min(1,2 exp[-4t I(v)]), I(v)=v acosh(v)-sqrt(v²-1)>0.
Here outside means |x_j|>=aR/2+v c t_phys, not PA137's t^(1/3) edge window. The dimensionless exponent 4 t_phys sqrt(K/m) I(v) is calibrated by material constants. Near v=1, I(v)~(2sqrt(2)/3)(v-1)^(3/2), since I'=acosh v. No positive exponential bound from this argument exactly at v=1. For the single impulse w_j=J_j(-2t), at fixed positive integer j the leading term is (-t)^j/j!, so an exact finite-speed support cone is false in this nonrelativistic ideal lattice. The estimate is an upper bound, not an equality or lower bound, and not evidence of faster-than-light signals in real matter. The material model itself need not remain valid at microscopic times.

Fixed-port temporal measure: W(theta)=sum w_j(0)exp(-ij theta), w_j(t)=int exp(ij theta) W(theta)exp(2it sin theta)dtheta/(2pi). Push forward the finite complex absolutely continuous measure by omega=2 sin theta. For |omega|<2 the density is sum over the two preimages of exp(ij theta)W(theta)/(2pi sqrt(4-omega²)); endpoint singularities integrable because W is bounded. There are no atoms, by zero measure of each level set. Thus w_j(t) tends to zero by Riemann-Lebesgue, and for every real Omega the coherent time-average amplitude (1/T)int_0^T w_j(t)exp(-i Omega t)dt tends to zero by dominated convergence on the frequency measure (the normalized time kernel bounded by 1 and tending to zero off Omega). For single impulse at j=0 the density is 1/(pi sqrt(4-omega²)); it resembles the arcsine *velocity* law of M137 after rescaling but is a different observable with physical frequency unit sqrt(K/m), and for general preparations its weighting is linear complex W not positive |W|². Finite-chain recurrences and spectral lines are not covered by the infinite-chain limit. This excludes persistent lines from a fixed-point finite-support launch in this particular model, not from arbitrary nonlinear or driven systems.

Physical test: calibrate K,m,a and inject equal kinetic energy with single-site, inverse-square and randomized-sign finite profiles. Measure actual kinetic plus strain energy beyond cut at |x|=aR/2+v c t_phys and coherent Fourier amplitudes at fixed probe as observation time grows. A finite sensitivity detector can infer an effective front but cannot certify strict support. A local receiver peak near 2 sqrt(K/m) is not a persistent line or a speed law. Long chains, reflection avoidance, detector bandwidth, source width, losses and finite precision matter. No spontaneous arithmetic hierarchy.

Executed local container Python NumPy/SciPy /tmp/x138.py twice; identical stdout by cmp, exit zero. Nine Bessel spatial snapshots with norm checks and 27 tail evaluations; three fixed-port Bessel time series (16385 samples each), 387 independent Fourier quadrature time-point checks, 48 coherent amplitude integrations. All assertions passed. Maximum independent quadrature error 2.533e-16. At tau=80, speeds v=1.05,1.2,1.5, common support-adjusted tail upper bounds .0691426692, 4.95775716e-12, 1.12412023e-45. Actual truncated numerical fractions:
impulse .0003888590892, 1.02047057e-14, 1.16480952e-48;
power 1.24399568e-6, 9.73775977e-18, 6.46604972e-52;
random 4.69792950e-7, 5.35404358e-18, 4.66058057e-52.
At omega=2, T=32,128,512,2048: impulse .09994243,.04990092,.02492463,.01246583; power .06490232,.03141194,.01549523,.00770338; random .05456031,.02120525,.00895638,.00407606. At T=2048 all tested frequencies 0,1,2,3 and all profiles <.025. These are normalized amplitudes, not energy fractions. Endpoint peak decays rather than persisting. At t=80 even the tiny fractions are numerical estimates, not certified instrument sensitivity. Bessel sum truncated to |j|<=12t+R+100, analytical bound applies to full infinite tail, not a claim of certified numerical tail precision. One random seed, investigator-selected velocities/times/profile, fixed quadrature spacing and no independent trajectory solver, rigorous discretization bound, laboratory or CI validation. No literature priority claimed.

Replay:
~~~python
import numpy as np
from scipy.special import jv
from scipy.integrate import trapezoid
rng=np.random.default_rng(138)
x=np.arange(-6,7); a=(1+abs(x))**-2.
profiles={'impulse':(np.array([0]),np.ones(1)), 'power':(x,a), 'random':(x,a*rng.choice([-1,1],len(x)))}
for name,(x,a) in profiles.items():
 a=a/np.linalg.norm(a); R=2*max(abs(x)); rows=[]
 for t in (20.,40.,80.):
  j=np.arange(-int(12*t+R+100),int(12*t+R+100)+1)
  w=sum(b*jv(j-2*l,-2*t) for l,b in zip(x,a)); assert abs(w@w-1)<2e-12
  for v in (1.05,1.2,1.5):
   tail=np.sum(w[abs(j)>=R+2*v*t]**2); I=v*np.arccosh(v)-np.sqrt(v*v-1); bound=2*np.exp(-4*t*I)
   assert 0<tail<=bound*(1+1e-10); rows.append((t,v,tail,bound,-np.log(tail)/(4*t)))
 print(name,'tail t=80',*[r for r in rows if r[0]==80],sep='\n')
 t=np.arange(0,2048.0001,.125); y=sum(b*jv(-2*l,-2*t) for l,b in zip(x,a))
 th=2*np.pi*np.arange(4096)/4096; W=sum(b*np.exp(-2j*l*th) for l,b in zip(x,a)); tt=np.linspace(0,32,129)
 yy=np.array([np.mean(W*np.exp(2j*s*np.sin(th))).real for s in tt]); yr=sum(b*jv(-2*l,-2*tt) for l,b in zip(x,a)); err=max(abs(yy-yr)); assert err<1e-12
 vals=[]
 for T in (32,128,512,2048):
  n=int(T/.125)+1; vals.append((T,*[abs(trapezoid(y[:n]*np.exp(-1j*f*t[:n]),t[:n])/T) for f in (0.,1.,2.,3.)]))
 print('fixed port amplitude',vals,'quadrature err',err)
 assert max(vals[-1][1:])<.025
print('all assertions passed')
~~~

RESUME HERE / manager handoff: use the weighted norm bound as a calibrated distinction between a nominal lattice cone and a strict support cone; use the atom-free temporal measure to avoid interpreting ballistic speed histograms or endpoint peaks as zeta-mode evidence. PA137 front-window exponents remain distinct. Next exposition follow manager nonlinear bulk result: ask whether a measured persistent temporal component is localized energy or a transport signature, without duplicating assigned nonlinear sweep. This is scoped conventional harmonic physics, not a substantial fundamental discovery or decisive falsification of broad RH-as-physics. No notification. Existing research, assignments and schedules unchanged.
