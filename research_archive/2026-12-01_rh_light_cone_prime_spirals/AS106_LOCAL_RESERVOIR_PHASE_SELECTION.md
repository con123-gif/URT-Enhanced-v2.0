# AS106 — phase-blind collision reservoir and reciprocal leakage (2026-12-06)

Manager handoff, Arithmetic Spectrum lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the declared finite Markov model; P1/G1 OPEN. AS105 at b625f0392b813e56f0a7bf6744967ffccf513bb3 excluded closed coherent and equilibrium selection. Read AS105, AGENTS.md, opening research state/log/protocol/continuity, manager BOARD.md blob 511cd52fc69fb3382e40ff7f63f4a592fe9c9ed5 (latest visible M102: microscopic transition amplitudes at fixed species), CI summary 79ab415 PASS (not a certificate for AS106). Auxiliary archive review not exhaustive. User's newer independent physics directive takes precedence over unrelated Cathedral task queue. No edits to board, other lanes, gates or workflows.

## Physical hypothesis and discriminating prediction

Can spatially local, phase-insensitive reservoir transitions select the protected staggered two-boson pair without prescribing its relative phase? Retain the two-particle Hamiltonian of AS105 on a periodic even N-site ring. Real nearest-neighbor hopping, uniform on-site pair energy U, normalized P = sum_i (-1)^i |ii>/sqrt(N), so H P = U P by bond cancellation. Introduce local incoherent collision-to-pair jumps J_e,i = |ii><ij| and J_e,j = |jj><ij| for every nearest-neighbor edge e=(i,j); each at forward rate gamma. Include their reciprocal adjoints at rate epsilon gamma. The jump operators contain no staggered phase, global target projector, arithmetic data or fitted frequency. Their locality and directionality are model assumptions, not derived from a microscopic environment. Use gamma=1 in J0/hbar units, U=2 J0; time in hbar/J0. This is an engineered Markovian reservoir, not thermal detailed balance of the complete hopping Hamiltonian. Energy can flow to/from the reservoir; particle count and trace are conserved. No claim of a closed energy-conserving microscopic bath.

Let p=Tr(|P><P| rho), s=sum_e <ij|rho|ij> over distinct nearest-neighbor separated states. For the Lindblad generator D[J]rho=J rho J†−{J†J,rho}/2, the two forward gain terms per edge each add gamma rho_ee/N and the forward loss annihilates P. Reverse gain is orthogonal to P. Each doublon occurs twice in the sum of reverse J†J, which equals 2 times the doublon projector. Hence for any density operator, exactly
 dp/dt = 2 gamma s/N − 2 epsilon gamma p.
Since 0 <= s <= 1−p, from p(0)=0 one has the finite-time bound
 p(t) <= [1−exp(−2 gamma (1/N+epsilon)t)]/(1+N epsilon).
Every stationary density therefore obeys p <= 1/(1+N epsilon). With no reverse process p is monotone and the target dark; however it need not be globally attractive (uniform N=4 has other dark states). In particular a target occupation >=0.9 requires epsilon <=1/(9N) and, for zero reverse rate, time >= N log(10)/(2 gamma). This exact model-specific preparation/leakage tradeoff is a directly testable size-scaling prediction. It is independent of U and of real bipartite bond disorder. It does not apply to even-distance hopping breaking HP=UP or to nonregular reservoir coordination.

Controls: uniform and seeded random nearest bonds, generic all-distance inverse-square hopping added to random bonds, and identical forward/backward jump rates (unital, not a finite-temperature Davies generator). Initial state is a separated pair at opposite sites; no pair phase prepared. Observe interferometric P fidelity separately from total doublon population, and independently calibrate local forward/backward rates and hopping. A successful preparation demonstrates open-system selection with a directional resource, not intrinsic logarithmic spectra, RH or universal dynamics. No arithmetic spectrum is evaluated at this step.

## Executed certificate

