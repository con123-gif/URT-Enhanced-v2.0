# PS57 — 2026-12-04 — capture energy/charge budget and unprepared boundary launches

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact charge budget, invariant real subspace and finite numerical energy ledgers; asymptotic capture OPEN, P1/G1 OPEN. Manager independent audit requested. Preflight AGENTS.md a45bff80, continuity protocol 61459cfd, BOARD.md 8b45ce7b through M63, SCATTERING.md 9a87e999, PS54 37544ac5, PS55 1fbf6f69, PS56 f1c03bd9 (commit 5334afa56a61188b1d812987ad45cba8295f49bf). Continue specifically PS56's open launch experiment, not M63's acoustic clock. Full historical conversation and unrelated Cathedral ledgers/CI not exhaustively recovered. No old files, gates, workflows or schedules changed.

## Exact necessary capture budget

Retain PS54's positive unit-mass Hamiltonian, two complex chains with onsite angular frequencies w_j>0, positive springs, and mediator q with potential Omega^2 |q+g conj(a)b/Omega^2|^2/2. Charges C1=L1-Lq,C2=L2+Lq, L=Im sum conj(u)u_dot. The elementary inequality .5(|v|^2+w_j^2|u|^2)>=w_j |Im conj(u)v| follows by completing a square or AM-GM. For any cut after R sites, put the mediator and the first R sites of both chains, including only internal springs, into E_R,C_R. The remaining energy includes the positive crossing bond. Therefore exactly, at every time,

E_total >= E_R + w1 |C1_total-C1_R| + w2 |C2_total-C2_R|.

No assumption of ballistic escape or a frequency expansion is needed. For a putative solution converging locally in phase space to a particular square-summable relative equilibrium (up to its phases), take time to infinity first at fixed R, then R to infinity. E_R,C_R of that equilibrium converge to E_b,C_b. Thus a necessary, not sufficient, condition for asymptotic capture is

E_initial >= E_b + w1 |C1_initial-C1_b| + w2 |C2_initial-C2_b|.

The inequality does not assume the radiation is at the band edge, or that convergence actually occurs. It is invariant under either phase symmetry, and has energy units (charge is angular momentum in physical units). For the PS54 positive-frequency double-lower-edge family, with fixed positive detuning ratio and delta tending to w2-w1 strictly between -Omega and Omega and nonzero, mediator and surface energies and Lq vanish; E_b tends to E_edge and w1 C1_b+w2 C2_b tends to E_edge (both individual charges positive near the limit). Consequently a zero-total-charge launch approaching that particular double-edge family requires asymptotically at least 2 E_edge, not E_edge. The infimum of this limiting necessary budget over fixed positive ratios is twice PS54's asymptotic minimum: 29.228357377724806 in the chosen units. This is NOT a global threshold for finite-detuning localized states or other motions; there is no implication of sufficient capture above it. The charge compensation is carried by the exterior, not a violation of conservation.

Stronger but preparation-specific obstruction: if all complex positions and velocities are initially real, the real subspace is invariant by uniqueness (all coefficients real and the conjugation-equivariant vector field maps real data to real data). Every local charge remains zero, not merely total charge. Such a trajectory cannot converge in local phase space, even modulo the constant phase symmetries, to the PS54 rotating state with nonzero A,B and omega_j>0: Im conj(u_j(0))v_j(0) of that target is strictly positive at all phases. This is an exact obstruction for the real preparation, at any energy, not for general complex data with zero total charges. It does not rule out other real breathers. For the infinite lattice, local well-posedness on the energy Hilbert space follows from bounded linear nearest-neighbor operator (bounded bonds here) and locally Lipschitz finite-coordinate polynomial nonlinearity; the coercive positive Hamiltonian bounds u,v,p and q (the square and bounded boundary amplitudes bound q), giving global continuation. Finite-chain uniqueness is elementary.

Flux discriminator: dE_R/dt = sum_j Re conj(v_(j,R-1)) b_(j,R-1)(u_(j,R)-u_(j,R-1)), dC_j,R/dt = Im conj(u_(j,R-1)) b_(j,R-1)(u_(j,R)-u_(j,R-1)). Internal wave-mediator transfer cancels in these local ledgers. Outward flux is the negative of these expressions. E_R includes mediator interaction and all internal bonds; assigning the crossing bond elsewhere changes instantaneous flux by its derivative. The exact charge budget above is compatible with any cut; no fitted input frequencies or zeta amplitudes.

## Executed numerical experiment

