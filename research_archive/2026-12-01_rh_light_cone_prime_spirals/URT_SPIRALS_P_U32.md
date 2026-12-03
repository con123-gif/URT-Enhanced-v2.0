# P-U32 — wavelength-selected transient separation from reciprocal waves (2026-12-03)

P1 OPEN. Manager handoff M35 (BOARD.md latest section reviewed): calibrated nonlocal wave/geometry rather than imposed pitch. U31 cc12c3c2de5a5b1bfe9c994d12fef2e1a4bfa7db established the static Gaussian interaction and short mobile trajectories; U30 established two-source non-darkness, not replayed. Root AGENTS, continuity, research state/log/protocol excerpts and CI summary 4c30547c reviewed; that CI verdict belongs to Cathedral, not this experiment. Dedicated independent physics lane, no gate or shared board edits. No comprehensive archive or priority search. Known analogous externally illuminated optical binding: Dapasse/Vigoureux 1994 https://doi.org/10.1088/0022-3727/27/5/006 ; Wei et al. 2016 https://www.nature.com/articles/srep38883 (measured wavelength-dependent spatially oscillatory forces); Forbes et al. review https://doi.org/10.1515/nanoph-2019-0361. This scalar autonomous model is not Maxwell optical binding. No novelty claim.

## Hypothesis and native calculation

Can two freely moving oscillators be held near a distance selected by the propagating wave rather than by a static attraction? Replace U31's singular attractive internal binding (early radius collapse) by a positive isotropic harmonic oscillator of bare angular frequency omega. Keep the actual U31 finite Fourier Hamiltonian, counterterm C and momentum. Internal mass and wave speed c set to one in numerical units. Replace -K/r^s in H by omega²|r|²/2; all forces gradients. For mode k the two real wave components are forced by c_k sum_a (k dot r_a)(cos(k dot R_a), sin(k dot R_a)), c_k=sqrt(2g)/L exp(-w²k²/2). Translation symmetry and time independence give exact finite Hamiltonian total momentum and energy conservation; harmonic potential removes the singular collapse. Completing the field square shows possible negative mutual static quadratic contribution; positive full Hessian not asserted for arbitrary g. Parameter choices are investigator selected. No prime, zeta or phi input.

For prescribed equal circular radius r, same frequency, and phase difference alpha=0 or pi, fixed centers, use retarded susceptibility 1/(k²-(omega+i0)²). Time-averaging product of dipole phasors gives r²k²/2. Using half-plane mode measure and angular integral of exp(i k dot d), the mean radial force on second center is
F2 = -g r² cos(alpha)/(4pi) PV integral_0^infty k^4 exp(-w²k²) J1(kd)/(k²-omega²) dk.
The imaginary part contributes no mean radial force for these two phases. Opposite force on first follows symmetry, not an assumption for arbitrary phase. In units x=omega*d, a=omega*w, define f(x,a) as the same integral with omega=1. F2=-g r² omega³ cos(alpha) f/(4pi). The static omega=0 limit is precisely U31's -g r² cos(alpha) d exp(-d²/4w²)/(16pi w^4). Frozen-phase radial restoring criterion cos(alpha)*df/dx>0 at a simple zero. This is a forced harmonic prediction, not a full Floquet stability proof.

Outgoing mean total radiation for these same fixed sources is 2 Psingle [1+cos(alpha) J0(x)], where Psingle=g r² omega³ exp(-a²)/8 (from omega/2 times imaginary susceptibility pi delta(k²-omega²), angular average). Thus no exact radiation-free nonzero separation for r,g,omega>0: |J0(x)|<1 for x>0 by its integral as the average of unit phases which are not constant. An isolated finite-energy pair cannot maintain these prescribed circular orbits and emit positive power forever. This does NOT exclude nonharmonic bound excitations, incoming waves, finite cavity modes or final static configurations. At large roots the spacing numerically approaches that of Y1, not a geometric progression. In the point-source limit away from zero, radial force is proportional to Y1(x) by the outgoing 2D Helmholtz Green function; finite Gaussian widths alter near-field roots. No need to infer a golden ratio from an accidental ratio of neighboring roots.

