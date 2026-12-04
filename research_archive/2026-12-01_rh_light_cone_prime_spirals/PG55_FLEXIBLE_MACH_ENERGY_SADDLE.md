# P-G55 — 2026-12-04 — finite stiffness Mach cancellation and fixed-momentum energy saddle

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic results; P1/G1 OPEN. No discovery notification: standard energy-momentum physics applied to our previous special source geometry; no prime-log law.

Preflight: read root AGENTS, continuity (61459cfd), opening state (d5399d3e), log (65e391bc), protocol (ca67d897), PRIME_GEOMETRY opening (c633efb8), BOARD latest M55 tail (f81f1154), and full PG54 patch at b07526af82ac6a80a165010f4ea1c2371c5233fb. PG54 established four-source rigid design and minimum source count, not free shape selection. Manager M55 addresses phase slip, not this problem. Current user-supplied arithmetic definitions and previous run summaries used; full historical transcripts and all auxiliary records not recovered. Conventional background: Bloch et al., Dissipation Induced Instabilities, https://arxiv.org/abs/chao-dyn/9304005 (abstract only; not applying that paper's dissipation theorem here). No literature novelty claim. No protected files or schedules edited.

## Free finite-stiffness extension and exact existence

Use PG54 dimensionless units c=1, length ell, time ell/c, E0, mass E0/c². Allow two shape coordinates A,B with canonical momenta a,b and positive masses mA,mB, independent quadratic mechanical restoring potentials K_A(A-A0)^2/2 + K_B(B-B0)^2/2. Here A0,B0,K_A,K_B>0, independently selected mechanical parameters, not arithmetic data. X is the free center translation coordinate along x, momentum p, mass M. Signed equal-profile emitters remain at (+/- A,0) and (0,+/- B) relative to X; reflection geometry imposed by idealized linkage. Field source at X=0:
J=2gF(k)[cos(A kx)-cos(B ky)].
H=p²/(2M)+a²/(2mA)+b²/(2mB)+V(A,B)+integral [(|pi|²+|k|²|q|²)/2+Re(conj(q) J exp(-i kx X))] d²k, with Parseval measure and real-field conjugacy. P=p+integral kx Im(conj(pi)q). H,P conserved since Hamiltonian and translation invariant. Linkage is phenomenological, not a microscopic relativistic elastic body; wave equation locally causal; no physical superluminal signaling claim.

For any positive A,B set v=sqrt(1+(A/B)²), D=ky²-(A/B)² kx², q_*=-g B² F sinc((A kx+B ky)/2) sinc((A kx-B ky)/2), pi_*=-i v kx q_*. Then D q_*+J=0. Rigid translation becomes a genuine free-shape relative equilibrium iff K_A(A-A0)+integral q_* J_A=0 and K_B(B-B0)+integral q_* J_B=0, with p=Mv and a=b=0. Translation force vanishes since both q_* and J real. The derivatives J_A=-2gF kx sin(A kx), J_B=+2gF ky sin(B ky) are at fixed field, not derivatives along v(A,B). This distinction is essential. For F with adequate polynomial moment integrability, e.g. Schwartz, the shape residual is C^1 in (A,B,g) by dominated differentiation. At g=0, (A,B)=(A0,B0) is a zero and the shape Jacobian is diag(K_A,K_B). The implicit-function theorem gives a locally unique positive branch for sufficiently small |g|, with shifts O(g²) since the wave forces are O(g²). Therefore rigid support is not required for existence in the two-coordinate model, but cancellation speed remains tunable continuously by independent rest lengths. This is not autonomous formation from generic initial data. Nondegenerate root implies continuation locally, not a global uniqueness theorem.

For radial F at A=B, q_* symmetric under kx↔ky, and J_A swaps to -J_B, so wave shape forces are opposite. For a small square side A=B=l, dominated expansion q_*=-g l²F+o(l²), J_A=-2g l F kx²+o(l), J_B=+2g l F ky²+o(l). The generalized wave force -integral q_* J_A is strictly inward in A and outward in B to leading order, for g≠0 and nonzero radial F with finite second moment of F². Equal springs with equal small rest lengths do not exactly preserve the square. Independent finite stiffness determines deformation, not an invariant arithmetic geometry.

## Exact fixed-total-momentum energy saddle

