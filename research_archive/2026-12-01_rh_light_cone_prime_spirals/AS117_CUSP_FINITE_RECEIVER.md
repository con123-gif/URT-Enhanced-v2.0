# AS117 — finite-energy source and matched receiver on the cusp (2026-12-06)

Arithmetic Spectrum lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the spectral-weight identity, numerical evidence only for model comparisons. P1/G1 OPEN. No RH proof. Preflight: AGENTS a45bff80; state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd; board 24a0fb08 opening and latest M116 tail; AS116 4d613448d1fd00f66770a2cb3a0078b50f10e326; existing Cathedral CI PASS ce92c73 at 14:17 UTC is not validation of this run. Incomplete auxiliary/archive review. No old files or schedules modified. User's separate physical-discovery directive takes priority over Cathedral queue.

Hypothesis: the logarithmic mode-count law in the exponential cusp may survive as a measurable spectrum when the source/receiver has finite physical extent and a fixed energy budget. The detector must not be selected by zeta data. Use AS116 static metric and flat holonomy alpha=.25, dimensionless coordinates/frequencies, wave speed c and length ell. Dirichlet mouth. Initialize displacement zero, velocity J of norm one in the physical volume measure (total wave energy 1/2). Radial physical profile is a smooth compact bump centered at r=.5 of halfwidth .25. Angular Fourier amplitudes are proportional to exp(-sigma^2 n^2/2) or exactly n=0. The receiver is the matched velocity projection onto J: it is a passive mathematical readout, not a dynamical sensor or external forcing. Source shape and width are prescribed, not derived from a microscopic instrument. No primes, zeta zeros, or golden ratios in model. Actual physical frequency is omega=c*w/ell.

Exact prediction: for a positive self-adjoint wave operator H, u(t)=H^(-1/2)sin(t sqrt(H))J and v(t)=cos(t sqrt(H))J. The matched velocity autocorrelation is C(t)=sum_j p_j cos(w_j t), with p_j=|<e_j,J>|^2 and sum_j p_j=1. For degenerate frequencies sum the weights at that frequency; code counts resolved eigenmodes, not merged degenerate lines. In a complex charged scalar field the energy norm uses modulus; the specified real Fourier coefficients are valid complex-field data. Each modal energy fraction equals p_j and the energy is conserved exactly by construction. For the separable geometry p_nj = angular power weight times squared radial overlap. The radial unitary transform of the *physical* initial velocity is sqrt(f) times its fixed radial profile; it is renormalized for each geometry to compare equal energy. For any W>0, sum_{w_j>W} p_j <= <J,HJ>/W^2. More generally for a smooth compact source in Dom(H^m), tail <= ||H^m J||^2/W^(4m), by the spectral theorem. A fixed absolute weight threshold eta>0 permits at most 1/eta visible individual modes in the entire spectrum, regardless of spectral counting; for a finite band this is only an upper bound. This is a generic detector-weight restriction, not a specific arithmetic obstruction, and says nothing about instruments with changing spatial bandwidth or noise floor. The finite truncation tail bound was tested at W=64. The normalized autocorrelation is dimensionless; the moment has physical units (c/ell)^2 after restoring units.

Executed Python/SciPy in container, six geometries times two radial grids, four angular widths, four disjoint frequency bands; no time stepping. Exponential, equal-area power-law, three deterministic randomized corrugations from AS116, finite cylinder. Finite outer wall r=9 or 28 or 1. Positive modes up to 64 computed by tridiagonal eigensolver, not WKB. Frequency cutoffs 8,16,32,64; chosen independently of arithmetic. Thresholds 1e-4 and 1e-6 of initial energy illustrate dynamic range, not calibrated detector noise. Angular weights normalized over -200..200 (negligible truncation for smallest sigma=.05). At fine h=.005:
- Exponential, sigma=.05: band energy fractions .172670366,.286448064,.359764350,.173801838; tail .007315383. Band counts at 1e-4: 25,75,112,224; at 1e-6: 27,87,342,802.
- Exponential, sigma=.2: .542498364,.414581378,.041140973,.001674414; tail .000104871; counts at 1e-4: 25,81,75,0; at 1e-6: 28,87,291,321.
- Exponential, sigma=.8: .709609877,.270860416,.017860568,.001564368; tail .000104771; counts at 1e-4: 23,40,39,0; at 1e-6: 27,52,108,142.
- Exponential, pure n=0: .719581281,.260476567,.018275208,.001562175; tail .000104769; counts at 1e-4: 8,10,20,4; at 1e-6: 8,11,26,50.
- High band (32,64], sigma=.05/.2/.8/pure n=0: power .271508453/.002170162/.001592392/.001585614; random r17 .168461890/.001658042/.001565939/.001564172; r43 .176233983/.001676498/.001562088/.001559573; r89 .168609473/.001665135/.001561527/.001558728; cylinder .029700117/.001489592/.001489447/.001489447.
- Fine-grid total modes below 64 exp 2018, power 1899, r17 2083, r43 1951, r89 1981, cylinder 1996. Note the coarser AS117 grid count differs from the finer AS116 counting result (2012 for exponential); do not interpret discrete counts as interval-certified. High-band energy is far more stable. Maximum grid-refinement absolute difference in band energy .000258337, max normalized eigenvector residual 1.17463551e-9, max within-sector orthogonality defect 2.44201484e-14. All programmed assertions passed. Exponential moments at fine grid: 593.553891,83.876048,52.021157,49.897525; tail bound verified for all cases. Reproducible script below prints full numerical receipt including both grids.

