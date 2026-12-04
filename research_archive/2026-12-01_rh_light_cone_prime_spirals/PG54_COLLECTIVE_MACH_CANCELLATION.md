# P-G54 — 2026-12-04 — collective Mach-cone cancellation and a minimum four-source geometry

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact scoped wave-particle model and its source-count theorem. P1/G1 OPEN. No discovery notification: this is a conventional linear-wave interference construction with a new project-specific discriminator, not an independently generated RH law or a literature-priority claim.

Preflight: read root AGENTS (8db0201d), continuity (61459cfd), state (88bfe9fe), log (b8574ef0), protocol (ca67d897), BOARD latest M54 tail, PG53 full (f81268f8ee8f219b8ac628e24b0549f0b8e075ab; commit f14ec493c7f7f4616329c624c82df78d39803ac6), PG51 and PG main tail, PCT53 (8061bcd5), AS58 (7d261c3c), I37. PG53 ruled out sonic/supersonic steady states for a single radial neutral source; PCT53 concerns reciprocal dissipative finite footprint on a ring, AS58 local quantum receiver, I37 finite fusion paths. This run changes the PG53 source geometry, not those other lanes. Current user-supplied arithmetic definitions and previous conversation summaries used; full historical transcripts and all auxiliary records not recovered. No old project, gates, workflows, board or schedules changed. Related established source-cancellation context: https://doi.org/10.1364/JOSAA.21.002216 (Helmholtz nonradiating sources), https://doi.org/10.1121/1.1381020 (supersonic rigid-object field); neither is asserted to contain or exclude this exact theorem.

## Model and exact prediction

Use PG53 units length ell, time ell/c, energy E0, mass E0/c², momentum E0/c; wave speed one. Same real scalar Hamiltonian H=p²/(2M)+ integral [(pi²+|grad u|²)/2+u J(x-X)] dx, now X translates a rigid array along x. For a free planar translation with the prescribed symmetric array and symmetric initial field, transverse force vanishes by reflection. The constrained array is a phenomenological Newtonian rigid support, not a relativistic object or a self-assembling bound cluster. Allow four equal-width smooth radial coupling profiles with signed weights +1 at (+/-A,0), -1 at (0,+/-B). A,B>0 independently calibrated in units ell. If F(k) is the real radial Fourier form factor (rapid or sufficient polynomial decay), then Jhat=2F(k)[cos(A kx)-cos(B ky)]. No prime or zeta data.

Uniformly translating field has pi=-i v kx q, q=-Jhat/(|k|²-v² kx²). For supersonic v>1 the characteristic set consists of ky= +/- r kx, r=sqrt(v²-1). Gradient finite energy demands Jhat vanish on both lines away from origin wherever F is nonzero; otherwise transverse 1/distance divergence of q is not square integrable. For analytic finite source array with nonzero F on an open radial interval this extends to each full line by exponential-polynomial uniqueness.

At design speed v*=sqrt(1+(A/B)²), D=ky²-(A/B)² kx². By cos difference identity, Jhat/D=B² F sinc((A kx+B ky)/2) sinc((A kx-B ky)/2), with sinc z=sin(z)/z and continuous value at zero. Thus q=-B² F sinc sinc is globally regular and has finite gradient and kinetic energy provided |k| F is square integrable. Inverse Fourier transform is a smoothed parallelogram distribution (product of sinc functions is transform of uniform independent segment displacements). In particular for a compact smooth radial profile the traveling response is compactly supported in the Minkowski sum of that profile and those two segments. For Gaussian/power controls it instead decays, no compact support asserted. This is a genuine exact traveling solution of the Hamilton equations: use p=Mv*, phase factor exp(-i kx X), and pi=-i v* kx q. Force -integral kx Im(conj(q) Jhat) vanishes because Jhat and comoving q are real. Reflection also makes net transverse force and, if a symmetric rigid body is given a rotational kinetic term, torque vanish at the prepared orientation. No external driving after preparation. Total translation momentum P=p+integral kx Im(conj(pi)q) and H are conserved by the same cancellation as PG53. This does not permit super-wave-speed signal propagation, or guarantee perturbative stability, spontaneous acceleration or formation. PG53's single radial source no-go is not contradicted; its nonvanishing on shell is absent here.

