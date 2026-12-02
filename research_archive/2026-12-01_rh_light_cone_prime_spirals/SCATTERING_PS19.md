# PS19 — 2026-12-02: high-energy robustness under smooth cusp loading, and a sharp-interface false harmonic

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated single-channel radial layer theorem and executed finite-model calculations. P1 OPEN. Manager audit requested. Read AGENTS.md, CONTINUITY_PROTOCOL.md (61459cfd), current BOARD.md (264d7018; P-M22 handoff explicitly requests high-energy load and uniform bandwidth bound), PS12, PS16, PS17 (9156373e), PS18 (d224e46a). PS19 absent at preflight. PS18 establishes local intensity/phase derivative but not high-energy robustness. Here prove a uniform bound for a precisely restricted class of loads and contrast an exact nonsmooth counterexample. This is a fixed metric, positive material density, radial cusp experiment, not nonlinear detection or manager geometry stress. Prior conversations beyond supplied summaries, unrelated Cathedral queues and physical gates not reread; prior work and protected files unchanged. No laboratory/CI execution.

## Wave model and uniform theorem

Use constant transverse cusp mode in dimensionless r=log(y/Y), with m=1/2 and physical time ell/c_wave. Fix metric and put a cross-section-uniform positive inertia n(r)^2=1+epsilon b(r) on 0<=r<=L, n=1 outside. Real field after y^(1/2) conjugation satisfies n² v_tt-v_rr+m²v=0; scalar energy is half integral (n² v_t²+v_r²+m²v²)dr, conserved modulo boundary flux (equivalent to original cusp gradient energy up to boundary term, retain that term in core matching). Time convention exp(-i omega t), k=sqrt(omega²-m²). Incoming from right exp(-ikr), outgoing exp(ikr). An arbitrary lossless single-channel core at r=0 has R0(k), |R0|=1; no assumption on its frequency derivative, no zeta input. Assume the layer is genuinely scalar and does not mix transverse modes, the outer lead is unchanged, and the core's response at r=0 is held fixed. If a full cusp has appreciable evanescent modes incident on the layer, they can return to the core and alter R0; the uniform theorem does NOT bound that coupled multichannel correction or arbitrary interior loads from PS18.

