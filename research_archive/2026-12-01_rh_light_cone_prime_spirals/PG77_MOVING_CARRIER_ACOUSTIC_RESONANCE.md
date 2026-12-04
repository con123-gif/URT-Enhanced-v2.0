# P-G77 — Finite-speed reciprocal acoustic channel: moving-carrier resonance, not arithmetic selection

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact linear instability theorem and conservation identity in specified phenomenological model. Numerical linearized initial-value certificate executed locally. P1/G1 OPEN. No notification: ordinary scoped physical mechanism, not a fundamental discovery.

Continuity: root AGENTS, research state, latest log, protocol and continuity excerpts read; BOARD M77 and PRIME_GEOMETRY main tail inspected; PG71_LOCAL_STRAIN_POLARIZATION_INSTABILITY.md (stationary two-polarization mode), PG76_RECIPROCAL_RESONANCE_TRACTION.md blob 1f1e11a2ffa3a930cac81a4d2b79f585b90369e6 (global shape backaction), PG75 blob 1951f6ea3eae14bf39e3636db4a3aa506c529552. Recovered prior conversation excerpts PG54/55 on externally prepared supersonic source cancellation and saddle, not complete transcripts or raw certificates; this run replaces imposed moving sources with homogeneous propagating carrier and independently dynamical elastic displacement. AS80/81 reported multiplicative spectral degeneracy and its splitting, not independently rerun. No duplication of PG71 stationary polarization threshold. Manager M77 requests mixed homogeneous traction/open channel; present periodic acoustic branch is a finite-speed local closed-system channel, not an outgoing boundary problem. No old files, gates, workflows, schedules or competing lane edits. Ordinary counterflow instability background: Ishino et al., https://doi.org/10.1103/PhysRevA.83.063602 ; distinct system, no priority claim.

## Exact physical model

On periodic material coordinate x, a complex wave envelope psi, real elastic displacement u, strain e=u_x, mean strain zero. Set wave action units with hbar=1; t, x independently nondimensionalized. Hamiltonian per unit length (integrals or means):
H = integral [psi* epsilon(-i d_x) psi + g |psi|^4/2 + lambda e |psi|^2 + rho u_t^2/2 + rho c^2 e^2/2] dx.
epsilon(k)=D k^p, D>0, p=2 or 4, g,rho,c>0. In dimensional form epsilon has units frequency, D length^p/time, physical wave energy density has action density times epsilon; g and lambda convert density and strain to frequency in consistent chosen action units. rho mass/length, c length/time; restoring modulus rho c^2 in same energy density units. No arithmetic labels or fitted constants. Elastic equation finite-speed wave principal part, envelope dispersive (not relativistically causal). Equations i psi_t=epsilon(-i d_x)psi+(g|psi|^2+lambda e)psi, rho u_tt=rho c^2 u_xx+lambda (|psi|^2)_x. Both forces from one action. H, Q=integral |psi|^2 and P=integral [Im(psi*psi_x)-rho u_t u_x] conserved for smooth periodic solutions by time, phase and space translation. No imposed external drive after preparing plane wave psi=sqrt(n) exp(i k x-i(epsilon(k)+gn)t), e=0.

For q>0, write perturbation of rotating carrier as X+iY, Fourier coefficients x,y, strain coefficient e and derivative w. Define d=[epsilon(k+q)+epsilon(k-q)]/2-epsilon(k)>0, V=[epsilon(k+q)-epsilon(k-q)]/(2q), b^2=d(d+2gn)/q^2>0. Exact linear ODE:
xdot=-iqV x+d y;
ydot=-(d+2gn)x-iqV y-lambda sqrt(n)e;
edot=w;
wdot=-c^2 q^2 e-2lambda sqrt(n) q^2 x/rho.
For frequency omega=q s this yields
[(s-V)^2-b^2](s^2-c^2)=a, a=2 d n lambda^2/(rho q^2).
This is reciprocal dynamic strain, not a prescribed instantaneous detuning. The Hermitian form G used in code is conserved since M*G+GM=0 (direct multiplication), equivalently second-order rotating-frame energy per Fourier pair up to normalization; indefinite G permits growth without total energy creation. At zero flow V=0, sufficient g>lambda^2/(rho c^2) makes the full static energy minimum at uniform carrier (complete square in e and density at fixed Q; p even positive). At arbitrary flow no global energy-minimum claim.

