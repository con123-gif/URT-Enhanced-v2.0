# PS132 — quantized cusp return delays and the nonuniform grazing limit
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite-wall delay formula; numerical evidence and leading Airy approximation for the grazing law; continuum certification, pulse propagation and laboratory identification OPEN. No claim of literature priority or RH proof.

Continuity: root AGENTS, opening native state/log/protocol and continuity, SCATTERING.md (searched angular/Bessel/group-delay overlap), BOARD.md (latest M143 and grazing/Airy overlap), PS131 at branch and previous commit 8330f47933b227d63c1b89b35f8158875a3c64eb read. PS2 already derived exponential wall logarithmic phase delay and compared Bessel reflection; PS5/6 already studied nonseparable angular conversion. Do not count either as new. PS131 established classical single-cusp flux survival sech(t/2), smooth integer winding distribution and no nonreal survival poles. New question is the finite set of angular channel delays, quantization of their empirical survival surrogate, and the near-grazing failure of pointwise ray convergence. Latest board reports magnetic return map, distinct. Full historical transcripts, native CI and auxiliary archive not exhaustively checked. Separate project; no old gates, board, registry or workflow edits. All lengths measured in R, time in R/c.

## Model and exact delay
Use actual scalar wave on metric dr^2+a(r)^2 dx^2, x mod 1, attached to a cylinder a=1 at r<=0. a(0)=1 and (log a)'(0+)=-1. The junction has a first-derivative kink, but weak physical matching is continuity of field and a times radial derivative. Static energy 1/2 int a(|u_t|^2+|u_r|^2)+a^-1|u_x|^2 is positive and conserved including port flux. Angular j integer, b=2pi |j|; u=a^-1/2 v on the cusp, so
 -v''+[b^2/a^2 + (log a)''/2 + ((log a)')^2/4]v = omega^2 v.
The cylindrical incoming radial momentum is p=sqrt(omega^2-b^2)>0; it is NOT sqrt(omega^2-1/4-b^2). For nonzero j let v be a real decaying solution, or impose fixed terminal Dirichlet v(L)=0. Put A=v(0), B=v'(0)+A/2. The +A/2 is required by physical matching (not an arbitrary contact fit). R=(ipA-B)/(ipA+B) has unit modulus for every real omega with open channel. Both A and B cannot vanish. For finite wall fixed L, Wronskian differentiation of the ODE yields A*dB/domega - B*dA/domega=2omega I, I=int_0^L v^2 dr. (For decaying solution and convergent differentiated boundary term, use L=infinity.) Therefore exact Wigner reflection delay in dimensionless time is
 D = d arg R/domega = 2(2 p omega I - (omega/p) A B)/(B^2+p^2 A^2).
The second term is a port/interference contribution, not stored energy. It can be important for grazing. Positive unit flux alone does not certify D. Normalization of v cancels. For exponential a, exact infinite-cusp solution K_(ik)(b exp r), k=sqrt(omega^2-1/4); v'(0)=-b Re K_(1+ik)(b). Source: NIST DLMF https://dlmf.nist.gov/10.45 (imaginary-order modified Bessel equation) and https://dlmf.nist.gov/10.25 (decaying solution). For j=0 exponential cusp there is an open transmitted channel above 1/4, not a returning angular ray; with this cylinder junction its reflection is generally nonzero. The tested ensemble deliberately excludes it, not a claim of complete flux survival.

## Quantization and nonuniform limit
Select omega_N=sqrt((2pi(N+1/2))^2+1/4), N positive integer. This is a chosen frequency grid away from exact channel openings, not fitting a target. Open nonzero |j|=1..N, both directions equivalent. Equal incident flux per |j| is one preparation approximating uniform classical q; q_j=2pi j/omega_N. Classical return time T_j=2 int_0^rt [1-q_j^2/a^2]^-1/2 dr, a(rt)=q_j. On exponential cusp T_j=2acosh(omega_N/(2pi j)), and empirical fraction of T_j>t is the count j<omega_N sech(t/2)/(2pi), divided by N. The strict-inequality integer count differs from continuous sech(t/2) by at most 2/N uniformly, and the largest sampled ray time is 2acosh(omega_N/(2pi))=2 log(2N+1)+o(1). This is a discretization of the classical delay distribution, not a literal coherent wave survival law. For the wave, compare the empirical group-delay histogram D_j with ray T_j, not a sharp time cutoff for bandlimited pulses. Any pulse test must resolve angular modes and have bandwidth small relative to channel opening and delay variation.

The subtle regime is j=N. Then b=2pi N, omega-b tends to pi, p~sqrt(2pi b). In the turning layer lambda=(2b^2)^(1/3), x=lambda r, smooth entrance log a=-r+O(r^2) gives the scaled radial equation
 v_xx=[x - p^2/lambda^2 + O(lambda^-1 x^2)+O(lambda^-2)]v
for bounded x (coefficient constants depend on profile). p^2/lambda^2=O(b^-1/3) tends to zero. The decaying Airy approximation gives B/A ~ -C lambda, I/A^2 ~ C^2/lambda with C=-Ai'(0)/Ai(0)=0.7290111329472271 (identity int_0^infty Ai(x)^2 dx=Ai'(0)^2 from derivative of x Ai^2-Ai'^2). Substitution in the exact formula gives leading prediction
 D_N ~ 2 omega_N/(p C lambda) proportional to N^(-1/6),
 whereas ray T_N ~ 2p/omega_N proportional to N^(-1/2).
The ratio therefore grows as N^(1/3); the port term dominates the dwell contribution, which is O(N^-1/2). This is not a long-lived cusp mode or an exponential decay law; it is a near-grazing phase-delay measurement. Treat the infinite-domain Airy step as asymptotic prediction here, not an error-certified theorem. At fixed scaled Dirichlet wall M, the scaled coefficients converge uniformly on bounded intervals and the limiting solution is Ai(x)Bi(M)-Bi(x)Ai(M); its boundary slope tends to the Airy slope as M increases. The numerical test uses two finite margins, not a uniform infinite-wall error theorem. For a local experiment the time unit R/c must be calibrated independently. The same leading coefficient is predicted for controls with the same entrance log slope, even a golden exponent taper or compact irregular perturbation. No zeta or prime amplitudes appear.

## Executed experiment
Local container Python NumPy/SciPy/mpmath, OPENBLAS_NUM_THREADS=1 python /tmp/ps132.py, exit 0. Profiles exponential, power alpha=1, power alpha=golden ratio, one seeded compact irregular profile. Power controls log a=-alpha log(1+r/alpha), same entrance slope and radius; alpha=1 has infinite area, no modular equivalence asserted. Irregular coefficients seed 132, approximately [-.05003581,.04265322,.03432577]; monotonicity sampled at 1001 points. Exact geometry potential included for each. Backward ODE from Dirichlet wall at rt+margin/(2omega^2|log a'(rt)|)^(1/3); margins 5 and 7 and tolerances 2e-8 and 2e-10 combined. 144 angular/frequency/profile cases, 288 ODE solves, each with ray quadrature. Three independent exact Bessel delay and complex reflection checks. All first-script assertions passed. Max absolute delay refinement discrepancy 3.3579987913867626e-5; max complex reflection refinement discrepancy 4.694531539107785e-6; max unit-flux discrepancy 2.220446049250313e-16. Bessel max complex difference 1.0519874260902962e-9, delay 3.1841751886035014e-10. All maximum delays at j=1. For each tested N and geometry, max empirical histogram difference between ray and wave delays was exactly 1/N (empirical step comparison only). Exponential median relative delay errors for N=4,8,16,32: .03285733,.01183295,.00563701,.00238191; max relative errors .12036,.03374,.10307,.29184, so do NOT infer uniform convergence from median. Largest wave delays 4.43380952,5.66780086,6.96199783,8.33618383, versus ray 4.36960827,5.65955833,6.99119934,8.34830700. At N=16 max delays for power1, golden power, irregular:49.73170672,21.84681324,6.97376031. Nonhyperbolic power controls therefore give much longer max returns at the same angular cutoff.

Second command actually executed (exit 0; no programmed assertions in this second exploratory command): 20 grazing cases (N=32,128,512,2048,8192 across all four geometries, 40 ODE solves plus 20 ray quadratures). Exponential D= .45618478,.32896942,.24680202,.18939264,.14727316; ray T=.35312895,.17672355,.08838170,.04419334,.02209698. D/D_Airy=1.25650538,1.15150489,1.09080189,1.05521268,1.03395812. At N=8192 all four D/D_Airy between 1.03395811 and 1.03405171, maximum D/T about 6.665. Maximum two-margin delay difference in second run 2.82779094e-7. Geometry, input frequency grid, cylinder junction, seed, integration tolerances and wall margins investigator-selected. No fitted constants, no arithmetic input. No full pulse propagation, no interval certification or independent audit. The frequency-domain physical prediction is falsifiable by angular-resolved narrowband reflection phase measurement, not a measurement of actual signal duration. This explains a generic finite-frequency limit of the classical half-rate, but does not establish a fundamental arithmetic law or decisively falsify the broader RH hypothesis.

## Reproduction (first script)
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
import mpmath as mp
pi=np.pi
phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(132)
cs=rng.uniform(-.07,.07,3)
def profile(r,s):
    if isinstance(s,float):
        return -s*np.log1p(r/s),-1/(1+r/s),1/s/(1+r/s)**2
    if s=='exp' or not 0<r<2: return -r,-1.,0.
    z=pi*r/2; w=np.sin(z); c=np.cos(z); h=pi/2
    f=w**4; fp=4*h*w**3*c; fpp=4*h*h*(3*w*w*c*c-w**4)
    j=np.arange(1,4); g=np.sum(cs*np.sin(j*z)); gp=np.sum(cs*j*h*np.cos(j*z)); gpp=-np.sum(cs*(j*h)**2*np.sin(j*z))
    return -r+f*g,-1+fp*g+f*gp,fpp*g+2*fp*gp+f*gpp

def solve(w,j,s,margin,tol):
    b=2*pi*j;p=np.sqrt(w*w-b*b)
    rt=brentq(lambda r:profile(r,s)[0]-np.log(b/w),0,1000)
    a=abs(profile(rt,s)[1]); L=rt+margin/(2*w*w*a)**(1/3)
    def rhs(r,y):
        l,d,e=profile(r,s); V=b*b*np.exp(-2*l)+e/2+d*d/4
        return y[1],(V-w*w)*y[0],-y[0]**2
    sol=solve_ivp(rhs,(L,0),[0.,-1.,0.],rtol=tol,atol=tol*1e-2,method='DOP853',max_step=.1)
    assert sol.success
    u,v,I=sol.y[:,-1]; B=v+u/2
    R=(1j*p*u-B)/(1j*p*u+B)
    D=2*(p*2*w*I-w/p*u*B)/(B*B+(p*u)**2)
    return R,D,rt

def ray(w,j,s):
    q=2*pi*j/w
    rt=brentq(lambda r:profile(r,s)[0]-np.log(q),0,1000)
    def f(t):
        r=rt*(1-t*t); return 4*rt*t/np.sqrt(-np.expm1(2*(np.log(q)-profile(r,s)[0])))
    return quad(f,0,1,epsabs=1e-8)[0]

if __name__=='__main__':
    print('coefficients',cs,flush=True)
    for s in ['exp',1.,float(phi),'irregular']:
        assert max(profile(r,s)[1] for r in np.linspace(0,2,1001))<0
        for N in [4,8,16,32] if s=='exp' else [4,8,16]:
            w=np.hypot(2*pi*(N+.5),.5); A=[]
            for j in range(1,N+1):
                R,D,rt=solve(w,j,s,5,2e-8); R2,D2,_=solve(w,j,s,7,2e-10); T=ray(w,j,s)
                A.append([D2,T,abs(D-D2),abs(R-R2),abs(abs(R2)-1)])
            A=np.array(A); rel=abs(A[:,0]/A[:,1]-1); assert max(A[:,2])<.002; assert max(A[:,3])<.002; assert max(A[:,4])<1e-12
            t=np.unique(np.r_[A[:,0], A[:,1]]); t=np.r_[t,np.nextafter(t,-np.inf)]
            cdf=max(abs(np.mean(A[:,0,None]>t,axis=0)-np.mean(A[:,1,None]>t,axis=0)))
            print(s,N,'maxdelay',max(A[:,0]),'maxray',max(A[:,1]),'medianrel',np.median(rel),'maxrel',max(rel),'maxdmesh',max(A[:,2]),'maxRmesh',max(A[:,3]),'flux',max(A[:,4]),'cdf',cdf,'jmax',np.argmax(A[:,0])+1,flush=True)
    mp.mp.dps=40
    for N,j in [(4,1),(8,4),(16,16)]:
        w=np.hypot(2*pi*(N+.5),.5); R,D,_=solve(w,j,'exp',7,2e-10)
        b=2*mp.pi*j
        def RR(w):
            k=mp.sqrt(w*w-mp.mpf('.25'));p=mp.sqrt(w*w-b*b);u=mp.re(mp.besselk(1j*k,b));v=-b*mp.re(mp.besselk(1+1j*k,b))+u/2
            return (1j*p*u-v)/(1j*p*u+v)
        r=RR(mp.mpf(w)); d=mp.im(mp.diff(RR,mp.mpf(w))/r)
        print('Bessel',N,j,float(abs(r-R)),float(abs(d-D)),flush=True)
        assert abs(r-R)<1e-6 and abs(d-D)<1e-5
~~~
Second command, with first script saved as ps132.py:
~~~python
from ps132 import *
from scipy.special import airy
c=-airy(0)[1]/airy(0)[0]
print('Airy c',c)
for N in [32,128,512,2048,8192]:
    w=np.hypot(2*pi*(N+.5),.5); b=2*pi*N;p=np.sqrt(w*w-b*b); lam=(2*b*b)**(1/3); Dpred=2*w/(p*c*lam)
    row=[]
    for s in ['exp',1.,float(phi),'irregular']:
        R,D,_=solve(w,N,s,7,2e-10); _,Dc,_=solve(w,N,s,5,2e-8); T=ray(w,N,s);row.append((s,D,T,D/Dpred,abs(D-Dc)))
    print(N,row,flush=True)
~~~

Manager audit request: check exact weak matching, sign of Wronskian and port delay, then scope of Airy approximation. First run count includes 60 exponential + 3*28 other cases =144. Next action P1 OPEN: test narrowband incident pulses and subtract the port-interference delay by separately measuring stored cusp energy and reflected flux; compare physical wave energy survival with PS131 flux-ray survival and check noncommuting bandwidth/frequency limits. Do not treat an empirical phase-delay histogram as a literal energy survival law or continue generic threshold tests indefinitely; the global core/topology is still required for any arithmetic specificity. No notification-level discovery. No changes to other files or schedule.
