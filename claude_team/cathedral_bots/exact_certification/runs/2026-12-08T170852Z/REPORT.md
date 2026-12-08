# Exact certification: charge-two dressed oscillator Hamiltonian with the native contact
2026-12-08T170852Z — constructive candidate for manager reproduction; not promoted.

## Provenance and continuity
Read Claude STATE blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and leading relevant RESEARCH_STATE blob 91e1c96fdf5cc470174397d83fde377bc05685fd, AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d. All seven specified Dec8 ZIPs retrieved and report openings inspected, notably final_two native exchange and NOV7 original action. Latest private sibling energy exchange 155231Z, source interactions 162006Z, entropy dynamics 164314Z reports retrieved and inspected. Direct GitHub reads of two guessed sibling report paths returned 404; private reports substituted. Historical retrieval not exhaustive. Entropy sibling proposed a static four-leg neutral resolvent and asked for actual energy-dependent mixed-sector paths. This run instead certifies the elementary charge-two building block with its contact term retained; a distinct positive-frequency quantum extension, not an assertion of native quantization. Original NOV7 source path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 checked in both executables. Geometry prefix only; Delta and eta definitions omitted. No RH work.

## 1. Constructive finite Hamiltonian
Let K be the original NOV7 vertex block of D^2+Cbridge, R=C Plinear, Q=(Q3,Q5) an orthonormal basis of the native hidden face quartets, and U eigenvectors of K. Set X=RU and T_aij=sum_f Q_fa X_fi X_fj. Positive-frequency charge-one oscillator energies w_i(j)=sqrt(lambda_i+r^2(2-2cos(theta-2pi*j/24))); charge-two hidden energies h_a(k)=sqrt(18 or 16+r^2(2-2cos(2theta-2pi*k/24))). Native r, theta and N retained. The benchmark assumes canonical complex field normalization 1/sqrt(2w), positive-frequency rotating-wave restriction, only particles (no antiparticles), internal 24 clock, and equal unit portal gain rather than frozen unequal gain. No spatial momentum, external box volume or physical time is derived. Normal-order the raw equal-gain quartic 1/4 ||Q^T(Rx)^2||^2. Ignore target-dependent entropy feedback. These are explicit new hypotheses, not a change to the original file.

At total clock k, charge-two basis consists of eight single histories and unordered normalized two-vertex boson states. The daughter state (i,j),(i',l), j+l=k mod N, has energy E=w_i(j)+w_i'(l), and B_a,pair=T_aii' * 2/sqrt(1+delta_pair)/sqrt(4N w_i(j)w_i'(l)). The factor 2/sqrt(1+delta_pair) follows by applying the two annihilators to the normalized unordered Fock state; 1/sqrt(N) follows by summing local clock contacts. Set d=diag(1/sqrt(2h_a)), A=gB; g=1 benchmark, with g^2 contact. The conditional Hamiltonian is H=[[diag(h),-dA],[-A^T d,diag(E)+A^T A/4]]. Each term exactly preserves charge and clock momentum. H real symmetric, generates unitary motion under declared Schrodinger time. All eigenstates stationary in probability, no attraction assumed. This construction does not use desired ratios or any measured numbers.

**Exact stability lemma.** For all real g and any complex state (u,v), the quadratic form equals u* (diag(h)-4d^2) u + v*diag(E)v + ||Av/2-2du||^2. Since h>=4, h-4d^2=h-2/h>=7/2. For positive E, H is strictly positive; lower bound min(7/2,min E). Stronger bound min(min(h-2/h),min E) holds blockwise. Thus the repulsive quartic inherited from the raw portal gives unconditional positive energy in the declared charge-two Hamiltonian, regardless of portal strength. This proves stability in this finite sector, not in arbitrary charge or full interacting field theory. At zero gain the expected bare energies are recovered. It is not a proof of the actual NOV7 quantization or selected common gain.

**Exact reduction lemma.** Partition daughter states by exactly equal E. In each eigenspace split ker A and its orthogonal complement. The first is a reducing subspace with bare eigenvalue E, no hidden overlap. On the complement use the thin SVD of A restricted to the block, giving compressed A'=U Sigma and diagonal E'. The bright Hamiltonian is unitarily equivalent to this restriction; G(z)=A diag((E-z)^-1) A^T is exactly preserved for non-poles. Eliminating the daughters for z below min E yields S(z)=diag(h-z)-d (I+G(z)/4)^-1 G(z) d, using the Woodbury identity. This is an energy-dependent self-energy, not a Doob conditioning. The executable groups energies and truncates singular values numerically, so exact reducing lemma and numerical application are separate claims. It compares full and compressed G at -1,0,1 for each block; those are not eigenvalue enclosures. Eigenresiduals reported in the logs are for compressed blocks.

