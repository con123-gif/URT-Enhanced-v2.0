# PS92 — Reciprocal funnel motion opens a calibrated radiation sideband
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the leading perturbation calculation and scoped finite numerical experiment; P1/G1 OPEN. Manager audit requested. No notification threshold met.

Preflight: root AGENTS read (project-local AGENTS absent, 404); state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary ffd9d311 (unrelated prior PASS at 22:28:20 UTC, 49f57ec, run 47574588755); BOARD M100 blob 864e0123, SCATTERING.md 9a87e999, PS91 read at branch head, commit 6219f3b5479814b93b97d93d0ecfe8d81ecef309. PS91 static trapping, PS86 frozen eigenbranch torque, PS89/90 band-edge pair instability, M100 occupancy flux and I99 engineered forced contact node are distinct. Advance PS91 explicit reciprocal trapped-mode release handoff, not another static sweep or abstract RH reformulation. M100 asks trapping separatrix; here derive a perturbative escape channel rather than assert a separatrix or eventual escape. Inspected main records, not all auxiliary files or full historical transcripts. User corrections available in current history; historical recovery incomplete. No claim of literature novelty. No changes to older files, gates, workflows, board, or schedule.

## Native scalar metric dynamics, not prescribed time modulation

Take PS91 p=4 radius a_b(x)=cosh(x/4)^4 (constant throat scale suppressed), log slope b=tanh(x/4), dimensionless x=proper axial distance/ell, t=ct_phys/ell. Let a(x,q)=a_b(x) exp(q f(x)) with a finite-support material displacement profile f; q is a dynamical coordinate, not a prescribed pump. One-mode elastic reduction chosen by investigator; not a derivation of elasticity or a complete relativistic dynamical metric. Use scaled field amplitude and mechanical effective mass set to one by units. Dimensionless action per angular normalization
 L = (qdot^2-Omega^2 q^2)/2 + integral a(x,q)(u_t^2-u_x^2)/2 dx.
A fixed transformation y=sqrt(a_b)u, D=partial_x-b/2, w=exp(q f) gives canonical momentum density p=w y_t and P=qdot. The Hamiltonian is
 H=(P^2+Omega^2 q^2)/2 + integral [p^2/w+w(Dy)^2]/2 dx.
Thus y_t=p/w, p_t=-D^dagger(w Dy), qdot=P, Pdot=-Omega^2 q + integral f[p^2/w-w(Dy)^2]/2 dx. Exact reciprocal work and positive energy, no external source. With vanishing endpoint flux H is conserved. In physical units choose a positive energy unit E0 and multiply H by E0, frequencies by c/ell, powers by E0 c/ell; mechanical effective inertia then E0 ell^2/c^2. This is an axisymmetric scalar acoustic/wave analogue, not Maxwell or native modular scattering. f compact, so far-field cutoff 1/2 in frequency (1/4 in squared frequency) is unchanged for all q. At q=0, L0=D^dagger D=-partial_x^2+1/4-(1/8)sech^2(x/4), bound eigenfunction phi=sech(x/4)/sqrt(8), frequency wb=sqrt(3)/4. No zeta amplitudes, prime labels or golden ratio supplied.

## Independent weak-amplitude escape prediction

For joint weak amplitudes y=A phi cos(wb t)+..., q=Q sin(Omega t)+... from initial q=0,P=Omega Q, y=A phi,p=0. To first order in q and y the correction satisfies
 y_tt+L0 y = q f' Dy - qdot f y_t + higher orders.
