# P-U11 — autonomous expanding transverse oscillator cavity, 2026-12-02 UTC
URT Spiral Structure lane. Physics-first. Root AGENTS (read), CONTINUITY_PROTOCOL (read), current BOARD P-M11 (blob 668701a6dd860b5492a6c7b20cfb7e1e675893a4), preceding U10 (commit 3e72f1975dfa351aa36fac50937cc7ec784f475e; fetched live file) inspected. Current board still calls the already completed U9/U10 nonlocal orbital experiment; follow U10's RESUME HERE to test a dynamic finite transverse boundary, not another free-space orbit. P-M11 manager already investigated ideal ray recoil and log-bounce time; this experiment is a continuous multimode transverse oscillator Hamiltonian, not moving-mirror ray collisions or equilibrium counting. Previous results untouched; full earlier transcripts not separately recovered. Status: exact reduced-model result, numerical simulation executed, physical identification OPEN; no new fundamental law and no RH proof.

## Hypothesis, model, units
Can an autonomous finite transverse region exchanging energy reciprocally with confined waves generate a logarithmic clock, a half-power envelope and an independently selected spectral law? Define a reduced classical oscillator Hamiltonian (not the exact moving-wall Maxwell Hamiltonian):
H = P_R^2/(2 M) + (1/2) sum_j [p_j^2 + kappa_j^2 q_j^2/R^2].
R>0 is cavity scale, M its constant generalized inertia, p_j=dot q_j for mass-normalized coordinates. R has length units, kappa_j speed units, physical angular frequency of fixed R is kappa_j/R. In a fixed-shape 2D Dirichlet scalar cavity the instantaneous kappa_j=c sqrt(lambda_j), lambda_j the dimensionless reference-domain Laplacian eigenvalues. Rectangle with sides R and h R gives kappa_mn=pi c sqrt(m^2+n^2/h^2). The model retains reciprocal radiation pressure but neglects moving-basis terms, material losses, wall internal modes and mode conversion; it is an exact finite Hamiltonian in its own right, only a proposed reduced realization for a physical cavity. Non-adiabatic moving boundaries in general have additional mode interactions: see Cheung and Law arXiv:1107.1315 and Garcia Martin-Caro et al. Phys Rev D 110, 025007 (2024), DOI 10.1103/PhysRevD.110.025007. No claim of an exact electromagnetic moving-boundary result. Fixed aspect ratio is a holonomic constraint, not shape selection; no spiral, arithmetic frequency, RH amplitude, or golden phase prescribed.

Hamilton equations give Rddot=sum_j kappa_j^2 q_j^2/(M R^3)>=0, q_jddot+kappa_j^2 q_j/R^2=0. Total H is conserved by autonomy. Assume finite mode count, M>0, kappa_j>0, R0>0, V0=Rdot(0)>0. Then R>=R0+V0 t, V increases to V_infty in [V0,sqrt(2H/M)], and R/t tends to V_infty. No external drive imposes the expansion.