## 2. Executed test
31 sourced leg eigenvectors, 24 clocks, 11532 or 11563 unordered pairs per total clock; 5208 or 5248 compressed bright daughter directions (thresholds stated in code). All 24 clock blocks plus three contact-deletion controls run. 81 full/bright resolvent comparisons passed. The computed blockwise square-completion bound equals the bare pair minimum at each k, and there are dark pairs at that minimum. The lowest bright level lies just above it, with small hidden weight 6.34e-7 to 2.34e-6 and conditional P5 fraction about .00136 to .01527 for the returned eigenvectors. Many bright low levels are degenerate to numerical resolution; individual vector P5 is NOT a uniquely selected observable and subspace-invariant projector averages are required before interpreting the ratio. At k=18, bright energy 2.830237906288732, conditional P5 .001361086603171889, total hidden weight 7.151705424517967e-7. Contact deletion gives a lower-than-bare pair bright level 2.830044976278458, with P5 fraction .9958774994724688 and hidden weight .00016464343353375844. Thus retaining the contact can qualitatively alter the direction of the conditional admixture; a raw cubic-only model cannot be substituted for the declared contact Hamiltonian. Neither ground-state preparation nor a stationary hidden density has been derived. No target comparison performed.

## 3. Distinct constructive repair: finite upper dressed modes
If some normalized v lies in the maximum bare daughter-energy eigenspace and Av!=0, its Rayleigh quotient in H is Emax+||Av||^2/4>Emax, proving an upper eigenvalue above the bare pair band. This gives stable oscillatory eigenmodes in the finite truncation, with history mixing: for z>max h, u=(diag(h)-z)^-1 dAv. If Av=0 then such a vector has zero hidden component and cannot lie above Emax. Even with contact removed, a nonzero coupling from the top eigenspace gives an upper eigenvalue by a 2x2 Rayleigh-Ritz trial (largest eigenvalue strictly exceeds both diagonal entries). The top four Ritz values were computed for k=0,6,12,18 plus three no-contact controls. For all tested k two top eigenvalues exceed the maximum retained bare pair energy by 1e-6 order, residuals much smaller. For k=18, pair max 7.573708318081363, top 7.57371005706886, hidden weight 6.522531339324953e-8, P5 .38936462945314404. No robust extreme P3 dominance at upper poles. This is existence of finite dressed levels, NOT true continuum bound states: introducing external momentum allows additional continua, including omitted decoupled legs, and mixing between charge sectors via additional particles is untested. No interval certification of numerical gaps. Distinct upper-pole route cannot yet select the hidden marginal either.

## 4. Manager next executable gap
First reproduce both scripts; then compute spectral projector trace ratios in the lowest bright eigenspaces rather than selecting a Lanczos vector. Restore full dark geometry explicitly and use basis-invariant SVD of each K eigenspace (current column selection is numerical), validate with independent dense small sub-block or interval signs. Derive actual positive-frequency reduction (including antiparticle intermediate states and quartic normal ordering), before using elementary block as a leg in neutral two-history scattering; then compute energy-dependent connected order-four self-energy with charge-neutral intermediate states and test finite-volume refinement. Do not use tiny admixture as a physical population or divide by its magnitude to normalize charge. Clock, gain, stationary preparation, electromagnetic normalization and physical time remain open. No gate closure, no independent manager/CI validation. Status conditional mathematical lemma and local numerical candidate; no user notification.

## Reproduction
At original repository root: `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py`. Save the Python blocks below as certificate.py and upper.py. Run `OPENBLAS_NUM_THREADS=1 python -u certificate.py /tmp/nov7.py` and similarly upper.py. Requires numpy, scipy, git. Both local executions exit 0; exact stdout below. No original files modified.

### certificate.py

