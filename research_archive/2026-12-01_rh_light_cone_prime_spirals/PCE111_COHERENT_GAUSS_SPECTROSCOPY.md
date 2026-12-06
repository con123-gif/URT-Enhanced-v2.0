# PCE111 — conservative quantum charge motion: soft electrostatic energies vs coherent spectroscopy
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for restricted-model identities and local finite numerical certificate; P1/G1 OPEN. Manager audit requested. AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 7c1d12ad (M115), CONE_ENERGY 66f5f61a and PCE109 read. PCE110 candidate filename PCE110_CONSERVATIVE_CHARGE_DYNAMICS.md returned 404; no assertion that all possible PCE110 files or historic conversations are absent. Latest preflight CI summary 145b1c7c, 2026-12-06T13:57:57Z PASS at 195d228, not this calculation. PCE107/108 ordering/thermal energies and PCE109 bath susceptibility are antecedents. No change to protected gates, schedules, shared queue or previous files. This is an independently chosen model, not a native Cathedral operator.

## Model and exact physical discriminator
Use PCE109 fixed fractional Gauss sector, hard-core charge ring, coprime p,N, rho=p/N bounded away from 0 and 1, e_j-e_(j-1)=b_j-rho. Dimensionless potential D=sum e_j²/2 minus its ground value. F=sum e_j/sqrt(N). Replace thermal jumps by coherent Hermitian local hopping: H=D-sum_j J_j(A_j+A_j†), where A_j increments e_j by one if Gauss hard-core constraints permit. Energy unit U0, physical Hamiltonian U0 H, time unit hbar/U0; dimensionless J_j is hopping energy/U0. Isolated dynamics i dψ/dt=Hψ preserves norm, charge and energy. For a weak externally imposed dimensionless field h coupled as -hF, zero-temperature retarded response has positive frequency spectral weights w_a=|<a|F|0>|², gaps Δ_a=E_a-E_0, susceptibility χ(z)=sum_a 2Δ_a w_a/(Δ_a²-z²), Im z>0. Static χ=2 sum w_a/Δ_a. Absorbed spectral weight for positive frequency is π sum w_a δ(ω-Δ_a). No bath, no relaxation rates, no primes in equations. Exact sum rule sum Δ_a w_a=<0|[F,[H,F]]|0>/2; in finite Gauss basis the double commutator entries equal -(F_i-F_j)²H_ij, so this first moment is directly tied to the hopping expectation, not the electrostatic potential. Variance=sum w_a. A physical generalized oscillator coordinate q with coupling -gqF (g energy) would acquire a self-energy g²χ/U0 in its linear response; that interpretation is weak linear response only, not a nonlinear coupled simulation.

Restrict as PCE109 to independent flippable soft links |g_j|>1/2-r, r=min(rho,1-rho)/3, g_j ground electric fields. Their electrostatic costs d_j=1/2-|g_j|. They are nonadjacent and any subset of preferred flips is allowed; reflecting projection removes all other hops. Each independent two-level Hamiltonian has detuning d_j and tunneling -J_j, so Δ_j=sqrt(d_j²+4J_j²); w_j=J_j²/(NΔ_j²) since local flux difference magnitude is 1/sqrt(N). Thus the soft electrostatic costs can approach zero with N, while uniform J>0 produces a strict coherent absorption gap 2J. For uniform J and coprime fillings the d_j empirical density per site is 2 on (0,r), hence at fixed J>0 and N→∞,
χ(0)=4J² integral_0^r (d²+4J²)^(-3/2) dd=r/sqrt(r²+4J²).
In terms of scaled gap x=Δ/(2J), the *static susceptibility weight* cumulative (not ordinary mode count or raw absorption) up to x is sqrt(1-x^(-2)) for 1≤x≤sqrt(1+(r/2J)²); zero below 1, constant above endpoint. This follows by integrating to d=2J sqrt(x²-1). In particular it is not uniform in logarithmic frequency: for x=2 the weight is sqrt(3)/2, tending to 86.6% of total as J→0 after N→∞. Uniform J gives an inverse-square-root spectral edge, not logarithmic mode hierarchy. At fixed finite N with unique unperturbed ground, J→0 first gives χ→0; reversing limits gives χ→1. No claim about full interacting ring thermodynamic gap: collective excitations may lie below 2J, and the executed small-ring full truncation actually exhibits such a case below. This is a scoped counterexample to the proposition that conservative soft electrostatic energies alone enforce soft coherent absorption or logarithmic spectral hierarchy.

