# P-Z55 — Native continuum breathers: open harmonics need not radiate, but matched vacuum laws do not select darkness
2026-12-04. P1/G1 OPEN. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact scoped identities and finite model observations. Manager audit requested; no routine notification.

Continuity: AGENTS, state/log/protocol/continuity excerpts (8db0201d, d5399d3e,65e391bc,ca67d897,61459cfd); BOARD 7472afc1 through M56 retains localized reciprocal mediator exchange; ZERO_EXCLUSION 9dcabf1b; P-Z54 complete commit aee84b70531531afcaa7010bbd5449903dc9cc01. P-Z54 excludes finite separable all-harmonic cancellation under its explicit hypotheses. Here replace reduced sources with one actual nonlinear field and test how spatially varying source cancellation evades that restriction. Earlier reduced SG/phi4 wall experiments in ZERO_EXCLUSION are different: no full 1D nonlinear vacuum breather comparison there. Related SG breathers and nonpersistence under perturbations are established physics, not a novelty claim: https://link.springer.com/article/10.1007/s00220-023-04736-3 ; https://numdam.org/item/AIHPC_1995__12_2_201_0/ . Earlier full transcripts and all auxiliary specialist notes not exhaustively retrieved. Latest unrelated CI PASS 2026-12-04 02:20:54Z run 47247568989 (summary c5354d24), not a test of this result. No change to protected workflows, registry, old gates, schedules, board or other specialist files.

## Full continuum control and exact distinction
Units length ell=c/m_phys, time 1/m_phys, energy E0; u dimensionless. Local real field Lagrangian density (u_t²-u_x²)/2 - V(u). Equation u_tt-u_xx+V'(u)=0, positive energy density e=(u_t²+u_x²)/2+V(u) and current j=-u_t u_x satisfy e_t+j_x=0. V(u)=a²(1-cos(u/a)) with a>0 has the exact breather B=4a atan[(eta/w) sin(wt) sech(eta x)], eta=sqrt(1-w²), 0<w<1. Direct substitution, or the known SG solution rescaled by a, gives the equation. At t=0, B=0 and B_t=4a eta sech(eta x), yielding E=16a² eta. Thus no independently selected unique frequency; a continuous family with same vacuum mass V''(0)=1. No prime or zeta data encoded.

Write N(u)=u-V'(u), so (d_tt-d_xx+1)u=N(u). For any exponentially localized smooth periodic solution with temporal harmonics j*w, define B_j(x)=(w/(2pi)) integral B exp(-ijwt) dt over one period, and spatial transform with exp(-ikx). Integrating by parts (boundary terms vanish) yields Nhat_j(k)=[1+k²-(jw)²] Bhat_j(k). For every open channel |jw|>1, on-shell k=+/-sqrt((jw)²-1) gives Nhat_j(k)=0 exactly. It does NOT require N_j(x)=0. This explains the precise failure of extrapolating P-Z54 separable-source obstruction to a deformable continuum: the on-shell zeros can depend on harmonic and on spatial geometry. It is a necessary source identity for periodic localized solutions, not a sufficient existence proof. In SG existence is separately established by the explicit breather. The continuum supports open odd harmonics at j>=3 for w=.8, even though exact B has no outgoing radiation. Harmonics are integer multiples of w, not logarithmic prime spacings.

## Independently changed constitutive law
With a=1, replace V by V+eps Q, eps>0. Set z=1-cos u. Q_periodic=z³; Q_power=u^6/8; Q_random=z³(1+sum_{j=1}^3 w_j z^j), w_j positive normalized seeded random coefficients. All Q>=0; all Q=u^6/8+O(u^8), so mass, wave speed, cubic force and leading fifth-order force perturbation coincide across the three controls. Q is not a fit to any spectral data. Initial field and velocity identical across all perturbed models, hence E_init=9.6 exactly on R for w=.8. Distinct force laws away from zero may destroy exact source darkness; vacuum spectrum and leading small-field expansion do not uniquely fix radiation.

The first-order response is v_tt-v_xx+cos(B)v=-Q'(B), v(0)=v_t(0)=0. Free vacuum on-shell Fourier projection of Q'(B) is a frozen-profile diagnostic, not a quantitative radiation coefficient: the correct response is in the time-periodic breather background and includes the induced change of N(B). Do not infer nonexistence of every nearby breather or infinite-time decay from a quench. Energy escaping a finite aperture includes small reactive/tail terms; use signed flux and independent exterior energy balance rather than treating bath norm as radiation.

