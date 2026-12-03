# P-G53 — 2026-12-03 — autonomous wave recoil and genuine acoustic cone

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped Hamiltonian identity and continuum traveling-state obstruction. P1/G1 remain OPEN. Read root AGENTS, relevant initial sections of state/log/protocol/continuity (88bfe9fe/b8574ef0/ca67d897/61459cfd), board M53 blob 941d34f358c61fc341e9a607f35a8ec9d4eb9a51, PG52 commit f1a3cae70d4f048b3f3e4c993f7ed71b2dfe8f1a and its full derivation. PG52 next asks autonomous translational recoil, not another prescribed boundary calculation. Existing prior conversation summaries used; complete historical transcripts and all auxiliary specialist files not recovered. M53 manager chiral wave maps, SC54 autonomous confinement, scattering torque and URT optical relative motion are distinct; this is a single mobile source with no trap. Standard related wave-particle literature: Komech/Spohn 1998 https://www.mat.univie.ac.at/~komech/articles/jKSsol.pdf ; Komech/Kopylova/Spohn 2018 https://doi.org/10.1090/SPMJ/1492 . No literature novelty claim; our specific model is a nonrelativistic particle in two spatial dimensions with a neutral smooth form factor, not the native topological field.

## Physical system and exact result

Use length a, time a/c, energy E0, momentum E0/c and particle mass unit E0/c². All equations below dimensionless (wave speed 1); no constants fitted to arithmetic. On a periodic square or the plane use real scalar displacement u, canonical pi=u_t, mobile center X and particle momentum p. Hamiltonian H=|p|²/(2M)+ integral [(pi²+|grad u|²)/2+u J(x-X)] dx. Smooth real even neutral J has Fourier amplitude proportional to |k|² exp(-|k|²/2); controls replace radial factor by power-law decay or random even Gaussian mixtures. This is a phenomenological translating source; not a relativistic particle or autonomous formation of the original texture. Wave equation local in u with speed 1; rigid smooth source has finite effective extent but Gaussian tails and instantaneous rigid translation, so no claim of exact relativistic microscopic causality. On plane use unitary Fourier transform; on square orthonormal exp(ik·x)/L. Write q_k, pi_k for Fourier amplitudes with real-field conjugacy, j_k=J_k exp(-ik·X), omit the decoupled zero mode. Let sum mean Fourier integral on plane. Equations:
Xdot=p/M, qdot=pi, pidot=-|k|² q-j,
pdot=-sum k Im(conj(q) j).
The total translation momentum P=p+sum k Im(conj(pi)q) is conserved (equivalently p-integral pi grad u). Differentiation cancels the equal/opposite source forces; H conserved by autonomous Hamilton equations. No imposed external actuator after initialization.

For any fixed reference vector v with |v|<1 set b=k·v, D=|k|²-b²>0. Complete squares exactly:
H-v·P-C(v)= |p-Mv|²/(2M) + (1/2)sum [|pi+i b q|² + D|q+j/D|²],
C(v)=-M|v|²/2-(1/2)sum |J_k|²/D.
This identity holds on all finite-energy states (modulo constant displacement), not a linearization. D>= (1-|v|²)|k|², and J has sufficient infrared and ultraviolet decay. Equality yields the exact uniformly translating dressed state p=Mv, q=-j/D, pi=-i b q; the particle force vanishes since conj(q)j is real. If initial field is the dressed state and particle receives instantaneous velocity kick delta, invariant excess is M|delta|²/2. Thus all subsequent times satisfy |Xdot-v|<=|delta|, with strict inequality whenever the field excess is positive. More generally this controls the field energy distance to the translated dressing (not position relative to vt, nor asymptotic convergence). This is an all-amplitude energy-momentum constraint for this particular model.