Physical test: prepare cold charge ring with independently calibrated coherent local hopping J and electrostatic U0; couple a weak AC flux field and measure absorption spectrum and quasistatic susceptibility. Compare blocked nonsoft transitions versus unrestricted motion, and uniform versus spatial power-profile/shuffled J. Prediction in projected system: onset physical angular frequency 2JU0/hbar, susceptibility weight cumulative above; varying J shifts the onset. Confirm projection experimentally rather than assuming it. This tests ordinary coherent avoided crossings, not a uniquely arithmetic law.

## Executed receipts
Local container OPENBLAS_NUM_THREADS=1 python /tmp/pce111.py, exit 0; separate cumulative check also exit 0. 24 truncated full-ring eigensystems (4 fillings, 3 hopping energies, 2 electrostatic cutoffs), 54 restricted spectral evaluations (6 large coprime rings, 3 hopping energies, 3 spatial controls), 18 independent continuum quadratures, 5 cumulative weight checks. A second run repeated three full eigensystems. Hermiticity, positive excitation gaps, double commutator moment and variance identity asserted. Maximum restricted static continuum absolute discrepancy 0.0002354211998404354; maximum finite cutoff discrepancy over static, moment, first gap 0.0002327609973304945 (not rigorous truncation enclosure). N=13,p=4,J=.04,cut=2: full gap .07978014150023416 < 2J=.08, total raw subthreshold weight .02001188502530719 using stricter cutoff .999*2J; restricted gap .0810207723301928. At cut=1.2: full gap .07978082460028935 and weight .020007655742607638. Finite numerical observation, not a proof of thermodynamic subgap weight. N=10946,p=4181,J=.002: cumulative at x=1.05,1.25,2,4,8 respectively .304571916,.601899992,.866494494,.968219079,.992155633; max discrepancy .00189999172931643. Uniform/power/shuffled J at N=1597,p=610,Jbase=.002: first gaps .004001361,.002569047,.002131242 respectively; same electrostatic inputs. Controls do not match full quantum ground distributions, unlike PCE109 kinetic controls; they are tests of kinetic Hamiltonian dependence. Investigator chose model, flux sector, projection, cutoffs, parameters, size, seeds, tolerances without fitting. No laboratory validation, nonlinear coupled oscillator experiment, rigorous unrestricted continuum extrapolation, independent audit or fresh CI verification. Conventional avoided crossing physics; no new fundamental arithmetic discovery.

