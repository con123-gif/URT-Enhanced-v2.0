# P-G79 — Finite reciprocal mixed-mode traction and conversion-band statistics
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped continuum scattering statements; numerical checks local only. P1/G1 OPEN. No substantial fundamental physical discovery or general falsification; no user notification.

Continuity: root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, PRIME_GEOMETRY c633efb8 (opening excerpts), BOARD 3a0f0f14124eaa9a56417578a8718e7e2e05a870 (latest M79 handoff and topic scan), exact PG78 commit fb1f7aab4586a89c773fc22cbfa9385b86e1c36d and prior recovered chat summaries read. Board prior scalar-slab impedance calculation (with prescribed prime lengths) is not the present two-component homogeneous mixed-mode parity and bandwidth theorem. PG77–78 were periodic moving-carrier interactions, not finite interfaces. Earlier full transcripts, exhaustive auxiliary archive and CI not retrieved. User supersedes Cathedral queue for this separate lane. Standard acoustic layer formulas are known (e.g. Dixon, 1994, section 2.3, https://wrap.warwick.ac.uk/id/eprint/36231/1/WRAP_THESIS_Dixon_1994.pdf; search excerpt only, no dependence on source in derivation). No literature-priority claim. No gate, previous file, workflow, registry, peer file or schedule change.

## Local action and native boundary traction
Consider two real displacement components u=(u1,u2) on an infinite line, coupled only on 0<x<L. Lagrangian density (rho |u_t|²-u_x^T K u_x)/2, positive scalar rho and symmetric positive-definite K constant by region; identical leads K0 I, rho0. Units: rho mass/length, K force, u length, traction force, speed sqrt(K/rho), impedance sqrt(K rho) mass/time. No arithmetic inputs. Bulk rho u_tt=(K u_x)_x; interface variations with continuous displacement require continuous traction F=K u_x. Energy e=(rho |u_t|²+u_x^T K u_x)/2 and flux j=-u_t^T K u_x satisfy e_t+j_x=0, with continuous interface energy flux. Medium is fixed, so translation invariance of whole system is broken; support can take momentum. No claim of a moving material geometry or microscopic constitutive derivation. Constant displacement shift symmetry supplies conserved total field canonical momentum integral rho u_t (for finite-energy localized packets with zero endpoint flux), not spatial momentum of waves. A monochromatic scattering state itself is not finite-energy.

Diagonalize slab K=O diag(rho c1²,rho c2²) O^T with O rotation angle theta. Equal lead impedances Z0=sqrt(rho0 K0) make this a global polarization basis; inside Zj=rho cj. Real positive omega, exp(-i omega t), phase ph_j=omega L/cj. At either interface match displacement and traction. For each scalar channel (unit incident displacement, reflection r, internal a,b, transmission t referenced to right boundary), equations
1+r=a+b; 1-r=z(a-b); a exp(i ph)+b exp(-i ph)=t; z[a exp(i ph)-b exp(-i ph)]=t, z=Zj/Z0.
Solving gives t=1/(cos ph-i A sin ph), r=i B sin ph*t, A=(z+1/z)/2, B=(z-1/z)/2. Identity A²-B²=1 gives |t|²+|r|²=1; power in a pure lead traveling wave is omega² Z0 |amplitude|²/2, so these are physical power fractions. Full scattering matrix is reciprocal and flux unitary (scalar t r*+r t*=0, rotation preserves inner products). Outgoing transmitted mixed polarization fraction for incident e1 is C=cos²(theta) sin²(theta)|t1-t2|². All traction conditions derived from same action, not separately fitted. Finite-speed wave propagation is genuine in this model.

## Exact perfect conversion criterion and bandwidth exponent
If theta=pi/4 and BOTH impedances mismatch (z1,z2 !=1), C=1 iff |t1|=|t2|=1 and t1=-t2. Thus ph1=m pi, ph2=n pi with m,n opposite parity. For omega>0 the ratio c1/c2=n/m must be rational with reduced numerator p and denominator q of opposite parity. If p,q both odd there is a strictly positive gap below C=1 because the trajectory is a compact periodic closed curve on the phase torus missing its two perfect points. If p/q has opposite parity, exact unity recurs at phase1=(2k+1)q pi, an arithmetic progression in ordinary frequency, not a prime or logarithmic hierarchy. If the ratio is irrational, no perfect conversion at finite omega but supremum C=1 by torus density. At other angles C<=sin²(2 theta). If either impedance matches, the present parity necessity need not hold; no theorem for that exceptional family.

Stronger observable: fraction of an independently sampled frequency band exceeding conversion 1-epsilon. Let theta=pi/4. The exact identity 1-C=(|r1|²+|r2|²)/2+|t1+t2|²/4 follows from flux. At (ph1,ph2)=(0,pi) plus displacement d=(d1,d2) on torus,
1-C=d^T M d+O(|d|^3), M=diag(B1²,B2²)/2+(A1,-A2)^T(A1,-A2)/4.
The same M holds at (pi,0). Both mismatch ensures M positive definite. These two isolated maxima are the only ones. By compactness and positive Hessian the normalized torus area of C>1-epsilon is epsilon/[2 pi sqrt(det M)]+o(epsilon): each component is asymptotically an ellipse of area pi epsilon/sqrt(det M), and divide by (2pi)². For an irrational ratio, continuous uniform frequency averages converge to torus area (each nonconstant Fourier mode integrates to zero; approximate continuous functions by trigonometric polynomials). For thresholds close to one the boundaries are smooth regular level curves by positive definite Hessian and gradient expansion, permitting the indicator limit by approximation. Order of limits: take band upper frequency to infinity FIRST at fixed epsilon, then epsilon down to zero. No uniform finite-band rate asserted. Thus limiting high-conversion fraction is linear in epsilon. For opposite-parity rational p/q the closed curve has one perfect point per period 2pi q in phase1. With v=(1,p/q) the local loss is v^T M v times squared phase1 distance, hence fraction sqrt(epsilon)/(pi q sqrt(v^T M v))+o(sqrt(epsilon)). Both-odd rational gives zero below its gap. These distinct exponents arise from number of independently varying phases, not zeta or the prime energy transition. Special rational conditions may be hard to distinguish in finite bandwidth. Irrationality cannot be verified experimentally from finite precision.

Physical discriminator: two coupled elastic transmission lines with equal independently calibrated exterior impedances, finite homogeneous coupling section, and two measured modal speeds, impedances and eigenvectors. Inject single component and measure all four outgoing powers, verify no loss and the reflected/converted balance, then vary section length or modal speed ratio. Predict parity-dependent exact peaks, rational vs irrational ideal high-threshold bandwidth scaling, and no invariant prime selection. Material damping, lead asymmetry, finite band, dispersion, mode-dependent launch and imperfect polarization invalidate ideal formula unless accounted for. The exact response depends on omega L/cj, so scaling L and inverse frequency preserves all powers while rescaling numerical labels. No wave–strain nonlinearity, self-selected material constants, golden significance or physical RH inferred.

## Executed local numerical checks
Python/NumPy in container, nondimensional test values independently chosen. 500 random direct 4x4 boundary solves compared to formula (max amplitude error 5.551115123125783e-16), 500 random rotated flux checks (8.881784197001252e-16), 500 local Taylor checks at norm 1e-4 (absolute error 6.459126518192124e-16). Seven 2^21 frequency-grid scans (14,680,064 samples total; phase1 step 2pi/512) at equal density 2.3, c1=1, Z0=1 and c2=1/ratio; all flux discrepancies <=1.12e-15. Ratio 2 exact maximum 1, ratio 3 maximum sampled .7199775709584469, sqrt(2) .99999996692378, golden ratio .999999985048189; other three independently random ratios 1.45133089319,1.39242176475,1.71615229604 yielded .99999999504,.99999998590,.99999999446. Golden ratio is a control, not an input to dynamics. Fractions for epsilon=.002 respectively .01757812,0,.00062513,.00074959,.00064659,.00061607,.00081253. Irrational slopes fraction/epsilon .31256676,.37479401,.32329559,.30803680,.40626526 versus torus prediction .31709513,.37422363,.32758822,.31094702,.40025170. Finite scan is not interval-certified; random floating ratios only approximate real irrationals, grid has possible aliasing, and tiny phase neighborhoods require refinement. Nine independent local torus quadratures on 801² grids for sqrt(2), golden ratio and 2.19 (torus control only, not irrational) and epsilon .01,.001,.0001. At epsilon<=.001 maximum relative slope error .00171518; at .01 max .01446275. No coupling via theta=0 and reciprocal length/frequency scale controls passed. Generic power-law phase receiver surrogate alpha=.5,1,2 on omega .1..100 gave mean C .64664490,.41102422,.40238050 and fraction above .99 0,.0035,.0036. These are phase-reparameterization controls only, not physically derived dispersive traction or matched bandwidth. No random-phase assumption in continuum proof. No physical experiment or independent audit executed. All programmed assertions passed.

## Executed replay
Run with OPENBLAS_NUM_THREADS=1 python pg79.py. Code below as executed.
~~~python
import numpy as np
from math import pi

def coeff(ph,z):
    A=(z+1/z)/2; B=(z-1/z)/2
    t=1/(np.cos(ph)-1j*A*np.sin(ph))
    r=1j*B*np.sin(ph)*t
    return t,r

def curve(ph1,ph2,z1,z2,theta=pi/4):
    t1,r1=coeff(ph1,z1);t2,r2=coeff(ph2,z2)
    c,s=np.cos(theta),np.sin(theta)
    t11=c*c*t1+s*s*t2; t21=c*s*(t1-t2)
    r11=c*c*r1+s*s*r2; r21=c*s*(r1-r2)
    return abs(t21)**2, np.max(abs(abs(t11)**2+abs(t21)**2+abs(r11)**2+abs(r21)**2-1))

def independent(ph,z):
    # left x=0, right x=L: [r,a,b,t] ; displacement and traction/(i omega Z0)
    ep=np.exp(1j*ph);em=np.conj(ep)
    M=np.array([[1,-1,-1,0],[-1,-z,z,0],[0,ep,em,-1],[0,z*ep,-z*em,-1]],complex)
    r,a,b,t=np.linalg.solve(M,[-1,-1,0,0]); return t,r

def matrix(z1,z2):
    A=np.array([(z1+1/z1)/2,(z2+1/z2)/2]); B=np.array([(z1-1/z1)/2,(z2-1/z2)/2]);v=A*np.array([1,-1])
    return np.diag(B*B/2)+np.outer(v,v)/4

def main():
    rng=np.random.default_rng(791205); err=0.; flux=0.; local=0.
    for _ in range(500):
        ph=rng.uniform(-20,20); z=rng.uniform(.3,3); t,r=coeff(ph,z); ti,ri=independent(ph,z);err=max(err,abs(t-ti),abs(r-ri));
        ph2=rng.uniform(-20,20); z2=rng.uniform(.3,3); _,f=curve(ph,ph2,z,z2,rng.uniform(0,pi/2));flux=max(flux,f)
        v=rng.normal(size=2);v*=1e-4/np.linalg.norm(v); C,_=curve(v[0],pi+v[1],z,z2);pred=v@matrix(z,z2)@v;local=max(local,abs((1-C)-pred))
    print('500 direct matches; max boundary error, flux error, local Taylor abs error',err,flux,local);assert err<1e-12 and flux<1e-12 and local<1e-13
    # physical equal interior density, lead impedance=1, speeds 1/tau; rho=2.3
    z1=2.3; eps=np.array([.02,.01,.005,.002]);
    for ratio in [2.,3.,np.sqrt(2), (1+np.sqrt(5))/2, *rng.uniform(1.15,2.8,3)]:
        z2=z1/ratio; M=matrix(z1,z2);pred=1/(2*pi*np.sqrt(np.linalg.det(M))); count=np.zeros(len(eps)); mx=0; maxf=0
        # uniform quadrature of phase-1 coordinate; full continuous band length 2*pi*4096
        for start in range(0,2**21,2**17):
            x=np.arange(start,start+2**17)*2*pi/512; C,f=curve(x,ratio*x,z1,z2);count+=(C[:,None]>1-eps).sum(axis=0); mx=max(mx,C.max());maxf=max(maxf,f)
        print('ratio',ratio,'z2',z2,'max',mx,'fraction',count/2**21,'fraction/eps',count/2**21/eps,'torus slope',pred,'flux',maxf)
        assert maxf<1e-12
        if ratio==2: assert mx>1-1e-12
        if ratio==3: assert mx<.99
    # torus local area quadrature: independent random material ratios, not a fit
    for ratio in [np.sqrt(2),1.618033988749895,2.19]:
        z2=z1/ratio; M=matrix(z1,z2);pred=1/(2*pi*np.sqrt(np.linalg.det(M)))
        for e in [.01,.001,.0001]:
            # exact torus neighborhood of (0,pi), known quadratic size; integrate with scaled grid
            R=3*np.sqrt(e/np.linalg.eigvalsh(M)[0]); N=801; v=np.linspace(-R,R,N); C,f=curve(v[:,None],pi+v[None,:],z1,z2);est=2*(2*R/(N-1))**2*np.count_nonzero(C>1-e)/(2*pi)**2
            print('local area',ratio,e,est/e,pred,'rel',abs(est/e/pred-1));assert not np.any(C[[0,-1],:]>1-e) and not np.any(C[:,[0,-1]]>1-e);assert abs(est/e/pred-1)<.02 if e<=.001 else True
    # no coupling and rotation control; same physical response under common rescaling of frequency and length
    w=np.linspace(.1,100,10000); C,_=curve(w,np.sqrt(2)*w,z1,z1/np.sqrt(2)); D,_=curve(w,np.sqrt(2)*w,z1,z1/np.sqrt(2),0); F,_=curve((w/2)*2,np.sqrt(2)*(w/2)*2,z1,z1/np.sqrt(2));assert np.max(D)==0 and np.max(abs(F-C))<1e-12
    # surrogate phase-law control, no claim of beam traction: x=w**alpha, same two-phase receiver
    for a in [.5,1,2]:
        x=w**a; C,_=curve(x,np.sqrt(2)*x,z1,z1/np.sqrt(2)); print('phase-law surrogate',a,'mean conversion',C.mean(),'high fraction',np.mean(C>.99))
if __name__=='__main__':main()
~~~

Manager handoff: physically derived finite traction and mixed-mode scattering now supplied. Audit opposite-parity classification, order of limits and ellipse bandwidth coefficient. Note 1 vs 1/2 exponents encode phase-space dimension, not a universal critical line. No direct manager dispatch, shared note only. Next: allow two polarization-dependent lead impedances and finite passive interface mass or localized coupling, derive full physical scattering and see whether exact mode conversion and phase-dimension classification survive independently calibrated perturbations; preferably derive discrete microscopic spring-chain traction with genuine dispersive power-law controls rather than the present phase surrogate. Do not redo fixed isotropic lead sweep. No changes to previous research or schedule.