## Local executed evidence
Python NumPy/SciPy, exact code below. Frozen-shell projection 3 odd harmonics at w=.8: native N amplitude <=5.39e-17; off-shell at .8*k amplitudes .0362123,.00142374,.0000506193. Q' projections (periodic,power,random): j=3 (.725751,4.323303,1.477380), j=5 (.029108,.029356,.155064), j=7 (.000912,.000205,.017837). Nonzero diagnostic, not a distorted-wave scattering computation.

Autonomous field, periodic computational domain [-160,160), exact linear KG Fourier step + fourth-order symmetric nonlinear split. T=60, common 14 completed trajectories (seven pairs): exact SG plus six perturbations, N=1024,2048, dt=.1,.05; all asserted checks passed. For probe nearest |x|=20, refined exterior energy increase and integrated outward current, respectively:
|Q|eps|exterior|flux|
|---|---:|---:|---:|
|none|0|4.22745e-10|4.21400e-10|
|periodic|.001|3.50816e-5|3.50854e-5|
|periodic|.004|5.40417e-4|5.40400e-4|
|power|.001|.002358922|.002358712|
|power|.004|.028768561|.028768051|
|random|.001|.001151706|.001151696|
|random|.004|.019169824|.019169489|
Maximum relative energy drift at T=60 <=1.10646e-5 coarse, <=6.94795e-7 fine. Maximum refined abs flux balance error <=5.10e-7. Maximum relative refinement discrepancy on perturbed escaped energy .009179 (baseline tiny and not included). At eps=.001, power/periodic exterior energy ratio 67.24, random/periodic 32.83, despite matching the vacuum linear dispersion and leading perturbation. With eps increased fourfold, periodic escaped energy grows by 15.4x, power by 12.2x, random by 16.6x; no uniform asymptotic rate asserted. Difference from exact unperturbed field at T=60 is sometimes large due to phase drift; not a norm of pure radiation. Initial preparation is a known breather, not autonomous formation.

An initial longer run timed out after 10 completed trajectories (4 exact, 5 periodic, 1 coarse power); the 10th output preceded its assertions and is not included in the verified count. Completed exact controls T=100 a=1,1.2 at N2048/4096 dt=.05/.025 gave refined L² phase-space error 1.884e-5/2.261e-5, relative energy drift 4.35e-8 and exterior increase 8.10e-10/1.17e-9. Completed periodic eps=.001/.002/.004 coarse, endpoints fine, gave refined exterior energy .0000623681 and .000963327, coarse .000247088 at .002; both endpoint relative refinement errors <.000505 and refined flux discrepancy <3.5e-9. The timeout is a compute-budget limitation, not a physical failure. Shorter common T=60 experiment was deliberately selected afterward; no mixing T=100 and T=60 as comparable data. Simultaneous time/space refinement is not a rigorous continuum error bound, spectral periodicity allows recurrence later, and flux integration sampled every 5 time steps. No long-time or lab claim. True continuum finite propagation means boundary at 160 is beyond the observation interval from the localized core, apart from exponentially small initial tails; spectral discretization itself has nonlocal stencil.

Reproduction (same functions as executed; first run longer loop stopped as stated; shorter common loop fully executed):
~~~python
import numpy as np
from scipy.integrate import simpson
rng=np.random.default_rng(551204); weights=rng.uniform(.1,1,3); weights/=weights.sum()
def pv(u,kind):
    z=1-np.cos(u);s=np.sin(u)
    if kind=='periodic':return z**3,3*z*z*s
    if kind=='power':return u**6/8,3*u**5/4
    if kind=='random':
        j=np.arange(1,4);p=1+sum(w*z**i for i,w in zip(j,weights));dp=sum(i*w*z**(i-1) for i,w in zip(j,weights))
        return z**3*p,(3*z*z*p+z**3*dp)*s
    return np.zeros_like(u),np.zeros_like(u)
