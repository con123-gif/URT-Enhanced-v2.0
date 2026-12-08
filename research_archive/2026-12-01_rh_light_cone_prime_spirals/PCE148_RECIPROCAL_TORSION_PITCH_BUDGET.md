# PCE148 — reciprocal torsion and the finite logarithmic pitch budget
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact identities and local executed numerical certificate. P1/G1 OPEN. Manager audit requested; not a notification-level discovery.

Preflight: root AGENTS, native RESEARCH_STATE and RESEARCH_LOG relevant topic extracts, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL, manager BOARD latest M154, PRIME_GEOMETRY (PG41/42 and recent entries), CONE_ENERGY (screening/inertia entries), PCE147 at commit 26bfe543391e606920cb934fa6632c8c3f3a6e40 (blob 763b4e420a141131843ee81fa50a8a25245c746d). Native CI summary blob 871d2c80be0dc4fcb7632cfe268f4b75eeab0f89 reported PASS 04:32:32Z on a453d3a, unrelated to this new note. Full historical conversations and auxiliary archive not exhaustively reconciled. M150 concerns attractive homogeneous zero-energy escape; M151 concerns competing power-law pair forces and a projection of angular momentum; PG42 concerns rotor/bead action/holonomy at finite radius. PCE147 prescribes a screw-dilation constraint and finds the pitch-frequency law. Here instead angle and expansion are reciprocal independent dynamical coordinates; all angular speeds including opposite rotations at zero total angular momentum obey a quantitative finite budget, not just the common orientation. No old queue, gates, registry, workflow, or peer files altered.

## Exact mechanics and obstruction
Two identical ideal masses on coaxial radially expandable, freely rotating arms, common radius and independent azimuths theta1,theta2. Radial equality is an ideal workless holonomic constraint; separate planes can avoid contact. Massless ideal arms and an autonomous reciprocal angular spring are assumptions, not an identified natural material. Set R=sqrt(2m) times the common physical radius (mass-weighted length), and choose reference R0 and energy E0; time unit R0/sqrt(E0). In these dimensionless variables r=R/R0, orthonormal angles x=(theta1-theta2)/sqrt(2), p=(theta1+theta2)/sqrt(2). K=(rdot²+r²(xdot²+pdot²))/2. Potential U=r^a W(x), with W smooth, periodic, bounded and nonnegative, a<=0. In a=0 case an ideal angular spring supplies torque independent of radius; a<0 controls have declining torsional strength. No prescribed radial or angular trajectory, no primes or zeta in model. The collective symmetry conserves J=r² pdot (proportional to total physical angular momentum); torques on the two arms oppose each other. H=K+U=E. Generalization to any fixed cone kinetic metric dr²+r² g(y) and nonnegative bounded smooth shape potential has identical radial budget, with the norm in g.