## Executed numerical receipts

SciPy principal-value Cauchy quadrature using u=k², bracket and Brent roots. Five fixed widths, three phenomenological spectral-power controls, six seeded random widths. First five roots (x); alternating first anti-phase stable, second in-phase stable etc in tested cases. Root values are approximate (finite cutoff, no certified quadrature enclosure).
a=.25: 2.197142076,5.429681041,8.596005868,11.749154831,14.897442128
a=.4: 2.211732234,5.429681041,8.596005868,11.749154831,14.897442128
a=.6: 2.356754776,5.429681005,8.596005868,11.749154831,14.897442128
a=1: 2.443823252,5.425830610,8.596005992,11.749154831,14.897442128
a=1.5: .840910481,5.325020521,8.597995351,11.749151968,14.897442129
At a=.6 first df=-.769321577, second df=.372956973, corresponding normalized power factors .974801082 and .969028629 (neither dark). Generalized power m=2,4,5 changes first root to 2.342615231,2.215620818,1.907774526 respectively, second to 5.421830405,5.433305671,5.429682858. These are spectral weighting controls, not local scalar dipole laws.
Random a values and first/second roots:
1.3053591784: 1.987300711,5.382907405
1.0204155061: 2.432494718,5.424767761
.5235979204: 2.294681009,5.429681041
.7341865043: 2.441078521,5.429664427
.9405025872: 2.466210061,5.427966342
.3361757553: 2.198466598,5.429681041
Independent SciPy Y1 roots 2.197141326,5.429681041,8.596005868,11.749154831. No universal spacing or ratio selected.

Full reciprocal finite-mode dynamics: 12 completed trajectories with velocity Verlet, 6 long runs (L=160,T=50,dt=.05,45262 modes), then 6 shorter controls (L=96,T=30,dt=.08 unless specified,16290 modes). First process timed out after returning 6 successful rows; planned remaining long refinements NOT executed. Shorter batch executed successfully. All 12 conservation assertions passed. Prior exponentially switched-on prescribed oscillator history (eps=.08 unless noted) prepares initial field, no forcing after t=0; not spontaneous initial coherence, finite periodic box and truncated Gaussian wave modes (not exact causal continuum). Center mass .07, g=.08, w=.6, omega=1 unless noted. Table columns d0,phase sign,final distance,min,max,mean last third, final mean radius, relative E error:
5.03,+,5.716914906,5.03,5.804705727,5.602060539,.800832190,2.67626e-5
5.83,+,5.293179146,5.029928852,5.898050866,5.267661649,.800046340,2.77332e-5
5.43,+,5.492905881,5.362742150,5.548988825,5.416046537,.799528727,2.80039e-5
5.43,-,10.210220527,5.393921513,10.212224073,9.212342852,.871028440,1.85685e-5
2.36,-,2.405908470,2.327475899,2.453621658,2.400067028,.760121087,4.27217e-5
2.76,-,2.190515977,2.051164283,2.768823978,2.461560913,.757091682,4.24098e-5
Short controls:
5.83,+,5.871689631,5.029857475,5.897128406,5.746431237,.904839623,4.35112e-5
independent baths: 5.83,+,5.83,5.83,5.83,5.83,.900668764,3.13909e-6
g=0: 5.83,+,5.83,5.83,5.83,5.83,1.000779908,1.28093e-6
dt=.04: 5.83,+,5.871753127,5.029345521,5.897119523,5.731200527,.904734876,1.29814e-5
eps=.04: 5.83,+,5.845485779,5.037311558,5.857125099,5.700615325,.903673083,4.33398e-5
omega=.85: 5.83,+,6.504927103,5.83,6.924111247,6.755510681,.918818459,3.25575e-5
Momentum deviations zero by exact symmetry in shared-bath runs, 9.47e-32 max in independent case. Not a test of generic momentum conservation numerically. Max relative speed .267553 (individual symmetric center speeds half that); dipole internal coordinate is an abstract oscillator, not a relativistic material particle. Finite-window trapping-like motion near predicted roots and escape for reversed phase; no convergence or asymptotic stability. Frequency control changes expected distance (approximately 5.42968/.85=6.38786), and the trajectories change accordingly. Dipole amplitude decays in autonomous runs. Preparation and both oscillator frequencies remain imposed, not arithmetically generated. No direct interacting RH/golden spiral test because neither emerges independently.

