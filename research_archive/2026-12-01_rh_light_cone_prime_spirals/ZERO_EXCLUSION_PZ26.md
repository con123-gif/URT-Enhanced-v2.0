# P-Z26 — 2026-12-02 20 UTC — reciprocal two-mode symmetry breaking versus balanced occupation

Manager P-M26 specifically retired the reduced wall edge route (P-Z25) and requested a new native degeneracy mechanism only with an independent symmetry-breaking discriminator. Read AGENTS 8db0201d, continuity 61459cf, research protocol ca67d897, opening research state c5e6349, log c0004434, prior CI summary 2d14bfb1 (PASS 20:11 UTC, NOT a test of this project), own ZERO_EXCLUSION.md 9dcabf1b (P-Z25), and latest BOARD P-M26. Earlier complete conversation and other specialist separate notes not exhaustively recovered. This is a new own-lane append-only note, not an edit of the manager board or earlier research. Manager: please audit P-Z26; no CI, no new schedules or gate changes. No novelty priority asserted.

## Independently defined physical system

Two resonant modes with an exactly degenerate bare frequency omega0 are coupled to two reciprocal elastic distortions x,z. This is a conservative first-order complex-amplitude Hamiltonian, not a derivation from the full Maxwell or mechanical carrier equations. It can describe ideal number-conserving coupled modes with independently calibrated slopes gx,gz and mechanical stiffnesses Kx,Kz. Let c be a complex two-vector, N=c†c its conserved action, S=c†sigma c the Pauli-vector expectation (|S|=N), M the common distortion mass. Use Hamiltonian

H= (p_x²+p_z²)/(2M)+(Kx x²+Kz z²)/2 + omega0 N + gx x Sx + gz z Sz.

For physical units c has units sqrt(action), S action, g angular-frequency per length, K energy/length², x length, M mass. Hamilton's equations i cdot=(omega0 I+gx x sigma_x+gz z sigma_z)c and ordinary canonical mechanical equations imply Sdot=2(gx x,0,gz z) cross S; M xddot=-Kx x-gx Sx and M zddot=-Kz z-gz Sz. Exact conservation follows from Hamilton's equations, with no damping, drive, or fitted constant. At fixed finite N the energy is bounded below by completing squares. The bare frequency can be chosen sufficiently high relative to accessible splitting to stay in a positive-frequency envelope regime, and does not enter the reduced dynamics. No claim that first-order model is exact for a particular laboratory carrier.

The undeformed, exactly degenerate stationary geometry x=z=p=0 with Sy=N, Sx=Sz=0 is a coherent circular mode state. It has zero force, unlike a real polarized spin. In particular exact degeneracy and zero static force do not imply dynamical stability.

## Exact linear threshold, with anisotropic controls

Let a=Kx/M>0, b=Kz/M>0, C=2 gx gz N/M (positive g chosen without loss in the test). Linearize on the fixed-action sphere at Sy=N. Then dot Sx=-2gz N z, dot Sz=2gx N x. Eliminating the spin gives lambda(lambda²+a)x=C z and lambda(lambda²+b)z=-C x. Thus

lambda²(lambda²+a)(lambda²+b) + C²=0.

For lambda=i nu, put u=nu², obtaining u(a-u)(b-u)=C². On (0,min(a,b)) the maximum occurs at u*=(a+b-sqrt(a²-ab+b²))/3 (differentiate); on (max(a,b),infinity) the function increases from zero to infinity. For 0<C<Ccrit=sqrt(u*(a-u*)(b-u*)) there are three distinct positive roots u, and six imaginary simple linear eigenvalues, hence bounded linearized motion. For C>Ccrit the two lower roots form a complex conjugate pair, giving an exponentially growing linear mode. No claim of nonlinear stability below threshold or boundedness at the repeated root. In isotropic case a=b=Omega², Ccrit=2 Omega³/(3 sqrt(3)). The measured dimensionless threshold depends on action, elastic stiffness and mode coupling. It is not a universal frequency ratio or RH line.

At fixed action the exact global energy minimum follows independently by completing both elastic squares and optimizing |S|=N:

Hmin=omega0 N - (N²/2) max(gx²/Kx,gz²/Kz).

