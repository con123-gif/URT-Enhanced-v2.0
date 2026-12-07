# PCT147 — full transverse monodromy and nonlinear saturation
2026-12-07. OPEN: numerical simulation; physical identification pending. Manager handoff: independent audit requested; no notification warranted for conventional parametric instability. Continue physics-first, no RH proof target. Prior ledger: PCT145 exact dark invariant orbit, PCT146 finite-time tangent growth (commit 8f6f8c74827ced2c72f5642fd700beebaec1c845). Read AGENTS, leading research state/log/protocol/continuity and independent BOARD; latest unrelated Cathedral CI PASS 47928933505. Historical archive not exhaustively searched. No changes to earlier files, gates, registry or schedules. Independent RH lane, not a native Cathedral certificate.

Hypothesis: nonlinear conservative confinement can be destabilized by the surrounding reciprocal lattice, with a genuine geometry-selected instability rather than finite-time transient gain. Test full transverse period-map eigenvalues, then evolve the complete nonlinear Hamiltonian without radiation/damping. Use the same lattice and LCG as PCT146, but shift phase to maximum displacement. No primes, zeta data or critical exponent input. Unit reference masses; energies and time nondimensionalized, selected stiffnesses not fundamental constants. H=(v^Tv+q^TKq)/2+g(q_a^4+q_d^4)/4, K positive. Exact dark orbit x on source pair (x,-x), E=xdot^2+alpha*x^2+g*x^4/2. The Duffing solution x=A cn(Omega t,m), Omega²=alpha+g A², m=g A²/(2 Omega²), period T=4K(m)/Omega. Project out longitudinal antisymmetric coordinate with orthonormal Q. Transverse stiffness L=Q^TKQ+3g x² e_a e_a^T; symplectic kick-drift-kick propagates all columns, eigenvalues evaluated with scipy. Rate log(max |lambda|)/T. Reciprocal eigenvalue symmetry and symplecticity checked; not rigorous eigenvalue enclosures.

Full nonlinear experiment uses real phase of largest-magnitude Floquet eigenvector as controlled perturbation. No imposed time-dependent forcing in full simulation. Measure 1-E_dark/H (departure from dark sector; includes cross quartic energy, NOT identical to far-field radiation), transverse norm and stroboscopic energy error. In symmetric/antisymmetric source coordinates x,y the quartic pair energy is g(x^4+6x²y²+y^4)/2; residual energy nonnegative. No irreversible energy loss in this conservative finite system. A physical test would drive paired resonators antisymmetrically, seed a weak transverse perturbation, and change backbone stiffness at fixed source energy; strong release predicted only in resonance bands. Varying stiffness changes baseline harmonic spectrum (max frequency .2/.6/1.4: 1.53868/1.87025/2.56998). This is not yet a quantitative independent resonance-band predictor.

## Actual results (Python/NumPy/SciPy container; 21 period maps plus 7 nonlinear runs)
Max Floquet rates (inverse reference time); 0 denotes roundoff <2e-15, not a proof of stability. All n=12, random seed 146, g=1 unless indicated.
| k | E=.1 | E=1 | E=3 | E=10 | E=30 |
|---|---:|---:|---:|---:|---:|
| .2 | 0 | 0 | 0 | 0 | 0 |
| .6 | 0 | .01070607354 | .00993411959 | .03659661120 | 0 |
| 1.4 | .00383214356 | .01750885381 | .03680031286 | .03680174030 | .01882579803 |
At E=10,k=.6: power-law .03665667198, regular .03676972475, harmonic g=0 7.55e-16, n=24 .03558937810. Refine steps 512/1024/2048: .03659661120/.03659416468/.03659354915. Max symplectic defect 8.882e-15; max reciprocal eigenvalue discrepancy 1.091e-14. Two unstable multipliers in baseline. This resolves PCT146's transient-growth ambiguity for this finite model, but does not establish universality.

