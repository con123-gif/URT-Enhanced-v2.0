# P-Z126 — 2026-12-07 — Autonomous cyclic-coordinate gyroscopic splitting of quaternionic mechanical modes

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped finite mechanical model. P1/G1 OPEN. Manager audit requested. Read root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 525ad66e through M133, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999 and CONE_ENERGY 66f5f61a. Native CI summary d9491a05 PASS at ed082d4 is unrelated to this calculation. Previous own P-Z125 exact file 64a25c72 at commit 6caa06ebf394dd79e32c859b8f4f78a7590c436b: reciprocal static quaternionic spring network protects fourfold frequencies and scalar local port, but not frequency positions. Board M125 treats magnetic center-of-mass clock; M133 spatial cascade. Searched main records for gyroscopic/quaternion/Routh/Kramers headings; no equivalent quaternionic splitting theorem identified, but auxiliary and full historical retrieval incomplete. No literature priority claim. No native Cathedral operators used or altered. This is a new independent mechanical model, not a new RH criterion.

## Exact result

Use P-Z125's independently specified real symmetric positive spring stiffness K on x in R^(4N), with positive scalar traps and reciprocal unit left-quaternion bond matrices. Write J_a for simultaneous right multiplication by the imaginary quaternion units, so K commutes with each J_a. Add one compact cyclic angle theta and a skew block-diagonal A, each block left multiplication by an arbitrary imaginary quaternion. A also commutes with every J_a. In dimensionless units (time omega_ref*t_phys, displacement x_phys/ell_ref, energy m ell_ref² omega_ref², I=I_phys/(m ell_ref²)), specify the autonomous Lagrangian

 L=|xdot|²/2 - x^T K x/2 + I/2 [theta_dot + x^T A xdot/2]², I>0.

A is a dimensionless connection in this normalization, not a claimed emergent electromagnetic field or a native physical constant. The kinetic metric is positive, global in x and periodic in theta. No imposed time-dependent coupling or external torque. Momentum p=I(theta_dot+x^T A xdot/2) is conserved by cyclicity. Routh elimination at p gives L_R=|xdot|²/2-x^T Kx/2+p x^T A xdot/2-p²/(2I). Euler-Lagrange: xddot=-Kx+p A xdot; theta_dot=p/I-x^T A xdot/2. Total conserved energy H=(|xdot|²+x^T Kx+p²/I)/2. Full equations are time reversal invariant under reversal of both velocities; the fixed nonzero momentum sector is not. Rotor coordinate speed can vary without changing p²/(2I); that term is the metric fiber energy, not I theta_dot²/2. There is no energy transfer into that constant term. Reciprocal energy exchange among the spring-network nodes remains possible and each on-site gyroscopic force does zero work. Thus P-Z125's local bond energy flux ledger remains exact, with the conserved fiber energy kept separately.

Put S=positive sqrt(K), y=(Sx,xdot). Then ydot=B_p y, B_p=[[0,S],[-S,pA]] real skew; energy of y is |y|²/2. B_p is invertible since S is. Positive frequencies are the positive eigenvalues of Hermitian i B_p, counted with multiplicity. B_p commutes with diag(J_a,J_a). In each complex eigenspace of iB_p, J_1 has eigenvalues ±i, and invertible J_2 interchanges these two subspaces by anticommutation. Thus frequency multiplicities are even, but not necessarily multiples of four. At p=0, sqrt(K) has fourfold multiplicities by P-Z125. A one-node counterexample K=k I4, A=g L(i) (k>0, g≠0) has two distinct positive frequencies sqrt(k+(pg/2)²)±pg/2, each twice for p≠0. This is exact for any nonzero pg; spatial quaternionic symmetry has not been broken. It is the fixed conserved momentum and the velocity-dependent coupling that remove the extra multiplicity. This excludes using static quaternionic symmetry alone to select fourfold physical temporal frequencies. No claim of generic exact double multiplicity for all networks; special A, p and K may retain higher multiplicity.

A robust residual invariant: det(B_p)=det(S)²=det K by swapping the two n-column blocks (n=4N) and using block triangularity; signs cancel. Hence product over all n positive frequencies omega_j, with multiplicity, equals sqrt(det K), independent of p and A. The total log frequency sum is fixed, not individual ratios or a logarithmic hierarchy. This gives a separate spectroscopic check from multiplicity. The positive frequencies of p and -p coincide since B_-p=-D B_p D, D=diag(I,-I), and real skew spectra are sign symmetric.

For local port P embedding node 0 and unit velocity kick with x(0)=0, exact Laplace displacement response for Re s>0 is G_p(s)=P^T(s² I-p s A+K)^(-1)P. It commutes with all local right-quaternion multiplications, so is left multiplication by a quaternion with complex coefficients. Its symmetric part is scalar I4; its skew part need not vanish. Also G_-p(s)=G_p(s)^T. Thus cross-polarization displacement is allowed without breaking quaternionic symmetry or energy conservation. At p=0 the P-Z125 scalar port is recovered. In a finite lossless oscillator network the impulse response is a finite trigonometric sum and not L² on [0,infty) unless identically zero; the local response has derivative I4 at zero. It cannot realize the arithmetic echo tail. No claim concerning arbitrary open or infinite systems. The unpaid arithmetic signed estimate is unchanged.

