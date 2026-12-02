# P-U10 — rotating nonlocal wave branches, 2026-12-02 UTC
URT Spiral Structure lane, physics-first. Read root AGENTS, docs/CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), manager BOARD P-M10 (c587efd534f8c7af18ef78d7f5d66f929ea09b6b), previous lane URT_SPIRALS_P_U9.md (commit c692b9ed78f950fbfd844c5480ab446b13af2dd0). Board still asks reciprocal nonlocal motion; U9 already executed that experiment, so advance to stationary relative configurations instead of repeating it. Earlier U8 uniform-force obstruction and U9 orbital/detuning results preserved. No other files or gates changed. Full historical conversations not separately recovered. Status: exact model derivations, local finite numerical experiment; physical identification OPEN. Manager handoff at end.

## Physical hypothesis and exact scaling
Can a reciprocal nonlocal optical medium autonomously select stable rotating relative configurations and dimensionless spectral ratios that survive material/preparation changes? No zeta, prime, golden phase or fitted pitch in the dynamics. U9 dimensionless model: i u_j,z=−Delta u_j/2−g n u_j; (1−ell² Delta)n=sum |u_j|²; component norms 1. Longitudinal coordinate is propagation, not physical clock time. On the infinite plane the change x=ell y, z=ell² tau, u_j=ell^(−1) v_j, n=ell^(−2) N removes ell entirely at fixed dimensionless g and norm. J=sum <u,L_z u> is unchanged. Consequently frequencies scale exactly ell^(−2); ratios independent of ell alone do not demonstrate selection. The independent dimensionless coupling g and prepared angular momentum J remain. Physical angular frequency per propagation length scales 1/(k0 (physical response length)^2). This is a conditional optical prediction, not a fundamental law.

## Self-consistent Gaussian restricted action
Each component density is exp(−|x−c_j|²/w_j²)/(pi w_j²), opposite centers at separation r, equal mass, tangential centroid velocities ±J/r. Quadratic phases supply width velocities, giving reduced radial/width kinetic T=(rdot²/4)+(wdot1²+wdot2²)/2, after eliminating cyclic orientation at fixed J. The reduced moment of inertia is r²/2 and theta_dot=2J/r². Energy at zero radial and width velocities:
 E=1/(2w1²)+1/(2w2²)+J²/r²−g/2 [C(w1²/2,0)+C(w2²/2,0)+2C((w1²+w2²)/4,r)]
 C(a,r)=1/(4pi) integral_0^infty exp(−t−r²/[4(a+ell²t)])/(a+ell²t) dt.
Derived by Fourier transform of Gaussian densities and Laplace representation of (1+ell²|k|²)^−1. This is the exact energy on the restricted ansatz, not a PDE stationary solution. At stationary q=log(r,w1,w2), squared small oscillation frequencies in this restriction are eigenvalues of B Hess_q(E) B with B=diag(sqrt(2)/r,1/w1,1/w2). Negative eigenvalue is instability *within the restriction*, positive eigenvalues do not imply full-wave stability. Angular phase and common translation neutral directions removed. The usual rigid power-law control U=−a/r^p has radial/orbital ratio squared 2−p (U9); width-mode coupling now adds two internal modes.

Local Python NumPy/SciPy quadrature, root and Hessian executed. 240-point Gauss-Legendre in log t between −30 and 6; three independent adaptive quadratures differed at most 2.25e−14 for specified test points. Not interval-certified roots. Multiple starts search for small/large radius branches, not complete branch enumeration. At g=100,ell=2:
|J|small r|width|angular frequency|three frequency squares / angular frequency squared|large r|lowest large-branch ratio squared|
|---|---|---|---|---|---|---|
|1|.978360|.674148|2.089454|1.838602,2.528335,3.746150|14.880432|−4.984860|
|2|1.794655|.781941|1.241933|1.780058,2.985294,3.637122|10.313574|−2.718441|
|2.5|2.372550|.802889|.888259|1.314058,4.896160,5.203803|8.453153|−1.799743|
|3|3.489430|.792763|.492768|.610118,17.292564,17.325950|6.311585|−.749269|
At g=80, J=2.5 inner omega=.610747, frequency ratios squared 1.049667,5.807877,6.063200; g=120 omega=1.165247, ratios 1.464635,4.531896,4.859572. At fixed g=100 and J=2.5 changing ell from 2 to 1.5 gives omega=1.579126, to 2.5 gives .568486, confirming exact scaling numerically. Eight seeded positive reciprocal random kernel mixtures (weighted sum of two screened kernels, lengths U[1,3], weight U[.15,.85], same J=2.5,g=100): inner angular frequency range .484249–1.834894, smallest squared ratio .976884–1.313816, second 4.896902–6.271624, third 5.204495–6.495169. No arithmetic target used. Frequencies smoothly variable, no isolated golden value selected by this restricted model. Root search residuals typically <1e−9; no roots found by these starts at J=4, not a nonexistence certificate.

