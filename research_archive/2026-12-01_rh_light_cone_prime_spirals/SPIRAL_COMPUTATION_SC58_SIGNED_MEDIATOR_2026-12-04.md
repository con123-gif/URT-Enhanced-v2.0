# SC58 — Signed mediator: stationary-frequency caustics versus persistent lines
2026-12-04. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional analytic no-plateau result, OPEN for autonomous nonlinear scattering and P1/G1. No claim of novel fundamental law. Manager handoff in this note only. Preflight root AGENTS, continuity 61459cfd, protocol ca67d897, state d5399d3e, log 65e391bc, manager BOARD f81f1154 (M55), previous SC57 commit 02bb1574eec105f69fcf3c1716c2eee813ae9f0d and full diff. Cathedral CI summary 220bf6b9 PASS run 47245506005, not certification of this project. M55 retires phase-slip route; this continues distinct SC57 signed mediator experiment, not manager's geodesic route. Full historical transcripts and auxiliary records not recovered; no historical numerical result imported beyond cited SC57. No old gate, workflow or schedule edit.

## Exact conditional discriminator
Retain SC57 autonomous 3+1 dimensional conservative wave-Klein-Gordon model, equal vacuum masses m=1, two separately conserved complex populations, real material chi, signed couplings g1,g2. Box psi_j+(1+g_j chi)^2 psi_j=0; Box chi=-sum g_j(1+g_j chi)|psi_j|². The energy is positive as before and both charges conserved. Let tau be proper time and x radial rapidity. Conditional on the SC57 scattering assumptions, local relative log-phase coefficient omega(x)=(g2-g1)U(x) where chi~U(x)/tau. For the reduced stationary leading response with regular center and decaying b'=d(sinh(x)U)/dx at infinity, b''=sinh(x)S(x), S=sum g_j |A_j(x)|². Assume absolute integrability of (1+x)sinh(x)S(x), continuous radial density, and no free homogeneous contribution to b. Then
U(x)=-[integral_0^x y sinh(y)S(y)dy + x integral_x^infty sinh(y)S(y)dy]/sinh(x).
No sign restriction now. In particular U''+2 coth(x)U'+U=S. A nonzero plateau U=c on an open interval requires S=c there; for real analytic S on connected x>0 with S tending to zero at infinity this is impossible by the identity theorem. Moreover U itself is analytic on x>0 (analytic ODE coefficients); if S is not identically zero, U is nonconstant (constant would be zero by decay). Every frequency level set then has zero Lebesgue measure and the derivative zeros are isolated on compact interior apertures. Pushforward of any L1 receiver weight under omega is absolutely continuous (partition into monotone intervals, derivative zeros null); hence its Fourier transform vanishes at large log time by Riemann-Lebesgue. This is not a proof that nonlinear outgoing scattering profiles are analytic, nor a prohibition of nonanalytic flat prepared sources. Equal couplings are a zero-frequency exception. For a nondegenerate interior extremum x0, smooth compactly supported receiver w with w(x0) != 0 has a local stationary-phase contribution w(x0) exp(i eta omega(x0)+i pi sgn(omega''(x0))/4) sqrt(2pi/(eta |omega''(x0)|)). With one such point on the support this dominates; multiple points can interfere. Thus a sharp apparent spectral line can decay only as eta^(-1/2), versus faster decay for smooth monotone apertures; it is not an atom. eta=log(tau/tau0). A finite observation can mistake this for persistent coherence. The result follows from conventional stationary phase, not RH.

Two simple independent material observables predict an extremum: U(0)=-J with J=int sinh(x)S(x)dx; if S smooth even at center, U''(0)=(S(0)+J)/3. Let M=int x sinh(x)S(x)dx. For compact support or sufficiently fast tails (including Gaussian momentum), U~ -M/sinh x and U'~ M cosh x/sinh² x if M !=0. Opposite signs of central curvature and M force at least one interior stationary point. Analyticity rules out a plateau even then. For general integrable tails alone use exact formula rather than derivative asymptotic. Another exact control: opposite equal couplings, identical initial massive fields, zero initial material; chi=0 and identical free massive fields solve full PDE by uniqueness, regardless of amplitude. No neutral beat and no material radiation. Opposite signs by themselves do not induce arithmetic selection.