For any such symmetric prepared relative equilibrium at X=0, q_* real even, pi_* imaginary odd. Choose a nonzero smooth Fourier perturbation d purely imaginary and odd under k→-k, so that its inverse transform is real, supported strictly inside the open Mach cone where |k|²-v²kx²<0. It may also be chosen even in ky, odd in kx to preserve the transverse reflection constraint. Put q=q_*+epsilon d, pi=pi_*-i v kx epsilon d, p=Mv-epsilon² v S, with S=integral kx²|d|², and all shape coordinates and shape momenta unchanged. The linear cross terms in H and P vanish pointwise by real/imaginary parity; coupling cross term zero as J real. Field momentum changes exactly by epsilon² v S, compensated by p. Thus total P unchanged, and exact
H-H_* = (epsilon²/2) integral (|k|²-v²kx²)|d|² + epsilon^4 v² S²/(2M).
For sufficiently small nonzero epsilon this is strictly negative. Taking support strictly outside the cone instead gives positive H-H_*. Such smooth supported real-field Fourier variations exist on both open regions (choose a bump and its opposite with opposite signs). They preserve zero shape momenta, same shape, same source, and converge in energy-space norm. Therefore no supersonic dark relative equilibrium of this family, for ANY finite positive stiffness, can be a local constrained energy minimum at its own fixed total momentum. The direction is present in the rigid limit too. This is the energetic, not spectral, obstruction: it does not prove Hamiltonian dynamical instability or spontaneous decay, nor justify adding dissipation or interpreting negative comoving energy as negative lab energy. It is an exact reason why a least-energy-at-fixed-momentum selector cannot favor this cancellation geometry, regardless of any short-time coherence. In dimensional units the threshold is v>c. The formula assumes the specified real symmetric source and full wave perturbation space; no claim for other models.

## Executed numerical certificate

Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 81 autonomous Hamiltonian trajectories including 72 at L=24,N=49, 9 at L=36,N=73; six mechanical geometries (three seeded random), three form factors Gaussian/power-law/deterministic mixture, two timesteps, prepared or shape-displaced by .02. 486 direct fixed-P perturbation evaluations (6 per trajectory), exact formula checked in both energy signs. Root residual max 8.99490506e-16 on baseline, fixed-P energy/momentum identity max 4.93935405e-16. Velocity range 1.096946255..1.901380083. Normalized negative quadratic coefficient ranged -1.307623110..-0.101645543; positive coefficient .5. Max baseline absolute energy drift 2.63053483e-8, momentum drift 7.77156117e-15; prepared fine-dt max shape excursion 2.02445489e-7 and speed excursion 8.37527836e-8, over duration 3. Max aperture equilibrium shifts A,B,v respectively 3.43639284e-9,4.90198726e-9,5.80921999e-9. This compares essentially fixed UV cutoff, not independent UV convergence. Equal rest lengths (1,1), equal springs (1,1), gave (A,B,v)=(.97263536,1.02704718,1.37726141) Gaussian, (.99278162,1.00719873,1.40412847) power-law, (.98189242,1.01799046,1.38936576) deterministic mixture. No fitted constants; investigator-selected controls. The trajectories evolve the shape reciprocally but are prepared dark states or nearby shape perturbations; no spontaneous formation, asymptotic radiation, spectral or orbital stability claim. No laboratory data. All assertions executed. Root accuracy numerical only.

Exact executed reproduction:
~~~python
import numpy as np
from scipy.optimize import root
rng=np.random.default_rng(551204)
def grid(L,N,kind,g):
    k=2*np.pi*np.fft.fftfreq(N,L/N);x,y=np.meshgrid(k,k,indexing='ij');x=x.ravel();y=y.ravel();w=np.hypot(x,y);m=w>0;x=x[m];y=y[m];w=w[m]
    if kind==0:F=w*w*np.exp(-w*w/2)
    elif kind==1:F=w*w*(1+w*w/4)**-4
    else:F=w*w*(.35*np.exp(-.4*w*w)+.51*np.exp(-.7*w*w)+.22*np.exp(-1.05*w*w))
    return x,y,w,g*F/L
def source(x,y,F,A,B):
    return 2*F*(np.cos(A*x)-np.cos(B*y)),-2*F*x*np.sin(A*x),2*F*y*np.sin(B*y)
def dressing(x,y,F,A,B):
    return -B*B*F*np.sinc((A*x+B*y)/(2*np.pi))*np.sinc((A*x-B*y)/(2*np.pi))