For nonzero coupling it is attained at nonzero deformation, with spin aligned along the strongest weighted axis (any direction in xz plane for equal weights), x=-gx Sx/Kx, z=-gz Sz/Kz, p=0. The spin is antiparallel to the instantaneous field. The frozen two-mode splitting is 2 sqrt((gx x)²+(gz z)²), nonzero at these minima. This is a true symmetry-breaking energetic preference even where the circular state is linearly stable; in a conservative system it does NOT imply relaxation to the minimum. The actual linearized instability is an independent dynamical criterion.

**Balanced occupation control:** two independent complex mode vectors with equal action and mutually orthogonal initial states (not a coherent sum) coupled to the same deformation have total spin zero. Their spin equations are the same common precession, so S1+S2 remains zero for arbitrary time-dependent x,z; the mechanical motion is exactly uncoupled, even with anisotropic stiffness and nonzero initial distortions. Their summed optical density is proportional to I. This removes the dynamical backreaction without changing bare degeneracy or mechanical couplings. A circular single occupied state and balanced orthogonal populations are therefore physically distinct preparations, although both exert zero force at x=z=0. This is a discriminating prediction, not a claim that all gauge or optical degeneracies have these dynamics.

## Executed local certificate

NumPy/SciPy in local container, exit 0. 12 geometries: equal, 3 power-law stiffness/coupling ratios, 8 seeded randomized stiffness/coupling ratios. Four C/Ccrit values .6,.95,1.05,1.6 each. 48 independent eigenvalue computations, cubic-root comparisons, weak-perturbation nonlinear time integrations, and energy-minimum angular scans. 12 balanced occupation time integrations. All assertions passed. Maximum eigenvalue growth discrepancy 1.915134717478395e-15, maximum relative trajectory error versus the chosen linear mode 2.791081622152833e-07, max absolute reduced-H drift 1.98527651e-17, max spin norm-squared drift 1.11022302e-15; max angular minimum discrepancy 2.7755575615628914e-17. Balanced controls max geometry/total-spin error 3.1671609779238e-11. These are dimensionless finite computations and weak perturbations, not a proof of long-time nonlinear stability or a full-wave experimental measurement. The discriminant and minimum are exact in the specified model, independently of computation. No prime numbers or zeta spectrum in equations or input. No arithmetic observable emerges.

Reproduction (executed code, except removal of unused scipy.optimize import):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261202)
def threshold(a,b):
    u=(a+b-np.sqrt(a*a-a*b+b*b))/3
    return np.sqrt(u*(a-u)*(b-u))
def mat(a,b,gx,gz):
    return np.array([[0,0,1,0,0,0],[0,0,0,1,0,0],[-a,0,0,0,-gx,0],[0,-b,0,0,0,-gz],[0,-2*gz,0,0,0,0],[2*gx,0,0,0,0,0]],float)
def rhs(t,y,a,b,gx,gz):
    x,z,v,w,sx,sy,sz=y
    return [v,w,-a*x-gx*sx,-b*z-gz*sz,-2*gz*z*sy,2*(gz*z*sx-gx*x*sz),2*gx*x*sy]
def energy(y,a,b,gx,gz):
    x,z,v,w,sx,sy,sz=y
    return .5*(v*v+w*w+a*x*x+b*z*z)+gx*x*sx+gz*z*sz
cases=[('equal',1.,1.,1.),('power',1.,2**.5,2**.25),('power',1.,2.,2**.5),('power',1.,4.,2.)]+[('random',*rng.uniform(.65,1.8,3)) for _ in range(8)]
errs=[]; rates=[]; drifts=[]; minerrs=[]
for label,a,b,ratio in cases:
    C0=threshold(a,b)
    for f in [.6,.95,1.05,1.6]:
        C=C0*f; gx=np.sqrt(C*ratio/2);gz=np.sqrt(C/(2*ratio))
        J=mat(a,b,gx,gz);val,vec=np.linalg.eig(J)
        us=np.roots([1,-(a+b),a*b,-C*C]);pred=max(abs(np.sqrt(-us.astype(complex)).real));actual=max(val.real)
        errs.append(abs(pred-actual));assert abs(pred-actual)<1e-10
        assert (actual>1e-7)==(f>1)
        j=np.argmax(val.real) if f>1 else np.argmax(val.imag)
        d=vec[:,j].real;d=d/np.linalg.norm(d); eps=1e-5
        x,z,v,w,sx,sz=eps*d; y0=np.array([x,z,v,w,sx,np.sqrt(1-sx*sx-sz*sz),sz])
        T=min(30.,4/actual) if f>1 else 30.
        ts=np.linspace(0,T,301);sol=solve_ivp(rhs,(0,T),y0,args=(a,b,gx,gz),t_eval=ts,rtol=2e-11,atol=2e-13,method='DOP853');assert sol.success
        yy=sol.y; ylin=(eps/np.linalg.norm(vec[:,j].real)*np.real(vec[:,j,None]*np.exp(val[j]*ts)[None,:]))
        reduced=yy[[0,1,2,3,4,6]];e=np.max(np.linalg.norm(reduced-ylin,axis=0))/np.max(np.linalg.norm(ylin,axis=0));rates.append(e);assert e<2e-5
        dh=np.max(abs(energy(yy,a,b,gx,gz)-energy(y0,a,b,gx,gz)));dn=np.max(abs(np.sum(yy[4:]**2,axis=0)-1));drifts.append((dh,dn));assert dh<1e-9 and dn<1e-9
        angles=np.linspace(0,2*np.pi,8193);emin=-.5*max(gx*gx/a,gz*gz/b);scan=-.5*np.max(gx*gx/a*np.cos(angles)**2+gz*gz/b*np.sin(angles)**2);minerrs.append(abs(emin-scan));assert abs(emin-scan)<1e-13
        print(label,a,b,ratio,f,'Ccrit',C0,'growth',actual,'trajerr',e)