## Independent weak-field prediction from free dispersion
Initial Gaussian psi_j=A_j0 exp(-r²/(2w_j²)), positive-frequency velocity i sqrt(1-Delta) psi_j. Stationary phase of ordinary 3D Fourier propagation, stationary momentum magnitude sinh x, Hessian determinant 1/omega_k^5, t=tau cosh x, gives |A_j(x)|²=cosh² x A_j0² w_j^6 exp(-w_j² sinh² x). Convention Fourier inverse (2pi)^-3; the Gaussian transform factors cancel. This is a leading free/Born approximation for the material source, not a theorem for the coupled scattering data. Equal initial spatial L2 densities via A_20=A_10 (w1/w2)^1.5; not equal Q or E. Model units c=hbar=m1=m2=1, g dimensionless; proper-time log frequency dimensionless. No prime or zeta input.

## Actual local Python execution
21 full reciprocal trajectories: initial 15 (7 cases at two spacings plus golden long), then three free-width and three repeated golden trajectories for free-phase subtraction. All energy/charge/edge/material-work assertions and subsequent inner-six corrected-phase assertions succeeded. Raw unequal-width phase slopes were NOT compatible with direct material prediction: even free widths give large finite-time dispersive phase; maximum raw golden fine discrepancy .6460941, free .65-scale. Retained this failed physical comparison rather than calling raw phase a log beat. Subtract matched free preparation; this is a calibrated differential observable not a fit of g or U. Corrected inner six rays x=.1 through .6 discrepancy maxima .0003455715 coarse, .0003458625 fine, .0002291630 long. At outermost x=1, long corrected .00985665 vs predicted .00145384, so the approximation remains poor there, near weak second-population amplitude; no uniform phase-asymptotic validation. Free subtraction is not an exact nonlinear phase decomposition. Scrambled phase refinement discrepancy .04834595; no raw scrambled phase agreement claim. Golden choice g2=-.25/phi, non-golden -.1, strong negative -.4, same-sign +.25/phi, exact cancellation g2=-.25 w1=w2, seeded scramble and half-amplitude controls. Initial widths and material couplings investigator-selected, not fitted. Half-amplitude changes E,Q. No golden advantage: non-golden also yields frequency stationary point, generic power-law density does too. No full nonlinear power-law trajectory in this run.

Maximum relative E discrepancy 1.4878e-7 (same-sign coarse); maximum printed relative Q discrepancy rounds to zero at 12 decimals; assertion bound 1e-10 (not exact zero); material work error max 2.353235e-6; printed edge magnitudes round to zero at 12 decimals; assertion bound 1e-5. Max material-field coarse/fine discrepancy 2.751763e-5. Finite boundaries monitored, not rigorously enclosed. The physical material profile matched independent Born predictions within ~1e-4 on sampled rays for unscrambled golden/non-golden, not an infinite-time theorem.

Fine h=.075 field samples tau*chi, x=.1,.2,...,1:
golden [ .0010968,.0000110,-.0014013,-.0027444,-.0037360,-.0042760,-.0044138,-.0042687,-.0039631,-.0035915]
non-golden [-.0052315,-.0057931,-.0064801,-.0070482,-.0073303,-.0072802,-.0069503,-.0064380,-.0058402,-.0052310]
strong-negative [.0296986,.0262245,.0215153,.0166592,.0124596,.0092568,.0070109,.0055018,.0044910,.0037926]
same-sign [-.0347889,-.0329019,-.0302005,-.0271477,-.0241148,-.0213082,-.0187940,-.0165671,-.0146045,-.0128866]
cancel all 0; scrambled [.0006091,-.0004022,-.0017150,-.0029569,-.0038619,-.0043353,-.0044259,-.0042499,-.0039258,-.0035436]; weak [.0002751,.0000038,-.0003492,-.0006850,-.0009331,-.0010683,-.0011029,-.0010668,-.0009905,-.0008977].
long golden h=.075 T240 [.0011498,.0000571,-.0013657,-.0027209,-.0037237,-.0042720,-.0044144,-.0042712,-.0039661,-.0035941].
Fine final Echi/E: golden .0001193101, non-golden .0001623592, strong .00006388028, same-sign .0005110936, cancel 0, scramble .0001139333, weak .00002984217; long golden .0001183446.
Fine corrected golden phase slope [-.00009779,.00020329,.00060161,.00101138,.00136463,.00166788,.00207712,.00294298,.00453655,.00403418]; independent target [-.00044366,-.00000446,.00056684,.00111012,.00151124,.00172968,.00178543,.00172672,.00160310,.00145278]. Long corrected [-.00023592,.00011686,.00058326,.00104408,.00141494,.00167221,.00190901,.00243132,.00426972,.00985665]; target [-.00046509,-.00002311,.00055242,.00110062,.00150628,.00172804,.00178567,.00172776,.00160431,.00145384].

