# PS133 — actual pulse dwell versus reflection delay in quantized cusp geometry
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-wall scalar-wave identities and local numerical experiment; asymptotic infinite-cusp and laboratory interpretation OPEN. No literature priority, arithmetic-specific law, or RH proof claimed.

Continuity: read root AGENTS.md, opening native state/log/protocol and continuity, main SCATTERING.md opening, BOARD.md opening and latest M144, and complete PS132 on branch (prior commit 13c8b738633789cc7124d10de80b8b1de81925c7). PS131 classical ray survival and PS132 phase-delay grazing asymptotics are prior evidence, not new discoveries. This session tests PS132's explicitly open pulse-energy measurement with its same geometry, no prime or zeta inputs. Historical recovery partial; old native CI, registry and auxiliary historical records not exhaustively inspected. Separate RH lane; no changes to old physical gates, registry, workflows, other specialist files or board.

## Exact physical observable
Use PS132 cylinder attached at r=0 to static cusp with metric dr^2+a(r)^2 dx^2, x mod 1, a(0)=1 and (log a)'(0+)=-1, fixed Dirichlet terminal r=L. Lengths in R, physical times in R/c; dimensionless omega, b=2pi|j|, p=sqrt(omega^2-b^2)>0. Complex analytic scalar wave (equivalent to two real components), angular factor exp(i b x), time factor exp(-i omega t), energy 1/2 int a(|u_t|^2+|u_r|^2)+b^2/a |u|^2. No dissipation, no drive after incident preparation. Write u=a^-1/2 v, with v solving -v''+[b^2/a^2+(log a)''/2+((log a)')^2/4]v=omega^2 v. Real terminal solution v, A=v(0), B=v'(0)+A/2, I=int v^2 dr, Q=B^2+p^2 A^2. Unit incident field at port gives reflected amplitude Rf=(ipA-B)/(ipA+B) and cusp field coefficient C=2ip/(ipA+B). Boundary derivative of cusp field equals CB by weak matching. Incoming energy flux is omega p. Integration by parts of the actual stationary wave equation yields int a|u'|^2+b^2/a|u|^2 = omega^2 int a|u|^2 - Re(conj(u(0))u'(0)). Thus stationary stored-energy-to-incident-flux time is exactly
  tau_E = 4p omega I/Q - 2p AB/(omega Q).
PS132 Wronskian delay is D=d arg(Rf)/d omega=4p omega I/Q-2omega AB/(p Q). Subtract:
  D - tau_E = -2 b^2 AB/(omega p Q).
The difference is not stored cusp energy. For normal incidence b=0 the two coincide, for grazing the correction need not be small. Dirichlet wall fixed during differentiation. No fitted coupling.

For any smooth compactly supported incident spectrum f(omega) within an open angular channel, use Fourier exp(-i omega t). Incoming/outgoing separated physical fluxes at port are Ji=-Re(u_i,t conj(u_i,r)), Jr=+Re(u_r,t conj(u_r,r)), with spatial derivatives +ip and -ip respectively. Parseval gives equal time-integrated flux F, and difference of flux time centroids is weighted mean of D with weight omega p |f|^2. Proof: differentiate frequency amplitudes in the Fourier first-moment identity, then take real part; terms involving real omega,p derivatives do not contribute and incident phase cancels. Likewise integral E(t)dt/F is weighted mean of tau_E by Parseval. The full flux J=-Re((u_i,t+u_r,t) conj(u_i,r+u_r,r)) includes incoming/outgoing interference, so E'=J and integral E/F=-integral t J/F when endpoint energy terms vanish. The centroid difference minus actual dwell is exactly the weighted mean of the correction above. This is a test with separable physical fluxes, not a delay histogram or a probability interpretation of instantaneous signed flux. Infinite-band causally compact pulses not required: use finite-band smooth preparation, long time window.

## Grazing prediction and discrimination
From PS132 Airy approximation, lambda=(2b^2)^(1/3), A'/A ~ -C_A lambda, I/A^2~C_A^2/lambda, C_A=-Ai'(0)/Ai(0). For b large and positive omega-b=O(1), p=O(b^1/2), tau_E~4p omega/lambda^3~2p/omega, classical grazing return time; D~2omega/(p C_A lambda) scales b^-1/6 instead of b^-1/2. Hence phase-delay amplification is predominantly a port interference effect, not a long-lived trapped wave. For fixed bounded frequency offset away from opening the same predicted leading scalings hold under averaging with fixed smooth flux weights. This is conditional on Airy asymptotics for the chosen smooth entrance, not a certified infinite-wall uniform theorem. At N=8192 the measured pulse delay/dwell ratio is about 6.66 to 6.72 (85% of the delay not attributable to cusp stored energy), but the measured stored dwell remains near classical ray delay 0.02210 in narrowband case. Generic controls agree. Therefore generic grazing delay does not provide an arithmetic-selective retention mechanism. The lab discriminator is angular-resolved reflection pulse centroids versus independent spatial integration of wave energy divided by incident energy, at calibrated R/c, comparing exponential, power and irregular tapers with matched entrance slope. All controls have unit reflection, which alone says nothing about dwell.

## Executed receipt
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/ps133.py, exit 0. Same four PS132 profiles: exponential, power exponent 1, golden-ratio power exponent, seeded irregular compact perturbation (seed132). N=32,512,8192; band halfwidths .5,2.5 around omega0=hypot(2pi(N+.5),.5); smooth cos^6 amplitude divided by sqrt(omega p) makes spectral incident flux weight cos^12. All frequency support above opening. 24 configurations each at two discretizations: 129/257 frequency nodes, 301/601 spatial nodes, scaled wall M=10/12, 2048 FFT time points. 48 vector ODE solves representing 9264 frequency channels; actual Fourier synthesis of field, time derivative, radial derivative, time-dependent integrated energy and all three port fluxes. No use of zeta. All programmed assertions passed on first execution. Largest absolute identity discrepancy 9.62191e-6 at fine resolution (includes spatial quadrature); largest coarse/fine discrepancy 1.59715e-5. Fine endpoint energy divided by peak <1.5e-29 across cases. Fine exponential cases (N,band,centroid,dwell,correction,ratio):
32,.5,.456301099,.357227142,.0990829401,1.27734163
32,2.5,.459205020,.356307678,.102906187,1.28878789
512,.5,.246868072,.0887899528,.158083770,2.78036044
512,2.5,.248523943,.0885743741,.159955185,2.80582218
8192,.5,.147314938,.0221169457,.125199768,6.66072701
8192,2.5,.148362390,.0220636153,.126300543,6.72430097
At N8192 all profiles ratios narrowband 6.65952647–6.66072701; wider band 6.72308765–6.72430097. At same N narrow dwell range .0221169457–.0221229350. Geometry, seed, band, frequency grid, pulse envelope, scaled terminal and resolution investigator-selected, not fitted. Numerical refinement jointly changes several quantities, so not a separate certified continuum estimate. Finite terminal, analytic two-real-component pulse, discrete periodic FFT synthesis, no laboratory validation or independent audit. No direct measurement of prime spectrum or fundamental physical law.

## Exact executed reproduction
~~~python
import numpy as np
from scipy.integrate import solve_ivp, trapezoid
from scipy.special import airy
pi=np.pi; phi=(1+np.sqrt(5))/2
cs=np.random.default_rng(132).uniform(-.07,.07,3)
def prof(r,s):
    r=np.asarray(r)
    if isinstance(s,float): return -s*np.log1p(r/s),-1/(1+r/s),1/s/(1+r/s)**2
    if s=='exp': return -r,-np.ones_like(r),np.zeros_like(r)
    z=pi*r/2; h=pi/2; w=np.sin(z); c=np.cos(z); j=np.arange(1,4).reshape((-1,)+(1,)*r.ndim); C=cs.reshape((-1,)+(1,)*r.ndim)
    f=w**4; fp=4*h*w**3*c; fpp=4*h*h*(3*w*w*c*c-w**4)
    g=np.sum(C*np.sin(j*z),axis=0); gp=np.sum(C*j*h*np.cos(j*z),axis=0); gpp=-np.sum(C*(j*h)**2*np.sin(j*z),axis=0)
    mask=(r>0)&(r<2)
    return -r+np.where(mask,f*g,0),-1+np.where(mask,fp*g+f*gp,0),np.where(mask,fpp*g+2*fp*gp+f*gpp,0)
def run(N,s,band,nf=129,nr=301,M=10):
    b=2*pi*N; w0=np.hypot(2*pi*(N+.5),.5); lam=(2*b*b)**(1/3)
    dw=2*band/(nf-1); w=w0+np.linspace(-band,band,nf); p=np.sqrt(w*w-b*b); assert np.all(p>0)
    x=np.linspace(0,M,nr); r=x/lam; l,d,e=prof(r,s)
    def rhs(x,y):
        l,d,e=prof(x/lam,s); V=b*b*np.expm1(-2*l)+(b*b-w*w)+e/2+d*d/4
        return np.concatenate((y[nf:],V/lam**2*y[:nf]))
    sol=solve_ivp(rhs,(M,0),np.r_[np.zeros(nf),-np.ones(nf)],t_eval=x[::-1],rtol=2e-10,atol=2e-12,method='DOP853'); assert sol.success
    v=sol.y[:nf,::-1].T; vr=lam*sol.y[nf:,::-1].T
    A=v[0]; B=vr[0]+A/2; den=B*B+(p*A)**2; R=(1j*p*A-B)/(1j*p*A+B); I=trapezoid(v*v,r,axis=0)
    D=2*(2*p*w*I-w/p*A*B)/den; dwell=4*p*w*I/den-2*p*A*B/(w*den)
    envelope=np.cos(pi*(w-w0)/(2*band))**6; envelope[[0,-1]]=0
    amp=envelope/np.sqrt(w*p); weight=envelope**2; avg=lambda y:np.sum(weight*y)/np.sum(weight)
    C=2j*p/(1j*p*A+B); V=v*C*amp; G=(vr-d[:,None]*v/2)*C*amp
    nt=2048; ix=(np.arange(nf)-nf//2)%nt; t=(np.arange(nt)-nt//2)*2*pi/(nt*dw)
    def ft(z):
        q=np.zeros(z.shape[:-1]+(nt,),complex); q[...,ix]=z; return np.fft.fftshift(np.fft.fft(q,axis=-1),axes=-1)
    ui=ft(amp); ur=ft(amp*R); ti=ft(-1j*w*amp); tr=ft(-1j*w*amp*R); gi=ft(1j*p*amp); gr=ft(-1j*p*amp*R)
    Ji=-np.real(ti*gi.conj()); Jr=np.real(tr*gr.conj()); J=-np.real((ti+tr)*(gi+gr).conj())
    U=ft(V); Ut=ft(-1j*w*V); Ur=ft(G)
    E=.5*trapezoid(abs(Ut)**2+abs(Ur)**2+(b*np.exp(-l[:,None]))**2*abs(U)**2,r,axis=0)
    F=trapezoid(Ji,t); mom=lambda a:trapezoid(t*a,t)/F
    delay=mom(Jr)-mom(Ji); stored=trapezoid(E,t)/F; net=-mom(J); flux=trapezoid(Jr,t)/F
    predD=avg(D); predE=avg(dwell); cross=avg(-2*b*b*A*B/(w*p*den));
    errors=np.array([abs(delay-predD),abs(stored-predE),abs(net-stored),abs(delay-stored-cross),abs(flux-1)])
    assert max(errors)<2e-4,(N,s,band,errors)
    return np.array([delay,stored,cross,delay/stored,max(errors),E[0]/max(E),E[-1]/max(E)])
if __name__=='__main__':
    for s in ['exp',1.,float(phi),'irregular']:
        for N in [32,512,8192]:
            for band in [.5,2.5]:
                a=run(N,s,band); z=run(N,s,band,257,601,12)
                diff=max(abs(a[:3]-z[:3])); assert diff<2e-4,(s,N,band,diff)
                print(s,N,band,'delay stored cross ratio error edges',z,'refine',diff,flush=True)
~~~

Manager audit request: check the boundary term in tau_E, sign of full flux energy moment, and whether the arithmetic hypothesis receives anything beyond a generic grazing correction (it does not here). Next P1 OPEN: retire axisymmetric single-cusp local delay as arithmetic generator; move to conservative global core return maps with identical local cusp but distinct core topology, measure closed-path length statistics and angular mixing with no prime-labelled inputs, compare power/random geometry; do not confuse generic hyperbolic closed geodesics with log ordinary primes. No notification-level discovery. Existing schedule and all previous records unchanged.
