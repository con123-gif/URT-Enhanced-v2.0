# P-Z117 — protected exchange spectrum and noncommuting return-tail limits
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this ideal Hamiltonian; P1/G1 OPEN. Manager audit requested, no user notification: known central-spin physics and scoped discriminator, not a new fundamental law.

Preflight: AGENTS.md read; docs/RESEARCH_STATE.md, separate Cathedral log and RESEARCH_PROTOCOL.md, continuity protocol, latest BOARD M123 and ZERO_EXCLUSION.md searched; previous P-Z116 exact commit b6848a33434ec988daf61934afc64a9e27e9ce31 fetched. M123 assigns protected degeneracy with energy exchange. P-Z116 ideal Bose trace cycles match arithmetic partition but two-mode real dynamics have one line. P-Z114 collective frequency conversion protects pump cancellation, not temporal spectrum. No central-spin experiment located in searched board or lane records. Conversation recovery 1 Dec 06:23, 13:11, 14:15 and 14:42 confirms H(s)=xi(s)/((s+1)xi(s+1)), tail target and resolved fixed-denominator decay; unresolved high-denominator signed cancellation. Historical recovery is partial, not exhaustive all auxiliary files. Cathedral CI summary at 21:10:26Z run 47700082166 predates this work and says four ARFs not derived. No changes to old queue, gates, board or protected workflows. Central-spin Hamiltonian and exact dynamics are established physics: Bortz/Stolze (2007) https://doi.org/10.1088/1742-5468/2007/06/P06018 and Nepomechie/Guan (2018) https://arxiv.org/abs/1810.03937. No novelty claim for the model or revival phenomenon.

## Independently specified Hamiltonian and actual exchange
N spin-1/2 bath spins I_j and central spin S; spin operators dimensionless (Pauli/2). Physical energy Hphys=hbar[g sum_j c_j S·I_j + Omega (S_z+sum_j I_jz)], g>0 angular frequency, sum c_j²=1, positive c_j. Prepare central up, bath maximally mixed; a common field can assign physical Zeeman energy to the spins but commutes with the exchange Hamiltonian and does not change populations. Total angular momentum vector is conserved under exchange, total z under full Hphys. Interaction energy conserved separately since it commutes with common field. Individual central and bath Zeeman energy changes are opposite and nonzero when central flips: Delta E_c=-hbar Omega P_down, Delta E_b=+hbar Omega P_down. This is real exchange, not equilibrium permutation cycles. Dimensionless time t=g t_phys. No primes, phi, zeta or fitted parameters.

For equal c=1/sqrt(N), bath I² also commutes with Hamiltonian. In bath spin j,m multiplet, restrict to |up,j,m>, |down,j,m+1>. Exchange gap is (j+1/2)/sqrt(N): matrix diagonal m/(2sqrt N), -(m+1)/(2sqrt N), offdiagonal sqrt(j(j+1)-m(m+1))/(2sqrt N). Edge state m=j has zero flip probability. Averaging over uniform m gives mean numerator 2j(j+1)/3. Multiplicity d_j=binom(N,N/2-j)-binom(N,N/2-j-1), by counting fixed magnetization and subtracting adjacent counts; j=N/2,N/2-1,..., nonnegative. Define w_j=(2j+1)d_j/2^N, a_j=w_j*(2/3)j(j+1)/(j+1/2)^2. Exact
P_N(t)=sum_j a_j sin²[(j+1/2)t/(2sqrt N)].
Thus the degeneracy generates a linear frequency comb, not prime logarithms. All positive weights have common revival at t_R=4pi sqrt N (even N), 2pi sqrt N (odd N). In physical units divide by g. These are sufficient exact revival times, not a claim of earliest revival for every small N. With unequal couplings total spin symmetry of the exchange remains but bath-spin conservation generally fails. Uniform short-time coefficient P_N=t²/8+O_N(t^4) follows directly from spin flip amplitude c_j/2 and probability bath spin j down=1/2; same for all matched-RMS controls.

## Tail discriminator: two limits do not commute
For each finite N>=1, center the observable by its exact time mean A_N/2, A_N=sum a_j. Then C_N(t)=P_N(t)-A_N/2=-(1/2)sum a_j cos[(j+1/2)t/sqrt N]. Distinct positive frequencies are orthogonal in the infinite Cesaro average; mean square =sum a_j²/8>0. Consequently integral_T^infinity |C_N|² dt is infinite for every finite N. A finite isolated coherent exchange system can neither realize an arithmetic decaying echo nor certify its exponential tail by short-window observations.

In contrast, as N→infinity with g fixed, x=(j+1/2)/sqrt N under w_j converges to Maxwell density 8 sqrt(2/pi) x² exp(-2x²), x>=0. Indeed w_j=binom(N,k)2^-N(2j+1)^2/(N/2+j+1), k=N/2-j; Stirling local CLT gives Riemann sum on compact x ranges, Gaussian binomial concentration with the polynomial weight bounds the tail (e.g. binomial fourth moment bounds weighted second moment of x uniformly). The factor a_j/w_j tends to 2/3 away from x=0 and is bounded by 2/3; limiting Maxwell has no atom at 0. Thus A_N→2/3 and bounded-continuous cosine integration yields at every fixed t
P_infty(t)=[1-(1-t²/4) exp(-t²/8)]/3.
The cosine transform follows by differentiating the Gaussian Fourier integral twice. C_infty=-(1-t²/4) exp(-t²/8)/3 has square-integrable tail faster than any exponential (polynomial times Gaussian). This remains a model-specific thermodynamic limit at fixed time; it is not uniform on the revival scale growing as sqrt N. Hence a measured half-threshold or apparently faster decay in a thermodynamic model cannot alone establish the actual arithmetic h-tail, even when exchange is exact and global rotation symmetry remains. No identification of t with arithmetic log n, no estimate of H(s), no RH inference.

