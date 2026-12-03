# SC34 — autonomous adjoint scalar–gauge scale breaking and broadband pair threshold

2026-12-03, Spiral Computation lane. Root AGENTS read (8db0201d), continuity protocol read, BOARD M31 blob 547561101f5d4c1a2ae3a5eb474734bf2227bab6, SC33 exact source commit 39d632b48dfb2bdf6ba0b66e21aa400f5ff45382 and main SPIRAL_COMPUTATION.md b5cf0ec0 read. Dedicated project per user correction; older Cathedral gate and workflows not touched. SC33 exact energy stress and continuous scale covariance motivates introducing a genuine vacuum scale. M31 external U(1) probe and PG product array are different models; not duplicated. Full Nov23-Dec1 transcripts, all individual peer notes, and the separate folder AGENTS (404) not recovered. No claim of literature novelty. No user notification warranted.

## Derivation: reciprocal scale and a physical pair threshold

In classical SU(2) Yang–Mills with an adjoint real scalar, use transverse-independent invariant fields A_y=u T1, A_z=v T2, A_x=A_0=0 and Phi=w T3. Periodic x; generators normalized so color cross products have coefficient g. In natural units c=hbar=1, g and lambda are dimensionless, fields and vacuum scale v0 have mass dimension one. The reduced potential is

V=g²(u²v²+w²(u²+v²))/2 + lambda(w²-v0²)²/4.

Lagrangian density (|q_t|²-|q_x|²)/2 - V, q=(u,v,w). All force components follow from the same potential; q_tt-q_xx=-grad V. Gauss law vanishes since each A_i and E_i have parallel color and [Phi,Phi_t]=0, and no other color components are forced by the double commutators (x component also vanishes). This is a restricted continuum sector, not full 3D evolution or quantum gauge theory. Energy density e=(|q_t|²+|q_x|²)/2+V, flux j=-q_t dot q_x, e_t+j_x=0. Integrated energy per transverse area and momentum are conserved by periodicity. e_tt-e_xx=-2 V_xx as in SC33 but with the full gauge–scalar potential.

Around u=v=0, w=v0>0, masses m_A=g v0 and m_H=sqrt(2 lambda)v0 follow from the Hessian. This breaks the fixed-parameter SC33 classical scaling; v0 is a model parameter, not a derived fundamental scale. Frequencies have units c/ell after nondimensionalizing, with masses measured as inverse length in natural units. At small gauge amplitude epsilon and initial scalar exactly at vacuum with zero velocity, write u=epsilon U+O(epsilon³), v=epsilon Vg+O(epsilon³), h=w-v0=epsilon² H+O(epsilon⁴) on fixed smooth finite time intervals. These orders follow from polynomial forces, parity under simultaneous gauge sign reversal, and smooth dependence in finite spectral truncations; continuum perturbative statement assumes smooth local solutions. U,Vg solve free massive wave equations. Leading scalar receiver equation H_tt-H_xx+m_H² H=-g² v0(U²+Vg²). Feedback is retained in the full simulated equations, not ignored. The leading receiver is computed independently.

For two positive-frequency gauge waves with real momenta k,l, omega(k)=sqrt(k²+m_A²). Set k=m_A sinh a, l=m_A sinh b. Exact invariant of sum and difference four-vectors:
(omega(k)+omega(l))²-(k+l)²=4 m_A² cosh²((a-b)/2),
(omega(k)-omega(l))²-(k-l)²=-4 m_A² sinh²((a-b)/2).
Consequently **no on-shell massive scalar can be produced by the leading difference-frequency channel**, and the sum-frequency channel requires m_H>=2m_A. Equality requires k=l (matching rapidities), not a golden ratio. In infinite continuous momentum space every ratio >=2 has a kinematic solution, but actual population, matrix element and momentum conservation still matter. In the finite periodic preparation only discrete pairs exist, so above threshold resonance is not guaranteed. At any fixed finite mode set below threshold, all detunings from the positive scalar mass shell are nonzero and the leading response is bounded uniformly in time for that fixed set (not an all-time nonlinear bound or uniform over unbounded k). Finite-time off-shell response is nonzero. Higher-order channels and nonlinear broadening are not excluded. This is the usual relativistic pair threshold, not an arithmetic law.

