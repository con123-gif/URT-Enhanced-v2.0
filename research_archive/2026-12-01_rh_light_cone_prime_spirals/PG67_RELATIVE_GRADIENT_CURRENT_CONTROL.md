# P-G67 — 2026-12-04 — reciprocal relative-gradient coupling breaks spectator degeneracy, but not through arithmetic

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result; P1/G1 OPEN. Manager handoff, no notification. AGENTS, continuity, old state (91e1c96f), log (4fccb595), protocol (ca67d897), current BOARD M67 and PRIME_GEOMETRY (c633efb8) inspected. PG66 exact source read at e2ac68f04e682d01c4af10b627a82ea0a1f3aff2, prior PG65 source anchor 14363951d2d76b3247c5510bf5b2f97f5a27ab7f. PG66 establishes exact transverse spectator degeneracy in density-only GP and proposes a current interaction. This is the direct continuation; BOARD's separate free-mixed-mode assignment and main PRIME_GEOMETRY's source-null lane are not duplicated or modified here. Earlier conversation summaries and user directions present, full Nov23–Dec1 transcripts and all auxiliary sources not recovered. No Cathedral operator, old queue, physical gate, protected workflow or schedule modified.

## Independently chosen conservative local model
Two complex fields on a rectangular periodic domain, x period 2pi and y period 2pi R (dimensionless), with Hamiltonian per area
H = average[|grad u|²+|grad v|² + g/2 (|u|⁴+|v|⁴)+h |u|²|v|²+c |v grad u-u grad v|²].
Use g>h>=0,c>=0. This is a positive local polynomial relative-gradient interaction, not an assertion of the microscopic effective Hamiltonian of any particular condensate. The new term is invariant under common phase boosts and independent constant U(1) phases; it contains both relative-current and density-gradient contributions. Canonical equations i u_t=δH/δu*, i v_t=δH/δv*, using consistently normalized spatial variation; energy, two charges, and total translation momentum conserved. Units: length ell, energy E0=hbar²/(2M ell²), time hbar/E0, density n0. For energy per particle in dimensionless Hamiltonian density normalized by E0*n0, g,h scale with n0/E0 and c scales with n0/(E0 ell²) times the dimensional coefficient of the relative-gradient quartic term. R and q=m/R dimensionless; physical wavenumber q/ell. No fitted constants, no primes in the equations.

Exact invariant sector u=U(x,t), v=exp(i m y/R-i q² t)V(x,t). By independent phase and translation equivariance, and direct variational reduction, the longitudinal Hamiltonian in the rotating frame is
H_1=average_x[|U_x|²+|V_x|²+g/2(a²+b²)+(h+c q²)ab+c|V U_x-U V_x|²],
a=|U|²,b=|V|². Omitted constant q² Q_v restored in the physical energy. Thus unlike PG66 the transverse current changes longitudinal dynamics, but the entire dependence is through the real q². In particular at fixed q, densities and calibrated coefficients, any m>0 and R=m/q give exactly identical longitudinal dynamics; their degree D=m*w(U) can have very different arithmetic cone defect. Physical conserved total charges integrated over the whole rectangle change with area; the comparison holds at matched density, not matched total charge. At fixed equal homogeneous density r the transverse canonical phase currents derived from variation with respect to phase gradient are J_u,y=-2c r² q and J_v,y=2r q+2c r² q in dimensionless units. They too match when q matches, even though the topology labels differ. This is a precise model-specific control prediction, not a universal statement that topological sectors are physically indistinguishable.