Physical discriminator: prepare central spin up with unpolarized bath; match independently calibrated RMS exchange g, vary N and bath coupling uniformity, measure central polarization and total bath polarization versus time including predicted revival, and test small-time curvature and Zeeman balance in independently calibrated common field. Compare flat, inverse-square-root-index and seeded random couplings; finite N shows revivals, thermodynamic fixed-time envelope differs. Couplings, bath preparation and model are chosen by investigator, not selected dynamically. No fit, no lab, no claim the Gaussian limit holds for unequal couplings. Exact diagonalization is small N; large N uses derived finite-N formula. Global field terms do not enter numerical block evolution because each magnetization sector only gets scalar phase. The conservation laws are analytic, not an independent time-resolved energy measurement.

## Executed local certificate
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 18 full magnetization-block spectral evolutions (N=3..8, three controls each, 122 time samples each), 5 large-N formula comparisons at 121 times. All programmed assertions passed on first execution. Maximum uniform formula vs full Hamiltonian discrepancy 1.3322676295501878e-15; maximum eigensystem residual 2.4424906541753444e-15. All short-time coefficients agreed with 1/8 within 1e-12. Uniform revival probabilities <=1.663e-28. Power/random probabilities at same revival time respectively N=3: .18979477386/.273406399051; N=4: .209148947348/.212810517917; N=5: .313732069093/.313410305165; N=6: .35485505994/.338297166481; N=7: .333852353872/.346122657851; N=8: .295486131924/.36463796083. This does not exclude later recurrences. Max difference on t in [0,8] from Gaussian limit for N=32,128,512,2048,8192: .0143882028575,.00363035331586,.000909715942596,.00022756190124,.0000568987816954. No finite numerical test used as proof of limiting formula. No CI replay claimed.

Replay:
~~~python
import numpy as np
from scipy.stats import binom
from scipy.linalg import eigh
from math import pi

def uniform(N,t):
    j=np.arange(N%2/2,N/2+1,1.)
    k=(N/2-j).astype(int)
    w=binom.pmf(k,N,.5)*(2*j+1)**2/(N/2+j+1)
    assert abs(w.sum()-1)<2e-12
    a=w*(2/3)*j*(j+1)/(j+.5)**2
    return np.sin(np.outer(t,(j+.5)/np.sqrt(N))/2)**2@a

def exact(N,g,t):
    P=np.zeros(len(t)); herm=0.; short=0.; spec=0.
    for n in range(N+2):
        states=[s for s in range(2**(N+1)) if s.bit_count()==n]
        if not states:continue
        loc={s:i for i,s in enumerate(states)}; H=np.zeros((len(states),len(states)))
        up=np.array([s&1 for s in states],dtype=float)
        for i,s in enumerate(states):
            z=2*(s&1)-1
            for j,c in enumerate(g,1):
                v=2*((s>>j)&1)-1
                H[i,i]+=c*z*v/4
                if z!=v:H[loc[s^1^(1<<j)],i]+=c/2
        herm=max(herm,np.max(abs(H-H.T)))
        e,V=eigh(H); Q=V.T@(up[:,None]*V)
        w=(Q**2).ravel()/2**N; gap=(e[:,None]-e[None,:]).ravel()
        spec=max(spec,np.max(abs((H@V)-V*e)))
        short+=np.sum(w*gap**2)/2
        P+=2*np.sin(np.outer(t,gap)/2)**2@w
    assert herm==0 and spec<1e-11
    assert abs(short-.125)<1e-12
    assert P.min()>-1e-13 and P.max()<1+1e-12
    return P,spec,short

rng=np.random.default_rng(117);maxerr=0.;maxspec=0.
for N in [3,4,5,6,7,8]:
    revival=(2 if N%2 else 4)*pi*np.sqrt(N)
    t=np.r_[np.linspace(0,8,121),revival]
    for name,g in [('flat',np.ones(N)),('power',np.arange(1,N+1.)**(-.5)),('random',rng.uniform(.25,1.75,N))]:
        g=g/np.linalg.norm(g);p,s,short=exact(N,g,t);maxspec=max(maxspec,s)
        if name=='flat':
            err=np.max(abs(p-uniform(N,t)));maxerr=max(maxerr,err);assert err<1e-12 and p[-1]<1e-12
        print(N,name,'Pdown_at_flat_revival',format(p[-1],'.12g'),'peak_0_8',format(p[:-1].max(),'.12g'))
T=np.linspace(0,8,121)
limit=(1-(1-T*T/4)*np.exp(-T*T/8))/3
for N in [32,128,512,2048,8192]:
    err=np.max(abs(uniform(N,T)-limit));print('limit',N,err)
    if N==8192:assert err<.0003
print('max_formula_error',maxerr,'max_eigen_residual',maxspec)
~~~

RESUME HERE: P1/G1 open. Retire this uniform spin-star as direct arithmetic generator: protected exchange yields linear comb, finite recurrence, and a distinct Gaussian thermodynamic envelope. Next distinct test, subject to manager handoff, must require independently generated nonadditive resonance lengths and a phase-sensitive measured observable, not another generic thermodynamic envelope. Manager audit requested through this lane note; no changes to schedule.