def run(L,N,kind,g,a,b,K,dt,perturb):
    x,y,w,F=grid(L,N,kind,g);M=1.;m=np.array([.8,1.1]);rest=np.array([a,b]);K=np.asarray(K)
    def force(S):
        A,B=S;q=dressing(x,y,F,A,B);J,JA,JB=source(x,y,F,A,B)
        return K*(S-rest)+np.array([q@JA,q@JB])
    sol=root(force,rest,tol=1e-11);S=sol.x;res=np.linalg.norm(force(S));assert res<1e-10 and min(S)>0
    A,B=S;v=np.hypot(1,A/B);q=dressing(x,y,F,A,B).astype(complex);J,JA,JB=source(x,y,F,A,B);assert np.max(abs((w*w-v*v*x*x)*q+J))<1e-12
    X=0.;p=M*v;Psh=np.zeros(2);pi=-1j*v*x*q
    def obs(q,pi,p,S,Psh,X):
        J,*_=source(x,y,F,*S);j=J*np.exp(-1j*x*X)
        H=p*p/(2*M)+np.sum(Psh*Psh/m+K*(S-rest)**2)/2+np.sum(abs(pi)**2+w*w*abs(q)**2)/2+np.real(np.vdot(q,j));P=p+np.sum(x*np.imag(pi.conj()*q));return np.array([H,P])
    c0=obs(q,pi,p,S,Psh,X);errs=[];coeff=[]
    for mask in [(abs(y)<1e-14)&(abs(x)>0)&(abs(x)<1), (abs(x)<1e-14)&(abs(y)>0)&(abs(y)<1)]:
        d=1j*np.where(mask,np.sign(x+y),0.);d/=np.sqrt(np.sum(w*w*abs(d)**2));Z=np.sum(x*x*abs(d)**2);C=np.sum((w*w-v*v*x*x)*abs(d)**2)/2;coeff.append(C)
        for e in [.001,.003,.01]:
            c=obs(q+e*d,pi-1j*v*x*e*d,p-e*e*v*Z,S,Psh,X);pred=e*e*C+e**4*v*v*Z*Z/(2*M);errs.append(max(abs(c[0]-c0[0]-pred),abs(c[1]-c0[1])));assert abs(c[0]-c0[0]-pred)<1e-11 and abs(c[1]-c0[1])<1e-11 and (c[0]-c0[0])*C>0
    assert coeff[0]<0<coeff[1]
    startS=S.copy();q0=q.copy();S=S+np.array([perturb,0]);c0=obs(q,pi,p,S,Psh,X);co=np.cos(w*dt);si=np.sin(w*dt);err=np.zeros(4)
    def kick(h):
        nonlocal p,pi,Psh
        J,JA,JB=source(x,y,F,*S);ph=np.exp(-1j*x*X);j=J*ph;p-=h*np.sum(x*np.imag(q.conj()*j));pi-=h*j;Psh-=h*(K*(S-rest)+np.real([np.vdot(q,JA*ph),np.vdot(q,JB*ph)]))
    for i in range(round(3/dt)):
        kick(dt/2);X+=dt*p/M;S+=dt*Psh/m;q,pi=co*q+si*pi/w,co*pi-w*si*q;kick(dt/2)
        if i%10==0 or i==round(3/dt)-1:
            c=obs(q,pi,p,S,Psh,X);err=np.maximum(err,[*abs(c-c0),np.linalg.norm(S-startS),abs(p/M-v)])
    assert err[0]<1e-5 and err[1]<1e-10
    if not perturb:assert err[2]<1e-4 and err[3]<1e-4
    return np.r_[startS,v,res,max(errs),coeff,err]
if __name__=='__main__':
    cases=[(1.,1.,[1.,1.]),(1.3,.8,[1.5,2.]),(.7,1.4,[2.,1.5])]+[(a,b,K) for a,b,*K in rng.uniform(.7,1.5,(3,4))]
    rows=[];base=[]
    for a,b,K in cases:
        for kind in range(3):
            for dt in [.01,.005]:
                for perturb in [0.,.02]:
                    r=run(24,49,kind,.35,a,b,K,dt,perturb);rows.append(r)
                    if dt==.005 and perturb==0:base.append(r)
    ref=[]
    for a,b,K in cases[:3]:
        for kind in range(3):
            ref.append(run(36,73,kind,.35,a,b,K,.005,0.))
    z=np.array(rows);b=np.array(base);r=np.array(ref)
    print('runs',len(rows)+len(ref),'v range',z[:,2].min(),z[:,2].max(),'root residual',z[:,3].max(),'fixed-P identity max',z[:,4].max(),'negative coefficients',z[:,5].min(),z[:,5].max(),'positive coefficients',z[:,6].min(),z[:,6].max());print('max drift,shape,speed',z[:,7:].max(0),'prepared max',b[:,7:].max(0),'aperture shift',np.max(abs(r[:,:3]-b[:9,:3]),axis=0));print('square equilibrium',b[:3,:3]);print('max refinement drift',r[:,7:].max(0))
~~~

Physical prediction: a calibrated symmetric compliant signed emitter assembly can shift its cancellation speed away from the rigid rest-length prediction, with leading weak-coupling shift quadratic in g. Independently measure rest lengths, stiffness, form factor, wave speed and steady shape, and compare both Mach-ray amplitudes at rest-shape vs deformed-shape speed; prepare opposite Fourier perturbations with matched total momentum and check signs of energy difference. Controlled excitation must not be confused with self-assembly. No spontaneous integer selection or logarithmic spectrum. Manager handoff: audit IFT and fixed-P energy formula; do not count formal energetic instability as actual growth. Retire minimum-energy selection in this particular dark-source family; next change mechanism toward native integer observables in an autonomous interacting wave medium (review manager and other lanes first), rather than scanning further source rest lengths. Previous research preserved.
