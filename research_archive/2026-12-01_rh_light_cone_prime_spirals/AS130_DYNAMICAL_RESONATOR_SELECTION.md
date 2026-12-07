# AS130 — Dynamical internal resonators: symmetry-protected acoustic modes, neutral-source suppression
2026-12-07. Arithmetic Spectrum lane; manager handoff. Resumes AS129 commit 47c1beba5fd56d8f5fd9bb3ce3b7b585da479eaa (read at commit and current branch). Read AGENTS, opening research state/log/protocol/continuity, CI summary and opening RH BOARD; full historical archive/board not exhaustively reviewed. User's physics-discovery directive overrides old proof lanes. No physical gates, previous files or schedules changed.

## Hypothesis and physical test
Does coupling dynamical local oscillators to a conservative mediator select a universal critical frequency or a logarithmic spectrum without arithmetic input? Use a periodic d-dimensional nearest-neighbor carrier array u and one inertial internal displacement v per cell, both mass M. Hamiltonian H = sum_i (p_ui^2+p_vi^2)/(2M) + sum_edges K_ij(u_i-u_j)^2/2 + sum_i k_i(u_i-v_i)^2/2 + M Omega^2 sum_i(u_i^2+v_i^2)/2. Scale time by sqrt(M/K0), length by lattice spacing a, displacement by an arbitrary common unit. Dimensionless stiffness kappa_i=k_i/K0, pin= M Omega^2/K0. Clean reference K_ij=K0, kappa=1; controls change kappa, uniform pinning, dimension, and independently random positive carrier and local spring constants in [0.5,1.5]. These are investigator-chosen models, not URT-derived parameters. No primes, zeta modes or RH amplitudes encoded. The shift symmetry u,v -> u+b,v+b at zero pin protects a unique zero mode on a connected finite lattice and conserves total momentum; the Hamiltonian conserves energy. Positive spring constants ensure linear stability. Static internal relaxation v=u leaves the carrier Laplacian unchanged. For time-harmonic modes, local internal inertia instead yields kappa_i(v_i-u_i) = (omega^2-pin) v_i. With no pin and uniform kappa, elimination away from omega^2=kappa gives v=kappa/(kappa-omega^2) u, so carrier dynamic mass is M[1+kappa/(kappa-omega^2)]. This gives a tunable local resonance rather than a universal threshold.

Clean dispersion: lambda=omega^2 = pin + (L(k)+2 kappa +/- sqrt(L(k)^2+4 kappa^2))/2, L(k)=4 sum sin^2(k_a a/2). Acoustic omega ~ a|k| sqrt(K0/(2M)) in physical units, optical threshold sqrt(2 kappa) in dimensionless units at zero pin. At nonzero pin gap sqrt(pin). Bounded positive springs in the disordered model give quadratic-form inequalities 0.5 K_clean <= K_random <= 1.5 K_clean, at pin=0 and kappa reference 1. Min-max gives finite-volume spectral counting bounds N_clean(omega/sqrt(1.5)) <= N_random(omega) <= N_clean(omega/sqrt(0.5)) for positive modes, with the common zero omitted. In the infinite-volume low-frequency regime the clean count per cell scales as omega^d, hence the bounded-disorder models are bracketed by ordinary power laws, not asymptotically omega log(1/omega) in d=1. At fixed lattice cutoff the entire spectrum is bounded, so do not confuse low-frequency thermodynamic scaling with Riemann's high-frequency counting. The bounds say nothing about singular or scale-free disorder outside the specified class.

Independent observable: for mass-normalized eigenvectors define spatially averaged common/relative force weights wc=sum|v_i+u_i|^2/2 and wr=sum|v_i-u_i|^2/2. Sum over all modes equals number of cells N for each. Local equation gives v_i-u_i = [(omega^2-pin)/(2 kappa_i-(omega^2-pin))](v_i+u_i) whenever denominator nonzero. For pin=0 and 0<omega^2<kappa_min, wr <= [omega^2/(2 kappa_min-omega^2)]^2 wc exactly. The same bound at cutoff omega applies to cumulative relative/common weight in that window, proving quartic low-frequency suppression for a momentum-neutral pair impulse even when modes exist. This is a physical source-selection effect, not absence of modes or critical-line localization. For uniform kappa, clean low-frequency ratio of cumulative weights asymptotes to d/(d+4) times omega^4/(4 kappa^2) using density proportional to omega^(d-1). Weights represent equal-norm velocity impulses (initial modal energy shares), not optical conductivity.

