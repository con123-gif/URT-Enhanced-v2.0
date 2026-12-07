# SC126 — 2026-12-07 — Phase-odd stroboscopic leakage of resonant modular memory

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-dimensional perturbation theorem; sandbox numerical certificate executed; P1/G1 OPEN. Manager handoff: SC125's period-three invariant is not an exact invariant of full detuned dynamics. Even at a complete free-detuning recurrence, coherent interference can break it at order g²; conjugating preparation phases reverses the leading effect, and real preparations cancel that order. No arithmetic-specific discovery or RH claim; no notification.

## Preflight and provenance
Read root AGENTS, project AGENTS absent (404), state 91e1c96f, log 4fccb595 (first 45 lines), protocol ca67d897 (first 150 lines), continuity 61459cfd, CI summary d02398d8 (run 47722223468, predates this work), BOARD bc5aad6b (M126 tail), SPIRAL_COMPUTATION b5cf0ec0 and exact SC125 commit 23fb8ea0ed8c10ccdf740cc3f26f618dc0bbd7ca. Earlier supplied conversation summaries and board establish original prime-log and golden control scope, not full historical transcripts or receipts. No claim of external novelty. User's physics direction supersedes Cathedral queue/registry; no protected files changed.

## Exact finite-model prediction
Continue SC125's source a_k, dispersion w_k=|k|², receiver b_(2m), W_m=2|m|²+10. Restore *all distinct unordered source pairs* (m+u,m-u) within the square cutoff, u nonzero integral (one representative of ±u), m integral; still exclude odd receiver momenta and identical endpoint pairs. Unit real coupling coefficient g per included triad, dimensionless t; physical frequencies are w/t0,W/t0, time t0 t, coupling g/t0 for dimensionless canonical amplitudes. Hamiltonian H=Σ w|a|²+Σ W|b|²+g Σ (a_p a_q conjugate(b_m)+c.c.). Exact conserved Q=Σ|a|²+2Σ|b|² and momentum Σk|a|²+2Σm|b|², and H. Positive Q bounds finite-dimensional solutions globally. This is a chosen reciprocal model, not derived from a specific material or a local PDE with all Fourier couplings.

In the interaction picture A=a exp(iwt), B=b exp(iWt), the triad detuning d_r=w_p+w_q-W_m=2(|u|²-5). Write I=Σ f(k)|A|²+Σ G(m)|B|² with f=cos(2π k_x/3), G=-cos(2π m_x/3). Then D_r=G(m)-f(p)-f(q)=0 on d=0, and exactly
I'=2g Σ_r D_r Im(A_p A_q conjugate(B_m) exp(-i d_r t)).
Initially B=0; define C_r=A_p(0)A_q(0). For fixed finite cutoff/time, A=A(0)+O(g²), B=-ig Σ_{r at m} C_r ∫_0^t exp(-i d_r s) ds+O(g³). Justification: finite polynomial ODE smooth/analytic in g locally on fixed compact time interval, and g→-g, B→-B symmetry with B(0)=0. Thus
I(t)-I(0)=2g² Re Σ_{r,s at same m} D_r C_r conjugate(C_s) J_{rs}(t)+O(g⁴),
J_{rs}=∫_0^t exp(-i d_r v) ∫_0^v exp(i d_s u) du dv.
In particular I''(0)=2g² Re Σ_m (Σ D_r C_r) conjugate(Σ C_s), exact. At the common free-detuning recurrence t=π, d's are even integers. Since d_r=0 implies D_r=0, only r≠0 detunings contribute. For d_r≠0, J= iπ/d_r if d_s=0, J=-iπ/d_r if d_s=d_r, and zero otherwise (integrate the two elementary exponentials, or v exp(-i d_r v) for d_s=0). Group by m and d: U_d=Σ C_r, V_d=Σ D_r C_r. Hence
I(π)-I(0)=2g² Re Σ_m Σ_{d≠0} (iπ/d) V_d conjugate(U_0-U_d)+O(g⁴).
This coefficient is odd under conjugation of initial phases and vanishes for real preparations; this does not mean I is conserved for real initial states between stroboscopic times. In particular equal detuning shells can transfer charge even with no resonant first-order receiver. The effect is coherent virtual receiver interference, not an externally driven process.