| k | g | material | eps | steps/period | early rate | peak departure | final departure | max strobe energy relative error |
|---|---|---|---|---|---|---|---|---|
| .6 | 1 | random | 1e-5 | 512 | .0341870960 | .9983128968 | .9890703065 | 3.8273e-5 |
| .6 | 1 | random | 1e-6 | 512 | .0356988333 | .9950974355 | .9950942715 | 4.1638e-5 |
| .6 | 1 | random | 1e-5 | 1024 | .0341859602 | .9968918614 | .9913068529 | 9.5714e-6 |
| .2 | 1 | random | 1e-5 | 512 | n/a | 4.9999e-12 | 7.8726e-13 | 8.4129e-9 |
| .6 | 0 | random | 1e-5 | 512 | n/a | 5.0004e-12 | 4.9998e-12 | 2.3410e-9 |
| .6 | 1 | power | 1e-5 | 512 | .0340382451 | .9993996661 | .9604190686 | 3.7322e-5 |
| .6 | 1 | regular | 1e-5 | 512 | .0344796374 | .9977284937 | .9473568599 | 3.7383e-5 |
All nonlinear runs n=12, E=10, 200 periods. Initial total energies differed by <5.3e-11 due to perturbations. Full simulation releases >99% from dark coordinate for unstable cases (peak, not irreversible) but no measurable release in stable controls. Rate fits differ by ~2–7% from Floquet predictions due to real phase, finite window and nonlinear departure; sample energy errors are only stroboscopic, not all-step bounds. A change in seed magnitude by decade gives comparable saturation, but this is not a generic initial-condition ensemble. Power-law and regular controls behave similarly: nothing arithmetic-specific. Finite-size, one disorder seed, engineered symmetry and selected material constants, eigenvector-aligned seed, no lab or independent CI, no zeta-mode comparison. All coded assertions passed. Strong nonlinear departure in this conventional mechanism is not a new fundamental law or decisive falsification of RH-as-physics.

## Executed replay (Python)
Save fenced code as pct147.py, run OPENBLAS_NUM_THREADS=1 python pct147.py. It emits complete JSON, including unstable counts and fit points. Source and table transcribed from container run.
~~~python
import numpy as np
from scipy.special import ellipj, ellipk
from scipy.linalg import eig, eigvalsh
import json

