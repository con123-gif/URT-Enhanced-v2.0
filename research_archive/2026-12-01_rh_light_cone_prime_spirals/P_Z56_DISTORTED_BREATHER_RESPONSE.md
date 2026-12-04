# P-Z56 — Time-dependent background response, not frozen vacuum emission
2026-12-04. P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact identities and finite model results. Manager audit requested, no routine notification.

Continuity: AGENTS 8db0201d, state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cfd; BOARD 10d97b0b through M57 retains nonlinear mediator lane; ZERO_EXCLUSION 9dcabf1b; preceding P-Z55 commit 07d06841da4edf299cd09d5a429bbbe76bc97238. P-Z55 identified the exact sine-Gordon breather and the limitation of frozen shell projections, explicitly requested solving time-periodic linearized scattering. Earlier full transcripts and all auxiliary peer files not exhaustively recovered. Unrelated Cathedral CI summary fdc124ae reports PASS at 03:19:15Z, run 47255510158, not a verification of this calculation. No protected workflows, registry, old gates, schedules or other owners' files modified.

## Exact physical response and control
Dimensionless units with vacuum wave speed and mass unity, same as P-Z55. On the real line let B=4 atan[(eta/w) sin(w t) sech(eta x)], eta=sqrt(1-w²), 0<w<1. For u_tt-u_xx+sin u+eps Q'(u)=0, with fixed initial data B(0),B_t(0), differentiation on a smooth finite-time solution branch gives
v_tt-v_xx+cos(B)v=-Q'(B), v(0)=v_t(0)=0.
The frozen vacuum approximation b_tt-b_xx+b=-Q'(B) omits the induced source (1-cos B)v. The correct time-dependent background response is not a fit and does not use any zeta data. Finite-time derivative assumes smooth dependence on constitutive parameter, valid locally for smooth semilinear wave equations with bounded solution on the time interval; no global negative-eps stability claim.

Exact control: V_a=a²(1-cos(u/a)), u_a=a B, with initial velocity scaled by a. Then derivative at a=1 is v=B, initial velocity derivative B_t(0), and Q'(B)=sin B-B cos B. Direct substitution gives v_tt-v_xx+cos(B)v=B cos B-sin B. This exact response is exponentially localized for every time even though forcing harmonics can propagate in the vacuum. Dropping the background term while retaining the same derivative data need not preserve cancellation. This control changes initial preparation as well as the material parameter; it is not a fixed-initial-data quench. No universal no-radiation theorem asserted.

For either tangent or Born field y, define positive reference KG energy e=(y_t²+y_x²+y²)/2, j=-y_t y_x. If F is the entire right-hand side of y_tt-y_xx+y=F, then e_t+j_x=y_t F. For exterior |x|>=X, integrated balance E_ext(T)-E_ext(0)=integral(j(X)-j(-X))dt + integral exterior y_t F dx dt (assuming no outer boundary flux, or periodic ends). This is a forced reference energy ledger, not a conserved total nonlinear physical energy. It isolates the response at the aperture. The physical exterior energy difference to quadratic order requires care about residual background/interference; tangent energy times eps² approximates the energy of the differential field, not necessarily the difference of absolute energies. No infinite-time rate is claimed.

## Local executed experiment
Same periodic, power-law, seeded random constitutive controls as P-Z55. w=.8, T=40, domain [-100,100), probe near |x|=15, N=1024,2048, dt=.1,.05. Fourth-order symmetric split of exact linear KG Fourier evolution and nonlinear/time-dependent force kicks (advance t during linear flow); solve four fields per parameter/resolution: full tangent, frozen vacuum, and nonlinear +eps/-eps. Central difference eps=2e-5; tangent and frozen use analytic B(t), no numerical background. All final assertions passed for 8 paired configurations (32 field evolutions). Negative eps power/random/periodic potentials need not be globally bounded below; used only for local finite-time derivative check, not as passive material models. The exact scale control has positive full potential at both values. No fitted parameters.