For radial J on R² put A=(1/2)integral |J_k|²/|k|² dk>0. Angular integral int_0^2pi (1-v² cos² theta)^(-1)dtheta=2pi/sqrt(1-v²) (split quadrants and tan substitution). Therefore
C(v)=-Mv²/2-A/sqrt(1-v²);
P_parallel(v)=-C'(v)=Mv+A v/(1-v²)^(3/2).
Direct Fourier momentum gives the same derivative. H(v)=C(v)+v P_parallel(v). Hence dressed momentum diverges as (1-v²)^(-3/2) with nonzero A. This is a physical acoustic cone singularity, not the arithmetic sigma=1/2 threshold. For |v|>=1 no finite-energy steadily translating solution for the Gaussian neutral source on the full plane: comoving wave equation forces D q=-j a.e.; at |v|>1, D vanishes transversely along two lines, and J is nonzero at every nonzero k on them, so the square of the gradient amplitude is nonintegrable across each line. At |v|=1, D vanishes quadratically in transverse k, again nonintegrable. Homogeneous distributional additions supported on the characteristic set cannot repair an L² gradient. This excludes steady dressed states, not instantaneous supersonic motion or all possible long-time dynamics. The neutral form factor removes the static two-dimensional infrared divergence. No claim that a physical speed of light bounds this Newtonian particle.

## Executed local certificate
26 autonomous Hamiltonian trajectories: 4 source types x 3 initial states x 2 timesteps, plus 2 larger-box Gaussian cases. Splitting uses exact coupling kick, free particle drift, exact free wave rotation, coupling kick. Every subflow preserves total momentum algebraically; no periodic collocation aliasing in exp(-ikX) source. Time horizon 12; L=32,48,64; odd Fourier grids N=41,61,81 maintain approximately fixed spectral cutoff (not a UV convergence test). Parameters M=1,g=2 and reference v=.3,.8 are investigator-selected; no zeta/prime data. Kick can be temporarily supersonic (.8+.5). Maximum absolute H error 2.8260400148916176e-6 coarse, 7.062693143655707e-7 fine; maximum momentum norm discrepancy 4.174450257588041e-14. Fine Gaussian v=.8 kick=.5: final velocity .7762907323349055; field quadratic energy change .5945179438990151, versus free final velocity 1.3 and zero field change. Power and random controls end at .95756870127338 and .9325899214085873. No-kick Gaussian maximum velocity displacement 3.2105661429415733e-7 at fine step (numerical splitting error). L=48,64 final Gaussian velocities .7762891508814241,.7762880102642709. Field quadratic energy change includes dressing changes and cannot be identified with radiated energy at infinity. No inference from finite box to asymptotic friction. All assertions passed; no CI replay claimed.

Independent angular quadrature at v=0,.3,.8,.95,.99,.999 with A=1/(2pi), M=1 verifies C angular term and P_parallel integral; maximum relative discrepancies 7.33e-15 and 1.07e-14 respectively (P relative error omitted at v=0). At v=.999 P=1779.9600061475705. This confirms analytic formula numerically, not a measurement.

Reproduction (executed, local Python/NumPy/SciPy):
~~~python
import numpy as np