Exact opposite-branch crossing: V=c+b, lambda != 0. Quartic becomes
(s-c)^2(s+c)(s-c-2b)=a>0.
For -c<=s<=c+2b LHS<=0. On s<-c it strictly decreases from infinity to zero (all positive factors when written in distances to roots); on s>c+2b it strictly increases from zero to infinity. Hence precisely two real roots and a nonreal conjugate pair for EVERY nonzero lambda at this crossing, so exponential growth of a freely evolving Fourier sideband, not just driven radiation or negative-energy kinematics. Weak coupling gives s=c +/- i sqrt(a/(4bc))+O(a), growth rate gamma=q sqrt(a/(4bc))+O(q a), for fixed positive b,c. Other crossings need not destabilize. For p=2, V=2Dk, b=sqrt(D^2 q^2+2Dgn). Thus the continuous resonance wavenumber q*=sqrt((2Dk-c)^2-2Dgn)/D when 2Dk>c+sqrt(2Dgn); finite ring requires allowed q=2pi j/L. Changing L and carrier k changes the integer label at fixed physical q*. For p=4 both V and b change with q. Neither condition contains prime factorization, and no logarithmic hierarchy or critical half-line is generated. The crossing is an independently measurable physical dispersion condition, deliberately prepared in the numerical test, not spontaneous calibration or prediction of its occurrence in an unspecified material.

## Executed certificate

Local Python/NumPy/SciPy. Eight seeded independently randomized parameter sets, six quadratic and two fourth-power dispersions; five controls each (crossing, 50% larger sound speed, uncoupled, stationary carrier, 100x weaker coupling). 80 RK4 integrations (1024 and 2048 steps each, 40 rows). Independent polynomial roots and matrix exponential compared; seeded broadband vector in the selected linear sideband (not broadband spatial nonlinear field). All programmed assertions passed. Strong-coupling crossing growth rates .0336487360,.0474112338,.0853632698,.0236813778,.0546598465,.0727245706,.0464865431,.0477493618 in chosen time units. All sampled detuned, rest and uncoupled growth rates <=5.33e-15. Max polynomial-to-matrix root discrepancy 1.186429443578163e-7 (repeated roots in controls ill-conditioned); G identity relative residual 8.524197090787942e-17; fine initial-value solution relative error vs expm 6.313745054957042e-9; max growth measurement absolute discrepancy 6.253615656323628e-11; normalized quadratic energy drift 1.6163371593433482e-10 (normalizer ||G|| ||initial||^2, not potentially zero indefinite energy); weak leading relative discrepancy 2.156455591872941e-8; timestep growth difference 1.938226953456197e-9. These are finite floating point checks, not interval enclosures. Initial attempt to launch a separate nonlinear PDE script was rejected by unavailable streaming execution, not executed and not counted. Linear certificate deliberately substituted; nonlinear saturation, continuum convergence, microscopic constitutive derivation, laboratory validation and independent audit remain open. The time window is chosen by frequency for numerical stability, not to observe many e-foldings at weak coupling. No claim of full-spectrum stability from checking one q per case.

Replay: OPENBLAS_NUM_THREADS=1 python pg77.py.
~~~python
import numpy as np
from scipy.linalg import eig,expm
rng=np.random.default_rng(771204)
def model(D,k,q,g,n,c,lam,rho,p):
 ep=lambda j:D*j**p
 d=(ep(k+q)+ep(k-q))/2-ep(k); V=(ep(k+q)-ep(k-q))/(2*q); b=np.sqrt(d*(d+2*g*n))/q
 M=np.array([[-1j*q*V,d,0,0],[-(d+2*g*n),-1j*q*V,-lam*np.sqrt(n),0],[0,0,0,1],[-2*lam*np.sqrt(n)*q*q/rho,0,-c*c*q*q,0]],complex)
 a=2*d*n*lam**2/(rho*q*q)
 pol=np.polymul([1,-2*V,V*V-b*b],[1,0,-c*c]);pol[-1]-=a
 G=np.array([[2*(d+2*g*n),2j*q*V,2*lam*np.sqrt(n),0],[-2j*q*V,2*d,0,0],[2*lam*np.sqrt(n),0,rho*c*c,0],[0,0,0,rho/q**2]],complex)
 return M,V,b,a,pol,G