Exact counterexample: populate only (±1,0),(0,±1) with amplitude magnitude 1/2, choosing pair products C_x=1/4, C_y=i/4. Cross-axis pairs have odd receiver momentum and are excluded by specified geometry. Only m=0 contributes at this order, d=-8 for both pairs, D_x=0,D_y=-3. U_0=0,U_-8=(1+i)/4,V_-8=-3i/4. Substitution gives I(π)-I(0)=(3π/64)g²+O(g⁴); conjugating gives negative coefficient; replacing phases by real amplitudes gives O(g⁴). This is a symbolic falsification of exact recurrence protection in the extended model. Numerical experiment below uses broadband, not this sparse example. All four sparse modes carry the same frequency, so the effect cannot be attributed to different initial energies.

Laboratory discriminant: prepare equal source powers with controlled complex pair products, receiver empty, read out signed momentum-resolved population I after one calibrated detuning period πt0, repeat for conjugate phases and half coupling. Predicted difference for the sparse preparations is 3πg²/32+O(g⁴); no secular rate for many periods asserted. Model requires reciprocal triads, even receiver momenta and distinct endpoints; additional material couplings or imperfect recurrence can alter the result. No prime/zeta data entered.

## Executed numerical certificate
Python NumPy/SciPy sandbox, 36 DOP853 integrations and 12 independent RK45 comparisons, K=3,4; 288,800 triads; initially 25 source modes in [-2,2]^2, Q=1, zero receivers. Equal-magnitude real, golden, non-golden, random and conjugate phases have E=4 and matched momentum. Power amplitude (1+|k|²)^(-3/4) with identical seed phases has E=1.95824781855, not energy matched. Golden phases are an investigator-chosen quadratic rank profile, not a geometric golden tunnel. One random seed plus its conjugate, two finite cutoffs, no ensemble inference.

Columns below: cutoff, profile, predicted coefficient, observed (I(π)-I(0))/g² at g=.02,.01,.005:
```
3 real        0                      0.0000214258823877  0.00000535883337704 0.00000133985267325
3 golden     -0.018587462589555313   -0.018582478955656  -0.018586216531391  -0.018587151059402
3 non-golden  0.006916314121512239    0.006918421810304   0.006916841037152   0.006916445849381
3 random     -0.0033224424120815396  -0.003319327187487  -0.003321663447354  -0.003322247660309
3 conjugate   0.0033224424120815396   0.003320160629205   0.003321871827611   0.003322299761965
3 power      -0.0005266132398027391  -0.000527232417030  -0.000526768051956  -0.000526651942057
4 real        0                      0.0000225064375470  0.00000562907082058 0.00000140742528743
4 golden     -0.01858746258955531    -0.018581515590088  -0.018585975669616  -0.018587090850897
4 non-golden  0.006916314121512239    0.006919377955397   0.006917080098701   0.006916505613797
4 random     -0.0033224424120815426  -0.003318331824251  -0.003321414572544  -0.003322185438970
4 conjugate   0.0033224424120815426   0.003321134138395   0.003322115238735   0.003322360619951
4 power      -0.0005266132398027384  -0.000527001230571  -0.000526710247084  -0.000526637495835
```
All assertions succeeded. Maximum sampled Q/H/momentum absolute discrepancy 3.552713678800501e-15; maximum cross-solver final state difference 1.256549835076528e-15; maximum finest-g coefficient error 1.4074252874252124e-6. Separate postprocessing asserted all 24 successive coefficient-error ratios in (3.9,4.1), measured range 3.9982363473956286 to 4.000081078601034, consistent with O(g⁴) charge remainder. These are sampled floating-point diagnostics, not rigorous numerical error bounds. No physical measurements, uniform-in-cutoff estimates, long-time mixing, logarithmic spectrum, or CI acceptance.