Exact Euler–Lagrange radial equation rddot=r(xdot²+pdot²)-aU/r and tangential equations r² xddot+2r rdot xdot=-r^a W'(x), r² pddot+2r rdot pdot=0. Take r(0)=1, v0=rdot(0)>0, E finite. Then rddot>=0 and v0<=rdot<=sqrt(2E), giving global outward escape, no r=0 singularity, bounded velocities in the kinetic metric; for smooth periodic W, finite-time continuation follows. Write z=log r, v=rdot, w=(x_z,p_z). Then
g:=v_z/v=|w|²-aU/v²,
w_z=-(1+g)w-(r^a W'(x),0)/v²,
E=v²(1+|w|²)/2+U.
Define C(z)=integral_0^z |w|² dz and Q(z)=integral_0^z U/v² dz. Integrating radial equation gives the signed work ledger
C(z)=log(v(z)/v0)+a Q(z) <= log(sqrt(2E)/v0)=B.
The bound holds regardless of J, including counterrotation J=0. Also for any log-radius interval [z1,z2] of width L, if |w|>=b>0 throughout then L<=B/b² (indeed same bound on total measure of {|w|>=b}). Unwrapped Euclidean angle path length on this interval is at most sqrt(L B) by Cauchy-Schwarz. For a<=0, W and derivatives bounded, v>=v0, E finite imply w,w_z bounded on z>=0; integrable |w|² and uniform continuity imply w->0. Proof: if norm remains above epsilon along a diverging subsequence, bounded derivative yields disjoint intervals with fixed positive integrated norm squared, contradicting finite budget. Thus not even equal-and-opposite persistent logarithmic winding can sustain the nonzero screw pitch of PCE147 in this class. This does NOT exclude shrinking/zero-outward-speed states, radial driving, non-conical kinetic metrics, a>0 potentials, other geometries or singular interactions. Ordinary logarithmic oscillation of a *shrinking relative perturbation* remains possible and distinct from physical screw rotation.

For a=0, W with isolated nondegenerate minimum x=0, W(0)=0, initial shape energy E-v0²/2 below both adjacent barriers confines x to this well. If the well has no other critical point in the accessible sublevel, then x->0: w->0, w_z uniformly continuous (bounded higher derivatives of W and the RHS on bounded state), and w converges, so w_z->0 by the same uniform-continuity argument for a function with a convergent primitive. Equation gives W'(x)->0, hence x->0. Then v->sqrt(2E) and C(∞)=B. Linearization of the autonomous system restricted to energy E gives x_zz+x_z+[W''(0)/(2E)]x=0, p_z decays as e^(-z) to first order. If W''(0)/(2E)>1/4 the relative-angle linearized modes have exponent -1/2 and frequency sqrt(W''(0)/(2E)-1/4). No universal frequency follows; changing launch energy or independently calibrated spring stiffness shifts it and can cross into overdamped regime. This is a local linear prediction, not a theorem that every nonlinear solution has a prescribed asymptotic phase. For a<0 restoring coefficient decays to zero, so late linear equations do not carry the same constant nonzero frequency. For W=0 both cyclic momenta conserved.

Physical discriminator: release a pair of freely rotating, common-radius expanding masses with a calibrated torsion coupler. Measure launch radial speed, total energy, unwrapped angles and radius; calculate B and integrated squared angular rates per log radius, even at zero collective momentum. Record changes in radial speed to test the exact budget and choose a desired minimum pitch b to bound the total log span above b. Compare equal/opposite versus nonzero common momentum, four randomized positive torsion laws, zero torque, and weakening spring controls. At fixed a=0 change total launch energy with the same spring and small relative perturbation; measure late latitude/relative-angle crossings and test frequency shift. Absolute arc displacement can grow even as angles decay; no assertion of absolute focusing. Actual arm inertia, friction, finite travel and coupler calibration must be included for hardware; no hardware used. This is a scoped conventional mechanical obstruction and prediction, not literature priority or a broad falsification of RH-as-physics.

## Local executed certificate
Container Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce148.py, exit 0. 18 configurations x 2 integrations = 36. Direct log-radius DOP853 and independent physical-time RK45 with tau=log(1+t), scaled radius q=r/(1+t), actual v=rdot, u=r xdot, j=r pdot; no shared RHS. Common energy, initial relative angle .08 and relative log slope .06, common slope 0 or .2. Five energies .125,.5,1,2,8, fixed W=1-cos(sqrt(2)x) and a=0. Three power-law a=-2,-1,-.25 at E=1; four seeded random positive harmonic mixtures; zero torque control. Maximum relative energy discrepancy log solver 2.53463917e-13, physical-time solver 1.00608410e-12; maximum signed ledger discrepancy 3.92047506e-15; cross-solver state mismatch 4.84548512e-12; max absolute collective momentum discrepancy 6.05922885e-08 (late small velocity multiplied by e^z; not relative precision for J=0). All programmed assertions passed. At E=.125,.5,1,2 measured log frequencies respectively 2.78388234015,1.32287568240,.86602541957,.50000000171 for J=0, in agreement with sqrt(1/E-1/4); same frequencies within 2e-9 for nonzero collective momentum; E=8 has zero relative angle crossings in sampled window and real linear exponents. Four random controls measured 2.22352548977,2.33137185097,2.01280050100,2.44597461321. Power controls had 0,0,1 crossings over z<=18, respectively; they are finite-window results, not proof of no later crossings. Zero torque 0 crossings. For E=1,a=0, common slope .2, C(18)=.02454498712648 versus B=.02454498719949; min pitch .5 throughout can therefore last at most .09817994880 log-radius units for this launch. The C measurement uses integrated state not independent raw angle derivatives. Parameters and initial states investigator-selected (not fitted to arithmetic), finite numerical windows, no independent external replay, hardware or fresh CI. No fundamental law or arithmetic emergence.

Exact executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(148)
# Mass-weighted common radius, orthonormal collective and relative angles.
def run(E,a,c,w0,chi0=.08):
    c=np.array(c); k=np.sqrt(2)*np.arange(1,len(c)+1)
    def W(x): return np.sum(c*(1-np.cos(k*x))),np.sum(c*k*np.sin(k*x))
    w0=np.array(w0); v0=np.sqrt(2*(E-W(chi0)[0])/(1+w0@w0)); assert v0>0
    z=np.linspace(0,18,1801)
    # state chi, psi, wchi,wpsi, v, cost C, radial work Q
    def rhs(z,y):
        x,p,w,h,v,C,Q=y; U,F=W(x); U*=np.exp(a*z); F*=np.exp(a*z); g=w*w+h*h-a*U/v**2
        return [w,h,-(1+g)*w-F/v**2,-(1+g)*h,v*g,w*w+h*h,U/v**2]
    init=[chi0,0,*w0,v0,0,0]; s=solve_ivp(rhs,[0,18],init,t_eval=z,rtol=2e-12,atol=2e-15,method='DOP853'); assert s.success
    x,p,w,h,v,C,Q=s.y; U=np.array([W(t)[0] for t in x])*np.exp(a*z)
    er=np.max(np.abs((v*v*(1+w*w+h*h)/2+U)/E-1)); ledger=np.max(abs(np.log(v/v0)-C+a*Q)); bound=.5*np.log(2*E/v0**2); assert er<1e-9 and ledger<1e-9 and C[-1]<=bound+1e-9 and np.min(v)>=v0-1e-10
    # Independent physical-time equations using tau=log(1+t), q=r/(1+t), u=r angle_dot.
    def rt(tau,y):
        q,v,x,p,u,j=y; r=q*np.exp(tau); U,F=W(x); U*=r**a; F*=r**a
        return [v-q,(u*u+j*j-a*U)/q,u/q,j/q,-(v*u+F)/q,-v*j/q]
    t=solve_ivp(rt,[0,23],[1,v0,chi0,0,v0*w0[0],v0*w0[1]],dense_output=True,rtol=3e-12,atol=2e-15,method='RK45'); assert t.success
    T=np.array([brentq(lambda tau:tau+np.log(t.sol(tau)[0])-zz,0,23,xtol=2e-13) if zz else 0 for zz in z]); q,V,X,P,u,j=t.sol(T)
    U2=np.array([W(xx)[0] for xx in X])*np.exp(a*z); er2=np.max(abs(((V*V+u*u+j*j)/2+U2)/E-1)); cross=np.max(abs(np.vstack([X-x,P-p,V-v,u-v*w,j-v*h]))); Jerr=np.max(abs(np.exp(z)*j-v0*w0[1])); assert er2<1e-9 and cross<1e-8 and Jerr<1e-5
    nu2=np.sum(c*k*k)/(2*E)-.25; freq=np.nan
    if a==0 and nu2>0:
        nu=np.sqrt(nu2); phase=np.unwrap(np.angle(np.exp(z/2)*(x-1j*(w+x/2)/nu))); mask=(z>11)&(z<17); freq=np.polyfit(z[mask],phase[mask],1)[0]; assert abs(freq-nu)<2e-4
    ix=np.where(x[1:]*x[:-1]<0)[0]
    print(E,a,c.tolist(),w0.tolist(),'freq',freq,'pred2',nu2,'crossings',len(ix),'C',C[-1],'bound',bound,'max pitch late',np.max(np.hypot(w[-201:],h[-201:])), 'errs',er,er2,ledger,cross,Jerr,flush=True)
    return er,er2,ledger,cross,Jerr
rows=[]
for E in [.125,.5,1,2,8]:
    for wp in [0,.2]:rows.append(run(E,0,[1],[.06,wp]))
for a in [-2,-1,-.25]:rows.append(run(1,a,[1],[.06,.2]))
for i in range(4):rows.append(run(1,0,rng.uniform(.1,.5,3),[.06,.2]))
rows.append(run(1,0,[0],[.06,.2]))
print('SUMMARY',len(rows),np.max(rows,axis=0))
~~~

RESUME HERE: audit radial work sign, zero J counterrotation, basin assumptions, and distinction between pitch and small-amplitude sideband. The passive monotone expanding cone plus nonincreasing nonnegative reciprocal torsion is exhausted as a persistent pitch source. Next seek an autonomous finite-energy field mechanism with nonconical inertia (e.g. reciprocal transport of angular action across an expanding interface, with the inertia and torque derived from field conservation rather than specified as functions), check manager assignments and earlier cone inertia notes before computation; if not viable, derive necessary radial-work conditions for sustained pitch with bounded energy. Do not rescan prescribed screw pitches. No notification-level discovery; prior research and schedules unchanged.