Interpretation: narrowing the angular source increases the high-frequency energy substantially even in controls, while a smooth, broad angular source has little energy at high frequencies despite numerous eigenmodes. For sigma=.2 the high-band signal contains 321 modes at the lower threshold and zero at the higher threshold. In the pure channel only four modes reach the higher threshold. Hence counting eigenvalues alone cannot predict measured mode counts. In the cylinder, exact degeneracy could require merging lines before thresholding; no linewidth/resolution modeled. Generic smooth-source suppression is standard spectral theory and not a discovery of arithmetic physics. No intrinsic prime or zeta spectrum established. Limitations: fixed geometry and holonomy, prescribed source and matched receiver, no detector backreaction, finite radial and angular discretization, no outer-wall convergence test, illustrative threshold, no independent CI/lab validation, no arithmetic fine-structure test. Randomized controls are geometry corrugations, not randomized microscopic dynamics. No substantial fundamental result or decisive falsification of broader RH-as-physics hypothesis.

Manager: M116 requests ending repetitive detector models; treat this as completion of AS116 handoff only, not a new ongoing detector sweep. RESUME HERE: return to microscopic transition spectroscopy, seek source-independent transition frequency constraints from an independently specified spatial local Hamiltonian, compare against generic power-law and random controls without a prescribed hierarchy. Coordinate with manager's source-free spectral counting and avoid duplicate work; do not pursue inverse-square/Efimov or prescribed product Hamiltonians again. No routine notification.

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
import json
W=64
sigmas=[0.05,0.2,0.8,None]
cutoffs=[8,16,32,64]
def profile(kind,r):
    if kind=='exp': return np.exp(-r), np.full_like(r,.25)
    if kind=='power': return (1+r)**-2,2/(1+r)**2
    if kind=='cylinder': return np.ones_like(r),np.zeros_like(r)
    seed=int(kind[1:]);g=-r.copy();d=np.full_like(r,-1.);dd=np.zeros_like(r)
    for j in range(1,4):
        ph=((seed*37+j*71)%101)*2*np.pi/101;a=.04;w=j*.7
        g+=a*(np.cos(w*r+ph)-np.cos(ph));d-=a*w*np.sin(w*r+ph);dd-=a*w*w*np.cos(w*r+ph)
    return np.exp(g),.5*dd+.25*d*d

def run(kind,h0):
    L=28 if kind=='power' else 1 if kind=='cylinder' else 9
    M=round(L/h0);h=L/M;r=np.arange(1,M)*h;f,U=profile(kind,r)
    x=(r-.5)/.25;g=np.zeros_like(r);ok=np.abs(x)<1;g[ok]=np.exp(-1/(1-x[ok]**2));g*=np.sqrt(f);g/=np.linalg.norm(g)
    off=np.full(M-2,-1/h**2); ns=np.arange(-200,201);weights=np.array([np.exp(-s*s*ns**2) if s is not None else (ns==0).astype(float) for s in sigmas]);weights/=weights.sum(axis=1)[:,None]
    rows=[]; moments=np.zeros(len(sigmas));all_w=[];all_e=[];all_n=[];max_orth=0.;max_res=0.
    base=2/h**2+U;Dg=base*g;Dg[:-1]+=off*g[1:];Dg[1:]+=off*g[:-1];q=1/f**2
    moments=np.sum(weights*(np.dot(g,Dg)+(ns+.25)**2*np.dot(g,q*g)),axis=1)
    for n in range(-W-1,W+2):
        a=n+.25;diag=base+a*a*q
        if np.min(U+a*a*q)>W**2: continue
        e,v=eigh_tridiagonal(diag,off,select='v',select_range=(0,W**2),lapack_driver='stebz',tol=1e-8)
        if not len(e):continue
        z=(g@v)**2
        res=diag[:,None]*v-v*e;res[:-1]+=off[:,None]*v[1:];res[1:]+=off[:,None]*v[:-1]
        max_res=max(max_res,float(np.max(np.linalg.norm(res,axis=0)/np.maximum(e,1))))
        max_orth=max(max_orth,float(np.max(np.abs(v.T@v-np.eye(len(e))))))
        all_w.extend(np.sqrt(e));all_e.extend(z);all_n.extend([n]*len(e))
    freq=np.array(all_w);rad=np.array(all_e);n=np.array(all_n);ww=weights[:,n+200]*rad
    for k,s in enumerate(sigmas):
        bands=[];prev=0
        for w in cutoffs:
            b=(freq>prev)&(freq<=w);p=ww[k,b]
            bands.append([round(float(p.sum()),9),int((p>=1e-4).sum()),int((p>=1e-6).sum())]);prev=w
        tail=max(0,1-float(ww[k].sum()));assert tail<=moments[k]/W**2+1e-8
        rows.append(dict(sigma=s,bands=bands,tail=tail,moment=float(moments[k]),n0=float(ww[k,n==0].sum())))
    assert max_orth<1e-6 and max_res<1e-4
    return dict(kind=kind,h=h,modes=len(freq),rows=rows,res=max_res,orth=max_orth)
if __name__=='__main__':
    out=[run(k,h) for k in ['exp','power','r17','r43','r89','cylinder'] for h in [.01,.005]]
    refine=max(abs(a-b) for x,y in zip(out[::2],out[1::2]) for u,v in zip(x['rows'],y['rows']) for a,b in zip([z[0] for z in u['bands']],[z[0] for z in v['bands']]))
    print(json.dumps(dict(refine=refine,max_res=max(x['res'] for x in out),max_orth=max(x['orth'] for x in out),results=out)))
    assert refine<.015
~~~