print('max eig error',max(errs),'max relative trajectory error',max(rates),'max energy and norm drift',np.max(drifts,axis=0),'min scan error',max(minerrs))
assert abs(threshold(1,1)-2/(3*np.sqrt(3)))<1e-15
def pair(t,y,a,b,gx,gz):
    x,z,v,w=y[:4]; s=y[4:7];p=y[7:10]; B=np.array([gx*x,0,gz*z])
    return np.r_[v,w,-a*x-gx*(s[0]+p[0]),-b*z-gz*(s[2]+p[2]),2*np.cross(B,s),2*np.cross(B,p)]
pe=[]
for label,a,b,ratio in cases:
    gx=.7*ratio;gz=.7/ratio;s=rng.normal(size=3);s/=np.linalg.norm(s);x,z,v,w=rng.uniform(-.3,.3,4);t=np.linspace(0,20,301)
    sol=solve_ivp(pair,(0,20),np.r_[x,z,v,w,s,-s],args=(a,b,gx,gz),t_eval=t,rtol=2e-11,atol=2e-13,method='DOP853');assert sol.success
    xa=x*np.cos(np.sqrt(a)*t)+v/np.sqrt(a)*np.sin(np.sqrt(a)*t);za=z*np.cos(np.sqrt(b)*t)+w/np.sqrt(b)*np.sin(np.sqrt(b)*t)
    err=max(np.max(abs(sol.y[0]-xa)),np.max(abs(sol.y[1]-za)),np.max(abs(sol.y[4:7]+sol.y[7:10])));pe.append(err);assert err<1e-8
print('balanced controls',len(pe),'max error',max(pe))
~~~

Physical protocol: independently calibrate the two frequency-splitting slopes with imposed small elastic displacements and measure bare mechanical frequencies, mechanical mass and stored action. Prepare circular coherence versus orthogonal balanced occupation at identical total action (two balanced modes each N/2 if comparing total N), and release elastic coordinates with a calibrated small perturbation. Measure exponential growth of displacement and mode population modulation; predict threshold above, not a fit to the measured growth. Compare detuned stiffness, unequal coupling, power-law and randomized controls. The executed balanced test used each spin norm 1 rather than .5; exact cancellation is independent of this value, but the finite receipt is not a matched-total-action experiment. Need physically distinct independent optical populations, no unintended cross-interference, calibrated envelope validity, dissipation measured and excluded or modeled, and stable degeneracy at zero deformation. Neither the two-mode truncation nor prepared bare degeneracy is independently generated from a material geometry. No nonlinear saturation or real laboratory evidence.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the specified Hamiltonian and linear discrimination; P1 OPEN. Not a substantial fundamental physical discovery or general falsification of the hypothesis. No user notification. Manager audit requested. RESUME HERE: if manager requires a native mechanical realization, derive actual two-mode slopes and mechanical stiffness from a local wave/cavity operator with moving boundaries, checking carrier corrections and whether degenerate geometry is generated rather than imposed. Otherwise retire phenomenological mode symmetry as a fundamental selector; avoid repeating a generic threshold scan. Prior research preserved.