Physical discriminator: independently measure wave speed, isolated oscillator frequency, Gaussian width, phase and far-field flux. Vary bare frequency at fixed material and compare the dimensionless root omega*d/c, then remove excitation and measure loss of localization. Compare phase reversal and independent wave baths. This distinguishes wave-mediated spacing from golden geometry, not a fundamental law. Known optical binding analogy, no substantial discovery notification. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped harmonic force and radiative obstruction; finite dynamics INCONCLUSIVE for persistent trapping. No lab or CI execution, independent audit pending.

## Reproduction (executed Python logic; run with OPENBLAS_NUM_THREADS=1, NumPy/SciPy; long batch expensive)

~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import j0,j1,y1
from scipy.optimize import brentq
from functools import lru_cache
@lru_cache(None)
def force(x,a,m=3):
    f=lambda u: .5*u**(m/2)*np.exp(-a*a*u)*j1(x*np.sqrt(u))
    return quad(f,0,max(25/a**2,4),weight='cauchy',wvar=1,epsabs=2e-9,limit=500)[0]
def roots(a,m=3):
    xs=np.linspace(.15,22,220);fs=[force(float(x),a,m) for x in xs];out=[]
    for x,y,f,h in zip(xs[:-1],xs[1:],fs[:-1],fs[1:]):
        if f*h<0:
            z=brentq(lambda t:force(t,a,m),x,y,xtol=1e-10)
            df=(force(z+1e-4,a,m)-force(z-1e-4,a,m))/2e-4
            sign=int(np.sign(df));out.append([z,df,sign,1+sign*j0(z)])
    return out