Reduced frozen-profile receiver, smooth sin^4 aperture on [.1,1.1], phase span L=eta*frequency range: at L=100,200,400,800,1600,3200 amplitudes golden [.244003,.172635,.122090,.086334,.061048,.043167], non-golden [.175418,.124034,.087704,.062016,.043852,.031008]. Last-four fitted power exponents -.499978 and -.500002. Strong-negative [.00246419,.000133299,.00000456684,1.43156e-7,4.46975e-9,1.39667e-10], same-sign [8.17064e-6,4.61070e-8,1.15783e-8,5.21684e-10,1.52166e-11,4.78196e-13]. Strong monotone fitted -4.9992; same-sign -4.87898, last values near numerical cancellation and not reliable exact exponents. This is a surrogate, NOT full PDE continued to exponentially immense physical time; frequency ranges differ (.00225862, .000934924, .0172057, .00223437), so equal L compares dimensionless span, not identical proper times. Numerical extrema x=.69337 and .53689, curvatures .0295053 and .0331122. Gaussian U(0), central curvature, M: golden .001586586,-.08476834,.004338227; non-golden -.004950588,-.04533613,.006264878; strong .03102825,-.2623603,-.004338885; same-sign -.03547365,.1387789,.01526070. Generic power-law free momentum control at n=40001 vs 400001 yields U0 -.00592187882 vs -.00592187829, curvature -.2100996440 vs -.2100996442, M .00584638154 both, x_min .34600 vs .34596. Finite quadrature cutoff x=4, no rigorous tails/roundoff enclosure. Receiver phase exponents illustrative only; no uncertainty interval from fitting, no arithmetic line.

## Executed source
Save as sc58.py, run OPENBLAS_NUM_THREADS=1 python sc58.py. Then save and run sc58_compare.py below (power block executed separately using same imports). Local container NumPy/SciPy, not GitHub CI.
~~~python
import numpy as np
from scipy.fft import dst,idst
from scipy.integrate import cumulative_trapezoid, trapezoid
from scipy.optimize import brentq
phi=(1+np.sqrt(5))/2

def born(x,g1,g2,w1,w2,A):
    A2=A*(w1/w2)**1.5
    S=np.cosh(x)**2*(g1*A*A*w1**6*np.exp(-w1*w1*np.sinh(x)**2)+g2*A2*A2*w2**6*np.exp(-w2*w2*np.sinh(x)**2))
    F=np.sinh(x)*S
    M=trapezoid(x*F,x);J=trapezoid(F,x)
    C=cumulative_trapezoid(x*F,x,initial=0)+x*(J-cumulative_trapezoid(F,x,initial=0))
    U=np.divide(-C,np.sinh(x),out=np.zeros_like(x),where=x>0);U[0]=-J
    return U,S,M

