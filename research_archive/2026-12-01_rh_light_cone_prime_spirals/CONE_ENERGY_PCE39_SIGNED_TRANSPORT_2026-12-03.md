# PCE39 — bounded signed transport, species counterflow and magnetic torque
2026-12-03. Cone Energy lane. Preflight: root AGENTS (8db0201d), continuity and research protocol, state and research log excerpts, BOARD through P-M40, PCE38 commit 14baaa5d2af3fe329d7a08394bb7ae4cd7a5a441 (full patch), CONE_ENERGY, SCATTERING and LOG_TIME latest records. Manager's new assignment is inertia-independent rotor observable or exclusion, not a piston/gravity/separatrix study. L26 already derives local Gauss invariance and spatial energy flux for a positive metric/Josephson rotor chain; earlier Cone Energy tree gauge has phase rotors only on chords. Neither is the following finite-energy signed particle-transport comparison with independent elastic hoppings, distinguishable species and magnetic loop torque. PCE38 was static, not a dynamical current result. Full historical auxiliary records and CI summary not independently recovered this cycle. No claim of literature priority. Scoped result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

## 1. Dynamical model and exact signed transport theorem
Consider a finite simple oriented graph, q independent distinguishable fermion species with normalized occupied orbitals (or one-body orthogonal projectors per species). For each edge e=(u,v), let t_e be a real signed hopping (energy), theta_e a compact Peierls phase, P_e its conjugate angular momentum, and p_e momentum conjugate to hopping. K_e>0 is a zero-rest elastic stiffness, M_e>0 the hopping-coordinate mass, I_e>0 the phase inertia. Hamiltonian
 H = sum_a Tr(h R_a) + sum_e [P_e²/(2 I_e) + p_e²/(2 M_e) + K_e t_e²/2] + V(theta),
 h_uv = -t_e exp(i theta_e), h_vu=conjugate(h_uv), diagonal zero.
 V>=0 is a gauge-invariant loop potential, or zero. This is a mixed quantum matter/classical link Hamiltonian in temporal gauge, not a derivation of full quantum electromagnetism. No arithmetic input, external torque, drive or dissipation.
 For a pure occupied orbital psi define z_a,e=conj(psi_a,u) exp(i theta_e) psi_a,v; for many occupied orbitals sum these coherences per species. With physical time tau and hbar, define outgoing particle current J_a,e=(2t_e/hbar) Im z_a,e. The Schrödinger equations and Hamilton equations give
 dot n = -B J,   dot P_e = -hbar J_e - partial_e V,   dot theta_e=P_e/I_e,
 dot p_e=2 Re(sum_a z_a,e)-K_e t_e, dot t_e=p_e/M_e,
where J=sum_a J_a, B is vertex-edge incidence (source +1, sink -1), and n is summed number density. For gauge-invariant V, B grad V=0 by invariance under theta -> theta+B^T chi, hence n-BP/hbar is conserved exactly. This matches the form (not the matter dynamics) of L26's Gauss law. Energy and orbital Gram matrices conserved by Hamiltonian reciprocity and Hermiticity.

For any projector 0<=R<=I, off-diagonal |R_uv|<=1/2 since 2R-I has operator norm <=1. Thus sum_a Tr(h R_a) >= -q sum_e |t_e|. Completing squares yields
 H + C >= sum_e P_e²/(2 I_e),  C=sum_e q²/(2 K_e).
No bipartite assumption; arbitrary occupations and finite graph. On bipartite graphs with exactly one particle per species an alternative sharper C=q²/(2 K_min) follows from ground matter energy >= -q s_max(Bhop) >= -q (sum_e t_e²)^(1/2), using rectangular hopping matrix Bhop and its Frobenius norm, then completing the scalar square. This improvement is independent of graph size if K_min bounded below. These are conservative upper bounds, not fits or exact energies in every configuration. Set E_ex=H+C>=0. Integrating the exact torque equation gives
 hbar int_0^T J_e d tau + int_0^T partial_e V d tau = P_e(0)-P_e(T),
 |hbar int J_e + int partial_e V| <= 2 sqrt(2 I_e E_ex).
 Consequently if V=0, every edge's long-time mean TOTAL signed current vanishes for every finite I_e and every finite-energy initial state, without ergodicity, linearization, or ground-state preparation. The limit is inertia-independent; the finite-window bound is not. Order of limits matters: frozen gauge phase (not dynamical finite inertia) need not obey this restriction. For an arbitrary differentiable real receiver window f on [0,T], integration by parts bounds |hbar int f J_e| by sqrt(2 I_e E_ex)(|f(0)|+|f(T)|+int |f'|), V=0. Thus a normalized slowly varying detector f(t)=g(t/T)/T has response O(1/T) with explicitly controlled constant, not merely cancellation at one sampling time. It is a low-frequency signed-response exclusion, NOT a statement of vanishing RMS current, total energy current, zero spectral weight at nonzero frequencies, exponential echo decay, or the Riemann critical line.
 
