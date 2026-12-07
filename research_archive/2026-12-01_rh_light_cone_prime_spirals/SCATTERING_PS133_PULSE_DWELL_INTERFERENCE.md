# PS133 — actual pulse dwell versus reflected energy centroid
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-wall identities; numerical pulse reconstruction executed locally; infinite-domain Airy extrapolation and lab validation OPEN. No claim of literature priority.

Continuity: root AGENTS, opening native state/log/protocol and continuity, SCATTERING.md (PS2/4 and pulse overlap), latest board M145 and PS132 read. PS4 already reconstructed outgoing pulses in a different mode conversion model; PS132 separated a phase-delay port term from a Wronskian integral, but did not reconstruct stored energy or pulse current. Source PS132: b147d921fbed65d4511f988952a7acb81e520261. No old gates, registry, workflow or board edits. Full historical transcript, native CI and other archive files not exhaustively recovered. This is separate from M145 breathing dynamics.

## Exact finite-wall physical identity
Same actual scalar field metric dr^2+a(r)^2 dx^2, x mod 1, cylindrical port a=1 and cusp a(0)=1, (log a)'(0+)=-1, Dirichlet at L. Time units R/c, length R. For angular b=2pi j, omega>b, p=sqrt(omega^2-b^2), write u=a^-1/2 v. Real terminal solution has A=v(0), B=v'(0)+A/2, I=int v^2 dr. Set Q=B^2+p^2 A^2. Physical matching gives R=(ipA-B)/(ipA+B), C=2ip/(ipA+B), cusp field C a^-1/2 v for unit incident displacement. This gives |R|=1. At fixed physical wall, Wronskian derivative A B_omega-B A_omega=2omega I yields D=d arg R/domega=(4p omega I-2omega AB/p)/Q (PS132).
Integrating the physical radial equation by parts gives int a|u_r|^2+b^2/a |u|^2=omega^2 int a|u|^2-AB for u=a^-1/2 v (real). The physical energy of complex analytic harmonic field is |C|^2(2omega^2 I-AB)/2, incident flux omega p. Both would be halved for time-averaged real harmonic field. Hence energy dwell
E=(4p omega I-2p AB/omega)/Q
and exactly
D-E= -2 b^2 AB/(omega p Q).
The extra port term in PS132 is not precisely the whole difference between D and energy dwell, since physical energy also has a boundary contribution. At b=0 the difference vanishes for a lossless fixed wall with open port; no claim about open transmitting cusp. At near grazing AB<0, D>E. For the exponentially tapered geometry and all tested smooth controls with same entrance slope, leading Airy prediction from PS132 gives B/A~-c0 lambda, I/A^2~c0^2/lambda, lambda=(2b^2)^(1/3), c0=-Ai'(0)/Ai(0). At fixed detuning omega-b>0, E~4p omega/lambda^3=2p omega/b^2~2p/omega, while D~2omega/(p c0 lambda). So E=O(b^-1/2), D=O(b^-1/6), and D/E grows as b^(1/3). This is a statement about an entrance-layer asymptotic, not a proven infinite-cusp uniform error estimate. No arithmetic-dependent constant.

For smooth compact frequency support strictly above b, take incident f(omega)=g(omega)/sqrt(omega p). Reconstruct analytic fields using exp(-i omega t). Define inward separated incident flux J_i=-Re(u_it conjugate(u_ir)), outward separated reflection J_o=Re(u_ot conjugate(u_or)), and combined interference inward flux J_x=-Re(u_it conjugate(u_or)+u_ot conjugate(u_ir)). E_store(t)=1/2 int a(|u_t|^2+|u_r|^2)+a^-1|u_x|^2. Local energy conservation gives dE_store/dt=J_i-J_o+J_x, and int J_x dt=0 by Parseval (cross flux is imaginary at fixed omega). The first-moment identity is int E_store dt = int t(J_o-J_i-J_x)dt provided boundary term t E_store tends to zero. Parseval also gives int E_store/int J_i = weighted mean of E with weight |g|^2. Fourier differentiation for first moments gives reflected minus incident separated flux centroid = weighted mean of D: real part removes derivatives of real amplitude factors, leaving phase derivative. Thus int t J_x / int J_i = weighted mean of D-E. The cross flux need not be pointwise positive. No actual time delay can be inferred from unitarity alone; the excess centroid delay is a signed port-interference moment, not longer integrated residence inside the cusp. A reference plane away from the junction also adds propagation delay. Test with angular-resolved pulse, measure separately incident/reflected and total flux at junction, and integrate internal energy. No detector or material fit.

