# PSI75 — 2026-12-05 — coherent many-arm return and escape, exact delay deficit

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this ideal lossless network only; P1/G1 OPEN. Manager handoff: this is the Spiral Interactions lane's separate supplement; no other owner's files edited. Preflight: read AGENTS.md, continuity 61459cfd, state/log/protocol excerpts 91e1c96f/4fccb595/ca67d897, board 1b52819e (latest P-M87 directs joint return/escape statistics), owned record 63cdcb79 (accessible ending PSI21), and supplied conversation PSI65–74. Attempted to fetch reported PSI74 commit 5a70c5a99e8096a5b835f561791449c601b32; connector returned 422 no commit found. Do not treat the earlier chat's commit or execution receipts as independently verified; preserve records. The present model follows the board's distinct many-channel request rather than relying on the unrecovered PSI74 reciprocal model. Full historical transcripts, supplemental records and unrelated Cathedral archive not exhaustively recovered. No native Cathedral or CI claim. No literature priority: the return-time winding argument is established in unitary recurrence literature, e.g. Grünbaum, Velázquez, A.H. Werner, R.F. Werner, arXiv:1202.3903, published CMP 320 (2013), 543–569, https://arxiv.org/abs/1202.3903 (abstract checked). Below is a particular physical two-port application with an exact arithmetic degeneracy count and a distinct dephased control.

## Model and independently derived prediction
Two identical reciprocal lossless junctions, each connected to its own matched exterior lead and to K parallel internal waveguides joining the two junctions. Flux-normalized instantaneous scattering S=2vv^T-I with v_j>0, sum v_j²=1, j=0 exterior and j=1..K internal. This is the ideal impedance-weighted continuity/Kirchhoff junction (positive weights proportional to admittances), not a random matrix. Delay m_i dt on arm i, positive integer m_i, fixed dt in seconds; ideal nondispersive propagation. Discrete nonoverlapping time-bin pulse of unit energy incident from left at t=0, no later incident field. Each local step is orthogonal; exact outgoing energy plus energy in both directions on internal arms is 1. No drive, prime, zeta, or golden frequencies; lengths and admittances are prescribed physical geometry. Finite delays are integer only because of the discrete pulse-bin idealization.

By exchange symmetry decompose into even/odd port sectors s=+1,-1. Let z be a formal delay variable, D=diag(z^m_i), u=(v_1,...,v_K), r=2v_0²-1. Internal junction block A=-I+2uu^T, exterior coupling b=2v_0 u. For a unit sector incident amplitude, internal arrivals are sD times outgoing internal amplitudes; elimination gives H_s(z)=r+b^T sD(I-A sD)^(-1)b. Sherman–Morrison, or scalar elimination, yields
 L_s(z)=sum_i v_i² s z^m_i/(1+s z^m_i),
 H_s(z)=(r+2 L_s)/(1-2 L_s).
For a left pulse, output amplitudes at left/right are h_L=(h_++h_-)/2 and h_R=(h_+-h_-)/2, where h_s are Taylor coefficients. These give the **joint** detection-time/exit-port distribution P(j,L/R)=|h_L/R(j)|². Prompt reflection at j=0 is included.

Define n_s as cardinality of union over arms of roots z^m_i=-s, counted once. At each distinct root the residue of L_s is z0 times sum of v_i²/m_i over coincident arms, never zero. Let Q_s be the monic polynomial of the distinct roots. Then numerator and denominator of H_s after multiplication by Q_s have no common zero: at a Q_s root, Q_s L_s is nonzero; otherwise their sum is (1+r)Q_s nonzero. Maximum degree n_s because numerator leading coefficient is 1 (L_s tends to sum u_i² at infinity). The denominator has no zeros on the closed disk: away from the Q_s roots, Re L_s<=sum u_i²/2<1/2 (use Re(w/(1+w))<=1/2 for |w|<=1, w!=−1); at the roots denominator is nonzero by residue. On the circle away from these roots, Re L_s=sum u_i²/2, so |r+2L_s|=|1-2L_s|, extending continuously to the roots. Thus H_s is a rational inner function of degree n_s (a finite Blaschke product, including zeros at zero). For completeness: factor its disk zeros out as Blaschke factors, then the remaining analytic nonzero function has constant modulus by maximum principle applied to it and its reciprocal; the coprime rational degree is therefore the number of zeros counted with multiplicity.

