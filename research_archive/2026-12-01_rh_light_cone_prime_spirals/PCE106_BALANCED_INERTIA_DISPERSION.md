# PCE106 — balanced inertia geometry versus logarithmic spectrum (2026-12-06)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped exact calculation plus local certificate); P1/G1 OPEN. Manager audit requested via this note. No substantial fundamental discovery or broad decisive falsification; no notification. Preflight AGENTS.md, continuity, state/log/protocol heads, BOARD M110 tail (blob 165ff21357c404eb56dbc4b1633c35d94ac0f846), CONE_ENERGY.md tail and PCE105 (commit a57a9499cb533d35d4180183a49150311e057d2f) read. Prior PCE-HESSIAN product law is not repeated here; M110 homogeneous nonlinear similarity and M98 nonequilibrium spectrum at fixed acoustic speed are different observables. Board headings searched for related acoustic, Fibonacci, dispersion and hierarchy work; complete historical audit not recovered. Latest unrelated native CI PASS run 47627808675 at 08:48:24Z on 9193a87, not a certificate for this calculation. The separate RH project supersedes the native queue; no native gates, registry, workflows or schedules modified.

## Physical mechanism and exact signed prediction

Take a passive torsional wave chain, identical nearest-neighbor torsion springs J>0 and positive rotor inertias I_i=I0 m_i, repeated with cell length N lattice spacings a. The actual coordinates are rotor angles in the linear torsional regime; the autonomous energy is sum I_i qdot_i²/2 + J sum (q_(i+1)-q_i)²/2. All coefficients independent of zeta. Dimensionless squared frequency lambda=I0 omega²/J, dimensionless wave number k=a k_phys, Bloch phase theta=Nk. For any fixed cell the acoustic branch near zero is simple and analytic in theta². Set mu=mean(m), M=N mu, d_i=m_i-mu, L the unit cycle graph Laplacian, Q=d^T L^+ d>=0.

Transfer matrices A_i=[[2-lambda m_i,-1],[1,0]], determinant one, yield trace P=2 cos theta for cell propagation. Write A_i=A-lambda m_i E_11, where A=[[2,-1],[1,0]], A^r=[[r+1,-r],[r,1-r]] (r>=0, by direct multiplication). The first order trace term is -N M lambda (trace E_11 A^(N-1)=N). For i<j separated by h=j-i, second-order trace is m_i m_j h(N-h), using E_11 rank one and cyclic trace. Thus trace=2-N M lambda+S lambda²+O(lambda³), S=sum_(i<j)m_i m_j h(N-h).

For circulant F_ij=h(N-h), row sum N(N²-1)/6; LF=2*ones_matrix-2N identity (second difference including h=0). Hence F restricted to mean-zero space equals -2N L^+, and S=m^T F m/2=M²(N²-1)/12-NQ. Equate trace expansion with 2-theta²+theta^4/12+O(theta^6); implicit function theorem applies because NM>0. Substitution gives exact small-k expansion:
  lambda(k)= k²/mu - [1/(12 mu)+Q/(N mu³)] k^4 + O_N(k^6).
In particular all arrangements of the same mean inertia have the same sound speed a sqrt(J/(I0 mu)), but positive inertia heterogeneity necessarily increases downward quartic dispersion. The exact correction is an inverse-Laplacian norm, not a fitted band-edge coefficient. This is a signed physical response from local mechanics. It is not a global inequality at arbitrary k; expansion is at fixed finite cell, and the O_N remainder may depend on N. The uniform chain has lambda=4 sin²(k/2)/mu. A laboratory test independently calibrates mean inertia and spring stiffness, then measures acoustic phase dispersion in a periodic torsion-spring array, against uniform and reordered controls. Extract the coefficient of k^4 from squared frequency, not a spatial Fourier spectrum. Dimensional coefficient of k_phys^4 in omega² is (J/I0)a^4 times the displayed coefficient.

The inertia derivative is independently measurable: for a simple eigenmode with mass-normalized Euclidean vector v of D=M_diag^(-1/2) K(theta) M_diag^(-1/2), d log lambda / d log m_i = -|v_i|² (differentiate D by anticommutator with coordinate projector). This is the previously known participation identity applied to a different physical geometry, not a new general derivative claim. It provides a finite-difference control for the torsional implementation.