Local Python NumPy/SciPy. Same w=(2,3), k=(3,4), Omega=1.5,g=2 and 12-bond power/random controls as PS54-56. Launch equal real displacements A at the first site of each chain, no initial mediator displacement/velocity, no tail. Velocities are either real w_j A (all-real invariant preparation), or i w_j A (nonzero charges); this is a choice of initial data, NOT a drive or a prescribed bound frequency. Solve scalar quadratic for A at E=10 or 35, using measured model spring parameters only. Finite chains N=384, free far end, t=0..100, DOP853 rtol 2e-9 atol 2e-11 max step .2. Exact cut fluxes integrated alongside state, cuts 12,32,64. 24 factorial runs (3 profiles x 2 energies x 2 launch phases x coupled/uncoupled), 6 repeated/refined runs (N=512, tighter tolerance for each high-energy rotating coupled launch), 12 further controls exactly matching initial energy AND both phase charges with g=0 (match displacements and imaginary velocity, compensate removed quartic energy with real velocity). Total 42 integrations, all success and programmed assertions passed. Matching changes initial real velocity; cannot simultaneously keep all fields identical when coupling energy changes. Initial charges differ in the first unmatched g=0 controls, so matched controls are preferred for causal comparison.

Late-time (sample average t=80..100) fraction of total energy inside first 12 sites including mediator, coupled / matched uncoupled; mediator-only fraction in coupled run:
| profile | energy | real launch | rotating launch | mediator fraction real/rot |
|---|---:|---|---|---|
| base | 10 | .075683/.049598 | .090914/.049638 | .029422/.028552 |
| base | 35 | .124795/.050413 | .175796/.050347 | .050968/.041872 |
| power | 10 | .264060/.219914 | .273361/.219954 | .027184/.025775 |
| power | 35 | .350050/.218011 | .382327/.217976 | .051488/.056704 |
| random | 10 | .141720/.104661 | .157244/.104574 | .032027/.033139 |
| random | 35 | .223291/.104191 | .267521/.103721 | .062191/.043366 |

For high-energy rotating coupled launches, late fractions at cuts (12,32,64): base (.17579576,.25413030,.46844194), power (.38232746,.46618552,.63160633), random (.26752090,.36039371,.55301953). Earlier averages t=60..80 respectively (.18605741,.29900107,.74362122), (.41524802,.52845517,.85262333), (.27786337,.41505130,.77316285). All first-12 coupled averages decreased between windows. The uncoupled power control already retains much more near energy than uniform, so finite-time retention is not evidence of nonlinear localization. In all-real launches PS54 rotating capture is impossible analytically regardless of retained energy. Nonzero mediator energy need not imply a bound wave state.

Max absolute total energy/charge drift 2.04268864e-6, max absolute local flux ledger discrepancy 1.83589810e-6, over all main runs; matched and refined runs smaller. Max sampled last-eight-site energy printed as 0 at floating precision (not proof of exact finite propagation speed); changing N and tolerance jointly changed late fractions at the three cuts by at most 3.74672652e-8 for refined cases. No infinite-time extrapolation, no local frequency extraction, no formal continuum or laboratory validation. This numerical observation does not establish capture or a generic failure of capture.

## Reproduction (unified version of the two executed scripts; matched flag branch was executed in a separate script, with identical function otherwise)

