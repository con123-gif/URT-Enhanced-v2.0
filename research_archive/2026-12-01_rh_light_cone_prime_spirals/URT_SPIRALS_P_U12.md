# P-U12 — exact moving-boundary coupling and hyperbolic cone limit, 2026-12-02 UTC
URT Spiral Structure lane. Read root AGENTS.md, CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD through P-M12 (7b17a2e90ceea8d3722d742a3ea8949e73d852e7), and URT_SPIRALS_P_U11.md (prior commit a0cac0bf0336e218de5f248a5946f592d5f7ac66). Board still lists already executed nonlocal orbital task; continue U11's explicit moving-basis handoff. Manager's current local spin experiment is distinct. Full historical conversations not newly recovered. No change to prior work, protected workflows, or gates. Status: internally established equations for finite Galerkin model and prescribed inertial cone; numerical experiment executed; physical identification OPEN. No new fundamental law, no RH proof.

## Hypothesis and physical dynamics
Do the logarithmic phase and half-power envelope found in P-U11 survive actual moving-basis coupling? Use a radially symmetric, massless scalar field in a two-dimensional circular cavity, Dirichlet boundary, collective radial wall coordinate R and constant positive generalized inertia M. The field is linear but boundary is reciprocal and dynamic. Set c=1 (time measured in reference length / propagation speed; scalar normalization absorbs mass density and 2pi). Start at R=1. Mechanical wall inertia is a reduced model, not a relativistic material ring; no assumed golden rotation, zeta amplitude, or arithmetic spectrum.

Field Lagrangian L=M Rdot^2/2 + (1/2) integral_0^R [(partial_t phi)^2-(partial_r phi)^2] r dr. For smooth continuum solutions, differentiation of the field energy on the moving interval, using wave PDE and the boundary identity phi_t=-V phi_r at r=R, gives E_field_dot=-R V (1-V^2) phi_r(R)^2/2. Reciprocal wall equation M Vdot=R(1-V^2)phi_r(R)^2/2 conserves total energy. Hence if V0>0 and total energy < M/2, smooth solutions have V nondecreasing and bounded strictly below light speed; on a global smooth solution R/t approaches a positive limiting speed. No global PDE regularity or full-field energy decay theorem claimed.

## Exact finite-mode Hamiltonian including moving-basis terms
Set x=r/R, phi=R^-1 sum_j q_j f_j(x) with f_j=sqrt(2) J0(k_j x)/|J1(k_j)| and k_j positive zeros of J0; inner product integral_0^1 x dx. D=x partial_x+1, B_ij=<f_i,D f_j>, C_ij=<D f_i,D f_j>, Q=C-B^T B >=0, K=diag(k_j^2). B is skew by integration by parts, Q measures leakage of D into the excluded complement, NOT to be discarded. V=Rdot, a=V/R.
L=M V^2/2 + [qdot^T qdot-2a qdot^T Bq+a^2 q^T Cq-q^T Kq/R^2]/2.
Canonical p=qdot-a Bq, wall P=(M+q^T Qq/R^2)V-p^T Bq/R.
H=p^T p/2+q^T Kq/(2R^2)+(P+p^T Bq/R)^2/[2(M+q^T Qq/R^2)].
H is autonomous, positive, exactly conserved for the finite Hamiltonian. In particular V^2 <= 2H/M; this does not prove finite Galerkin acceleration is monotone. Setting B=Q=0 recovers U11's diagonal model, with the radial rather than square spectrum.

For expanding solutions use tau=ln R, u=q/sqrt(R), w=p sqrt(R), I_R=exp(-tau), m=M+I_R u^T Q u.
V=(P+I_R w^T B u)/m.
u'=w/V+B u-u/2;
w'=-Ku/V+B w+V Q u+w/2;
P'=I_R [u^T K u+V w^T B u-V^2 u^T Q u]/V.
H=[m V^2+I_R(w^T w+u^T K u)]/2.
These are exact on V>0, not the approximation qddot+k^2 q/R^2=0. The following analysis of late modes is conditional on constant limiting V; simulations independently test approach to that regime, not a general Galerkin convergence theorem.

At fixed V the u,w linear generator A=[[B-I/2,I/V],[-K/V+VQ,B+I/2]] is Hamiltonian with symmetric quadratic form G having lower block I/V and Schur complement K/V-V(C+I/4). For radial Dirichlet f, ||Df||^2=integral x^3 f'^2 dx-||f||^2 <= <f,Kf>-||f||^2. Consequently G>0 for 0<V<1, and A is similar to a real skew matrix: all finite-mode exponents are nonzero imaginary and diagonalizable. No fitting and no arithmetic premise. This rules out real growing log-time normal exponents of the fixed-speed, positive-energy, radial truncated system. It does not exclude parametric growth during arbitrary time-varying expansion.