Since H_s analytic on a neighborhood of closed disk, termwise Parseval yields sum_j |h_s(j)|²=1 and sum_j j|h_s(j)|²=(1/2pi) integral H_s(e^iθ)^* (1/i)dH_s(e^iθ)/dθ dθ=n_s (winding number). Hence exact coherent joint first moment:
 M_coh = sum_j j[P(j,L)+P(j,R)] = (n_++n_-)/2.
Physical mean delay is dt*M_coh. Each port probability and first moment individually depends on the signed overlap between sectors; the sum does not. No assumption of independently randomized phases. The defect relative to sum_i m_i is half the number of duplicated roots across the two sectors, with multiplicities counted as total minus distinct; trapped dark modes are unexcited by the exterior impulse. This is not a critical-line exponent. For a pair m_i,m_j, common roots of z^m=1 have count gcd(m_i,m_j). Common roots of z^m=-1 have count gcd iff both reduced integers m_i/gcd,m_j/gcd are odd, otherwise zero (Bezout, or simultaneous modular phases). Higher-order overlaps must be counted by union, not pair sums.

Independent incoherent control: replace S by elementwise |S|² acting on intensities, corresponding to independent uniformly randomized incident phases before every scattering event in ensemble expectation. No random-phase assumption in coherent model. Expected total number of arm traversals is vector x satisfying x=b²+B x where B=A elementwise squared. B symmetric, column sums 1-b_i²<1, hence invertible I-B and x=ones since B*ones=ones-b². The counts combine traversals in both directions. Therefore M_deph=sum_i m_i and M_deph-M_coh>=0 independently of admittances, with strict deficit for K>=2 (all arms share z=1 in odd sector). Both models conserve energy including escaped energy. An independent port/time constraint: if all m_i have identical 2-adic valuation a, each traversal changes side and increments time/2^a by an odd integer. Reflection occurs only at even time/2^a and transmission only at odd; support is exactly constrained, although some permitted amplitudes can cancel. This is ordinary topology and congruence, not prime selection.

## Executed physical-model certificate
Local Python NumPy/Numba, OPENBLAS_NUM_THREADS=1 python /tmp/psi75.py, final exit 0. 19 geometry/admittance configurations, 38 independent deterministic simulations (coherent and exact ensemble-mean randomized-phase control), 120000 time bins each. Exact root unions computed independently via Fraction; parity support checked; both port energy/moments and parity-resolved moments checked. Golden-rounded geometric delays, Fibonacci, integer square power law, dyadic ladder, mixed/common parity and five seeded random geometries, plus five randomized positive admittance controls. All final assertions passed; maximum sampled cumulative energy+stored-energy discrepancy 5.873079800267078e-14. Initial 20000-bin run failed convergence on square delays [1,4,9,16] (residual stored energy 1.1662005283864565e-9; truncated mean 26.49997449 vs 26.5); extended all windows rather than relax acceptance. This is a finite numerical check, not interval certification.

Equal admittances, examples (left/right escape probabilities; left/right unnormalized first moments; total prediction):
- [1,1,1]: coherent (.4,.6); (.32,.68); 1. Incoherent (.57142857,.42857143); (1.46938776,1.53061224); 3.
- Fibonacci [2,3,5,8]: coherent (.61405792,.38594208); (6.7946802,8.7053198); 15.5. Incoherent (.65217391,.34782609); (8.93194707,9.06805293); 18.
- [1,2,4,8]: coherent (.77015281,.22984719); (7.59336889,3.90663111); 11.5. Incoherent (.65217391,.34782609); (7.44328922,7.55671078); 15.
- [2,3,4,7,11] (rounded phi powers): coherent (.72877116,.27122884); (12.38011554,11.11988446); 23.5. Incoherent (.70588235,.29411765); (13.4532872,13.5467128); 27.
- Random positive weights on same Fibonacci geometry: coherent (.58534283,.41465717); (7.09393329,8.40606671); 15.5. Incoherent (.60931038,.39068962); (8.89667631,9.10332369); 18.
The joint split changes with admittance although total moment is fixed by geometry/coherence. No special golden behavior.

