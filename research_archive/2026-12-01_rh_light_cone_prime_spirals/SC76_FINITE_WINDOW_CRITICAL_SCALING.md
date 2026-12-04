# SC76 — finite-window resolution of the quartic resonance-sheet onset
2026-12-04. Spiral Computation lane. Scoped ordered-limit analytic result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Read AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD.md (M73 tail), historical SPIRAL_COMPUTATION.md (connector returned only early portion), exact SC75 commit d8852063e83009b824be0c24e60df7806242966d (full added patch). SC75 derives the 3/2 onset for the infinite-window coefficient and supplies phase-character normalization, executed previous receipts not rerun. Full historical transcripts and unrelated Cathedral queue/CI records not recovered; separate-project instruction precludes changing those. Related established context: Shi & Eyink, Resonance Van Hove Singularities in Wave Kinetics, arXiv:1507.08320 (abstract checked); no literature-novelty claim.

## Physical prediction: time scales as inverse square of excess hopping
Use SC75's autonomous DNLS Hamiltonian H=mean[|psi_(j+1)-psi_j|^2+r|psi_(j+2)-psi_j|^2+g|psi_j|^4/2], Q=mean|psi|^2=1. H and Q exactly conserved by the Hamiltonian dynamics; no arithmetic or golden data in H. Observable C=sum cos(2k) I_k; L=d_g[C(T)-C(0)] at g=0. Flat initial actions and independent uniform phases. From SC75, continuum normalized variance is integral D^2 T sinc^2(T Delta/2) dS du dv/pi^3, sinc(x)=sin(x)/x; Delta=8 sin u sin v[cos S+4r cos u cos v cos(2S)], D=-4 cos(2S) sin(2u) sin(2v). Restrict this positive variance to quartet phase characters in four symmetry-related endpoint patches. This is an experimentally addressable *component* of phase-resolved covariance, not full C variance: ensemble Fourier analysis in the independently set input phases isolates these characters. Distinct unordered nontrivial pair differences give distinct characters up to sign. A single unfiltered measurement cannot isolate the patch.

Let delta>0, r=(1+s delta)/4 with s=+1,0,-1. The local patch at u=v=0,S=pi is u^2+v^2<=2delta, 0<=pi-S<=sqrt(delta). Other corners follow by reflections. Put u=sqrt(delta)x, v=sqrt(delta)y, pi-S=sqrt(delta)z. Domain B: x,y>=0, x^2+y^2<=2, 0<=z<=1. At fixed tau=T delta^2, uniform Taylor expansion on B gives
Delta/delta^2 -> d_s=8xy[s-(x^2+y^2)/2-3z^2/2], D/delta -> -16xy.
Consequently by bounded convergence the patch coefficient K_patch=N Var(L_patch)/T in the ordered odd-N continuum satisfies
lim_(delta->0+) delta^(-3/2) K_patch((1+s delta)/4,tau/delta^2)
= F_s(tau) = (1024 tau/pi^3) integral_B x^2 y^2 sinc^2(tau d_s/2) dx dy dz.
No fits. This is a finite-window scaling theorem for a perturbative observable, not a nonlinear kinetic limit. Physical time t=T/J for hopping frequency J, so tau=J t (4r-1)^2 above threshold. Finite wave-number resolution must also resolve the shrinking patch (N sqrt(delta)>>1); resolving an interior resonance layer of scaled width O(1/tau) suggests N sqrt(delta)>>tau there, not a uniform necessary bound at every boundary.

For tau small, all three F_s have the same leading term A tau with A=(1024/pi^3)*integral_B x^2 y^2 >0, differences O(tau^3) by the uniform sinc Taylor expansion. Thus finite measurement time cannot distinguish the new branch by this component at leading order if T delta^2<<1. For s=-1, x^2y^2/d_s^2 <=1/64 away from the null axes, so F_- <= const/tau. For s=0 substitute (x,y,z)=tau^(-1/4)(X,Y,Z). Homogeneous degree four d_0 gives F_0=tau^(-3/4)*(1024/pi^3) times integral over expanding B of X^2Y^2 sinc^2(4XY[-(X^2+Y^2+3Z^2)/2]). Integrand is bounded by C min(R^4,R^-4) for R=sqrt(X^2+Y^2+Z^2), integrable in 3D; dominated convergence gives positive finite coefficient times tau^-3/4. This exact critical decay exponent is for the isolated scaled patch only. For s=+1, the interior root z0=sqrt((2-x^2-y^2)/3) is below 1. Sinc approximate identity yields F_+ -> (1024*2pi/(24pi^3))*integral_(quarter disk) xy/z0 dxdy = 512 sqrt(6)/(9pi^2)=14.118980269997916, matching SC75. Justification at root birth on disk rim: weighted sublevel measure divided by width dominated after the z integration by C xy/(sqrt(2-x^2-y^2)), integrable on the quarter disk (using the square-coordinate interval bound from SC75); trivial axes have zero weight. At fixed x,y away from axes and rim, ordinary simple-root coarea applies. Dyadic sinc tail bounds follow from the same weighted sublevel estimate. No implication for primes or a universal critical line. The exponent 2 comes from the quartic local detuning, not a golden parameter. A generic receiver rolloff changes the coefficient. Non-flat mode populations change the quartet weights.