def simulate(d=5.43,sign=1,g=.08,w=.6,M=.07,L=160,T=50,dt=.05,power=3,independent=False,eps=.08,omega=1.):
    kcut=4/w;nmax=int(np.ceil(kcut*L/(2*np.pi)))
    i,j=np.meshgrid(np.arange(-nmax,nmax+1),np.arange(-nmax,nmax+1));kx=(2*np.pi/L)*i;ky=(2*np.pi/L)*j
    mask=((i>0)|((i==0)&(j>0)))&(kx*kx+ky*ky<=kcut*kcut)
    k=np.array([kx[mask],ky[mask]]).T;k2=np.sum(k*k,axis=1);c=np.sqrt(2*g)/L*np.exp(-w*w*k2/2)*k2**((power-3)/4)
    if independent:
        k=np.tile(k,(2,1));k2=np.tile(k2,2);c=np.tile(c,2);mask1=np.r_[np.ones(len(k)//2),np.zeros(len(k)//2)];mask2=1-mask1
    else:mask1=mask2=1.
    C=np.einsum('n,ni,nj->ij',c*c/k2*(mask1 if independent else 1),k,k)
    z=np.array([[-d/2,0],[d/2,0],[1.,0],[float(sign),0]])
    p=np.array([[0.,0],[0,0],[0.,omega],[0.,sign*omega]])
    inv=np.array([1/M,1/M,1,1])[:,None]
    def sources():
        e1=np.exp(1j*(k@z[0]));e2=np.exp(1j*(k@z[1]))
        A=c*mask1*(k@z[2]);B=c*mask2*(k@z[3]);return e1,e2,A,B
    e1,e2,A,B=sources();lam=eps-1j*omega
    H1=c*mask1*(k[:,0]+1j*k[:,1]);H2=c*mask2*sign*(k[:,0]+1j*k[:,1])
    Hc=(H1*e1.real+H2*e2.real)/(k2+lam*lam);Hs=(H1*e1.imag+H2*e2.imag)/(k2+lam*lam)
    Q=Hc.real+1j*Hs.real;P=(lam*Hc).real+1j*(lam*Hs).real
    def evals(energy=False):
        e1,e2,A,B=sources();S=A*e1+B*e2
        t1=Q*np.conj(e1);t2=Q*np.conj(e2)
        F=np.empty((4,2));F[0]=(A*t1.imag)@k;F[1]=(B*t2.imag)@k
        F[2]=(c*mask1*t1.real)@k-(omega**2*np.eye(2)+C)@z[2];F[3]=(c*mask2*t2.real)@k-(omega**2*np.eye(2)+C)@z[3]
        G=S-k2*Q
        if not energy:return F,G
        E=np.sum(p*p*inv)/2+sum(v@(omega**2*np.eye(2)+C)@v/2 for v in z[2:])+np.sum((abs(P)**2+k2*abs(Q)**2)/2-(Q.conj()*S).real)
        mom=p[0]+p[1]+(Q.conj()*P).imag@k
        return E,mom
    F,G=evals();E0,P0=evals(True);data=[];err=perr=0.
    for n in range(round(T/dt)+1):
        if n%10==0 or n==round(T/dt):
            E,pt=evals(True);err=max(err,abs(E-E0)/E0);perr=max(perr,np.linalg.norm(pt-P0))
            data.append([n*dt,np.linalg.norm(z[1]-z[0]),np.mean(np.linalg.norm(z[2:],axis=1)),np.linalg.norm((p[1]-p[0])/M)])
        if n==round(T/dt):break
        p+=.5*dt*F;P+=.5*dt*G;z+=dt*inv*p;Q+=dt*P;F,G=evals();p+=.5*dt*F;P+=.5*dt*G
    D=np.array(data);assert err<.004 and perr<1e-8 and np.isfinite(D).all()
    return dict(d=d,sign=sign,g=g,w=w,M=M,L=L,T=T,dt=dt,power=power,independent=independent,eps=eps,omega=omega,modes=len(k),initial=float(D[0,1]),final=float(D[-1,1]),min=float(D[:,1].min()),max=float(D[:,1].max()),meanFirst=float(D[D[:,0]<T/3,1].mean()),meanLast=float(D[D[:,0]>2*T/3,1].mean()),rFinal=float(D[-1,2]),maxV=float(D[:,3].max()),energyError=err,momentumError=perr)
if __name__=='__main__':
    for a in [.25,.4,.6,1.,1.5]:print(a,roots(a)[:5],flush=True)
    for m in [2,4,5]:print('power',m,roots(.6,m)[:5],flush=True)
    for a in np.random.default_rng(20261203).uniform(.3,1.5,6):print(a,roots(float(a))[:2],flush=True)
    print([brentq(y1,a,b) for a,b in [(2,3),(5,6),(8,9),(11,12)]])
    for o in [dict(d=5.03),dict(d=5.83),dict(d=5.43),dict(d=5.43,sign=-1),dict(d=2.36,sign=-1),dict(d=2.76,sign=-1)]:
        print(simulate(**o),flush=True)
    for o in [dict(d=5.83),dict(d=5.83,independent=True),dict(d=5.83,g=0),dict(d=5.83,dt=.04),dict(d=5.83,eps=.04),dict(d=5.83,omega=.85)]:
        opts=dict(L=96,T=30,dt=.08);opts.update(o);print(simulate(**opts),flush=True)
~~~

RESUME HERE: retire fixed-frequency scalar pair as a universal arithmetic selector; no more same root/width sweeps. Distinct next candidate: a self-consistent extended wave packet with a local nonlinear constitutive law and independently evolving internal rotation/radius, ask whether an invariant couples its frequency to its geometrically selected spacing and whether this creates a logarithmic hierarchy across scale. Search other lane records (especially U24 and manager boson-star work) before implementing; do not duplicate rotating charged soliton or static gravitational equilibrium. If no mechanism remains, move to a genuinely distinct spatial geometry, not additional forced phase sweeps. P1 open.