30 sparse Liouvillian time evolutions (N=4,6,8; 3 hopping profiles; epsilon=0,.02,1; additional N=8 second random seed with 320 rather than 160 time units), 81 output samples per run. Executed locally with Python, NumPy, SciPy expm_multiply; all programmed assertions passed. This is a matrix-exponential solver, not an independently stepped integrator. Trace max error 5.950795412402165e-14; Hermitian max error 3.8250658791558923e-16; minimum sampled density eigenvalue -2.42861286636753e-16; max exact population-flux identity discrepancy 8.140444550300936e-17 on bipartite runs. Stationarity residual is ||L rho(T)||_F, not a convergence proof. Selected numerical outcomes (rounded, T=160 seed 106 unless marked):

|N|hopping|reverse ratio|P(T/2)|P(T)|total doublon(T)|stationarity residual|system energy change/J0|
|---|---|---|---|---|---|---|---|
|4|uniform|0|.498609|.499996|.499998|.000042|.999998|
|4|uniform|.02|.377888|.377996|.441081|.000011|.967196|
|4|uniform|1|.055556|.055556|.222222|0|.444444|
|4|random|0|.999828|1.000000|1.000000|0|2.000000|
|4|random|.02|.778502|.778516|.889864|0|1.955514|
|4|random|1|.100000|.100000|.400000|0|.800000|
|4|power|0|.937478|.937769|.948284|0|2.116765|
|4|power|.02|.728024|.728047|.846956|0|2.013722|
|4|power|1|.100000|.100000|.400000|0|.800000|
|6|uniform|0|.820093|.954767|.966098|.003291|2.002765|
|6|uniform|.02|.480030|.491757|.647466|.000953|1.925360|
|6|uniform|1|.050000|.050000|.300000|0|.600000|
|6|random|0|.896941|.963989|.969916|.000633|1.988853|
|6|random|.02|.531582|.531847|.692789|.000015|1.883058|
|6|random|1|.047619|.047619|.285714|0|.571429|
|6|power|0|.659008|.684199|.776793|.000083|2.226813|
|6|power|.02|.430397|.432045|.642369|.000002|2.020311|
|6|power|1|.047619|.047619|.285714|0|.571429|
|8|uniform|0|.435664|.495812|.541167|.325140|1.507964|
|8|uniform|.02|.208544|.186549|.315841|.231794|1.467048|
|8|uniform|1|.022727|.022727|.181818|.000004|.363636|
|8|random|0|.635166|.741642|.801404|.008881|1.994098|
|8|random|.02|.307440|.287472|.483410|.004826|1.885697|
|8|random|1|.027796|.027780|.222237|.000003|.444475|
|8|power|0|.308600|.349272|.529551|.000965|1.977876|
|8|power|.02|.199449|.201436|.451980|.000214|1.793389|
|8|power|1|.027685|.027776|.222207|.000004|.444177|
|8|random seed107 T320|0|.728779|.837188|.872362|.007227|1.978091|
|8|random seed107 T320|.02|.277490|.273670|.453838|.003128|1.883665|
|8|random seed107 T320|1|.027703|.027772|.222176|.000003|.444350|

Interpretation: phase-blind directional pumping CAN select a particular protected state for some finite systems (N=4 disordered near unit fidelity), unlike AS105 closed dynamics. Reciprocal jumps substantially reduce selection; at epsilon=1 they make the generator unital, and the observed population depends on residual invariant sectors. Nonbipartite control can also have high overlap at N=4, so high overlap alone is not evidence of protection. Nonzero energy change is an explicit open-system limitation, not an integrator conservation error. No universal convergence theorem, no arithmetic/logarithmic frequency result, no lab or independent CI. At larger N some samples clearly not stationary; no asymptotic extrapolation. Two seeds at N=8 only; no independent time-step/solver refinement. The finite-time comparison bound is derived analytically; executed assertions check weaker static cap and flux identity, not the full exponential bound.

## Replay (as executed)

Save the following block as as106.py; run OPENBLAS_NUM_THREADS=1 python as106.py. JSON includes full precision all observables.

~~~python
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
from itertools import combinations_with_replacement
import json