~~~python
import numpy as np
from scipy.integrate import solve_ivp
w=np.array([2.,3.]);k=np.array([3.,4.]);Om=1.5;g=2.;M=12
rand=np.random.default_rng(541204).uniform(.75,1.25,(2,M))
cut=np.array([12,32,64])
def run(name,E0,rot,G,N=384,tol=2e-9,matched=False):
    fac=np.ones((2,N-1))
    if name=='power':fac[:,:M]=(1+np.arange(M)/5)**(-.4)
    if name=='random':fac[:,:M]=rand
    b=k[:,None]*fac
    L=w@w+.5*b[:,0].sum(); Q=(g if matched else G)**2/(2*Om**2); x=2*E0/(L+np.sqrt(L*L+4*Q*E0)); A=np.sqrt(x)
    u=np.zeros((2,N),complex);v=u.copy();u[:,0]=A;v[:,0]=(1j if rot else 1)*w*A
    if matched:
        assert G==0
        if rot:v[:,0]+=np.sqrt(Q*x*x)
        else:v[:,0]*=np.sqrt(1+2*Q*x*x/(x*(w@w)))
    z=np.r_[u.ravel(),v.ravel(),0j,0j,np.zeros(9)]
    def unpack(z):return z[:2*N].reshape(2,N),z[2*N:4*N].reshape(2,N),z[4*N],z[4*N+1]
    def rhs(t,z):
        u,v,q,p=unpack(z);a,B=u[:,0];dif=np.diff(u);F=-w[:,None]**2*u;F[:,:-1]+=b*dif;F[:,1:]-=b*dif
        F[0,0]-=G*q.conjugate()*B+G**2/Om**2*abs(B)**2*a;F[1,0]-=G*q*a+G**2/Om**2*abs(a)**2*B
        tr=b[:,cut-1]*dif[:,cut-1]; ef=-np.real(np.conj(v[:,cut-1])*tr).sum(0); cf=-np.imag(np.conj(u[:,cut-1])*tr)
        return np.r_[v.ravel(),F.ravel(),p,-Om**2*q-G*a.conjugate()*B,ef,cf.ravel()]
    def obs(z):
        u,v,q,p=unpack(z); onsite=.5*(abs(v)**2+w[:,None]**2*abs(u)**2); bond=.5*b*abs(np.diff(u))**2; Ls=np.imag(np.conj(u)*v); Lq=np.imag(np.conj(q)*p); eq=.5*(abs(p)**2+Om**2*abs(q+G*np.conj(u[0,0])*u[1,0]/Om**2)**2)
        vals=[]
        for j in [*cut,N]:
            vals.append([onsite[:,:j].sum()+bond[:,:j-1].sum()+eq,Ls[0,:j].sum()-Lq,Ls[1,:j].sum()+Lq])
        return np.array(vals),eq,onsite[:,-8:].sum()+bond[:,-8:].sum(),np.array([onsite[:,:12].sum()+bond[:,:11].sum()])
    ts=np.arange(0,100.01,1.);sol=solve_ivp(rhs,(0,100),z,t_eval=ts,rtol=tol,atol=tol*.01,max_step=.2,method='DOP853');assert sol.success
    oo=[obs(a) for a in sol.y.T]; obsarr=np.array([a[0] for a in oo]); med=np.array([a[1] for a in oo]);tail=max(a[2] for a in oo); f=sol.y[-9:].real.T.reshape(-1,3,3).transpose(0,2,1)
    err=np.max(abs(obsarr[:,:3]+f-obsarr[0,:3])); drift=np.max(abs(obsarr[:,3]-obsarr[0,3])); assert abs(obsarr[0,3,0]-E0)<1e-11
    assert err<2e-5 and drift<2e-5 and tail<1e-10
    charge=obsarr[0,3,1:]; near1=obsarr[60:81,:,0].mean(0)/E0;near2=obsarr[80:101,:,0].mean(0)/E0
    print(name,E0,rot,G,N,matched,'charge',charge,'early',near1[:3],'late',near2[:3],'med',med[80:].mean()/E0,'drift',drift,'ledger',err,'tail',tail,flush=True)
    return near2[:3],med[80:].mean()/E0,drift,err,tail
if __name__=='__main__':
    out=[]
    for name in ['base','power','random']:
      for E in [10.,35.]:
       for rot in [False,True]:
        for G in [0.,g]:out.append(run(name,E,rot,G))
    for name in ['base','power','random']:
      a=run(name,35.,True,g);b=run(name,35.,True,g,N=512,tol=2e-11);print('REFINEMENT',name,np.max(abs(a[0]-b[0])),abs(a[1]-b[1]),flush=True)
      assert np.max(abs(a[0]-b[0]))<1e-6
    print('maxima',np.max(np.array([a[2:] for a in out]),axis=0),flush=True)
    for name in ['base','power','random']:
      for E in [10.,35.]:
       for rot in [False,True]:run(name,E,rot,0.,matched=True)
~~~

Physical prediction: independently calibrate both polarization gaps and the reciprocal mixer, launch linearly polarized displacement/velocity pulses and compare rotating pulses of matched energy; to form a near-double-edge positive-frequency rotating state from a balanced zero-charge launch requires oppositely signed exterior polarization and the doubled limiting energy budget. Measure energy and both polarization charges inside increasingly distant detector cuts; compare no mixer, power-law and randomized spring prefixes. Real launches cannot break conjugation symmetry in the noiseless exact model, but experimental perturbations, damping, complex forcing and finite reflection can break these assumptions. The elastic lattice, selected for continuity, is not a native hyperbolic continuum; no prime-log frequencies, critical line or arithmetic signatures demonstrated. No external novelty claim. No CI replay. No broad discovery or decisive falsification; no notification.

RESUME HERE: distinguish finite near-energy storage from exact embedded nonradiating dynamics. The isolated mediator has a linear frequency below the two wave gaps, but boundary product mixing can drive sidebands. Derive sideband radiation selection and identify any exact invariant one-channel dark family, then test instability under tiny orthogonal channel seeds versus ordinary uncoupled and generic material controls. Do not mistake an invariant decoupled oscillator for arithmetic generation. Manager audit requested via this owned note.
