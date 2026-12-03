# PSI24 — 2026-12-03 — extensive competing saddle channels: marked extreme-value law

Preflight: root AGENTS 8db0201d, continuity 61459cfd, BOARD through P-M30 (many-channel saddle escape assignment), SPIRAL_INTERACTIONS blob 63cdcb79 and PSI23_MULTICHANNEL_ESCAPE.md from commit 90cfb42d522f706d2748b7e90908e84ee053e1a1. PSI23 fixed finite N and a fixed fastest channel; its limit does not cover increasing N and vanishing rate gaps. This is a distinct joint scaling experiment, not a repeated recurrence sweep. Full historical transcripts, separate specialist notes and unrelated Cathedral ledgers not exhaustively recovered. Dedicated AGENTS absent. No previous files, gates, workflows or schedules changed. No priority claim.

## Physical preparation and prediction

Dimensionless unit mass, independent time unit set by the upper endpoint of calibrated unstable rates, length unit fixed before preparation. Let L=log(1/e) be a preparation parameter (not a dynamical clock), b=.25, rate lambda_i=1-d_i in [.6,1], dmax=.4. Rates are independent disorder samples with P(d<=v)=(v/dmax)^beta, 0<=v<=dmax, beta>0. Independently sample initial seeds a_i=exp(-z_i), z_i exponential of rate alpha>0. Initial x_i=0,u_i=e*a_i. First positive exit is at max_i x_i=b. Compare N=N(L) with N/(dmax L)^beta -> kappa>0. This scaling is an externally prepared family of networks, not spontaneous creation of channels.

Conservative model:
H=sum_i (u_i²/2-lambda_i² x_i²/2+x_i^4/4) + g/(2N) sum_(i<j) x_i² x_j².
x_i'=u_i; u_i'=(lambda_i²-x_i²-g/N sum_(j!=i) x_j²)x_i.
E_i'=-g/N x_i u_i sum_(j!=i) x_j², precisely opposite the sum of pair-energy changes. H bounded below for g>=0; physical cross stiffness is g/N in the chosen units. Assume b small so .6²-(1+g)b²>0 and .6²-3b²>0, so the scalar force is increasing on a sufficiently small neighborhood [0,b+epsilon].

## Marked limit, uncoupled and mean-field coupled

Linear first exit time of channel i is asinh(lambda_i b exp(L+z_i))/lambda_i. Its nonlinear uncoupled quartic first exit is the scalar integral from 0 to b of [exp(-2(L+z_i))+lambda_i² x²-x⁴/2]^(-1/2) dx. Subtract the linear integral and use dominated convergence (difference O(x) uniformly for lambda>=.6) to get, uniformly on compact sets of r_i=L d_i and z_i,
T_i = L+K+r_i+z_i+o(1),
K=log(2b)+integral_0^b [(1-x²/2)^(-1/2)-1] dx/x.
For the linear case simply K=log(2b). This expansion is not assumed uniform over all marks. For any bounded time window T_i<=L+K+t, the linear upper displacement bound implies z_i+L d_i <= C_t independent of L: use x_i<= exp(-L-z_i) exp(lambda_i T_i)/(2lambda_i), lambda_i>=.6. Thus only compact mark regions affect a finite centered delay.

For any bounded measurable region of (r,z), with negligible boundary, each mark has probability exactly (dmax L)^(-beta) integral beta r^(beta-1) alpha exp(-alpha z) dr dz for L large. Independent multinomial rare-event counts converge jointly on disjoint regions to Poisson counts, directly from their generating function. This proves the following marked extreme limit for the first uncoupled exit:
P(T-L-K>t) -> exp(-Lambda(t)), t>=0,
Lambda(t)=kappa integral_0^t beta r^(beta-1) [1-exp(-alpha(t-r))] dr.
The winner's (r,z) density is kappa beta r^(beta-1) alpha exp(-alpha z) exp(-Lambda(r+z)) on positive r,z, since no other Poisson point lies in the strictly smaller triangle. Lambda tends to infinity, so the limit is tight; the smallest and second smallest costs have almost surely positive gap and no ties. In particular Lambda(t)~kappa alpha t^(beta+1)/(beta+1) near zero and Lambda(t)~kappa t^beta at infinity (scale r=t v and dominated convergence). The small-delay onset can have noninteger or integer powers depending on independent disorder, not arithmetic. For beta=1, Lambda=kappa[t-(1-exp(-alpha t))/alpha]. The same law applies to the stated mean-field reciprocal model:

Before first exit all positions and velocities are positive by the acceleration lower bound, and x_i(t)<=linear_i(t). Let y_i be the uncoupled quartic solution. Its scalar force F_i is increasing on [0,b+epsilon] for sufficiently small epsilon, so cooperative scalar comparison gives x_i<=y_i on the relevant interval and first coupled exit is no earlier. For fixed M and t*=L+K+M, while no coupled exit has occurred, define D(t)=g/N sum_j x_j(t)^2. By the linear bound,
E integral_0^min(T,t*) D(s) ds <= C g E exp(-2L d_i) = O(L^-beta),
using lambda>=.6, a<=1 and the stated d density. In particular integrated coupling is o_P(1) by Markov, regardless of the random winning index.
For a candidate with compact marks and y_i<=b+epsilon, set v=y_i-x_i>=0. Then v''=F_i(y_i)-F_i(x_i)+d_i^cross(t)x_i <= lambda_i² v +D(t)x_i, with zero initial data. The positive Green kernel and x_i<=e*a_i sinh(lambda_i t)/lambda_i imply
v(t) <= [e*a_i sinh(lambda_i t)/(2 lambda_i²)] integral_0^t D(s) ds,
using sinh A sinh B <= sinh(A+B)/2. The prefactor is bounded uniformly at t<=t*. The uncoupled winner crosses b with speed bounded below by a positive constant independent of L (energy integral). For any fixed small time increment delta>0, if no coupled exit occurs by the uncoupled winner's crossing plus delta, its y_i has advanced beyond b by a uniformly positive amount while v=o_P(1), contradiction with probability tending to one. Restrict to a compact centered window first and then take M large using tightness. Thus T_coupled-T_uncoupled ->0 in probability. The positive limiting cost gap also implies the same winning index with probability ->1, since every coupled channel is delayed and the uncoupled winner must cross within o_P(1) unless a different earlier exit occurs. This proves the same marked law for the specified mean-field interaction. Not a claim for unscaled, sparse, strong, or general chaotic couplings; rate/seed independence is a preparation assumption.

Physical discriminator: independently calibrate rate distribution and initial momentum distribution, vary channel count and preparation amplitude jointly, measure first-exit time, rate of the winning channel and local exchange. Compare CDF and winning marks with the formula without fitting. Different generic beta (including .5 and 2) and random rate draws change the onset. No prime, zeta, phi, or logarithmic frequencies inserted. This model generates a continuum of logarithmic-delay shifts, not a discrete arithmetic ladder. Time units restore by multiplying dimensionless times by the inverse upper endpoint rate. The coupled interaction is all-to-all mean field, not a finite-speed local mediator. Classical model only.

## Executed numerical certificate (local Python/NumPy/SciPy, seed 20261203)

Initial full-size attempt timed out without retained output; reduced the simulation size and reran successfully. No reliance on first attempt. Final run: 9 x 1024 exact linear first-crossing ensemble samples (each contains N independent oscillator trajectories computed analytically) and 9 x 48 x 3 =1296 batched quartic trajectory integrations, comparing uncoupled and g=.5, plus dt=.06/.03 refinement. Linear L=24,96,192, beta=.5,1,2, alpha=kappa=1; maximum CDF deviations on grid 0:.1:5 by row: [.0730068,.0446260,.0351020], [.0474355,.0215732,.0234275], [.0365565,.0229111,.0122452]. Mean absolute discrepancy of centered linear delay versus winning mark sum at L=192: .0429225,.00713320,.00264239. Finite ensemble error is not proof of asymptotic convergence.

Quartic L=12,24,36, N rounded (dmax L)^beta with minimum 2. K=-.6852415050207149. Median reciprocal delay shifts by row: [.000263218,.0000311302,.0000150821], [.000304959,.0000877080,.00005889797], [.000200930,.0000442251,.0000241746]. All sampled coupled exits at least as late as uncoupled, no sampled winner changes (not a universal finite-N theorem). Maximum timestep shift .000422994; smaller coupling shifts are below this absolute timing resolution and not claimed as precise measurements. Maximum energy residual normalized by fixed b² 6.66930157e-8 (not relative to exponentially small initial energy); max local energy-exchange residual normalized by b² 3.24702989e-8. Numerical energy diagnostics include final timestep beyond crossing and do not imply precision in tiny initial excess energies. No CI or laboratory run.

Reproduction (same final executed calculation; unused import omitted):
~~~python
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(20261203)
b=.25;dmax=.4;alpha=1.;kappa=1.
def cdf(t,beta):
    return 1-np.exp(-kappa*quad(lambda r:beta*r**(beta-1)*(-np.expm1(-alpha*(t-r))),0,t,epsabs=1e-10)[0])
