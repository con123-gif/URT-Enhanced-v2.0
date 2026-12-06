# PCE102 — dark-port symmetry breaking under passive radiation loading
2026-12-06. Manager audit requested. Scoped exact finite-model identities CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. No notification warranted: conventional reciprocal dynamics, not a new fundamental law. Preflight root AGENTS, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd, CONE_ENERGY 66f5f61a, BOARD M106 handoff (inertia/frequency response in existing rotor), previous PCE101 exact commit 280b784a0fb4c6d4eb21202c850a781e463c3606 diff. Latest unrelated Cathedral CI 47609035260 04:57:40Z PASS, all gates open; not a test of this model. Full historical archives not reconciled. No old project files, gates, schedules or protected workflows changed.

## Exact signed response and observable
Follow PCE101's actual weighted tree and sibling rotors, not an independently invented random matrix. The leaf pair's two parental edge stiffnesses are w(1+epsilon), w(1-epsilon); all other edges fixed. Normalize positive Perron r to squared norm n, m=lambda_max(A) Id-A, P=rr^T/n. Wave stiffness m+P, wave mass (m+P)^(-1), coupling C and rotor diagonal stiffness D_r as PCE101. Adding P merely extends the reduced gauge sector by an isolated mode: r^T C=0 and both force ports perpendicular to r. K is positive: eliminating the rotor diagonal cancels precisely the sibling bond terms g(r_v/r_u x_u^2 + r_u/r_v x_v^2 - 2x_u x_v) in the quadratic form of m, leaving the connected positive tree bond form plus P. Mass positive. Use unit reference rotor inertia, then increase root rotor inertia by one. Add reciprocal viscous damping D=gamma M (baseline at each epsilon), held fixed while swapping inertia. This is a phenomenological passive load, not a resolved dispersive continuum. Frequencies in dimensionless reference hopping units, epsilon dimensionless fractional edge asymmetry, gamma in inverse reference time.

Let a be the normalized root sibling force port, b the normalized final leaf sibling port, e the root rotor coordinate. Each wave port has entries (r_v,-r_u) at its sibling pair. H=K-omega^2 M+i omega D, G=H^-1, omega>0. The convention is exp(i omega t). For positive D, ||G|| <= 1/(omega lambda_min(D)) from the imaginary part of x*Hx; this applies to the inertia-swapped system too. Its exact change of response is
Delta chi_ba = F (b^T G e)(e^T G a), Delta chi_bb = F (b^T G e)^2,
F=omega^2/(1-omega^2 e^T G e).
Sherman-Morrison; reciprocal G is complex symmetric, NOT Hermitian, so no definite sign for the real-frequency collocated change. Positive damping implies denominators nonzero. Exact power ledger for x=G b: cycle-averaged injected power -omega Im(b^T x)/2 = omega^2 x*D x/2 >=0. At zero drive the mechanical energy satisfies dE/dt=-v^T D v. The passive load can thus preserve positivity while hiding information.

Leaf exchange S also changes sign of the corresponding leaf rotor, leaving root rotor fixed. S H(epsilon) S^T = H(-epsilon), a(-epsilon)=S a(epsilon), b(-epsilon)=-S b(epsilon); follows from unique positive Perron eigenvector and exchanged stiffnesses. Consequently u=b^T G e is odd in epsilon, v=e^T G a and F are even. Perron eigenvector and all finite matrices are analytic near zero (simple Perron eigenvalue, positive masses and damping, omega>0). Thus:
u=epsilon u1+O(epsilon^3);
Delta chi_ba=epsilon F0 u1 v0+O(epsilon^3);
Delta chi_bb=epsilon^2 F0 u1^2+O(epsilon^4).
These uniform upper orders hold on any fixed compact positive frequency interval at fixed gamma>0 and positive lower mass bound. Exact leading powers require coefficients nonzero, not implied by symmetry. At epsilon=0 both changes vanish identically. Sign reversal of epsilon flips the cross response but not collocated response. Halving weak epsilon predicts amplitude ratios 2 and 4 respectively (squared magnitudes 4 and 16) if leading coefficients nonzero. This is a measurable differential lock-in protocol: calibrate stiffness asymmetry, fixed damping and drive, swap only root inertia, compare complex response at leaf for root and leaf drive separately, then reverse asymmetry. Independent baseline damping and geometry calibration essential; cannot infer an arithmetic law from a vanishing signal.