def run(L,N,dt,v,kick,kind,T=12.,g=2.,M=1.):
    kk=2*np.pi*np.fft.fftfreq(N,d=L/N)
    k=np.stack(np.meshgrid(kk,kk,indexing='ij'),axis=-1).reshape(-1,2)
    w=np.linalg.norm(k,axis=1); mask=w>0; k=k[mask]; w=w[mask]
    if kind=='gaussian': shape=np.exp(-w*w/2)
    elif kind=='power': shape=(1+w*w/4)**-4
    elif kind=='random':
        rng=np.random.default_rng(531203)
        shape=sum(a*np.exp(-b*w*w/2)*np.cos(k@d) for a,b,d in zip(rng.uniform(.2,.8,4),rng.uniform(.6,1.4,4),rng.uniform(-.5,.5,(4,2))))/2
    elif kind=='free': shape=np.zeros_like(w)
    else: raise ValueError(kind)
    J=g*w*w*shape/L
    V=np.array([v,0.]); kv=k@V; D=w*w-kv*kv; assert np.min(D)>0
    x=np.zeros(2); p=M*(V+np.array([kick,0.])); q=-J/D+0j; pi=-1j*kv*q
    co=np.cos(w*dt); si=np.sin(w*dt)
    def obs():
        j=J*np.exp(-1j*(k@x))
        H=(p@p)/(2*M)+.5*np.sum(abs(pi)**2+w*w*abs(q)**2)+np.real(np.vdot(q,j))
        P=p+np.sum(k*np.imag(pi.conj()*q)[:,None],axis=0)
        residual=abs(p-M*V)**2
        Q=np.sum(residual)/(2*M)+.5*np.sum(abs(pi+1j*kv*q)**2+D*abs(q+j/D)**2)
        field=.5*np.sum(abs(pi)**2+w*w*abs(q)**2)
        return H,P,Q,field
    def coupling(h):
        nonlocal p,pi
        j=J*np.exp(-1j*(k@x)); p-=h*np.sum(k*np.imag(q.conj()*j)[:,None],axis=0); pi-=h*j
    H0,P0,Q0,E0=obs(); errs=np.zeros(3); vmax=0; vmin=1e9
    for i in range(round(T/dt)):
        coupling(dt/2); x+=dt*p/M
        q,pi=co*q+si*pi/w,co*pi-w*si*q
        coupling(dt/2)
        if i%10==0 or i==round(T/dt)-1:
            H,P,Q,E=obs(); errs=np.maximum(errs,[abs(H-H0),np.linalg.norm(P-P0),abs(Q-Q0)])
            vmax=max(vmax,np.linalg.norm(p/M-V));vmin=min(vmin,p[0]/M)
    H,P,Q,E=obs()
    assert errs[1]<1e-10
    assert errs[0]<2e-4 and errs[2]<2e-4
    assert vmax<=abs(kick)+np.sqrt(2*errs[2]/M)+1e-12
    return [*errs,vmax,vmin,p[0]/M,E-E0,Q0]

for kind in ['gaussian','power','random','free']:
    for v,kick in [(0.3,0.),(.3,.3),(.8,.5)]:
        a=run(32,41,.01,v,kick,kind); b=run(32,41,.005,v,kick,kind)
        print(kind,v,kick,a,b,flush=True)
for L,N in [(48,61),(64,81)]:
    print('aperture',L,run(L,N,.005,.8,.5,'gaussian'),flush=True)

from scipy.integrate import quad
A=1/(2*np.pi)
for v in [0,.3,.8,.95,.99,.999]:
    B=quad(lambda t:1/(1-v*v*np.cos(t)**2),0,2*np.pi,epsabs=1e-10)[0]/(2*np.pi)*A
    P=quad(lambda t:2*v*np.cos(t)**2/(1-v*v*np.cos(t)**2)**2,0,2*np.pi,epsabs=1e-9)[0]/(2*np.pi)*A+v
    print(v,B,P,abs(B/(A/np.sqrt(1-v*v))-1),abs(P/(v+A*v/(1-v*v)**1.5)-1) if v else 0)
~~~

Physical discriminator: independently measure wave speed, bare particle mass and radial coupling form factor; prepare a steady translating dressed object and small calibrated impulse. Measure both particle velocity and wave momentum. Test invariant velocity ball and dressed momentum versus independently prepared subsonic velocities. In a finite medium near sound speed the continuum singularity is rounded by finite aperture and losses, which need separate tests. No material realization, lab validation, independent audit, novelty priority or spontaneous arithmetic observable established. No primes or logarithmic spectrum emerged; this is a standard class of wave-particle mechanisms with a specific solvable radial angular integral. Do not treat as discovery of RH physics. No old files, gates, queues, workflows, board or schedules edited.

Manager handoff: audit sign in field momentum, completed square, plane nonintegrability at characteristic set, and distinction between finite-time field uptake and radiation. This closes PG52's move to autonomous recoil only in a surrogate mobile-source model; not the native topological field. Next: retire single-source acoustic cone as an arithmetic selector and investigate multiple autonomous dressed carriers with independently calibrated source interactions only if a new integer-valued physical observable can be derived without labels, otherwise change mechanism. Keep distinct from scattering/SC/URT lanes. P1/G1 open.
