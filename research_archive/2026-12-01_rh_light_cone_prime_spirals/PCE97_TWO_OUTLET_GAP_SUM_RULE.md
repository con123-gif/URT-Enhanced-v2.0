# PCE97 — two dispersive outlets: exact trapped-energy tuning sum rule and closing-gap loss of visibility

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped model); P1/G1 OPEN. Manager audit requested, not a fundamental discovery. Preflight: root AGENTS.md, state and continuity/protocol excerpts, log 4fccb595, CONE_ENERGY.md 66f5f61a, BOARD.md 07282d41 (M101), unrelated CI summary 7f01158f (run 47582395497, 870ebac, 23:47:25 UTC). PCE96 exact commit f3cb545af3ed556ed028a895ac625fcead837834 read fully: single outlet fourth-order edge crossover. PCE95 prior nondispersive competition. This is the PCE96 resume test with two continua; not M101 stub scattering. M101 requests rotor inertia sensitivity (already explored PCE94); new gap sum rule extends our distinct signed energy lane. No complete historical reconciliation or claim of literature novelty. No old queues, board, physical gates, workflows or schedules changed.

## Exact model and theorem

Autonomous unit-mass pinned chain with central impurity diagonal stiffness a and two semi-infinite leads i=1,2; lead diagonals b_i, internal links -J_i, boundary impurity links -c_i, all J_i,c_i positive. Choose a>c1+c2, b_i>max(2J_i,J_i+c_i) so the physical on-site springs and all links are positive. D is bounded self-adjoint and strictly positive. q''=-Dq, q(0)=0, p(0)=e0. Initial energy E0=1/2. z is squared frequency, all stiffness entries have units time^-2. Bands [L_i,U_i]=[b_i-2J_i,b_i+2J_i]. Assume no exterior bound states, as checked by strict outer-edge denominator signs below.

Surface resolvent g_i(z)=(z-b_i-sign(z-b_i)*sqrt((z-b_i)^2-4J_i^2))/(2J_i^2) off the band, analytic branch g_i~1/z. On upper rim inside band Im g_i=-sqrt(4J_i^2-(z-b_i)^2)/(2J_i^2). Schur complement G=<e0,(z-D)^-1 e0>=1/F, F=z-a-sum c_i^2 g_i. On any gap F'>0 since g_i'<0. No eigenstates inside any open lead band: square summability in that lead forces zero lead sequence and zero impurity by recurrence, which also forces the other lead to vanish. Same at an edge (constant/linear recurrence), provided it belongs to a coupled lead. Outer poles absent if F(min L_i)<0 and F(max U_i)>0; equality excluded here. No singular continuous central spectral measure, since Stieltjes boundary density smooth away from finite band endpoints and real poles, and the finite exceptional set cannot support singular continuous mass. In overlapping bands with these outer signs there is no bound atom. Touching bands also have none.