## 2. Physical controls that distinguish which current cancels
Take ring N>=5, equal K, common phases zero, V=0, two independent one-particle species in Bloch states exp(±ikj)/sqrt(N), k=2pi/N. Prepare signed hopping t0=4 cos(k)/(N K) on every edge and all link momenta zero. Each wave is an exact eigenstate up to its global evolving phase; summed torque is zero, elastic force also zero by t0 choice. Individual stationary currents ±2t0 sin(k)/(N hbar) are nonzero, while TOTAL current identically zero. This counterexample shows the bounded common field momentum cannot constrain independently conserved species currents separately. At fixed phase with only one species, t0=2 cos(k)/(N K) similarly sustains stationary current when phase is frozen externally; it is not an autonomous free phase solution.

For a magnetic restoring control on a single cycle, V=kappa(1-cos F), F=sum_e theta_e, kappa>0. Each edge torque has additional kappa sin F. With one species and uniform phase F/N, stationary signed hopping t0=2 cos(k+F/N)/(N K), zero momenta, wave exp(ikj)/sqrt(N), force balance is
 4 cos(k+F/N) sin(k+F/N)/(N² K) + kappa sin F = 0.
 For k=2pi/N and N>=5 the first term is positive at F=0 and nonnegative on [-pi/2,0]. If kappa>2/(N² K), the total is negative at -pi/2 and positive at 0, so a root exists strictly between them, t0 positive and J nonzero. The field can support a stationary nonzero total matter current by magnetic torque; no imposed flux or external drive. This is an exact stationary construction, not a proof of stability, accessibility, or ground-state selection. Gauss remains conserved because B applied to the cycle vector is zero. The sufficient condition deliberately does not optimize the threshold. In a general graph with V loop-dependent, any cut sum annihilates magnetic torque and obeys bounded net transfer, while circulating current may persist. Local ring potential here is a one-loop circuit energy, not a local higher-dimensional field continuum.

Physical discriminator: independently calibrate K,I, hopping and matter populations; resolve individual species particle currents and summed current plus the conjugate field momentum over successively longer detector windows, with and without magnetic loop energy. The zero-rest free phase model forbids a steady summed dc current while allowing exact counterflow; the magnetic model predicts independently measurable compensating torque hbar J=-kappa sin F. A finite-inertia, isolated free-phase apparatus with sustained nonzero mean net current, bounded calibrated P and no missing torque would falsify this Hamiltonian class. A nonzero individual current alone would not. An imposed static gauge phase is a separate control. Finite quantum link dynamics, noise, topology of actual field, reservoir/background currents, thermal and laboratory stability remain untested. The identities are gauge conservation/energy budget effects, not unique to primes. No physical RH-specific law obtained.

## 3. Executed local certificate
Python NumPy/SciPy, DOP853, single BLAS thread. 18 nonstationary two-species trajectories (N=6,10; uniform, generic power-law K_j=sqrt(j), randomized K; I=.3,1,3; T=60); six stationary controls (N=6,10,14, free opposite-current and magnetic single-current, T=30). Initial states, masses, coupling ranges and seed independently investigator-selected without fitting. Sampled currents integrated by composite Simpson independent of integrator state. All assertions passed. Maximum sampled relative energy drift 1.33578335e-9; maximum Gauss residual 6.00129946e-10; max orbital norm drift 9.15991949e-10; max integrated torque residual 1.25934376e-7. Largest final absolute net mean in free nonstationary cases .011198977956523474, largest fraction of conservative theoretical finite-window bound .06094543108215582. Not a convergence-rate fit; the asymptotic result is analytic. Magnetic stationary (N, F, J, max P excursion):
 (6,-.12334663119572004,.049213638021919685,2.91390707036627e-12)
 (10,-.047421919505864815,.018961658985991524,1.2458807319765652e-13)
 (14,-.019900695456570396,.007959752764682389,1.786919726711691e-13).
 Counterflow currents matched analytical prediction within asserted 1e-8 for every edge/species; summed currents and momentum excursions below 1e-8. No failures reported. Finite numerical checks do not certify stability or arbitrary initial data; no independent audit, CI or laboratory replay.