This follows from w y_tt+w_t y_t+D^dagger(w Dy)=0 and f L0-D^dagger f D=f'D. At the upper sideband nu=wb+Omega the driving term is S(x) sin(nu t) with
 S=(A Q/2)(f' Dphi+Omega wb f phi),
 Dphi=-(3/4)tanh(x/4)phi.
At the signed lower sideband Omega-wb its amplitude is (AQ/2)(f'Dphi-Omega wb f phi). For the choices Omega=.035 and .18, the absolute lower sideband is subedge. Upper sideband propagates iff Omega>1/2-wb=.066987298... . This is a statement about the leading periodic source; transient radiation, higher harmonics (even for .035, wb+2Omega>.5), mechanical backreaction and eventual release are NOT excluded below that edge.

Continuum eigenstates on the line, delta-normalized in k, are obtained by applying the Pöschl–Teller intertwiner to plane waves:
 psi_k(x)=(-ik+kap tanh(kap x))exp(ikx)/sqrt(2pi(k^2+kap^2)), kap=1/4.
Indeed (-partial_x+kap tanh) intertwines the free and one-bound-mode shifted operators, with squared norm multiplier k^2+kap^2; continuum orthogonal to phi. The k label runs over both signs. For a real sinusoidal source the continuum energy at time T is (1/2) integral |Shat(k)|^2 |integral_0^T exp(i omega_k t)sin(nu t)dt|^2 dk, where Shat=<psi_k,S> and omega_k=sqrt(1/4+k^2). The long-time rate in the *frozen leading source problem*, at fixed nu>.5, is
 J_pred= pi nu/(2 k) |Shat(k)|^2, k=sqrt(nu^2-1/4).
Proof: the squared resonant time integral divided by T tends to (pi/2)delta(omega_k-nu); its opposite-frequency component is nonresonant. Include 1/2 energy factor and both equal contributions k and -k with Jacobian nu/k. This limit for an undepleted leading source is not a nonzero permanent power prediction in a finite-energy autonomous system. It is the weak-coupling, intermediate-time radiation rate; take small amplitudes before long depletion times. This rate contains independent local overlap, not a function of the continuum threshold alone. The f parity controls the emitted spatial parity: even f gives even S, odd f odd S. No arithmetic-specific selection inferred.

Concrete analogue experiment: prepare a local bound vibration in a tapered horn, excite its local wall displacement with q initially zero and a known velocity, then disconnect the driver. Independently measure wb and Omega, wall profile, outgoing power at both sides and remaining bound response. Compare with a zero mechanical seed, zero contact and subthreshold drive; test A^2 Q^2 scaling and form-factor prediction. Calibrate frequencies and amplitudes independently rather than fitting measured emission. Our numerical contact profiles all have a compact cos^4(pi x/(2R)) envelope, R=10. Even, odd x/R, power-law 1/(1+(x/2)^2) and seeded random Gaussian mixture are choices for material shape, not randomly substituted Cathedral operators. Random coefficients seed 921205, centers [-6,-3,0,3,6], weights [-.03245739,.523768,-1.77403775,.13637656,1.87445915]. No actual laboratory implementation.

## Executed numerical receipt

Container Python/NumPy/SciPy/Numba. 18 integrations including 4 mesh/time refinements and 2 additional random-contact weak-amplitude runs. Finite Dirichlet line [-220,220], dx=.2 or .1, dt=.05 or .025, T=280, exterior measurements beyond |x|=30. Initial bound eigenstate independently computed from the discrete D^dagger D, not fitted to outgoing power. Discretization H with nodal p^2/w and link w(Dy)^2, symmetric composition of exact spring/gradient kicks, exact field-kinetic flow (including its reciprocal P kick), and exact mechanical kinetic drift. For link i, D_i=a_i y_i+c_i y_(i+1), a_i=-1/dx-b_mid/4, c_i=1/dx-b_mid/4. Canonical nodal Poisson bracket 1/dx. For exterior ending at node m, cut-link flux=-dx a_m D_m p_m; right exterior beginning at node j+1, flux=-dx c_j D_j p_(j+1), both w=1 there. Integrated direct flux and change in exterior energy computed independently. This is finite-time net outward energy, not an absorbing-boundary simulation, strict asymptotic completeness or direct spectral sideband measurement. Boundary return is not expected within the window at continuum group speeds <=1; no independent domain enlargement performed. There are small initial bound tails outside the cut and discretization oscillations (negative net change in zero-contact control about -9.1e-11); not negative emitted energy.

All executed assertions passed. Max sampled relative Hamiltonian error 1.1716799549e-4; maximum absolute flux-ledger discrepancy 1.2526375836e-9. Slope is ordinary linear regression of exterior energy over t=140..260, not a fitted theoretical coefficient. At A=.03,Q=.08, Omega=.18, coarse measured vs independent prediction:
 even 4.0330207077e-10 / 4.0473389673e-10
 odd 6.3952257649e-10 / 6.3964596403e-10
 power 7.4770238203e-9 / 7.5651169394e-9
 random 4.4516943687e-8 / 4.8052454283e-8.
Fine measured slopes respectively 4.0438596643e-10,6.3917205568e-10,7.4689945333e-9,4.4456016260e-8; maximum relative slope refinement about .0027. Same far-field edge but over two orders of magnitude range in emitted power. Random at largest amplitudes has material pump depletion, so smaller amplitudes tested: Q=.04,A=.015 gives slope 2.9495261270e-9 vs 3.0032783927e-9; Q=.02,A=.0075 gives 1.8710592271e-10 vs 1.8770489954e-10. Their measured ratio 15.7639378 vs leading prediction 16. Even Q=.04/.02 at fixed A gives slopes 1.0066065954e-10/2.5061464211e-11, consistent with Q^2. At Omega=.035 and Q=.08 coarse slopes for even/odd/power/random respectively 7.1574e-12,6.8662e-12,1.5566e-11,1.2180e-10; leading periodic rate is zero, finite-time transients and higher-order emission remain. No zero-power claim. Even zero seed slope 1.9941e-14 (field can self-drive q), zero contact slope 1.2661e-14. For random strong seed final exterior energy increase 1.0419221e-5, about 5.54% total initial energy; bound projection proxy at final time .90337 of its initial value, not a strict energy decomposition on moving metric. The finite-energy model cannot radiate indefinitely at fixed rate. Max Hamiltonian error is relative to total initial energy, not to the tiny radiation flux; separate exterior balance and mesh refinement address the latter.

This advances the static PS91 obstruction with a measurable reciprocal *release channel*: geometry motion can radiate an otherwise trapped mode, but an identical spectral edge does not fix the radiation rate or even open the leading channel. It is ordinary perturbative wave mechanics, not new fundamental arithmetic physics or a decisive broad falsification. Investigator-selected mechanical profile, width, elastic frequency, small initial amplitudes, finite interval and measurement window; no frequency spectral verification, full continuum nonlinear scattering proof, asymptotic release fraction, laboratory observation, CI execution or independent audit. Do not infer RH, universal resonance decay, or a trapping separatrix from these data.

## Replay (executed)
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from numba import njit
R=10.; kap=.25; wb=np.sqrt(3)/4
rng=np.random.default_rng(921205)
cs=np.linspace(-6,6,5); ws=rng.normal(size=5)
def shape(x,kind):
    x=np.asarray(x); inside=abs(x)<R; z=np.pi*x/(2*R)
    b=np.where(inside,np.cos(z)**4,0.); bp=np.where(inside,-2*np.pi/R*np.cos(z)**3*np.sin(z),0.)
    if kind=='even': h=np.ones_like(x); hp=np.zeros_like(x)
    elif kind=='odd': h=x/R; hp=np.ones_like(x)/R
    elif kind=='power': h=1/(1+(x/2)**2); hp=-x/2*h*h
    elif kind=='random':
        z=x[...,None]-cs; e=np.exp(-z*z/2); h=e@ws; hp=(-z*e)@ws
    else: h=np.zeros_like(x); hp=h
    return b*h,bp*h+b*hp

def rate(kind,om,A,Q):
    nu=wb+om
    if nu<=.5:return 0.
    k=np.sqrt(nu*nu-.25)
    def integrand(x):
        f,fp=shape(x,kind); t=np.tanh(kap*x); phi=1/np.cosh(kap*x)/np.sqrt(8.)
        S=A*Q/2*phi*(-.75*t*fp+om*wb*f)
        return (1j*k+kap*t)*np.exp(-1j*k*x)/np.sqrt(2*np.pi*(k*k+kap*kap))*S
    val=quad(lambda x:integrand(x).real,-R,R,epsabs=1e-13)[0]+1j*quad(lambda x:integrand(x).imag,-R,R,epsabs=1e-13)[0]
    return np.pi*nu/(2*k)*abs(val)**2

@njit
def dyn(y,p,a,c,f,g,om,q,P,dx,dt,Nt,m,phi):
    n=len(y); F=np.empty(n-1); w=np.empty(n); v=np.empty(n); grad=np.empty(n-1)
    def energies(q,P):
        Eme=.5*(P*P+om*om*q*q); E=Eme; ext=0.; proj=0.; projv=0.
        for i in range(n):
            vi=p[i]*np.exp(-q*f[i]); e=.5*dx*p[i]*vi; E+=e
            if i<=m or i>=n-1-m: ext+=e
            proj+=dx*phi[i]*y[i]; projv+=dx*phi[i]*vi
        for i in range(n-1):
            d=a[i]*y[i]+c[i]*y[i+1]; e=.5*dx*np.exp(q*g[i])*d*d; E+=e
            if i<m or i>=n-1-m:ext+=e
        return E,ext,Eme,proj,projv
    def flux():
        dl=a[m]*y[m]+c[m]*y[m+1]; j=n-2-m; dr=a[j]*y[j]+c[j]*y[j+1]
        return -dx*(a[m]*dl*p[m]+c[j]*dr*p[j+1])
    def kick(q,P,h):
        force=-om*om*q
        for i in range(n-1):
            d=a[i]*y[i]+c[i]*y[i+1]; vlink=np.exp(q*g[i])*d; F[i]=vlink
            force-=.5*dx*g[i]*vlink*d
        for i in range(1,n-1):p[i]-=h*(c[i-1]*F[i-1]+a[i]*F[i])
        return P+h*force
    def fielddrift(q,P,h):
        force=0.
        for i in range(1,n-1):
            vi=p[i]*np.exp(-q*f[i]); y[i]+=h*vi;force+=.5*dx*f[i]*p[i]*vi
        return P+h*force
    E0,ex0,me0,pr,prv=energies(q,P); err=0.; fluxint=0.; fl=flux(); rows=np.empty((Nt//25+2,7)); r=0
    for j in range(Nt):
        P=kick(q,P,dt/2); P=fielddrift(q,P,dt/2);q+=dt*P;P=fielddrift(q,P,dt/2);P=kick(q,P,dt/2)
        fl2=flux();fluxint+=dt*(fl+fl2)/2;fl=fl2
        if (j+1)%25==0 or j==Nt-1:
            E,ext,me,pr,prv=energies(q,P);err=max(err,abs(E/E0-1));rows[r,:]=np.array([(j+1)*dt,ext-ex0,fluxint,me,q,pr,prv]);r+=1
    return rows[:r],err,E0,ex0

def run(kind,om,Q,A=.03,dx=.2,dt=.05,T=280,L=220):
    x=np.linspace(-L,L,round(2*L/dx)+1);dx=x[1]-x[0]; xm=(x[1:]+x[:-1])/2
    b=np.tanh(xm/4);a=-1/dx-b/4;c=1/dx-b/4
    diag=c[:-1]**2+a[1:]**2;off=a[1:-1]*c[1:-1]
    e,vec=eigh_tridiagonal(diag,off,select='i',select_range=(0,0));phi=np.r_[0,vec[:,0]/np.sqrt(dx),0];phi*=np.sign(phi[len(phi)//2])
    f,_=shape(x,kind);g,_=shape(xm,kind); m=np.argmin(abs(x+30))
    rows,err,E0,ex0=dyn(A*phi.copy(),np.zeros_like(x),a,c,f,g,om,0.,Q*om,dx,dt,round(T/dt),m,phi)
    t=rows[:,0];sel=(t>=140)&(t<=260); slope=np.polyfit(t[sel],rows[sel,1],1)[0];pred=rate(kind,om,A,Q); final=rows[-1,1]; diff=max(abs(rows[:,1]-rows[:,2]))
    be=.5*(rows[-1,6]**2+e[0]*rows[-1,5]**2); b0=.5*e[0]*A*A
    print(kind,om,Q,A,dx,dt,'wb',np.sqrt(e[0]),'E0',E0,'flux',final,'slope',slope,'pred',pred,'ratio',slope/pred if pred else 0,'err',err,'fluxerr',diff,'boundratio',be/b0,flush=True)
    assert err<.001 and diff<max(1e-10,0.003*max(abs(rows[:,1])))
    return slope,final,err,diff
if __name__=='__main__':
    print('random coefficients',ws,flush=True)
    for kind in ['even','odd','power','random']:
        for om in [.035,.18]:run(kind,om,.08)
    for Q in [.04,.02,0.]:run('even',.18,Q)
    run('none',.18,.08)
    for kind in ['even','odd','power','random']:run(kind,.18,.08,dx=.1,dt=.025)
    # last two were run in a separate Python invocation importing run
    r1=run('random',.18,.04,.015,dx=.2,dt=.05)
    r2=run('random',.18,.02,.0075,dx=.2,dt=.05)
    print('scaled slopes ratio',r1[0]/r2[0])
    assert abs(r1[0]/r2[0]/16-1)<.05
~~~

Manager audit request: verify canonical force and upper/lower sideband signs, continuum normalization and energy-rate factors, compare with prior static PS91 and finite-time M100 transport. Do not count as evidence for arithmetic-specific fundamental law. RESUME HERE: instead of further generic radiation sweeps, seek a geometric selection mechanism for a *hierarchy* of independently generated escape channels, with calibrated scale observable, no prescribed log or zeta spectrum. If no arithmetic discriminator, explicitly retire this family as a selector while preserving results. No old files or schedules changed.
