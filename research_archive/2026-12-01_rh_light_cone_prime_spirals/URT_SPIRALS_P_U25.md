# P-U25 — mobile internally charged oscillators: phase force and absence of separated static relative equilibria (2026-12-02 UTC)

P1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped theorem and executed finite model. Independent audit requested; no substantial user notification. Continuity preflight root AGENTS, docs/CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c, BOARD 6449b529e14332ea37837fe8952a6ee5653eec78 (M28, URT Spirals reciprocal radius/relative rotation), U21 954b671e57a2c345f320f5df4d77ec2f90b4cc93, U24 (a01b500ba0653c4c82d0d1e9daa1edd0705e63de commit). U21 competing signed optical stresses yield a material-dependent radius; U24 pinned charged oscillator has exact subgap internal rotation and continuous spectrum of allowed frequencies. New premise: mobile positions and a common propagating mediator with independent internal phases, not two density-coupled envelopes or a prescribed rotor. Related phase-dependent Q-ball forces are already known, e.g. Bowcock, Foster & Sutcliffe (2009), https://arxiv.org/abs/0809.3895 ; no priority claim. Full unrelated Cathedral queues and older conversation not exhaustively reread. No Cathedral gates, schedules or protected workflows touched.

## Hypothesis / dynamics

Can protected internal rotation and reciprocal phase forces generate intrinsic separated geometry without competing material stresses or an imposed winding? Choose two identical mobile complex internal oscillators z_j at coordinates X_j on R, mass M>0, unit internal inertia, positive parameters b, lambda, p>2, g, mediator mass gap m, source width a. Units t0, c*t0, E0; M is in E0/c², frequencies in 1/t0, internal charge in E0*t0. Let W=-partial_x²+m², h_j(x)=h(x-X_j), normalized real Gaussian width a. Field u complex, inner product conjugate-linear in first slot. Model is Newtonian mobile impurities coupled to two real wave channels, speed 1 in the mediator; Gaussian smearing is not a strictly local relativistic material interaction. No arithmetic enters any dynamics.

H=sum_j [M Xdot_j²/2+|zdot_j|²/2+b|z_j|²/2+lambda|z_j|^p/p]+(||ut||²+<u,Wu>)/2+g Re sum_j conj(z_j)<h_j,u>.
ztt_j=-(b+lambda|z_j|^(p-2))z_j-g<h_j,u>;
utt=-Wu-g sum_j h_j z_j;
M Xtt_j=-g Re(conj(z_j)<partial_X h_j,u>).
Exact H, Q=-Im(sum conj(z_j)zdot_j+<u,ut>), P=sum M Xdot_j-Re<ut,partial_x u> are conserved by time, internal phase and spatial translation symmetries (differentiate, integrate by parts for decaying fields). No separate charge conservation. Sufficient positivity of static quadratic energy b>2g²<h,W^-1 h>, by Cauchy-Schwarz for the two-source Gram matrix; p>2 also gives bounded radial potential. The internal charge is not electric charge. Positions may overlap or pass through one another; no excluded volume or hard core.

## Exact separated equilibrium obstruction / observable force

For static X_j and uniform common internal frequency 0<omega<m, write z_j=A_j exp(i theta_j-i omega t), u=-g (W-omega²)^-1 sum_j h_j z_j. Completing squares in H-omega Q yields nonnegative kinetic and field squares and reduced potential
U=sum_j [(b-omega²-g² K(0))A_j²/2+lambda A_j^p/p]-g² A_1 A_2 K(d)cos(theta),
d=X_2-X_1>0, theta=theta_2-theta_1,
K(d)=integral_R dk/(2pi) exp(-a²k²) exp(ikd)/(k²+m²-omega²).
Specifically the squares are M sum Xdot²/2, sum |zdot+i omega z|²/2, ||ut+i omega u||²/2 and ||(W-omega²)^(1/2)(u+g(W-omega²)^-1 sum h_j z_j)||²/2.

