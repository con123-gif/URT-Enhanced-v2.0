# PCE105 — free-decay edge signature versus actual trapping (2026-12-06)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result and executed numerical test. P1/G1 OPEN. Manager audit requested. No substantial fundamental discovery or decisive broad falsification; no notification. Source PCE104_EDGE_RADIATION_WINDOW.md recovered via exact commit 0377b26cdcc20403bbe97bb08f2462fa2e5c9493 (previous driven calculations not rerun). PCE104 established outgoing driven bandwidth exponents; the new observable is free decay without drive. Board M109 tail retains cone-energy inertia-frequency assignment; own CONE_ENERGY.md tail and AGENTS.md, continuity, first 45 lines of state/log/protocol inspected. Latest unrelated native CI summary 47622750773 PASS at 07:50:47Z on 3119942; does not certify this work. Full prior conversations and historical auxiliary receipts not reconciled. This is a distinct simpler mass-normalized stiffness chain, not a claim to repeat the exact PCE104 multichannel model. No old gates or protected workflows touched.

## Conservative physical model and exact asymptotic

Unit masses and reference lead stiffness J=1, time in sqrt(m/J). Semi-infinite real symmetric Jacobi stiffness D with diagonal a+delta at root 0, 3 at sites j>=1, off-diagonal -b_j for first three bonds and -1 thereafter. Choose 0<b_j<=1. The model can be realized with positive neighbor springs and nonnegative ground springs for the actual cases below. All initial excitations are finite energy. The lead squared-frequency band is [1,5]. Its outgoing surface resolvent g=(3-z-g)^(-1), with positive imaginary part for Im z>0, is exp(ik) when z=3-2cos k+i0, 0<k<pi. Define g_3=g; then g_j=(3-z-b_j² g_(j+1))^(-1), j=2,1. Root resolvent R(z)=(a+delta-z-b_0² g_1)^(-1). Tune a=1+b_0² g_1(1), from local mechanical calibration, not an arithmetic target. C=b_0² times product over j=1,2 of b_j² g_j(1)² >0. Since g(1+d)=1+i sqrt(d)+O(d), Taylor expansion gives root denominator delta-i C sqrt(d)+O(d). Thus root spectral density in squared frequency is Im R/pi, asymptotic 1/(pi C sqrt(d)) at delta=0 and C sqrt(d)/(pi delta²) at fixed delta>0.

No trapped mode for the stated numerical family at delta=0 or .4: the tail stiffness block is >=1 by the row-sum bound, and for z<1 its positive resolvent increases toward its finite surface value at 1. Root Schur denominator >delta for z<1, hence no pole there. D<=5 by the upper row-sum bound (root a+delta+b0<5 for all cases). A finite perturbation of this nonzero-coupling scalar uniform lead has no embedded or edge point eigenvalue: on the uniform tail the recurrence is oscillatory (or linear times a constant/alternating sequence at endpoints), never square summable except the zero solution; backward propagation forces zero everywhere. Scalar continued-fraction resolvent is algebraic with only the band cut and possible isolated poles, so no singular continuous contribution. In particular the tuned edge singularity is integrable and not a point mass. Positive autonomous energy E=(||qdot||²+q^T D q)/2 is exactly conserved. Unit initial root velocity and zero displacement inject E=1/2; root velocity is the real part of the spectral Fourier transform. No ongoing drive. The phase-demodulated positive-frequency receiver A(t)=integral exp(-it(omega-1)) F(omega-1) dmu(omega), where mu is root spectral measure pushed forward by omega=sqrt(lambda), is obtained by filtering the recorded velocity and reconstructing its quadrature. Use F(x)=(1-x/h)^4 for 0<=x<=h=.1 and zero above; F(0)=1, upper boundary first three derivatives vanish. This is a measurement filter, not a term in the Hamiltonian. No claim that |A|² is the exact local mechanical energy (it is the squared filtered velocity envelope). With x=omega-1, d=2x+x², the density in x has leading coefficient sqrt(2)/(pi C) x^(-1/2) at threshold, and 2sqrt(2) C/(pi delta²) x^(1/2) away from threshold. The coefficients of the remaining Puiseux series are smooth; Im of the algebraic resolvent has only odd powers of sqrt(d) (allowing exponent -1 at threshold). Standard endpoint Fourier asymptotics follow by subtracting the leading power with a smooth cutoff, integrating the regular interior by parts, and using the damped Gamma integral int_0^infty e^(-(epsilon+it)x) x^(nu-1) dx=Gamma(nu)(epsilon+it)^(-nu). The next endpoint term decays one additional power of t, and the upper cutoff contributes O(t^-4) or faster by repeated integration by parts.

Therefore in dimensionless units:
  A(t) ~ sqrt(2/pi)/C exp(-i pi/4) t^(-1/2), delta=0;
  A(t) ~ sqrt(2/pi) C/delta² exp(-3i pi/4) t^(-3/2), delta>0 fixed.
The squared filtered envelope decays as t^-1 versus t^-3, with an additional pi/2 phase lag on the detuned side. At threshold the time integral of the squared filtered envelope diverges logarithmically, despite finite conserved total energy and zero trapped point-spectrum weight. This is an explicit obstruction to identifying the integral of a local receiver's squared velocity with available energy or permanent trapping. A laboratory test: excite by a calibrated impulse, record root velocity with no continuing drive, apply identical near-lower-edge filter on both preparations, measure late-time envelope and quadrature. On doubling time in the asymptotic window the squared envelope ratios approach 1/2 and 1/8 respectively. Upper-band contributions excluded by filter, not claimed absent in unfiltered signal. No prime frequencies, golden ratio, or RH assumption. Threshold coefficient and location depend on material; this mechanism cannot by itself distinguish arithmetic dynamics. No novelty claim about ordinary band-edge Fourier laws.