def run(h,case,T=120,R=170):
    name,g1,g2,w1,w2,A,random=case
    n=round(R/h);r=h*np.arange(1,n);dt=h/5;steps=round(T/dt)
    u=np.zeros((3,n-1),complex);v=u.copy();g=np.array([g1,g2]);w=np.array([w1,w2]);amp=A*(w1/w)**1.5
    u[:2]=amp[:,None]*r*np.exp(-r*r/(2*w[:,None]**2))
    if random:
        rng=np.random.default_rng(581204)
        u[1]*=np.exp(1j*sum(a*np.cos(k*r) for a,k in zip(rng.uniform(-.3,.3,5),np.arange(1,6)*.35)))
    k=2/h*np.sin(np.pi*np.arange(1,n)/(2*n));v[:2]=1j*idst(dst(u[:2],type=1,axis=1)*np.sqrt(1+k*k),type=1,axis=1)
    def acc(u):
        a=-2*u.copy();a[:,:-1]+=u[:,1:];a[:,1:]+=u[:,:-1];a/=h*h
        M=1+g[:,None]*u[2].real/r
        a[:2]-=M*M*u[:2];a[2]-=np.sum(g[:,None]*M*abs(u[:2])**2,axis=0)/r
        return a
    def cons(u,v):
        M=1+g[:,None]*u[2].real/r
        grad=(np.sum(abs(np.diff(u,axis=1))**2,axis=1)+abs(u[:,0])**2+abs(u[:,-1])**2)/(2*h)
        E=h/2*(np.sum(abs(v)**2)+np.sum(M*M*abs(u[:2])**2))+sum(grad)
        Q=h*np.sum(np.imag(u[:2].conj()*v[:2]),axis=1)
        Em=h/2*np.sum(abs(v[2])**2)+grad[2]
        P=-h*np.sum(np.sum(g[:,None]*M*abs(u[:2])**2,axis=0)*v[2].real/r)
        return E,Q,Em,P
    E,Q,Em,P=cons(u,v);a=acc(u);out=[];err=qe=work=we=edge=0.;prev=P
    every=max(1,round(.3/dt));x=np.arange(.1,1.01,.1);vel=np.tanh(x)
    for s in range(1,steps+1):
        v+=dt*a/2;u+=dt*v;a=acc(u);v+=dt*a/2
        if s%every==0:
            t=s*dt;en,q,em,p=cons(u,v);err=max(err,abs(en/E-1));qe=max(qe,np.max(abs(q/Q-1)))
            work+=every*dt*(prev+p)/2;prev=p;we=max(we,abs(em-Em-work)/E);edge=max(edge,np.max(abs(u[:,-5:])))
            if t>T/2:
                rp=t*vel;j=(rp/h).astype(int)-1;f=rp/h-(j+1)
                uv=u[:,j]*(1-f)+u[:,j+1]*f;tau=t/np.cosh(x)
                out.append((np.log(tau),np.angle(uv[1]*uv[0].conj()),tau*uv[2].real/rp,np.minimum(abs(uv[0]),abs(uv[1]))))
    o=np.array(out);ph=np.unwrap(o[:,1],axis=0);ls=o[:,0]-o[:,0].mean(axis=0);slope=np.sum(ls*ph,axis=0)/np.sum(ls*ls,axis=0);field=o[:,2].mean(axis=0);pred=(g2-g1)*field
    xx=np.linspace(0,4,40001);U,S,M=born(xx,g1,g2,w1,w2,A);bp=np.interp(x,xx,U)
    assert err<1e-5 and qe<1e-10 and we<.001 and edge<1e-5,(name,err,qe,we,edge)
    if name=='cancel':assert max(abs(field))<1e-12 and max(abs(slope))<1e-12
    print(name,h,T,'errs',np.round([err,qe,we,edge],12),'Echi',em/E,'minamp',o[:,3].min(),flush=True)
    print('field',np.round(field,7),'born',np.round(bp,7),'slope',np.round(slope,7),'max phase-field discrepancy',max(abs(slope-pred)),flush=True)
    return field,slope

if __name__=='__main__':
    cases=[('golden',.25,-.25/phi,1.5,3,.15,0),('non-golden',.25,-.1,1.5,3,.15,0),('strong-negative',.25,-.4,1.5,3,.15,0),('same-sign',.25,.25/phi,1.5,3,.15,0),('cancel',.25,-.25,1.5,1.5,.15,0),('scrambled',.25,-.25/phi,1.5,3,.15,1),('weak',.25,-.25/phi,1.5,3,.075,0)]
    for c in cases:
        a=run(.15,c);b=run(.075,c);print('refinement',c[0],np.max(abs(a[0]-b[0])),np.max(abs(a[1]-b[1])),flush=True)
    run(.075,cases[0],240,290)