Fine results:
|kind|tangent exterior KG energy|frozen exterior|nonlinear central difference exterior|relative phase-space norm error|
|---|---:|---:|---:|---:|
|periodic|28.56369989|51.03746974|28.56348913|1.48126e-4|
|power|2331.63058663|2394.65474870|2331.58780777|1.52450e-4|
|random|1048.63232725|1302.40495236|1048.62508911|1.38161e-4|
|scale|3.765408e-7|13.18957627|3.765405e-7|1.12664e-8|

Scale tangent exact relative norm error 4.23912e-5; initial exterior energy 2.79344e-7 (nonzero exponential tail). Fine net outward signed flux for tangent/frozen: periodic 28.56254501/51.04371076, power 2331.74758440/2394.31154649, random 1048.62122197/1302.47484508, scale 9.70878e-8/13.18980405. Fine absolute balance residuals tangent/frozen: periodic .00115454/.00624102, power .11701841/.34320220, random .01109260/.06989272, scale 1.08814e-10/.00022805. Maximum relative residual on non-scale exterior energies <1.5e-4 (both ledgers); refined tangent relative discrepancies versus coarse <.00027 for three fixed-initial-data controls. Power/periodic tangent exterior ratio 81.629, random/periodic 36.712; these ratios are specific to T=40, probe 15, not the T=60 P-Z55 results. Frozen approximation overestimates periodic exterior response by about 79%, power by 2.7%, random by 24%; in scale control it predicts a strong false emission for an exactly localized family. Exact scale family furnishes a counterexample to general reliance on frozen-vacuum radiation diagnostics, not a new fundamental physical law.

First run at eps=.0002 passed periodic but failed the predeclared .005 central difference relative error threshold for power (.00515227 fine). Reduced eps by 10 without changing acceptance threshold; all configurations then passed. Coarse phase-space relative errors for fixed initial data .002338/.002462/.002370, fine <=.000153; temporal and spatial refinement performed together and is not a rigorous error bound. Observation interval shorter than boundary distance from core (exponential initial tails), periodic spectral discretization nonlocal. Perturbation response may include secular phase drift, not a measure of pure radiation in full phase-space norm. No long-time nonlinear stability, autonomous formation, prime spectrum or laboratory evidence.

Reproduction (Python NumPy/SciPy; exact final executed code):
~~~python
import numpy as np
from scipy.integrate import simpson
rng=np.random.default_rng(551204); weights=rng.uniform(.1,1,3); weights/=weights.sum()
def qp(u,kind):
    z=1-np.cos(u);s=np.sin(u)
    if kind=='periodic':return 3*z*z*s
    if kind=='power':return .75*u**5
    if kind=='random':
        p=1+sum(w*z**i for i,w in enumerate(weights,1));dp=sum(i*w*z**(i-1) for i,w in enumerate(weights,1));return (3*z*z*p+z**3*dp)*s
    if kind=='scale':return np.sin(u)-u*np.cos(u)
    raise ValueError(kind)