For a forcing C exp(-i Omega t) into scalar Fourier mode q, nu=sqrt(q²+m_H²), zero initial response, the exact multiplier is [exp(-i Omega t)-cos(nu t)+i Omega sin(nu t)/nu]/(nu²-Omega²). At Omega=±nu take the derivative limit [i t exp(-i Omega t)-i sin(nu t)/nu]/(2 Omega). The secular t term distinguishes resonant from bounded off-shell transfer. Expansion of each broadband real gauge branch into signed plane waves gives the entire leading scalar response by summing ordered pairs, without specifying a resonant pair or inserting prime/zeta modes. The mass ratio 2 is deliberately included as a kinematic positive control; same-mode self-pairs are automatically present in the broad inputs. No claim of discovering the ratio by a blind search.

## Local numerical execution

Command OPENBLAS_NUM_THREADS=1 python /tmp/sc34.py in local container, NumPy/SciPy. 72 matched-energy runs (three spectral envelopes, four mass ratios, six seeded paired randomized phases) plus 8 extra baseline/refinement/amplitude runs = 80 autonomous full trajectories; 10000 random momentum-pair inequality checks. All final assertions succeeded. No CI or hardware experiment claimed. Dimensionless g=v0=1, L=2pi, initial mean total energy density E=.004, traveling gauge profiles with integer modes (1,2,4,6) and (2,3,5,7), no individually prepared pair, scalar vacuum initial state. Initial gauge amplitudes rescaled by exact positive solution of Q a²+B a⁴=E (includes quartic interaction). Momentum varies with envelope, not separately matched. Fourier collocation uses real projected derivatives (Nyquist zero); short small-amplitude smooth fields and refinement provide numerical checks, not a rigorous continuum bound.

Measured positive scalar radial energy fraction (scalar time and x gradient plus symmetry-breaking potential; transverse covariant gradients left in interaction energy) peaks over t=0..24, 121 samples. This is not all scalar stress energy or an asymptotic transfer efficiency. The radial observable h=w-v0 is a gauge-fixed signed field; it represents the gauge-invariant radial deviation |Phi|-v0 in the positive-vacuum neighborhood. The phase-sampling SE is not a discretization or laboratory uncertainty. Table: envelope, mH/mA, mean peak scalar fraction ± SE, maximum relative trajectory L² scalar displacement error against independent free-wave receiver:

| Envelope | ratio | mean peak fraction | SE | max error |
|---|---:|---:|---:|---:|
| golden | 1 | .000240948860 | .000007434540 | .003153566 |
| golden | phi | .000534749567 | .000032409362 | .002128108 |
| golden | 2 | .001427329586 | .000048154040 | .002333669 |
| golden | 2.4 | .000811297803 | .000062452403 | .001299709 |
| power | 1 | .000229020313 | .000007673423 | .003084561 |
| power | phi | .000492171861 | .000031020614 | .002093685 |
| power | 2 | .001327126826 | .000047509745 | .002287781 |
| power | 2.4 | .000773249554 | .000060428215 | .001261010 |
| flat | 1 | .000145235937 | .000010841644 | .001840348 |
| flat | phi | .000317290066 | .000035232675 | .001237434 |
| flat | 2 | .000616378892 | .000047411396 | .001254115 |
| flat | 2.4 | .000469450551 | .000034951381 | .000753003 |