Nonuniform linewidth counterexample: positive two-mode stiffness [[1,epsilon],[epsilon,1]], M=Id, D=gamma Id, omega=1, |epsilon|<1. Exact cross amplitude is |epsilon|/(gamma^2+epsilon^2); fixed gamma yields linear suppression, gamma=|epsilon| gives 1/(2|epsilon|). This is a deliberately tuned degeneracy, not autonomous selection. Arbitrarily small geometric asymmetry does not give uniform suppression as loss vanishes. This is an example of ordinary resonance, not evidence for universal logarithmic frequencies.

## Executed local Python certificate
9 geometries (L=2,3,4; uniform, inverse-square-root and seeded random weights, final parental pair symmetrized), 2 dampings .05,.2, 7 signed asymmetries 0,+/-.004,+/-.002,+/-.001, 31 frequencies uniformly spaced .4–3: 3906 configurations, two direct complex solves each, positive K and M numerical eigenchecks, six separate tuned resonance controls. All final assertions passed. Direct rank-update maximum absolute discrepancy 2.0944590790486707e-14; signed power ledger maximum absolute discrepancy 2.1316282072803006e-14. RMS differential amplitude ratios for halving epsilon from .002 to .001: cross range 1.9999683–2.0000076, collocated 3.9999181–4.0001261; max normalized parity residual 5.922e-13, max zero-asymmetry rank-formula signal 5.017e-15. At L=4 random gamma=.2 eps=.001, cross RMS 2.462942e-5, collocated RMS 6.163352e-9. At L=3 power gamma=.05, cross RMS .001286714, collocated RMS .00002321212. Coefficients vary significantly across material and measurement layout. Degenerate control at eps=.01,.001,.0001: fixed gamma=.1 amplitudes .990099,.0999900,.00999999; gamma=eps amplitudes 50,500,5000. Initial script incorrectly passed a 1-D vector to scipy block_diag, causing shape mismatch before any completed run; corrected to identity block. Completed run repeated with added positive matrix eigenchecks, same receipts. No fitted inputs, no prime/zeta amplitudes, no interval certification. Finite frequency grid RMS is not a physical integrated radiated energy. Random seeds, material weights, damping, ports and asymmetries investigator selected; damping phenomenological and no actual laboratory or outgoing continuum check. No fresh CI check for this file. No literature novelty claim.

Replay (final executed NumPy/SciPy algorithm):
~~~python
import numpy as np
from scipy.linalg import eigh, block_diag

def model(L,kind,eps):
 n=2**(L+1)-1;c=np.arange(1,n);p=(c-1)//2;u=c[::2];v=c[1::2];e=len(u);rng=np.random.default_rng(102+L)
 w=np.ones(n-1);g=np.full(e,.5)
 if kind=='power':w=(1+np.arange(n-1))**(-.5);g=.5*(1+np.arange(e))**(-.5)
 if kind=='random':w=rng.uniform(.6,1.4,n-1);g=rng.uniform(.3,.7,e)
 w[-2:]=np.mean(w[-2:]);w[-2:]+=np.array([eps,-eps])*w[-1]
 A=np.zeros((n,n))
 for a,b,h in [(p,c,w),(u,v,g)]:np.add.at(A,(a,b),h);np.add.at(A,(b,a),h)
 vals,V=eigh(A);r=abs(V[:,-1])*np.sqrt(n);P=np.outer(r,r)/n;m=vals[-1]*np.eye(n)-A
 C=np.zeros((n,e));C[u,np.arange(e)]=-np.sqrt(2)*g*r[v];C[v,np.arange(e)]=np.sqrt(2)*g*r[u];D=np.diag(2*g*r[u]*r[v]);K=np.block([[m+P,C],[C.T,D]])
 M=block_diag(np.linalg.inv(m+P),np.eye(e));a=np.zeros(n+e);b=a.copy();a[u[0]]=r[v[0]];a[v[0]]=-r[u[0]];b[u[-1]]=r[v[-1]];b[v[-1]]=-r[u[-1]];a/=np.linalg.norm(a);b/=np.linalg.norm(b)
 assert np.linalg.eigvalsh(K)[0]>-1e-10 and np.linalg.eigvalsh(M)[0]>0
 return K,M,a,b,n