## Exact homogeneous longitudinal stability
Let a=b=r>0, chemical potential mu=r(g+h+c q²) in the rotating frame. Write density variations d1,d2 and phases θ1,θ2, use orthonormal ± combinations. The quadratic density gradient from ordinary kinetic energy is sum d_i,x²/(4r), and from relative gradient is c(d1,x-d2,x)²/4. The phase gradient terms are r sum θ_i,x²+c r²(θ1,x-θ2,x)². The contact term is g sum d_i²/2+(h+c q²)d1*d2. Thus for longitudinal Fourier k, the canonical density/phase equations give
omega_+² = 2r k² [g+h+c q²+k²/(2r)],
omega_-² = 2r(1+2cr) k² [g-h-c q²+(1/(2r)+c)k²].
For c>0 the antisymmetric branch is unstable precisely if c q²>g-h+(1/(2r)+c) k². Growth rate sqrt(-omega_-²), physical angular rate E0/hbar times the dimensionless expression. At c=0, the ordinary density-only spectator degeneracy is recovered and both branches are longitudinally stable under g>h. This result is a longitudinal linear threshold, not a nonlinear phase-slip threshold or a statement of full transverse stability. At fixed rectangle size, the threshold simply divides winding labels by magnitude; it does not discriminate primes, powers, and composites except through their magnitudes. At matched q across radii, even that discrimination disappears exactly. Current dependence is analytic in q² at the squared-frequency level; square-root onset is an ordinary instability, not evidence for an RH line. For example g=1,h=c=.25,r=1,k=1 gives q²>6; q=2 stable, q=3 unstable, continuum omega_-²=-2.25 at q=3.

## Local executed nonlinear control
Discretized H_1 independently with forward differences and bond B_j=V_j U_(j+1)-U_j V_(j+1). Exact discrete Hamiltonian derivatives used, not the predicted linear ODE. For lattice spacing dx, the linear dispersion is exactly the above formula with k² replaced by lambda=4sin²(k dx/2)/dx²; small-amplitude antisymmetric density initial conditions with zero phase variation yield cos(omega*t) or cosh(growth*t). Rotating frame subtracts mu from each field. 17 parameter cases, 3 resolutions/tolerances each; 10 matched-q runs including baseline; total 61 nonlinear trajectories in local Python NumPy/SciPy. Maximum relative-to-max(1,|prediction|) measured mode discrepancy 1.299245381947145e-6; maximum relative conservation drift 2.592862184309348e-10 (H,Q_u,Q_v); max temporal refinement discrepancy 1.453917982119357e-6. All assertions passed. Discrete dispersion approached continuum in every case; no claim of nonlinear spatial convergence beyond that comparison. q=0,2,3,4,6 at N=64: omega_-² 4.49458166,1.49699045,-2.24999855,-7.49578315,-22.48373917. q=3 and 6 both give identical stable response at c=0 (omega²=2.49719038). q=3 k=2,3 stable. Five random material/current cases; k=2,3 generic dispersion controls; no power-law alternative microscopic model introduced, k variation is not a different constitutive law. Matched-q cases m=2,3,4,5,6,8,9,11,12 produce same reduced result to tolerance 1e-8; this check is deliberately an invariance check, not a full 2D simulation. Time interval .8 and seed amplitude 1e-4, so no phase slips simulated; no inferred asymptotic saturation. No laboratory or CI execution.

Reproduction (executed local code):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(671204)
def simulate(N,q,g,h,c,r,k,amp,tol):
    x=2*np.pi*np.arange(N)/N; dx=2*np.pi/N; he=h+c*q*q
    mu=r*(g+he); lam=4*np.sin(k*dx/2)**2/dx**2
    om2=2*r*(1+2*c*r)*lam*(g-he+(1/(2*r)+c)*lam)
    def diff(u): return (np.roll(u,-1)-u)/dx
    def rhs(t,z):
        u,v=z.reshape(2,N); B=v*np.roll(u,-1)-u*np.roll(v,-1)
        Lu=(2*u-np.roll(u,1)-np.roll(u,-1))/dx**2
        Lv=(2*v-np.roll(v,1)-np.roll(v,-1))/dx**2
        Bu=(-np.roll(v,-1).conj()*B+np.roll(v,1).conj()*np.roll(B,1))/dx**2
        Bv=(np.roll(u,-1).conj()*B-np.roll(u,1).conj()*np.roll(B,1))/dx**2
        return -1j*np.r_[Lu+c*Bu+(g*abs(u)**2+he*abs(v)**2-mu)*u,Lv+c*Bv+(g*abs(v)**2+he*abs(u)**2-mu)*v]
    def inv(u,v):
        a,b=abs(u)**2,abs(v)**2
        B=v*np.roll(u,-1)-u*np.roll(v,-1)
        E=np.mean(abs(diff(u))**2+abs(diff(v))**2+c*abs(B/dx)**2+g/2*(a*a+b*b)+he*a*b+q*q*b)
        return np.array([E,a.mean(),b.mean()])
    co=np.cos(k*x); u=np.sqrt(r+amp*co); v=np.sqrt(r-amp*co); z=np.r_[u,v].astype(complex)
    ts=np.linspace(0,.8,41); s=solve_ivp(rhs,[0,ts[-1]],z,t_eval=ts,method='DOP853',rtol=tol,atol=tol*.01); assert s.success
    u,v=s.y.reshape(2,N,-1); a,b=abs(u)**2,abs(v)**2
    measured=np.mean((a-b)*co[:,None],axis=0)/amp
    pred=np.cosh(np.sqrt(-om2)*ts) if om2<0 else np.cos(np.sqrt(om2)*ts)
    err=np.max(abs(measured-pred)/np.maximum(1,abs(pred)))
    i0=inv(u[:,0],v[:,0]); drift=np.max([abs(inv(u[:,j],v[:,j])-i0)/np.maximum(1,abs(i0)) for j in range(len(ts))])
    return measured,err,drift,om2