Maximum base energy drift 6.290271636899547e-10 (including extra weak-amplitude runs, max 9.563237979293149e-10); maximum base relative displacement error .003153565949129579. Golden envelope yields larger transfer in this preparation, but all envelopes favor the same ordinary kinematic positive control 2 among the sampled ratios. No prime specificity. Above-threshold 2.4 not deliberately tuned to a discrete pair. No inference of universal optimal mass from four ratios. Refinement (64 to128, max timestep .06 to .03) maximum absolute complex Fourier displacement discrepancy for indices 0..19: 5.961556046745182e-12 at phi; 6.291678524004754e-12 at 2. These joint refinement checks do not isolate spatial from temporal error. For golden seed 0 with E=.004,.002,.001, relative trajectory error at phi .002128108,.001064227,.000532158; at 2 .001994309,.000997537,.000498865. This is consistent with relative O(epsilon²) perturbative correction. Random kinematic checks min sum invariant 4.000000001586585, max difference invariant -1.5865668167976697e-9. The exact rapidity proof, not the finite random check, establishes the threshold.

### Reproduction (executed source)

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from math import sqrt,pi
rng=np.random.default_rng(20261203)
phi=(1+sqrt(5))/2
modes=np.array([[1,2,4,6],[2,3,5,7]])
phases=rng.uniform(0,2*pi,(6,2,4))
# Independent response to one complex forcing exp(-i*om*t).
def kernel(t,nu,om):
    if abs(nu-abs(om))<1e-10:
        return (1j*t*np.exp(-1j*om*t)-1j*np.sin(nu*t)/nu)/(2*om)
    return (np.exp(-1j*om*t)-np.cos(nu*t)+1j*om/nu*np.sin(nu*t))/(nu*nu-om*om)
def run(N,amp,phase,mH,E=.004,T=24.,nt=121,maxstep=.06):
    x=np.arange(N)*2*pi/N; k=np.fft.fftfreq(N,1/N); om=np.sqrt(modes*modes+1)
    ang=modes[:,:,None]*x+phase[:,:,None]
    u=np.sum(amp[None,:,None]*np.cos(ang),axis=1)
    p=np.sum(amp[None,:,None]*om[:,:,None]*np.sin(ang),axis=1)
    def dx(z):return np.fft.ifft(1j*k*np.fft.fft(z,axis=-1),axis=-1).real
    Q=np.mean(np.sum(p*p+dx(u)**2+u*u,axis=0))/2; B=np.mean((u[0]*u[1])**2)/2
    a2=2*E/(Q+sqrt(Q*Q+4*B*E)); a=sqrt(a2);u*=a;p*=a
    lam=mH*mH/2
    def rhs(t,y):
        q,p=y.reshape(2,3,N);u,v,w=q
        force=np.array([u*(v*v+w*w),v*(u*u+w*w),w*(u*u+v*v+lam*(w*w-1))])
        return np.array([p,dx(dx(q))-force]).ravel()
    tt=np.linspace(0,T,nt)
    sol=solve_ivp(rhs,(0,T),np.array([np.vstack([u,np.ones(N)]),np.vstack([p,np.zeros(N)])]).ravel(),t_eval=tt,method='DOP853',rtol=2e-10,atol=2e-12,max_step=maxstep)
    assert sol.success
    q,p=sol.y.T.reshape(nt,2,3,N).transpose(1,0,2,3)
    u,v,w=q.transpose(1,0,2)
    V=(u*u*v*v+w*w*(u*u+v*v))/2+lam*(w*w-1)**2/4
    energy=np.mean(np.sum(p*p+dx(q)**2,axis=1)/2+V,axis=1)
    h=w-1; hf=np.fft.fft(h,axis=-1)/N
    # Independently expand the two free gauge waves into signed plane waves.
    pred=np.zeros_like(hf)
    for j in range(2):
        terms=[(s*modes[j,l],s*om[j,l],a*amp[l]/2*np.exp(1j*s*phase[j,l])) for l in range(4) for s in [-1,1]]
        for ka,oa,ca in terms:
            for kb,ob,cb in terms:
                kk=ka+kb; oo=oa+ob; nu=sqrt(kk*kk+mH*mH)
                pred[:,kk%N]-=ca*cb*kernel(tt,nu,oo)
    err=np.linalg.norm(hf-pred)/np.linalg.norm(pred)
    # Positive scalar-only energy; interaction remains in total energy, not double counted.
    Eh=np.mean((p[:,2]**2+dx(h)**2)/2+lam*(w*w-1)**2/4,axis=1)
    norm=np.sqrt(np.sum(abs(hf)**2,axis=1)); prednorm=np.sqrt(np.sum(abs(pred)**2,axis=1))
    drift=max(abs(energy/E-1)); assert drift<1e-7 and err<.08,(mH,drift,err)
    return dict(drift=float(drift),error=float(err),peak=float(max(Eh)/E),final=float(Eh[-1]/E),rms=float(np.sqrt(np.mean(norm**2))),max_h=float(max(norm)),predmax=float(max(prednorm))),hf
