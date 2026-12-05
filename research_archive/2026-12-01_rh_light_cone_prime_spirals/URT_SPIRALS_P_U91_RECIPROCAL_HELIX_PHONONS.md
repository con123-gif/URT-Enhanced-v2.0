# P-U91 — reciprocal helical phonons: insertion stability is not collective stability
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this model. Prior work ledger: U89 LOCAL_GROWTH (read live opening) distinguishes stationary insertion torque from bulk energy; U90 THERMAL_GROWTH (live blob b300470ae60bce39d16c212990fe3f94aec60a90, commit 8dcff048b5581a5692e9d6572fd563e3a762b528) shows finite thermal growth fails to reproduce global coherence reliably. U86–88 results recovered from conversation, not independently rerun. Read root AGENTS, openings of research state/log/protocol/continuity, BOARD and URT_SPIRALS. Historical tails/other archives not fully retrieved; local AGENTS and guessed MANAGER_BOARD returned 404, actual BOARD read. Preflight CI report PASS for 49f57ec, not this calculation. Independent physics lane directive supersedes Cathedral queue; no protected files, schedules or prior results changed.

Hypothesis: when all angles become reciprocally mobile, an insertion-stationary helix might support stable waves and an independently generated frequency hierarchy. Test uniform reference helices (NOT actual noisy U90 trajectories); separately distinguish linear stability from pitch selection. Unit radius, axial positions fixed at nh, angular inertia I, energy scale E*. Hamiltonian H/E* = sum_j (d u_j/d tau)^2/2 + sum_{j,k=1..M} [(hk)^2+2-2cos(2pi a k+u_{j+k}-u_j)]^(-p/2), tau=t sqrt(E*/I). Periodic perturbations u with fixed background screw twist, not an unconstrained finite straight cylinder. Pair angular forces are equal/opposite; energy and total angular momentum conserved, axial constraints external but do no angular work. Finite interaction range M; no prime, zeta or golden values in force law. Golden is an imposed control, not selected. Uniform helix is stationary by cancellation of opposite pair forces for ANY a; its bulk energy derivative is proportional to sum k U'_k, while insertion stationarity is sum U'_k=0. Bulk pitch minimum is a numerical scan over uniform helices, not global minimization over arbitrary configurations.

Exact small-amplitude prediction: with D=(hk)^2+2-2cos(2pi ak), K_k=-p cos(2pi ak) D^(-p/2-1)+p(p+2)sin²(2pi ak)D^(-p/2-2), omega²(q)=4 sum K_k sin²(kq/2). Frequencies in sqrt(E*/I), q dimensionless (physical axial wavevector q/(Rh)). A positive insertion curvature sum K_k does NOT imply positive collective spectrum. Acoustic coefficient c²=sum k² K_k, physical velocity Rh sqrt(E*/I) sqrt(c²). Error |omega²(q)-c² q²| <= q^4 sum k^4 |K_k|/12 from cosine Taylor remainder. For finite M and stable c²>0, locally acoustic mode count per positive q branch N omega/(2pi sqrt(c²)); no arithmetic hierarchy implied. Zero uniform mode follows angular shift invariance, not RH. Finite band cannot directly generate an unbounded frequency hierarchy; low frequency count comparison is only acoustic, not a prime fine-structure test.

Executed in container with numpy/scipy, OPENBLAS_NUM_THREADS=1. 216 spectral rows: h=.32,.64,1.28; p=2,4; M,N=64,4096 and 128,8192; golden, rational .4, silver sqrt(2)-1, half, scanned uniform bulk minimum, insertion root nearest golden and 12 uniform random pitches (same seed across configurations). Random pitch controls are uniform helices, not disorder, and roots are selected for comparison only. Initial real second finite difference absolute tolerance assertion failed (not a spectral finding); replaced with complex-step derivative of the first derivative, using scaled tolerance. Full revised scan passed complex-step, reflection and exact Taylor error assertions. All 6 fine golden cases and all 6 rational and silver cases had positive sampled nonzero spectra; random controls stable counts 10,11,9,10,8,9 out of 12 respectively. Bulk minima in degrees, fine h/p order: 141.4616,141.4438,134.6103,133.7543,143.7128,148.4487. Golden pitch not energy minimizing in any tested case. For h=.64,p=2, insertion angle 136.8769 deg as in U89, bulk pitch 134.6103 deg; c² insertion .878665, golden .915007, rational 1.183062, silver 1.281932. At h=1.28,p=4 insertion root 165.1523 deg has positive insertion curvature ~.016282 but c²=-.004303, 28.93% sampled positive-q modes unstable, max growth .029483. Half-turn negative control unstable in all cases. For all six fine golden cases low-frequency density ratios at q-equivalent cutoffs .025,.05,.1 were .9817477,.9970875,.9970875 (integer sampling). No special golden acoustic counting.