## Independently derived continuum fixed-speed cone
For the prescribed exact wall r=Vt, t>0, transform t=s cosh chi, r=s sinh chi, with 0<=chi<L=atanh V. Minkowski metric -ds^2+s^2(dchi^2+sinh^2 chi dtheta^2); wave equation phi_ss+2 phi_s/s-s^-2 Delta_H phi=0 on fixed hyperbolic disk. Set tau_s=ln(s/s0), phi=s^-1/2 U. Then U_tt (derivative with respect to tau_s) +(-Delta_H-1/4)U=0. Thus U has conserved positive log-time energy for Dirichlet wall. For any bounded Dirichlet domain in H^2, lambda>1/4. Elementary proof in upper half-plane metric y^-2(dx^2+dy^2): integral |grad_H f|^2 dvol=integral (f_x^2+f_y^2) dxdy >= integral f^2/(4y^2) dxdy by the half-line Hardy inequality. Equality cannot hold for a nonzero compactly supported Dirichlet eigenfunction (equality would require f_y=f/(2y) and f_x=0). Bounded-domain discrete first eigenvalue is strictly above 1/4. This is known hyperbolic spectral geometry, not a newly discovered theorem: see Artamoshin, Math Proc Camb Phil Soc 160 (2016), DOI 10.1017/S0305004115000626; and https://doi.org/10.1007/s13324-022-00772-9.

Each real eigenfunction has scalar amplitude s^-1/2 and log phase Omega ln(s/s0), Omega=sqrt(lambda-1/4). At fixed comoving r/t, s proportional to t: observable phase slope in log lab time is also Omega. The Mellin exponents -1/2 +/- i Omega all lie on one vertical line; these are dilation exponents of a free wave with specified moving boundary, NOT zeta zeros. The phase clock is not a time-independent lab frequency, physical instantaneous frequency scales as Omega/t. For radial modes lambda is computed by f''+coth(chi)f'+lambda f=0, f'(0)=0, f(L)=0. This exact solution independently tests moving-basis coupling, including relativistic propagation effects ignored by U11's diagonal approximation. At fixed V the normalized comoving q and p scale as sqrt(R) and 1/sqrt(R); the dependence of s on x introduces spatial phase shifts but no change in log-time eigenfrequencies. An actual isolated reciprocal wall cannot remain exactly fixed-speed with nonzero boundary force: this exact cone is a separate benchmark, not an exact solution of the coupled wall equation.

For d transverse dimensions the analogous shift is (d-1)^2/4 and envelope s^(-(d-1)/2), a geometric and dimension-dependent effect. Neumann on a fixed hyperbolic disk has lambda=0 constant spatial mode and nonoscillating solutions phi=A+B/s; boundary condition matters. This control is analytic, not a simulation. A bounded disk spectrum varies with wall speed, radial rank has asymptotically linear frequency growth, not logarithmic prime frequencies. In 2D including angular modes Weyl rank scales as sqrt(rank) at fixed domain. No physical selection of golden pitch; for a single quadrature the log spiral per-turn ratio is exp(-pi/Omega), continuously adjustable through V. This resolves the mechanism behind the half exponent in this model: spacetime dilation and dimension, not a prime law.

## Local numerical receipt (executed Python, NumPy, SciPy, float64; no CI)
Three speeds, four truncations each, independent shooting benchmark at each speed, plus diagonal null. First three frequencies:
V=.2 exact 11.86556500,27.22990183,42.68641176; N=32 11.86556746,27.22993151,42.68652699; diagonal 12.01372753,27.59586126,43.26575054.
V=.5 exact 4.38731738,10.05325273,15.75651944; N=32 4.38732734,10.05336911,15.75697153; diagonal 4.78359110,11.02882811,17.30023200.
V=.8 exact 2.20698994,5.03231305,7.88187744; N=32 2.20706321,5.03309315,7.88496631; diagonal 2.96415723,6.88195811,10.80559800.
Max relative error of first 3 frequencies at V=.8 drops from .208485 (N=4) to .035668 (8), .003823 (16), .0003919 (32). Diagonal model overestimates the first mode by ~34% at .8. This is a physically distinguishable nonadiabatic correction. Independent radial shooting with tolerances 2e-10/2e-12, no certified interval bounds.

