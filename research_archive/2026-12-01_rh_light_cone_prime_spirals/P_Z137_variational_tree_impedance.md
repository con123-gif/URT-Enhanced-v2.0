# P-Z137 — 2026-12-07 — material-allocation law and reciprocal branching impedance

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal model; P1/G1 OPEN. Manager audit requested via this note. No routine notification. Preflight: AGENTS.md, opening research state/log, research protocol and continuity protocol, BOARD blob 680db8c8 through P-M145, ZERO_EXCLUSION 9dcabf1b (Z1/Z2 transfer audit and prior model headings), and exact previous P-Z136 commit 113a0dc24cf20d22a2a5c4b4e70cdd3cd17190d0 retrieved. The earlier model imposed q and b independently; this one replaces splitters by reciprocal wave junctions and area from a static physical optimization. Latest Cathedral summary 3c486471 PASS for c8f179e is unrelated to this certificate. Full earlier conversations and auxiliary records not exhaustively retrieved. No change to prior work, manager board, old gates, registry, workflows or schedules.

## Derivation
Take a finite tree of uniform-material longitudinal elastic rods, with ideal scalar junctions: displacement/velocity continuous and axial force conserved in the scalar model. This corresponds to a scalar transmission network, not a claim about vector forces at angled real 3D joints. Leaves carry prescribed positive static loads F_l; each edge's load F_e is the sum of its descendant loads. Fixed lengths L_e and common Young modulus E, density rho. Choose cross-sectional areas to minimize static compliance energy plus a positive volume penalty: J=sum_e L_e[F_e^2/(2 E A_e)+lambda A_e]. lambda has dimensions energy/volume. Strict convexity, divergence at zero and infinity give the unique optimum A_e=F_e/sqrt(2 E lambda). The same areas result from a fixed-volume compliance minimization with its positive Lagrange multiplier. Normalizing by the root area cancels lambda and all absolute load units. The wave speed c=sqrt(E/rho) and longitudinal mechanical characteristic impedance Z_e=rho c A_e. Since F_parent=sum F_child, the optimized impedance exactly satisfies Z_parent=sum Z_child. This is a variationally generated impedance matching condition, not a fitted transmission fraction or an imposed matching equation.

More generally compare the surrogate cost L_e[C_m F_e^2 A_e^(-m)+lambda A_e], m>0, with C_m carrying appropriate dimensions. Stationarity gives A_e=(m C_m/lambda)^(1/(m+1)) F_e^(2/(m+1)). These are alternative constitutive/design costs, not all elastic rods; m=2 resembles a hydraulic resistance exponent, and m=.5 is a generic control. For an equal b-way load split the local velocity reflection coefficient at a semi-infinite junction is r=(1-b^(1-2/(m+1)))/(1+b^(1-2/(m+1))). For a nontrivial split, strict concavity/convexity shows m=1 is the unique member of this cost family that matches every junction. A power reflectance measurement is |r|^2. No dissipation or geometry dynamics in wave stage: rods are selected quasistatically then held fixed. Thus this is not yet a reciprocal moving material law.

At m=1 and matched terminal radiation ports, induction from leaves proves root reflection identically zero at every frequency, for any positive lengths and any branching load distribution. A matched uniform rod adds only a phase; the input impedance at a junction is the sum of its branch input impedances. The power arriving at each terminal equals its static load fraction of the root, independent of lengths. In the narrow-pulse limit there are no returns and each terminal sees exactly a delayed copy with the corresponding energy weight. On a finite tree the total outgoing pulse has finite support for compact input pulse, with maximum delay equal to maximum root-to-leaf length/c. In contrast, a deliberately mismatched tree can exhibit repeated reflections; the finite frequency test below does not certify a decay law for it.

The matched network therefore supplies a concrete example of material optimization selecting a scattering law, but not a relation between splitting and geometry growth: the area optimum is length-independent because both cost terms are extensive in L. Arbitrary delays remain independent inputs, while terminal weights are controlled by boundary loads. There is no constraint forcing q=1/b for the P-Z136 hierarchy. The model does not generate a prime spectrum or establish arithmetic transfer h or its decay.

Coherent receiver: with energy-normalized leaf waves, amplitudes are sqrt(f_l) exp(-s tau_l), where f_l=F_l/F_root, sum f_l=1, tau_l=path length/c. A separate ideal matched lossless combiner with first row sqrt(f_l) (complete to a unitary matrix) yields one receiver transfer C(s)=sum_l f_l exp(-s tau_l). This is a chosen measurement and no feedback from its outputs. For real frequency, the remaining output ports carry 1-|C(i omega)|^2. For equal two-terminal weights, C(i omega)=exp(-i omega mean(tau)) cos(omega Delta_tau/2), with null positions determined entirely by the path difference, while each leaf power and root reflection are unchanged. Equal path delays give pure delay and no nulls. Thus matching and conservation cannot select common-receiver spectral zeros or spacing even after a physical material law has fixed every impedance. Real positive s gives strictly positive C(s), and C is a finite exponential sum, not the signed arithmetic echo. No arithmetic tail estimate is paid.