Nonlinear check: 8 velocity-Verlet runs of full pair Hamiltonian N=128,M=32,h=1.28,p=4, mode 13, initial angular displacement 1e-5 cos(qj), zero velocity, T=100, dt=.2,.1. Insertion root a=.4587564311062457, curvature .01628191758, omega²=-.0008692241329706224. Projected amplitude / initial amplitude 9.5625514754 and 9.5625819399; independent linear cosh prediction 9.5625915041. Golden omega²=.0203346800046, projections -.12297625 and -.12261648 vs cos prediction -.12249657. Rational omega²=.0176695193288, projections .74737414 and .74756919 vs .74763419; silver omega²=.0145927586465, projections .88419537 and .88409241 vs .88405808. Maximum absolute energy error 1.44518e-14 E*, momentum error 1.8e-20 dimensionless, maximum normalized projection error .00048035 (fine .00012008). These absolute energy errors are for tiny perturbations and are not a large-amplitude conservation benchmark. All assertions passed. No random nonlinear runs; random controls spectral only.

Limitations: fixed axial coordinates/twist, finite range, prescribed uniform helices, selected h/p/inertia and perturbation, no spontaneous selection, no actual growth-to-wave coupling, no rigorous global minimum or stability between sampled q, no laboratory validation, no prime fine structure tested. The unstable insertion root is not near golden; this is a counterexample to general inference from local stationarity, not a falsification of golden stability or RH as physical law. Physical prediction: release angular pinning in a prepared 165.15-degree helix with h=1.28,p=4; low-q torsional modulation initially grows rather than oscillates, while golden/rational/silver controls oscillate at the same q. Applicable only if pair potential and constraints realized. Manager handoff: preserve separate kinetic and collective stability tests; next test on relaxed reciprocal geometry initialized by actual deposition histories, then measure spectral structure against matched shuffled controls. No substantial fundamental discovery; no routine notification. Independent audit requested.