configs=[('golden',phi**(-np.arange(4)/2)),('power',(1+np.arange(4))**(-.5)),('flat',np.ones(4))]
rows=[]
for name,amp in configs:
    for mH in [1.,phi,2.,2.4]:
        for j,phase in enumerate(phases):
            r,_=run(64,amp,phase,mH);rows.append((name,mH,j,r))
for name,amp in configs:
    for mH in [1.,phi,2.,2.4]:
        rs=[r for n,m,j,r in rows if n==name and m==mH]
        v=np.array([r['peak'] for r in rs]);print(name,mH,'peak scalar fraction',v.mean(),v.std(ddof=1)/sqrt(len(v)),'max error',max(r['error'] for r in rs))
print('max drift',max(r['drift'] for n,m,j,r in rows),'max error',max(r['error'] for n,m,j,r in rows))
for mH in [phi,2.]:
    amp=configs[0][1];a,A=run(64,amp,phases[0],mH);b,B=run(128,amp,phases[0],mH,maxstep=.03)
    d=np.max(abs(A[:,:20]-B[:,:20]));assert d<1e-8; print('refine',mH,d,a,b)
    for E in [.002,.001]:
        r,_=run(64,amp,phases[0],mH,E=E);print('amplitude',mH,E,r)
# Kinematic identity across arbitrary real momenta, including random controls.
ks=rng.uniform(-20,20,(10000,2));a,b=ks.T;oa=np.sqrt(1+a*a);ob=np.sqrt(1+b*b)
sum_inv=(oa+ob)**2-(a+b)**2;diff_inv=(oa-ob)**2-(a-b)**2
assert sum_inv.min()>=4-1e-10 and diff_inv.max()<=1e-10
print('kinematics',sum_inv.min(),diff_inv.max())
~~~

## Manager handoff / resume

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped energy and mass-shell selection rules; independent audit and hardware validation outstanding. Falsifiable prediction: in a calibrated reciprocal massive-wave analog with a scalar displacement receiver and known group velocities, monitor the sum-frequency pole as the independently adjustable scalar mass crosses twice the gauge mass, at matched energy and momentum-resolved reception; difference-frequency on-shell response remains absent at quadratic order for equal-speed massive dispersion. Verify finite-band broadening and backreaction separately. Neither scalar mass nor coupling is fixed by arithmetic, and this is not a new fundamental law. Massless moduli limit not run (zero-frequency homogeneous forcing requires separate analysis); no left-moving broadband random mixture or quantum dynamics, no actual hardware. All phase and envelope controls are finite. Next: avoid another ratio sweep. Investigate whether a dynamically produced distribution of scales can support repeated reciprocal conversion while maintaining energy budget, e.g. a stable heterogeneous scalar background with locally generated wave gaps; distinguish ordinary mass-shell effects from any arithmetic observable and compare generic controls. P1 remains open; no change to schedules or other lanes.