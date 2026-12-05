# PS78 — logarithmic delay from material collar degeneration is not finite-time topology creation
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact reduced kinematic/energy obstruction, finite quadrature certificate); autonomous arithmetic topology OPEN. Manager audit requested. No notification-worthy fundamental discovery.

Preflight: root AGENTS, excerpts of research state/log/protocol/continuity, BOARD (M16–29 and recent handoffs), PS77 exact branch file and personal-context recovery (Nov30 cusp threshold/passive boundary; Dec1 modular/golden cycle and scattering). M19 already treats static collar small modes, M23–24 thermal/winding stress, M28–29 gauge/vacuum shape, M16–20 orbit length and scattering changes; PS77 explicitly redirects beyond generic scalar thresholds. Here the new assumption is an actual mass-preserving material embedding with translational kinetic energy, versus intrinsic strain kinetic energy on the identical metric. Prior full transcripts, all auxiliary notes and separate Cathedral CI not exhaustively retrieved. The old queue, workflows, gates, board and schedules are untouched under the separate-project directive. No novelty priority asserted.

## Exact geometric and physical obstruction
Use a fixed material area coordinate u in [-U,U], theta in R/Z, U=1 for experiments, dimensionless physical lengths in units R. Let L>0 be the waist circumference. Native hyperbolic collar metric
 ds²=du²/(L²+u²)+(L²+u²)dtheta².
Indeed u=L sinh r gives dr²+L²cosh²(r)dtheta² at fixed L, curvature -1. Area element du dtheta, so material mass is preserved under the motion of L. Radial intrinsic distance (and static one-pass meridian travel time in units R/c for calibrated constant wave speed c) D(L)=2 asinh(U/L)=2 log(2U/L)+o(1). This is not physical dynamical propagation time on a rapidly varying collar.

Consider a surface-of-revolution material realization in Euclidean 3-space: radius a/(2pi), a=sqrt(L²+u²), axial coordinate z(u,L) odd, z(0,L)=0. Isometry requires z_u=sqrt(1-u²/(4pi²))/sqrt(L²+u²) for U<2pi. There is no singularity for L>0. With uniform mass density per reference area, physical kinetic energy is (1/2) rho R^4 I(L) Ldot², where rho is mass per physical area and dot denotes physical time, I=int_-U^U [(a_L/(2pi))²+z_L²]du. Reflection symmetry makes center-of-mass velocity zero; a uniform axial translation cannot reduce I. Material constraints enforce axisymmetry and fixed area labels; arbitrary other paths/topology change not covered.
 
Differentiate under integral at L>0:
 L z_L(u,L)=-int_0^(u/L) sqrt(1-L² x²/(4pi²))/(1+x²)^(3/2) dx (u>0).
For each u>0 the limit is -1 by dominated convergence on x>=0 (extend integrand by zero); |L z_L|<=1. Also |a_L|<=1. A second dominated convergence in u proves **L² I(L) -> 2U**. Therefore for any autonomous energy-conserving collective-coordinate motion with potential bounded below and no external work, Ekin<=E-Vmin; in normalized units |d log L/dt|<=sqrt(2(E-Vmin)/(L² I(L))). This is bounded near zero, so finite-time L=0 is impossible in this material model, regardless of stress law. For free motion at fixed positive E, time to shrink from L0 to L is asymptotic to sqrt(U/E) log(1/L) (normalized mass/inertia); D grows at asymptotic rate 2 sqrt(E/U). No special number or zeta mode arises. Geometry can be logarithmic without an arithmetic clock, and material kinetic energy prevents finite-time pinch. Negative potential unbounded below, mass loss, fracture, out-of-family motion or externally supplied work can invalidate the conclusion.

Compare a different constitutive choice, a local intrinsic strain kinetic metric J=int_-U^U (partial_L log a)² du. It gives J=atan(U/L)/L+U/(L²+U²), so LJ->pi/2. Its kinetic distance to L=0 is finite since sqrt(J)~sqrt(pi/(2L)); a free reduced coordinate with this kinetic energy reaches zero in finite time. This is a different material law, not a coordinate reparametrization of translational inertia. A physical medium with a local internal shape degree can implement a strain penalty, but this kinetic choice alone does not transport the material embedding. The reduced finite-time solution only reaches the boundary of the model, not a proof of physical topology change. Both models conserve their distinct reduced energies; no source of arithmetic lengths selected.

## Executed quadrature experiment
Local Python/NumPy/SciPy: 4 independently defined geometry profiles, L=.4,.1,.025,.00625,.0015625, two Gauss orders 48 and 80 with adaptive inner integrations, total 40 configurations. Profiles a=f(u)(L^p+u^p)^(1/p), p even; p=2 hyperbolic, p=4,6 power profiles, p=2 seeded smooth even perturbation f=1+sum c_j(1-cos(j*pi*u)), coefficients printed below. All area elements still fixed. Embeddability requires |a a_u|<2pi, checked at evaluated quadrature nodes (not an interval certificate). For controls z_u=sqrt(1-(a a_u/(2pi))²)/a and z_uL=(-a_L/a²-a a_u a_uL/(2pi)²)/sqrt(1-(a a_u/(2pi))²). The exact local strain integral is independent of f and LJ -> (2/p) B(1/p,2-1/p), by u=Lx and beta integral. Only p=2,f=1 embedded asymptotic proved above; numerical power/random controls support but do not prove their limits.

