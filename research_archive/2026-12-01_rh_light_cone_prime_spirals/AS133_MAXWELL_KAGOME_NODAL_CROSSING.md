# AS133 — marginal central-force mechanics: crossing nodal lines are not enough
2026-12-07; Arithmetic Spectrum lane; manager handoff. Resumes AS132 (4216b2498c19e754753bb0debf1c3f69735228e4), read exact source. Prior AS131/132: product dispersion and logarithmic infrared counts in deliberately installed compatibility constraints. New test uses ordinary central forces, no product constraint. Read AGENTS, opening 100 lines of research state/log/protocol and continuity; previous CI PASS 47759645375 at da9a93e (not validation of this work). Commit search 'kagome' returned no matches; full historical archive not audited. Independent RH physics lane, not Cathedral gate work; no gate, queue, registry or schedule changes. Archive README/RH_BOARD.md returned 404; manager receipt unconfirmed.

## Physical hypothesis and exact restricted result
Does marginal mechanical coordination alone produce the product dispersion needed for logarithmic enhancement? Use three point masses per triangular cell, six central springs, unstressed equilibrium. Equal mass M and stiffness K, physical frequency unit sqrt(K/M); position unit cell spacing. The harmonic Hamiltonian is (p*p+u*B*Bu)/2 in normalized units. Energy and total momentum conserved, finite-range interactions. No primes or zeta input. Six bonds are selected by nearest distance .5 in the regular kagome geometry. Controls retain connectivity with two motif rotations or three seeded periodic random motif displacements (new rest lengths; no prestress); also an analytic square central-force control, and random positive bond stiffness controls.

Exact result for regular kagome: the two nonparallel incident bond-axis projections at each site define invertible local coordinates (three site blocks, each singular values sqrt(1/2),sqrt(3/2)). Every spring is then a difference between projected coordinates in the SAME straight bond family. After permutations and harmless signs/phases, B=C T, where T is the local projection transform, C splits into three independent 2x2 blocks [[-1,1],[-1,e^{i theta}]] with theta=k1,k2,k2-k1 modulo 2pi. Each block has singular values sqrt(2 +/- 2|cos(theta/2)|); its small singular value on [-pi,pi] is 2 sin(|theta|/4). Thus ordered singular values of B lie between sqrt(.5) and sqrt(1.5) times those of C, by singular-value min-max. For small w the integrated count per cell F_C(w)=12/pi asin(w/2). Therefore F_C(w/sqrt(1.5)) <= F_B(w) <= F_C(w/sqrt(.5)), for sufficiently small w. In particular F_B=Theta(w), not w log(1/w), despite three intersecting nodal lines. Positive bounded stiffness disorder preserves two-sided bounds (periodic motif case directly; finite real-space bounded diagonal multiplication also preserves ordered eigenvalue comparison). At Gamma there are three zero branches, not a single branch with product vanishing. This is an exact restricted counterexample to the sufficiency of nodal crossings and Maxwell coordination, not a theorem about all marginal packings or RH. Square central-spring null has F=4/pi asin(w/2). Unlike AS132, this is not the imposed mixed-gradient scalar model.

## Numerical execution
Python NumPy/SciPy container; final 12 grid cases (128,256 times six motifs), six ray calculations, nine nodal-line checks, three 100-point stiffness min-max checks. All final programmed assertions passed. Initial larger run timed out after all 256/512 cases and four 1024 cases; retain completed rows below, no claim of complete 1024 run. Grid counts per cell at w=[.0125,.025,.05,.1,.2]:
256 regular [.02345276,.05480957,.11651611,.22196960,.44232178]
256 twist .04 [.00036621,.00173950,.07250977,.20382690,.43298340]
256 twist .12 [.00036621,.00137329,.00585938,.03189087,.37275696]
256 random17 [.00172424,.00775146,.03993225,.13665771,.40063477]
256 random43 [.00296021,.01852417,.04194641,.14286804,.40881348]
256 random89 [.00840759,.01849365,.08345032,.20840454,.43713379]
512 regular [.02737427,.05842590,.11113358,.22177505,.44247818]
512 twist .04 [.00034332,.00164413,.07129288,.20089722,.43230438]
512 twist .12 [.00034332,.00139236,.00586700,.03204346,.37253189]
512 random17 [.00171661,.00779343,.03979492,.13642120,.40048981]
512 random43 [.00291824,.01805115,.04209900,.14303589,.40867996]
512 random89 [.00860977,.02032852,.08120728,.20906448,.43656921]
1024 completed regular [.02925491,.05561447,.11110687,.22181320,.44261456]
1024 completed twist .04 [.00035477,.00159931,.07013416,.20221519,.43296719]
1024 completed twist .12 [.00034332,.00139618,.00586033,.03207588,.37209034]
1024 completed random17 [.00174427,.00779915,.03979874,.13639355,.40044594].
Regular 1024 F/w at .025,.05,.1,.2 = 2.22458,2.22214,2.21813,2.21307; low first point grid-sensitive. For twist .12 lowest octave exponent 2.0238 at 1024; twist .04 2.1725. Random models not assigned asymptotic exponent from finite windows; crossovers strong. Along k=(q,2q) final octave exponents of three lowest branches: regular [1,1,1]; all distorted motifs first two [1,1] within 1e-6, third within 3e-6 of zero, with Gamma gaps .0978753,.29116961,.20847439,.18508505,.07900766 in model order. This does not exclude other soft directions or special tuned geometries. No time-domain energy test; conservation analytical.

