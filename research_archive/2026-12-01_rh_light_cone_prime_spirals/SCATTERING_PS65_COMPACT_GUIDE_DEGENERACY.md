# PS65 — compact graded waveguide: exact terminal-scattering degeneracy and loss
2026-12-04. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model; P1 OPEN. Manager audit requested. No arithmetic-specific discovery, no user notification.

Preflight: read current root AGENTS.md, docs/CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md, SCATTERING.md (9a87e9996518b22effdd7c7beec0081ad5611d57), PS63 (21f811001e12127363880b34c7fd1636bab4708b), PS64 (dcf3b59a319ba92767707b3689cac68d15f72d97, prior commit a9c18ebcbe4a1c9b7abf4f4e3648bfec16e4b400). Nested AGENTS returned 404. Prior discussion summaries and current run context recovered, not exhaustive original transcripts or unrelated Cathedral queue/CI. The separate physical lane leaves existing gates, schedules, board, workflows and earlier notes unchanged. PS64 established logarithmic aperture dependence in a hyperbolic horn; its resolved echoes require enormous aperture ratios. New delta: a compact passive straight guide produces the same leading logarithmic delay AND critical dispersion, with an exact inverse-scattering nonidentifiability against physically reordered and homogeneous matched controls.

## Independent continuum dynamics
Consider a straight scalar elastic guide with positive inertia density w=1/v(x), stiffness K=v(x), onsite restoring coefficient w*omega_c^2 and optional viscous coefficient 2 eta*w. Constant product w*K fixes the characteristic impedance. Dimensionless x=physical distance/b, t=physical time*c0/b, v=physical wave speed/c0, omega_c and eta in units c0/b. These are model parameters, not measured material properties or fit to zeta. The Lagrangian density without loss is (u_t^2/v - v*u_x^2 - omega_c^2*u^2/v)/2. Euler-Lagrange equation with passive damping:
u_tt+2 eta u_t+omega_c^2 u = v (v u_x)_x.
Energy E=1/2 integral [(u_t^2+omega_c^2 u^2)/v+v u_x^2]dx. Its rate equals boundary flux [v u_x u_t] minus 2 integral eta u_t^2/v dx. Positive energy, no source or negative resistance. At interfaces continuity of u and flux variable f=v u_x follows from weak equation.

Optical coordinate z(x)=integral_0^x dx'/v(x') reduces the dynamics EXACTLY to u_tt+2 eta u_t+omega_c^2 u=u_zz. For homogeneous omega_c,eta, all speed profiles with the same optical length T have identical one-port reflection at ALL frequencies for the same termination and lead. This remains true for piecewise positive v with jumps by the interface conditions, and for every time signal, not just a fitted frequency. Uniform, monotonically graded, and randomly reordered speed layers are therefore strictly indistinguishable by terminal scattering alone in this model. Local sensors do distinguish them by arrival times and local wave speed. This is an obstruction to identifying a geometric law from a terminal log-delay observation without independent local measurements. More generally if a potential or loss is specified as a function of z, the same coordinate invariance applies, so reproducing a horn via that construction would explicitly encode its potential, not explain its emergence.

Choose omega_c=1/2, guide x in [0,A-1], v=(1+x)^p, A>1. Dirichlet end, incident lead with v=1, same omega_c, no loss. T=log A for p=1; T=(A^(1-p)-1)/(1-p) otherwise. For W>1/2, k=sqrt(W^2-1/4), R=-exp(2ikT) and group delay D=2WT/k. Thus both the logarithm in A and the exact PS64 leading critical dispersion factor W/k occur in a straight guide, with no negative spatial curvature, no primes and no zeta. This model does not match the horn's digamma correction, aperture definition, or native junction map; it reproduces the leading delay as a function of an independently specified speed contrast, not the complete horn scattering function. Threshold omega_c was chosen to match the prior dimensional convention; it is not a prediction of 1/4. A flat delay-matched uniform guide can reproduce the entire compact guide transfer, so no independent prime-scale selection follows.

