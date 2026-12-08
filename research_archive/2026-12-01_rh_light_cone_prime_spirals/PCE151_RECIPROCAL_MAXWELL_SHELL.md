# PCE151 — autonomous Maxwell-shell recoil and a signed dilation energy bound
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional continuum identity and executed finite-grid checks. P1/G1 OPEN; manager audit requested. No notification-level discovery or broad falsification.

Preflight: AGENTS a45bff80, state 91e1c96f, native log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD b9bce383, CONE_ENERGY 66f5f61a, LOG_TIME 59aeeff7, SCATTERING 9a87e999, ARITHMETIC_SPECTRUM e3034a7c. PCE150 at 8d5a3db316f439453ecefa2330a19f44a36fd689 established the prescribed coasting Maxwell ball mode ratios and conformal energy. Manager M34 already studies a conservative recoiling mirror ray clock, so no duplicate ray collision experiment; this run uses the full reduced TE wave PDE and a moving spherical boundary. Board searched for recoil, pressure, dilation charge and Doppler. Complete historical transcripts, auxiliary records and native CI not reconciled. User supersedes native queue for separate project; no native gate, workflow, peer file or board modified.

## Autonomous model and exact signed ledger
Units c=1, electromagnetic normalization absorbed in field. Take the coexact angular TE ansatz of PCE150, now in inertial spherical coordinates with dynamical radius R(t). For angular l=1 (also works for l>=1), normalized vector harmonic, zero exterior field, the action is
  S = integral dt [-M sqrt(1-v^2) + (1/2) integral_0^R (f_t^2-f_r^2-V f^2) dr],
  v=Rdot, V=l(l+1)/r^2.
M>0 is total constant rest mass. f=O(r^(l+1)) at center, f(t,R)=0 with f_t=-v f_r there. This is a spherical *collective-coordinate* idealization: nonspherical Maxwell pressure is projected onto one radial mechanical degree of freedom, with ideal constraints doing no additional work. Not a claim of locally causal rigid material, a stable membrane, or full unconstrained Maxwell-matter evolution. Assume a smooth compatible solution exists for all t>=t0 with these conditions. No global well-posedness theorem established here.

Varying the field gives f_tt=f_rr-V f. At the moving endpoint the field variation is delta f=-f_r delta R; integration by parts in the moving domain contributes (-f_r-v f_t) delta f, plus the endpoint Lagrangian. Thus mechanical Euler-Lagrange equation is
  d(M gamma v)/dt = F = (1-v^2) f_r(t,R)^2/2 >= 0,
  gamma=(1-v^2)^(-1/2).
Equivalently F is the integrated outward TE rest-frame pressure: no normal E or B, tangential E in shell frame zero. No adiabatic approximation. Initial v0>0 and arbitrary R0>0. Shift inertial clock origin so t0=R0/v0, a convenient ledger convention, not a physical special event.

Define positive field laboratory energy and radial dilation momentum
  E=(1/2) integral_0^R (f_t^2+f_r^2+V f^2) dr,
  G=-integral_0^R r f_t f_r dr.