## Executed receipt
Local container OPENBLAS_NUM_THREADS=1 python /tmp/ps133.py, exit 0 twice (second run added interference flux moment check). Four geometries, three N each, two resolutions = 24 pulse reconstructions per run, 4608 individual frequency samples per run integrated in 24 vectorized backward ODE solves; not independent statistical samples. N=32,512,8192; fixed width +/-2 relative to omega_N=sqrt((2pi(N+1/2))^2+1/4), j=N, cos^4 spectral amplitude envelope. Fixed wall within each pulse at scaled x=8 or 10 (lambda depends on b only). All frequencies above threshold. Coarse nf=128,nx=257, FFT=1024, tol=1e-9; fine nf=256,nx=513, FFT=2048,tol=1e-11. Same PS132 profiles and seed. Direct spatial integral and time reconstruction separately compared with Wronskian identities; no separate initial-value PDE simulation. Pulse is bandlimited and longer than the delays, so measure centroids, not sharp travel-time fronts. FFT finite periodic window approximates all-time moments. All programmed assertions passed both runs. No preliminary failure.

Fine results in units R/c, columns separated-flux centroid, integrated dwell, interference moment, leading ray 2p/omega weighted, leading Airy prediction (rounded):
exp 32: .45895936 .35637461 .10258475 .34866194 .36559025
exp 512: .24838321 .08858653 .15979667 .08811964 .22785896
exp 8192: .14827336 .02206624 .12620712 .02204504 .14344545
power1 32: .46230720 .36097843 .10132877 .34866194 .36559025
power1 512: .24855805 .08874638 .15981167 .08811964 .22785896
power1 8192: .14828677 .02207222 .12621455 .02204504 .14344545
power phi 32: .46102831 .35921961 .10180870 .34866194 .36559025
power phi 512: .24849130 .08868534 .15980596 .08811964 .22785896
power phi 8192: .14828165 .02206994 .12621171 .02204504 .14344545
irregular 32: .45895995 .35637535 .10258459 .34866194 .36559025
irregular 512: .24838321 .08858653 .15979667 .08811964 .22785896
irregular 8192: .14827336 .02206624 .12620712 .02204504 .14344545

Fine maximum errors: unit reflection 4.44e-16; integrated separated flux 2.22e-15; direct spatial quadrature dwell 9.145e-11; pulse centroid vs weighted phase 1.360e-9; pulse dwell vs formula 9.145e-11; algebraic split 5.56e-17; cross moment vs split 2.64e-16; first-moment conservation 1.269e-9. Maximum coarse/fine change of first three observables 6.922e-9. At N8192 exp centroid/dwell=6.7194653, dwell/leading ray=1.000962, interference contributes about 85.1% of centroid delay. No finite numerical result implies asymptotic or arithmetic universality. Geometries, input pulse width, seed, frequency grid and wall margins investigator-selected. No fitted physical constants. Irregular perturbation is tiny in grazing entrance layer; not a statistically representative control. No direct lab validation, certified truncation or independent audit. These results eliminate treating excess grazing delay as genuine stored-energy lifetime, but are generic and not notification-level arithmetic discovery.

Manager audit request: check physical energy boundary term, current signs, first moment integration and Airy scaling; distinguish generic dwell from arithmetic scattering. RESUME HERE: retire this single-port grazing phase delay as an arithmetic generator; next compare coherent return paths on a nonseparable compact core attached to cusp, with identical local cusp and nonarithmetic core controls, and independently derived physical flux coupling. Check existing PS5/6 and later topology experiments before selecting model. No changes to schedules or other lanes.

## Reproduction (final executed script)
~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.special import airy
pi=np.pi; phi=(1+np.sqrt(5))/2
cs=np.random.default_rng(132).uniform(-.07,.07,3)
def profile(r,s):
    if isinstance(s,float): return -s*np.log1p(r/s),-1/(1+r/s),1/s/(1+r/s)**2
    if s=='exp' or not 0<r<2:return -r,-1.,0.
    z=pi*r/2; h=pi/2; w=np.sin(z); c=np.cos(z)
    f=w**4; fp=4*h*w**3*c; fpp=4*h*h*(3*w*w*c*c-w**4)
    j=np.arange(1,4); g=np.sum(cs*np.sin(j*z)); gp=np.sum(cs*j*h*np.cos(j*z)); gpp=-np.sum(cs*(j*h)**2*np.sin(j*z))
    return -r+f*g,-1+fp*g+f*gp,fpp*g+2*fp*gp+f*gpp

