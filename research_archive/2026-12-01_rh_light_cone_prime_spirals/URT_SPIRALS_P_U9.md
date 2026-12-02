# P-U9 — reciprocal nonlocal orbital dynamics, 2026-12-02 03 UTC
URT Spiral Structure lane, continuation supplement to URT_SPIRALS.md (preflight blob bf50a2e6001eb428c6db659af6937cd191b5e2bb). Manager board P-M9 blob 4dc838a31eb7c98e4e7b644fe98684870863676f assigns this precise experiment. Root AGENTS read, continuity blob 61459cfddab270c187cf628ed60b84749d290a0c read. Previous P-U8 local Kerr/common forcing obstruction remains intact. No Cathedral gate, old translation, board, peer file or workflow changed. Status: exact reduced-model derivations; finite executed numerical experiment; physical identification OPEN. No novel physical law or arithmetic spectrum.

## Hypothesis and action
Can mutual attraction mediated by a reciprocal transverse material response produce autonomous relative winding and select a stable golden/logarithmic rate? In two transverse dimensions use two distinguishable mutually incoherent paraxial envelopes u_j, density rho=sum |u_j|^2, and a quasistatic scalar material field n. Dimensionless longitudinal coordinate z=Z/(k0 w0^2), transverse x=X/w0, response length ell in units w0; choose coupling g via amplitude units (not fitted to arithmetic). Hamiltonian before elimination:
H= integral [sum |grad u_j|^2/2 + g(n^2+ell^2|grad n|^2)/2 -g n rho] dx.
For g>0 material cost positive, stationarity gives (1-ell^2 Delta)n=rho. Eliminating n yields H=kinetic-g integral rho n/2. Canonical field equations i u_j,z=-Delta u_j/2-g n u_j. Norm of each component, total momentum, angular momentum and H conserved in the ideal infinite isotropic plane by symmetries. The common medium can exchange momentum between components; total centroid remains inertial. Repulsive sign is a separate reduced Hamiltonian control, not a positive-cost real scalar with negative g in the displayed auxiliary-field action. Quasistatic elliptic response is not a causal relativistic theory; longitudinal propagation is not physical clock time. This is related to known nonlocal solitons and orbital angular momentum, not novelty: https://doi.org/10.1103/PhysRevE.73.066603 ; https://doi.org/10.1103/PhysRevA.88.043825 ; https://arxiv.org/abs/physics/0602174 . Those are context, not numerical receipts.