For fixed nonzero A,B and nonzero radial F, the only positive supersonic design speed for this array is v*: cos(A kx)=cos(B r kx) on an interval implies A²=B² r² by analyticity and second derivatives. Infinitesimal speed detuning delta gives on the characteristic ray Jhat=2F(k) B (v*/r*) kx sin(A kx) delta + O(delta²) pointwise, hence integrated squared on-shell source amplitude grows quadratically for sufficiently decaying F. This is a channel excitation diagnostic, not a calibrated radiated-power measurement. Generic sign imbalance opens the channels at the design speed too.

## Minimum collective count theorem

For any finite collection of distinct 2D source centers (x_i,y_i) with real nonzero weights w_i, common radial profile F nonzero on some open annulus, define projections u_i=x_i+r y_i, z_i=x_i-r y_i at any fixed v>1. The map from points to ordered projection pairs is injective since r>0. Vanishing of Jhat on both characteristic lines is equivalent to the sum of weights over every distinct u and over every distinct z being zero. Proof: on each ray it is an exponential polynomial in kx, and distinct exponentials are linearly independent (Vandermonde system of derivatives). View the sources as weighted edges between the distinct projection vertices in a simple bipartite graph. Every incident vertex must have degree at least two by its zero weight sum. A finite graph with minimum degree two contains a cycle; a simple bipartite cycle has length at least four. Thus at least four distinct nonzero signed emitters are required. Equality is a four-cycle with opposite weights alternating and projection coordinates a Cartesian rectangle, i.e. a parallelogram in real space. Same-sign emitters cannot satisfy cancellation. For arbitrary finite zero-sum arrays, Jhat is divisible by both linear factors locally, with smooth quotient; sufficiency for finite energy additionally requires infrared/UV integrability (for the smooth decaying profiles here, finite differences or factoring the exponential polynomial gives a bounded quotient near the intersecting lines). This count is geometric and not prime-specific: four is composite and larger balanced cycles/unions also exist. There is no arithmetic frequency selection. Independent calibration and preparation of signed sources are essential.

## Executed local numerical certificate

Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 74 autonomous translation trajectories, 6 geometries (3 selected, 3 seeded random), 3 radial profiles (Gaussian, power-law, deterministic mixture), two timesteps and two initial velocities, plus two larger-box design trajectories. The zero-detuning initial field is the exact prepared finite-mode solution; the detuned initial field is the same dressing with particle velocity increment .05, not a detuned steady solution. Max absolute energy drift 1.61990023e-7, max momentum drift 1.02140518e-14. On the design trajectories max speed excursion 3.17868901e-6 and max gradient-norm distance to translating field 2.89897391e-5 (splitting error). Detuned speed excursion relative to its initial speed ranged .00321857874523 to .13598769564040. Larger L=48,64, N=73,97 design speed excursion 4.09086587e-7 and gradient distance 4.89316795e-6. This is a fixed approximate UV cutoff, not a UV convergence test. 108 on-shell integral evaluations across 18 geometry/profile pairs: exact cancellation to <1e-25, detuned and 1% imbalance controls >1e-8 in the chosen units; maximum relative change in intensity/delta² when delta .001 -> .0005 was .00271366622. Truncated integration kx=0..20, not a continuum radiated energy measurement. All assertions executed. No autonomous shape dynamics, microscopic realization, independent audit or laboratory data. Test parameters investigator selected, not fitted. Power-law source shape is a Fourier profile control, not a physical material independently measured in this run.

Reproduction (exact executed code):
~~~python
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(541204)
def shape(w,kind):
    if kind=='gaussian':return w*w*np.exp(-w*w/2)
    if kind=='power':return w*w*(1+w*w/4)**-4
    if kind=='random':return w*w*sum(a*np.exp(-b*w*w/2) for a,b in zip([.35,.51,.22],[.8,1.4,2.1]))
    raise ValueError(kind)
def spectrum(L,N,A,B,kind):
    k=2*np.pi*np.fft.fftfreq(N,d=L/N); x,y=np.meshgrid(k,k,indexing='ij'); x=x.ravel();y=y.ravel();w=np.hypot(x,y);m=w>0;x=x[m];y=y[m];w=w[m]
    F=shape(w,kind)/L; J=2*F*(np.cos(A*x)-np.cos(B*y));v=np.hypot(1,A/B);D=y*y-(A/B)**2*x*x
    q=-B*B*F*np.sinc((A*x+B*y)/(2*np.pi))*np.sinc((A*x-B*y)/(2*np.pi))
    assert np.max(abs(D*q+J))<1e-13
    return x,y,w,J,q,v

