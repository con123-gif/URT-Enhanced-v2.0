# PCE20 — Nonlinear collective activity bound in a logarithmic-depth wave–rotor geometry (2026-12-02)

Manager handoff P-M21 in BOARD.md (read latest tail); own CONE_ENERGY.md PCE-HESSIAN, PCE18 and PCE19 retrieved, root AGENTS.md, CONTINUITY_PROTOCOL.md and RESEARCH_PROTOCOL.md read. PCE19 explicitly requests nonlinear energy/action bounds on saturation across depth; its finite Floquet growth is not itself macroscopic activity. Earlier PCE4–17 separate receipts are indexed in the directory but not all independently rerun. Historical complete conversation and old Cathedral native operators were not retrieved this cycle; neither is used. This is a separate controlled graph model, not a named Cathedral operator. No old project, gate, registry, workflow, schedule or other specialist file changed.

## Exact all-time nonlinear bound

Use PCE19's full conservative wave/rotor Hamiltonian on a binary tree with sibling chords at each depth:
H = -2 sum_edges w_uv Re(a_u* exp(i theta_uv) a_v) + sum_chords P_e^2/(2I).
Tree theta=0. All weights positive, common fixed inertia I>0, action N=sum |a|^2=n=2^(d+1)-1. Dimensionless energy J0, time hbar/J0, angle dimensionless; angular rates in physical units multiply J0/hbar, I is reduced inertia. Wave obeys i adot=partial H/partial a*, theta_dot=P/I, P_dot=-2w Im(a_u* exp(i theta) a_v). H and N conserved. For real positive zero-phase adjacency A, let Lambda be its top eigenvalue and r>0 its Perron eigenvector. Independently expand every edge square:
H+Lambda N = sum_edges w_uv r_u r_v |a_u/r_u-exp(i theta_uv)a_v/r_v|^2 + sum_chords P_e^2/(2I).
Indeed diagonal coefficients sum_v w_uv r_v/r_u=Lambda by the Perron equation; cross terms equal hopping energy. This identity is exact for arbitrary complex waves, arbitrarily large chord displacements, all times, and does not assume a linearized or adiabatic wave. It proves rotor kinetic K(t)<=E=H+Lambda N, conserved. Rotor count e=(n-1)/2. For any nonzero angular-rate threshold v,
e^(-1) sum_e theta_dot_e^2 <= 2 E/(I e),
fraction_e(|theta_dot_e|>=v) <= 2 E/(I e v^2).
This is a measurable bound on collective activity, not on an individual rare rotor, not a relaxation statement, and not a bound on the amount of bright wave action. Nonstationary phase beating can produce PCE19's local exponential instability without violating either inequality.

## Independently specified flat geometry yields logarithmic activity suppression

Constant tree weight J>0, sibling weight g>0, t=sqrt(2)J. On the normalized radial basis the adjacency is (d+1)-dimensional tridiagonal, offdiagonal t, root diagonal 0 and all other diagonal g. Let lambda_1=Lambda>lambda_2 be its two largest eigenvalues. Define Omega=lambda_1-lambda_2. Prepare the corresponding real radial waves with amplitudes sqrt(n)*sqrt(1-m^2) and sqrt(n)*m, 0<=m<=1; no external pump. Zero initial rotor momenta and angles. Exactly E/n=m^2 Omega. If instead each initial angle satisfies |theta_e|<=epsilon, at zero momentum the extra E is nonnegative (radial sibling amplitudes equal) and at most (g n/2)epsilon^2: use 2g|a_u|^2(1-cos theta)<=g|a_u|^2 epsilon^2 and the disjoint sibling pairs. Thus E/n<=m^2 Omega+g epsilon^2/2.

The top two radial eigenvalues are bracketed without a spectral fit: remove root to get a uniform d-by-d Jacobi submatrix with eigenvalues g+2t cos(j*pi/(d+1)); compare the full matrix to uniform (d+1)-by-(d+1) Jacobi matrix by adding g to root. Interlacing and minmax give, for j=1,2 and d>=2,
g+2t cos(j*pi/(d+1)) <= lambda_j <= g+2t cos(j*pi/(d+2)).
Consequently Omega<=4*pi^2*t/(d+1)^2 and Taylor expansion of both endpoints gives Omega=3*pi^2*t/(d+1)^2+O_t(d^-3). This implies an actual logarithmic clock and nonlinear observable without prescribed zeta frequencies: beat period is asymptotic to 2(d+1)^2/(3*pi*t), and d+1=log_2(n+1). If epsilon=O(1/(d+1)), at fixed I,m,J,g,
sup_t RMS_chords(theta_dot)=O(1/log(n+1)),
sup_t fraction_e(|theta_dot_e|>=v)=O(1/log(n+1)^2) for every fixed v>0.
This is an upper bound, not an equality for the observed rate. It eliminates sustained finite-rate activity on a nonvanishing fraction of all rotors under this preparation even if local instability saturates nonlinearly. It permits sparse activity, finite-angle quasistatic drift, vanishing-frequency modes, and different preparations at finite excess-energy density. If epsilon is fixed nonzero, the bound includes a nonvanishing O(epsilon) rate floor; do not extrapolate the zero-seed asymptotic to a fixed seed. A root-only wave pulse is not this two-mode preparation. The logarithm arises from graph volume growth and the ordinary radial Jacobi band edge, not prime statistics. This is a model-specific mathematical exclusion and physical prediction, not a fundamental arithmetic law.