With delta²=m²-omega²>0, heat-kernel representation
K(d)=integral_0^infty exp(-delta² t) exp[-d²/(4(a²+t))]/sqrt(4pi(a²+t)) dt.
Thus K>0, K'(d)<0 for all finite d>0; derivative sign follows by dominated differentiation. Same argument holds for isotropic Gaussian sources in every finite spatial dimension with a>0, with heat-kernel power D/2, but only D=1 tested. At prepared frozen field, force on right particle F_2=g² A1 A2 K'(d)cos(theta) and internal phase generalized torque -partial_theta U=-g² A1 A2 K(d)sin(theta). Local Q1dot equals this latter quantity, Q2dot its opposite at that instant (field charge initially stationary for frozen field). This predicts independent force and charge-transfer measurements; the phase-only force zero at pi/2 is NOT an equilibrium because charge exchange is nonzero there. At common-frequency stationary rotation the imaginary parts of internal equations require sin(theta)=0 when both amplitudes are positive. Then F_2 cannot vanish at positive d. If one amplitude vanishes, its equation forces the other to vanish at finite d. Consequently no nontrivial separated static same-frequency subgap relative equilibrium exists for this entire model family, regardless of local power and positive material values. This does not exclude moving periodic trajectories, multifrequency bound states, finite angular momentum in higher dimensions, or extra mediator channels.

For identical sources, H-omega Q global minimum can be chosen aligned and coincident since K(d)<=K(0), cos(theta)<=1. With total squared amplitude fixed, A1=A2 maximizes A1 A2 and minimizes sum A_j^p (strict convexity). At positive amplitude the reduced minimum obeys b+lambda A^(p-2)-omega²-2g²K(0)=0. Under the static positivity condition, this yields a unique subgap omega for every A>0 in one dimension (K diverges at edge), and Q=2 omega A²[1+2g² J0], J0=<h,(W-omega²)^-2 h> increases strictly with A and ranges from zero to infinity. Thus these coincident states globally minimize H at each positive Q; phase and translation are degeneracies. No convergence theorem, no claim that all initial states approach this minimum. No finite separation, intrinsic spiral pitch or discrete arithmetic ladder from the one positive mediator in this static mechanism. This is distinct from U21 competing stresses: those introduced an independent repulsive kernel.

## Executed local results

Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0 after correction. 18 frozen continuum projected frequencies/forces (six separations, three phases), 60 randomized positive-kernel derivative controls (12 independent material/frequency draws, 5 separations each), six p=3,4,6 aligned/antialigned controls; 16 full reciprocal time integrations (five phase baselines, three jointly refined, two alternative powers, four seeded materials, two uncoupled nulls). Baseline m=1,a=.3,g=.35,b=.3,lambda=.8,A=.6,M=25. At d=2 the initial continuum frozen radial frequencies for phase 0,pi/2,pi are .7050663477,.7192175412,.7344749408. Intermediate phases use radial projection only, not an exact initial nonlinear relative equilibrium. F2=-.00558609026,0,+.00591493846 respectively. At quadrature Q1dot=-.00825930475. Random kernel slopes over tested d all negative, range -.2893107583 to -.00300302927; not a statistical proof. Aligned p=3,4,6 forces -.007074986,-.005586090,-.004557939; antialigned +.007895755,+.005914938,+.004718392.

Full model: periodic spectral field, L=192,N=768,dt=.025,T=65; refinement L=256,N=1536,dt=.0125. Sources initially at +/-1, zero spatial speed, field and internal velocities initialized from prepared frozen response at radial projected omega. No prescribed trajectories after t=0. The single unpaired Nyquist Fourier source coefficient was set to zero to preserve real even source symmetry (initial code without removal failed the stringent phase-dependent instantaneous force assertion; all results below from corrected complete rerun). Velocity Verlet on all variables jointly. Finite box and band limitation approximate continuum; no rigorous convergence or asymptotic scattering claim. Baseline time shorter than box half-length at speed 1, excluding ordinary first wraparound from central source up to Gaussian tails and spectral discretization.