def lattice(n,k,kind='random',seed=146):
    m=3*n; b=.22; ws=1.25; a=n+2*(n//2); d=a+1
    w=np.full(m,.8**2); rng=seed
    for j in range(2*n):
        rng=(1664525*rng+1013904223)%2**32; u=rng/2**32
        if kind=='power':u=u**3
        if kind=='regular':u=j/(2*n-1)
        w[n+j]=(1.05+.4*u)**2
    w[a]=w[d]=ws**2; K=np.diag(w)
    def link(i,j,s):
        K[i,i]+=s; K[j,j]+=s; K[i,j]-=s; K[j,i]-=s
    for i in range(n):
        link(i,n+2*i,b);link(i,n+2*i+1,b)
        if i+1<n:link(i,i+1,k)
    Q=np.delete(np.eye(m),d,axis=1); Q[a,a]=Q[d,a]=1/np.sqrt(2)
    assert np.max(np.abs(Q.T@Q-np.eye(m-1)))<1e-14
    return K,Q,a,d,ws**2+b

def orbit(E,g,alpha,steps):
    A=np.sqrt(2*E/(alpha+np.sqrt(alpha**2+2*g*E))); Om=np.sqrt(alpha+g*A*A); par=g*A*A/(2*Om*Om)
    T=4*ellipk(par)/Om; t=np.linspace(0,T,steps+1); x=A*ellipj(Om*t,par)[1]
    return A,T,3*g*x*x

def floquet(n,k,E,g=1,kind='random',steps=512,seed=146):
    K,Q,a,d,alpha=lattice(n,k,kind,seed); L=Q.T@K@Q; m=L.shape[0]; A,T,h=orbit(E,g,alpha,steps); dt=T/steps
    P=np.eye(2*m)[:m]; V=np.eye(2*m)[m:]; D=np.zeros_like(L);D[a,a]=1
    for j in range(steps):
        V-=dt/2*(L@P+h[j]*(D@P)); P+=dt*V; V-=dt/2*(L@P+h[j+1]*(D@P))
    M=np.vstack((P,V)); vals,vec=eig(M); i=np.argmax(np.abs(vals)); rate=np.log(abs(vals[i]))/T
    J=np.block([[np.zeros((m,m)),np.eye(m)],[-np.eye(m),np.zeros((m,m))]])
    sym=np.max(abs(M.T@J@M-J)); reciprocal=max(min(abs(vals-1/z)) for z in vals)
    freqs=np.sqrt(eigvalsh(L)); row=dict(n=n,k=k,E=E,g=g,kind=kind,seed=seed,steps=steps,T=T,rate=rate,symplectic=sym,reciprocal=reciprocal,unstable=int(np.sum(abs(vals)>1+1e-6)),min_harmonic=freqs[0],max_harmonic=freqs[-1]); return row,vec[:,i],(K,Q,a,d,alpha,A,T)

def nonlinear(k,E,g,kind,eps,steps=512,periods=200):
    row,vect,(K,Q,a,d,alpha,A,T)=floquet(12,k,E,g,kind,steps)
    # Real phase of most unstable mode; stable control uses its real part as arbitrary perturbation.
    i=np.argmax(abs(vect)); vect=np.real(vect*np.exp(-1j*np.angle(vect[i]))); m=Q.shape[1]; vect/=np.linalg.norm(vect)
    q=eps*(Q@vect[:m]); v=eps*(Q@vect[m:]);q[a]+=A;q[d]-=A;dt=T/steps
    def force(q):
        f=-K@q;f[[a,d]]-=g*q[[a,d]]**3;return f
    def en(q,v):return (v@v+q@K@q)/2+g*np.sum(q[[a,d]]**4)/4
    def dark(q,v):
        x=(q[a]-q[d])/2;u=(v[a]-v[d])/2;return u*u+alpha*x*x+g*x**4/2
    H=en(q,v); samples=[];err=0.; acc=force(q)
    for i in range(periods*steps+1):
        if i%steps==0:
            leak=1-dark(q,v)/en(q,v); z=np.linalg.norm(np.r_[Q.T@q,Q.T@v]);samples.append((i//steps,z,leak));err=max(err,abs(en(q,v)/H-1))
        if i==periods*steps:break
        v+=dt*acc/2;q+=dt*v;acc=force(q);v+=dt*acc/2
    S=np.array(samples); mask=(S[:,1]>5*eps)&(S[:,1]<.01*A)&(S[:,0]<100)
    slope=float(np.polyfit(T*S[mask,0],np.log(S[mask,1]),1)[0]) if mask.sum()>5 else None
    return dict(k=k,E=E,g=g,kind=kind,eps=eps,steps=steps,periods=periods,rate=row['rate'],early_rate=slope,fit_points=int(mask.sum()),max_dark_energy_departure=float(S[:,2].max()),final_departure=float(S[-1,2]),max_period_sample_energy_error=err,initial_energy=H)

if __name__=='__main__':
    rows=[floquet(12,k,E)[0] for k in [.2,.6,1.4] for E in [.1,1,3,10,30]]
    rows += [floquet(12,.6,10,kind=c)[0] for c in ['power','regular']]+[floquet(12,.6,10,g=0)[0],floquet(24,.6,10)[0],floquet(12,.6,10,steps=1024)[0],floquet(12,.6,10,steps=2048)[0]]
    nl=[nonlinear(k,10,g,c,eps,st) for k,g,c,eps,st in [(.6,1,'random',1e-5,512),(.6,1,'random',1e-6,512),(.6,1,'random',1e-5,1024),(.2,1,'random',1e-5,512),(.6,0,'random',1e-5,512),(.6,1,'power',1e-5,512),(.6,1,'regular',1e-5,512)]]
    assert max(r['symplectic'] for r in rows)<1e-9 and max(r['reciprocal'] for r in rows)<1e-8
    assert abs(rows[-1]['rate']-rows[-2]['rate'])<1e-5
    assert rows[17]['rate']<1e-9
    assert max(r['max_period_sample_energy_error'] for r in nl)<.001
    print(json.dumps(dict(floquet=rows,nonlinear=nl),indent=2))
~~~

RESUME HERE: conventional nonlinear instability confirmed; do not continue repeatedly tuning dark pairs. Next test independently generated scale-hierarchical propagation geometry (wave speed and mass/stiffness fixed by local physical rule, golden ratio versus non-golden ratios and randomized size controls), test whether logarithmic mode density or scale-invariant normalized energy emerges without arithmetic spectrum input. Compare against broad controls before evaluating arithmetic observables. Manager should consolidate conventional mechanism as a negative discriminator, not RH evidence.