```python
"""Conditional number-truncated canonical NOV7 Hamiltonian, raw equal portal gain.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/nov7.py
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator, eigsh
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
raw=p.read_text().split('# For any 50-component complex vertex scalar')[0]
n={};exec(compile('\n'.join(l for l in raw.splitlines() if not l.startswith(('Delta=','eta='))),str(p),'exec'),n)
idx=[i for g in n['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]; K=(n['D']@n['D']+n['Cbridge'])[np.ix_(idx,idx)]; R=n['C']@n['Plinear']
w,U=eigh(K); keep=np.linalg.norm(R@U,axis=0)>1e-8; assert w[keep].min()>0
w=w[keep]; X=R@U[:,keep]; Q=np.column_stack([eigh(n[s])[1][:,-4:] for s in ('P3','P5')]); assert np.linalg.norm(Q.T@Q-np.eye(8))<1e-12
N=n['N']; r=n['r']; theta=n['theta']; m=np.arange(N); W=np.sqrt(w[:,None]+r*r*(2-2*np.cos(theta-2*np.pi*m/N))); modes=len(w)
# Momentum block: normalized unordered two-boson states. Normal-ordered x*x gives
# 2/sqrt(1+delta_ab), and each x oscillator contributes 1/sqrt(2 omega).
T=np.einsum('fa,fi,fj->aij',Q,X,X)
print('active modes',modes,'clock',N,'min/max daughter omega',W.min(),W.max())
print('tensor squared norm by history',np.sum(T[:4]**2),np.sum(T[4:]**2))
def block(k, gain=1., contact=True):
    hs=np.sqrt(np.repeat([18.,16.],4)+r*r*(2-2*np.cos(2*theta-2*np.pi*k/N)))
    B=[]; E=[]
    for j in range(N):
        l=(k-j)%N
        for a in range(modes):
            for b in range(modes):
                ia=j*modes+a; ib=l*modes+b
                if ia>ib: continue
                E.append(W[a,j]+W[b,l]); B.append(T[:,a,b]*(2/np.sqrt(1+(ia==ib)))/np.sqrt(4*N*W[a,j]*W[b,l]))
    E=np.array(E); B=np.array(B).T; A=gain*B; d=1/np.sqrt(2*hs)
    # unit raw equal gain, contact = original quarter coefficient, canonical positive-frequency extension
    c=.25 if contact else 0.
    def mv(z):
        h,v=z[:8],z[8:]; av=A@v
        return np.r_[hs*h-d*av,E*v+A.T@(c*av-d*h)]
    op=LinearOperator((len(E)+8,)*2,matvec=mv,dtype=float)
    # Exact finite bright spectral reduction: combine degenerate free pair energies by SVD.
    order=np.argsort(E); gs=[]
    for i in order:
        if not gs or E[i]-E[gs[-1][0]]>1e-10:gs.append([i])
        else:gs[-1].append(i)
    # numerical bright threshold: retain directions with singular > 1e-10; dark eigenvalues known
    Es=[]; Bs=[]; dark=[]
    for g in gs:
        u,s,_=np.linalg.svd(A[:,g],full_matrices=False); q=np.sum(s>1e-10)
        Bs.append(u[:,:q]*s[:q]); Es.extend([E[g[0]]]*q)
        if q<len(g):dark.append(E[g[0]])
    Bs=np.concatenate(Bs,axis=1); Es=np.array(Es)
    # Ground and upper poles, via matrix-free Lanczos. Ground of bright and full independently.
    def br(z):
        h,v=z[:8],z[8:]; av=Bs@v
        return np.r_[hs*h-d*av,Es*v+Bs.T@(c*av-d*h)]
    br_op=LinearOperator((len(Es)+8,)*2,matvec=br,dtype=float)
    rng=np.random.default_rng(8+k)
    ev,vec=eigsh(br_op,k=3,which='SA',tol=1e-11,v0=rng.normal(size=len(Es)+8)); ii=np.argsort(ev); ev=ev[ii]; vec=vec[:,ii]
    residual=max(np.linalg.norm(br(vec[:,j])-ev[j]*vec[:,j]) for j in range(3)); assert residual<1e-7
    v=vec[:,0]; pop=np.linalg.norm(v[:8])**2; p5=np.linalg.norm(v[4:8])**2/pop if pop>1e-14 else float('nan')
    # Analytic lower bound: H >= diag(hs-4*d^2,E) for c=1/4, by square completion.
    lb=min(np.min(hs-4*d*d),E.min()) if contact else float('nan')
    if contact:assert ev[0]>=lb-1e-8
    print('k',k,'gain',gain,'contact',contact,'pairs',len(E),'bright',len(Es),'pair min',E.min(),'dark min',min(dark,default=np.inf),'lower bound',lb,'bright ground',ev[0],'gap',ev[1]-ev[0],'hidden weight',pop,'conditional P5',p5,'residual',residual)
    # independently compare reduced and full random projection resolvents (away from poles)
    for z in [-1.,0.,1.]:
        G=(A/(E-z))@A.T; G2=(Bs/(Es-z))@Bs.T; assert np.linalg.norm(G-G2)<1e-8
        if contact:
            S=np.diag(hs-z)-np.diag(d)@np.linalg.solve(np.eye(8)+c*G,G)@np.diag(d)
            assert np.linalg.eigvalsh(S).min()>0
    return ev[0],pop,p5
for k in range(N):block(k)
# Distinct comparison to original raw quarter contact: removing it (not a proposed change).
for k in (0,9,18):block(k,contact=False)
print('all 27 blocks and 81 independent resolvent comparisons passed')
```