## Executed numerical certificate

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. N=3,5,9, flat/power/seeded random positive bond weights, matched bond weight sum and matched Frobenius norm of the three on-site A profiles. Fixed bond orientations and local axes across control profiles within each size. 27 positive-frequency eigensystems at p=-.8,0,+.8, 54 paired complex transfer solves (three frequencies for each of 18 nonzero-p cases), 18 full angle-speed Hamiltonian-equivalent Lagrange integrations and 18 independent energy-skew spectral propagations; 18 signed local flux quadratures. All assertions passed. Max static quartet spread (squared frequency) 1.4210854715202004e-14; max dynamic pair spread 1.1546319456101628e-14; min distinct pair gap in nonzero sectors .020239473179352707. Max log determinant discrepancy 3.552713678800501e-14, max total-energy absolute drift 2.8312019395571042e-11, momentum error 1.2730261289561895e-11, port identity discrepancy 2.2887833992611187e-16, independent trajectory discrepancy 4.494782324115931e-11, signed local integrated-flux discrepancy 7.991067807466834e-10. Across cases min peak cross-polarization displacement norm .3071764588095166, max rotor coordinate speed change .15055529007669366, min peak other-node kinetic energy divided by initial network energy .569078965053528 (not divided by total including fiber). One random seed, positive chosen trap and coupling profiles, imposed quaternionic structure and connection geometry, finite observation duration, finite lossless model. The two solvers share the exact model; no independent physical experiment, no new fundamental law, no fitted parameters, no arithmetic spectrum. The calculation shows that making a cyclic degree autonomous is insufficient to enforce fourfold temporal spectra.