### Reproduction (executed code)
~~~python
import numpy as np
from scipy.integrate import solve_ivp, cumulative_simpson
from scipy.optimize import brentq
rng=np.random.default_rng(391203)
# units hbar=1; q distinguishable species with one orbital each; ring
def simulate(N,q,K,I,kappa,y0,T):
    M=1.3
    def unpack(y):
        psi=y[:q*N].reshape(q,N)
        A,P,t,p=y[q*N:].real.reshape(4,N)
        z=psi.conj()*np.exp(1j*A)*np.roll(psi,-1,axis=1)
        J=2*t*z.imag
        return psi,A,P,t,p,z,J
    def rhs(_,y):
        psi,A,P,t,p,z,J=unpack(y)
        u=t*np.exp(1j*A)
        Hpsi=-u*np.roll(psi,-1,axis=1)-np.roll(u.conj(),1)*np.roll(psi,1,axis=1)
        return np.r_[(-1j*Hpsi).ravel(),P/I,-J.sum(axis=0)-kappa*np.sin(A.sum()),p/M,2*z.real.sum(axis=0)-K*t]
    def diag(y):
        psi,A,P,t,p,z,J=unpack(y)
        E=-2*np.dot(t,z.real.sum(axis=0)) + np.sum(P**2/(2*I)+p**2/(2*M)+K*t*t/2)+kappa*(1-np.cos(A.sum()))
        n=np.sum(abs(psi)**2,axis=0)
        return E,n-P+np.roll(P,1),J,P,A.sum(),np.sum(abs(psi)**2,axis=1)
    times=np.linspace(0,T,int(T*100)+1)
    sol=solve_ivp(rhs,(0,T),y0,t_eval=times,rtol=2e-10,atol=2e-12,method='DOP853');assert sol.success
    E,G,J,P,F,norm=map(np.array,zip(*(diag(y) for y in sol.y.T)))
    integ=cumulative_simpson(J,x=times,axis=0,initial=0)
    fluxint=cumulative_simpson(kappa*np.sin(F),x=times,initial=0)
    net=integ.sum(axis=1)
    resid=np.max(abs(net+P-P[0]+fluxint[:,None]))
    excess=E[0]+np.sum(q*q/(2*K));bound=2*np.sqrt(2*I*excess)
    assert excess>=0
    assert np.max(abs(net+fluxint[:,None])-bound)<1e-6
    drift=np.max(abs(E-E[0]))/max(1,abs(E[0]));gauss=np.max(abs(G-G[0]));nd=np.max(abs(norm-norm[0]));assert drift<2e-8 and gauss<2e-8 and nd<2e-8 and resid<2e-5
    return np.array([drift,gauss,nd,resid]),np.max(abs(net[-1]/T)),np.max(bound/T),integ[-1]/T,np.max(abs(P-P[0]))
errs=[]; rows=[]
for N in [6,10]:
 for kind in ['uniform','power','random']:
  q=2;K={'uniform':np.ones(N),'power':np.arange(1,N+1.)**.5,'random':rng.uniform(.65,1.5,N)}[kind]
  psi=rng.normal(size=(q,N))+1j*rng.normal(size=(q,N));psi/=np.linalg.norm(psi,axis=1)[:,None]
  A=rng.uniform(-.3,.3,N);P=rng.uniform(-.3,.3,N);t=rng.uniform(.1,.8,N);p=rng.uniform(-.2,.2,N)
  y0=np.r_[psi.ravel(),A,P,t,p]
  for I in [.3,1.,3.]:
   e,a,b,_,_=simulate(N,q,K,I,0.,y0,60.);errs.append(e);rows.append((N,kind,I,a,b))
print('nonstationary',len(rows),'max errors',np.max(errs,axis=0));print('max observed net mean',max(r[3] for r in rows),'max ratio to bound',max(r[3]/r[4] for r in rows));print(rows)
stat=[]
for N in [6,10,14]:
 k=2*np.pi/N;j=np.arange(N);K=np.ones(N);I=1.
 psi=np.exp(1j*np.array([k,-k])[:,None]*j)/np.sqrt(N);t0=4*np.cos(k)/N
 y0=np.r_[psi.ravel(),np.zeros(2*N),np.full(N,t0),np.zeros(N)]
 e,a,b,ind,dp=simulate(N,2,K,I,0.,y0,30.);errs.append(e)
 pred=2*t0*np.sin(k)/N;assert np.max(abs(ind-np.array([[pred],[-pred]])))<1e-8 and a<1e-8 and dp<1e-8
 kap=.4
 fn=lambda F: 4*np.cos(k+F/N)*np.sin(k+F/N)/N**2+kap*np.sin(F)
 F=brentq(fn,-np.pi/2,0);t0=2*np.cos(k+F/N)/N;pred=2*t0*np.sin(k+F/N)/N
 y0=np.r_[psi[0],np.full(N,F/N),np.zeros(N),np.full(N,t0),np.zeros(N)]
 e,a,b,ind,dp=simulate(N,1,K,I,kap,y0,30.);errs.append(e);assert abs(a-pred)<1e-8 and dp<1e-8
 stat.append((N,F,pred,dp))
print('magnetic stationary',stat);print('all max errors',np.max(errs,axis=0))
~~~

RESUME HERE: manager handoff: exact inertia-independent long-time signed-current exclusion for free phase rotors, constructive counterflow and magnetic circulation exceptions, finite-window energy bound. Not a novel fundamental physical discovery; no routine notification. Next distinct question, subject to overlap check: whether the magnetic circulation branch is stable under fully adaptive hopping and local field perturbations rather than imposed translational symmetry; test via full constrained Hessian and autonomous dynamics, not another static stiffness scan. No old records, protected workflows, gates, board, or schedules changed.