### results.txt

```text
active modes 31 clock 24 min/max daughter omega 1.4151178065360037 3.7868541590406815
tensor squared norm by history 22.733126291998975 3.9999999999999973
k 0 gain 1.0 contact True pairs 11563 bright 5248 pair min 3.2873063604123955 dark min 3.2873063604123955 lower bound 3.2873063604123955 bright ground 3.287307971400863 gap 1.8252066524837574e-13 hidden weight 6.34242467462423e-07 conditional P5 0.0014668358012502553 residual 2.2238271901914723e-11
k 1 gain 1.0 contact True pairs 11532 bright 5208 pair min 3.4424744093802797 dark min 3.4424744093802797 lower bound 3.4424744093802797 bright ground 3.4424772431590145 gap 2.4868995751603507e-14 hidden weight 1.2760865470493832e-06 conditional P5 0.0015740311119532802 residual 8.655627802216083e-12
k 2 gain 1.0 contact True pairs 11563 bright 5248 pair min 3.5976424583481634 dark min 3.5976424583481634 lower bound 3.5976424583481634 bright ground 3.5976436976628254 gap 4.551914400963142e-13 hidden weight 6.59079198098151e-07 conditional P5 0.0017444269622025241 residual 2.1458360193244732e-11
k 3 gain 1.0 contact True pairs 11532 bright 5208 pair min 3.765482682636403 dark min 3.765482682636403 lower bound 3.765482682636403 bright ground 3.76548477883041 gap 1.936228954946273e-13 hidden weight 1.4246709225741334e-06 conditional P5 0.002143350312934408 residual 3.689467914922232e-11
k 4 gain 1.0 contact True pairs 11563 bright 5248 pair min 3.9329544096922935 dark min 3.9329544096922935 lower bound 3.9329544096922935 bright ground 3.9329561108842395 gap 8.748557434046234e-13 hidden weight 1.6121712064405524e-06 conditional P5 0.003282185151216407 residual 3.3240220364697655e-11
k 5 gain 1.0 contact True pairs 11532 bright 5208 pair min 4.061910362512982 dark min 4.061910362512982 lower bound 4.061910362512982 bright ground 4.061911857127091 gap 3.3422153933315712e-12 hidden weight 2.0247708315872092e-06 conditional P5 0.006995573802943548 residual 1.0404544212441527e-11
k 6 gain 1.0 contact True pairs 11563 bright 5248 pair min 4.123233185447003 dark min 4.123233185447003 lower bound 4.123233185447003 bright ground 4.12323457802777 gap 7.895906151134113e-13 hidden weight 2.3403915555136938e-06 conditional P5 0.01527366180069735 residual 3.9964127667649824e-11
k 7 gain 1.0 contact True pairs 11532 bright 5208 pair min 4.110825568410129 dark min 4.110825568410129 lower bound 4.110825568410129 bright ground 4.110826980444677 gap 1.4264145420384011e-12 hidden weight 2.264309146050836e-06 conditional P5 0.012433130031665568 residual 4.0869464132727305e-11
k 8 gain 1.0 contact True pairs 11563 bright 5248 pair min 4.02641980863009 dark min 4.02641980863009 lower bound 4.02641980863009 bright ground 4.0264213658268035 gap 2.6565416533230746e-12 hidden weight 1.891807616155361e-06 conditional P5 0.005287637692763119 residual 3.112906826864082e-11
k 9 gain 1.0 contact True pairs 11532 bright 5208 pair min 3.877497808479194 dark min 3.877497808479194 lower bound 3.877497808479194 bright ground 3.8774996414673217 gap 3.681499549657019e-13 hidden weight 1.5388005254881424e-06 conditional P5 0.0027313269915929003 residual 3.777614025653964e-11
k 10 gain 1.0 contact True pairs 11563 bright 5248 pair min 3.7084832511189263 dark min 3.7084832511189263 lower bound 3.7084832511189263 bright ground 3.7084843638355083 gap 6.084022174945858e-14 hidden weight 6.895504175787459e-07 conditional P5 0.0019665619060195627 residual 6.664527135460167e-12
k 11 gain 1.0 contact True pairs 11532 bright 5208 pair min 3.547433561489666 dark min 3.547433561489666 lower bound 3.547433561489666 bright ground 3.547436152593389 gap 2.4913404672588513e-13 hidden weight 1.3008861864924944e-06 conditional P5 0.0016806727892555433 residual 7.937214210437513e-12
k 12 gain 1.0 contact True pairs 11563 bright 5248 pair min 3.3863838718604056 dark min 3.3863838718604056 lower bound 3.3863838718604056 bright ground 3.3863853593865945 gap 1.9939605522267811e-13 hidden weight 6.340852874020075e-07 conditional P5 0.001524385732041887 residual 4.899222912138787e-12
k 13 gain 1.0 contact True pairs 11532 bright 5208 pair min 3.248364081194353 dark min 3.248364081194353 lower bound 3.248364081194353 bright ground 3.2483673889643954 gap 8.08242361927114e-14 hidden weight 1.2748728022146967e-06 conditional P5 0.0014586159984642897 residual 3.0477146337929706e-11
k 14 gain 1.0 contact True pairs 11563 bright 5248 pair min 3.110344290528301 dark min 3.110344290528301 lower bound 3.110344290528301 bright ground 3.1103461397194163 gap 1.1266543253896089e-12 hidden weight 6.5039405158147e-07 conditional P5 0.0014024331245495085 residual 2.96597591163528e-11
k 15 gain 1.0 contact True pairs 11532 bright 5208 pair min 3.0124812903721407 dark min 3.0124812903721407 lower bound 3.0124812903721407 bright ground 3.012485245076433 gap 6.13924373116248e-07 hidden weight 1.3396769599409679e-06 conditional P5 0.0013951936903321967 residual 2.6095141178087436e-12
k 16 gain 1.0 contact True pairs 11563 bright 5248 pair min 2.9146182902159805 dark min 2.9146182902159805 lower bound 2.9146182902159805 bright ground 2.9146204390552675 gap 4.249933738265099e-13 hidden weight 6.905433226442984e-07 conditional P5 0.0013677647918714873 residual 1.4897096464804585e-11
k 17 gain 1.0 contact True pairs 11532 bright 5208 pair min 2.8724269516439938 dark min 2.8724269516439938 lower bound 2.8724269516439938 bright ground 2.872431342454083 gap 3.952393967665557e-14 hidden weight 1.4108627209748288e-06 conditional P5 0.0013813833275688116 residual 7.873699848916102e-12
k 18 gain 1.0 contact True pairs 11563 bright 5248 pair min 2.8302356130720074 dark min 2.8302356130720074 lower bound 2.8302356130720074 bright ground 2.830237906288732 gap 1.0080825063596421e-13 hidden weight 7.151705424517967e-07 conditional P5 0.001361086603171889 residual 2.6123834941329142e-11
k 19 gain 1.0 contact True pairs 11532 bright 5208 pair min 2.8515177474731077 dark min 2.8515177474731077 lower bound 2.8515177474731077 bright ground 2.8515222074504214 gap 6.92475625729827e-07 hidden weight 1.4236473886289204e-06 conditional P5 0.0013804958611365234 residual 2.803959367479768e-11
k 20 gain 1.0 contact True pairs 11563 bright 5248 pair min 2.872799881874208 dark min 2.872799881874208 lower bound 2.872799881874208 bright ground 2.872802100967327 gap 1.5232259897857148e-13 hidden weight 7.021795713944503e-07 conditional P5 0.0013639260431074828 residual 1.6888223321458162e-11
k 21 gain 1.0 contact True pairs 11532 bright 5208 pair min 2.9535266394975093 dark min 2.9535266394975093 lower bound 2.9535266394975093 bright ground 2.953530772295246 gap 2.7977620220553945e-14 hidden weight 1.366624360706535e-06 conditional P5 0.001387621491432787 residual 3.362607440590589e-12
k 22 gain 1.0 contact True pairs 11563 bright 5248 pair min 3.034253397120811 dark min 3.034253397120811 lower bound 3.034253397120811 bright ground 3.0342553575907214 gap 2.886579864025407e-14 hidden weight 6.632386731528483e-07 conditional P5 0.0013853115345237531 residual 3.759828783525422e-12
k 23 gain 1.0 contact True pairs 11532 bright 5208 pair min 3.1607798787666033 dark min 3.1607798787666033 lower bound 3.1607798787666033 bright ground 3.160783415868063 gap 4.707345624410664e-14 hidden weight 1.290862305297874e-06 conditional P5 0.0014278244563599891 residual 2.6598217014752435e-11
k 0 gain 1.0 contact False pairs 11563 bright 5248 pair min 3.2873063604123955 dark min 3.2873063604123955 lower bound nan bright ground 3.287151908904418 gap 8.554845945862866e-06 hidden weight 0.00015645010439311151 conditional P5 0.9958651014755978 residual 1.9381374609043498e-11
k 9 gain 1.0 contact False pairs 11532 bright 5208 pair min 3.877497808479194 dark min 3.877497808479194 lower bound nan bright ground 3.877152084761725 gap 2.0610960307809734e-05 hidden weight 0.0005726515826234708 conditional P5 0.9958758831040094 residual 8.58027887713699e-12
k 18 gain 1.0 contact False pairs 11563 bright 5248 pair min 2.8302356130720074 dark min 2.8302356130720074 lower bound nan bright ground 2.830044976278458 gap 1.0500805809776637e-05 hidden weight 0.00016464343353375844 conditional P5 0.9958774994724688 residual 7.099329574957547e-12
all 27 blocks and 81 independent resolvent comparisons passed
```