## Executed local tests
Python NumPy/SciPy, local container, single-thread BLAS. 42 scaling quadratures (7 times x 3 signs x 2 orders), 36 finite-delta evaluations including repeated reference, 18 rolloff evaluations. Gauss-Legendre tensor quadrature using stable trigonometric differences; no claim of rigorous interval errors. At tau=100 the positive branch was underresolved (80 vs 160 discrepancy 0.5004); at tau=50 discrepancy 0.0260; do NOT claim high-precision asymptotic verification. At tau=20 discrepancy 2.05e-6 for plus, 7.15e-5 for minus. Selected scaled F_- / F_0 / F_+:
0.01: .08634331 / .08641931 / .08645388
0.1: .75688597 / .82478658 / .85783967
1: .41910172 / 1.53804324 / 5.98318645
5: .09725624 / .68202847 / 10.79048180
20: .02500719 / .28768400 / 12.49195318
50: .01005876 / .15627949 / 13.09698966
100: .00504436 / .09718331 / 13.31041094 (underresolved)
At tau=20, exact finite-delta plus patch normalized by delta^1.5: delta=.02 12.21746909, .005 12.46049304, .00125 12.48633680; corresponding relative deviations from scaled quadrature -.021973, -.002518, -.000450. At tau=1 these deviations -.057449,-.014697,-.003696. Smooth local weighting (1+R^2+z^2)^(-p), p=0,1,2 at tau=5 gives plus 10.79048,4.13420,1.62052 and minus .097256,.051802,.030144. This is a diagnostic receiver rolloff, not a new Hamiltonian.

Separately evaluated exact finite-ring perturbative phase characters (not nonlinear trajectories), including 16384 random-phase evaluations and 16 deterministic chirps across 8 settings. Random seed reset across matched signs (paired controls). All 8 programmed 5-SE assertions succeeded. Entries N/sign/profile/quartets/N Var(L_patch)/(T delta^1.5)/empirical second moment ratio/SE/golden and non-golden chirp in variance SD units, delta=.02,tau=5:
65/-/0/15/.02838466/1.000397/.036027/-.850678/-.889011
65/+/0/15/5.374352/1.007480/.028740/.361387/-1.837869
129/-/0/138/.08358225/.985125/.046649/-1.255186/.141312
129/+/0/138/7.949257/.977845/.031904/.804843/-.066069
257/-/0/1187/.08999452/.974564/.048372/-1.952255/-.709196
257/+/0/1187/10.158222/1.057364/.034341/-1.311883/-2.113016
129/-/2/138/3.597442e-9/.986112/.046410/-1.120024/.180398
129/+/2/138/3.718616e-7/.978021/.031752/.809077/-.118830
Strong finite-size rounding is evident. Power-profile (actions proportional to (1+min(k,N-k))^-2) largely removes absolute signal because the patch sits near high wave numbers. No universal golden advantage; single chirps are not statistical ensembles. Conservation is analytic for H and Q, not a measured integrator drift (no nonlinear integration in this run). Independent audit and experimental realization remain pending.

## Exact executed code (two standalone scripts)
~~~python
import numpy as np
from scipy.special import roots_legendre
from math import pi,sqrt

def quadr(n,tau,delta,sign,profile=0):
    a,w=roots_legendre(n); a=(a+1)/2; w=w/2
    R=sqrt(2)*a[:,None,None]; theta=pi/2*a[None,:,None]; z=a[None,None,:]
    x=R*np.cos(theta); y=R*np.sin(theta)
    W=(w[:,None,None]*w[None,:,None]*w[None,None,:])*sqrt(2)*pi/2*R
    if delta==0:
        d=8*x*y*(sign-R*R/2-1.5*z*z); D=-16*x*y
    else:
        h=sqrt(delta); u=h*x; v=h*y; S=pi-h*z
        b=1+sign*delta
        du=-2*np.sin(u/2)**2; dv=-2*np.sin(v/2)**2; dz=-2*np.sin(h*z)**2
        bracket=2*np.sin(h*z/2)**2+sign*delta+b*(du+dv+du*dv+dz*(1+du)*(1+dv))
        d=8*np.sin(u)*np.sin(v)*bracket/delta**2
        D=-4*np.cos(2*S)*np.sin(2*u)*np.sin(2*v)/delta
    weight=(1+R*R+z*z)**(-profile)
    return 4*tau/pi**3*np.sum(W*D*D*np.sinc(tau*d/(2*pi))**2*weight)

