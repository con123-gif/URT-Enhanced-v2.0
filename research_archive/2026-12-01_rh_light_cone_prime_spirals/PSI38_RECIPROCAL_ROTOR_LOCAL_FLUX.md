# PSI38 — 2026-12-03 — reciprocal wave/rotor angular-current ledger and exact torque-blind preparation

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for identities and invariant family, numerical evidence local only. P1/G1 OPEN. No RH-specific law or prime selection. No notification recommended. Manager handoff below.

Preflight: read AGENTS.md, docs/CONTINUITY_PROTOCOL.md, manager BOARD.md including latest M44 assignment (many-channel escape/return with actual local energy flux, not compact modes or saddle asymptotics), PSI37 note at commit 1638bd634b7648845ad025711771f5315f04dd22. PSI37 carries two-mode memory along paths but no mechanical backreaction; PSI36 and PSI35 are summarized there. This experiment extends to actual reciprocal storage of angular momentum across successive times. Three leads, two degenerate output channels, no prime/golden inputs except a deliberately prepared golden control. Older complete conversation and all auxiliary peer files not exhaustively recovered. Optical torque/current exchange is established physics, e.g. He, Li and Li, Science Advances 2 e1600485 (2016), https://pmc.ncbi.nlm.nih.gov/articles/PMC5017824/ ; model is a simplified canonical analogue, not a quantitative Maxwell device or priority claim. No old archive or manager board edits.

## Hamiltonian and local measurements

Finite open-ended tight-binding chains indexed n=0,...,N-1: input a, paired outputs b=(b1,b2), common hub h, physical rotor angle q and momentum P. With real hoppings J_{j,n}, output hoppings equal between branches at each n, and g real, define
H = P²/(2I) - 2 Re[sum_{j,n} J_{j,n} u_{j,n}* u_{j,n+1} + g h* (a0+cos(q)b10+sin(q)b20)].
Wave equation i du/dt=partial H/partial u*, and qdot=P/I, Pdot=2g Re[h* (-sin(q)b10+cos(q)b20)]. Hub uses same wave equation. Units: choose action unit A0, hopping energy unit E0=A0/t0, dimensionless amplitudes u with physical action A0 sum |u|², P in A0, I in A0*t0, J,g in 1/t0 and time in t0. Physical energy E0 H; add carrier energy A0 omega_c sum |u|² (omega_c in physical inverse time) if interpreting envelope action; its conservation is independent. In dimensionless equations E0 factors suppressed. H autonomous; total action A=|h|²+sum |u|² is conserved by global wave phase; H conserved by canonical equations. Action current measured here, not frequency-resolved energy current; rotor kinetic energy and total Hamiltonian separately recorded. Local energy transport beyond this action ledger remains to be measured; no claim of a Maxwell energy flux.

Joint q -> q+theta, b_n -> R(theta)b_n symmetry gives conserved P+Q, Q=sum b_n† sigma_y b_n=2 Im sum b1n* b2n. Direct derivation: paired lead hoppings cancel in dQ/dt, and junction gives -2g Re[h* (-sin(q)b10+cos(q)b20)] = -Pdot. Local signed angular action current jQ_n=2 J_{b,n} Im(b_n† sigma_y b_{n+1}); outgoing ordinary action current j_{j,n}=2J_{j,n} Im(u_jn* u_j,n+1). Interior continuity is rho_dot=j_{n-1}-j_n; hence time-integrated current across cut n=m-1 equals change of corresponding far-region charge for finite open ends. These are signed interference terms, not random-phase approximations.

Immediate all-time consequence |P-P_initial|<=A when initial paired output field is zero, since |Q|<=sum ||b_n||²<=A. If P_initial>A, the rotor never stops, even when all wave action is exchanged and even with reflected pulses (within this isolated model). No universal mechanical locking from reciprocal conservation.

## Two exact blind families, different reasons

(1) At P_initial=0 and b empty, for arbitrary q_initial, solution b_n=e(q_initial) c_n, e=(cos q,sin q). The orthogonal component never gets a source because lead dispersions match; rotor torque vanishes, q remains constant by uniqueness. The split of any transmitted action is cos²(q_initial):sin²(q_initial), for any incident envelope, not only a monochromatic one. Equal or golden split is therefore prepared rather than selected; arbitrary ratio is compatible with fully reciprocal Hamiltonian dynamics. No fixed points are claimed attracting.

(2) Stronger torque-blind preparation: with all onsite terms zero (or a common carrier removed), real bipartite hopping, initial hub imaginary, and lead even sites real / odd sites purely imaginary, this real subspace is invariant for *any* real time dependence q(t). Every derivative has the same respective real/imaginary character because hopping connects opposite classes and multiplies by i. In particular an incident envelope f(n) exp(-i pi n/2) with real f, and empty hub/outputs, belongs to it. h* b_j0 is purely imaginary and b1n* b2n real at each site. Thus Pdot=0, Q=0 exactly, q=q_initial+P_initial t/I even while wave amplitudes redistribute. This holds for arbitrary real bond profiles, including unequal output profiles for the blind-subspace claim; the angular Noether law separately requires paired identical profiles. The preparation is an exact quadrature/chiral symmetry, not a generic property of band-centre packets with complex envelopes. Detuning carrier wavenumber breaks it and permits either sign of reciprocal angular transfer. No dimensionless frequency selected by primes. A golden ratio at rest can be produced by choosing q=arccos sqrt(1/phi), not a dynamical prediction.