## Full wave check: restricted stability is not sufficient
Launch Gaussian stationary branches in full U9 PDE, fixed J by v=J/r (including ±5% radial perturbations). Periodic L=32, N=128, dt=.02, with N=192 dt=.01 refinements. Strang splitting; sample every .2. Rotating-frame equation would be [−Delta/2−g n−omega L_z]u=mu_j u. Initial residual after subtracting component Rayleigh quotients in RMS norm is .351916,.303294,.257783 for J=2,2.5,3 respectively: not exact stationary solutions. Stop edge mass >.005 or high spectral mass >.005 or relative energy drift >.02. Finite square breaks exact angular symmetry; angular momentum drift reported rather than concealed.
- J=2 inner: min r=.066794, stop z=10.8 edge, width 2.3136. Centroid angle winding unreliable when separation nearly vanishes.
- J=2.5 inner: min r=.079969, stop z=10.2 edge, widths 2.852. Fine min r=.079226, stop z=10, widths 2.816. ±5% radial initial perturbations at same J likewise approach r<.117 and broaden (edge stop).
- J=3 inner: z=24, min=end r=1.743886 vs initial 3.489430, 2.178894 turns, widths 1.7502. Fine r=1.745461, 2.178539 turns, widths 1.7496 and 1.7493. Fine max sampled relative norm drift 1.14e−12, energy drift 1.10e−5, angular momentum drift 1.42e−2, edge .001576. These are transient orbits, not persistent separation or a stable stationary state.
- J=3 outer, ±5% radial perturbations: inward r0=5.996006 ->4.662109 at z=16, outward 6.627164 ->7.373847. Consistent with restricted radial instability, not a PDE eigenvalue calculation.
9 full-wave runs, including 2 refinements. No claim of full stationary solver convergence or full Bogoliubov spectrum. Large width change despite restricted Hessian positivity is an actual failure of using that Gaussian variational stability as physical evidence. The finite simulation does not exclude better prepared non-Gaussian branches.

## Exact far-field obstacle to a gap-protected rotating spectrum
In an infinite unconfined plane, a localized rotating configuration with Omega≠0 is embedded in radiation channels. For angular harmonic exp(i m theta), the free rotating-frame operator H0−Omega L_z, H0=−Delta/2, has continuum [−Omega m,infty). Union over all integers m is the entire real line. This follows from the radial Bessel transform, or by Weyl sequences of annular outgoing/incoming radial wave packets far from the localized potential. For every real mu choose integer m with mu+Omega m>0. For bounded localized n, far-field packets still give the same essential spectral inclusion; indeed all real energies are in essential spectrum of the single-particle rotating operator. On the angular channel the asymptotic radial wavenumber is sqrt(2(mu+Omega m)); evanescent only if that argument is negative. Localized rotating states are not excluded (embedded eigenvalues, symmetry-protected states, harmonic sectors), and this argument is not a linearized two-component stability theorem. But an ordinary free-space spectral gap cannot protect a generic rotating two-lobe configuration. Truncating the angular spectrum or finite box can produce spurious apparent gaps. Physical test: monitor radiation at angular sidebands and grow transverse aperture, measure independently calibrated ell, g and J, compare observed rotation rate and internal width sidebands with above scaling; do not identify outgoing modes with RH zeros. This is a falsifiable conditional model prediction. For genuine protected mode selection a new mechanism would be needed, e.g. local physical confinement or symmetry, independently motivated rather than imposed arithmetic.