Executed replay (same computation, diagnostic print lines condensed):
~~~python
import numpy as np
from scipy.linalg import eigh,eigvalsh
from scipy.integrate import solve_ivp,simpson
rng=np.random.default_rng(126)
def L(q):
 a,b,c,d=q;return np.array([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
def R(q):
 a,b,c,d=q;return np.array([[a,-b,-c,-d],[b,a,d,-c],[c,-d,a,b],[d,c,-b,a]])
max_pair=max_quad=max_prod=max_con=max_mom=max_port=max_ode=max_flux=0.;min_split=np.inf;min_cross=np.inf;max_spin=0;min_remote=1;runs=0
for N in [3,5,9]:
 n=4*N;E=np.eye(n);P=E[:,:4];e=P[:,0];I=1.3;edges=[(i,i+1) for i in range(N-1)]+[(0,N-1)]
 qs=rng.normal(size=(len(edges),4));qs/=np.linalg.norm(qs,axis=1)[:,None]
 axes=rng.normal(size=(N,3));axes/=np.linalg.norm(axes,axis=1)[:,None]
 for kind in ['flat','power','random']:
  w={'flat':np.ones(len(edges)),'power':(1+np.arange(len(edges)))**(-.7),'random':rng.uniform(.3,1.7,len(edges))}[kind];w*=len(w)/w.sum()
  K=np.diag(np.repeat(1+np.arange(N)/N,4));A=np.zeros((n,n));terms=[]
  for (i,j),k,q in zip(edges,w,qs):
   U=L(q);D=E[4*i:4*i+4]-U@E[4*j:4*j+4];K+=k*D.T@D;terms.append((i,j,k,U))
  strength={'flat':np.ones(N),'power':(1+np.arange(N))**(-.5),'random':rng.uniform(.3,1.7,N)}[kind];strength*=np.sqrt(N/(strength@strength))
  for i,(a,g) in enumerate(zip(axes,strength)):A[4*i:4*i+4,4*i:4*i+4]=g*L(np.r_[0,a])
  for q in np.eye(4)[1:]:
   J=np.kron(np.eye(N),R(q));assert np.max(abs(K@J-J@K))<1e-12 and np.max(abs(A@J-J@A))<1e-12
  assert np.max(abs(A+A.T))<1e-14
  lam,V=eigh(K);S=(V*np.sqrt(lam))@V.T;quad=np.max(np.ptp(lam.reshape(-1,4),axis=1));max_quad=max(max_quad,quad)
  for ell in [-.8,0,.8]:
   B=np.block([[np.zeros_like(K),S],[-S,ell*A]])
   f=eigvalsh(1j*B)[n:];assert f.min()>0
   max_pair=max(max_pair,np.max(np.ptp(f.reshape(-1,2),axis=1)));prod=abs(2*np.log(f).sum()-np.linalg.slogdet(K)[1]);max_prod=max(max_prod,prod)
   assert np.max(np.ptp(f.reshape(-1,2),axis=1))<1e-10 and prod<1e-10
   if ell==0:assert np.max(abs(f-np.sqrt(lam)))<1e-10;continue
   split=np.min(np.diff(f.reshape(-1,2).mean(axis=1)));min_split=min(min_split,split);assert split>1e-6
   for s in [.2+.5j,1+2j,.5+3j]:
    G=P.T@np.linalg.solve(s*s*E-ell*s*A+K,P);Gm=P.T@np.linalg.solve(s*s*E+ell*s*A+K,P)
    sym=(G+G.T)/2;err=max(np.max(abs(Gm-G.T)),np.max(abs(sym-np.trace(sym)/4*np.eye(4))));max_port=max(max_port,err);assert err<1e-10
   t=np.linspace(0,20,2001)
   def rhs(t,z):
    x=z[:n];v=z[n:2*n];om=z[-1];p=I*(om+.5*x@A@v);acc=-K@x+p*A@v
    return np.r_[v,acc,om,-.5*x@A@acc]
   init=np.r_[np.zeros(n),e,0.,ell/I];sol=solve_ivp(rhs,(0,20),init,t_eval=t,rtol=2e-11,atol=2e-13,method='DOP853');assert sol.success
   x,v=sol.y[:n],sol.y[n:2*n];om=sol.y[-1];p=I*(om+.5*np.sum(x*(A@v),axis=0));en=.5*(np.sum(v*v,axis=0)+np.sum(x*(K@x),axis=0)+p*p/I)
   con=np.max(abs(en-en[0]));mom=np.max(abs(p-ell));max_con=max(max_con,con);max_mom=max(max_mom,mom);assert con<1e-8 and mom<1e-8
   b,Q=eigh(1j*B);y=(Q@((Q.conj().T@np.r_[np.zeros(n),e])[:,None]*np.exp(-1j*b[:,None]*t))).real
   err=max(np.max(abs(S@x-y[:n])),np.max(abs(v-y[n:])));max_ode=max(max_ode,err);assert err<1e-8
   loc=.5*(np.sum(v[:4]**2,axis=0)+np.sum(x[:4]**2,axis=0));flux=np.zeros(t.size)
   for i,j,k,U in terms:
    if i!=0:continue
    d=x[:4]-U@x[4*j:4*j+4];loc+=k*np.sum(d*d,axis=0)/4;flux-=k*np.sum(d*(v[:4]+U@v[4*j:4*j+4]),axis=0)/2
   err=abs(loc[-1]-loc[0]-simpson(flux,x=t));max_flux=max(max_flux,err);assert err<1e-7
   cross=np.max(np.linalg.norm(x[1:4],axis=0));min_cross=min(min_cross,cross);assert cross>.01
   spin=np.max(abs(om-ell/I));max_spin=max(max_spin,spin)
   remote=np.max(np.sum(v[4:]**2,axis=0));min_remote=min(min_remote,remote)
   runs+=1
  print(N,kind,'range',f[0],f[-1],'min double gap',split,'cross',cross,'spin',spin,'remote',remote)
print('runs',runs,'quartet',max_quad,'pair',max_pair,'min split',min_split,'product log err',max_prod,'energy',max_con,'momentum',max_mom,'port',max_port,'ode',max_ode,'flux',max_flux,'min cross',min_cross,'max rotor speed change',max_spin,'min remote',min_remote)
~~~

Physical falsification protocol: construct or independently identify a passive positive kinetic metric with the stated cyclic connection and calibrated spring network, prepare zero and equal/opposite nonzero conserved fiber momenta, independently measure K and A, record local impulse response and remote energy transfer. Verify that splitting into pairs and polarization conversion occur without change of spring matrices, that reversing the fiber momentum reverses the off-diagonal transfer, and that the measured product of all positive modal frequencies stays fixed (compare sum log dimensionless frequencies, not an arbitrary log of dimensioned units). A complete mode count is necessary; port-dark modes must be measured separately. Compare flat/power/random weights and zero fiber momentum; the model uses different total initial energy for zero vs nonzero p, while +p/-p controls have equal total energy and identical network kick. Damping, finite drive duration, transducer errors, and departures from the imposed metric may spoil predictions. No claim a laboratory realization of this full metric exists. The connection is specified, not derived from microscopic matter. This model provides a scoped counterexample to protection of fourfold frequencies by static symmetry, not decisive falsification of the broad RH physical hypothesis.

RESUME HERE: P1/G1 OPEN. Manager audit requested for Routh sign, double-multiplicity proof, determinant invariant, local port transpose, and energy ledger. Retire quaternionic static degeneracy as direct arithmetic generator; it does not fix spectral positions even before autonomous gyroscopic splitting. A future distinct physical test should derive actual open receiver spectral density from geometry and test energy leakage under perturbations, not impose a zeta response or revisit routine degeneracy scans. Check peer overlap first. No user notification under latest directive. Previous research, schedules and protected files unchanged.
