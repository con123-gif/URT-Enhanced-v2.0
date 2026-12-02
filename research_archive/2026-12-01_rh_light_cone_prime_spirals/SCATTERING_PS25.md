# PS25 — 2026-12-02: arithmetic multiport interference and exact nonarithmetic wave-network control

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the squarefree-cover scattering identity and matched relative-observable control. P1 OPEN. Independent manager audit requested. Preflight read AGENTS (8db0201d), CONTINUITY_PROTOCOL (61459cfd), BOARD (84d09393e1ad40c265b0e2129ca1a9ec0e1e5a5d), PS24 (3db7654c49fd5dcbbe8f3d467780405f78b983e6), PS12 (earlier two-tone single-cusp observable). Prior PS24 retires generic slow rotor as standalone selector. Although board M29 still suggests frozen cavity torque, chose this distinct arithmetic-sensitive multiport observable in accordance with the latest user directive and PS24 resume; manager can reconcile. Earlier full transcripts, all intervening specialist notes and unrelated Cathedral logs not exhaustively recovered. No old gates, schedules or protected workflow changes. No priority claim for known Eisenstein scattering formulas; useful background: Huxley formulas summarized in https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.12349 section 2.7, cusp normalization in https://link.springer.com/article/10.1007/s00208-023-02671-1 section 2.6.

## Physical model and exact derivation

Scalar lossless waves on the complete squarefree-level modular cover Gamma_0(N) of PSL(2,Z), N a squarefree integer, curvature -1/ell^2. This is a prescribed discrete gluing, not autonomous geometry. Dimensionless time c_wave t_phys/ell, dimensionless frequency omega=sqrt(k^2+1/4). Use exp(+i omega t), incoming cusp wave proportional to y^(1/2+ik), outgoing y^(1/2-ik), with every cusp scaled to horizontal period one and the same dimensionless reference height Y. Cusp Fourier modes other than constant are evanescent at infinity. Flux is proportional to k*omega times squared coefficient, common to all channels; normalize to unit incident energy flux. Full wave energy is conserved. For s=1/2+ik and k>0 the flux scattering matrix is unitary.

Let E(z,s) be the base modular Eisenstein series, with constant term y^s+Phi(s)y^(1-s), Phi(s)=Lambda(2s-1)/Lambda(2s), Lambda(s)=pi^(-s/2) Gamma(s/2) zeta(s). For every d|N, E(dz,s) is Gamma_0(N)-invariant: conjugate any integer matrix with lower-left entry divisible by N by diag(d,1), obtaining integer determinant-one matrix. Squarefree-level cusps can be represented by 1/e for e|N, width w=N/e. For an integral matrix with first column (1,e), normalized scaling is that matrix times diag(sqrt(w),1/sqrt(w)). The map z->d z sends this cusp to d/e; reducing that rational by g=gcd(d,e) and mapping it back to infinity by an integral determinant-one matrix gives height multiplier m_ed=w*g^2/d. In that normalized chart the composed map is upper triangular with lower-left zero and upper-left/lower-right ratio m_ed, so the modular Fourier constant term becomes m_ed^s y^s + Phi(s)m_ed^(1-s)y^(1-s). This follows first at Re s>1 then by continuation. At non-exceptional s the linear combination of E(dz,s) that gives a prescribed incoming coefficient has outgoing coefficient Phi(s) B A^-1, with A_ed=m_ed^s, B_ed=m_ed^(1-s); uniqueness of the constant outgoing term follows by cusp radiation/flux uniqueness on the real continuum (any ambiguity by a square-integrable eigenfunction has zero constant terms). Alternatively for Re s>1, uniqueness follows from nonnegative Laplacian at negative spectral value for real s>1; continue meromorphically. Equal reference height contributes scalar Y^(-2ik).

Order d by bits of its prime divisors, order e=N/d by corresponding bits. Then each factor p contributes multiplier p when its row and column bits differ and 1 otherwise. Thus A=tensor_p (I+p^s X), B=tensor_p (I+p^(1-s) X), X the two-port swap. A is invertible at s=1/2+ik since |p^s|=sqrt(p)>1. Exact matrix:
S_N(k)=Y^(-2ik) Phi(s) tensor_p M_p(k),
M_p=(I+p^(1-s) X)(I+p^s X)^(-1).
The common scalar has modulus one on the real continuum and is the only place the base zeta scattering phase enters. M_p diagonalizes in symmetric/antisymmetric basis H, with eigenvalues (1 +/- p^(1-s))/(1 +/- p^s). They have unit modulus. The transmission probability from one bit port to the other is
T_p(k)=4p sin^2(k log p)/[(p-1)^2+4p sin^2(k log p)].
It vanishes at k=m*pi/log p; the maximum is 4p/(p+1)^2. For one-port drive, N squarefree, joint outgoing bit probabilities exactly factorize, so connected distinct-bit correlations vanish. There is no emergent interaction between distinct prime divisors in these one-frequency intensities. The measured physical angular frequencies of the positive-k notches are (c_wave/ell)*sqrt(1/4+(m*pi/log p)^2). Neither a fitted frequency nor an RH hypothesis was used.

