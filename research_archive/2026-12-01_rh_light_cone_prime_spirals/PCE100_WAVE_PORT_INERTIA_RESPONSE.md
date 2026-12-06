# PCE100 — signed wave-port inertia response and hidden-rotor spectral moments

2026-12-06. Manager audit requested. Scoped analytic model identities, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. No fundamental discovery notification. Read root AGENTS.md, CONTINUITY_PROTOCOL.md, opening excerpts of RESEARCH_STATE, RESEARCH_LOG and RESEARCH_PROTOCOL, cone lane CONE_ENERGY.md (blob 66f5f61a6a3dc2d3a34961b14a268c496b4681aa, PCE-HESSIAN), manager BOARD.md (blob 1264e117fe90e34d2c29c3c0ecd146d26464db00, M104 explicit handoff to cone energy: observable inertia/frequency derivatives in existing rotor), PCE99 commit dcdd24e2a7bb820b8cef3a51458af9fff057862c. Board assignment takes precedence for this cycle over previous domain-wall resume; no edits to other lanes. Full older history, fresh CI and historical receipts not reconciled. Existing gates, schedules, workflows unchanged.

## Exact independently specified mechanical observable

Use PCE-HESSIAN's reduced canonical phase coordinates q (global phase and fixed-action conjugate removed), rotor angle theta, mass-normalized Hessian blocks m,C,D derived from the positive weighted adjacency Perron minimum. Write K=[[m,C],[C^T,D]]>0 and M(I)=diag(m^(-1),I Id)>0. Here time is in reference hopping units hbar/J0; I is reduced inertia, no primes or zeta inputs. The Hamiltonian linearized equations give M x''+K x=f u(t), with x=(q,theta), f=(b,0), a force and collocated phase displacement port. Choose b as a projected local phase difference (not a gauge-dependent global phase). In a mechanical implementation the corresponding generalized drive and readout must be calibrated; an uncalibrated optical intensity does not equal this port.

For a unit force impulse at zero initial state, y=f^T x; its unilateral Laplace transform at real s>0 is chi_I(s)=f^T (K+s² M(I))^(-1) f. This is a weighted integral of measurable ringdown, not a resonant intensity or an imaginary physical frequency. Let G=(K+s² M)^(-1), P=diag(0,Id_rot). Differentiation of the inverse proves

d chi_I(s)/dI = -s² ||P G f||².

Thus the response at every fixed real Laplace frequency is nonincreasing in rotor inertia even when the rotor is not directly driven. Equality exactly when the forced rotor displacement vanishes at that s. At s=0 the static compliance is independent of inertia, and at finite positive s an independent sign measurement of cross-port transfer predicts the hidden inertia derivative. The finite-increment identity is chi_(I2)-chi_(I1)=-s²(I2-I1)(P G_(I1) f)^T(P G_(I2) f), obtained from the resolvent identity. Individual real-frequency resonant peaks need not satisfy the same signed order. Independently movable positive inertias I_j give the componentwise derivative -s²|(G f)_j|².

Let L=M^(-1/2) K M^(-1/2) and let its orthonormal eigenvectors be v_j and eigenvalues lambda_j=omega_j². The measured nonnegative impulse spectral weights a_j=|v_j^T M^(-1/2) f|² yield chi=sum a_j/(s²+lambda_j). For any finite model S_k=sum a_j lambda_j^k. Direct block multiplication gives
S0=b^T m b;
S1=b^T m³ b;
S2=b^T m⁵ b + ||C^T m b||²/I.
No fits. First two moments are blind to hidden inertia even though the response may vary strongly; the first potentially sensitive moment is S2. For unequal independent inertias the excess is sum_j |(C^T m b)_j|²/I_j. In the decoupled control C=0 the wave-port response is exactly independent of rotor inertia. A port satisfying C^T m b=0 need not be entirely blind; higher moments can couple through intermediate wave coordinates. Exact full blindness for all s requires the rotor component of Gf identically zero. These are positive-energy reciprocal response identities, not RH, not literature-novelty claims.

Physical discriminator: drive phase-difference port by calibrated impulse, vary only rotor inertia (hold K and equilibrium fixed), integrate measured signed phase response with exp(-s t), compare derivative to cross-port Laplace response squared and compare moment S2 to inverse inertia. Static and first two moments serve as negative controls. A finite bandwidth instrument may miss S2 because it emphasizes high frequencies. Finite-window Laplace error is bounded by exp(-s T)*sum_j a_j/(s omega_j) for undamped finite oscillator ringdown, from |sin|<=1. This does not hold uniformly without positive minimum frequency. Damping, nonlinear departures, changing stiffness with rotor mass, and finite resolution can invalidate the test assumptions.

## Executed numerical certificate (container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1)