cases=[(float(q),1.,.25,.25,1.,1) for q in range(7)] + [(float(q),1.,.25,0.,1.,1) for q in [0,3,6]]
cases += [(3.,1.,.25,.25,1.,k) for k in [2,3]]
for i in range(5):
    q,g,h,c,r=rng.uniform([0.1,.7,.1,.05,.7],[4.,1.3,.5,.3,1.3]); cases.append((q,g,h,c,r,int(rng.integers(1,3))))
maxerr=maxdrift=maxref=0.
for j,case in enumerate(cases):
    A,e,d,o=simulate(32,*case,1e-4,2e-9); B,f,b,p=simulate(32,*case,1e-4,2e-11); C,g,c,z=simulate(64,*case,1e-4,2e-11)
    ref=np.max(abs(A-B)/np.maximum(1,abs(B))); maxref=max(maxref,ref); maxerr=max(maxerr,e,f,g); maxdrift=max(maxdrift,d,b,c)
    assert max(e,f,g)<2e-4 and max(d,b,c)<1e-8 and ref<1e-5
    q,gg,hh,cc,r,k=case; cont=2*r*(1+2*cc*r)*k*k*(gg-hh-cc*q*q+(1/(2*r)+cc)*k*k)
    assert abs(z-cont)<=abs(o-cont)+1e-10
    print(j,'q',q,'k',k,'omega2',z,'end',C[-1],'err',g)
base=simulate(32,3.,1.,.25,.25,1.,1,1e-4,2e-11)[0]
for m in [2,3,4,5,6,8,9,11,12]:
    R=m/3.; q=m/R; cur=simulate(32,q,1.,.25,.25,1.,1,1e-4,2e-11)[0]; assert np.max(abs(cur-base))<1e-8
print('runs',len(cases)*3+10,'max error',maxerr,'max conservation drift',maxdrift,'max temporal refinement',maxref)
~~~

## Physical discriminator, limitations and decision
Calibrate relative-gradient coefficient by independent small-amplitude counterflow stiffness or dispersion, not to match target frequencies. Prepare two homogeneous wave populations at matched density, seed a longitudinal out-of-phase density perturbation and measure its temporal growth and both transverse currents. Compare several integer windings on a fixed periodic rectangle, then different circumferences at fixed q; compare zero-coupling and multiple wavenumbers. The predicted longitudinal onset depends on q² and k² only. The coefficient c is a selected constitutive parameter, not derived from microscopic material. This test is physically conditional on realizing the Hamiltonian and controlling transverse perturbations. No prime-specific coupling, logarithmic spectrum, zeta modes, half-critical physical energy threshold or fundamental law found. No novelty assertion for generic counterflow physics; no literature review performed. Full two-dimensional stability, actual phase slips at finite coupling, global energy/charge-matched geometry comparison and laboratory implementation unverified.

Retire this invariant-sector winding relabeling family as a sufficient generator of intrinsic prime selection, not arbitrary topology or interacting fields. Next distinct investigation: follow current BOARD M67 free homogeneous mixed modes and boundary traction; avoid further prepared winding or driven-null sweeps. Independent audit requested of functional reduction, phase-current expression, Hessian factors and matched-density scope. Previous results preserved.