## Replay (executed)
~~~python
import numpy as np
from scipy.linalg import eigh
from itertools import combinations
from scipy.integrate import quad
def ground(n,p):
 return ((-3*np.arange(n,dtype=np.int64)*p+1+3*n//2)%(3*n)-3*n//2)/(3*n)
def full(n,p,J,cut):
 g=ground(n,p); b0=np.rint(g-np.roll(g,1)+p/n).astype(int)
 states=[];D=[]
 for occ in combinations(range(n),p):
  b=np.zeros(n,dtype=int);b[list(occ)]=1
  m=np.cumsum(b-b0);m-=int(np.rint(np.mean(g+m)))
  for s in [-1,0,1]:
   a=m+s;en=np.dot(a,a)/2+g@a
   if en<=cut+1e-12:states.append(tuple(a));D.append(en)
 idx={a:i for i,a in enumerate(states)};A=np.array(states);F=(A+g).sum(axis=1)/np.sqrt(n);H=np.diag(D);N=len(A)
 for i,m in enumerate(A):
  for j in range(n):
   for s in [-1,1]:
    a=m.copy();a[j]+=s;k=idx.get(tuple(a))
    if k is not None:H[i,k]=-J[j]
 assert np.max(abs(H-H.T))==0
 E,V=eigh(H);v=V[:,0];gap=E[1:]-E[0];w=(V[:,1:].T@(F*v))**2
 assert gap.min()>0
 mom=gap@w;moment2=-.5*v@((F[:,None]-F[None,:])**2*H)@v
 assert abs(mom-moment2)<1e-11
 assert abs(w.sum()-(v*v)@(F*F)+((v*v)@F)**2)<1e-11
 chi=2*np.sum(w/gap);return N,chi,mom,gap[0],np.sum(w[gap<2*min(J)*.999])
def soft(n,p,J):
 g=ground(n,p);d=.5-abs(g);r=min(p/n,1-p/n)/3;mask=d<r;d=d[mask];j=J[mask];gap=np.hypot(d,2*j);w=j*j/(n*gap**2)
 assert not np.any(mask&np.roll(mask,1))
 chi=2*np.sum(w/gap);m=gap@w;assert abs(m-np.sum(j*j/gap)/n)<1e-14
 return chi,m,gap.min(),r
if __name__=='__main__':
 maxerr=0;maxcut=0
 for n,p in [(8,3),(11,4),(13,5),(13,4)]:
  for j in [.002,.01,.04]:
   J=np.full(n,j);a=full(n,p,J,1.2);b=full(n,p,J,2.0);s=soft(n,p,J)
   err=max(abs(a[1]-b[1]),abs(a[2]-b[2]),abs(a[3]-b[3]));maxcut=max(maxcut,err)
   print('full',n,p,j,a,b,'soft',s,'cuterr',err)
 for n,p in [(1597,610),(1597,667),(2584,987),(2584,1001),(10946,4181),(10946,4427)]:
  if np.gcd(n,p)!=1:continue
  for j in [.002,.01,.04]:
   J=np.full(n,j);a=soft(n,p,J);r=a[3];exact=r/np.hypot(r,2*j);err=abs(a[0]-exact);maxerr=max(err,maxerr);assert err<.018
   integ=quad(lambda d:4*j*j/(d*d+4*j*j)**1.5,0,r,epsabs=1e-12)[0];assert abs(integ-exact)<1e-11
   assert a[2]>=2*j
   rate=j*(.5+(np.arange(n)+.5)/n);b=soft(n,p,rate);c=soft(n,p,np.random.default_rng(n+p).permutation(rate));print('soft',n,p,j,a,'exact',exact,'err',err,'power',b,'shuffle',c)
 print('max continuum discrepancy',maxerr,'max cutoff discrepancy',maxcut)
 for j in [.002,.01,.04]:print(j,full(13,4,np.full(13,j),2.0))
 n,p=10946,4181;g=ground(n,p);d=.5-abs(g);r=min(p/n,1-p/n)/3;d=d[d<r];j=.002;gap=np.hypot(d,2*j);w=2*j*j/(n*gap**3)
 for x in [1.05,1.25,2.,4.,8.]:
  observed=w[gap<=2*j*x].sum();expect=np.sqrt(1-x**-2);print(x,observed,expect,abs(observed-expect));assert abs(observed-expect)<.01
~~~

RESUME HERE: manager audit requested. Do not treat projected two-level gap as universal; full finite subgap observation suggests interaction-induced collective branch. Next derive a controlled perturbative correction from eliminated hard-charge moves (or investigate manager's distinct rotor-inertia assignment if updated), compare the sign and observable oscillator strength rather than generic gap sweeps. No RH-specific discovery, no notification warranted.