If gap G0=L2-U1>0, precisely one gap state exists iff a_-<a<a_+, where a_-=U1-sum c_i^2 g_i(U1), a_+=L2-sum c_i^2 g_i(L2). Equality yields a nonnormalizable threshold state. For an interior pole z_b, normalized impurity energy fraction w=1/(1-sum c_i^2 g_i'(z_b)). This is both the residue and the squared component of its normalized eigenvector; initial velocity preparation makes it exactly the trapped modal energy fraction. Differentiating F=0 gives dz_b/da=w (also Hellmann-Feynman). Consequently the following **exact, coupling-independent tuning integral** holds for fixed leads and couplings:
   
   integral_(a_-)^(a_+) w(a) da = L2-U1 = G0.

Here w denotes the gap-mode contribution only, so this identity remains true even if exterior modes exist at other tuning values; interpreting it as total trapped energy requires exterior exclusions across the sweep. At endpoints w tends to zero. Gap tuning width is exactly G0+sum c_i^2[g_i(U1)-g_i(L2)]. The area has units time^-2; if frequency rather than squared frequency is swept, the Jacobian 2 omega_0 is necessary. No arithmetic or frequency fitting.

## Closing gap bound

Set z_b=U1+x G0, 0<x<1, hold J_i,c_i fixed and shift b2 to close gap. For distance delta to the nearest band edge outside its band, -g_i'=1/(2 J_i^(3/2) sqrt(delta))+O(1) as delta->0; this follows by differentiating the explicit square root. Write A_i=c_i^2/(2 J_i^(3/2)) (units time^-1). Then

   w = sqrt(G0)/(A1/sqrt(x)+A2/sqrt(1-x)) * [1+O(sqrt(G0))].

For fixed material scales the relative error is uniform in x since the remainder in the denominator is uniformly bounded and the leading denominator at least (A1+A2)/sqrt(G0). Minimizing the denominator by differentiation gives x*=A1^(2/3)/(A1^(2/3)+A2^(2/3)); maximal possible gap-mode energy fraction is asymptotic to sqrt(G0)/(A1^(2/3)+A2^(2/3))^(3/2). The width a_+-a_-=2(A1+A2)sqrt(G0)+O(G0) by integrating the edge derivative. The exact area is G0 even when both the peak and tuning interval shrink nonlinearly. For equal A the optimal mode is at the midpoint, but unequal materials shift it; no universal numerical frequency ratio follows. Gap state is robust under sufficiently small perturbations with the strict gap inequalities, but its local preparation weight vanishes uniformly as the gap closes at fixed nonzero couplings. This distinguishes eigenvalue existence from observable energy trapping. Not uniform in c_i->0.

## Energy and channel measurements

On a bond directed outward j->j+1 in either lead, normalized signed power (divide by E0=1/2) is -J_i(q_(j+1)-q_j)(p_j+p_(j+1)). Split crossing bond potential equally; then normalized local energy plus both integrated signed fluxes is exactly one. Instantaneous flux can be negative. Central spectral density decomposes into nonnegative channel terms rho_i(z)=-c_i^2 Im g_i(z+i0)/(pi |F(z+i0)|^2), supported on each lead band. Sum of integrals plus w equals one by spectral theorem. These terms also represent asymptotic outgoing channel energies for this initial pulse: in energy variable v=p+i sqrt(D)q, v(t)=exp(i sqrt(D)t)e0, norm squared is twice mechanical energy; decoupled operator D0=diag(a,D1,D2), with finite-rank perturbation. Standard complete wave operators on the absolutely continuous subspace for D,D0 and the monotone sqrt invariance principle give outgoing free amplitudes. In the free lead spectral representation the boundary-normalized sine waves have density -Im g_i/pi. The stationary scattering state with incoming/outgoing prescription has central amplitude -c_i G(z +/- i0) times the free boundary amplitude (solve the resolvent equation at impurity after eliminating the leads); squared moduli independent of prescription. Thus rho_i gives free lead energy weights. Alternatively only the central spectral partition and signed finite-time flux tests are needed for the exact gap sum rule; no claim of a finite-time equality between each spectral integral and flux through a finite cut. Bound tail across a finite cut and slow continuum group velocities may cause differences. No singular continuous claim for arbitrary other systems.

Physical experiment: calibrate two pinned spring chains independently, sweep central stiffness (correct ground spring for link changes), measure late signed power through both cuts and impurity excitation projected on isolated gap mode. Sweep gap size by changing second lead pinning at fixed links. Integrate measured trapped fraction over calibrated squared-frequency tuning parameter; the area must equal measured gap width, no fit. Compare overlap/touching controls, asymmetric materials, generic power-law and seeded random material choices. Aperture and observation times must increase as gap closes; localization lengths scale delta_i^(-1/2). No RH-specific prediction, no fundamental discovery. Independent audit of wave-operator argument requested.

## Executed certificate

Container NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce97.py. First attempt quadrature evaluated 0/0 at the gap atom where both channel densities are identically zero, failed. Fixed by returning zero outside the channel support before division. Final complete replay:
- 108 gap scaling cases, max relative discrepancy from leading limit at G0=1e-8: 0.00042775482111701013.
- 23 continuum quadrature cases (overlap/touching/gap), including 17 independent finite gap eigensystems (1601 masses). Max spectral sum error 1.3349321648092882e-12; finite gap squared-frequency error 1.7763568394002505e-15, weight error 7.716050021144838e-15.
- 3 direct signed finite-chain flux propagations, 1201 masses, 8001 samples, cut 25 each side, t=400. At gap -1, x=.3: trap 0, predicted channel fractions [.41486240,.58513760], measured [.41153737,.58421448], remaining local .0042481510. At gap .4,x=.3: trap .7208636382, predicted [.17702371,.10211265], measured [.17158799,.10046058], local .7279514267. At gap 1,x=.7: trap .8409018644, predicted [.05277198,.10632615], measured [.05240288,.10447240], local .8431247201. Max normalized signed energy balance discrepancy 8.055724334266046e-7.
- 18 independent tuning-coordinate quadratures, root solved for each a, max relative area error 8.664713391226542e-11; max relative width leading error at gap 1e-4: .04857486497879093.
All final programmed assertions passed. Numerical aperture/time-grid refinement not independently performed; two observation times compared, nominal reflection return beyond observation. Materials selected without fitting; tuning a deliberately selects position in gap, not an autonomous selection of a. No lab, fresh CI or independent audit. No prime/zeta/golden amplitudes input.

Exact replay:
~~~python
import numpy as np
from scipy.integrate import quad, cumulative_simpson
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(9705)

def surf(z,b,J):
    d=z-b
    if abs(d)<2*J:return (d-1j*np.sqrt(max(0,(2*J-d)*(2*J+d))))/(2*J*J)
    t=max(0,abs(d)-2*J);s=np.sqrt(t*(4*J+t))
    return np.sign(d)*2/(2*J+t+s)

def edge(z,b,J):
    t=abs(z-b)-2*J
    assert t>0
    return edge_dist(t,J)
def edge_dist(t,J):
    u=t+np.sqrt(t*(4*J+t));r=2*J/(2*J+u);dr=u/(2*J+u)
    return r*r/(J*J*dr*(1+r))

def setup(J,c,g,x=.5):
    b=np.array([8-2*J[0],8+g+2*J[1]])
    z=8+x*g
    a=z-sum(ci*ci*surf(z,bi,ji).real for ci,bi,ji in zip(c,b,J))
    assert a>sum(c) and all(b>2*J) and all(b>J+c)
    def F(z):return z-a-sum(ci*ci*surf(z,bi,ji).real for ci,bi,ji in zip(c,b,J))
    assert F(min(b-2*J))<0 and F(max(b+2*J))>0
    w=1/(1+c[0]**2*edge_dist(x*g,J[0])+c[1]**2*edge_dist((1-x)*g,J[1])) if g>0 else 0.
    return b,a,z,w

def channel(J,c,b,a):
    edges=sorted(set(np.r_[b-2*J,b+2*J]));out=[]
    for i in range(2):
        def f(z):
            gs=np.array([surf(z,bi,ji) for bi,ji in zip(b,J)])
            if gs[i].imag==0:return 0.
            return -c[i]**2*gs[i].imag/(np.pi*abs(z-a-np.dot(c*c,gs))**2)
        out.append(sum(quad(f,l,r,epsabs=1e-10,epsrel=1e-10,limit=300)[0] for l,r in zip(edges,edges[1:])))
    return np.array(out)

mx=0.;n=0
for J,c in [(np.array([1.,1.]),np.array([.5,.5])),(np.array([.7,1.3]),np.array([.3,.6]))]+[(rng.uniform(.6,1.4,2),rng.uniform(.3,.65,2)) for _ in range(5)]+[(np.array([2.**p,3.**p]),np.array([.4,.5])) for p in (-.5,.25)]:
    A=c*c/(2*J**1.5);xs=A[0]**(2/3)/sum(A**(2/3));opt=1/sum(A**(2/3))**1.5
    for g in (1e-2,1e-4,1e-6,1e-8):
        for x in (.2,xs,.8):
            b,a,z,w=setup(J,c,g,x);target=1/(A[0]/np.sqrt(x)+A[1]/np.sqrt(1-x));err=abs(w/np.sqrt(g)/target-1);n+=1
            if g==1e-8:mx=max(mx,err);assert err<.003
            assert target<=opt+1e-12
print('scaling cases',n,'max relative limit error at 1e-8',mx)
mxw=mxe=mxsum=0.;n=0
cases=[(np.array([1.,1.]),np.array([.5,.5]),g,x) for g in (-1.,0.,.04,.4,1.) for x in (.3,.5,.7)]
cases += [(rng.uniform(.65,1.35,2),rng.uniform(.3,.6,2),rng.uniform(.1,1),rng.uniform(.2,.8)) for _ in range(8)]
for J,c,g,x in cases:
    b,a,z,w=setup(J,c,g,x);mass=channel(J,c,b,a);err=abs(sum(mass)+w-1);mxsum=max(mxsum,err);assert err<2e-7,(g,x,mass,w,err)
    if g>0:
        N=800;diag=np.r_[np.full(N,b[0]),a,np.full(N,b[1])];off=np.r_[np.full(N-1,-J[0]),-c,np.full(N-1,-J[1])]
        ev,V=eigh_tridiagonal(diag,off,select='v',select_range=(8.,8+g));assert len(ev)==1
        e=abs(ev[0]-z);dw=abs(V[N,0]**2-w);mxe=max(mxe,e);mxw=max(mxw,dw);assert e<1e-9 and dw<1e-8
    n+=1
print('continuum cases',n,'max sum error',mxsum,'max finite gap mode energy error',mxe,'max weight error',mxw)
N=600;R=25;J=np.array([1.,1.]);c=np.array([.5,.5]);maxbal=0.
for g,x in [(-1.,.3),(.4,.3),(1.,.7)]:
    b,a,z,w=setup(J,c,g,x);mass=channel(J,c,b,a);diag=np.r_[np.full(N,b[0]),a,np.full(N,b[1])];off=np.r_[np.full(N-1,-J[0]),-c,np.full(N-1,-J[1])]
    ev,V=eigh_tridiagonal(diag,off);om=np.sqrt(ev);p0=V[N,:];inds=np.arange(N-R-1,N+R+2);t=np.linspace(0,400,8001)
    q=(V[inds,:]*(p0/om))@np.sin(om[:,None]*t);p=(V[inds,:]*p0)@np.cos(om[:,None]*t)
    jleft=-J[0]*(q[0]-q[1])*(p[0]+p[1]);jright=-J[1]*(q[-1]-q[-2])*(p[-1]+p[-2]);net=np.array([cumulative_simpson(j,x=t,initial=0) for j in (jleft,jright)])
    ground=diag[inds[1:-1]].copy();links=-off[inds[0]:inds[-1]];ground-=links[:-1]+links[1:]
    local=np.sum(p[1:-1]**2+ground[:,None]*q[1:-1]**2,axis=0)+np.sum(links[1:-1,None]*np.diff(q[1:-1],axis=0)**2,axis=0)+.5*(links[0]*(q[1]-q[0])**2+links[-1]*(q[-1]-q[-2])**2)
    err=np.max(abs(local+net.sum(axis=0)-1));maxbal=max(maxbal,err);assert err<2e-6
    print('time',g,x,'trap',w,'spectral outlets',mass,'net t=200',net[:,4000],'net t=400',net[:,-1],'local',local[-1]);assert max(abs(net[:,-1]-mass))<.035
print('max signed balance error',maxbal)
from scipy.optimize import brentq
mxarea=mxwidth=0.;n=0
for J,c in [(np.array([1.,1.]),np.array([.5,.5])),(np.array([.7,1.3]),np.array([.3,.6]))]+[(rng.uniform(.65,1.35,2),rng.uniform(.3,.6,2)) for _ in range(4)]:
    A=c*c/(2*J**1.5)
    for g in (1.,.01,.0001):
        b,a,z,w=setup(J,c,g)
        def av(x):
            z=8+x*g
            return z-sum(ci*ci*surf(z,bi,ji).real for ci,bi,ji in zip(c,b,J))
        lo,hi=av(0),av(1);width=hi-lo
        def wt(u):
            x=brentq(lambda x:av(x)-(lo+u*width),0,1,xtol=1e-14)
            if not 0<x<1:return 0.
            return 1/(1+c[0]**2*edge_dist(x*g,J[0])+c[1]**2*edge_dist((1-x)*g,J[1]))
        area=width*quad(wt,0,1,epsabs=1e-10,epsrel=1e-10)[0];err=abs(area/g-1);mxarea=max(mxarea,err);assert err<1e-7
        if g==.0001:mxwidth=max(mxwidth,abs(width/(2*sum(A)*np.sqrt(g))-1))
        n+=1
print('spectral flow area cases',n,'max relative area error',mxarea,'max relative width leading error at gap 1e-4',mxwidth)
~~~

RESUME HERE: audit gap tuning sum rule and uniform vanishing bound; next distinct physical question, allow impurity stiffness to be a dynamical coordinate coupled through reciprocal Hamiltonian backreaction, not an externally swept knob. Test whether self-tuning actually selects a gap, using matched frozen and randomized/power-law controls, no inserted zeta.