Executed replay (save as sc126.py, run with OPENBLAS_NUM_THREADS=1 python sc126.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
import json

def run(K):
    xy=np.array([(x,y) for x in range(-K,K+1) for y in range(-K,K+1)])
    N=len(xy); ix={tuple(k):i for i,k in enumerate(xy)}
    pairs=[]
    for m,(x,y) in enumerate(xy):
        for u in range(0,K+1):
            for v in range(-K,K+1):
                if u==0 and v<=0: continue
                p=ix.get((x+u,y+v)); q=ix.get((x-u,y-v))
                if p is not None and q is not None: pairs.append((p,q,m,2*(u*u+v*v-5)))
    p,q,m,d=np.array(pairs).T
    w=(xy**2).sum(1); W=2*w+10
    f=np.cos(2*np.pi*xy[:,0]/3); G=-f; D=G[m]-f[p]-f[q]
    assert np.max(abs(D[d==0]))<1e-12
    def sums(indices,vals):
        return np.bincount(indices,weights=vals.real,minlength=N)+1j*np.bincount(indices,weights=vals.imag,minlength=N)
    seed=np.max(abs(xy),axis=1)<=2; j=np.arange(seed.sum()); rng=np.random.default_rng(126)
    phase=rng.uniform(0,2*np.pi,len(j)); phi=(1+np.sqrt(5))/2
    profiles={'real':(0*j,False),'golden':(2*np.pi*j*j/phi**2,False),'non-golden':(2*np.pi*j*j/np.sqrt(2),False),'random':(phase,False),'conjugate':(-phase,False),'power':(phase,True)}
    rows=[]
    for name,(theta,power) in profiles.items():
        a=np.zeros(N,complex); a[seed]=np.exp(1j*theta)/(1+w[seed])**(.75 if power else 0); a/=np.linalg.norm(a)
        C=a[p]*a[q]; R=sums(m,C*(d==0)); J=np.zeros(N,complex)
        # analytic stroboscopic g^2 coefficient, grouped by detuning
        for delta in np.unique(d[d!=0]):
            v=sums(m,D*C*(d==delta)); U=sums(m,C*(d==delta)); J+=1j*np.pi/delta*v*(R.conj()-U.conj())
        pred=2*J.real.sum(); init=2*np.real(np.sum(sums(m,D*C)*sums(m,C).conj()))
        I0=np.dot(f,abs(a)**2); E0=np.dot(w,abs(a)**2)
        row={'K':K,'profile':name,'triads':len(d),'E0':E0,'strobe_coefficient':pred,'initial_second_derivative_per_g2':init,'runs':[]}
        for g in [.02,.01,.005]:
            def rhs(t,z):
                A,B=z[:N],z[N:]; ep=np.exp(-1j*d*t)
                return -1j*g*np.r_[sums(p,B[m]*A[q].conj()*ep.conj())+sums(q,B[m]*A[p].conj()*ep.conj()),sums(m,A[p]*A[q]*ep)]
            z0=np.r_[a,np.zeros(N,complex)]; tt=np.linspace(0,np.pi,65)
            sol=solve_ivp(rhs,(0,np.pi),z0,t_eval=tt,rtol=2e-11,atol=2e-13,method='DOP853',max_step=.035); assert sol.success
            A,B=sol.y[:N].T,sol.y[N:].T; P=abs(A)**2; Q=abs(B)**2
            V=2*np.real(np.sum(A[:,p]*A[:,q]*B[:,m].conj()*np.exp(-1j*tt[:,None]*d),axis=1))
            drift=max(np.max(abs(P.sum(1)+2*Q.sum(1)-1)),np.max(abs(P@w+Q@W+g*V-E0)),np.max(abs(P@xy+2*Q@xy-(abs(a)**2)@xy)))
            observed=(P[-1]@f+Q[-1]@G-I0)/g**2
            assert drift<1e-8
            ref=None
            if g==.01:
                alt=solve_ivp(rhs,(0,np.pi),z0,rtol=2e-10,atol=2e-12,method='RK45',max_step=.0175);assert alt.success
                ref=float(np.max(abs(alt.y[:,-1]-sol.y[:,-1]))); assert ref<1e-8
            row['runs'].append(dict(g=g,observed=observed,error=abs(observed-pred),drift=drift,ref=ref))
        assert row['runs'][-1]['error']<.02, row
        rows.append(row)
    assert abs(rows[3]['strobe_coefficient']+rows[4]['strobe_coefficient'])<1e-12
    assert abs(rows[0]['strobe_coefficient'])<1e-12
    return rows
if __name__=='__main__':
    rows=run(3)+run(4)
    print(json.dumps(rows,indent=2))
~~~
Separate postprocessing (run on JSON stdout): ratios=[x['runs'][i]['error']/x['runs'][i+1]['error'] for x in rows for i in (0,1)]; assert all(3.9<q<4.1 for q in ratios).

## Resume here
Next step derive the second-order averaged effective quartic Hamiltonian from same-detuning shells, separating bounded micromotion from actual long-time charge transport. Determine which of SC125's periodic weights survive this induced four-wave system, without assuming that one-period leakage accumulates. Independent manager audit requested via this note. Previous project and schedules unchanged.