def run(N,s,nf=128,nx=257,L=8.,tol=1e-9,width=2.):
    b=2*pi*N; w0=np.hypot(2*pi*(N+.5),.5); lam=(2*b*b)**(1/3)
    off=np.arange(-nf//2,nf//2)*2*width/nf; dw=off[1]-off[0]; w=w0+off
    p=np.sqrt((w-b)*(w+b)); g=np.cos(pi*off/(2*width))**4; f=g/np.sqrt(w*p)
    def rhs(x,y):
        l,d,e=profile(x/lam,s); V=(b*b*np.expm1(-2*l)-(w-b)*(w+b)+e/2+d*d/4)/lam**2
        u,v=y.reshape(2,nf); return np.r_[v,V*u]
    x=np.linspace(0,L,nx); sol=solve_ivp(rhs,(L,0),np.r_[np.zeros(nf),-np.ones(nf)],t_eval=x[::-1],rtol=tol,atol=tol*0.01,method='DOP853'); assert sol.success
    v,dx=sol.y[:,::-1].reshape(2,nf,nx); A=v[:,0]; B=lam*dx[:,0]+A/2; den=B*B+(p*A)**2
    R=(1j*p*A-B)/(1j*p*A+B); C=2j*p/(1j*p*A+B)
    I=simpson(v*v,x=x,axis=1)/lam
    D=(4*p*w*I-2*w/p*A*B)/den
    E=(4*p*w*I-2*p/w*A*B)/den
    P=-2*b*b/(w*p)*A*B/den
    r=x/lam; l,d,e=np.array([profile(z,s) for z in r]).T
    U=f[:,None]*C[:,None]*v
    Ut=-1j*w[:,None]*U; Ur=f[:,None]*C[:,None]*(lam*dx-d[None,:]*v/2); Ux=1j*b*np.exp(-l)[None,:]*U
    Eint=simpson(abs(Ut)**2+abs(Ur)**2+abs(Ux)**2,x=r,axis=1)/2
    weight=g*g; avg=lambda y: np.sum(weight*y)/np.sum(weight)
    M=1024 if nf==128 else 2048
    t=np.arange(-M//2,M//2)*2*pi/(M*dw)
    def fft(a):
        z=np.zeros((M,)+a.shape[1:],complex); z[M//2-nf//2:M//2+nf//2]=a
        return np.fft.fftshift(np.fft.fft(np.fft.ifftshift(z,axes=0),axis=0),axes=0)*dw/(2*pi)
    jin=-np.real(fft(-1j*w*f)*np.conj(fft(1j*p*f)))
    jout=np.real(fft(-1j*w*f*R)*np.conj(fft(-1j*p*f*R)))
    ti=np.sum(t*jin)/sum(jin); to=np.sum(t*jout)/sum(jout); delay=to-ti
    cross=-np.real(fft(-1j*w*f)*np.conj(fft(-1j*p*f*R))+fft(-1j*w*f*R)*np.conj(fft(1j*p*f)))
    stored=simpson(abs(fft(Ut))**2+abs(fft(Ur))**2+abs(fft(Ux))**2,x=r,axis=1)/2
    dwell=sum(stored)/sum(jin)
    err=max(abs(abs(R)-1)); fl=abs(sum(jout)/sum(jin)-1); direct=abs(np.sum(Eint)/np.sum(weight)-avg(E)); phase=abs(delay-avg(D)); st=abs(dwell-avg(E)); split=abs(avg(D)-avg(E)-avg(P))
    crosserr=abs(np.sum(t*cross)/sum(jin)-avg(P)); balance=abs(np.sum(t*(jin-jout+cross))/sum(jin)+dwell)
    assert abs(sum(cross)/sum(jin))<1e-12 and crosserr<2e-5 and balance<2e-5
    assert err<1e-12 and fl<1e-12 and split<1e-11 and direct<2e-5 and phase<2e-5 and st<2e-5,(N,s,direct,phase,st)
    ray=avg(2*p/w); c=-airy(0)[1]/airy(0)[0]; pred=avg(2*w/(p*c*lam))
    return np.array([delay,dwell,avg(P),ray,pred,err,fl,direct,phase,st,split,crosserr,balance])
if __name__=='__main__':
    allrows=[]
    for s in ['exp',1.,float(phi),'irregular']:
        for N in [32,512,8192]:
            a=run(N,s); z=run(N,s,256,513,10.,1e-11)
            assert max(abs(a[:3]-z[:3]))<3e-5
            allrows.append(np.r_[z, max(abs(a[:3]-z[:3]))]); print(s,N,'delay,dwell,port,ray,airy',z[:5], 'ratio',z[0]/z[1], 'errors',z[5:], 'refine',allrows[-1][-1],flush=True)
    print('MAX ERRORS',np.max(allrows,axis=0)[5:])
~~~
