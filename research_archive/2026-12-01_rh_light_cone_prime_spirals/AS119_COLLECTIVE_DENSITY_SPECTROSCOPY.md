# AS119 — collective density spectroscopy and conserved-current spectral bounds (2026-12-06)

Arithmetic Spectrum lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the model-specific exact sum rule; finite numerical evidence for scaling. No RH proof. AS118 eb8c5cb6 recovered from newtons-cathedral and continued: replace two-body threshold by many-body collective dynamics. Read AGENTS a45bff80, continuity 61459cfd, first sections of current state, log and protocol ca67d897. Physics-first independent RH directive supersedes Cathedral task queue; no named Cathedral operator used. Shared board not located: Space listing empty, RH archive README absent and RH open issue search empty. Historical archive and CI review incomplete. Preserve all prior files and schedules.

Hypothesis: a locally interacting, particle-conserving many-body system might select an intrinsic logarithmic or positive universal frequency threshold through collective density oscillations. Test independently of arithmetic. Ring of L=8,12,16 sites with L/2 hard-core bosons. H=-sum_i J_i (b_i^dag b_{i+1}+h.c.)+V sum_{i,r} p_r (n_i-1/2)(n_{i+r}-1/2). Positive hopping, time-independent Hermitian Hamiltonian, exact particle-number and energy conservation. J mean=1 defines energy unit; time in hbar/J and wave vector q in inverse lattice-spacing units. Nearest neighbour V/J=1, stronger V/J=4, free V=0, normalized power-law interactions r^-2 and r^-3 (half weight at antipodal distance before normalization), three random positive hopping profiles with V/J=1 and fixed mean hopping. No primes, zeta modes or golden constants encoded. O=sum_i f_i(n_i-1/2), f_i=sqrt(2/L) cos(q i), q=2pi m/L, m=1,2; connected probe x=(O-<O>)g. A weak modulated density potential measures the zero-temperature spectral weights |<e|O|g>|^2 at angular frequencies (E_e-E_g)/hbar, not absolute detector power.

Exact prediction: M_k=<x|(H-E_g)^k|x>. All density interactions commute with O. Since [O,b_i^dag b_j]=(f_i-f_j)b_i^dag b_j, double commutation gives M_1=1/2 <[O,[H,O]]>=1/2 sum_i J_i(f_i-f_{i+1})^2 <b_i^dag b_{i+1}+h.c.>. Each bond operator has norm 1, hence M_1 <= J_max(1-cos q) for tested m,L (cosine normalization gives sum_i (f_i-f_{i+1})^2=2(1-cos q)). Consequently if M_0>=c|q| with c>0 in a sequence q->0 and bounded J_max, the centroid is O(|q|), and for every fixed positive gap delta the normalized spectral weight above delta is <= M_1/(delta M_0)->0. A positive universal lower frequency for this density response is therefore impossible under those stated hypotheses; no inference about all models, all observables, or RH. This is established spin-chain sum-rule physics; prior art https://doi.org/10.1103/PhysRevB.26.1311 and https://arxiv.org/abs/0706.4327. The free case at half filling with periodic hard-core bosons maps to antiperiodic fermions for these even particle numbers; q=2pi/L gives one energy 4J sin(pi/L), weight 1/L, and m=2 gives energy 4J sin(2pi/L) cos(pi/L), weight 2/L. These checks use analytic free-particle transitions independent of the Lanczos solver.

Executed in Python/SciPy container: 24 ground-state eigensolves, 48 response configurations, 96 Lanczos projections, largest Hilbert dimension 12870. Initial 64/128 Krylov comparison failed the fixed 1e-5 time autocorrelation tolerance (max 0.00136001497873). Increased to 128/256 without changing tolerance. All final assertions passed. Max ground-state residual 9.42958736207e-13; first moment sum-rule discrepancy 1.47659662275e-14; three moment quadrature discrepancy 3.5527136788e-15; normalized time autocorrelation difference 8.16970054155e-11 over 101 samples t in [0,8/q]; free energy error 1.53210777398e-14 and weight error 1.11022302463e-16.

Selected results at smallest q, centroid in J and width = energy standard deviation in J. Values of width/q are descriptive moments, not peak FWHM.
model | centroid L8 | L12 | L16 | centroid/q L16 | width/q L16 | M0 L16
---|---:|---:|---:|---:|---:|---:
free | 1.530734 | 1.035276 | .780361 | 1.987174 | 0 | .062500
nn | 1.952373 | 1.338250 | 1.013692 | 2.581346 | .326847 | .047245
strong | 3.592317 | 2.784695 | 2.395198 | 6.099321 | 2.643064 | .014414
power2 | 1.776139 | 1.219296 | .926444 | 2.359171 | .122346 | .052407
power3 | 1.854762 | 1.275161 | .968295 | 2.465743 | .206324 | .049889
random17 | 1.937505 | 1.471030 | .908360 | 2.313119 | 1.421333 | .051305
random43 | 2.012515 | 1.285275 | 1.008218 | 2.567405 | 1.402667 | .051606
random89 | 1.975378 | 1.323906 | 1.200906 | 3.058082 | 1.049904 | .042215

Clean weak interaction gives approximately linear collective dispersion in centroid, with slope varying with interaction range. Strong interaction gives markedly smaller static weight and larger centroid/q; finite sizes do not prove a thermodynamic gap. Random controls broaden response; these disorder realizations vary with L and are not a controlled nested thermodynamic sequence. No prime/zeta mode detection or intrinsic logarithmic spectrum demonstrated; no zeta fit was performed. Numerical time-domain convergence does not certify individual unresolved quadrature poles. Model choices, dimension, hopping, interaction values, density profile and observation window selected by investigator. No independent CI or laboratory validation. No decisive falsification of broad RH-as-physics hypothesis. Manager: keep sum-rule bound as a constraint on candidate gapless local density observables, not universal physical law. RESUME HERE: test a genuinely different physical observable, e.g. local current response with an independently introduced gauge flux, and compare physical frequency selection to density response; avoid repeating this finite-size sweep. No routine notification.

