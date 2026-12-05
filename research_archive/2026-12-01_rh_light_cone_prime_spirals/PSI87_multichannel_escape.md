# PSI87 — increasing open-channel count suppresses root-impulse escape in a conservative lattice
2026-12-05. Manager handoff, scoped THEOREM / CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. RH discovery OPEN. Read root AGENTS, openings of state/log/protocol/continuity, original SPIRAL_INTERACTIONS, BOARD opening, latest M98 tail and full-board keyword search (root degree absent; prior M15 root infrared weight and PCT49 embedded-mode exclusion related but not this result). Exact PSI86 source commit 0a8840ba3997187a667579be1993184dea4e76b9. Latest Cathedral CI summary PASS d24413a, unrelated to this certificate. Full historical transcripts, complete archived specialist files and board middle not read. Follow M98 many-channel return/escape obligation, not reciprocal growth yet.

## Model and exact escape theorem
A finite connected simple unweighted spring graph G has distinguished root r, with M>=1 independent identical semi-infinite uniform discrete spring chains attached at r. Equal mass m, spring k0, natural lengths; scalar harmonic displacements. No damping, forcing after preparation, fitted coefficient, prime or zeta input. Dimensionless L is combinatorial Laplacian, t units sqrt(m/k0), energy units m v0². Physical H=(m/2)sum v²+(k0/2)sum_edges(q_i-q_j)² conserved; dimensionless impulse q(0)=0, v(0)=e_r. Total energy 1/2, not a zero-momentum preparation. Root degree D=d_G(r)+M. Root spectral probability measure mu of L obeys exactly
integral lambda dmu=D, integral (lambda-D)² dmu=D.
Indeed (L-D)e_r is -1 at each of the D neighbors, zero elsewhere. The lead dispersion is lambda=2-2 cos(k), band [0,4], omega=sqrt(k0/m)*sqrt(lambda).

Define escape fraction F as double limit: first infinite-time Cesaro average of energy outside the first R lead sites (including cut spring, all leads), normalized by initial energy, then R->infinity. F=mu([0,4]). Justification: L is a bounded self-adjoint finite-rank perturbation of a direct sum of uniform half-line operators and finite graph, so spectrum outside [0,4] is discrete. Any square-summable eigenvector at lambda in [0,4] has zero lead tail (oscillatory solutions, or linear/constant times alternating sign at endpoints), hence zero root amplitude from first lead equation. Thus root measure has no atoms there. In energy variables v=cos(t sqrt L)e_r and edge strain B*L^(-1/2) sin(t sqrt L)e_r (L=BB*, bounded partial isometry B*L^(-1/2), defined by polar decomposition), the continuous-spectrum part has vanishing time-averaged energy on every finite set of sites and edges: scalar matrix elements are Fourier transforms of finite atomless spectral measures under sqrt; time averaging their squared moduli tends to zero by integrating the oscillatory kernel against product measures (diagonal has zero mass). The pure-point part has uniformly small far tails as R grows by approximating its initial vector by finitely many eigenvectors and using the bounded energy evolution. Cauchy-Schwarz controls the far cross term. This proves the double-limit assertion without assuming exponential decay, finite-time escape or a random-phase law. Identical leads are permutation symmetric and the initial state is invariant, so each receives F/M; the physical joint channel distribution is exactly uniform conditional on escape.

For D>4, Chebyshev gives F<=min(1,D/(D-4)^2). Thus at fixed graph, opening more identical channels in this mechanically reciprocal manner actually suppresses total radiated energy O(1/M) and per-channel energy O(1/M²). This is caused by added junction stiffness and a finite propagation band, not by irreversible dissipation or a prime-specific dark-state mechanism. It does NOT hold for fixed total coupling with rescaled individual springs or arbitrary broadband continuum leads.

Pure junction (G only root) is analytically soluble. For M>=3 an above-band symmetric eigenmode has lead profile u_j=u_0 r^j, r=-1/(M-1), from lambda=2-r-r^-1=M(1-r). Its lambda=M²/(M-1)>4; uniqueness for root-visible outside-band eigenvalues follows from the two roots r=1 and r=-1/(M-1) and the condition |r|<1. Squared root weight is [1+M r²/(1-r²)]^-1=(M-2)/(M-1). M=1,2 have no normalizable root-visible mode outside the band. Hence F=1 for M=1,2 and F=1/(M-1) for M>=3; every channel receives 1/[M(M-1)] for M>=3. Bound mode is conservative, not a loss of energy.

For the PSI86 uniform recursive tree, root degree d_G=sum_{j=1}^{N-1} Bernoulli(1/j), independent attachment choices. Mean H_(N-1), variance <=H_(N-1), hence d_G/log N ->1 in probability. For fixed M, F=O_p(1/log N), also E F=O(1/log N) by splitting at D=(log N)/2 and Chebyshev. This is only an upper bound, not an asymptotic equality. PSI86's global compliance grows log N while the local escape fraction decreases to zero; global critical inverse-frequency exponent two does not imply growing observable low-frequency root weight or a logarithmic line spectrum. Physical test: impulse root of equal-spring network with fixed mass and spring, measure total energy beyond a distant lead cross section over long windows and compare the channel-resolved energies. Root degree and lead bandwidth are independently measurable. Star, chain, uniform random, power-biased and deterministic golden attachment controls separate topology from conservation; golden angle is a control only.