## Why balanced geometry does not uniquely select golden arithmetic

For cumulative centered masses C_j=sum_(i<j)d_i, j=1..N, periodic discrete divergence gives Q=sum_j(C_j-mean C)^2: solve L u=d and express edge gradient as centered cumulative sum (sign does not affect the norm). For a two-inertia mechanical word m_i=1+floor((i+1)p/N)-floor(i p/N), i=0..N-1, gcd(p,N)=1, C_j=-{jp/N}; the fractional parts are a permutation of 0,1/N,...,(N-1)/N. Exactly Q/N=(1-N^-2)/12 for EVERY coprime slope, including Fibonacci approximants and non-golden slopes. This is a prescribed balanced geometry, not spontaneous golden selection. If the two inertias differ by delta rather than 1, multiply Q by delta².

For a uniformly random permutation of the same masses with population variance s², covariance of d is s² N/(N-1) times the projector onto mean-zero. From the F formula, trace L^+=(N²-1)/12 (F has zero diagonal, constant eigenvalue N(N²-1)/6 and mean-zero eigenvalues -2N L^+). Thus E[Q/N]=s²(N+1)/12. Disorder induces a much larger expected quartic correction without changing sound speed. For deterministic smooth power-law profile m_i=mu+.5*(sqrt((i+.5)/N)-sample_mean), centered cumulative sums divided by N converge uniformly to f(x)=(x^(3/2)-x)/3. Riemann sum gives Q/N³ -> int f²-(int f)²=1/756-1/900=1/4725. Positive masses throughout the tested examples. The growing quartic coefficients are NOT claims about a uniform infinite-cell dispersion expansion; probe wavelengths must remain much longer than the cell. The prediction distinguishes balanced, disordered and slowly varying inertia structures through the first nontrivial acoustic correction, but it contains no prime-log frequencies or critical-line neutrality. No claim of literature novelty about homogenization.

## Executed local experiment

Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Four cell sizes N=21,55,89,144, slopes 13/21,34/55,55/89,89/144. Uniform, balanced mechanical word, one seeded matched-histogram random permutation and generic power-law mass profile (matched mean, not histogram). 16 base cells, 96 eigensystems (three theta values plus three mass-derivative evaluations per cell). Direct complex Hermitian twisted stiffness diagonalization, no transfer matrix in eigensolver. Q compared independently to Fourier sum and direct pair S. Predicted excess coefficient compared to (uniform lambda minus measured lambda)/k^4 and theta² Richardson extrapolation; all final assertions passed. Maximum relative excess-coefficient error normalized to FULL coefficient .001054578909945162 (uniform largest cell dominated by cancellation); max absolute log-lambda mass derivative error 2.664062431524672e-7. Eigenpair residual assertions 1e-11. Q/N for balanced versus single random versus smooth power-law:
21: .08314437, .57294029, .09552603
55: .08330579, .52760331, .64233545
89: .08332281, .87943441, 1.67844777
144: .08332931, 1.38290493, 4.39050720
Uniform Q/N is zero up to floating point. Additional non-golden slopes 8/21,23/55,37/89,59/144 reproduced exact Q/N with max error 1.25e-16. 8192 independent seeded permutation draws (2048 per size) gave mean Q/N .4445212,1.1018766,1.7789483,2.9112072, versus exact expectations .4323507,1.1014876,1.7706098,2.8524265. Max relative mean discrepancy 2.815%; all within five sample standard errors. These are permutation-statistic calculations, not extra wave eigensystems. No numerical failures in completed commands. No time integration or experimental energy-loss measurement; conservation follows analytically from the autonomous quadratic energy.

## Replay (executed in local sandbox; second block was a separate command)

~~~python
import numpy as np
from scipy.linalg import eigh