## Exact passive control and identifiability obstruction

Set x=exp(-ik L), r=1/sqrt(p), L=log p. The eigenvalues of M_p are x(x+r)/(1+r*x) and x(x-r)/(1-r*x). A generic two-port lossless junction with real orthogonal scattering [[t,sqrt(1-t^2)],[sqrt(1-t^2),-t]] and a return path x has reflected amplitude (t+x)/(1+t*x): b=sqrt(1-t^2)u-t*x*b, a=t*u+sqrt(1-t^2)*x*b. Its instantaneous flux identity is |a|^2+|b|^2=|u|^2+|x*b|^2. Add an external phase path x to each eigenchannel, use t=+r and -r and mix with real H before/after. This reproduces M_p exactly. Arbitrary continuous L>0 and 0<r<1 are allowed; no arithmetic constraint in this network. One can physically realize the scattering junction as a scale-invariant self-adjoint massive scalar wave graph vertex: impose Dirichlet on the minus eigenspace of the symmetric orthogonal junction matrix and Neumann on the plus eigenspace. Incoming/outgoing amplitudes then obey that junction matrix, boundary energy flux sums to zero. Reciprocal four-port mixers realize the real H basis change. Equal massive wave dispersion on every segment retains omega^2=k^2+1/4; a closed branch round trip of length L and external round trip of length L supplies each x. In causal Laplace variable P the propagation factor is exp(-L sqrt(P^2+1/4)) with Re square root >0 for Re P>0. Loop denominator 1+t*x cannot vanish there as |t|<1. This is a passive stable relative scattering network, not an asserted realization of the base Phi(s). Cascading stages on different bit pairs realizes the tensor product; no arithmetic oscillator frequencies in the general control. Matching L and r to the cover is a deliberate calibration of a control, not independent emergence.

Consequently at fixed k every measurement invariant under common outgoing phase (intensity, port coherence b_i conj(b_j), even arbitrary coherent incident vectors) is identical for the modular cover and this wave-network control. Exact equality holds at all k>0 for these observables. Such measurements cannot distinguish ANY two common scalar phases of modulus one, including the zeta scattering phase and a nonarithmetic delay. Cross-frequency interferometry with a calibrated phase reference, or an independent absolute group delay, can distinguish them and is outside this no-go. No claim of equality of total spectra, common time response, geometries, or broad physical RH hypothesis. The arithmetic factors here encode chosen cover degrees; not spontaneous. PS12's common phase receiver remains an independent observable. This is an exact falsification of the narrower inference that multiport intensity notch statistics or relative phase alone can identify zeta scattering or its resonances. These known congruence identities yield a concrete measurement design and control, not new fundamental physics.

## Executed numerical checks

Local Python NumPy, OPENBLAS_NUM_THREADS=1, /tmp/ps25.py exit 0. Enumerate primitive bottom rows modulo N up to units, apply translation (a,b)->(a,b+a), and count cycles without supplying factorization to this geometry enumeration. Results (width multiset, total sheets):
N=2 [1,2],3; 3 [1,3],4; 4 [1,1,4],6; 5 [1,5],6; 6 [1,2,3,6],12; 9 [1,1,1,9],12; 10 [1,2,5,10],18; 15 [1,3,5,15],24; 30 [1,2,3,5,6,10,15,30],72. N=4,9 non-squarefree controls demonstrate why squarefree tensor theorem cannot be blindly applied to prime powers.
For 7 squarefree levels x 257 real k values in [.05,32], direct geometry-derived matrix solve vs independently iterated junction feedback (100 iterations) max matrix disagreement 4.613e-14, max unitarity defect 3.331e-15, local junction flux error 5.330e-15. Positive first notch k=4.53236014,2.85960087,1.95198127,1.61445926 for p=2,3,5,7; transmission maxima .88888889,.75,.55555556,.4375. Notch residual <9e-31 at analytic k. Generic power-law L=j^.7 with r=.43 (8 cases), and 16 seeded random (L,r) in [.4,3]x[.15,.75], same 257 frequencies: iterative vs generic closed form max error 5.593e-14, flux/unitarity max defect 1.919e-13. Random coherent 8-port inputs and independently chosen common scalar phases, 257 k, density-matrix invariance residual 1.152e-16. Numerical frequency-domain test of boundary/junction relations, NOT independent PDE computation of full modular S, time-domain graph simulation, physical apparatus, or empirical experiment. No interval-certified error or CI run. The exact theorem is independent of these finite checks.

Physical test: calibrate c_wave/ell independently from dispersion, use equal reference cusp heights, inject one port or coherent superposition and measure normalized port flux and coherences across k. Compare to the generic graph control and add calibrated external phase reference to test common Phi. Finite walls, losses, additional open channels, imperfect mixers, unequal reference planes and material dispersion must be calibrated; only matched ideal lossless models give exact equality. The squarefree bit tensor predicts zero connected bit correlations for a single definite input, not for arbitrary entangled input.