def run(kind,N,dt,T=40,w=.8,eps=.00002):
    L=100.;dx=2*L/N;x=dx*(np.arange(N)-N//2);k=2*np.pi*np.fft.rfftfreq(N,dx);om=np.sqrt(1+k*k);eta=np.sqrt(1-w*w);sech=1/np.cosh(eta*x)
    def B(t):
        r=eta/w*np.sin(w*t)*sech;return 4*np.arctan(r),4*eta*np.cos(w*t)*sech/(1+r*r)
    u=np.zeros((4,N));v=u.copy();v[2:]=B(0)[1]
    if kind=='scale':v[:2]=B(0)[1];v[2]*=1+eps;v[3]*=1-eps
    n=round(T/dt);dt=T/n;z=2**(1/3);hs=np.array([1/(2-z),-z/(2-z),1/(2-z)])*dt
    rot=[(h,np.cos(om*h),np.sin(om*h)) for h in hs];t=0.
    def kick(t,u):
        b,_=B(t);f=-qp(b,kind);out=np.empty_like(u);out[0]=(1-np.cos(b))*u[0]+f;out[1]=f
        if kind=='scale':
            a=np.array([1+eps,1-eps])[:,None];out[2:]=u[2:]-a*np.sin(u[2:]/a)
        else:out[2:]=u[2:]-np.sin(u[2:])-np.array([eps,-eps])[:,None]*qp(u[2:],kind)
        return out
    def grad(u):return np.fft.irfft(1j*k*np.fft.rfft(u,axis=-1),n=N,axis=-1)
    j=N//2+round(15/dx);i=N//2-round(15/dx);mask=np.ones(N);mask[i+1:j]=0;mask[[i,j]]=.5
    def exterior(u,v):return .5*dx*np.sum(mask*(u*u+v*v+grad(u)**2),axis=-1)
    def obs(t,u,v):
        b,bt=B(t); ux=grad(u[:2]);e=exterior(u[:2],v[:2]);flux=-v[:2,j]*ux[:,j]+v[:2,i]*ux[:,i];force=kick(t,u)[:2];work=dx*np.sum(mask*v[:2]*force,axis=-1);return e,flux,work
    e0,_,_=obs(0,u,v);times=[];flows=[];works=[]
    for q in range(n+1):
        if q%2==0 or q==n:
            e,f,g=obs(t,u,v);times.append(q*dt);flows.append(f);works.append(g)
        if q==n:break
        for h,c,s in rot:
            v+=h/2*kick(t,u);U=np.fft.rfft(u,axis=-1);V=np.fft.rfft(v,axis=-1);u=np.fft.irfft(c*U+s/om*V,n=N,axis=-1);v=np.fft.irfft(c*V-s*om*U,n=N,axis=-1);t+=h;v+=h/2*kick(t,u)
    fd=(u[2]-u[3])/(2*eps);fdt=(v[2]-v[3])/(2*eps)
    norm=lambda a,b:np.sqrt(dx*np.sum(a*a+b*b+grad(a)**2))
    denom=norm(u[0],v[0]);err=norm(fd-u[0],fdt-v[0])/denom
    integ=simpson(flows,x=times,axis=0);work=simpson(works,x=times,axis=0);balance=e-e0-integ-work
    if kind=='scale':
        b,bt=B(T);exact=norm(u[0]-b,v[0]-bt)/norm(b,bt)
    else:exact=np.nan
    return dict(tangent=float(e[0]),born=float(e[1]),fd=float(exterior(fd,fdt)),relfd=err,exact=exact,flux=integ.tolist(),work=work.tolist(),balance=balance.tolist(),e0=e0.tolist(),norm=denom)
if __name__=='__main__':
    for kind in ['periodic','power','random','scale']:
        a=run(kind,1024,.1);b=run(kind,2048,.05)
        print(kind,a,b,flush=True)
        assert b['relfd']<.005
        assert abs(b['balance'][0])<max(1e-6,.003*b['tangent'])
        assert abs(b['balance'][1])<max(1e-6,.003*b['born'])
        if kind=='scale':assert b['exact']<.0001 and b['tangent']<1e-5
        else:assert abs(a['tangent']/b['tangent']-1)<.02
~~~

Physical discriminator: prepare two nearly identical localized excitations in calibrated nonlinear transmission media, compare differential field and signed exterior energy flux at matched aperture and times, independently measure constitutive force derivative. A known integrable scale family should not emit a substantial propagating differential field despite the naive vacuum source prediction. Fixed initial velocity quench controls should instead follow the time-dependent tangent response to leading order on finite time intervals. Control damping, drive preparation, phase drift, aperture, calibration and reflections. This is a model-level discrimination, not an observed physical law.

RESUME HERE: manager audit requested for exact scale null response and local derivative/energy ledger. Retire frozen vacuum diagnostic as quantitative selector. Next investigate whether a conserved nonlinear scattering invariant in independently launched localized wave packets determines a discrete bound-state count or frequencies without prescribing a breather, with power/random constitutive controls. No new arithmetic mechanism, G1 unpaid, no substantial fundamental discovery or general falsification, no notification.