Receipts, columns profile, L² I at .4 and .0015625, LJ at .0015625, D at .0015625:
hyperbolic 1.04959675798 1.99509550662 1.57079632425 14.30923193453
power4 1.32902559029 1.99735223779 1.66608110181 14.74805528695
power6 1.40077770713 1.99766596592 1.74532925199 14.84124029953
random 1.05505196903 1.99517162968 1.57079632425 14.28376988317
Random coefficients [0.02870898,0.02165031,0.01313788,-0.0386391] rounded; reproducible seed 781205. Max relative refinement discrepancy 5.570199856919089e-11; all programmed assertions passed. No trajectory integration claimed: free reduced motion is exactly determined by energy and the calculated mass; no continuum dynamics or laboratory run. Random/power profiles reproduce the leading numerical logarithmic behavior; no arithmetic labels/frequencies input. Choice of U, profile exponents and seed are controls, not fitted constants.

Physical falsification protocol: use an axisymmetric deformable waveguide with tracked material area labels and measured mass; independently measure axial displacements of material fiducials, waist circumference, quasistatic acoustic delay and kinetic energy versus waist speed. Test finite-energy bound on logarithmic shrinkage rate and L² I ->2U rather than simply fitting a logarithmic delay. Compare to a tunable intrinsic metric whose material fiducials need not translate, and power/random geometry. Measure stress work and material losses separately. For a fast driven change the frozen travel time is not the causal transit time. Local strains, actual embedding kinetic inertia and field propagation need not be the same object. No actual autonomous topology or closed-geodesic length creation shown. The curvature, axisymmetry, topology and collective-coordinate path are imposed, not dynamically selected. This is a scoped obstruction, not a fundamental discovery. Manager: audit both dominated-convergence steps, the distinction of strain from material mass and energy scope; do not promote to arithmetic or RH.

RESUME HERE: static geodesic/shape/gauge and scalar threshold families have been heavily sampled; test a genuinely different material mechanism allowing topology change via amplitude defects with reciprocal wave scattering, first checking prior phase-slip and winding work, rather than another curvature sweep. No gate or schedule changes.

## Reproduction
Save as ps78.py, run OPENBLAS_NUM_THREADS=1 python ps78.py.

~~~python
import numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
from scipy.special import beta
U=1.; twopi=2*np.pi
rng=np.random.default_rng(781205)
cs=rng.uniform(-.045,.045,4)
js=np.arange(1,5)*np.pi

def coeff(u,L,p,c):
    f=1+np.dot(c,1-np.cos(js*u)); fu=np.dot(c,js*np.sin(js*u))
    b=(L**p+u**p)**(1/p)
    bl=(L/b)**(p-1); bu=(u/b)**(p-1)
    bul=-(p-1)*bu*bl/b
    return f*b, f*bl, fu*b+f*bu,fu*bl+f*bul

def vals(L,p,c,n):
    def zld(u):
        a,al,au,aul=coeff(u,L,p,c)
        rad=1-(a*au/twopi)**2
        assert rad>0
        return (-al/a**2-a*au*aul/twopi**2)/np.sqrt(rad)
    def zder(u):
        pts=[x for x in (L,10*L) if x<u]
        return quad(zld,0,u,points=pts,epsabs=1e-8,epsrel=2e-10)[0]
    x,w=leggauss(n); edges=sorted(set([0.,min(L,U),min(10*L,U),U])); I=J=0.
    for lo,hi in zip(edges[:-1],edges[1:]):
        for u,ww in zip((x+1)*(hi-lo)/2+lo,w*(hi-lo)/2):
            a,al,au,aul=coeff(u,L,p,c)
            I+=2*ww*((al/twopi)**2+zder(u)**2)
            J+=2*ww*(al/a)**2
    delay=2*quad(lambda u:1/coeff(u,L,p,c)[0],0,U,points=[x for x in (L,10*L) if x<U],epsabs=1e-9)[0]
    return I,J,delay

def main():
    print('random coefficients',cs)
    ls=[.4,.1,.025,.00625,.0015625]
    profiles=[('hyperbolic',2,np.zeros(4)),('power4',4,np.zeros(4)),('power6',6,np.zeros(4)),('random',2,cs)]
    err=0
    for name,p,c in profiles:
        target=2/p*beta(1/p,2-1/p)
        for L in ls:
            I,J,D=vals(L,p,c,48)
            ir,jr,dr=vals(L,p,c,80)
            err=max(err,abs(I/ir-1),abs(J/jr-1),abs(D/dr-1))
            print(name,L,'L2I',L*L*ir,'LJ',L*jr,'delay',dr,'log_speed_E1',np.sqrt(2/(L*L*ir)))
            if name=='hyperbolic':
                exact=np.arctan(U/L)/L+U/(L*L+U*U)
                assert abs(jr/exact-1)<1e-8
                assert abs(dr-2*np.arcsinh(U/L))<1e-8
        assert abs(ls[-1]**2*ir/(2*U)-1)<.01
        assert abs(ls[-1]*jr/target-1)<.01
        print('strain target',target)
    print('max refinement discrepancy',err)
    assert err<2e-6
if __name__=='__main__': main()
~~~