## Executed numerical certificate (local Python NumPy/SciPy)
Finite leads with free ends, length 256 or 512; exact symmetric-sector reduction gives lead off-diagonal -sqrt(M) at root and -1 elsewhere. Full eigensolves and exact modal propagation to dimensionless t=100; far cut after 20 lead sites (index n+20, includes crossing spring). 113 cases, max relative total-energy discrepancy 1.1524114995609125e-13. All assertions passed, including moment identities and pure-junction band weights at both lengths to 1e-9. Finite lead band weight is a discretized proxy for F, not direct infinite-time flux. Convergence of that proxy follows by strong operator convergence of finite truncations for the root spectral measure and no root atoms at the endpoints; finite-time far energy need not equal F. No absorbing boundaries or artificial damping. No broad theorem of monotonicity at finite M for arbitrary graphs, and no joint N/time limit is inferred.

Pure junction M=1,2,3,4,8,16,32: band weights 1,1,.5,.3333333333,.1428571429,.0666666667,.0322580645; far energies .99619097,.87048494,.49213110,.33033290,.14213343,.06639501,.03213875.
At N=1024, M=1/4/16 mean band weights by topology (4 random realizations each where indicated):
uniform .09466416/.07135096/.03762230;
golden .09285106/.07114838/.03817083;
power .01349359/.01300568/.01132962;
star .000975611619/.000972770031/.000961566992;
chain 1/.25/.0625.
At N=1024 M=16 mean far energy uniform .03215882, golden .03370174, power .00555358, star .00088158, chain .05858664. No golden-specific advantage inferred. Four samples insufficient for precision population estimates. No physical experiment or independent audit claimed.

Reproduce (OPENBLAS_NUM_THREADS=1, seed 8701):
~~~python
import numpy as np
from scipy.linalg import eigh
from math import sqrt
rng=np.random.default_rng(8701)
phi=(1+sqrt(5))/2
def parent(n,kind):
    j=np.arange(1,n)
    if kind=='uniform': u=rng.random(n-1)
    elif kind=='golden': u=np.mod(j/phi**2,1)
    elif kind=='power': u=rng.random(n-1)**2
    elif kind=='star': return np.zeros(n-1,dtype=int)
    elif kind=='chain': return j-1
    else: raise ValueError(kind)
    return (j*u).astype(int)
def calc(p,M,L):
    n=len(p)+1; z=n+L; d=int(np.count_nonzero(p==0))+M
    A=np.zeros((z,z)); j=np.arange(1,n)
    A[j,j]+=1; np.add.at(A,(p,p),1); A[j,p]=-1; A[p,j]=-1
    A[0,0]+=M; A[0,n]=A[n,0]=-sqrt(M)
    for k in range(n,z):
        A[k,k]=2 if k<z-1 else 1
        if k<z-1: A[k,k+1]=A[k+1,k]=-1
    lam,U=eigh(A); w=U[0,:]**2
    assert min(lam)>-1e-9 and abs(w.sum()-1)<1e-11
    assert abs(w@lam-d)<1e-8 and abs(w@((lam-d)**2)-d)<1e-7
    band=w[lam<=4+1e-10].sum()
    bound=min(1,d/(d-4)**2) if d>4 else 1
    if d>4: assert band<=bound+1e-9
    omega=np.sqrt(np.maximum(lam,0)); t=100.; fac=t*np.sinc(omega*t/np.pi)
    q=U@(U[0,:]*fac); v=U@(U[0,:]*np.cos(omega*t))
    energy=v@v+q@A@q; assert abs(energy-1)<1e-8
    cut=n+20; far=v[cut:]@v[cut:]+np.sum(np.diff(q[cut-1:])**2)
    assert far>=0 and far<=1+1e-8
    return d,band,bound,far,abs(energy-1)
maxE=0.; count=0
for M in [1,2,3,4,8,16,32]:
    a=calc(np.array([],dtype=int),M,256); b=calc(np.array([],dtype=int),M,512)
    exact=1 if M<=2 else 1/(M-1)
    assert abs(b[1]-exact)<1e-9 and abs(a[1]-exact)<1e-9
    maxE=max(maxE,a[-1],b[-1]); count+=2
    print('junction',M,'band',b[1],'exact',exact,'far',b[3],'bound',b[2])
for n in [64,256,1024]:
    for kind in ['uniform','golden','power','star','chain']:
        out=[]
        for _ in range(4 if kind in ['uniform','power'] else 1):
            p=parent(n,kind)
            for M in [1,4,16]:
                a=calc(p,M,256);out.append((M,*a));maxE=max(maxE,a[-1]);count+=1
        ar=np.array(out)
        for M in [1,4,16]:
            z=ar[ar[:,0]==M,1:]
            print('tree',n,kind,M,'mean d,band,bound,far',np.mean(z[:,:4],axis=0))
print('cases',count,'max energy discrepancy',maxE)
~~~

## Resume
This is conventional conservative lattice band-mismatch physics, a quantitative scoped discriminator, not a substantial new fundamental discovery or decisive broad RH falsification. No routine notification. Next: keep total junction stiffness fixed while increasing channel number, or replace fixed lattice leads with independently derived broadband dispersion; test whether suppression survives after removing the bandwidth/stiffness confound. Do not repeat static compliance. No autonomous prime hierarchy, parameter-free physical law or physical RH identification. Independent manager audit requested through this owned note. No protected files, prior results, queues, gates, registry or schedules changed.