11 fully reciprocal finite-Hamiltonian ODE runs, N=4,8,16 at two initial speeds, two diagonal controls, two tolerance refinements and one randomized preparation control. All successful, V remained positive and <1, maximum relative H drift 6.64e-9 (diagonal); full runs max 1.56e-10, refined full <9.71e-14. Phase estimates use complex coefficients in the fixed limiting generator eigenbasis computed with V_pred=sqrt(2H/M) (assuming all field energy transferred asymptotically). This prediction is tested by late V and field energy, not assumed in the ODE. Envelope estimates are eigenbasis quadrature amplitudes times R^-1/2; not pointwise envelopes of arbitrary superpositions.
Rows (N,V0, model; V_pred, Vlast; measured slopes; fixed-limit frequencies; envelope slopes):
4,.2 full: .400398127,.400340421; (5.683017,13.074671); (5.680374,13.068699); (-.499993,-.500019).
8,.2 full: .400378139,.400322090; (5.680766,13.030312); (5.678111,13.024279); (-.499990,-.500013).
16,.2 full: .400371755,.400315894; (5.680526,13.026053); (5.677870,13.020015); (-.499989,-.500014).
8,.2 diagonal: .400366128,.400316756; (5.987995,13.783708); (5.985719,13.778506); (-.499995,-.500000).
4,.55 full: .650374365,.650321806; (3.123440,7.286681); (3.122559,7.284826); (-.500063,-.499918).
8,.55 full: .650281302,.650230478; (3.115374,7.141870); (3.114329,7.139609); (-.500031,-.499978).
16,.55 full: .650251573,.650203350; (3.114359,7.125933); (3.113312,7.123654); (-.500028,-.499954).
8,.55 diagonal: .650225374,.650194135; (3.665033,8.475962); (3.664495,8.474747); (-.500003,-.499999).
8,.55 full, changed random seed: .621030601,.620996555; (3.323602,7.618753); (3.322786,7.617074); (-.500039,-.499997).
Refined tolerance 1e-11 reproduces both N=8 full phase and envelope measurements to the printed 8 decimal digits. Vlast-v_pred remains finite-window error. The prior U11 random spectrum and power-law controls are not repeated; this run instead uses two physical speeds, diagonal ablation and random initial preparation. These are finite models, not experimental data or proof of nonlinear continuum convergence.

## Executable reproduction (local execution exit zero)
Run OPENBLAS_NUM_THREADS=1 python file.py.
~~~python
import numpy as np
from scipy.special import jn_zeros,j0,j1
from scipy.linalg import eigvals
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

def matrices(N):
    k=jn_zeros(0,N); x,wt=leggauss(max(160,8*N)); r=(x+1)/2; wt=wt*r/2
    f=np.sqrt(2)*j0(r[:,None]*k)/abs(j1(k)); D=f-np.sqrt(2)*r[:,None]*k*j1(r[:,None]*k)/abs(j1(k))
    assert np.max(abs(f.T@(wt[:,None]*f)-np.eye(N)))<1e-10
    B=f.T@(wt[:,None]*D); assert np.max(abs(B+B.T))<1e-9
    B=(B-B.T)/2; C=D.T@(wt[:,None]*D); Q=C-B.T@B; Q=(Q+Q.T)/2
    assert np.linalg.eigvalsh(Q).min()>-1e-9
    K=np.diag(k*k)
    assert np.linalg.eigvalsh(K-C-.999999*np.eye(N)).min()>-1e-8
    return k,B,C,Q,K

def freqs(V,B,Q,K):
    n=len(B); I=np.eye(n)
    A=np.block([[B-.5*I,I/V],[-K/V+V*Q,B+.5*I]])
    z=eigvals(A);assert np.max(abs(z.real))<1e-8
    return np.sort(z.imag[z.imag>0])

def shoot(omega,V):
    L=np.arctanh(V); l=omega*omega+.25; x=1e-7
    sol=solve_ivp(lambda x,z:[z[1],-z[1]/np.tanh(x)-l*z[0]],(x,L),[1-l*x*x/4,-l*x/2],rtol=2e-10,atol=2e-12)
    assert sol.success
    return sol.y[0,-1]

def exact(V, count=3):
    L=np.arctanh(V); grid=np.linspace(0,(count+1)*np.pi/L,8*(count+1)+1); roots=[]
    for a,b in zip(grid[:-1],grid[1:]):
        if shoot(a,V)*shoot(b,V)<0: roots.append(brentq(lambda w:shoot(w,V),a,b,xtol=1e-10))
    assert len(roots)>=count
    return np.array(roots[:count])