## Executed results
23 full dense eigendecompositions (five size/dimension configurations, three random realizations plus clean for each; two altered couplings and one pinned control), 16 independent time propagations at two steps. Local Python/NumPy/SciPy sandbox; all programmed assertions passed, no independent CI/lab validation. Frequencies in dimensionless sqrt(K0/M) units. At n=512, d=1, positive-mode counts at omega=.10,.15,.20,.30,.40,.50:
clean [22,34,46,70,96,126]; seed17 [24,36,48,75,103,136]; seed43 [24,36,48,74,103,136]; seed89 [24,36,48,75,105,137].
Cumulative relative/common ratios at omega=.20: clean 8.73e-5, random 1.13e-4,1.12e-4,1.12e-4. At omega=.50: .00419,.00671,.00673,.00696. Four-point log-log count slopes (.10-.30): 1.05338,1.03477,1.02334,1.03477. Relative/common ratio slopes 4.06035,4.01965,3.97716,4.03225. At n=20,d=2, counts at .30,.40,.50: clean [4,8,20], random [8,9,20],[7,8,20],[7,10,20]; too coarse for precision d=2 exponent. Clean 1D first positive frequency halves with each size doubling (n=128 .0346961,256 .0173533,512 .00867729). Random n=512 first positive frequencies .00822715,.00814332,.00818426. Clean 1D gap between two bands: kappa=.25 [.48419,.70711], kappa=1 [.87403,1.41421], kappa=4 [1.23607,2.82843]. Pin=.09 produces lowest frequency .3 exactly. Random 512-cell gap edges [.98884,1.18690],[.97958,1.20819],[.99202,1.14875]. These are sample band edges, not a proof of gap for every disorder realization.
Pulse test: n=128, equal unit kinetic norm, common or relative impulse at one cell, duration 60. dt=.05 clean absolute carrier displacement peaks at distance 24: common .638035, relative .108031. Random pairs: .675060/.014126, .633708/.011069, .663847/.020389. Max peak-amplitude discrepancy between dt=.1 and .05: .000798223. Peak time discrepancy up to 22.55 due to ambiguous global maxima; no reliable arrival-time estimate claimed. Finite periodic geometry, peak amplitude over fixed window not transmission coefficient or asymptotic decay.
Max eigen residual 1.895e-14, local equation residual 3.610e-15, clean Fourier spectrum discrepancy 1.066e-14, relative staggered-energy error 7.705e-14, momentum drift 3.278e-13. Code reports all measurements and enforces mode weight, completeness, stability, residual and conservation assertions.

## Assessment / next
Symmetry, not arithmetic, protects gaplessness here. Relative excitation hides low-frequency acoustic energy with quartic suppression, a direct example of why observed spectral thresholds cannot be equated with the intrinsic spectrum. This mechanism is conventional coupled-oscillator dynamics; no novelty established, no prime or zeta spectrum emergent, no decisive falsification of broader RH-as-physics. Limitations: imposed shift symmetry, scalar harmonic degrees, bounded disorder, equal masses, periodic finite arrays, three random seeds, chosen force probes, no nonlinear emergence or continuum laboratory validation. Peak-time refinement is poor, as recorded above. Board read; direct manager receipt unconfirmed. Next: compare a genuinely nonlinear symmetry-breaking model or singular geometry with an independent scale-selection mechanism; do not repeat bounded harmonic networks or infer a universal law from a detector's weight. This note is the handoff. Local checkpoint only until repository write succeeds.