For uniform eta>=0 in guide, put k_eta=sqrt(W^2-omega_c^2+2i eta W), a=cos(k_eta T), b=sin(k_eta T)/k_eta. Exact lossy R=-(a+i k b)/(a-i k b), including the lead mismatch. For real positive W, conservation with nonnegative dissipation implies |R|<=1; no assumption of perfectly impedance-matched lossy termination. Same T degeneracy holds with loss.

## Feasibility and discriminating predictions
For fixed physical length d and speed floor v_min>0, optical time T_phys<=d/v_min, and front roundtrip time <=2d/v_min in this model. At a fixed normalized frequency W>omega_c, group delay <=2W/k*d/v_min. Near cutoff group delay can exceed front delay, accompanied by strong dispersion; it is not a causal speed reduction of arbitrary broadband signals. To reproduce PS64 delay ~179 ell/c at W=sqrt(1.25) in a device of length 10 ell, this simple model requires v_min/c<=0.125 (necessary, not sufficient); it cannot achieve arbitrarily separated echoes with bounded length, speed floor and fixed normalized band merely by changing coordinates. For the monotone p=1 model with fixed b and c0, d=b(A-1) grows linearly with A while optical time grows logarithmically; increasing A is not free physical compactification. At fixed d, choosing b=d/(A-1) and c0 fixed actually gives T_phys=(d/c0)*log(A)/(A-1), decreasing with contrast. These are exact constraints rather than a fabrication claim. Illustrative dimensions only: b=.2 m, c0=100 m/s, A=4 yields d=.6 m, speed range 100..400 m/s, cutoff 39.8 Hz, central frequency 89.0 Hz, group delay 6.20 ms. No particular material or waveguide architecture has been shown to realize simultaneous impedance and onsite mass grading. This is not a claim of laboratory feasibility or echo resolution.

Prediction: in matched-impedance test lines with a common onsite cutoff, independently measure local speed, input reflection phase versus W, and round-trip delay versus A. Then permute equal-length layers and compare with a homogeneous line of speed d/T_phys. Under the stated constitutive assumptions, terminal spectra and losses coincide exactly while local travel times differ. A difference beyond losses, imperfect matching, or discretization would falsify the assumed constitutive model. The random control is a genuine physical coefficient permutation, unlike arbitrary phase scrambling. No arithmetic amplitude was injected.

## Executed finite discretization
Local container command OPENBLAS_NUM_THREADS=1 python /tmp/ps65.py exit 0. Transfer computed by second-order symplectic kick-drift-kick discretization of the physical first-order flux equation, not by simply substituting the analytic phase. For equal physical cells use midpoint optical step h=dx/v; matrix [[1-z2*h^2/2,h],[-z2*h*(1-z2*h^2/4),1-z2*h^2/2]], z2=W^2-.25+2i eta W. Each determinant exactly 1 algebraically. 241 frequencies W=.8..2.0, N=128,512,2048. 9 lossless geometry cases (27 resolution cases), 3 physically permuted controls, 3 homogeneous delay-matched controls, 6 lossy cases, 4 central dispersion checks. All programmed assertions passed. Maximum lossless | |R|-1 | =3.33e-16; maximum determinant error 2.31e-13. Worst refined phase-complex error against analytic result 5.452e-5, worst delay error 2.93e-5. Every refined error decreased by >100 relative to N=128.
At W0=sqrt(1.25), measured delays for A=2,4,8:
p=0: 2.236068077, 6.708207292,15.652505061.
p=.5: 1.852419429,4.472135607,8.176982839.
p=1: 1.549924251,3.099847848,4.649771315.
p=1 increment upon doubling A is 1.549924214 analytic. Maximum difference against randomly permuted physical layers 2.976e-6, and against flat delay-matched control 5.606e-6, consistent with discretization (continuum identity exact). Single seeded permutation per A; no statistical inference. For eta=.02, central reflected powers A=2,4,8: .982127777,.897744690,.799128678. For eta=.1: .913861048,.582728794,.317894247. Max lossy complex error 5.069e-6; every lossy sample obeyed |R|<=1. Exact dispersion at A=4 for W=.55,.8,sqrt(1.25),2: 6.655313076,3.551756107,3.099848428,2.863517320. No independent time-domain integration, physical prototype, loss-model calibration or CI replay. Numerical checks are floating point, not interval certificates. No inference of RH or arithmetic physics. This is a scoped nonidentifiability result, not a universal physical no-go.