## Reproduction
Local execution, no CI or external laboratory evidence. Code below consolidates exact executed routines, reports all recorded diagnostics. Run with OPENBLAS_NUM_THREADS=1 python file.py. 
~~~python
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import root
from scipy.linalg import eigvalsh
from scipy.integrate import quad
v,w=roots_legendre(240);v=18*v-12;w=18*w;t=np.exp(v);w=w*t*np.exp(-t)/(4*np.pi)
def C(a,r,ell):
    z=a+ell*ell*t
    return np.sum(w*np.exp(-r*r/(4*z))/z)
def E(q,J,g,ell):
    r,a,b=np.exp(q)
    return .5/a**2+.5/b**2+J*J/r**2-g/2*(C(a*a/2,0,ell)+C(b*b/2,0,ell)+2*C((a*a+b*b)/4,r,ell))
def grad(q,J,g,ell,h=2e-5):
    eye=np.eye(3)*h
    return np.array([(E(q+d,J,g,ell)-E(q-d,J,g,ell))/(2*h) for d in eye])
def hess(q,J,g,ell,h=2e-4):
    eye=np.eye(3)*h
    A=np.array([(grad(q+d,J,g,ell)-grad(q-d,J,g,ell))/(2*h) for d in eye]).T
    return (A+A.T)/2
def find(J,g,ell):
    out=[]
    for r in [1.2,2,3,4,6,9,12]:
        with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
            s=root(grad,np.log([r,.8,.8]),args=(J,g,ell),tol=1e-9)
        if s.success and np.linalg.norm(s.fun)<1e-7 and np.max(abs(s.x))<4 and all(np.linalg.norm(s.x-q)>1e-3 for q in out):out.append(s.x)
    return sorted(out,key=lambda q:q[0])
def metrics(q,J,g,ell):
    r,a,b=np.exp(q);B=np.diag([np.sqrt(2)/r,1/a,1/b]);om=2*J/r**2
    return r,a,b,om,eigvalsh(B@hess(q,J,g,ell)@B)/om**2,np.linalg.norm(grad(q,J,g,ell))
for g,ell in [(100,2),(80,2),(120,2),(100,1.5),(100,2.5)]:
    for J in [1,2,2.5,3,3.5,4]:
        for q in find(J,g,ell):print('branch',g,ell,J,metrics(q,J,g,ell))
for a,r,l in [(.32,0,2),(.32,2.4,2),(.32,14,2)]:
    x=quad(lambda t:np.exp(-t-r*r/(4*(a+l*l*t)))/(4*np.pi*(a+l*l*t)),0,np.inf,epsabs=1e-12)[0]
    print('quadrature',a,r,l,C(a,r,l),x);assert abs(C(a,r,l)-x)<1e-8
C0=C;rng=np.random.default_rng(20261202)
for j in range(8):
    lengths=rng.uniform(1,3,2);a=rng.uniform(.15,.85)
    C=lambda q,r,ell:a*C0(q,r,lengths[0])+(1-a)*C0(q,r,lengths[1])
    print('mixture',j,lengths,a,metrics(find(2.5,100,2)[0],2.5,100,2))