~~~
~~~python
from sc58 import *
from scipy.optimize import minimize_scalar
for h in [.15,.075]:
    _,free=run(h,('free-width',0,0,1.5,3,.15,0))
    field,slope=run(h,('golden',.25,-.25/phi,1.5,3,.15,0))
    corrected=slope-free;target=(-.25/phi-.25)*field
    print('CORRECTED',h,np.round(corrected,8), 'target',np.round(target,8),'max inner six',max(abs(corrected[:6]-target[:6])),flush=True)
    assert max(abs(corrected[:6]-target[:6]))<.0008
_,free=run(.075,('free-width',0,0,1.5,3,.15,0),240,290)
field,slope=run(.075,('golden',.25,-.25/phi,1.5,3,.15,0),240,290)
corrected=slope-free;target=(-.25/phi-.25)*field
print('CORRECTED long',np.round(corrected,8),'target',np.round(target,8),'max inner six',max(abs(corrected[:6]-target[:6])),flush=True)
assert max(abs(corrected[:6]-target[:6]))<.0008
for name,g2 in [('golden',-.25/phi),('non-golden',-.1),('strong-negative',-.4),('same-sign',.25/phi)]:
    xx=np.linspace(0,4,400001);U,S,M=born(xx,.25,g2,1.5,3,.15)
    x=xx[(xx>=.1)&(xx<=1.1)];u=U[(xx>=.1)&(xx<=1.1)];om=(g2-.25)*u
    y=(om-om.min())/np.ptp(om);w=np.sin(np.pi*(x-.1))**4;w/=trapezoid(w,x)
    vals=[]
    for L in [100,200,400,800,1600,3200]:
        vals.append(abs(trapezoid(w*np.exp(1j*L*y),x)))
    fit=np.polyfit(np.log([400,800,1600,3200]),np.log(vals[2:]),1)[0]
    print('RECEIVER',name,'x min',x[u.argmin()],'range',np.ptp(om),'amplitude',np.array(vals),'fit',fit,flush=True)
for n in [40001,400001]:
    x=np.linspace(0,4,n);k=np.sinh(x);norm=trapezoid(k*k*np.exp(-k*k),k)/trapezoid(k*k/(1+k*k)**4,k)
    S=np.cosh(x)**2*.15**2*1.5**3*norm*(.25*1.5**3/(1+1.5**2*k*k)**4-.1*3**3/(1+3**2*k*k)**4)
    F=np.sinh(x)*S;J=trapezoid(F,x);M=trapezoid(x*F,x)
    C=cumulative_trapezoid(x*F,x,initial=0)+x*(J-cumulative_trapezoid(F,x,initial=0));U=np.divide(-C,np.sinh(x),out=np.zeros_like(x),where=x>0);U[0]=-J
    print('POWER',n,U[0],(S[0]-U[0])/3,M,x[U.argmin()],U.min())
~~~

## Manager handoff / resume
Signed material can create a nonmonotone log-frequency distribution rather than a collectively locked spectral line. Test independently by measuring material-response curvature, relative phase after matching free dispersive preparation, and changing receiver aperture/observation span. A stationary-frequency feature has specific curvature-dependent amplitude loss, whereas a true atom retains amplitude. Exact analytic-density no-plateau argument is restricted to the conditional reduced response and not universal dynamics. Numerical plateau selection has not occurred; golden, non-golden and generic power-law controls exhibit the same mechanism. Independent audit and laboratory validation outstanding. Do not notify as a fundamental discovery. Next: rather than another coupling scan, investigate whether causal continuum radiation from an independently generated localized oscillatory object produces repeated return-delay peaks absent in a matched nonoscillatory control, including receiver aperture and field-work ledger; first check manager's geodesic recurrence and scattering specialist for duplication. Alternatively if remaining in this lane's model, prove a direct nonlinear regularity result preserving analytic scattering profiles, not assume it. No arithmetic-specific evidence. No schedule changes.