## Executed tests (local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1)

Initial exploratory ten configurations at two tolerances revealed torque-blind behavior. Added four detuning and matched nonuniform bond tests; final 14 configurations at two tolerances, 28 full trajectories, 193 sampled states each, N=112 sites per lead, cut at m=12, T=48. Integrated three signed currents in the ODE alongside state; checked against direct far-region action and Q. All assertions passed. Max absolute residual across action, H and P+Q in fine runs 8.992318001332933e-11, max integrated-current discrepancy 1.6059042984295502e-11, max terminal-site amplitude over sampled times 1.136474663817307e-7. Coarse max ledger residual 8.217958868961261e-9; tolerance refinement checked all reported splits/P/Q within 2e-6. Final covariance test rotating initial q by .61: max field/angle/momentum discrepancy 1.1167906877052047e-12. No extrapolation to infinite lead claimed. No failed numerical assertions; an unused exploratory random-code branch was removed before final run, replaced by deterministic matched disorder control.

Selected fine results (split means fraction in output 1 among both outputs, not fraction of launch; transmitted action is total action currently in both outputs; values at T):
- P0=0, q=.2 flat: split .9605304970, transmitted .9999999993, P~0.
- P0=0, q=.8 power profile, k=-1.1: split .4854002388, transmitted .9999847341.
- P0=0, golden preparation: split .6180339887, transmitted .9999999993.
- P0=0, q=.45 matched disorder, initial action .7: split .8108049841, transmitted .6106904867.
- P0=.2, q=.3, I=2, flat band-centre quadrature: split .07063271058, P=.2, Q~4.08e-18, transmitted .9999995714.
- same with q shifted .61: split .1727645070, P=.2, transmitted .9999995714. Rotation covariance of full complex fields, not just norm.
- same with P0=-.2: split .5227497866, P=-.2.
- P0=1.3: split .4836101238, P=1.3, transmitted .9991381712.
- k=-pi/2+.25, otherwise q=.3,P0=.2,I=2,flat: split .06174872527, P=.18649424315, Q=.01350575685.
- k=-pi/2-.25: split .06156512503, P=.21449075486, Q=-.01449075486. Similar output intensities conceal opposite signed internal current/torque.
- power profile q=.7,P0=.2,I=3,g=.9,k=-1.1,A=.7: P=.18703898345,Q=.01296101655, split .02415395995, transmitted .6878306164.
- matched disorder same parameters but k=-1.3: P=.20466154657,Q=-.00466154657, split .04887033751, transmitted .6692247638.
- power and disorder with band-centre real envelope: P=.2,Q<2e-18, splits .03682344761,.04949303488. Prepared quadrature predicts no torque despite differing transport.

## Reproduction (final executed code)