C=C0
def wave(J,g,ell,branch=0,perturb=0,N=128,dt=.02,T=24,L=32):
    q=find(J,g,ell)[branch];r,a,b=np.exp(q);r*=1+perturb;v=J/r;om=2*J/r**2
    dx=L/N;x=(np.arange(N)-N//2)*dx;X,Y=np.meshgrid(x,x,indexing='ij');Z=X+1j*Y
    k=2*np.pi*np.fft.fftfreq(N,dx);K2=k[:,None]**2+k[None,:]**2;D=np.exp(-.5j*dt*K2);A=1/(1+ell**2*K2)
    def response(rho):return np.fft.ifft2(A*np.fft.fft2(rho)).real
    u=np.array([np.exp(-((X-r/2)**2+Y**2)/(2*a*a)+1j*v*Y),np.exp(-((X+r/2)**2+Y**2)/(2*b*b)-1j*v*Y)])
    u/=np.sqrt(dx*dx*np.sum(abs(u)**2,axis=(1,2)))[:,None,None]
    def obs(u):
        rho=abs(u)**2;M=dx*dx*rho.sum(axis=(1,2));c=dx*dx*np.sum(rho*Z,axis=(1,2))/M
        W=np.sqrt(dx*dx*np.sum(rho*abs(Z-c[:,None,None])**2,axis=(1,2))/M)
        U=np.fft.fft2(u);gx=np.fft.ifft2(1j*k[None,:,None]*U);gy=np.fft.ifft2(1j*k[None,None,:]*U)
        J=dx*dx*np.sum(np.imag(np.conj(u)*(X*gy-Y*gx)));H=.5*dx*dx*(np.sum(abs(gx)**2+abs(gy)**2)-g*np.sum(rho.sum(axis=0)*response(rho.sum(axis=0))))
        edge=dx*dx*np.sum(rho[:,(abs(X)>.4*L)|(abs(Y)>.4*L)])/sum(M);hi=np.sum(abs(U)[:,K2>(.65*np.pi/dx)**2]**2)/np.sum(abs(U)**2)
        F=.5*np.fft.ifft2(K2*U)-g*response(rho.sum(axis=0))*u+1j*om*(X*gy-Y*gx)
        mu=dx*dx*np.sum(np.conj(u)*F,axis=(1,2))/M
        res=np.sqrt(dx*dx*np.sum(abs(F-mu[:,None,None]*u)**2)/sum(M))
        return M,c,W,J,H,edge,hi,res
    M,c,W,j0,h0,_,_,res0=obs(u);rec=[];err=np.zeros(5)
    for i in range(round(T/dt)+1):
        if i%max(1,round(.2/dt))==0 or i==round(T/dt):
            m,cc,ww,j,h,ed,hi,_=obs(u);d=cc[0]-cc[1];rec.append((i*dt,abs(d),np.angle(d),*ww))
            err=np.maximum(err,[np.max(abs(m/M-1)),abs(j-j0)/max(abs(j0),1),abs(h-h0)/max(abs(h0),1),ed,hi])
            if ed>.005 or hi>.005 or err[2]>.02:break
        if i==round(T/dt):break
        u*=np.exp(.5j*dt*g*response(np.sum(abs(u)**2,axis=0)));u=np.fft.ifft2(D*np.fft.fft2(u));u*=np.exp(.5j*dt*g*response(np.sum(abs(u)**2,axis=0)))
    rec=np.array(rec);ang=np.unwrap(rec[:,2])
    print('wave',J,g,ell,branch,perturb,N,dt,'r0,width,omega,res0',r,a,om,res0,'T',rec[-1,0],'r min/max/end',rec[:,1].min(),rec[:,1].max(),rec[-1,1],'turns',(ang[-1]-ang[0])/(2*np.pi),'width end',rec[-1,3:],'err',err,flush=True)
for J in [2,2.5,3]:wave(J,100,2)
wave(2.5,100,2,N=192,dt=.01)
for p in [-.05,.05]:wave(2.5,100,2,perturb=p)
for p in [-.05,.05]:wave(3,100,2,branch=1,perturb=p,T=16)
wave(3,100,2,N=192,dt=.01)
~~~

## Manager handoff / RESUME HERE
P1 OPEN. Restricted self-consistent branch and small oscillation calculation now executed; full stationary nonlinear rotating solution and its linearization not obtained. The finite ansatz fails as predictive stable profile, material/preparation controls vary the ratios, and infinite-plane rotating operator has no spectral gap. No independently generated arithmetic spectrum or substantial new fundamental law. Recommend retire this direct free-space two-lobe optical orbit as primary arithmetic generator (not universal no-go); manager to independently audit. Next single action, if board permits: test whether a *dynamical* finite transverse boundary supporting local wave energy can remove radiative channels and create robust dimensionless mode ratios, with no specified spiral geometry and with independent smooth/random boundary controls. Avoid duplicating separate vortex boundary lane (use optical guided wave response or a different explicitly assigned lane). Do not infer permanent stability from a finite run. No routine user notification. No schedule changes.
