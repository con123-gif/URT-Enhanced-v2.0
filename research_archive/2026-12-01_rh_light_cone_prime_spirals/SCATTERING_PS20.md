# PS20 — 2026-12-02: native closed cusp mode defeats single-channel optical calibration

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated two-mode positive-energy boundary model, analytic asymptotic counterexample, and local numerical receipts. P1 OPEN. Manager audit requested. Read AGENTS.md, CONTINUITY_PROTOCOL.md 61459cfd, BOARD.md dc0758a7 (P-M23 scattering handoff), PS12, PS15 88fcf417, PS16 e8f22080, PS18 d224e46a, PS19 90310e9d and causal-double-notch note. Directory listing confirmed PS20 absent. PS19 proves scalar optical-calibration robustness but explicitly leaves transverse feedback unpaid. This is that follow-up, not a new scalar layer repetition or shape/thermal experiment. Old Cathedral gates/queues and full old conversation transcripts not reread; user superseded these assignments. No old notes, manager board, protected files, schedules or physical gates changed. No CI or laboratory execution.

## Positive wave system and exact feedback identity

Use dimensionless r=log(y/Y), t=c_wave*t_phys/ell, m=1/2, b=2pi H with H=1.25 as PS15. Two independent radial cusp equations for j=0,1:
 n(r)^2 v_j,tt - v_j,rr + (m^2+j^2 b^2 exp(2r)) v_j=0, r>=0.
The potentials come from conjugating the constant and first cosine transverse modes of a hyperbolic cusp, not from a prime frequency prescription. n=1 except for a common positive smooth layer 0<=r<=L, n=1 and n'=0 at both endpoints. Only j=0 is propagating at infinity; j=1 turns and decays. This is a two-mode wave network with an explicitly specified ideal converter at its inner boundary, NOT a complete modular/Hecke quotient or a truncation error bound for one. At r=0 impose v along e=(cos theta,sin theta) and v_r perpendicular to e. This is mixed Neumann/Dirichlet after a constant orthogonal change of basis, self-adjoint, no work at the port (v_t dot v_r=0), and positive conserved energy E=1/2 sum integral(n² v_t²+v_r²+(m²+j²b² e^(2r))v²)dr including exterior. Mass and potential positive, and continuum cutoff omega=m unchanged. For physical wave measurement omega_phys=c_wave omega/ell. No arithmetic input.

Use exp(-i omega t), k=sqrt(omega²-m²)>0, outgoing A and incoming B at r=0 defined by v=A+B, v_r=ik(A-B). These are local normalized amplitude coordinates, not an assertion that the j=1 potential vanishes at the port. The boundary condition gives A=S B with S=2 e e^T-I. Put a=cos(2 theta), and let beta_n=B1/A1 denote the unit-modulus closed-channel return. Eliminate channel 1:
 R_core=A0/B0=f_a(beta_n), f_a(z)=(a+z)/(1+a z).
For 0<theta<pi/2, |a|<1 and denominator >=1-|a| on the unit circle. theta=0 is exactly decoupled R_core=1 (use this value at removable 0/0); theta=pi/4 is exact swap R_core=beta_n. Since the closed channel carries no flux at infinity and the boundary is conservative, |R_outer|=1. This is exact feedback, not a dissipative extra open port.