def run(L,N,A,B,kind,dt,dv,T=5):
    k,ky,w,J,q,v=spectrum(L,N,A,B,kind);q=q.astype(complex);p=v+dv;X=0.;pi=-1j*k*v*q;co=np.cos(w*dt);si=np.sin(w*dt)
    def obs():
        j=J*np.exp(-1j*k*X);H=.5*p*p+.5*np.sum(abs(pi)**2+w*w*abs(q)**2)+np.real(np.vdot(q,j));P=p+np.sum(k*np.imag(pi.conj()*q));return H,P
    def kick(h):
        nonlocal p,pi
        j=J*np.exp(-1j*k*X);p-=h*np.sum(k*np.imag(q.conj()*j));pi-=h*j
    h0,p0=obs();q0=q.copy();e=np.zeros(4)
    for i in range(round(T/dt)):
        kick(dt/2);X+=dt*p;q,pi=co*q+si*pi/w,co*pi-w*si*q;kick(dt/2)
        if i%10==0 or i==round(T/dt)-1:
            h,P=obs();e=np.maximum(e,[abs(h-h0),abs(P-p0),abs(p-v-dv),np.sqrt(np.sum(w*w*abs(q-q0*np.exp(-1j*k*X))**2))])
    assert e[0]<2e-5 and e[1]<1e-11
    if dv==0:assert e[2]<2e-5 and e[3]<2e-4
    return e,p

def channel(A,B,v,kind,weights=(1,1,-1,-1)):
    r=np.sqrt(v*v-1)
    def f(k):
        J=shape(v*k,kind)*(weights[0]*np.exp(1j*A*k)+weights[1]*np.exp(-1j*A*k)+weights[2]*np.exp(1j*B*r*k)+weights[3]*np.exp(-1j*B*r*k));return abs(J)**2
    return quad(f,0,20,epsabs=1e-11)[0]

if __name__=='__main__':
    maxe=np.zeros(4);dark=np.zeros(4);runs=0; ratios=[];det=[]
    geometries=[(1.,1.),(1.3,.8),(.7,1.4)]+[tuple(rng.uniform(.6,1.5,2)) for _ in range(3)]
    for A,B in geometries:
        for kind in ['gaussian','power','random']:
            v=np.hypot(1,A/B);base=channel(A,B,v,kind);off=channel(A,B,v+.05,kind);imb=channel(A,B,v,kind,(1.01,1,-1,-1));assert base<1e-25 and off>1e-8 and imb>1e-8
            vals=[channel(A,B,v+d,kind)/d**2 for d in [.002,.001,.0005]];ratios.append(abs(vals[2]/vals[1]-1))
            for dt in [.01,.005]:
                for dv in [0.,.05]:
                    e,p=run(32,49,A,B,kind,dt,dv);maxe=np.maximum(maxe,e);runs+=1
                    if dv==0:dark=np.maximum(dark,e)
                    else:det.append(e[2])
    for L,N in [(48,73),(64,97)]:
        e,p=run(L,N,1.,1.,'gaussian',.005,0.);dark=np.maximum(dark,e);maxe=np.maximum(maxe,e);runs+=1;print('aperture',L,e,p)
    print('runs',runs,'max',maxe,'dark',dark,'detuned speed excursion range',min(det),max(det),'max quadratic ratio deviation',max(ratios))
~~~

Physical discriminator: use a linear two-dimensional scalar wave medium, independently measure c, A,B and individual emitter spatial form factors; compare signed four-port array against three-port and same-sign controls and detune speed. Measure both Mach-ray amplitudes and near-field distribution; do not confuse an actively driven array with an autonomous rigid body. The predicted dimensional null velocity is c sqrt(1+(A/B)²), tunable continuously. Any device with dispersion, loss or imperfect signs requires separate calibration. Exact cancellation is narrow in velocity and geometry, not proof of a stability attractor. No prime selection. Manager handoff: audit the minimum four graph theorem and signed sinc solution, particularly the distinction between finite-energy prepared state and spontaneous stabilization. Next investigate if finite-stiffness support (rather than fixed geometry) can retain the projection balance under autonomous deformation; assess force and linear stability before more parameter sweeps. Preserve all previous work.