36 positive eigensystems, 144 Laplace response cases, each with central derivative, exact finite-shift identity and decoupled control. L=2,3,4, n=7,15,31; four geometry/material classes (binary tree, path, generic inverse square-root bond profile, seeded rewired/random material), I=.2,1,5, s=.1,.5,1,3; no fits. Parameters, probe and controls investigator-selected. Maximum errors in order: relative spectral moments 8.43769499e-15; derivative discrepancy normalized by max(|derivative|,1e-9) 1.47282269e-8; absolute spectral response 1.37889700e-13; finite-shift identity 1.64213261e-15; decoupled difference zero. All assertions passed. At L4,I=1,s=1, columns chi, dchi/dI, percent change doubling I, S2 excess:
tree .34319146569690645 -.020089119284086857 -4.584986479935893 41.81425043525496
path .2533759736989302 -.005886403040247258 -1.205919772531927 1.7767751862866135
power .5602579435328237 -.03206976723571656 -4.902624090219765 41.82600807305313
random .3368243280610578 -.019883543999266288 -3.6404408925092335 6.295318467371317.
The response sign persists across all controls, magnitude and moment excess do not define a universal arithmetic scale. No aperture limit, direct physical ringdown experiment, CI or external novelty verification; these are conventional finite linear-response identities, not substantial fundamental discovery. Manager handoff completed within scope.

Replay (executed):
```python
import numpy as np
from scipy.linalg import eigh, null_space, block_diag

def model(L,kind):
 n=2**(L+1)-1; c=np.arange(1,n); p=(c-1)//2
 u=c[::2];v=c[1::2]; e=len(u); rng=np.random.default_rng(100+L)
 if kind=='path':p=c-1
 if kind=='random':v=rng.permutation(v)
 w=np.ones(n-1);g=np.full(e,.5)
 if kind=='power': w=(1+np.arange(n-1))**(-.5);g=.5*(1+np.arange(e))**(-.5)
 if kind=='random':w=rng.uniform(.6,1.4,n-1);g=rng.uniform(.3,.7,e)
 A=np.zeros((n,n))
 for a,b,h in [(p,c,w),(u,v,g)]:
  np.add.at(A,(a,b),h);np.add.at(A,(b,a),h)
 vals,V=eigh(A);r=abs(V[:,-1])*np.sqrt(n);Q=null_space(r[None,:]);m=Q.T@(vals[-1]*np.eye(n)-A)@Q
 C=np.zeros((n,e));C[u,np.arange(e)]=-np.sqrt(2)*g*r[v];C[v,np.arange(e)]=np.sqrt(2)*g*r[u];C=Q.T@C;D=np.diag(2*g*r[u]*r[v]);K=np.block([[m,C],[C.T,D]])
 return m,C,K,Q,u,v

def run():
 errors=np.zeros(5);rows=[];count=0
 for L in [2,3,4]:
  for kind in ['tree','path','power','random']:
   m,C,K,Q,u,v=model(L,kind); n=len(m);e=C.shape[1];mi=np.linalg.inv(m);b=Q[u[0]]-Q[v[0]];b/=np.linalg.norm(b);f=np.r_[b,np.zeros(e)];p=np.r_[np.zeros(n),np.ones(e)];P=np.diag(p)
   for I in [.2,1.,5.]:
    M=block_diag(mi,I*np.eye(e));T=block_diag(m,np.eye(e)/I);d,Z=eigh(T);R=(Z*np.sqrt(d))@Z.T;lam,U=eigh(R@K@R);assert lam[0]>0
    a=(U.T@R@f)**2
    target=np.array([b@m@b,b@m@m@m@b,b@np.linalg.matrix_power(m,5)@b+np.linalg.norm(C.T@m@b)**2/I]);mom=np.array([a@lam**k for k in range(3)]);errors[0]=max(errors[0],np.max(abs(mom/target-1)))
    for s in [.1,.5,1.,3.]:
     G=np.linalg.solve(K+s*s*M,f);chi=f@G;der=-s*s*np.sum(G[n:]**2);hh=1e-4*I
     ch=lambda ii:f@np.linalg.solve(K+s*s*(M+(ii-I)*P),f)
     fd=(ch(I+hh)-ch(I-hh))/(2*hh);errors[1]=max(errors[1],abs(fd-der)/max(abs(der),1e-9));errors[2]=max(errors[2],abs(chi-a@(1/(lam+s*s))))
     I2=2*I;G2=np.linalg.solve(K+s*s*(M+(I2-I)*P),f);identity=-s*s*(I2-I)*(G[n:]@G2[n:]);errors[3]=max(errors[3],abs(f@(G2-G)-identity));assert f@(G2-G)<0
     K0=block_diag(K[:n,:n],K[n:,n:]);c1=f@np.linalg.solve(K0+s*s*M,f);c2=f@np.linalg.solve(K0+s*s*(M+(I2-I)*P),f);errors[4]=max(errors[4],abs(c1-c2));count+=1
     if L==4 and I==1 and s==1:rows.append((kind,chi,der,100*(f@G2/chi-1),target[2]-b@np.linalg.matrix_power(m,5)@b))
 assert np.all(errors<np.array([1e-9,1e-5,1e-9,1e-9,1e-12])),errors
 print('cases',count,'errors',errors);print('kind,chi,derivative,percent_change_I_to_2I,second_moment_excess');print(*rows,sep='\n')
if __name__=='__main__':run()
```

RESUME: follow manager's latest explicit handoff if distinct; otherwise use spatially separated drive/readout ports to derive earliest nonzero inertia-sensitive impulse derivative in terms of path distance and signed cancellations; test against matched ordinary local and randomized controls, not another frequency sweep. No RH-specific inference.