Limitations: selected kagome topology and deformations, not autonomous packing; fixed periodic cell, harmonic zero-prestress approximation, periodic rather than spatially independent disorder, finite frequency windows, grid error near nodal lines, no independent CI/laboratory validation, no exhaustive literature novelty audit. Established Maxwell lattice physics; exact result internal to model (CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING); no fundamental discovery or decisive falsification of general RH-as-physics hypothesis. No arithmetic spectral comparison justified because even mean count lacks required structure. Next: examine whether nonlinear marginal rigidity generates soft product branches or whether physical stability gaps them; choose a model independently of arithmetic, test local energy and probe response. Do not send routine user notification.

## Executable certificate
Save as as133.py; run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as133.py. Default final tested grids 128,256; replace tuple by (256,512,1024) to reproduce partial higher-grid run (may take several minutes); if doing so also change final counts index to 1024. Executed locally, not CI.
```python
import numpy as np
from itertools import product
from scipy.linalg import svdvals
from math import pi
A=np.array([[1.,0.],[.5,np.sqrt(3)/2]])
r0=np.array([[0.,0.],[.5,0.],[.25,np.sqrt(3)/4]])
bonds=[]
for i,j in [(0,1),(0,2),(1,2)]:
    for t in product(range(-1,2),repeat=2):
        if abs(np.linalg.norm(r0[j]+np.array(t)@A-r0[i])-.5)<1e-12:bonds.append((i,j,t))
assert len(bonds)==6
def matrix(r,k,stiff=None):
    k=np.asarray(k); B=np.zeros(k.shape[:-1]+(6,6),complex)
    if stiff is None:stiff=np.ones(6)
    for h,(i,j,t) in enumerate(bonds):
        d=r[j]+np.array(t)@A-r[i]; d=d/np.linalg.norm(d)*np.sqrt(stiff[h])
        B[...,h,2*i:2*i+2]=-d
        B[...,h,2*j:2*j+2]=np.exp(1j*(k@t))[...,None]*d
    return B
def rot(theta):
    c,s=np.cos(theta),np.sin(theta);return np.array([[c,-s],[s,c]])
models={'regular':r0,'twist_0.04':(r0-r0.mean(0))@rot(.04).T+r0.mean(0),'twist_0.12':(r0-r0.mean(0))@rot(.12).T+r0.mean(0)}
for seed in (17,43,89):models['random_'+str(seed)]=r0+np.random.default_rng(seed).normal(0,.025,r0.shape)
ws=np.array([.0125,.025,.05,.1,.2]); counts={}
for n in (128,256):
    x=(np.arange(n)+.31)*2*pi/n-pi;y=(np.arange(n)+.67)*2*pi/n-pi
    for name,r in models.items():
        hist=np.zeros(len(ws),int)
        for i in range(0,n,16):
            k=np.stack(np.broadcast_arrays(x[i:i+16,None],y[None,:]),axis=-1)
            w=np.linalg.svd(matrix(r,k),compute_uv=False)
            hist+=(w[...,None]<=ws).sum(axis=(0,1,2))
        f=hist/n**2
        ex=np.log2(f[1:]/f[:-1]); counts[n,name]=f
        print(n,name,'count/cell',np.round(f,8),'octave exponents',np.round(ex,4),flush=True)
        assert np.all(np.diff(f)>0)
qs=2.**(-np.arange(4,14))
for name,r in models.items():
    w=np.sort(np.linalg.svd(matrix(r,np.column_stack((qs,2*qs))),compute_uv=False),axis=-1)
    sl=np.log2(w[:-1,:3]/w[1:,:3])
    print('ray',name,'Gamma',np.round(svdvals(matrix(r,[0.,0.])),10),'last slopes',np.round(sl[-1],6),flush=True)
    assert np.allclose(sl[-1,:2],1,atol=.06)
for q in (.2,.7,1.4):
    for k in ([0.,q],[q,0.],[q,q]):assert svdvals(matrix(r0,k))[-1]<1e-12
for seed in (17,43,89):
    stiff=np.random.default_rng(seed).uniform(.5,1.5,6)
    k=np.random.default_rng(seed+1).uniform(-pi,pi,(100,2)); B=matrix(r0,k); D=matrix(r0,k,stiff)
    w=np.linalg.svd(B,compute_uv=False);v=np.linalg.svd(D,compute_uv=False)
    assert np.min(v-np.sqrt(.5)*w)>-1e-12 and np.max(v-np.sqrt(1.5)*w)<1e-12
print('square exact',4/pi*np.arcsin(ws/2))
print('regular F/w',counts[256,'regular']/ws)
print('ALL ASSERTIONS PASSED')
```