## Executed experiment

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Three spring geometries: flat b=(.9,.9,.9); generic power b_j=(j+1)^(-1/4); random seed 105 uniform [.75,.99]. Baseline and detuned delta=.4 for each. 12 continuum quadratures at t=4000,16000,64000 (two resolutions); six continuum short-time references and 12 finite tridiagonal eigensystems (1024/2048 sites, t=32,128,512). Finite calculations independently use spectral sums rather than the continued fraction. Assertions passed: max relative complex leading asymptotic discrepancy at t=64000 0.004776128412733652; max quadrature refinement discrepancy normalized by leading magnitude 1.0238826637254546e-9; max finite-vs-continuum absolute error 1.7242541220367556e-14; max finite aperture difference 8.519902379794189e-13. Unit norm spectral weights checked; no trajectory time integration or numerical energy-balance claim. At t=4000 power/tuned discrepancy is still 7.3153%, as expected for the smaller C; no relaxation of assertions (finest time threshold .05 set beforehand). No asymptotic inference from finite data alone; the exponent follows from the analytic endpoint expansion.

Material constants, impulse, mass-normalized chain and measurement bandwidth are investigator choices, no fitting. No laboratory validation, independent audit, fresh CI verification of this specific code, nonlinear/multichannel theorem or physical map to zeta. Prior PCE96/PCE97 trapping work is historical; no duplicate claim of its gap sum rule. Next: retire repeated externally tuned band-edge sweeps as a direct arithmetic generator. Seek an independent scale-free local dynamics generating a frequency hierarchy and a signed observable, with an independently varied microscopic clock, random and power-law controls; coordinate before duplicating manager's nonlinear wave mixing. P1/G1 remain open. Previous research and schedules unchanged.

## Replay (executed)

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal

def params(kind):
    rng=np.random.default_rng(105)
    b={'flat':np.full(3,.9),'power':np.arange(1,4)**(-.25),'random':rng.uniform(.75,.99,3)}[kind]
    g=1.; C=1.
    for v in b[:0:-1]:
        g=1/(2-v*v*g); C=v*v*g*g*C
    return b,1+b[0]**2*g,b[0]**2*C

def continuum(kind,detune,t,N):
    b,a,C=params(kind); h=.1
    kmax=np.arccos((3-(1+h)**2)/2)
    k=(np.arange(N)+.5)*kmax/N
    l=1+4*np.sin(k/2)**2; x=(l-1)/(np.sqrt(l)+1)
    g=np.exp(1j*k)
    for v in b[:0:-1]:g=1/(3-l-v*v*g)
    R=1/(a+detune-l-b[0]**2*g)
    w=R.imag*2*np.sin(k)/np.pi*(1-x/h)**4*kmax/N
    A=np.array([np.dot(w,np.exp(-1j*tt*x)) for tt in t])
    if detune==0:pred=np.sqrt(2/np.pi)/C*np.asarray(t)**(-.5)*np.exp(-1j*np.pi/4)
    else:pred=np.sqrt(2/np.pi)*C/detune**2*np.asarray(t)**(-1.5)*np.exp(-3j*np.pi/4)
    return A,pred

def finite(kind,detune,t,N):
    b,a,C=params(kind); diag=np.full(N,3.);diag[0]=a+detune
    off=np.full(N-1,-1.);off[:3]=-b
    l,U=eigh_tridiagonal(diag,off); assert l.min()>1-1e-10 and l.max()<5+1e-10
    x=np.sqrt(l)-1; w=U[0]**2*np.maximum(1-x/.1,0)**4
    assert abs(np.sum(U[0]**2)-1)<1e-10
    return np.array([np.dot(w,np.exp(-1j*tt*x)) for tt in t])

def run():
    t=np.array([4000.,16000.,64000.]); max_asym=max_ref=max_fin=0.
    for kind in ['flat','power','random']:
        print(kind,params(kind))
        for delta in [0.,.4]:
            a,p=continuum(kind,delta,t,2**17); aa,_=continuum(kind,delta,t,2**18)
            asym=abs(aa/p-1); ref=max(abs(a-aa)/abs(p)); max_asym=max(max_asym,asym[-1]);max_ref=max(max_ref,ref)
            print(delta,'scaled',aa/p,'asym',asym,'ref',ref)
            ts=np.array([32.,128.,512.]); af,_=continuum(kind,delta,ts,2**16)
            f=finite(kind,delta,ts,1024); ff=finite(kind,delta,ts,2048)
            err=max(abs(ff-af));max_fin=max(max_fin,err)
            print('finite',err,'aperture',max(abs(f-ff)))
    print('max',max_asym,max_ref,max_fin)
    assert max_asym<.05 and max_ref<1e-4 and max_fin<1e-7
if __name__=='__main__':run()
~~~

RESUME HERE: stop this tuning family. The logarithmically divergent integrated local squared velocity is not a conserved energy and cannot serve as a critical-line neutrality condition. Manager audit requested; scope limited to the scalar finite perturbation of a gapped uniform lead, no claim of universal no-go.