rows=[]
for trial in range(8):
 D=float(rng.uniform(.3,.7)); k=3+trial%2;q=1+trial%3;g=float(rng.uniform(.35,.65));n=float(rng.uniform(.8,1.2));rho=float(rng.uniform(.8,1.2));p=2 if trial<6 else 4
 if p==4:D*=.04
 _,V,b,_,_,_=model(D,k,q,g,n,1,.08,rho,p);c=V-b
 if c<=0: k+=3;_,V,b,_,_,_=model(D,k,q,g,n,1,.08,rho,p);c=V-b
 assert c>0
 initial=rng.normal(size=4)+1j*rng.normal(size=4)
 for kind in ['res','detuned','uncoupled','rest','weak']:
  kk=0 if kind=='rest' else k;C=c*1.5 if kind=='detuned' else c;lam=0 if kind=='uncoupled' else (.0008 if kind=='weak' else .08)
  M,V,b,a,pol,G=model(D,kk,q,g,n,C,lam,rho,p);vals,L=eig(M,left=True,right=False);gam=max(vals.real);s=np.roots(pol);err=max(min(abs(x+1j*q*ss) for x in vals) for ss in s);idx=np.argmax(vals.real);left=L[:,idx].conj();T=min(30/max(1,np.max(abs(vals))),3/max(gam,.001));exact=expm(T*M)@initial
  resid=np.linalg.norm(M.conj().T@G+G@M)/max(1,np.linalg.norm(G)*np.linalg.norm(M))
  E0=np.vdot(initial,G@initial).real;scale=np.linalg.norm(G)*np.linalg.norm(initial)**2
  def rk(N):
   y=initial.copy();h=T/N;drift=0
   for i in range(N):
    a=M@y;b1=M@(y+h*a/2);c1=M@(y+h*b1/2);d1=M@(y+h*c1);y+=h*(a+2*b1+2*c1+d1)/6
    drift=max(drift,abs(np.vdot(y,G@y).real-E0)/scale)
   return np.linalg.norm(y-exact)/np.linalg.norm(exact),np.log(abs(left@y)/abs(left@initial))/T,drift
  A=rk(1024);B=rk(2048);pred=q*np.sqrt(a/(4*b*C));weakerr=abs(gam/pred-1) if kind=='weak' else 0
  assert err<1e-5 and resid<1e-13 and B[0]<1e-6 and abs(B[1]-gam)<1e-5 and B[2]<1e-5
  if kind in ['res','weak']:assert gam>1e-6
  if kind=='weak':assert weakerr<1e-4
  if kind in ['rest','uncoupled']:assert abs(gam)<1e-10
  rows.append((trial,kind,p,gam,B,err,resid,weakerr,abs(A[1]-B[1])))
  print(trial,kind,p,'growth',gam,'weakerr',weakerr,'error',B[0])
print('summary',len(rows)*2,'root',max(x[5] for x in rows),'G',max(x[6] for x in rows),'integration',max(x[4][0] for x in rows),'growth',max(abs(x[3]-x[4][1]) for x in rows),'energy',max(x[4][2] for x in rows),'weak',max(x[7] for x in rows),'ref',max(x[8] for x in rows))
~~~

Physical discriminator: independently calibrate acoustic c, wave dispersion, density, g, strain frequency shift lambda, and rho, prepare circulating envelope with measured k in a periodic elastic medium. Seed weak sidebands without continued forcing. Compare growth of conjugate sidebands and coherent strain at predicted crossing, detuned c, uncoupled and stationary controls. Vary aperture and dispersion at fixed measured q, not integer label. Energy exchange should conserve full H (including elastic kinetic and strain energy); separate coherent strain from leakage. No outgoing radiation or finite-amplitude saturation established by the linear calculation. A measured instability is not evidence for RH.

Manager handoff: audit quartic crossing and G form; next execute nonlinear autonomous finite-speed strain and broad spatial perturbations or use full outgoing channel, not another calibrated root sweep. No new fundamental RH physics discovery; no user notification. Previous research unchanged.