## Exact late-time theorem for this Hamiltonian
Set tau=ln(R/R0), V=Rdot, u_j=q_j/sqrt(R), prime=d/dtau, b=R Rddot/V^2=d ln V/dtau. Then
u_j''+b u_j'+[kappa_j^2/V^2-1/4+b/2]u_j=0,
and H=M V^2/2 + sum_j [V^2(u_j'+u_j/2)^2+kappa_j^2 u_j^2]/(2R).
b>=0 and integral_0^infty b dtau=ln(V_infty/V0)<infty. This also proves the expansion is global: finite-time R bounded away from zero and V, oscillator coordinates/momenta bounded by energy over bounded R; no finite-time singularity.

For completeness V_infty=sqrt(2H/M), even with soft modes. Write x=(u,u') and x'=(A_inf+D(tau)+b B)x, where A_inf=[[0,1],[1/4-kappa^2/V_infty^2,0]], D->0, B constant. The spectral abscissa r=max(0,Re sqrt(1/4-kappa^2/V_infty^2)) is strictly less than 1/2 because kappa>0 and V_infty is finite. Choose r<r1<r2<1/2. The finite matrix exponential satisfies ||exp(A_inf t)||<=C exp(r1 t), including the repeated-root case. Variation of constants and Gronwall on a sufficiently late tail where C||D||<r2-r1 give ||x||=O(exp(r2 tau)), using integrability of b. Thus each mode energy is O(exp(-(1-2r2)tau)); taking the limit in the conserved H gives the stated V_infty. This estimate also gives V_infty-V=O(exp(-delta tau)) for some delta>0 (minimum over finitely many modes), hence D integrable. b is already integrable.

For each mode with kappa/V_infty>1/2, let Omega=sqrt(kappa^2/V_infty^2-1/4). The transformation y=exp(-A_inf tau)x has an integrable linear coefficient since the harmonic exp(±A_inf tau) is bounded. Its evolution matrix converges to an invertible limit (inverse also bounded/convergent by the same integral bound). Therefore for nonzero initial mode,
u=A cos(Omega tau)+B sin(Omega tau)+o(1), with corresponding derivative asymptotic and A^2+B^2>0.
For a normalized reference transverse mode f(x/R) in d dimensions, the physical scalar amplitude at a fixed comoving point is R^(-d/2)q f, so in d=2 it is R^(-1/2) times the harmonic above. Other d give R^((1-d)/2); the half exponent is not a universal dimension-independent law. All supercritical modes have O(1/R) energy, and if every mode is supercritical then V_infty-V=O(1/R), R=V_infty t+O(log t) by time integration. General finite sets still have R/t->V_infty, so tau=log t + constant+o(1). The critical mathematical condition is kappa/V_infty=1/2; below it the limiting u dynamics has real eigenvalues ±sqrt(1/4-kappa^2/V_infty^2), not persistent harmonic log phase. The oscillatory theorem is not claimed at equality.

This generates a logarithmic *time phase* and an inverse square root *local amplitude* without forcing either function of time. Physical angular frequency redshifts as sqrt(kappa^2-V_infty^2/4)/R. But it does NOT generate prime statistics or zeta resonances: Omega depends on independently set material/geometric eigenvalue and on total prepared energy. The half envelope is a dilution consequence, and an ordinary subluminal rectangular cavity has kappa>=pi c and V_infty<c, so it is far from the mathematical 1/2 frequency threshold. The square degeneracy Omega_21=Omega_12 is retained, while changing aspect splits it. Formally the fixed-shape 2D Laplacian has Weyl growth sqrt(lambda_j) proportional to sqrt(j), not log j, for large eigenvalue rank; this is a statement about the prescribed reference spectrum, not an infinite-mode backreaction result.

The complex quadrature of a single oscillatory local mode traces a decaying logarithmic spiral asymptotically: radius R^(-1/2), angular slope Omega per tau. The per-turn radius multiplier is exp(-pi/Omega), dependent on the mode. If sampled with tau step 2 log(pi/e), the inverse URT radial multiplier e/pi is reproduced by the sampling convention, but the angle increment is 2 Omega log(pi/e), not a selected golden angle. No interacting RH/golden spiral law is implied. Multimode energy exchange via the common wall changes the clock but does not lock its frequencies to arithmetic.

## Executed local numerical experiment
Use R0=c=1, M=100, initial V=.15, four modes (m,n)=(1,1),(2,1),(1,2),(2,2), initial q uniform [.08,.18] and p uniform [-.3,.3], seed 1, same preparation for shape and power-law controls. Integrate exact reduced equations in log R via DOP853; estimate unwrapped phase slope and log quadrature envelope slope on last two log-scale units. No fitted constants or arithmetic input. 13 runs (including refinement), then repeated with added direct local-envelope diagnostic; exit zero. The all-supercritical scale-law result is checked against random frequencies, changed preparation and geometric shape, rather than treating the measured half exponent as distinctive.

|model|energy-predicted V_infty|measured phase slopes (radians per log R)|quadrature envelope slopes|
|---|---:|---|---|
|square|.264811096|16.770881,26.524161,26.524161,33.552940|-.500000 each (rounded)|
|rectangle h=.8|.285571784|17.604061,25.942414,29.618506,35.218770|-.500000 each|
|rectangle h=1.3|.248658906|15.932493,27.069369,23.178026,31.876751|-.500000 each|
|rectangle h=2|.234285753|14.984244,27.640436,18.957693,29.980998|-.500000 each|
|square changed V0=.25,seed=4|.315411596|14.077465,22.266848,22.266848,28.168245|-.500000 each|
|random 0|.244095969|25.076419,21.102173,19.587132,33.043361|-.500000 each|
|random 1|.249232047|24.393223,25.978669,17.878034,30.840461|-.500000 each|
|random 2|.258732738|26.349397,25.370994,24.963335,30.423773|-.500000 each|
|random 3|.260716463|32.831323,22.942245,31.855206,27.022722|-.500000 each|

Square analytic asymptotic Omega=(16.770104,26.522932,26.522932,33.551386); last-window finite-radius correction is expected, not numerical uncertainty. Vlast=.2648070115 vs predicted .2648110962. Changing solver rtol 1e-9 to 1e-11 changes phase slope by max 2.24e-8 and envelope slope by 9.98e-10; square energy drift improves from 4.96e-9 to 4.40e-11. Across all runs max relative energy drift 8.08e-9. Four random spectra drawn from the square kappa range, seed 20261202. All preserve half envelope but not square frequencies.

Generic power control H uses omega(R)=kappa/R^a in nondimensional R units (in dimensional form omega=(kappa/R0)(R/R0)^(-a)). At a=.5, tau horizon 7, quadrature slopes ~-.750000 (as adiabatic q amplitude ~R^(a/2) and local dilution 1/R); phase slope 351.348 to 702.697 in last window, not stationary log frequency. a=1.5 at tau=14: direct log absolute local-amplitude slopes -.003369,-.005799,-.002815,-.009493, no persistent phase rotations in late window. Do not interpret artificial quadrature when limiting Omega^2<0. These are numerical controls, not a general theorem for arbitrary a.
Soft oscillator control (not cavity modes) kappa=(.04,.08,.15,.30), V0=.20, tau=15: V_infty=.201486164, Vlast=.201379162; first two nonoscillatory direct slopes -.041210,-.196353, latter two phase slopes .552193,1.403392 vs predicted .551573,1.402473, with quadrature envelope slopes -.500000,-.499997. First two direct slopes are consistent with real-root slow decay, not evidence of an arithmetic critical line. Finite simulations only.

## Reproduction: local Python / NumPy / SciPy, no CI or laboratory evidence
Run as a standalone script, OPENBLAS_NUM_THREADS=1 python file.py. All calculations below executed.
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import linregress
from math import pi

def run(label,k,a=1.,v0=.15,seed=1,M=100.,tol=1e-9,T=10.):
    k=np.array(k);n=len(k);rng=np.random.default_rng(seed)
    Q=rng.uniform(.08,.18,n);P=rng.uniform(-.3,.3,n)
    y0=np.r_[v0,Q,P/v0-Q/2,0.]
    E0=M*v0*v0/2+np.sum(P*P+k*k*Q*Q)/2
    vf=np.sqrt(2*E0/M)
    def rhs(tau,y):
        V=y[0];u=y[1:n+1];w=y[n+1:2*n+1]
        acc=a*np.sum(k*k*u*u)*np.exp(-2*a*tau)/M
        b=np.exp(tau)*acc/(V*V)
        return np.r_[b*V,w,-b*w-(k*k*np.exp(2*(1-a)*tau)/V**2-.25+b/2)*u,np.exp(tau)/V]
    ts=np.linspace(0,T,20001);s=solve_ivp(rhs,(0,T),y0,t_eval=ts,method='DOP853',rtol=tol,atol=tol*.01)
    assert s.success
    V=s.y[0];u=s.y[1:n+1];w=s.y[n+1:2*n+1];R=np.exp(ts)
    E=M*V*V/2+np.sum(V**2*(w+u/2)**2/R+k[:,None]**2*u*u*R**(1-2*a),axis=0)/2
    err=np.max(abs(E/E0-1));assert err<2e-6
    om=np.sqrt(np.maximum(k[:,None]**2*R**(2*(1-a))/V**2-.25,1e-16))
    mask=ts>=T-2
    phase=np.unwrap(np.angle(u-1j*w/om),axis=1)
    slopes=[linregress(ts[mask],p[mask]).slope for p in phase]
    amps=np.sqrt(u*u+(w/om)**2)/np.sqrt(R)
    decay=[linregress(ts[mask],np.log(amp[mask])).slope for amp in amps]
    direct=[linregress(ts[mask],np.log(np.maximum(abs(z[mask]),1e-300)/np.sqrt(R[mask]))).slope for z in u]
    print('direct local slopes',label,np.round(direct,6))
    print(label,'a',a,'T',T,'vf',vf,'Vlast',V[-1],'Eerr',err,'phase slopes',np.round(slopes,6),'amp slopes',np.round(decay,6),'V ratio',V[-1]/vf,'omega predicted',np.round(np.sqrt(np.maximum((k/vf)**2-.25,0)),6),'nfev',s.nfev,flush=True)
    return np.array(slopes),np.array(decay)

def rect(aspect):
    return pi*np.sqrt(np.array([m*m+(n/aspect)**2 for m,n in [(1,1),(2,1),(1,2),(2,2)]]))

if __name__=='__main__':
    p,d=run('square',rect(1));p2,d2=run('square refined',rect(1),tol=1e-11)
    print('refinement',max(abs(p-p2)),max(abs(d-d2)))
    for aspect in [0.8,1.3,2.0]:run('rectangle '+str(aspect),rect(aspect))
    run('different preparation',rect(1),v0=.25,seed=4)
    rng=np.random.default_rng(20261202)
    for j in range(4):run('random '+str(j),rng.uniform(min(rect(1)),max(rect(1)),4))
    run('power .5',rect(1),a=.5,T=7.)
    run('power 1.5',rect(1),a=1.5,T=14.)
    run('soft threshold control',[.04,.08,.15,.30],v0=.20,T=15.)
~~~

## Discriminating physical prediction and manager handoff / RESUME HERE
If realizable in a reciprocal variable-scale resonator with negligible moving-basis conversion and losses, measure R(t), total energy and independently calibrated kappa; test the phase slope sqrt(kappa^2/V_infty^2-1/4), the comoving two-dimensional local envelope R^-1/2, the energy transfer into the scale degree of freedom, and deliberate aspect/preparation changes. R(t) should not be imposed. A more accurate physical implementation needs the omitted moving-wall terms; no measured apparatus and no claim of physical identification. The same half exponent for random spectra is a strong null control against using half-power decay plus log time as an arithmetic diagnostic; this does not falsify broader RH-as-physics. P1 OPEN. Manager can audit the finite-dimensional theorem and distinguish from ideal recoil, cusp modes and abstract criteria. Next single action: derive and test the actual moving-basis couplings of a 2D homothetic scalar cavity with reciprocal boundary inertia (or a well-defined Galerkin model with mode-count refinement); check whether log-time phases survive full coupling and whether the half envelope is altered. No routine user notification, no schedule or old archive changes.