Final d for initial phases 0,pi/4,pi/2,3pi/4,pi respectively .93146727,1.12381692,1.60219012,2.15689685,2.89919437. Corresponding cos(theta_final)=1,.83526165,.43158196,-.45560838,-1. Refined d for 0,pi/2,pi: .93150119,1.60220462,2.89916605; maximum absolute final d change 3.393e-5. Refined quadrature cos(theta_final)=.43176929. The phase at zero initial force evolves and subsequently produces motion. Aligned p=3 and 6 final d=.64333251 and 1.13327456. Random seeds 43,44,45,46 with alternating aligned/antialigned d_final=1.27515339,2.78025102,1.00033744,2.76117205. Both g=0 null controls keep d=2 and original relative phase to 1e-12. Across all runs, maximum relative energy error 1.183e-6, relative charge error 1.022e-14, absolute momentum error 1.243e-15. No collisions in these time windows, and no long-time phase locking inferred. Dynamic position and phase dependence distinguish this model from a universal geometric selector, not from already known phase-dependent forces. No laboratory observation, no independently generated arithmetic spectrum or RH proof.

## Executed reproduction

~~~python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erfcx

def K(d,w,m=1,a=.3):
    D=m*m-w*w
    f=lambda k:np.exp(-a*a*k*k)/(k*k+D)
    v=quad(lambda k:f(k)*np.cos(k*d),0,np.inf,epsabs=1e-11)[0]/np.pi
    dv=quad(lambda k:-k*f(k)*np.sin(k*d),0,np.inf,epsabs=1e-11)[0]/np.pi
    return v,dv

def frozen(d,phase,p=4,m=1,a=.3,g=.35,b=.3,lam=.8,A=.6):
    w=brentq(lambda w:b+lam*A**(p-2)-w*w-g*g*(K(0,w,m,a)[0]+np.cos(phase)*K(d,w,m,a)[0]),0,m*(1-1e-9))
    v,dv=K(d,w,m,a)
    return w,g*g*A*A*dv*np.cos(phase),-g*g*A*A*v*np.sin(phase)