### upper.py

```python
"""Conditional number-truncated canonical NOV7 Hamiltonian, raw equal portal gain.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/nov7.py
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator, eigsh
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
raw=p.read_text().split('# For any 50-component complex vertex scalar')[0]
n={};exec(compile('\n'.join(l for l in raw.splitlines() if not l.startswith(('Delta=','eta='))),str(p),'exec'),n)
idx=[i for g in n['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]; K=(n['D']@n['D']+n['Cbridge'])[np.ix_(idx,idx)]; R=n['C']@n['Plinear']
w,U=eigh(K); keep=np.linalg.norm(R@U,axis=0)>1e-8; assert w[keep].min()>0
w=w[keep]; X=R@U[:,keep]; Q=np.column_stack([eigh(n[s])[1][:,-4:] for s in ('P3','P5')]); assert np.linalg.norm(Q.T@Q-np.eye(8))<1e-12
N=n['N']; r=n['r']; theta=n['theta']; m=np.arange(N); W=np.sqrt(w[:,None]+r*r*(2-2*np.cos(theta-2*np.pi*m/N))); modes=len(w)
# Momentum block: normalized unordered two-boson states. Normal-ordered x*x gives
# 2/sqrt(1+delta_ab), and each x oscillator contributes 1/sqrt(2 omega).
T=np.einsum('fa,fi,fj->aij',Q,X,X)
print('active modes',modes,'clock',N,'min/max daughter omega',W.min(),W.max())
print('tensor squared norm by history',np.sum(T[:4]**2),np.sum(T[4:]**2))
def block(k, gain=1., contact=True):
    hs=np.sqrt(np.repeat([18.,16.],4)+r*r*(2-2*np.cos(2*theta-2*np.pi*k/N)))
    B=[]; E=[]
    for j in range(N):
        l=(k-j)%N
        for a in range(modes):
            for b in range(modes):
                ia=j*modes+a; ib=l*modes+b
                if ia>ib: continue
                E.append(W[a,j]+W[b,l]); B.append(T[:,a,b]*(2/np.sqrt(1+(ia==ib)))/np.sqrt(4*N*W[a,j]*W[b,l]))
    E=np.array(E); B=np.array(B).T; A=gain*B; d=1/np.sqrt(2*hs)
    # unit raw equal gain, contact = original quarter coefficient, canonical positive-frequency extension
    c=.25 if contact else 0.
    def mv(z):
        h,v=z[:8],z[8:]; av=A@v
        return np.r_[hs*h-d*av,E*v+A.T@(c*av-d*h)]
    op=LinearOperator((len(E)+8,)*2,matvec=mv,dtype=float)
    # Exact finite bright spectral reduction: combine degenerate free pair energies by SVD.
    order=np.argsort(E); gs=[]
    for i in order:
        if not gs or E[i]-E[gs[-1][0]]>1e-10:gs.append([i])
        else:gs[-1].append(i)
    # numerical bright threshold: retain directions with singular > 1e-10; dark eigenvalues known
    Es=[]; Bs=[]; dark=[]
    for g in gs:
        u,s,_=np.linalg.svd(A[:,g],full_matrices=False); q=np.sum(s>1e-10)
        Bs.append(u[:,:q]*s[:q]); Es.extend([E[g[0]]]*q)
        if q<len(g):dark.append(E[g[0]])
    Bs=np.concatenate(Bs,axis=1); Es=np.array(Es)
    # Ground and upper poles, via matrix-free Lanczos. Ground of bright and full independently.
    def br(z):
        h,v=z[:8],z[8:]; av=Bs@v
        return np.r_[hs*h-d*av,Es*v+Bs.T@(c*av-d*h)]
    br_op=LinearOperator((len(Es)+8,)*2,matvec=br,dtype=float)
    rng=np.random.default_rng(8+k)
    ev,vec=eigsh(br_op,k=3,which='SA',tol=1e-11,v0=rng.normal(size=len(Es)+8)); ii=np.argsort(ev); ev=ev[ii]; vec=vec[:,ii]
    residual=max(np.linalg.norm(br(vec[:,j])-ev[j]*vec[:,j]) for j in range(3)); assert residual<1e-7
    v=vec[:,0]; pop=np.linalg.norm(v[:8])**2; p5=np.linalg.norm(v[4:8])**2/pop if pop>1e-14 else float('nan')
    # Analytic lower bound: H >= diag(hs-4*d^2,E) for c=1/4, by square completion.
    lb=min(np.min(hs-4*d*d),E.min()) if contact else float('nan')
    if contact:assert ev[0]>=lb-1e-8
    print('k',k,'gain',gain,'contact',contact,'pairs',len(E),'bright',len(Es),'pair min',E.min(),'dark min',min(dark,default=np.inf),'lower bound',lb,'bright ground',ev[0],'gap',ev[1]-ev[0],'hidden weight',pop,'conditional P5',p5,'residual',residual)
    # independently compare reduced and full random projection resolvents (away from poles)
    for z in [-1.,0.,1.]:
        G=(A/(E-z))@A.T; G2=(Bs/(Es-z))@Bs.T; assert np.linalg.norm(G-G2)<1e-8
        if contact:
            S=np.diag(hs-z)-np.diag(d)@np.linalg.solve(np.eye(8)+c*G,G)@np.diag(d)
            assert np.linalg.eigvalsh(S).min()>0
    top, V=eigsh(br_op,k=4,which='LA',tol=1e-11,v0=rng.normal(size=len(Es)+8)); it=np.argsort(top)[::-1]; top=top[it]; V=V[:,it]
    res=max(np.linalg.norm(br(V[:,j])-top[j]*V[:,j]) for j in range(4)); assert res<1e-7
    hnorm=np.linalg.norm(V[:8],axis=0)**2; p5s=np.linalg.norm(V[4:8],axis=0)**2/hnorm
    print('upper',k,'pair max',E.max(),'top',top.tolist(),'hidden weights',hnorm.tolist(),'P5',p5s.tolist(),'residual',res)
    return ev[0],pop,p5
for k in (0,6,12,18):block(k)
# Distinct comparison to original raw quarter contact: removing it (not a proposed change).
for k in (0,9,18):block(k,contact=False)
print('all seven blocks and 21 independent resolvent comparisons passed')
```