For the layer apply PS19 Liouville coordinate x=int n dr separately to each channel. The transformed compact potentials are
 V_j=(m²+j² b² exp(2r))/n²+n''/(2n³)-3(n')²/(4n⁴).
For fixed L,b,j,n these are bounded/integrable on [0,D], D=int n dr. Subtract m² and use PS19 traveling-basis transfer estimate ||U_j-I||<=exp(||V_j-m²||_1/k)-1. This is O(1/k) with constants depending on the transverse potential and n. The exterior closed return beta_R(k) at r=L is independent of the layer and unit-modulus because the decaying solution is real. Matching local bases across the layer (n=1,n'=0 at endpoints) gives beta_n=exp(2ikD) beta_R+O(1/k), uniformly in beta_R. For unloaded layer n=1, D=L, beta_1=exp(2ikL)beta_R+O(1/k). Therefore beta_n=exp(2ik delta)beta_1+O(1/k), delta=D-L>0. Same transfer estimate gives
 R_n=exp(2ikD) f_a(beta_n)+O(1/k),
 R_1=exp(2ikL) f_a(beta_1)+O(1/k).
Errors uniform in real k at sufficiently large k, for fixed |a|<1, since f_a Lipschitz on unit circle with constant <=(1+|a|)/(1-|a|). No uniform bound as theta tends to decoupling or j scales with k. For decoupled port PS19 applies directly.

Single-channel calibrated ratio is C(k)=R_n/R_1 exp(-2ik delta). Then
 C(k)= f_a(exp(2ik delta) beta_1)/f_a(beta_1)+O(1/k).
At k_s=(2s+1)pi/(2 delta), f_a(-z)-f_a(z)=-2(1-a²)z/(1-a² z²) for |z|=1. Hence
 liminf_(s->infty) |C(k_s)-1| >= 2(1-a²)/(1+a²) >0.
For exact swap the limit is 2, and C(k)=exp(2ik delta)+O(1/k), so subtracting a second optical roundtrip restores small phase in that special case. For partial conversion the full nonlinear feedback phase cannot in general be replaced by the open-channel transit correction. This rigorously defeats the extension of the PS19 uniform scalar phase bound to a native closed transverse return even with smooth positive loading and unchanged asymptotic threshold, without any arithmetic. It does NOT show that a fixed-length Fourier coefficient survives high k, or that a prime harmonic is destroyed in actual modular scattering. The ratio may contain a phase ramp and a rapidly varying chirp; these must be separated before inferring fixed-length lines. This is a scoped model counterexample, not an RH or fundamental-law falsification.

## Independently generated logarithmic delay

Unloaded closed mode has decaying solution K_(ik)(b exp(r)). The classical turning point r_t=log(k/b) (k>b) and roundtrip radial phase derivative in geometric optics is
 tau_rad=2 int_0^r_t k/sqrt(k²-b²exp(2r)) dr=2 arcosh(k/b)~2 log(2k/b).
The integral follows by substitution z=b exp(r)/k; derivative of the action has no turning endpoint term since local momentum vanishes there. Physical group delay equals (ell/c_wave)*(omega/k)*tau_rad. This is an ordinary wave mechanism generating logarithmic time without primes or zeta modes. For comparison, an independently specified confining power wall b²(1+r)^p, p>0, instead gives roundtrip radial delay asymptotic 2(k/b)^(2/p) int_0^1(1-u^p)^(-1/2)du, by scaling the turning integral; no numerical power-wall solve claimed. Exponential geometric compression, rather than arithmetic, determines the log law in this example. The exact Bessel phase calculation below checks that this ray prediction is approached by the quantum/wave response, not a premise of it.

## Executed local receipts

Python NumPy/SciPy and mpmath in sandbox. Exact constant-cell transfer (not Liouville approximation), two independently propagated channels, 3 layer profiles smooth sin^4, power polynomial, seeded random smooth Fourier profile, equal positive density amplitude .35 and L=.65. The parameters are controlled physical inputs, not fitted to arithmetic. Closed-channel exterior obtained from imaginary-order Bessel power series (DLMF 10.25.2 and 10.27.4, https://dlmf.nist.gov/10.27.E4 and https://dlmf.nist.gov/10.25.E2). Use v=Im(exp(i phi) S), v_r/k=Im(exp(i phi) Sd)/k, where phi=k log(z/2)-Im log Gamma(1+ik); S=sum terms (z²/4)^j/[j!(1+ik)_j], Sd=sum (ik+2j) terms. Common real normalization cancels in beta. Eight independent high-precision mpmath K/derivative ratio comparisons at k=16,32,128,512 and r=0,L, maximum complex reflection discrepancy 1.09e-12. Unloaded backward propagation vs exact K pair at r=0, N1024, maximum complex difference over 257-point bands K=32..512 <=7.92e-7. No interval enclosures.

Bands [K,2K], K=32,64,128,256,512, 257 points each, N1024. Across 3 profiles and 3 angles (0,pi/8,pi/4), max unit modulus error <=5.56e-15. Smooth decoupled max |C-1| .000971665,.000465728,.000231339,.000114095,.000054063; partial converter max >1.9994 in each band. Full swap max >1.9989. At K512 max decoupled error over all profiles 8.30e-5; full swap error from leading phase approximation <=.00916; partial converter leading approximation can have substantial max error .7851 at K512 due to separate O(1/k) errors in transverse propagation and steep phase feedback. Do not interpret finite-band asymptotic agreement as uniformly accurate at these frequencies. More informative subsequence uses exact unloaded return below.

Optical delta smooth .04026608749356, power .04360531545288, random .03748517356858. At five k_s with s=10,20,40,80,160, compare against f_a(-beta_1)/f_a(beta_1) using independently propagated unloaded beta_1. N4096 and N8192:
 theta=pi/8 theoretical lower limit 2/3; smooth |C-1| [1.018663,.747258,.683201,.887583,.678274]; power [.668989,1.088710,1.209350,1.493615,.679518]; random [.939545,1.935860,.838787,1.143812,1.139166].
 theta=pi/4 all 15 |C-1|>=1.9999908 (min). Max complex subsequence prediction discrepancy across both angles, all profiles and all 5 frequencies .00605; at final frequency <=.000405. Max change N4096 to N8192 2.66e-5. These frequencies are large dimensionless k (roughly 756 to 13451); a real material may disperse or have microscopic cutoff. Exact analytic asymptotic result independent of this numerical validation. The values are not claimed for the full Hecke geometry.

Independent logarithmic radial-delay check via exact unloaded Bessel phase difference centered h=.0001, k=16,32,64,128,256,512,1024,4096. Measured delay [2.41481988,4.05419900,5.59017411,6.95331263,8.35584471,9.74188655,11.12718071,13.89977658]; classical arcosh prediction [2.67632885,4.16490118,5.57444650,6.96642851,8.35413723,9.74078471,11.12716732,13.89978362]. At high k they agree closely; lower-frequency deviations measured, not fitted. No arithmetic targets used. No rigorous derivative error enclosure.

Physical discriminator: two coupled conservative guides, one constant transverse mode and one increasing transverse cutoff b exp(r), same independently calibrated density insert in both, variable inner mode conversion theta; measure complex open-port reflection, input/output flux, mode conversion and closed-mode storage. Compare open-only, partial-converter and swap controls with identical bulk threshold, physical reference planes and layer profiles. Open-only calibrated response falls as inverse k; at independently predicted optical phase flips partial converter retains a finite change, and swap gives an extra roundtrip optical phase. A separate closed-mode pulse or phase scan measures logarithmic turning delay versus frequency; distinguish log time from log-spaced prime spectral lines. Control finite length, damping, material dispersion, additional mode conversion, finite bandwidth and the physical feasibility of the ideal boundary condition. Exponential geometry alone is not a new arithmetic law. No routine notification warranted.

## Reproduction (executed Python formulas and loops; condensed print format)

~~~python
import numpy as np
from scipy.special import loggamma
from scipy.integrate import quad
import mpmath as mp
m=.5; H=1.25; B0=2*np.pi*H; L=.65; eps=.35
rng=np.random.default_rng(20261202)
coeff=rng.uniform(.2,1,4); coeff/=coeff.sum()
def density(r,kind):
    x=np.asarray(r)/L
    if kind=="smooth": b=np.sin(np.pi*x)**4
    elif kind=="power": b=(4*x*(1-x))**4
    elif kind=="random": b=np.sin(np.pi*x)**4*sum(c*(1+.5*np.cos(2*np.pi*(j+1)*x)) for j,c in enumerate(coeff))
    elif kind=="none": b=0*x
    return 1+eps*b
def kpair(k,r):
    k=np.asarray(k); z=B0*np.exp(r); order=1j*k
    phase=np.exp(1j*(k*np.log(z/2)-loggamma(1+order).imag))
    term=np.ones_like(order); S=term.copy(); Sd=order*term
    for j in range(1,101):
        term=term*(z*z/4)/(j*(j+order))
        S+=term; Sd+=(order+2*j)*term
    return (phase*S).imag,(phase*Sd).imag/k
def br(v,d): return (v+1j*d)/(v-1j*d)
mp.mp.dps=40
for k in [16,32,128,512]:
    for r in [0,L]:
        z=mp.mpf(B0)*mp.exp(r)
        v=mp.besselk(1j*k,z).real
        d=(-z*(mp.besselk(1j*k-1,z)+mp.besselk(1j*k+1,z))/2/k).real
        a,b=kpair(np.array([k]),r)
        print(k,r,abs(br(a,b)[0]-complex((v+1j*d)/(v-1j*d))))
def advance(k,v,d,kind,mode,N,back=False):
    h=L/N; rr=(np.arange(N)+.5)*h
    if back: rr=rr[::-1]; h=-h
    for r,n2 in zip(rr,density(rr,kind)):
        q=np.sqrt((k*k+m*m)*n2-m*m-(B0*np.exp(r))**2*mode+0j)
        c=np.cos(q*h); s=np.sin(q*h)
        v,d=c*v+(k/q)*s*d,-(q/k)*s*v+c*d
    return v,d
def response(k,kind,theta,N):
    v,d=kpair(k,L)
    v,d=advance(k,v,d,kind,1,N,True)
    b=br(v,d)
    a=np.cos(2*theta); R=(a+b)/(1+a*b)
    v,d=advance(k,1+R,1j*(R-1),kind,0,N)
    return (v-1j*d)/(v+1j*d),b
def predict(k,kind,theta):
    D=quad(lambda r:np.sqrt(density(r,kind)),0,L,epsabs=1e-12)[0]
    v,d=kpair(k,L); b=br(v,d)
    a=np.cos(2*theta)
    f=lambda z:(a+z)/(1+a*z)
    return np.exp(2j*k*D)*f(np.exp(2j*k*D)*b),D
for kind in ["smooth","power","random"]:
    for K in [32,64,128,256,512]:
        k=np.linspace(K,2*K,257)
        Rn,bn=response(k,"none",np.pi/4,1024)
        err0=max(abs(bn-br(*kpair(k,0))))
        vals=[]
        for th in [0.0,np.pi/8,np.pi/4]:
            r,b=response(k,kind,th,1024); r0,b0=response(k,"none",th,1024)
            p,D=predict(k,kind,th); p0,_=predict(k,"none",th)
            cal=r/r0*np.exp(-2j*k*(D-L))
            asym=p/p0*np.exp(-2j*k*(D-L))
            vals.append((max(abs(cal-1)),max(abs(cal-asym)),max(abs(abs(r)-1))))
        print(kind,K,err0,vals)
for kind in ["smooth","power","random"]:
    D=quad(lambda r:np.sqrt(density(r,kind)),0,L,epsabs=1e-12)[0]; delta=D-L
    js=np.array([10,20,40,80,160]); k=(2*js+1)*np.pi/(2*delta)
    print("D,delta",kind,D,delta)
    for th in [np.pi/8,np.pi/4]:
        r,b=response(k,kind,th,4096); r0,b0=response(k,"none",th,4096)
        cal=r/r0*np.exp(-2j*k*delta)
        r2,b2=response(k,kind,th,8192); r02,b02=response(k,"none",th,8192)
        cal2=r2/r02*np.exp(-2j*k*delta)
        a=np.cos(2*th); f=lambda z:(a+z)/(1+a*z)
        pred=f(-b02)/f(b02)
        print(th,k,abs(cal2-1),abs(cal2-pred),max(abs(cal-cal2)),max(abs(b2+b02)))
for k in [16,32,64,128,256,512,1024,4096]:
    h=1e-4
    t=np.angle(br(*kpair(np.array([k+h]),0))/br(*kpair(np.array([k-h]),0)))[0]/(2*h)
    classical=2*np.arccosh(k/B0)
    print(k,t,classical,t-classical)
~~~

At theta=0 the code uses the algebraic quotient where denominator was nonzero at sampled frequencies; exact analytic value is 1 including removable singularities. The common phase normalization and power series are checked against mpmath as above; at highest k no independent high-precision check claimed. The numerical receipt is local, not CI. 

RESUME HERE: retain the scoped PS19 scalar theorem; PS20 proves it cannot be promoted to uniform physical port phase when transverse conversion returns. Next question is whether logarithmically chirped transverse returns leave *fixed length* correlations after physically calibrated phase/delay subtraction; isolate a fixed finite-length window with native closed-mode phase and contrast true modular prime-power lines from PS12. No further broad generic decay simulations. P1 OPEN, manager audit requested.