~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=112; m=12; T=48.
phi=(1+np.sqrt(5))/2
# Each state: hub, three leads, angle, momentum, three integrated fluxes (complex container).
def run(q0,P0,I,g,kind,k,amp,tol):
    x=np.arange(N); J=np.ones((3,N-1))
    if kind=='power': J[1:]= (1+x[:-1]/20)**(-.2)
    if kind=='disorder': J[1:]=np.random.default_rng(381203).uniform(.9,1.1,N-1)
    y=np.zeros(1+3*N+5,dtype=complex)
    a=np.exp(-((x-20)/5)**2/2+1j*k*x); y[1:N+1]=a/np.linalg.norm(a)*np.sqrt(amp)
    y[-5:-3]=[q0,P0]
    def get(y):return y[0],y[1:1+3*N].reshape(3,N),y[-5].real,y[-4].real
    def rhs(t,y):
        h,b,q,P=get(y); c=np.cos(q); s=np.sin(q); v=np.array([1,c,s]); d=np.zeros_like(y); db=d[1:1+3*N].reshape(3,N)
        db[:,:-1]+=1j*J*b[:,1:]; db[:,1:]+=1j*J*b[:,:-1]; db[:,0]+=1j*g*v*h
        d[0]=1j*g*np.dot(v,b[:,0]);d[-5]=P/I;d[-4]=2*g*np.real(h.conjugate()*(-s*b[1,0]+c*b[2,0]))
        l=b[1:,m-1]; r=b[1:,m];d[-3:-1]=2*J[1:,m-1]*np.imag(l.conjugate()*r)
        d[-1]=2*J[1,m-1]*np.imag(np.vdot(l,[-1j*r[1],1j*r[0]]))
        return d
    def ledger(y):
        h,b,q,P=get(y); v=np.array([1,np.cos(q),np.sin(q)])
        norm=abs(h)**2+np.sum(abs(b)**2); Q=2*np.imag(np.vdot(b[1],b[2])); E=P*P/(2*I)-2*np.real(np.sum(J*b[:,:-1].conjugate()*b[:,1:])+g*h.conjugate()*np.dot(v,b[:,0]))
        Qfar=2*np.imag(np.vdot(b[1,m:],b[2,m:])); far=np.sum(abs(b[1:,m:])**2,axis=1)
        return np.array([norm,E,P+Q]), np.r_[far,Qfar]-y[-3:].real
    sol=solve_ivp(rhs,(0,T),y,rtol=tol,atol=tol*.02,method='DOP853',t_eval=np.linspace(0,T,193));assert sol.success
    base,_=ledger(y); err=max(np.max(abs(ledger(z)[0]-base)) for z in sol.y.T); flux=max(np.max(abs(ledger(z)[1])) for z in sol.y.T)
    assert err<1e-7 and flux<1e-7,(err,flux)
    h,b,q,P=get(sol.y[:,-1]); Q=2*np.imag(np.vdot(b[1],b[2])); B=np.sum(abs(b[1:])**2,axis=1); split=B[0]/sum(B); boundary=max(np.max(abs(z[1:1+3*N].reshape(3,N)[:,-1])) for z in sol.y.T)
    assert boundary<1e-5,boundary
    assert np.min(sol.y[-4].real)>=P0-amp-1e-7 and np.max(sol.y[-4].real)<=P0+amp+1e-7
    if P0==0: assert abs(split-np.cos(q0)**2)<1e-8 and np.max(abs(sol.y[-4]))<1e-8 and abs(q-q0)<1e-8
    if abs(k+np.pi/2)<1e-12: assert np.max(abs(sol.y[-4].real-P0))<1e-8 and abs(Q)<1e-8 and abs(q-q0-P0*T/I)<1e-8
    print(kind,'q0/P0/I/g/k/A',q0,P0,I,g,k,amp,'split/P/Q',split,P,Q,'trans',sum(B),'err/flux/boundary',err,flux,boundary,flush=True)
    return sol.y[:,-1],np.array([err,flux,boundary]),split,P,Q
if __name__=='__main__':
    cases=[(.2,0,2,1,'flat',-np.pi/2,1),(.8,0,2,1,'power',-1.1,1),(np.arccos(np.sqrt(1/phi)),0,2,1,'flat',-np.pi/2,1),(.45,0,3,.85,'disorder',-1.3,.7),(.3,.2,2,1,'flat',-np.pi/2,1),(.3+.61,.2,2,1,'flat',-np.pi/2,1),(.3,-.2,2,1,'flat',-np.pi/2,1),(.3,1.3,2,1,'flat',-np.pi/2,1),(.7,.2,3,.9,'power',-1.1,.7),(.7,.2,3,.9,'disorder',-1.3,.7),(.3,.2,2,1,'flat',-np.pi/2+.25,1),(.3,.2,2,1,'flat',-np.pi/2-.25,1),(.7,.2,3,.9,'power',-np.pi/2,.7),(.7,.2,3,.9,'disorder',-np.pi/2,.7)]
    results=[]
    for row in cases:
        a=run(*row,2e-9); b=run(*row,2e-11);assert np.max(abs(np.array(a[2:])-np.array(b[2:])))<2e-6;results.append(b)
    a,b=results[4][0],results[5][0];R=np.array([[np.cos(.61),-np.sin(.61)],[np.sin(.61),np.cos(.61)]]);B=lambda z:z[1:1+3*N].reshape(3,N)
    e=max(np.max(abs(R@B(a)[1:]-B(b)[1:])),abs(a[-4]-b[-4]),abs(a[-5]+.61-b[-5]));assert e<1e-8
    print('covariance',e,'max errors',np.max([r[1] for r in results],axis=0))
~~~

## Manager handoff / limits / next

Audit direct Noether sign and quadrature invariance first. Physical prediction: calibrate hopping, rotor inertia, actual output complex field and launch carrier independently; compare real-envelope band-centre pulse to equally detuned pulses, measuring rotor impulse and signed cross-polarization current rather than output power alone. Matched disorder and generic power-profile controls separate symmetry from geometric selection. Ideal coupled-mode Hamiltonian, no real device tested; exact degenerate output pair and no onsite detuning are model assumptions. Current is action/angular action, not direct local energy measurement; actual energy-resolved spectral receiver, rotor damping, nonlinear dispersion, repeated independent injections with a reservoir ledger, and arbitrary many channels remain open. This rejects universal angular locking for this family but is not broad falsification of RH-as-physics. No novelty claim or independent audit. Retire further static splitter/rotor parameter sweeps; next derive and measure local Hamiltonian energy current in an autonomous multi-channel junction with dispersive nondegenerate branches and distinguish it from action current (avoid manager compact modes, scattering frozen rotor/separatrix and repeated saddle asymptotics). No changes to old evidence, CI, gates, schedules or manager-owned board.