## Executed nonlinear model and controls

Local Python NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, exit 0. 12 full conservative nonlinear runs: d=3..6; flat couplings J=1/sqrt(2),g=.5, depth-power couplings both multiplied by k^(-1/2), and one seeded uniform [.7,1.3] independent depth variation for each J and g. Inertia .5490983630416845 inherited as PCE19's sampled flat d=3 unstable point, deliberately held fixed across depths and controls; it is a physical model setting, not a fitted arithmetic constant. m=.2, all chord angles seeded +/- .001, P=0. 801 samples over eight beat periods. Also three pure Perron controls m=0 at d=4 and three tighter resolution repeats of d=4 mixed runs. Seven independent flat radial gap calculations d=8,16,32,64,128,256,512 (not full-tree simulations). No laboratory or CI run.

Rows d, geometry, Omega, maximum sampled K/n, maximum sampled K/E, maximum sampled rotor RMS angular rate:
3 flat 1.1051489384 3.327400709e-6 7.527005057e-5 .00509611342
3 power .9001011796 1.109871632e-7 3.082614687e-6 .00093072828
3 random 1.1245532767 2.827881546e-6 6.286645860e-5 .00469804465
4 flat .8034999094 1.436122908e-7 4.468303835e-6 .00103973089
4 power .7068088208 1.434473806e-7 5.073737092e-6 .00103913375
4 random .8658229122 1.367120830e-7 3.947434501e-6 .00101444520
5 flat .6039304427 1.426290497e-7 5.904142373e-6 .00102750358
5 power .6263389975 1.370123720e-7 5.468740463e-6 .00100706904
5 random .4962953517 1.312898276e-5 6.613410922e-4 .00985813793
6 flat .4680391293 1.505613960e-7 8.042033657e-6 .00105142506
6 power .5962775832 3.281136347e-7 1.375664708e-5 .00155214985
6 random .4643862005 1.634922138e-7 8.801413421e-6 .00109564547.

Max sampled per-site action drift 1.97572e-8, shifted energy drift 4.76151e-11, independent ground-state square identity discrepancy 7.85024e-15 per site. Pure Perron d=4 max K/n respectively 1.298741044e-7,1.325592165e-7,1.516879927e-7; absolute kinetic activity remains close to seed scale. Three refinements change max K/n by <3e-14. Flat scaled gaps Omega*(d+1)^2: 24.51946,27.05072,28.34380,28.98289,29.29795,29.45397,29.53155, approaching exact limit 3*pi^2=29.60881. The largest mixed kinetic energy fraction observed was in a random control at d=5, not the flat geometry. These sampled short trajectories do not establish saturation or long-time scaling of realized kinetic fraction. The all-time upper bound is analytic; finite traces check it, not infer it.

## Reproduction (executed local Python)
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp

def model(d,kind):
    rng=np.random.default_rng(20261202+d)
    J=np.full(d,1/np.sqrt(2));g=np.full(d,.5)
    if kind=='power': J*=np.arange(1,d+1)**(-.5);g*=np.arange(1,d+1)**(-.5)
    if kind=='random': J*=rng.uniform(.7,1.3,d);g*=rng.uniform(.7,1.3,d)
    B=np.diag(np.r_[0,g])+np.diag(np.sqrt(2)*J,1)+np.diag(np.sqrt(2)*J,-1)
    lam,U=eigh(B)
    return J,g,lam,U