Assume n positive C², equal to 1 with derivative zero at both endpoints. Liouville coordinate x=int_0^r n(a)da, optical length D=x(L), v=n^(-1/2)w. Direct differentiation yields
    -w_xx+V(x)w=omega² w,
    V=m²/n²+n''/(2n³)-3(n')²/(4n⁴),
with primes in r. Q=V-m² supported on [0,D], integrable. In traveling basis w=A(x)e^(-ikx)+B(x)e^(ikx), variation of constants gives a first-order two-component system M(x) with Euclidean matrix norm |Q(x)|/k: the matrix is rank one with entries of absolute size |Q|/(2k). Gronwall on the fundamental matrix U yields ||U-I|| <= exp(||Q||_1/k)-1 = delta_k. At left (A,B)=(1,R0); at right deviations of either amplitude are <=sqrt(2)delta_k. The outward reference-plane reflection R_L=e^(2ikD) B(D)/A(D). Hence uniformly over every unit-modulus R0,
    |R_L exp(-2ikD)/R0-1| <= 2 sqrt(2)delta_k/(1-sqrt(2)delta_k),
whenever denominator positive. The ratio is unit-modulus by conserved Wronskian flux. Thus calibrated residual phase theta=arg(R_L/R0 exp(-2ikD)) is O(1/k) uniformly, with continuous small branch for sufficiently large k. Compared to unloaded physical layer, subtract only 2k(D-L), not 2kD. This is a geometric optical calibration, independently measurable by transit time. No fitted prime coordinates.

Let W(k)=sin²(pi(k-K)/K) on [K,2K]. For calibrated radial-delay perturbation -theta', Fourier coefficient at fixed length a is
    C_K(a)=int theta (W'-iaW) exp(-ika)dk / int W dk.
Even if R0 has arbitrarily sharp phase variations, wherever the derivative is defined the integration-by-parts bound is |C_K(a)| <= sup|theta| (|a|+4/K); otherwise interpret the derivative distributionally. Therefore fixed-length harmonic changes vanish as K grows, with explicit O((|a|+4/K)/K) bound, independent of core resonance widths. This protects any existing scalar-channel length harmonic against this class of smooth radial perturbations, but does not make it arithmetic or generate it. It does not provide uniformity for a growing length range comparable to K, nonuniform transverse loads, core alterations, or the uncalibrated omega derivative. Physical delay uses omega/k and ell/c_wave. Smoothness matters.

## Exact nonarithmetic false-harmonic control

Keep positive density but replace n by a constant n0>1 on length L, with abrupt steps. This is lossless, with v and v_r continuous; no change to exterior threshold. Choose Neumann core R0=1. Then q=sqrt(n0² k²+(n0²-1)m²) and
    R_L=(cos(qL)+i(q/k)sin(qL))/(cos(qL)-i(q/k)sin(qL)).
Write r_k=(q/k-1)/(q/k+1). Algebra gives
    R_L=e^(2iqL)(1-r_k exp(-2iqL))/(1-r_k exp(2iqL)).
For D=n0 L, r_inf=(n0-1)/(n0+1) in (0,1). Since qL-kD=O(1/k), the calibrated phase equals
    theta(k)=2 sum_(j>=1) r_inf^j sin(2jkD)/j + O(1/k)
uniformly at high k (use the absolutely convergent log series and r_k-r_inf=O(k^-2)). In particular at qL=pi/4+j*pi, residual tends to 2 arctan(n0)-pi/2 !=0. The same integration-by-parts estimator shows |C_K(2jD)| -> 2D r_inf^j for every fixed positive j, by Fourier orthogonality in expanding Hann bands; at fixed length not a harmonic the coefficient tends to zero. A generic passive interface therefore creates a full length-harmonic ladder, without primes or zeta. Its spacing is set by material optical length and can coincide with any given prime-log coordinate if fabricated that way; such coincidence is not arithmetic emergence. This is a concrete confounder for PS12-type detection, not a novel claim about Fabry–Perot physics. Smooth radial robustness and sharp radial counterexample leave broader arithmetic-law hypothesis open.

## Executed local calculation

Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Independently propagate v,d=v_r/k by exact constant-cell matrices, not by the Liouville asymptotic. L=2, epsilon=.35; smooth sin^4 profile, polynomial power profile, seeded random smooth Fourier profile, sharp step. Three passive cores (Neumann, Dirichlet, positive Robin spring a=1.3). 257 frequencies per band and 1024/4096 spatial midpoint cells. Optical length by independent quadrature. In bands K=8,32,128,512, maximum calibrated phase over three cores:
smooth .0056833433,.0013385605,.0003349304,.0000844486;
power .0071466832,.0015170499,.0003789347,.0000954107;
random .0276434836,.0010646588,.0002685374,.0000681127;
step .2096928744,.1648493650,.1531821953,.1506194046.
Max unit modulus error 2.89e-15. Coarse/fine phase-factor differences at K512 up to 5.02e-5, significant relative to smooth residuals; separate refinement below. Initial 257-point projection at K512 is underresolved for lengths above Nyquist pi/2, not used as harmonic evidence.

Independent refinement at K512, Neumann core, 2049 frequency points and 4096/16384 cells: max phases smooth 8.3738511e-5, power 9.4738161e-5, random 6.7166965e-5, step .1501874310. Coarse/fine complex amplitude discrepancies 1.44e-6,1.37e-6,1.92e-6,1.55e-12. Fixed length test sites a=1,2log2,2log3,2.5 have smooth-model projections <=2.30e-13 in this refined case; not a rigorous error enclosure, and this unusually small value is not asserted for arbitrary core. Step projections at those nonharmonic sites <=1.24e-8. No precision claim for continuum beyond analytic O(1/k) bound.

Independent spatial overlap check at epsilon=0: with unloaded incident-normalized field f(r)=exp(-ikr)+R0 exp(ikr), Wronskian variation gives phase derivative +(k²+m²)/(2k) int b |f|² dr (opposite sign to PS18 time convention). Computed by separate trapezoid quadrature on 20001 points, compared with resolved centered differences epsilon=1e-6, Robin core, k=8,16,32,64. Max errors normalized by 1+|prediction|: smooth 4.15e-10, power 1.70e-9, random 1.54e-7, step 5.11e-8. Both calculations use same continuum input profile, not same field solve. No arbitrary fit.

Step exact test: n0=sqrt(1.35), 2D=4.64758001545, r_inf=.074885692216, predicted first harmonic .348037246585 and second .0260630. Direct one-cell scattering with 16 frequency intervals per unit k. At K=8,32,128,512 first harmonic .3485082184,.3480665318,.3480390571,.3480373594; second .0262266959,.0260605055,.0260631939,.0260630271; nonharmonic a=.91*2D .2894976359,.0058405652,.0001811676,7.36038e-7. Exact sequence qL=pi/4+j*pi for j=20,100,500,1000 yields calibrated phase .15503689,.15060541,.14971513,.14960375 against limit .14949235669. No prime or zeta inputs in dynamics or core; log sites are readout controls only.

Physical test: one-mode waveguide with known cutoff c_wave/(2ell), independently calibrated smooth vs abrupt density inserts, fixed core and reference planes. Measure flux-normalized reflected phase across increasing radial k bands, subtract measured optical transit phase, and compare fixed-length Fourier projections. Independently map unloaded local field intensity for small loading slopes. Smooth inserts should lose calibrated phase perturbation as inverse k; sharp interfaces retain harmonics at measured roundtrip optical length with geometric amplitude ratio r_inf. Monitor transverse mode conversion, core coupling, losses, frequency resolution, impedance/stiffness changes, geometric fabrication and material dispersion (the ideal model assumes density independent of frequency). The sharp model is a control against interpreting a single log-frequency match as arithmetic. No laboratory discovery or broad decisive falsification, no routine notification.

## Reproduction (local run, compact combined replay)

~~~python
import numpy as np
from scipy.integrate import quad
m=.5; L=2.; amp=.35
rng=np.random.default_rng(20261202)
coeff=rng.uniform(.2,1,4); coeff/=sum(coeff)
def b(x,kind):
    if kind=='smooth':return np.sin(np.pi*x/L)**4
    if kind=='power':return (4*x*(L-x)/L**2)**4
    if kind=='random':return np.sin(np.pi*x/L)**4*sum(c*(1+.5*np.cos(2*np.pi*(j+1)*x/L)) for j,c in enumerate(coeff))
    if kind=='step':return np.ones_like(x)
    raise ValueError(kind)
def core(k,typ):
    if typ==0:return np.ones_like(k,dtype=complex)
    if typ==1:return -np.ones_like(k,dtype=complex)
    return (1j*k+1.3)/(1j*k-1.3)
def prop(k,R,kind,N,eps):
    h=L/N; x=(np.arange(N)+.5)*h; w2=k*k+m*m
    v=1+R; d=1j*(R-1)
    for bb in b(x,kind):
        q=np.sqrt(w2*(1+eps*bb)-m*m); c=np.cos(q*h); s=np.sin(q*h)
        v,d=c*v+s*k/q*d,-s*q/k*v+c*d
    return (v-1j*d)/(v+1j*d)
def ref(kind,eps):return quad(lambda x:np.sqrt(1+eps*b(x,kind)),0,L,epsabs=1e-12)[0]
def project(k,ph,a):
    K=k[0]; W=np.sin(np.pi*(k-K)/K)**2; Wp=np.pi/K*np.sin(2*np.pi*(k-K)/K)
    return np.trapezoid(ph*(Wp-1j*a*W)*np.exp(-1j*k*a),k)/np.trapezoid(W,k)
sites=[1.,2*np.log(2),2*np.log(3),2.5]
for kind in ['smooth','power','random','step']:
    D=ref(kind,amp);print('profile',kind,D)
    for K in [8,32,128,512]:
        k=np.linspace(K,2*K,257); errs=[]; refs=[]; units=[]
        for typ in [0,1,2]:
            R=core(k,typ); a=prop(k,R,kind,1024,amp); v=prop(k,R,kind,4096,amp)
            ph=np.angle(v/R*np.exp(-2j*k*D))
            errs.append(max(abs(ph)));refs.append(max(abs(a-v)));units.append(max(abs(abs(v)-1)))
        print(K,max(errs),max(refs),max(units));assert max(units)<1e-12
    k=np.array([8.,16.,32.,64.]); R=core(k,2); x=np.linspace(0,L,20001)
    f=np.exp(-1j*k[:,None]*x)+R[:,None]*np.exp(1j*k[:,None]*x)
    pred=(k*k+m*m)/(2*k)*np.trapezoid(b(x,kind)*abs(f)**2,x,axis=1)
    e=1e-6; rp=prop(k,R,kind,4096,e); rm=prop(k,R,kind,4096,-e)
    obs=np.angle(rp/rm)/(2*e);err=max(abs(obs-pred)/(1+abs(pred)))
    print('overlap',err,pred,obs);assert err<1e-6
    k=np.linspace(512,1024,2049);R=core(k,0)
    a=prop(k,R,kind,4096,amp);v=prop(k,R,kind,16384,amp)
    ph=np.angle(v/R*np.exp(-2j*k*D))
    print('refined',max(abs(ph)),max(abs(a-v)),max(abs(abs(v)-1)),[abs(project(k,ph,l)) for l in sites])
n=np.sqrt(1+amp); r=(n-1)/(n+1); ell=2*L*n
j=np.array([20,100,500,1000]);q=(np.pi/4+j*np.pi)/L
k=np.sqrt((q*q-m*m*amp)/(1+amp));v=prop(k,core(k,0),'step',1,amp)
print('step sequence',k,np.angle(v*np.exp(-1j*k*ell)),2*np.arctan(n)-np.pi/2)
print('harmonic limits',ell,r,ell*r,ell*r*r)
for K in [8,32,128,512]:
    k=np.linspace(K,2*K,K*16+1); v=prop(k,core(k,0),'step',1,amp)
    ph=np.angle(v*np.exp(-1j*k*ell))
    print(K,*[abs(project(k,ph,l)) for l in [ell,2*ell,.91*ell]])
~~~

RESUME HERE: smooth scalar radial loading cannot destroy fixed-length harmonics in the calibrated high-energy limit, while sharp interfaces can create nonarithmetic ladders. Next native test: quantify evanescent transverse-mode feedback in the cusp layer and whether the scalar bound survives as new transverse channels penetrate to the loaded region at high k. Need full modal spatial model or controlled multichannel bound, not another scalar phase simulation. P1 OPEN; independent manager audit requested.