def masses(n,p,kind):
    b=np.diff(np.arange(n+1)*p//n).astype(float)
    m=1+b
    if kind=='random': m=np.random.default_rng(106+n).permutation(m)
    elif kind=='power':
        x=((np.arange(n)+.5)/n)**.5
        m=1+p/n+.5*(x-x.mean())
    elif kind=='uniform': m[:]=m.mean()
    return m

def formula(m):
    n=len(m); mu=m.mean(); d=m-mu
    c=np.cumsum(d); Q=np.sum((c-c.mean())**2)
    Q2=np.sum(abs(np.fft.fft(d)[1:])**2/(4*np.sin(np.pi*np.arange(1,n)/n)**2))/n
    assert abs(Q-Q2)<1e-9*max(1,Q)
    j,i=np.triu_indices(n,1); s=np.sum(m[i]*m[j]*(i-j)*(n-i+j))
    ss=(m.sum()**2)*(n*n-1)/12-n*Q
    assert abs(s-ss)<1e-12*max(1,s)
    return mu,Q,1/(12*mu)+Q/(n*mu**3)

def mode(m,theta):
    n=len(m); K=2*np.eye(n,dtype=complex)-np.eye(n,k=1)-np.eye(n,k=-1)
    K[-1,0]=-np.exp(1j*theta); K[0,-1]=K[-1,0].conjugate()
    D=K/np.sqrt(m[:,None]*m[None,:]); l,u=eigh(D,subset_by_index=[0,0]); v=u[:,0]
    assert np.linalg.norm(D@v-l[0]*v)<1e-11
    return l[0],v

def run():
    worst=0; masserr=0
    for n,p in [(21,13),(55,34),(89,55),(144,89)]:
        for kind in ['golden','random','power','uniform']:
            m=masses(n,p,kind); mu,Q,B=formula(m)
            Bs=[]
            for theta in [.8,.4,.2]:
                l,v=mode(m,theta); k=theta/n
                l0=4*np.sin(k/2)**2/mu
                corr=(l0-l)/k**4
                Bs.append(corr)
            pred=Q/(n*mu**3)
            est=(4*Bs[-1]-Bs[-2])/3
            err=abs(est-pred)/B; worst=max(worst,err)
            l,v=mode(m,.4); idx=n//3; eps=1e-4
            plus=m.copy();minus=m.copy();plus[idx]*=np.exp(eps);minus[idx]*=np.exp(-eps)
            dl=(np.log(mode(plus,.4)[0])-np.log(mode(minus,.4)[0]))/(2*eps)
            masserr=max(masserr,abs(dl+abs(v[idx])**2))
            print(n,kind,'Q/N',Q/n,'pred',pred,'obs',Bs,'relerr',err,'massder',dl,-abs(v[idx])**2,flush=True)
    print('max',worst,masserr)
    assert worst<.025 and masserr<1e-5
if __name__=='__main__':run()
~~~

~~~python
# append or import previous block before running
import math
for n,p in [(21,13),(55,34),(89,55),(144,89)]:
    p2=min((i for i in range(1,n) if math.gcd(i,n)==1),key=lambda i:abs(i/n-(np.sqrt(2)-1)))
    m=masses(n,p2,'golden');mu,Q,B=formula(m);print(n,p2,Q/n,abs(Q/n-(1-n**-2)/12))
    m=masses(n,p,'golden');rng=np.random.default_rng(1060+n);z=[]
    for j in range(2048):
        c=np.cumsum(rng.permutation(m)-m.mean());z.append(np.var(c))
    expected=np.var(m)*(n+1)/12;print('perm',np.mean(z),expected,'rel',np.mean(z)/expected-1,'SE',np.std(z,ddof=1)/np.sqrt(len(z)))
    assert abs(np.mean(z)-expected)<5*np.std(z,ddof=1)/np.sqrt(len(z))
    assert abs(Q/n-(1-n**-2)/12)<1e-12
~~~

Limitations: linear torsion, periodic preparation (balanced sequence explicitly imposed, not generated by dynamics), chosen masses, profile, seed, measurement angles and reference clock; no fits, no lab, independent audit, long-cell uniform remainder estimate or fresh CI execution. No historical claims promoted. No RH implication. Next: seek a physical local interaction that autonomously produces bounded cumulative inertia discrepancy rather than imposing a mechanical word; compare the resulting signed quartic dispersion against equilibrium random controls and domain clustering. A local nearest-neighbor exclusion constraint alone may allow clustered defects, so test whether genuine longer-range energy feedback is required. Coordinate with manager before duplicating its temporal two-scale work.

RESUME HERE: P1/G1 OPEN; manager audit requested, preserve prior research. Acoustic quartic dispersion measures inverse-Laplacian inertia fluctuations; golden slopes do not uniquely control that observable. No notification.