def run(N,V0,tol=1e-9,control='full',seed=9,T=8):
    k,B,C,Q,K=matrices(N)
    if control=='diagonal': B=np.zeros_like(B);Q=np.zeros_like(Q)
    M=10.;rng=np.random.default_rng(seed);u=np.zeros(N);w=np.zeros(N)
    u[:2]=rng.uniform(.1,.3,2);w[:2]=rng.uniform(-.2,.2,2)
    m=M+u@Q@u;P=m*V0-w@B@u
    E0=(m*V0**2+w@w+u@K@u)/2;vf=np.sqrt(2*E0/M)
    assert vf<1
    def calc(t,z):
        u=z[:N];w=z[N:2*N];P=z[-1];ri=np.exp(-t);m=M+ri*(u@Q@u);V=(P+ri*(w@B@u))/m
        return u,w,V,m,ri
    def rhs(t,z):
        u,w,V,m,ri=calc(t,z);assert 0<V<1
        return np.r_[w/V+B@u-u/2,-K@u/V+B@w+V*(Q@u)+w/2,ri*(u@K@u+V*w@B@u-V*V*(u@Q@u))/V]
    ts=np.linspace(0,T,4001);sol=solve_ivp(rhs,(0,T),np.r_[u,w,P],method='DOP853',rtol=tol,atol=tol*.01,t_eval=ts);assert sol.success
    us,ws,V,m,ri=zip(*(calc(t,z) for t,z in zip(ts,sol.y.T)));us=np.array(us);ws=np.array(ws);V=np.array(V);m=np.array(m);ri=np.array(ri)
    E=(m*V**2+ri*(np.sum(ws**2,axis=1)+np.einsum('ij,jk,ik->i',us,K,us)))/2
    err=max(abs(E/E0-1));assert err<1e-6
    I=np.eye(N);A=np.block([[B-.5*I,I/vf],[-K/vf+vf*Q,B+.5*I]])
    z,X=np.linalg.eig(A);inds=np.where(z.imag>0)[0];inds=inds[np.argsort(z.imag[inds])];coords=np.linalg.solve(X,np.r_[us.T,ws.T]); mask=ts>T-2
    om=np.array([np.polyfit(ts[mask],np.unwrap(np.angle(coords[j,mask])),1)[0] for j in inds[:2]])
    env=np.array([np.polyfit(ts[mask],np.log(abs(coords[j,mask]))-.5*ts[mask],1)[0] for j in inds[:2]])
    print('run',N,V0,control,tol,'vf',vf,'Vlast',V[-1],'Eerr',err,'minV',min(V),'om',om,'pred',z.imag[inds[:2]],'env',env,'nfev',sol.nfev,flush=True)
    return vf,om,env

if __name__=='__main__':
    for V in [.2,.5,.8]:
        truth=exact(V); print('shoot',V,truth,flush=True)
        for N in [4,8,16,32]:
            k,B,C,Q,K=matrices(N); f=freqs(V,B,Q,K)[:3]; print('spectrum',V,N,f,'relerr',abs(f/truth-1),flush=True)
        print('diagonal',np.sqrt((k[:3]/V)**2-.25),flush=True)
    for V0 in [.2,.55]:
        for N in [4,8,16]:run(N,V0)
        run(8,V0,control='diagonal'); run(8,V0,tol=1e-11)
    run(8,.55,seed=103)
~~~

## Manager handoff and RESUME HERE
P1 OPEN. The exact physical cone calculation produces a half-power line of real dilation exponents from a causal PDE and positive shifted hyperbolic Laplacian, with no arithmetic assumptions. This is a concrete mechanism beyond U11's diagonal approximation and is backed by mode-convergent spectral comparison. But the geometry-dependent imaginary frequencies, different dimensional exponent, Neumann control, and power-law/random U11 controls establish that this mechanism alone cannot identify RH as a fundamental law. Do not count this as an RH breakthrough. Conditional physical test: independently measure V/c, R, field profile and mode phase in a variable-radius two-dimensional wave resonator; compare hyperbolic-disk and instantaneous Euclidean frequencies, e.g. ~34% difference in first log frequency at V/c=.8, plus wall work and envelope. Need wave-speed material calibration and boundary dynamics; no physical device tested.

Next single action: test whether genuinely interacting local waves on this cone can select frequency ratios independent of initial state and V, rather than another kinematic scaling identity. A natural candidate is the conformally scale-invariant scalar interaction in 2+1 dimensions (potential proportional to phi^6): under phi=s^-1/2 U it survives with constant coefficient in the log-time equation. Derive reciprocal energy and measure mode mixing vs zero-interaction and nonconformal-power controls; no target frequencies encoded. Check prior lane overlap before execution. No routine user notification.