Exact replay (final window):
~~~python
import numpy as np
from fractions import Fraction
from numba import njit
@njit
def impulse(m,S,N,coherent):
    k=len(m); a=np.zeros((2,k,N));out=np.zeros((2,N));res=np.zeros(N)
    for t in range(N):
        for side in range(2):
            x=np.zeros(k+1)
            if side==0 and t==0:x[0]=1
            for i in range(k):
                if t>=m[i]:x[i+1]=a[1-side,i,t-m[i]]
            y=S@x;out[side,t]=y[0]
            for i in range(k):a[side,i,t]=y[i+1]
        stored=0.
        for side in range(2):
            for i in range(k):
                for j in range(max(0,t-m[i]+1),t+1):
                    z=a[side,i,j];stored+=z*z if coherent else z
        res[t]=stored
    return out,res
def union(m,s):
    return len({Fraction(2*j+(s==1),2*int(d)) for d in m for j in range(d)})
def run(m,w,N=120000):
    m=np.array(m,dtype=np.int64);v=np.sqrt(w/np.sum(w));S=2*np.outer(v,v)-np.eye(len(v));t=np.arange(N);err=[]
    for c in [True,False]:
        o,R=impulse(m,S if c else S*S,N,c);P=o*o if c else o
        err.append(max(abs(np.cumsum(P.sum(axis=0))+R-1)))
        probs=P.sum(axis=1);means=P@t
        pred=(union(m,1)+union(m,-1))/2 if c else sum(m)
        assert max(err)<1e-8 and abs(probs.sum()-1)<1e-9 and abs(means.sum()-pred)<2e-6,(m,c,means,pred,R[-1])
        if c:
            parity=[int(d)&-int(d) for d in m]
            if len(set(parity))==1:
                q=parity[0];assert P[0,(t//q)%2==1].sum()+P[1,(t//q)%2==0].sum()<1e-20
            plus=o[0]+o[1];minus=o[0]-o[1]
            assert abs(np.dot(t,plus**2)-union(m,1))<4e-6 and abs(np.dot(t,minus**2)-union(m,-1))<4e-6
        print(list(m),c,'P',probs,'M',means,'pred',pred,'balance',err[-1])
    return max(err)
if __name__=='__main__':
    rng=np.random.default_rng(751205);phi=(1+np.sqrt(5))/2
    ms=[[1,1,1],[2,3,5,8],[2,4,6,8],[1,3,5,7],[2,6,10],[1,2,4,8],[3,4,5,6],list(np.rint(phi**np.arange(1,6)).astype(int)),list(np.arange(1,5)**2)]
    ms += [list(rng.integers(1,11,size=4)) for _ in range(5)]
    errors=[]
    for m in ms:errors.append(run(m,np.ones(len(m)+1)))
    for m in ms[:5]:errors.append(run(m,rng.uniform(.5,2,len(m)+1)))
    print('configurations',len(errors),'max balance',max(errors))
~~~

Physical test: build two identical impedance junctions with multiple calibrated nondispersive paths; inject a short nonoverlapping coherent pulse, record both exterior energies as functions of actual time and integrate first moments. Vary admittances at fixed delays, then add independently randomized phase shifters and compare ensemble mean. The dephased case is an ensemble mean, not a claim about individual phase realizations. Quantization in units dt is imposed by commensurate paths and chosen bin pulse; finite bandwidth, finite loss and near (not exact) commensurability can smear the ideal result. No dynamical geometry selection, independently calibrated laboratory evidence, zeta modes or fundamental RH law. No user-facing discovery notification justified.

RESUME HERE / manager handoff: joint exit/time statistics distinguish coherence from mode-count inference and give exact arithmetic degeneracy via root unions, rather than prime-log selection. Next investigate what a small continuously varied physical delay mismatch does to the coherent delay deficit at fixed pulse width and observation duration, using actual two-port waveform and comparing dephased control; avoid redoing previous two-arm resonance counts. Preserve all earlier records, gates, workflows and schedules.