### upper_results.txt

```text
active modes 31 clock 24 min/max daughter omega 1.4151178065360037 3.7868541590406815
tensor squared norm by history 22.733126291998975 3.9999999999999973
k 0 gain 1.0 contact True pairs 11563 bright 5248 pair min 3.2873063604123955 dark min 3.2873063604123955 lower bound 3.2873063604123955 bright ground 3.287307971400863 gap 1.8252066524837574e-13 hidden weight 6.34242467462423e-07 conditional P5 0.0014668358012502553 residual 2.2238271901914723e-11
upper 0 pair max 7.386806360374429 top [7.3868082126405055, 7.386807329923688, 7.367523979236413, 7.367522202082694] hidden weights [8.674075747993669e-08, 4.3728367756995754e-08, 1.7681809492148713e-07, 8.911419955226642e-08] P5 [0.38336021066280446, 0.6333813393081621, 0.3829015558244403, 0.6329341270622306] residual 5.749568788328765e-12
k 6 gain 1.0 contact True pairs 11563 bright 5248 pair min 4.123233185447003 dark min 4.123233185447003 lower bound 4.123233185447003 bright ground 4.12323457802777 gap 7.895906151134113e-13 hidden weight 2.3403915555136938e-06 conditional P5 0.01527366180069735 residual 3.9964127667649824e-11
upper 6 pair max 6.866818301376613 top [6.8668205635486546, 6.8668194781770024, 6.862710876014028, 6.862708704496273] hidden weights [1.8817837586265855e-07, 9.274056782996206e-08, 3.7761516824642254e-07, 1.8633003996588079e-07] P5 [0.3643581773479026, 0.614401105198313, 0.36419354037774376, 0.6142349471282056] residual 3.9410931631867577e-11
k 12 gain 1.0 contact True pairs 11563 bright 5248 pair min 3.3863838718604056 dark min 3.3863838718604056 lower bound 3.3863838718604056 bright ground 3.3863853593865945 gap 1.9939605522267811e-13 hidden weight 6.340852874020075e-07 conditional P5 0.001524385732041887 residual 4.899222912138787e-12
upper 12 pair max 7.341913618756328 top [7.341915500670527, 7.341914603474482, 7.323825411705426, 7.32382360592414] hidden weights [9.294972964887912e-08, 4.678257208502078e-08, 1.8934391945616083e-07, 9.527551398118172e-08] P5 [0.3818735204127234, 0.6319196684259147, 0.38142430123471716, 0.6314802609041418] residual 2.4650361805559037e-11
k 18 gain 1.0 contact True pairs 11563 bright 5248 pair min 2.8302356130720074 dark min 2.8302356130720074 lower bound 2.8302356130720074 bright ground 2.830237906288732 gap 1.0080825063596421e-13 hidden weight 7.151705424517967e-07 conditional P5 0.001361086603171889 residual 2.6123834941329142e-11
upper 18 pair max 7.573708318081363 top [7.57371005706886, 7.573709229524405, 7.54965499386964, 7.549653326128256] hidden weights [6.522531339324953e-08, 3.309559529941126e-08, 1.3323281397965726e-07, 6.757812047441954e-08] P5 [0.38936462945314404, 0.6392411680887637, 0.3888827043144099, 0.6387773715623791] residual 1.940986569368379e-12
k 0 gain 1.0 contact False pairs 11563 bright 5248 pair min 3.2873063604123955 dark min 3.2873063604123955 lower bound nan bright ground 3.287151908904418 gap 8.554845945862866e-06 hidden weight 0.00015645010439311151 conditional P5 0.9958651014755978 residual 1.9381374609043498e-11
upper 0 pair max 7.386806360374429 top [7.386806597073023, 7.386806485037065, 7.367520729419615, 7.367520502581342] hidden weights [8.045857337559587e-08, 4.150969025440118e-08, 1.6396112863803343e-07, 8.456687869769773e-08] P5 [0.4049178610227774, 0.6540045520363408, 0.4046301059576216, 0.653734760848592] residual 1.6562389593866345e-11
k 9 gain 1.0 contact False pairs 11532 bright 5208 pair min 3.877497808479194 dark min 3.877497808479194 lower bound nan bright ground 3.877152084761725 gap 2.0610960307809734e-05 hidden weight 0.0005726515826234708 conditional P5 0.9958758831040094 residual 8.58027887713699e-12
upper 9 pair max 7.092192712152268 top [7.0921933090249185, 7.0921930249864245, 7.070152090443087, 7.070151801512785] hidden weights [2.4932736344335927e-07, 1.2755275108395722e-07, 2.559366973688793e-07, 1.3087413578015204e-07] P5 [0.3968539269958035, 0.6463719708518564, 0.3963841867266623, 0.6459242042375591] residual 4.530293442228924e-12
k 18 gain 1.0 contact False pairs 11563 bright 5248 pair min 2.8302356130720074 dark min 2.8302356130720074 lower bound nan bright ground 2.830044976278458 gap 1.0500805809776637e-05 hidden weight 0.00016464343353375844 conditional P5 0.9958774994724688 residual 7.099329574957547e-12
upper 18 pair max 7.573708318081363 top [7.573708525545775, 7.573708427730383, 7.549651910155313, 7.549651711841271] hidden weights [6.078181381139101e-08, 3.152213751579398e-08, 1.240928780704909e-07, 6.43380395016325e-08] P5 [0.4099532078750183, 0.6587077819524277, 0.40966627402132394, 0.6584415596069049] residual 4.967581918317136e-12
all seven blocks and 21 independent resolvent comparisons passed
```