def run(kind,eps,N,dt,T=100,w=.8,a=1.):
    L=160.;dx=2*L/N;x=dx*(np.arange(N)-N//2);k=2*np.pi*np.fft.rfftfreq(N,dx);Om=np.sqrt(1+k*k)
    eta=np.sqrt(1-w*w);sech=1/np.cosh(eta*x);u=np.zeros(N);v=4*a*eta*sech
    n=round(T/dt);dt=T/n;z=2**(1/3);hs=np.array([1/(2-z),-z/(2-z),1/(2-z)])*dt
    rot=[(np.cos(Om*h),np.sin(Om*h),h/2) for h in hs]
    def kick(u):return u-a*np.sin(u/a)-eps*pv(u,kind)[1]
    def grad(u):return np.fft.irfft(1j*k*np.fft.rfft(u),n=N)
    def obs(u,v):
        ux=grad(u);dens=.5*(v*v+ux*ux)+2*a*a*np.sin(u/(2*a))**2+eps*pv(u,kind)[0]
        return dx*dens.sum(),dx*np.dot(mask,dens),-v[ip]*ux[ip]+v[im]*ux[im]
    ip=N//2+round(20/dx);im=N//2-round(20/dx);mask=np.ones(N);mask[im+1:ip]=0;mask[[im,ip]]=.5
    E0,out0,f=obs(u,v);flux=[f];err=0.;times=[0.]
    for i in range(n):
        for c,s,h in rot:
            v+=h*kick(u);U=np.fft.rfft(u);V=np.fft.rfft(v)
            u=np.fft.irfft(c*U+s/Om*V,n=N);v=np.fft.irfft(c*V-s*Om*U,n=N);v+=h*kick(u)
        if (i+1)%5==0 or i+1==n:
            E,out,f=obs(u,v);err=max(err,abs(E/E0-1));flux.append(f);times.append((i+1)*dt)
    integ=simpson(flux,x=times);B=4*a*np.arctan(eta/w*np.sin(w*T)*sech)
    Bt=4*a*eta*np.cos(w*T)*sech/(1+(eta/w*np.sin(w*T)*sech)**2)
    errfield=np.sqrt(dx*np.sum((u-B)**2+(v-Bt)**2))
    return np.array([out-out0,integ,err,errfield,E0,abs(out-out0-integ)])
def shell(w=.8):
    eta=np.sqrt(1-w*w);x=np.linspace(-45,45,9001);t=np.arange(256)*2*np.pi/256
    B=4*np.arctan(eta/w*np.sin(t[:,None])/np.cosh(eta*x)[None,:]); native=B-np.sin(B)
    for h in [3,5,7]:
        k=np.sqrt((h*w)**2-1);phase=np.exp(-1j*h*t);sp=np.cos(k*x)
        def project(F):return abs(simpson(np.mean(phase[:,None]*F,axis=0)*sp,x=x))
        p=project(native);q=[project(pv(B,s)[1]) for s in ['periodic','power','random']]
        off=abs(simpson(np.mean(phase[:,None]*native,axis=0)*np.cos(.8*k*x),x=x))
        print('shell',h,p,q,'off',off,flush=True);assert p<1e-10 and off>1e-8
if __name__=='__main__':
    shell();print('weights',weights)
    for kind in ['power','random','none','periodic']:
        for eps in ([0.] if kind=='none' else [.001,.004]):
            r=run(kind,eps,1024,.1,T=60);rr=run(kind,eps,2048,.05,T=60)
            print(kind,eps,r,rr,'relref',abs(rr[0]/r[0]-1),flush=True)
            assert rr[2]<2e-5 and rr[5]<max(1e-8,.02*rr[0])
            if eps: assert abs(rr[0]/r[0]-1)<.08
    # optional longer completed exact/periodic subset:
    # for a in [1.,1.2]:
    #     for N,dt in [(2048,.05),(4096,.025)]:
    #         r=run('none',0,N,dt,a=a);assert r[2]<2e-5 and r[3]<.002;print(r)
    # for eps in [.001,.002,.004]:
    #     r=run('periodic',eps,2048,.05);assert r[2]<2e-5 and r[0]>0;print(r)
    #     if eps in [.001,.004]:
    #         rr=run('periodic',eps,4096,.025);assert rr[2]<2e-5 and abs(rr[0]/r[0]-1)<.08
    #         assert rr[5]<max(1e-8,.02*rr[0]);print(rr)
~~~

Physical experiment: calibrate a 1D nonlinear transmission medium's vacuum wave speed, gap and small-amplitude constitutive coefficients, then compare higher-order restoring forces at fixed initial localized energy/shape. Measure time-resolved field and signed power at two symmetric apertures, independently calibrating damping and boundary reflections; compare exact SG control and nonintegrable controls. The predicted distinction is constitutive dependence of escaped energy even when the linear propagation and leading nonlinear coefficients agree. It does not demonstrate a universal arithmetic law or rule out all other physical mechanisms. The exact SG example decisively falsifies only the extrapolation that open harmonics always imply radiation; this is known, not a substantial new fundamental discovery.

RESUME HERE: manager audit requested for on-shell identity, energy balance and same-vacuum-law comparison; next step if distinct from peer work, solve the actual time-periodic linearized scattering problem (cos B) to predict finite aperture leakage from independent perturbation without the frozen-profile Born substitution, compare measured first-order field at small eps. Seek an independently formed structure rather than a prescribed SG breather if pursuing a logarithmic spectrum. G1 arithmetic estimate still unpaid, P1 open. No routine notification.