Reproduce (Python, numpy, scipy, threadpoolctl). Prints complete 48-row JSON receipt. Code as executed with final Krylov depths:
~~~python
import itertools,json
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh_tridiagonal
from threadpoolctl import threadpool_limits

def model(L,kind):
    bits=np.array([sum(1<<i for i in c) for c in itertools.combinations(range(L),L//2)],dtype=np.int64)
    bits.sort(); N=len(bits); occ=((bits[:,None]>>np.arange(L))&1).astype(float)-.5
    J=np.ones(L); V=1.; r=np.arange(1,L//2+1); p=np.zeros(len(r));p[0]=1
    if kind=='free': V=0.
    if kind=='strong': V=4.
    if kind.startswith('power'):
        p=r.astype(float)**(-float(kind[5:]));p[-1]*=.5;p/=p.sum()
    if kind.startswith('random'):
        J=np.random.default_rng(int(kind[6:])).uniform(.5,1.5,L);J/=J.mean()
    d=V*sum(w*np.sum(occ*np.roll(occ,-int(k),axis=1),axis=1) for k,w in zip(r,p))
    rows=[];cols=[];vals=[];links=[]
    for i in range(L):
        j=(i+1)%L; a=np.flatnonzero(occ[:,i]!=occ[:,j]); b=np.searchsorted(bits,bits[a]^((1<<i)|(1<<j)))
        assert np.all(bits[b]==bits[a]^((1<<i)|(1<<j)))
        rows.extend(a);cols.extend(b);vals.extend(np.full(len(a),-J[i]));links.append((a,b))
    H=(coo_matrix((vals,(rows,cols)),shape=(N,N)).tocsr()+diags(d)).tocsr()
    assert (H-H.T).nnz==0
    E,g=eigsh(H,k=1,which='SA',v0=np.ones(N)/np.sqrt(N),tol=2e-13); g=g[:,0];E=float(E[0]);res=np.linalg.norm(H@g-E*g)
    return H,E,g,occ,J,links,float(res)

def lanczos(H,E,x,M):
    n=np.linalg.norm(x); v=x/n; old=np.zeros_like(v); beta=0.; Q=np.zeros((len(v),M)); a=[]; b=[]
    for k in range(M):
        Q[:,k]=v; z=H@v-E*v-beta*old; alpha=v@z; z-=alpha*v
        B=Q[:,:k+1]
        for _ in range(2):z-=B@(B.T@z)
        bn=np.linalg.norm(z);a.append(alpha)
        if bn<1e-10 or k==M-1:break
        b.append(bn);old,v=v,z/bn;beta=bn
    ev,U=eigh_tridiagonal(np.array(a),np.array(b)); w=U[0]**2*n*n
    return ev,w

def run():
    rows=[]; maximum={k:0. for k in ['ground','fsum','moments','time_refinement','free_energy','free_weight']}
    for L in (8,12,16):
      for kind in ('free','nn','strong','power2','power3','random17','random43','random89'):
        H,E,g,occ,J,links,res=model(L,kind);maximum['ground']=max(maximum['ground'],res)
        for m in (1,2):
          q=2*np.pi*m/L; f=np.sqrt(2/L)*np.cos(q*np.arange(L)); o=occ@f; x=(o-np.dot(g*g,o))*g
          m0=x@x; y=H@x-E*x;m1=x@y;m2=y@y
          fs=sum(.5*J[i]*(f[i]-f[(i+1)%L])**2*np.dot(g[a],g[b]) for i,(a,b) in enumerate(links))
          maximum['fsum']=max(maximum['fsum'],abs(m1-fs)); z=[]; t=np.linspace(0,8/q,101)
          for M in (128,256):
            e,w=lanczos(H,E,x,M); err=max(abs(w.sum()-m0),abs(w@e-m1),abs(w@(e*e)-m2));maximum['moments']=max(maximum['moments'],err)
            z.append((e,w,np.exp(-1j*np.outer(t,e))@w/m0))
          e,w,c=z[-1]; refine=np.max(np.abs(c-z[0][2]));maximum['time_refinement']=max(maximum['time_refinement'],float(refine))
          if kind=='free':
            expected=4*np.sin(q/2)*(1 if m==1 else np.cos(np.pi/L));maximum['free_energy']=max(maximum['free_energy'],abs(m1/m0-expected));maximum['free_weight']=max(maximum['free_weight'],abs(m0-m/L))
          rows.append(dict(L=L,kind=kind,m=m,static=float(m0),first=float(m1),centroid=float(m1/m0),centroid_over_q=float(m1/m0/q),width_over_q=float(np.sqrt(max(0,m2/m0-(m1/m0)**2))/q),weight_below_centroid_half=float(w[e<.5*m1/m0].sum()/m0),time_refinement=float(refine)))
    print(maximum, file=__import__('sys').stderr)
    assert maximum['ground']<1e-9 and maximum['fsum']<1e-9 and maximum['moments']<1e-9 and maximum['time_refinement']<1e-5 and maximum['free_energy']<1e-9 and maximum['free_weight']<1e-9
    return dict(rows=rows,maximum=maximum)
if __name__=='__main__':
  with threadpool_limits(limits=1):print(json.dumps(run(),indent=2))
~~~