## Reproduction
Save the first block as spiral_u91.py and the second as spiral_u91_dynamics.py; run both with OPENBLAS_NUM_THREADS=1 python. They emit all per-run receipts as JSON. The numerical summaries above were transcribed from actual execution, not CI. 
```python
import numpy as np
from scipy.optimize import minimize_scalar, brentq
import json
phi=(1+np.sqrt(5))/2
ag=phi**-2
def coefficients(a,h,p,M):
    k=np.arange(1,M+1,dtype=float); t=2*np.pi*a*k
    D=(h*k)**2+2-2*np.cos(t); b=p/2
    U=D**(-b)
    g=-p*np.sin(t)*D**(-b-1)
    K=-p*np.cos(t)*D**(-b-1)+p*(p+2)*np.sin(t)**2*D**(-b-2)
    return k,U,g,K
def scan(h,p,M):
    def E(a): return coefficients(a,h,p,M)[1].sum()
    x=np.linspace(0,.5,2001); y=np.array([E(a) for a in x]); minima=[]
    for i in range(1,len(x)-1):
        if y[i]<=y[i-1] and y[i]<=y[i+1]:
            r=minimize_scalar(E,bounds=(x[i-1],x[i+1]),method='bounded',options={'xatol':1e-14})
            minima.append(float(r.x))
    a=min(minima+[0,.5],key=E)
    return a,minima
def row(a,h,p,M,N,kind):
    k,U,g,K=coefficients(a,h,p,M)
    q=2*np.pi*np.arange(N//2+1)/N
    w2=4*np.sin(q[:,None]*k[None,:]/2)**2@K
    c2=np.sum(k*k*K)
    err=abs(w2[1]-c2*q[1]**2)
    bound=q[1]**4*np.sum(abs(K)*k**4)/12
    assert err<=bound+1e-12
    assert np.max(np.abs(K-coefficients(1-a,h,p,M)[3]))<1e-11
    eps=1e-20
    t=2*np.pi*a*k
    f=lambda t: -p*np.sin(t)*((h*k)**2+2-2*np.cos(t))**(-p/2-1)
    fd=np.imag(f(t+1j*eps))/eps
    assert np.max(abs(fd-K))<1e-10*max(1,np.max(abs(K)))
    r=dict(kind=kind,h=h,p=p,M=M,N=N,a=float(a),deg=float(360*a),E=float(U.sum()),insertion_torque=float(g.sum()),bulk_torque=float(k@g),c2=float(c2),min_w2=float(w2.min()),unstable_fraction=float(np.mean(w2[1:]<-1e-10)),max_growth=float(np.sqrt(max(0,-w2.min()))),longwave_error=float(err),longwave_bound=float(bound))
    if w2[1:].min()>0 and c2>0:
        r['speed_ratio']=float(np.sqrt(w2[1]/c2)/q[1])
        r['density_ratio']=[float(np.count_nonzero(np.sqrt(w2[1:])<=np.sqrt(c2)*Q)/(N*Q/(2*np.pi))) for Q in [.025,.05,.1]]
    return r
def main():
    out=[]
    for h in [.32,.64,1.28]:
      for p in [2,4]:
        for M,N in [(64,4096),(128,8192)]:
          a,mins=scan(h,p,M)
          xs=np.linspace(.3,.48,501); vals=[coefficients(x,h,p,M)[2].sum() for x in xs]
          roots=[brentq(lambda a:coefficients(a,h,p,M)[2].sum(),xs[i],xs[i+1]) for i in range(len(xs)-1) if vals[i]*vals[i+1]<0]
          cases=[('bulk_min',a),('golden',ag),('rational',.4),('silver',np.sqrt(2)-1),('half',.5)]
          if roots: cases.append(('insertion_root_near_golden',min(roots,key=lambda x:abs(x-ag))))
          cases+= [('random_'+str(i),x) for i,x in enumerate(np.random.default_rng(913).uniform(0,.5,12))]
          for kind,x in cases:out.append(row(x,h,p,M,N,kind))
    print(json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
```
```python
import numpy as np,json
from scipy.optimize import brentq
from spiral_u91 import coefficients, ag
def trial(a,h,p,M,N,dt,T,mode,eps=1e-5):
    k,U,g,K=coefficients(a,h,p,M); n=np.arange(N); q=2*np.pi*mode/N
    w2=float(4*np.sin(q*k/2)**2@K); basis=np.cos(q*n); x=eps*basis; v=np.zeros(N)
    idx=(n[None,:]+k.astype(int)[:,None])%N; prev=(n[None,:]-k.astype(int)[:,None])%N
    t0=(2*np.pi*a*k)[:,None]; h2=(h*k[:,None])**2
    def force(x):
        t=t0+x[idx]-x[None,:]; D=h2+2-2*np.cos(t)
        g=-p*np.sin(t)*D**(-p/2-1)
        F=(g-np.take_along_axis(g,prev,axis=1)).sum(axis=0)
        return F,float(np.sum(D**(-p/2)))
    F,P=force(x); P0=P; maxerr=0; maxmom=0; maxprojerr=0
    for i in range(round(T/dt)):
        v+=dt/2*F; x+=dt*v;F,P=force(x);v+=dt/2*F
        maxerr=max(maxerr,abs(P-P0+v@v/2));maxmom=max(maxmom,abs(v.sum()))
        t=(i+1)*dt; pred=np.cosh(np.sqrt(-w2)*t) if w2<0 else np.cos(np.sqrt(w2)*t)
        proj=(x@basis)/(basis@basis)/eps
        maxprojerr=max(maxprojerr,abs(proj-pred)/max(1,abs(pred)))
    assert maxerr<1e-9 and maxmom<1e-9 and maxprojerr<.003
    return dict(a=float(a),dt=dt,T=T,N=N,M=M,mode=mode,w2=w2,projection=float(proj),pred=float(pred),maxprojerr=float(maxprojerr),max_absolute_energy_error=float(maxerr),max_momentum_error=float(maxmom),insertion_curvature=float(K.sum()))
if __name__=='__main__':
    h=1.28;p=4;M=32;N=128
    a=brentq(lambda a: coefficients(a,h,p,M)[2].sum(),.44,.48)
    k,U,g,K=coefficients(a,h,p,M);q=2*np.pi*np.arange(1,N//2)/N;mode=int(np.argmin(4*np.sin(q[:,None]*k/2)**2@K)+1)
    rows=[trial(x,h,p,M,N,dt,100,mode) for x in [a,ag,.4,np.sqrt(2)-1] for dt in [.2,.1]]
    print(json.dumps(rows,separators=(',',':')))
```