## Executable Python (OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python script.py)
```python
import numpy as np
from scipy.linalg import eigh
import json

# Unit mass, lattice spacing, spring and time sqrt(M/K); periodic d-dimensional ring/grid.
# Relative drive is force on internal oscillator and equal opposite force on carrier.
def make(n,d,seed=None,random_local=False,kappa=1.,pin=0.):
    N=n**d; grid=np.arange(N).reshape((n,)*d); rng=np.random.default_rng(seed)
    K=np.zeros((2*N,2*N)); edges=[]
    def add(i,j,k):
        np.add.at(K,(i,i),k);np.add.at(K,(j,j),k);np.add.at(K,(i,j),-k);np.add.at(K,(j,i),-k)
    i=grid.ravel()
    for a in range(d):
        j=np.roll(grid,-1,axis=a).ravel(); k=np.ones(N) if seed is None else rng.uniform(.5,1.5,N)
        add(i,j,k);edges.extend(zip(i,j,k))
    kap=np.full(N,kappa) if not random_local else kappa*rng.uniform(.5,1.5,N)
    add(i,i+N,kap); K+=pin*np.eye(2*N)
    return K,kap

def spectra(n,d,seed=None,random_local=False,kappa=1.,pin=0.):
    K,kap=make(n,d,seed,random_local,kappa,pin);N=n**d
    lam,U=eigh(K,driver='evd'); assert lam[0]>-1e-10
    if pin==0: assert abs(lam[0])<1e-10 and lam[1]>0
    else: assert abs(lam[0]-pin)<1e-10
    res=np.max(np.linalg.norm(K@U-U*lam,axis=0));assert res<1e-10
    u,v=U[:N],U[N:]; relation=np.max(abs(kap[:,None]*(v-u)-(lam-pin)*v));assert relation<1e-10
    w=np.sqrt(np.maximum(lam,0)); freqs=np.array([.10,.15,.20,.30,.40,.50]);mask=(w[None,:]<=freqs[:,None])&(lam[None,:]>1e-10)
    # Spatially averaged spectral response: unit norm relative/common impulses.
    wr=np.sum((v-u)**2,axis=0)/2;wc=np.sum((v+u)**2,axis=0)/2
    assert abs(wr.sum()-N)<1e-8 and abs(wc.sum()-N)<1e-8
    count=mask.sum(axis=1);sr=mask@wr;sc=mask@wc
    # Exact relative equation forces mode weight bound (pin=0): wr/wc <= [lambda/(2*kmin-lambda)]^2 for lambda<kmin.
    sel=(lam-pin>1e-10)&(lam-pin<kap.min())
    rat=(lam[sel]-pin)/(2*kap.min()-(lam[sel]-pin))
    assert np.max(wr[sel]-rat**2*wc[sel],initial=0)<1e-12
    analytic=None
    if seed is None:
        q=2-2*np.cos(2*np.pi*np.arange(n)/n); L=np.zeros((n,)*d)
        for a in range(d):
            shape=[1]*d;shape[a]=n;L+=q.reshape(shape)
        a=(L+2*kappa-np.sqrt(L*L+4*kappa*kappa))/2+pin
        b=(L+2*kappa+np.sqrt(L*L+4*kappa*kappa))/2+pin
        analytic=float(np.max(abs(lam-np.sort(np.r_[a.ravel(),b.ravel()]))));assert analytic<1e-10
    return dict(n=n,d=d,seed=seed,random_local=random_local,kappa=kappa,pin=pin,first=float(w[1]),zero=float(lam[0]),count=count.tolist(),relative=sr.tolist(),common=sc.tolist(),ratio=np.divide(sr,sc,out=np.zeros_like(sr),where=sc>0).tolist(),gap_edges=[float(w[N-1]),float(w[N])],residual=float(res),relation=float(relation),analytic=analytic)

def pulse(seed,relative,dt):
    n=128;K,_=make(n,1,seed,True if seed is not None else False);N=n
    x=np.zeros(2*N);vel=np.zeros_like(x);vel[0]=1/np.sqrt(2);vel[N]=(-1 if relative else 1)/np.sqrt(2)
    old=x-dt*vel; E0=.5;P0=vel.sum();err=0.;perr=0.;trace=[]
    # Exact staggered conserved energy for this leapfrog.
    for i in range(round(60/dt)):
        f=K@x;new=2*x-old-dt*dt*f;v=(new-x)/dt
        E=.5*(v@v+new@f);err=max(err,abs(E-E0)/E0);perr=max(perr,abs(v.sum()-P0))
        old,x=x,new;trace.append(x[[8,16,24]].tolist())
    assert err<1e-10 and perr<1e-9
    trace=np.array(trace);times=(1+np.argmax(abs(trace),axis=0))*dt
    return dict(seed=seed,relative=relative,dt=dt,energy_error=err,momentum_error=perr,peak=abs(trace).max(axis=0).tolist(),times=times.tolist())

if __name__=='__main__':
    out=[]
    for n,d in [(128,1),(256,1),(512,1),(12,2),(20,2)]:
        out.append(spectra(n,d))
        for seed in (17,43,89):out.append(spectra(n,d,seed,True))
    for kappa in (.25,4.):out.append(spectra(256,1,kappa=kappa))
    out.append(spectra(256,1,pin=.09))
    pulses=[pulse(seed,r,dt) for seed in (None,17,43,89) for r in (False,True) for dt in (.1,.05)]
    print(json.dumps(dict(spectra=out,pulses=pulses),indent=2))
```