Integration by parts with moving boundary gives E'=-v F. For G', the boundary contributions are -R(f_t^2+f_r^2)/2-R v f_t f_r=-R F, and the potential contributes -(1/2) integral (V+rV') f^2=(1/2) integral V f^2, using rV'=-2V. Hence G'=E-RF. The complete exact ledger is
  H=M gamma+E = constant,
  D=t E-G,      D'=(R-tv)F.
Cauchy/pointwise 2|f_t f_r|<=f_t^2+f_r^2 implies |G|<=R E. Since F>=0, v is nondecreasing and v<=v_*:=sqrt(1-(M/H)^2)<1. The quantity B=tv-R has B(t0)=0 and B'=t v' >=0. Therefore D'=-BF<=0 and R/t<=v<=v_*. For nonzero initial field this gives the exact upper bound
  0 <= E(t) <= D(t0)/[(1-v_*)t].
This is stronger than an adiabatic radiation-pressure argument: it covers arbitrary regular radial TE mode superpositions, including fast boundary acceleration, conditional on the stated global model. It proves E->0, gamma->H/M, and v->v_*; by d(M gamma)/dv=M v gamma^3 >= M v0 gamma0^3,
  0 <= v_*-v(t) <= D(t0)/[(1-v_*) M v0 gamma0^3 t].
Integration shows R(t)=v_* t+O(log(t/t0)) (with dimensional coefficient). Thus the asymptotic expansion speed is selected *by initial total energy and rest mass*, not by arithmetic or an energy-independent geometric principle. The half exponent is an upper envelope for sqrt(lab field energy), not an exact asymptotic amplitude; a nonzero limiting D or an E~constant/t lower bound is not proved. Unlike the prescribed coasting case, the dilation energy D generally decreases. In physical units the terminal beta is sqrt(1-(Mc^2/H_phys)^2).

Physical discriminator: hold shell rest mass and launch speed fixed, vary initial trapped TE field energy measured independently; predict different terminal beta according to the above law and E(t)<=const/t. At fixed initial total energy, vary radial mode preparation and predict the same terminal beta regardless of pressure history. The PCE150 coasting mode ratios vary strictly with speed; convergence of the actual accelerating-shell field to those limiting logarithmic modes requires a separate scattering theorem and is NOT asserted. This no-go for universal terminal speed does not rule out every possible invariant frequency ratio, other Maxwell polarizations (normal electric stress may have opposite sign), shells with tension, exterior fields, radiation leakage, non-spherical dynamics, gravity, or RH as a physical law. The mechanical constraints and choice of material model are explicit investigator decisions; no measured or zeta inputs or fitted constants.

## Executed local numerical certificate
Actual PDE with reciprocal force, not a ray or adiabatic oscillator. On fixed y=r/R, set g=R f_t (laboratory derivative), a=R/t, T=log(t/t0). Then R=a t, and
  f_T=(g+v y f_y)/a,
  g_T=(v g+f_yy-l(l+1) f/y^2+v y g_y)/a,
  a_T=v-a, v_T=t F(1-v^2)^(3/2)/M,
  F=(1-v^2) f_y(1)^2/(2R^2), g(1)=-v f_y(1).
Diagnostics E=integral(g²+f_y²+l(l+1)f²/y²)dy/(2R) and D=tE+integral y g f_y dy. M=R0=1 by units; l=1. Center and boundary f=0; g(0)=0. Initial f=y²(1-y²)^p times an even polynomial, g=0, with p>=3. Normalize initial energy using initial grid quadrature only, no fitting. Initial speeds and energies are independent test preparations; fixed H controls compare power-law envelope p=3,4,5 and three seeded randomized polynomials. The alternative powers are field profile controls, not alternative dynamical constitutive laws. Centered second-order spatial derivatives and one-sided second-order boundary gradient, Simpson quadrature, DOP853 time integration, T in [0,4], 161 diagnostics. No claim of rigorous numerical error intervals or convergence beyond checked grids.

Executed OPENBLAS_NUM_THREADS=1 python /tmp/pce151.py in local container, exit 0 at grids 80/160, then tightened thresholds and repeated at 160/320, exit 0. Eight distinct preparations; 32 integrations across both runs, including repeats. Final fine-grid maximum relative total energy drift 1.69200033e-4; max normalized D increase between sampled points 3.70389120e-5 (nonzero numerical violation of exact monotonicity, reduced by refinement); max E*t*(1-v_*)/D0=0.632170006; max endpoint velocity change between final two grids 4.79390e-4. The coarse 80 grid sometimes overestimated terminal velocity; no claim those points obey exact energy at machine precision. Fine-grid values below v_* in all eight cases; measured residual energy is nonzero, as expected for finite T. The analytic terminal theorem is not inferred from finite numerics.

Final rows (case, relative H error, largest normalized E envelope ratio, normalized D increase, v_* - v_end, E_end, v_end, v_*, D_end/D0):
0 4.03510060e-5 .632170006 3.08773346e-5 .00147108532 .000861335119 .416243712 .417714797 .468577750
1 1.34976773e-4 .470329063 2.40595455e-5 .00179324341 .00240579153 .612675009 .614468253 .517823493
2 7.14452226e-5 .595988787 1.85418947e-5 .00159459466 .00184250857 .584955450 .586550045 .826679657
3 1.49007507e-4 .483024436 3.09477487e-5 .00161457313 .00220174263 .612853680 .614468253 .513807613
4 1.69200033e-4 .491524015 3.70389120e-5 .00148894833 .00207125541 .612979304 .614468253 .511088877
5 1.34129660e-4 .471124205 2.38586725e-5 .00178473981 .00239416402 .612683513 .614468253 .517584123
6 1.36185802e-4 .467504404 2.34479573e-5 .00183426032 .00245822411 .612633992 .614468253 .518801181
7 1.33979075e-4 .477465104 2.43969002e-5 .00169915576 .00228773234 .612769097 .614468253 .515661113

Replay (final resolution):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
rng=np.random.default_rng(151)

def run(N,v0,E0,coeff,power=3,Tmax=4.):
    y=np.linspace(0,1,N+1); h=1/N; yi=y[1:-1]; t0=1/v0
    f=y*y*(1-y*y)**power*sum(c*y**(2*j) for j,c in enumerate(coeff)); g=np.zeros_like(y)
    def grad(z):
        a=np.empty_like(z); a[1:-1]=(z[2:]-z[:-2])/(2*h); a[0]=(-3*z[0]+4*z[1]-z[2])/(2*h); a[-1]=(3*z[-1]-4*z[-2]+z[-3])/(2*h); return a
    def unpack(z):
        a,v=z[-2:]; f=np.r_[0,z[:N-1],0]; g=np.r_[0,z[N-1:2*N-2],0]; fy=grad(f); g[-1]=-v*fy[-1]; return a,v,f,g,fy
    def obs(T,z):
        a,v,f,g,fy=unpack(z); R=a*t0*np.exp(T); V=np.zeros_like(y); V[1:]=2*(f[1:]/y[1:])**2
        E=simpson(g*g+fy*fy+V,x=y)/(2*R); D=t0*np.exp(T)*E+simpson(y*g*fy,x=y); return E,D,1/np.sqrt(1-v*v)+E
    z=np.r_[f[1:-1],g[1:-1],v0,v0]; z[:N-1]*=np.sqrt(E0/obs(0,z)[0]); Et=obs(0,z)[2]; vinf=np.sqrt(1-Et**-2)
    def rhs(T,z):
        a,v,f,g,fy=unpack(z); t=t0*np.exp(T); R=a*t; fyy=(f[2:]-2*f[1:-1]+f[:-2])/h**2; gy=grad(g); F=(1-v*v)*fy[-1]**2/(2*R**2)
        return np.r_[(g[1:-1]+v*yi*fy[1:-1])/a,(v*g[1:-1]+fyy-2*f[1:-1]/yi**2+v*yi*gy[1:-1])/a,v-a,t*F*(1-v*v)**1.5]
    Ts=np.linspace(0,Tmax,161); sol=solve_ivp(rhs,[0,Tmax],z,t_eval=Ts,method='DOP853',rtol=2e-9,atol=1e-11); assert sol.success
    E,D,Etot=np.array([obs(T,z) for T,z in zip(Ts,sol.y.T)]).T; t=t0*np.exp(Ts); v=sol.y[-1]; a=sol.y[-2]; err=max(abs(Etot-Et))/Et; violation=max(E*t*(1-vinf)/D[0]); dinc=max(0,np.max(np.diff(D)))/D[0]; dv=vinf-v[-1]
    return np.array([err,violation,dinc,dv,E[-1],v[-1],vinf,D[-1]/D[0]])

cases=[(.2,.08,[1],3),(.35,.2,[1],3),(.5,.08,[1],3),(.35,.2,[1],4),(.35,.2,[1],5)]+[(.35,.2,[1,*rng.uniform(-.7,.7,3)],3) for _ in range(3)]
for i,(v,E,c,p) in enumerate(cases):
    a=run(160,v,E,c,p); b=run(320,v,E,c,p); print(i,'coarse',a,'fine',b,flush=True)
    assert b[0]<a[0] and b[0]<.0002
    assert b[1]<1.01 and b[2]<.00005 and b[3]>-.002
    assert abs(a[5]-b[5])<.001
print('all passed')
~~~

RESUME HERE: backreaction closes the prescribed-speed loophole for the stated TE shell family, but replaces it with an initial-energy-dependent speed and only an upper energy envelope. No universal arithmetic spectrum or RH-specific physical law. Next determine whether the late-time wave dynamics actually scatter to the coasting hyperbolic-ball modes under the derived R/t convergence, or whether mode mixing invalidates this connection. No independent laboratory validation, full PDE existence, independent solver, external replay or fresh CI. Manager should audit moving-domain signs and the global-solution qualification. P1/G1 OPEN.