def response(L,kind,eps,gamma,omega):
 K,M,a,b,j=model(L,kind,eps);D=gamma*M;H=K-omega**2*M+1j*omega*D;v=np.eye(len(M))[:,j];G=np.linalg.solve(H,np.column_stack((a,b,v)));q=G[j,2];ua=G[j,0];ub=G[j,1];f=omega**2/(1-omega**2*q)
 G2=np.linalg.solve(H-omega**2*np.outer(v,v),np.column_stack((a,b)));direct=np.array([b@(G2[:,0]-G[:,0]),b@(G2[:,1]-G[:,1])]);pred=f*np.array([ua*ub,ub**2]);err=max(abs(direct-pred));power=.5*omega**2*np.real(G[:,1].conj()@D@G[:,1]);work=-.5*omega*np.imag(b@G[:,1]);return pred,err,abs(power-work),ub

def run():
 rows=[];errs=[];powers=[];calls=0
 for L in [2,3,4]:
  for kind in ['uniform','power','random']:
   for gamma in [.05,.2]:
    ws=np.linspace(.4,3.0,31);out=[]
    for eps in [0,.004,-.004,.002,-.002,.001,-.001]:
     results=[response(L,kind,eps,gamma,w) for w in ws];calls+=len(results);arr=np.array([x[0] for x in results]);errs.extend(x[1] for x in results);powers.extend(x[2] for x in results);out.append(arr)
    z,p,m,p2,m2,p3,m3=out
    rms=lambda x:np.sqrt(np.mean(abs(x)**2,axis=0));q=rms(p2);r=rms(p3);ratio=q/r
    scale=max(np.max(abs(p)),1e-20);parity=max(np.max(abs(p[:,0]+m[:,0])),np.max(abs(p[:,1]-m[:,1])))/scale
    dark=max(np.max(abs(z[:,0])),np.max(abs(z[:,1])))
    rows.append((L,kind,gamma,*ratio,parity,dark,*r));assert dark<1e-10 and parity<1e-6
    assert np.allclose(ratio,[2,4],rtol=.03),rows[-1]
 print('calls',calls,'max direct error',max(errs),'max power error',max(powers));print('rows',rows)
 assert max(errs)<1e-9 and max(powers)<1e-9
 for eps in [.01,.001,.0001]:
  a=[]
  for gamma in [.1,eps]:
   H=1j*gamma*np.eye(2)+np.array([[0,eps],[eps,0]]);G=np.linalg.inv(H);val=abs(G[0,1]);assert abs(val-eps/(gamma**2+eps**2))<1e-10;a.append(val)
  print('resonance control',eps,a)
if __name__=='__main__':run()
~~~

RESUME: no substantial discovery or broad falsification. Next follow manager handoff; otherwise replace phenomenological damping with independently calibrated finite/infinite dispersive leads on the two ports, derive signed channel power and test whether parity-order differential response survives a continuum band edge. Distinguish fixed linewidth limit from singular joint limit. Do not repeat mass/frequency sweeps or assert RH significance.