## Executed experiment
Local Python/NumPy, 27 tree configurations (3 load profiles x 3 length profiles x 3 material costs), 1024 frequencies each = 27,648 full reciprocal scattering evaluations, each tree 126 rods, 64 matched terminal loads. Each m comparison uses identical f,L. Dimensionless c=1 and root Z=1, lengths measured in an arbitrary reference length, omega in c/reference length. Root reflection and terminal energy calculated independently by recursive input impedance and forward wave transfer. All assertions passed. Maximum conservation residual 3.1086244689504383e-15; maximum matched reflectance across 9 cases 8.348502964311504e-31 (all less than 1e-25), terminal weight error below 1e-12. Mismatched maximum reflectance ranged .0860111877 to .3599981489. Uniform loads/lengths m=.5 and m=2 yielded the same reflection power at sampled frequencies, not asserted generally; single equal bifurcation gives .01322806653 for either and zero for m=1. Additional 9 coherent receiver spectra (9,216 frequency evaluations): equal within-level lengths, whether uniform or power-law, give mean receiver power 1 to roundoff; random lengths at uniform/power/random load profiles give mean .0286203244/.2066724456/.04865239545 and minima .0000227493/.0022525775/.0000451295. Coherent observable derived analytically from matched transfer, not independently simulated combiner. No fitting or prime inputs; random seed and controls investigator-selected. No laboratory validation or independent CI.

Replay (executed in container):
~~~python
import numpy as np
rng=np.random.default_rng(137)
w=np.linspace(.03,12,1024)
D=6
def build(profile,lengths):
 f=[np.ones(1)]; L=[np.empty(0)]
 for j in range(1,D+1):
  n=len(f[-1]); a=np.full(n,.5) if profile=='uniform' else (1+np.arange(n)+j)**(-1.)/(1+(1+np.arange(n)+j)**(-1.)) if profile=='power' else rng.uniform(.15,.85,n)
  f.append((f[-1][:,None]*np.stack([a,1-a],axis=1)).ravel())
  if lengths=='uniform': l=np.ones(2*n)
  elif lengths=='power': l=np.full(2*n,(j+1)**1.5)
  else:l=rng.uniform(.25,2.,2*n)*1.4**j
  L.append(l)
 return f,L
def response(f,L,m):
 z=[x**(2/(m+1)) for x in f]; inp=[None]*(D+1); g=[None]*(D+1); loads=[None]*(D+1)
 for j in range(D,0,-1):
  Z=z[j][:,None]; load=np.broadcast_to(Z,(len(Z),len(w))) if j==D else inp[j+1].reshape(-1,2,len(w)).sum(axis=1)
  theta=L[j][:,None]*w; c=np.cos(theta);s=np.sin(theta)
  den=c+1j*s*load/Z;g[j]=1/den;inp[j]=(load*c+1j*Z*s)/den
 Y=inp[1].sum(axis=0); r=(1-Y)/(1+Y); v=(1+r)[None,:]
 for j in range(1,D+1):v=np.repeat(v,2,axis=0)*g[j]
 power=z[D][:,None]*abs(v)**2
 err=np.max(abs(abs(r)**2+power.sum(axis=0)-1))
 assert err<1e-10
 return r,power,err
maxerr=0
for p in ['uniform','power','random']:
 for l in ['uniform','power','random']:
  f,L=build(p,l)
  for m in [.5,1.,2.]:
   r,P,e=response(f,L,m);maxerr=max(maxerr,e);refl=abs(r)**2
   if m==1:
    path=np.zeros(1)
    for j in range(1,D+1):path=np.repeat(path,2)+L[j]
    coherent=np.sum(f[D][:,None]*np.exp(-1j*path[:,None]*w),axis=0)
    assert np.max(abs(coherent))<=1+1e-12
    print("coherent",p,l,"min/max/mean",np.min(abs(coherent)**2),np.max(abs(coherent)**2),np.mean(abs(coherent)**2))
    assert max(refl)<1e-25 and np.max(abs(P-f[D][:,None]))<1e-12
   else:assert max(refl)>1e-4
   print(p,l,m,'mean/max R',np.mean(refl),max(refl),'ledger',e)
print('max ledger',maxerr)
for b in [2,3,5,8]:
 for m in [.5,1,2]:
  ratio=b**(1-2/(m+1)); R=((1-ratio)/(1+ratio))**2
  print('single',b,m,R)
~~~

Laboratory discriminator: use scalar transmission lines or collinear scalar mechanical junction apparatus with calibrated characteristic impedances proportional to independently allocated static loads; measure complex root reflection and terminal energy with matched terminations, change one path delay at fixed impedance, then compare calibrated coherent combiner. Real rod junction vector geometry, transverse modes, prestress, frequency-dependent stiffness, loss, finite bandwidth and output reflections may invalidate ideal model. No new fundamental law or decisive broad falsification. This is a standard matching mechanism with a scoped variational implication, not a literature novelty claim.

RESUME HERE: static compliance fixes local impedance but not lengths, loads or a logarithmic spectral scale. Next distinct experiment: let a finite branching geometry optimize both area and lengths under independently specified spatial boundary constraints (e.g. minimum weighted Euclidean transport length after eliminating area), compare its generated path delays and coherent response with matched synthetic controls. Need a dynamical material law for stronger physical interpretation; do not infer arithmetic from a designed hierarchy. G1/P1 open. Manager audit requested; preserve all other lanes and schedules.