## Exact narrow-lobe approximation and logarithmic scattering
The screened Green function on the infinite plane is K0(r/ell)/(2 pi ell^2). For narrow rigid lobes of masses M1,M2 at separation r the cross energy is -C K0(r/ell), C=g M1 M2/(2 pi ell^2). Self energies constant only in rigid approximation. Let reduced mass mu=M1 M2/(M1+M2), scale distance by ell, time by ell sqrt(mu/C), angular momentum by ell sqrt(mu C). Dimensionless central potential U=-K0(r)+J^2/(2r^2). Radial and angular equations follow from conserved energy E=(r')^2/2+U and theta'=J/r^2. Circular solutions satisfy J^2=r^3 K1(r). Their linear radial oscillation frequency kappa and orbital frequency omega obey
    kappa^2/omega^2=2-r K0(r)/K1(r).
This follows from K1'=-K0-K1/r and U''=2K1/r-K0 at a circular orbit. Numerically the derivative vanishes at r=2.3867361349144054 (J^2=1.157453193394756); local stable and unstable circular radii exist, with continuous preparation dependence. No universal pitch. At r=.5,1,1.5,2,2.5,3,4 the ratio squared is respectively 1.72096229,1.30051606,.84382679,.37138448,-.10944865,-.59531313,-1.57581674. Generic attractive power control -a r^(-p), p>0, gives kappa^2/omega^2=2-p, stable for p<2, marginal p=2, unstable p>2. Repulsive central potential cannot balance centrifugal acceleration. All this follows without Fibonacci or prime inputs. In an escaping fixed-J trajectory r grows asymptotically linearly for E>0; theta accumulates finite angle, not unlimited log winding. Stable circular motion winds linearly in propagation, not in its logarithm.

At J^2=K1(1) the outer unstable circular orbit is r_b=4.64765605778934, E_b=.008495662259422136, omega=.03591673227661643, lambda=sqrt(-U''(r_b))=.05344994140693098. Reflected near-barrier orbit at E=E_b-delta, delta>0, has turning point r_t=r_b+sqrt(2delta)/lambda+O(delta). For round trip from a fixed outer radius, integrate 2 dr/sqrt(2(E-U)); the quadratic Taylor expansion gives dwell time -log(delta)/lambda+O(1), angle -omega log(delta)/lambda+O(1). Thus a logarithmic effect arises autonomously, but in *energy detuning*, not persistent log-time phase or an arithmetic sequence. The coefficient omega/lambda=.6719695350677976 varies with J. The same asymptotics follow for any smooth nondegenerate radial barrier (generic null). For relative detuning 10^-3,10^-4,10^-5,10^-6 numerical reflected angle from 2r_b is 5.719915856,7.266920787,8.814137818,10.361397463, and dwell 229.804034,272.794662,315.862211,358.940033. Successive angle difference tends to 1.54726 per decade vs predicted omega/lambda*log(10). Extra runs at 1e-7 and 1e-8 emitted quadrature subdivision warning, not relied on. The logarithmic slope is an independently measurable scattering prediction, not an RH criterion.

## Full envelope experiment (not rigid approximation)
Python NumPy/SciPy local container, actual execution of two batches. Periodic square L=32, N=128 dt=.025 and N=192 dt=.0125; time horizon z=12 except explicit diagnostic stops. ell=2; isolated unit-norm Gaussian relaxed by 400 imaginary-time steps of .04 with the nonlocal focusing model. No claim of exact stationary eigenmode. Two translated lobes start at x=+-1.75 with opposite tangential momenta. Compute initial cross force F from actual smoothed densities, choose v=sqrt(F r/2) times speed factor, not a fitted pitch. Component norm is one; total J initially r v. Matched local, repulsive and linear controls use the same prepared state, norm and initial J at g=40; energy differs, explicitly not an energy-matched comparison. Strang split-step exact density phase and diffraction steps. Stop if high spectral mass above .65 Nyquist radius or edge mass >.005 or relative H drift >.02; periodic domain breaks exact rotation symmetry. Sample every .25; results below are finite-window centroid distances and unwrapped centroid angle, not exact stable trajectories or laboratory data.

g=40 isolated rms width 1.37455236, F=.1758018506, matched v=.5546649787.
- nonlocal nominal: r_min=.69155649, r_end=.69155649, angle=3.93719208, final widths 2.529679,2.529723; fine r_end=.69147217, angle=3.93724387, widths 2.529655,2.529684. No persistent separated pair; width exceeds separation.
- local: stopped at z=.5, high spectral fraction .1963 and H drift 6.717; unresolved strong focusing, NOT certified collapse. No trajectory inference beyond stop.
- repulsive: stopped at z=4.75 edge fraction .00767, separation 8.27334, angle .78717; linear: stopped z=6.5 edge fraction .00697, separation 7.97651, angle 1.11790. Early outward separation is observable; not a claim of infinite-domain asymptotics from these runs.
- nonlocal speed .8: r_end=.24162355, angle=5.96869869, widths 2.42165; speed 1.2: r_end=5.77505525, angle=2.38460615, widths 2.5977. Preparation-dependent.

g=100 narrower isolated width .76443307, F=.4182482442, nominal v=.8555316636.
- nominal nonlocal: r_min=2.63862743, r_max=3.5, angle=6.98538500 (1.11 revolutions), final widths 1.28672 and 1.28659. Fine r_min=2.64021967, angle=6.98420140, widths 1.28559 and 1.28551. This is transient relative orbiting, not established stability or a universal pitch.
- speed .8: min separation .13887, stop z=10.75 on edge diagnostic, final width 2.7906; speed 1.2: r_end=12.95591557, angle=2.54465088, widths 1.0571. Not an attractor insensitive to preparation.
- nominal fine max sampled norm relative drift 4.76e-13, H drift/max(|H0|,1)=1.17e-5, J drift/max(|J0|,1)=5.97e-4, edge fraction 2.23e-4, high spectral fraction 1.84e-13. At g=40 nominal fine analogous errors 4.47e-13,2.16e-6,7.30e-4,6.11e-4,4.30e-19. Conservation checks are numerical not interval certificates. 11 completed/diagnostically stopped runs, two refinement pairs. No golden or RH phase imposed; no arithmetic spectrum extracted from transient centroids. No random initial velocity run claimed; generic power-law and matched sign controls suffice for this scoped comparison.

## Reproduction
Below is the executed algorithm consolidated from two scripts (g=40 and g=100); the only changes are parameterizing g and retaining detunings through 1e-6 to avoid the warned tail. Use OPENBLAS_NUM_THREADS=1 python file.py. Requires numpy scipy.
```python
import numpy as np
from scipy.special import k0,k1
from scipy.optimize import brentq
from scipy.integrate import quad
f=lambda r:r**3*k1(r)
rmax=brentq(lambda r:2*k1(r)-r*k0(r),1,5)
print('rmax',rmax,'L2max',f(rmax))
for r in [.5,1,1.5,2,2.5,3,4]:
    print('point',r,'L2',f(r),'ratio2',2-r*k0(r)/k1(r))
J2=f(1.); rb=brentq(lambda r:f(r)-J2,rmax,20)
U=lambda r:J2/(2*r*r)-k0(r)
Eb=U(rb); om=np.sqrt(J2)/rb**2; lam=np.sqrt(k0(rb)-2*k1(rb)/rb)
print('saddle',rb,Eb,om,lam,om/lam)
for eps in [1e-3,1e-4,1e-5,1e-6]:
    E=Eb*(1-eps); rt=brentq(lambda r:U(r)-E,rb,30,xtol=1e-14)
    def integrand(u,angle):
        r=rt+u*u; de=E-U(r)
        if u<1e-6 or de<=0: val=2/np.sqrt(-2*(-J2/rt**3+k1(rt)))
        else: val=2*u/np.sqrt(2*de)
        return val*(np.sqrt(J2)/r**2 if angle else 1.)
    end=np.sqrt(2*rb-rt)
    print('scatter',eps,2*quad(lambda u:integrand(u,True),0,end,epsabs=1e-7)[0],2*quad(lambda u:integrand(u,False),0,end,epsabs=1e-7)[0])
def run(N=128,dt=.025,mode='nonlocal',T=12.,speed=1.,g=40.):
    L=32.; ell=2.; dx=L/N; x=(np.arange(N)-N//2)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); Z=X+1j*Y
    k=2*np.pi*np.fft.fftfreq(N,dx); K2=k[:,None]**2+k[None,:]**2; D=np.exp(-.5j*dt*K2); A=1/(1+ell**2*K2)
    def response(rho,A=A):return np.fft.ifft2(A*np.fft.fft2(rho)).real
    q=np.exp(-(X*X+Y*Y)/2).astype(complex); q/=np.sqrt(dx*dx*np.sum(abs(q)**2)); di=.04; Di=np.exp(-.5*di*K2)
    for j in range(400):
        q*=np.exp(.5*di*g*response(abs(q)**2));q=np.fft.ifft2(Di*np.fft.fft2(q));q*=np.exp(.5*di*g*response(abs(q)**2));q/=np.sqrt(dx*dx*np.sum(abs(q)**2))
    w=np.sqrt(dx*dx*np.sum(abs(Z)**2*abs(q)**2)); r=3.5
    def shift(q,a):return np.fft.ifft2(np.fft.fft2(q)*np.exp(-1j*k[:,None]*a))
    q1,q2=shift(q,r/2),shift(q,-r/2); n2=response(abs(q2)**2); grad=np.fft.ifft2(1j*k[:,None]*np.fft.fft2(n2)).real
    F=-g*dx*dx*np.sum(abs(q1)**2*grad); v=np.sqrt(F*r/2)*speed
    u=np.array([q1*np.exp(1j*v*Y),q2*np.exp(-1j*v*Y)])
    if mode=='repulsive':g=-g
    if mode=='local':A=np.ones_like(A)
    if mode=='linear':g=0.
    def obs(u):
        rho=abs(u)**2; M=dx*dx*rho.sum(axis=(1,2)); c=dx*dx*np.sum(rho*Z,axis=(1,2))/M
        W=np.sqrt(dx*dx*np.sum(rho*abs(Z-c[:,None,None])**2,axis=(1,2))/M)
        U=np.fft.fft2(u); gx=np.fft.ifft2(1j*k[None,:,None]*U); gy=np.fft.ifft2(1j*k[None,None,:]*U)
        jx=np.imag(np.conj(u)*gx);jy=np.imag(np.conj(u)*gy)
        H=.5*dx*dx*(np.sum(abs(gx)**2+abs(gy)**2)-g*np.sum(rho.sum(axis=0)*response(rho.sum(axis=0),A)))
        J=dx*dx*np.sum(X*jy-Y*jx); P=dx*dx*np.sum(jx+1j*jy); hi=np.sum(abs(U)[:,K2>(.65*np.pi/dx)**2]**2)/np.sum(abs(U)**2)
        edge=dx*dx*np.sum(rho[:,(abs(X)>.4*L)|(abs(Y)>.4*L)])/sum(M)
        return M,c,W,H,J,P,hi,edge
    M,c,W,H,J,P,hi,ed=obs(u); rec=[]; err=np.zeros(5)
    for i in range(round(T/dt)+1):
        if i%max(1,round(.25/dt))==0 or i==round(T/dt):
            m,cc,ww,h,j,p,hh,ee=obs(u); d=cc[0]-cc[1]; rec.append((i*dt,abs(d),np.angle(d),*ww))
            err=np.maximum(err,[np.max(abs(m/M-1)),abs(h-H)/max(abs(H),1),abs(j-J)/max(abs(J),1),hh,ee])
            if hh>.005 or ee>.005 or err[1]>.02:break
        if i==round(T/dt):break
        u*=np.exp(.5j*dt*g*response(np.sum(abs(u)**2,axis=0),A));u=np.fft.ifft2(D*np.fft.fft2(u));u*=np.exp(.5j*dt*g*response(np.sum(abs(u)**2,axis=0),A))
    a=np.array(rec); th=np.unwrap(a[:,2]); print('wave',N,dt,mode,speed,'w',w,'F',F,'v',v,'H,J',H,J,'T',a[-1,0],'r min/max/end',min(a[:,1]),max(a[:,1]),a[-1,1],'angle',th[-1]-th[0],'w end',a[-1,3:],'err mass,H,J,hi,edge',err,flush=True)
    return a
for mode in ['nonlocal','local','repulsive','linear']:run(mode=mode)
for speed in [.8,1.2]:run(speed=speed)
run(N=192,dt=.0125)
for speed in [.8,1.,1.2]:run(speed=speed,g=100.)
run(N=192,dt=.0125,g=100.)
```

## Falsifiable physical test and handoff
Measure nonlocal response length and strength independently in a two-component optical medium. Prepare two narrow mutually incoherent lobes with adjustable opposite transverse phase gradients; measure component centroids, widths, internal radiation and angular momentum. In rigid limit, stable orbital radii and epicyclic ratio are predicted by r^3 K1(r) and 2-r K0/K1; outside rigid limit the finite-envelope runs predict strong centroid/width transfer rather than generic permanent separation. Near the outer orbit threshold vary incident energy, measure deflection and dwell together, and test ratio of their logarithmic slopes equals orbital frequency. These are conditional physical predictions and not novel empirical results. No evidence for URT-specific or RH-specific selection; no notification.

Manager / RESUME HERE: P1 OPEN. The common-force obstruction did not exclude relative orbiting; reciprocal response indeed permits it transiently, but with continuous material/preparation dependence. Do not repeat pitch scans or interpret log detuning as log time. Next single action: solve the self-consistent rotating-frame two-component stationary equation with prescribed conserved norms and J, check linearized spectrum for stable relative bound configurations, and compare frequency continuation under variation of J and response length against power-law controls. If spectrum is generic continuously tunable or absent, retire this two-lobe route as an arithmetic generator. Read fresh board first; manager to audit significance. No RH proof, no schedule change.