## Reproduction (executed)
```python
import numpy as np
W0=np.sqrt(1.25); cutoff=.5
W=np.linspace(.8,2.0,241); k=np.sqrt(W*W-cutoff**2)
def cells(A,N,p,shuffle=False):
    dx=(A-1)/N; x=(np.arange(N)+.5)*dx
    h=dx/(1+x)**p
    if shuffle: h=np.random.default_rng(6501).permutation(h)
    return h
def exact(W,T,eta=0):
    k=np.sqrt(W*W-cutoff**2+0j); z=np.sqrt(W*W-cutoff**2+2j*eta*W)
    a=np.cos(z*T); b=np.sin(z*T)/z
    return -(a+1j*k*b)/(a-1j*k*b)
def discrete(W,h,eta=0):
    k=np.sqrt(W*W-cutoff**2+0j); z2=W*W-cutoff**2+2j*eta*W
    a=np.ones_like(z2); b=0*a; c=0*a; d=a.copy()
    for step in h:
        x=1-z2*step**2/2; y=-z2*step*(1-z2*step**2/4)
        a,b,c,d=x*a+step*c,x*b+step*d,y*a+x*c,y*b+x*d
    R=-(a+1j*k*b)/(a-1j*k*b)
    return R, np.max(abs(a*d-b*c-1))
def tau(A,p):
    return np.log(A) if p==1 else (A**(1-p)-1)/(1-p)
maxunit=0; maxdet=0
for A in [2.,4.,8.]:
    for p in [0.,.5,1.]:
        T=tau(A,p); target=exact(W,T)
        errors=[]
        for N in [128,512,2048]:
            R,det=discrete(W,cells(A,N,p)); err=np.max(abs(R-target)); errors.append(err)
            maxunit=max(maxunit,np.max(abs(abs(R)-1))); maxdet=max(maxdet,det)
        assert errors[2]<errors[0]/100 and errors[2]<.001
        Ws=W0+np.array([-1e-5,1e-5]); R,_=discrete(Ws,cells(A,2048,p)); delay=np.angle(R[1]/R[0])/2e-5
        expected=2*W0*T
        assert abs(delay-expected)<.0002
        print('A,p',A,p,'T',T,'delay',delay,'theory',expected,'errors',errors)
    h=cells(A,2048,1.); R,_=discrete(W,h); Rr,_=discrete(W,cells(A,2048,1.,True)); Rc,_=discrete(W,np.full(len(h),h.mean()))
    delta=np.max(abs(R-Rr)); deltaflat=np.max(abs(R-Rc)); assert max(delta,deltaflat)<.0001
    print('matched controls',A,delta,deltaflat)
    for eta in [.02,.1]:
        R,_=discrete(W,h,eta); target=exact(W,np.log(A),eta); err=np.max(abs(R-target)); assert err<.0001 and np.max(abs(R))<=1+1e-12
        R0=exact(np.array([W0]),np.log(A),eta)[0]; print('loss',A,eta,'return center power',abs(R0)**2,'band max',np.max(abs(R)),'error',err)
print('maxunit, maxdet',maxunit,maxdet)
for w in [.55,.8,W0,2.]:
    T=np.log(4.); v=w+np.array([-1e-6,1e-6]); R=exact(v,T); d=np.angle(R[1]/R[0])/2e-6
    assert abs(d-2*w*T/np.sqrt(w*w-.25))<1e-7
    print('dispersion',w,d)
```

RESUME HERE: manager audit requested on exact degeneracy, distinction between front and group delay, and constitutive feasibility. Do not spend further cycles optimizing a one-port model that is exactly degenerate. Next concrete question: break the coordinate degeneracy with independently generated transverse-mode coupling or nonuniform impedance and test whether new spectral correlations survive optical-length-matched random controls. No gate or schedule changes.