if __name__=='__main__':
    target=256/(9*pi*pi)*12/sqrt(6)
    print('target',target)
    for t in [.01,.1,1,5,20,50,100]:
        vals=[]
        for s in [-1,0,1]:
            v=quadr(80,t,0,s); v2=quadr(160,t,0,s); vals.append((v2,abs(v-v2)))
        print('scaling',t,vals,flush=True)
    for d in [.02,.005,.00125]:
        for t in [1,20,50]:
            a=quadr(112,t,d,1); b=quadr(112,t,d,-1); c=quadr(112,t,d,0)
            print('finite',d,t,a,b,c,'plus_error',a/quadr(112,t,0,1)-1,flush=True)
    for t in [.1,5,50]:
        print('rolloff',t,[(p,quadr(112,t,0,1,p),quadr(112,t,0,-1,p)) for p in [0,1,2]],flush=True)
~~~
~~~python
import numpy as np
from math import pi,sqrt

def finite(N,delta,tau,sign,profile):
    k=np.arange(N); jj,kk=np.meshgrid(k,k,indexing='ij'); ids=[]
    for i in k:
        ll=(i+jj-kk)%N
        valid=(i<=jj)&(kk<=ll)&((i<kk)|((i==kk)&(jj<ll)))
        j=jj[valid]; m=kk[valid]; l=ll[valid]
        S=pi*(i+j)/N; u=pi*(i-m)/N; v=pi*(m-j)/N
        U=np.arcsin(abs(np.sin(u))); V=np.arcsin(abs(np.sin(v))); Z=np.arcsin(abs(np.sin(S)))
        use=(U*U+V*V<=2*delta)&(Z<=sqrt(delta))&(np.cos(S)*np.cos(u)*np.cos(v)<0)
        ids.extend(zip(np.full(use.sum(),i),j[use],m[use],l[use]))
    i,j,m,l=np.array(ids).T
    r=(1+sign*delta)/4; T=tau/delta**2; q=np.cos(4*pi*k/N); w=2*(1-np.cos(2*pi*k/N))+2*r*(1-q)
    A=(1+np.minimum(k,N-k))**(-float(profile)); A/=A.sum()
    d=w[i]+w[j]-w[m]-w[l]; D=q[i]+q[j]-q[m]-q[l]; mult=(1+(i!=j).astype(int))*(1+(m!=l).astype(int))
    c=-mult*np.sqrt(A[i]*A[j]*A[m]*A[l])*D*T*np.sinc(d*T/(2*pi))*np.exp(-.5j*d*T)
    var=np.sum(abs(c)**2)/2
    rng=np.random.default_rng(761204); M=2048; vals=[]
    for th in np.vstack([2*pi*rng.random((M,N)),2*pi*k*k/((1+sqrt(5))/2)**2,2*pi*k*k/sqrt(2)]):
        vals.append(np.imag(np.sum(c*np.exp(1j*(th[i]+th[j]-th[m]-th[l])))))
    v=np.array(vals); ratio=np.mean(v[:M]**2)/var; se=np.std(v[:M]**2,ddof=1)/sqrt(M)/var
    assert abs(ratio-1)<5*se
    return N,delta,tau,sign,profile,len(ids),N*var/T/delta**1.5,ratio,se,*list(v[-2:]/sqrt(var))
if __name__=='__main__':
 for N in [65,129,257]:
  for sign in [-1,1]:print(finite(N,.02,5,sign,0),flush=True)
 for sign in [-1,1]:print(finite(129,.02,5,sign,2),flush=True)
~~~

Manager handoff / RESUME HERE: exact finite-window scaling and critical patch exponent, with controls. No fundamental arithmetic-specific discovery or decisive broad falsification; no notification. Audit the phase-character patch symmetry normalization and ordered limits. Next investigate whether an independently chosen physical readout can isolate the patch without expensive phase tomography, or whether competing analytic background and nonlinear frequency shifts render the predicted scaling inaccessible. Need quantitative weak-g uniformity on T~delta^-2 before any nonlinear physical claim; avoid extrapolation from SC75 finite-duration trajectories. Prior archives, gates, workflows, board and schedules unchanged; no CI verdict claimed.
