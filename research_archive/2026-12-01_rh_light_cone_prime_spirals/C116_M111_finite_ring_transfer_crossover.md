# C116 — independent M111 finite-ring transfer and contact crossover certificate
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped harmonic model); P1/G1 OPEN. Manager handoff; no routine notification.

Preflight: AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd opening sections inspected. BOARD c1f23b84616f8b4ea8fbd5ce0e33a1060db5a989, latest M111 explicitly assigns exact two-branch transfer and matched finite-N limit, no trajectory sweep. C115 8c5cf554f319c173c69c92b1418b5ed7bbeed8b0 preserved. Latest unrelated Cathedral orchestrator summary 115cce3d reports PASS at 4083be7, not a replay of this note. Earlier work: M111 continuum contact exponents 2,1,1/2 and signed cross-work; C115 static equilibrium spectral moments. Here independently diagonalize the local two-branch Hamiltonian and quantify joint finite-size/weak-coupling crossover, not duplicate trajectories. Full older archives not independently replayed.

Physical hypothesis: observed fractional weak-coupling energy transfer is a scale-invariant material property, insensitive to discrete momentum sampling. Test against offset, transverse and tangent contact, and different prepared broadband weight profiles. Model precisely M111: two periodic unit-mass harmonic chains, positive onsite and nearest-neighbor springs, local g(x-y)^2/2; modal stiffness K=[[A,-g],[-g,B]], A=1+4sin²(k/2)+g, B=b+4c sin²(k/2)+g. No prime, RH, golden or zeta inputs. Frequencies and g nondimensionalized with mass and first onsite clock; g has frequency-squared units in dimensional form. Start with velocity in donor only, zero displacement, normalized even modal weights. Total energy conserved by autonomous Hamiltonian. Observable dressed receiver energy EB=(vy²+B y²)/2, not separately conserved; dEB/dt=g x vy, cross energy kept separately. No thermodynamic dissipation assumed.

Independent proof: if U diagonalizes K with positive distinct eigenvalues lambda_j, receiver displacement due to initial donor velocity v is v sum_j U_yj U_xj sin(sqrt(lambda_j)t)/sqrt(lambda_j). Long-time averaging cross terms vanishes for g>0, and normalized receiver energy is f(k)=sum_j (U_yj U_xj)^2(1+B/lambda_j)/2. The squared eigenvector products are both g²/D², D²=(A-B)²+4g², from the off-diagonal elements of spectral projectors. sum 1/lambda_j=(A+B)/(AB-g²). This gives exactly M111's f. Degeneracies between separate k are irrelevant because energy is diagonal in k. At matched mode A=B, f=1/2+g²/[4(A²-g²)], not identically 1/2 at finite g. At fixed N, as g tends to zero after long-time averaging, F_N=sum w_k f -> half the normalized weight on exactly matched modes. Unmatched modes have F_N=O(g²). Transverse case b=2,c=1/2 has roots pi/2,3pi/2, hence matches only for N divisible by four; tangent b=1,c=1/2 matches k=0 for every N; offset b=2,c=1 has none. Exact g=0 gives zero receiver energy regardless of matches; limits in time and coupling fail to commute.

New scoped discriminator: take joint finite-size and weak-coupling limits, with smooth strictly positive even periodic unnormalized weight w(k) and mean wbar=(1/2pi) integral w. Ring k=2pi j/N. For transverse contact g=alpha/N, along residue N mod 4=m, r=m/4,
N F_N -> [w(pi/2)/wbar] alpha sinh(2alpha)/(cosh(2alpha)-cos(2pi r)).
Proof: local detuning about either root is +/- (2pi/N)(j-r)+O(((j-r)/N)^3); the bracket in f tends to 2. Each root contributes half sum over all integer j of [1+(pi(j-r)/alpha)^2]^-1, with the two root shifts opposite modulo integer; w(3pi/2)=w(pi/2). Normalize the Riemann sum of w by N. For fixed disjoint small neighborhoods, detuning bounded below by constant times distance, so summands dominated by C/(1+|j-r|²), summable independently of N. Outside neighborhoods, N F_N=O(Ng²) ->0. Summing the Lorentzian lattice by Fourier series (Fourier coefficients alpha exp(-2alpha |n|), obtained by integration of the Lorentzian on the real line) gives the stated hyperbolic expression. No fit.

Tangent case g=(alpha/N)^2:
N F_N -> [w(0)/(2 wbar)] sum_(j in Z) [1+(pi j/alpha)^4]^-1.
Proof: detuning=2sin²(k/2)~k²/2, so delta/(2g) -> pi²j²/alpha². Wrap indices around the single root; domination by C/(1+j^4) follows from sin(k/2)>=|k|/pi for |k|<=pi. Normalization as above. No extra second root at 2pi. For alpha large the sum is asymptotic to alpha/sqrt(2) by Riemann integration, giving M111 continuum sqrt(g) prefactor for flat weight. For alpha small only the j=0 term survives. Transverse formula approaches alpha for large alpha (flat weight), but small alpha gives 1 for r=0, O(alpha²) otherwise. Tangent finite ring crossover requires N sqrt(g) large rather than Ng large. These are precise finite-size resolution tests; an apparently persistent transfer fraction can be just a commensurate mode, not a robust continuum mechanism. At fixed N and positive matched g, observing the long-time result requires resolving the eigenfrequency splitting O(g); these calculations use the infinite-time average, not an actual finite-window spectrum.