def run(d=2,phase=0,power=4,M=25,L=192,N=768,dt=.025,T=65,seed=None,coupling=True):
    m=1.;a=.3;g=.35;b=.3;lam=.8;A=.6
    if seed is not None:
        r=np.random.default_rng(seed);m=r.uniform(.9,1.2);a=r.uniform(.22,.4);g=r.uniform(.27,.4);b=r.uniform(.28,.4)*m*m;lam=r.uniform(.6,1.);M=r.uniform(18,32)
    if not coupling:g=0.
    k=2*np.pi*np.fft.fftfreq(N,d=L/N);W=k*k+m*m;h0=np.exp(-a*a*k*k/2)/np.sqrt(L);h0[N//2]=0
    x=np.array([-d/2,d/2]);z=A*np.exp(1j*np.array([-phase/2,phase/2]));v=np.zeros(2);h=lambda x:h0[None,:]*np.exp(-1j*x[:,None]*k)
    H=h(x)
    w=brentq(lambda w:b+lam*A**(power-2)-w*w-g*g*np.sum(h0*h0*(1+np.cos(phase)*np.cos(k*d))/(W-w*w)),0,m*(1-1e-10))
    u=-g*(z@H)/(W-w*w);q=-1j*w*z;ut=-1j*w*u
    def acc(x,z,u):
        H=h(x);dh=-1j*k*H
        return -g/M*np.real(z.conj()*(dh.conj()@u)),-(b+lam*abs(z)**(power-2))*z-g*(H.conj()@u),-W*u-g*(z@H)
    def obs(x,v,z,q,u,ut):
        H=h(x);energy=.5*(M*np.dot(v,v)+np.sum(abs(q)**2+b*abs(z)**2)+np.sum(abs(ut)**2+W*abs(u)**2))+lam*np.sum(abs(z)**power)/power+g*np.real(np.vdot(z,H.conj()@u))
        charge=-np.imag(np.vdot(z,q)+np.vdot(u,ut));mom=M*v.sum()-np.real(np.vdot(ut,1j*k*u))
        return energy,charge,mom
    E,Q,P=obs(x,v,z,q,u,ut);err=qerr=perr=0.;ds=[];cs=[];ts=[];a0=acc(x,z,u)[0];force=M*(a0[1]-a0[0])/2
    expected=g*g*A*A*np.sum(-k*h0*h0*np.sin(k*d)/(W-w*w))*np.cos(phase)
    assert abs(force-expected)<1e-12
    for j in range(round(T/dt)+1):
        if j%round(.25/dt)==0:
            e,c,pm=obs(x,v,z,q,u,ut);err=max(err,abs(e/E-1));qerr=max(qerr,abs(c/Q-1));perr=max(perr,abs(pm-P));ds.append(x[1]-x[0]);cs.append(np.cos(np.angle(z[1]*z[0].conj())));ts.append(j*dt)
        if j==round(T/dt):break
        ax,az,au=acc(x,z,u);v+=dt/2*ax;q+=dt/2*az;ut+=dt/2*au;x+=dt*v;z+=dt*q;u+=dt*ut;ax,az,au=acc(x,z,u);v+=dt/2*ax;q+=dt/2*az;ut+=dt/2*au
    ds=np.array(ds);cs=np.array(cs);assert err<.001 and qerr<1e-10 and perr<1e-9
    print('dyn',d,phase,power,M,L,N,dt,seed,'w,force,dend,dmin,dmax,cosend,Eerr,Qerr,Perr',w,force,ds[-1],ds.min(),ds.max(),cs[-1],err,qerr,perr,flush=True)
    return ds[-1],cs[-1]
if __name__=='__main__':
    for d in [.1,.5,1,2,4,8]:
        for phase in [0,np.pi/2,np.pi]:print('static',d,phase,frozen(d,phase))
    rng=np.random.default_rng(20261202)
    slopes=[]
    for j in range(12):
        m=rng.uniform(.8,1.4);a=rng.uniform(.1,.6);w=m*rng.uniform(.2,.9)
        for d in [.1,.5,1,2,4]:
            val,dv=K(d,w,m,a);assert val>0 and dv<0;slopes.append(dv)
    print('random slope range',min(slopes),max(slopes))
    for p in [3,4,6]:print('power',p,frozen(2,0,p),frozen(2,np.pi,p))
    for phase in [0,np.pi/4,np.pi/2,3*np.pi/4,np.pi]:run(phase=phase)
    for phase in [0,np.pi/2,np.pi]:run(phase=phase,L=256,N=1536,dt=.0125)
    for p in [3,6]:run(power=p)
    for seed in [43,44,45,46]:run(phase=0 if seed%2 else np.pi,seed=seed)
    for phase in [0,np.pi/2]:
        d,c=run(phase=phase,coupling=False);assert abs(d-2)<1e-12 and abs(c-np.cos(phase))<1e-12
~~~

## Manager handoff / RESUME HERE

One positive gapped mediator cannot simultaneously select a separated position and a stationary relative internal phase for two nonzero static same-frequency sources. Phase-dependent attraction/repulsion is generic, not independent arithmetic. Request independent audit of square completion, force/charge signs, and fixed-Q minimization; numerical refinement is not full convergence. Recommend retire single-mediator mobile impurity route as primary arithmetic selector, not extend parameter sweeps. Next distinct possibility only if board permits: use a genuinely dynamical topological constraint rather than chosen pair forces, e.g. conserved winding in an independently specified extended phase field; identify a measurable geometric invariant surviving changes of stiffness and core scale, with topology-trivial control. Avoid duplicate GP vortex-dipole lane and gauge torus manager task. If none defensible pivot to independent scale/phase transport observable with conservation. No significant fundamental discovery; P1 OPEN. No CI run claimed.