def sample(beta,L,M=1024):
    N=max(1,round(kappa*(dmax*L)**beta));vals=[];marks=[]
    for lo in range(0,M,128):
        shape=(min(128,M-lo),N)
        lam=1-dmax*rng.random(shape)**(1/beta);z=rng.exponential(1/alpha,shape)
        q=L+z+np.log(lam*b)
        t=(q+np.log1p(np.sqrt(1+np.exp(-2*q))))/lam
        j=np.argmin(t,axis=1);i=np.arange(len(j));vals.extend(t[i,j]-L-np.log(2*b));marks.extend(L*(1-lam[i,j])+z[i,j])
    vals=np.array(vals);marks=np.array(marks);grid=np.linspace(0,5,51)
    err=max(abs(np.mean(vals<=x)-cdf(x,beta)) for x in grid)
    print('linear',beta,L,N,M,err,np.median(vals),np.mean(abs(vals-marks)))
for beta in [.5,1.,2.]:
    for L in [24.,96.,192.]:sample(beta,L)
def run(lam,a,L,g,dt):
    M,N=lam.shape;x=np.zeros_like(lam);u=np.exp(-L)*a;E0=.5*np.sum(u*u,axis=1);T=np.zeros(M);J=np.full(M,-1);t=0.;err=0.;bal=0.;W=np.zeros_like(lam)
    def f(x):return (lam2-x*x-g/N*(np.sum(x*x,axis=1,keepdims=True)-x*x))*x
    def w(x,u):return -g/N*x*u*(np.sum(x*x,axis=1,keepdims=True)-x*x)
    while np.any(J<0):
        ix=np.flatnonzero(J<0);X=x[ix];V=u[ix];lam2=lam[ix]**2
        k1=V;j1=f(X);w1=w(X,V)
        k2=V+dt*j1/2;j2=f(X+dt*k1/2);w2=w(X+dt*k1/2,k2)
        k3=V+dt*j2/2;j3=f(X+dt*k2/2);w3=w(X+dt*k2/2,k3)
        k4=V+dt*j3;j4=f(X+dt*k3);w4=w(X+dt*k3,k4)
        XX=X+dt*(k1+2*k2+2*k3+k4)/6;VV=V+dt*(j1+2*j2+2*j3+j4)/6
        W[ix]+=dt*(w1+2*w2+2*w3+w4)/6
        E=.5*VV*VV-.5*lam2*XX*XX+.25*XX**4
        P=g/(4*N)*(np.sum(XX*XX,axis=1)**2-np.sum(XX**4,axis=1))
        err=max(err,np.max(abs(E.sum(axis=1)+P-E0[ix]))/b**2)
        bal=max(bal,np.max(abs(E-.5*(np.exp(-L)*a[ix])**2-W[ix]))/b**2)
        frac=np.where(XX>=b,(b-X)/np.maximum(XX-X,1e-300),np.inf);hit=np.min(frac,axis=1)<=1
        ii=ix[hit];T[ii]=t+dt*np.min(frac[hit],axis=1);J[ii]=np.argmin(frac[hit],axis=1)
        x[ix]=XX;u[ix]=VV;t+=dt
        assert np.all(VV>0) and t<3*L+30
    return T,J,err,bal
K=np.log(2*b)+quad(lambda x:(1/np.sqrt(1-x*x/2)-1)/x,0,b)[0]
print('K',K)
for beta in [.5,1.,2.]:
    for L in [12.,24.,36.]:
        N=max(2,round((dmax*L)**beta));M=48
        lam=1-dmax*rng.random((M,N))**(1/beta);a=rng.random((M,N))
        A=run(lam,a,L,0.,.06);B=run(lam,a,L,.5,.06);C=run(lam,a,L,.5,.03)
        print('coupled',beta,L,N,np.median(B[0]-A[0]),max(B[0]-A[0]),np.mean(A[1]!=B[1]),np.median(B[0]-L-K),max(abs(C[0]-B[0])),max(A[2],B[2],C[2]),max(A[3],B[3],C[3]))
        assert min(B[0]-A[0])>-1e-9 and max(abs(C[0]-B[0]))<.001 and max(A[2],B[2],C[2])<1e-6
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped marked limit derivation, pending independent audit; numerical finite evidence only. P1 OPEN. Manager handoff: PSI23 finite-N fastest-channel dominance does NOT generalize to rate gaps closing at 1/L; competition survives in a continuous disorder-dependent marked limit, and normalized mean-field reciprocity does not alter it. No arithmetic law or decisive broad falsification. No user notification warranted. Retire additional saddle sweeps; next only if board allows, examine a spatially local conserved scattering mechanism with genuine repeated branching, rather than tuning the disorder or imposed number of channels.