Executed in local Python NumPy: 207 independent batched symmetric 2x2 eigensystem evaluations (135 joint crossover cases; 72 fixed-N cases), including flat, generic power-law in uncoupled dispersion and seeded random smooth cosine weight controls. N=128,512,2048 plus residues for crossover, alpha=.2,1,4; fixed N=63,64,65,66 and g=1e-5,1e-6. Maximum modal absolute disagreement with analytic formula 9.084955010507656e-13. Maximum relative crossover errors for successive N: transverse .04582564811969636,.012293778439832481,.003127724387400166; tangent .00516852166168047,.0003500768941273602,.000022317923649635173. Maximum matched-limit relative discrepancy at g=1e-6: 4.2196017835394173e-7. Unmatched empirical slopes 1.999999625966693 to 1.999999929717687. All programmed assertions passed. Flat transverse crossover N F_N at alpha=.2: 1.0132979126878956, .075989792451045, .0394750640449808, .07598979245104498 for residues 0,1,2,3. Flat tangent crossover values at alpha=.2,1,4: .5000177775068825,.5110063622129934,1.4164048556161937. Thus at alpha=.2 the transverse matched residue has about 25.7 times the transfer of residue 2 in the joint limit, despite identical local material coefficients. Numerical tangent series uses |j|<=20000; omitted terms bounded by (alpha/pi)^4/(3*20000^3) after the half factor, times w(0)/wbar. No trajectory sweep, by assignment; exact time-averaged observable, not a simulated time evolution. Numerical eigensystem checks are floating point, not interval certificates.

Manager handoff: ACCEPT scoped M111 formula and finite-N limit. For future dynamical detuning tests separately monitor commensurability and finite observation time, and compare gN (transverse) or sqrt(g)N (tangent), rather than declaring a universal transfer exponent. Random controls are weight profiles, not disorder in Hamiltonian. Parameters, sample sizes, smooth random seed and boundary conditions investigator-selected. No nonlinear, continuum laboratory, or CI validation; no arithmetic spectrum, no independently generated logarithmic hierarchy, no fundamental discovery or broad falsification of RH physical-law hypothesis. Earlier evidence and schedules unchanged. No user-facing notification.

Replay (executed):
```python
import numpy as np
rng=np.random.default_rng(116); a=rng.uniform(-.15,.15,4)
def weight(k,j):
 if j=='flat':return np.ones_like(k)
 if j=='power':return 1/(1+4*np.sin(k/2)**2)
 return 1+sum(a[i]*np.cos((i+1)*k) for i in range(4))
def run(N,g,case,j):
 k=2*np.pi*np.arange(N)/N; z=np.sin(k/2)**2
 A=1+4*z+g; B={'offset':2+4*z,'cross':2+2*z,'tangent':1+2*z}[case]+g
 K=np.zeros((N,2,2));K[:,0,0]=A;K[:,1,1]=B;K[:,0,1]=K[:,1,0]=-g
 l,U=np.linalg.eigh(K); assert np.min(l)>0
 f=np.sum((U[:,0,:]*U[:,1,:])**2*(1+B[:,None]/l)/2,axis=1)
 delta={'offset':-np.ones_like(k),'cross':-np.cos(k),'tangent':2*z}[case]
 ref=g*g/(delta**2+4*g*g)*(1+B*(A+B)/(2*(A*B-g*g)))
 w=weight(k,j);w/=w.sum()
 return w@f,np.max(abs(f-ref)), w
def limit(alpha,case,j,r):
 mean={'flat':1.,'power':1/np.sqrt(5),'random':1.}[j]
 if case=='cross':return weight(np.pi/2,j)/mean*alpha*np.sinh(2*alpha)/(np.cosh(2*alpha)-np.cos(2*np.pi*r))
 n=np.arange(-20000,20001,dtype=float)
 return weight(0.,j)/mean*.5*np.sum(1/(1+(np.pi*n/alpha)**4))
err=0; errors={}; slopes=[]; matched=[]
for case in ['cross','tangent']:
 for j in ['flat','power','random']:
  for alpha in [.2,1.,4.]:
   for r in ([0,1,2,3] if case=='cross' else [0]):
    dif=[]
    for N0 in [128,512,2048]:
     N=N0+r;g=alpha/N if case=='cross' else (alpha/N)**2
     F,e,w=run(N,g,case,j);err=max(err,e)
     L=limit(alpha,case,j,r/4);dif.append(abs(N*F/L-1))
    errors[case,j,alpha,r]=dif
    assert dif[-1]<.012
for N in [63,64,65,66]:
 for case in ['offset','cross','tangent']:
  for j in ['flat','power','random']:
   f1,e,w=run(N,1e-5,case,j);f2,e2,w=run(N,1e-6,case,j);err=max(err,e,e2)
   m=0 if case=='offset' else w[0]/2 if case=='tangent' else (w[N//4]+w[3*N//4])/2 if N%4==0 else 0
   if m: assert abs(f2/m-1)<1e-6;matched.append(abs(f2/m-1))
   else:
    slope=np.log10(f1/f2);slopes.append(slope);assert abs(slope-2)<.0001
print('eigen max abs',err,'cases',len(errors)*3+72)
for case in ['cross','tangent']:
 print(case,'max relative crossover errors',[max(v[i] for k,v in errors.items() if k[0]==case) for i in range(3)])
print('matched max relative',max(matched),'unmatched slopes',min(slopes),max(slopes))
for r in range(4):print('cross flat alpha=.2, r',r,limit(.2,'cross','flat',r/4))
for alpha in [.2,1.,4.]:print('tangent flat',alpha,limit(alpha,'tangent','flat',0))
assert err<1e-6
print('ALL CHECKS PASSED')
```

RESUME HERE: Await fresh manager board; independently certify moving-detuning energy/work only if assigned and distinct from manager trajectories. No new criterion, schedule change or old archive modification.