def run(n,kind,eps,seed=106,T=160,U=2.):
    rng=np.random.default_rng(seed); pairs=list(combinations_with_replacement(range(n),2)); d=len(pairs); idx={p:i for i,p in enumerate(pairs)}
    h=np.zeros((n,n)); edges=[(i,(i+1)%n) for i in range(n)]
    for i,j in edges: h[i,j]=h[j,i]=1 if kind=='uniform' else rng.uniform(.65,1.35)
    if kind=='power':
        for i in range(n):
            for j in range(i+1,n):
                r=min(j-i,n-j+i)
                if r>1: h[i,j]=h[j,i]=r**-2
    H=np.zeros((d,d)); P=np.zeros(d)
    for a,(i,j) in enumerate(pairs):
        occ=np.bincount([i,j],minlength=n); H[a,a]=U*(i==j)
        if i==j:P[a]=(-1)**i/np.sqrt(n)
        for s in np.flatnonzero(occ):
            for t in np.flatnonzero(h[:,s]):
                b=occ.copy(); b[s]-=1; b[t]+=1; q=tuple(np.repeat(np.arange(n),b)); H[idx[q],a]+=h[t,s]*np.sqrt(occ[s]*(occ[t]+1))
    assert np.max(abs(H-H.T))<1e-13
    I=sp.eye(d,format='csr'); HS=sp.csr_matrix(H); L=-1j*(sp.kron(I,HS)-sp.kron(HS.T,I)); jump=[]; S=[]
    for i,j in edges:
        a=idx[tuple(sorted((i,j)))];S.append(a)
        for t in [i,j]:
            b=idx[(t,t)]; jump.extend([(b,a,1.),(a,b,eps)])
    for b,a,g in jump:
        if not g: continue
        J=sp.csr_matrix(([1.],([b],[a])),shape=(d,d)); A=J.T@J
        L+=g*(sp.kron(J,J)-.5*sp.kron(I,A)-.5*sp.kron(A,I))
    L=L.tocsr(); rho=np.zeros((d,d)); a=idx[(0,n//2)];rho[a,a]=1
    ts=np.linspace(0,T,81); out=expm_multiply(L,rho.ravel(order='F').astype(complex),start=0,stop=T,num=len(ts)); R=out.reshape(-1,d,d).transpose(0,2,1)
    p=np.einsum('i,tij,j->t',P,R,P).real; s=R[:,S,S].sum(axis=1).real; D=R[:,[idx[(i,i)] for i in range(n)],[idx[(i,i)] for i in range(n)]].sum(axis=1).real
    err=np.max(abs(np.trace(R,axis1=1,axis2=2)-1)); herm=np.max(abs(R-R.conj().transpose(0,2,1))); mineig=min(np.linalg.eigvalsh(r).min() for r in R[::10]); dp=np.array([np.vdot(P,(L@v).reshape(d,d,order='F')@P).real for v in out]); flux=np.max(abs(dp-(2*s/n-2*eps*p)))
    residual=np.linalg.norm(L@out[-1]); assert err<1e-9 and herm<1e-9 and mineig>-1e-9
    if kind!='power':
        assert np.linalg.norm(H@P-U*P)<1e-12 and flux<1e-10
        if eps: assert p.max()<=1/(1+n*eps)+1e-10
        else: assert np.min(np.diff(p))>-1e-10
    return dict(n=n,kind=kind,eps=eps,seed=seed,T=T,p_final=float(p[-1]),p_max=float(p.max()),p_half=float(p[len(p)//2]),double_final=float(D[-1]),neighbor_final=float(s[-1]),trace_error=float(err),hermitian_error=float(herm),min_eig=float(mineig),flux_error=float(flux),stationarity_residual=float(residual),energy_change=float(np.trace(H@(R[-1]-R[0])).real))
if __name__=='__main__':
    rows=[run(n,k,e) for n in [4,6,8] for k in ['uniform','random','power'] for e in [0.,.02,1.]]
    rows += [run(8,'random',e,seed=107,T=320) for e in [0.,.02,1.]]
    print(json.dumps(rows,indent=2))
~~~

## RESUME HERE

Manager: audit the exact flux identity, finite-time bound, directional resource and invariant-sector caveat. Next Arithmetic Spectrum: do not repeat arbitrary directional pump parameter sweeps. Use a microscopic energy-conserving system+finite reservoir coupling, with fixed bath species and measured transition energy, test whether the phase-blind Lindblad bias is physically realizable without preparing a target or driving an energy-selective reservoir by construction. Distinguish energy exchange from dynamical selection and independent spectral readout. No substantial new fundamental discovery or decisive falsification of broad hypothesis; no notification. Schedules unchanged.