def run(d,kind,mix=.2,rtol=2e-9,seed=123):
    J,g,lam,U=model(d,kind);n=2**(d+1)-1
    c=np.arange(1,n);p=(c-1)//2;u=c[::2];v=c[1::2];e=len(u)
    lev=np.floor(np.log2(np.arange(1,n+1))).astype(int)
    w=J[lev[c]-1];z=g[lev[u]-1];I=.5490983630416845
    a=np.sqrt(n/2.**lev)*(np.sqrt(1-mix**2)*U[lev,-1]+mix*U[lev,-2]);a=a.astype(complex)
    theta=np.random.default_rng(seed).choice([-1.,1.],e)*.001
    mom=np.zeros(e);r=np.sqrt(n/2.**lev)*abs(U[lev,-1]);Lambda=lam[-1];om=lam[-1]-lam[-2]
    def terms(x):
        a=x[:n];th=x[n:n+e].real;P=x[n+e:].real;phase=np.exp(1j*th)
        return a,th,P,phase
    def rhs(t,x):
        a,th,P,phase=terms(x); b=z*phase
        A=np.zeros(n,complex);np.add.at(A,p,w*a[c]);A[c]+=w*a[p];A[u]+=b*a[v];A[v]+=b.conj()*a[u]
        return np.r_[1j*A,P/I,-2*np.imag(a[u].conj()*b*a[v])]
    def diagnostics(x):
        a=x[:n];th=x[n:n+e].real;P=x[n+e:].real;phase=np.exp(1j*th)
        N=np.sum(abs(a)**2,axis=0);K=np.sum(P**2,axis=0)/(2*I)
        b=-2*np.sum(w[:,None]*np.real(a[p].conj()*a[c]),axis=0)-2*np.sum(z[:,None]*np.real(a[u].conj()*phase*a[v]),axis=0)
        ar=a/r[:,None]
        G=np.sum((w*r[p]*r[c])[:,None]*abs(ar[p]-ar[c])**2,axis=0)+np.sum((z*r[u]*r[v])[:,None]*abs(ar[u]-phase*ar[v])**2,axis=0)
        return N,K,b+Lambda*N+K,G+K
    T=2*np.pi/om; times=np.linspace(0,8*T,801)
    sol=solve_ivp(rhs,(0,times[-1]),np.r_[a,theta,mom],t_eval=times,method='DOP853',rtol=rtol,atol=rtol*.01);assert sol.success
    N,K,E,G=diagnostics(sol.y)
    expected=n*mix**2*om+np.sum(2*z*(a[u].conj()*a[v]).real*(1-np.cos(theta)))
    assert abs(E[0]-expected)<1e-10*n
    ne=np.max(abs(N-n))/n;ee=np.max(abs(E-E[0]))/n;ge=np.max(abs(G-E))/n
    assert max(ne,ee)<2e-7 and ge<1e-12 and np.max(K-E[0])<2e-7*n
    rate=np.sqrt(2*K/(I*e)); bound=np.sqrt(2*E[0]/(I*e))
    assert rate.max()<=bound+1e-6
    if kind=='flat':assert om<=4*np.pi**2/(d+1)**2
    return (d,kind,mix,om,E[0]/n,K.max()/n,K.max()/E[0],rate.max(),bound,ne,ee,ge)

if __name__=='__main__':
    for d in (3,4,5,6):
        for kind in ('flat','power','random'):
            print(run(d,kind),flush=True)
    for kind in ('flat','power','random'):
        print('pure',run(4,kind,0),flush=True)
        print('refine',run(4,kind,.2,2e-11),flush=True)
    for d in (8,16,32,64,128,256,512):
        J,g,l,U=model(d,'flat');gap=l[-1]-l[-2];print('gap',d,gap,gap*(d+1)**2,flush=True);assert gap<=4*np.pi**2/(d+1)**2
~~~

## Physical prediction and manager handoff

Calibrate J,g,I, measured top two radial frequencies, preparation fractions and initial chord-angle RMS independently. Switch off external drive. Record all chord angular velocities and total energy/action, compare the RMS envelope with sqrt(2E/(I e)), and count the fraction exceeding a fixed physical velocity. Flat tree at increasing depth with seed angles scaled at most as 1/(d+1) predicts a shrinking envelope irrespective of subsequent nonlinear saturation. Repeat at finite independent excess-energy density to distinguish preparation-limited activity from an intrinsic dynamical constraint. Different bounded or power-law depth weights may change the radial gap; only the exact energy bound is universal within the connected graph family. The physical model neglects dissipation, ongoing drive, fabrication asymmetry and continuum embedding. No zeta amplitudes, prime spectra, golden frequencies, fitted constants or empirical observations used. No literature priority or fundamental discovery claimed. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact energy bound and flat band-edge scaling; independent manager audit requested. No routine user notification.

RESUME: PCE19's local dark-manifold instability cannot by itself sustain finite-rate collective activity in the flat low-excess-energy family. Next distinct experiment must prepare finite excess-energy density and test whether conserved energy can generate a hierarchy of *observable* transfer events independent of depth labels, versus generic path and random controls. Do not repeat low-energy gap sweeps or imply the derived logarithmic activity bound is an RH-specific law. Preserve all prior evidence.