## Reproduction (executed local Python)
```python
import numpy as np
from math import gcd
from itertools import product
from functools import reduce

def cusp_widths(N):
    units=[u for u in range(N) if gcd(u,N)==1]
    def canon(a,b):return min(((u*a)%N,(u*b)%N) for u in units)
    pts={canon(a,b) for a,b in product(range(N),repeat=2) if gcd(gcd(a,b),N)==1}
    rem=set(pts); widths=[]
    while rem:
        a,b=min(rem); q=(a,b); n=0
        while q in rem:
            rem.remove(q); n+=1;q=canon(q[0],q[1]+q[0])
        assert q==(a,b);widths.append(n)
    return sorted(widths),len(pts)

def factors(N):
    p=[]
    for d in range(2,N+1):
        if N%d==0:
            p.append(d);N//=d
            assert N%d!=0
    assert N==1
    return p

def kron(xs):return reduce(np.kron,xs)
I=np.eye(2);X=np.array([[0,1],[1,0]]);H=np.array([[1,1],[1,-1]])/np.sqrt(2)

def geom_matrix(N,k):
    ps=factors(N); ds=sorted([int(np.prod([p for p,b in zip(ps,bits) if b],dtype=int)) for bits in product([0,1],repeat=len(ps))]);
    ds=[int(np.prod([p for p,b in zip(ps,bits) if b],dtype=int)) for bits in product([0,1],repeat=len(ps))];es=[N//d for d in ds]
    m=np.array([[(N/e)*gcd(d,e)**2/d for d in ds] for e in es]);s=.5+1j*k;A=m**s;B=m**(1-s)
    return np.linalg.solve(A.T,B.T).T

def feedback(k,L,r):
    x=np.exp(-1j*k*L); b=np.zeros((2,),complex); t=np.array([r,-r]);c=np.sqrt(1-t*t)
    for _ in range(100):b=c-t*x*b
    a=t+c*x*b
    res=np.max(np.abs(np.abs(a)**2+np.abs(b)**2-1-np.abs(x*b)**2))
    return H@np.diag(x*a)@H.T,res

def analytic(k,L,r):
    x=np.exp(-1j*k*L);return H@np.diag([x*(x+r)/(1+r*x),x*(x-r)/(1-r*x)])@H.T

if __name__=='__main__':
    for N in [2,3,4,5,6,9,10,15,30]:
        ws,count=cusp_widths(N); print('cycles',N,ws,count)
        if N not in [4,9]:
            ps=factors(N);expected=sorted(int(np.prod([p for p,b in zip(ps,bits) if b],dtype=int)) for bits in product([0,1],repeat=len(ps)))
            assert ws==expected
    ks=np.linspace(.05,32,257);err=unit=flux=0.
    for N in [2,3,5,6,10,15,30]:
        ps=factors(N); e=u=0.
        for k in ks:
            M=geom_matrix(N,k);Q=[]
            for p in ps:
                q,f=feedback(k,np.log(p),1/np.sqrt(p));Q.append(q);flux=max(flux,f)
            R=kron(Q); e=max(e,np.max(abs(M-R)));u=max(u,np.max(abs(R.conj().T@R-np.eye(len(R)))))
        err=max(err,e);unit=max(unit,u); print('N',N,'match',e,'unitarity',u)
    print('max',err,unit,flux);assert max(err,unit,flux)<1e-11
    for p in [2,3,5,7]:
        K=np.pi/np.log(p);m=analytic(K,np.log(p),1/np.sqrt(p));mx=abs(analytic(K/2,np.log(p),1/np.sqrt(p))[0,1])**2
        print('notch',p,K,abs(m[0,1])**2,'max',mx); assert abs(mx-4*p/(p+1)**2)<1e-13
    rng=np.random.default_rng(20261202); maxe=maxu=0.
    for L,r in [(float(j)**.7,.43) for j in range(1,9)]+list(zip(rng.uniform(.4,3,16),rng.uniform(.15,.75,16))):
        for k in ks:
            R,f=feedback(k,L,r);maxe=max(maxe,np.max(abs(R-analytic(k,L,r))));maxu=max(maxu,np.max(abs(R.conj().T@R-I)),f)
    print('generic controls',maxe,maxu);assert max(maxe,maxu)<1e-11
    er=0.
    for k in ks:
        M=geom_matrix(30,k);a=rng.normal(size=8)+1j*rng.normal(size=8);a/=np.linalg.norm(a);b=M@a;c=np.exp(1j*rng.uniform(0,2*np.pi))*b
        er=max(er,np.max(abs(np.outer(b,b.conj())-np.outer(c,c.conj()))))
    print('projective measurement phase invariance',er);assert er<1e-12
```

RESUME HERE: projective scattering of squarefree covers is exactly reproducible by generic passive graph; relative port observables cannot isolate zeta phase. No new physics claim. Manager audit requested. Next distinguish full common-phase-sensitive coherent response from such graph controls, specifically test a finite-band phase-sensitive observable with independently derived calibration and no imposed zeta response. Do not repeat generic rotor sweeps. No routine user notification.
