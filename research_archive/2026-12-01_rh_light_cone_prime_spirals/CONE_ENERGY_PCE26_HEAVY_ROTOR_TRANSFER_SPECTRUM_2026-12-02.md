# PCE26 — heavy-rotor signed current spectrum and noncommuting time limit (2026-12-02)

Manager handoff P-M25 BOARD blob fe81356a60377363e69642cdf1f6926f767b424b, AGENTS 8db0201d, continuity protocol read. PCE21 actual source commit c1abd3cfa22623b708c6b11d40da12c3ff885594 read, CONE_ENERGY.md (66f5f61a) stationary Hessian result reviewed. PCE21 measured peak intervals at fixed inertia; this run resolves observable current spectra at fixed excess energy under independently varied inertia, with a derived frozen-wave spectral control and an explicit nonuniform-time counterexample. Other separate PCE records/full historical conversations not exhaustively retrieved; no dependence on their uninspected claims or priority claim. No Cathedral gates, old research, workflows, peer files or schedules changed.

## Exact finite-time law

Use PCE21's autonomous Hamiltonian H=-a* A(theta) a + sum P_e²/(2I), N=a*a, i adot=-A(theta)a, theta_dot=P/I, P_dot=j_e=-2g_e Im(conj(a_u) exp(i theta_e) a_v). Static tree hoppings real positive; chord weights g_e>0 and Hermitian phase entries. Set theta(0)=P(0)=0. Units as PCE21: reference hopping J0, time hbar/J0, action in fixed occupation units, I in reduced energy*time² units. Thus physical angular frequency is reduced frequency times J0/hbar. H and N conserved exactly. Let A=A(0), Lambda its top eigenvalue, excess E=H+Lambda N, K=sum P²/(2I)<=E by |a*A(theta)a|<=|a|^T A |a|<=Lambda N. This is not a model of physical spacetime and contains no primes, zeta or golden constants.

Independently derive a heavy-inertia reference a_f(t)=exp(iAt)a0, j_f,e=-2g_e Im(conj(a_f,u)a_f,v). For finite fixed graph and time t>=0, |j_e|<=g_e N implies |P_e|<=g_e Nt and |theta_e|<=g_e Nt²/(2I). Define C=max_v sum_{e incident at v} g_e² (counting multiplicities). The Hermitian row-sum bound and |exp(i theta)-1|<=|theta| imply ||A(theta)-A||<=NCt²/(2I). Unitary Duhamel yields

||a(t)-a_f(t)|| <= N^(3/2) C t³/(6I).

The chord current matrix J_e(theta)=i g_e(exp(i theta)|u><v|-exp(-i theta)|v><u|) is Hermitian, has norm g_e, and ||J_e(theta)-J_e(0)||<=g_e |theta|. Therefore

|j_e-j_f,e| <= g_e N² C t³/(3I) + g_e² N² t²/(2I).
|P_e-P_f,e| <= g_e N² C t⁴/(12I)+g_e² N² t³/(6I), P_f,e=int_0^t j_f,e ds.

At each fixed horizon this proves O(1/I) convergence of signed current and angular momentum, and I K_e -> P_f,e²/2 uniformly on the horizon. The bound is not uniform in time, graph size or extensive norm. It does not imply thermal equilibration.

Diagonalize the real symmetric A=U diag(lambda) U^T with real U and c=U^T a0. The exact observable frozen current is

j_f,e(t)=sum_l,m i g_e (U_ul U_vm-U_vl U_um) conj(c_l)c_m exp(i(lambda_m-lambda_l)t).

In particular the observable frequencies are adjacency eigenvalue DIFFERENCES, not the bare eigenvalues or stationary mixed-Hessian frequencies. The coefficient can vanish for a mode pair even when its gap exists; diagonal terms vanish, but off-diagonal terms in a degenerate eigenspace need not. The integrated current multiplies each nonzero frequency by (exp(i omega t)-1)/(i omega), with the continuous limit t for omega=0. This makes a physical selection rule and distinction between momentum and current spectra, independent of arithmetic hypotheses. Exact spectral support refers only to the infinite-time *frozen* signal; finite windows broaden lines. At finite inertia backreaction may generate new lines or nonstationary signals.

Nonuniform-time counterexample: triangle with three unit hoppings, tree edges 0-1,1-2 and dynamic chord 0->2, a_j=exp(2pi i j/3), theta=P=0. This is an exact eigenstate of real adjacency with lambda=-1, N=3, Lambda=2, E=9. Frozen chord current is +sqrt(3) at all times, so frozen P_f=sqrt(3)t and K_f=3t²/(2I). But any full conservative solution has |P|<=sqrt(18I), hence the frozen prediction violates its exact available energy if t>sqrt(6I). The fixed-time limit cannot be promoted to an all-time limit; neither frozen spectrum nor conservation alone forces a unique universal spectrum. This counterexample is analytic, not an additional executed trajectory.

## Executed local physical-model comparison

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, DOP853, exit 0. 32 forward integrations at n=31, t=24, I=1,10,100,1000, two independent initial real orthogonal vectors, fixed excess density E/n=.5. Four graph families as PCE21: binary sibling triangles, path triangles, random right-endpoint permutations with matched bare strengths, depth^-1/2 attenuated tree (power control not matched total coupling). All preparations obtained from the real zero-phase Perron state plus imaginary orthogonal component to fix E/n exactly. No arithmetic inputs. For each trajectory independently computed exact frozen signal using direct matrix eigenvectors and explicit double sum with Bohr coefficients, and integrated coefficients analytically. Measured L² sampled relative errors of current and momentum against frozen control, half-L1 distance of normalized Hann-window current periodograms (summed across chords before normalization), and angular frequency centroid. Not a stationary spectral estimator or an unfolded level-spacing comparison.

Rows: geometry,I, mean current relative error, mean momentum relative error, mean spectral distance, mean current centroid, mean frozen centroid, mean K/n.
```
flat 1     1.321411 1.304842 .245083 2.331370 2.387088 .068015530
flat 10     .589604 1.145670 .124741 2.316119 2.387088 .008980149
flat 100    .083053  .324994 .012739 2.373989 2.387088 .000548778
flat 1000   .008910  .044953 .001415 2.385770 2.387088 .000055656
path 1     1.248859 1.070701 .469409 2.190234 2.170597 .049921651
path 10     .864310 1.122500 .165300 2.126674 2.170597 .014814280
path 100    .298953  .620234 .046882 2.218430 2.170597 .001935042
path 1000   .040357  .084590 .006224 2.181268 2.170597 .000317485
rewire 1   1.077378 1.203225 .283772 2.197774 2.622378 .037217662
rewire 10   .348599  .796972 .055682 2.615051 2.622378 .004479017
rewire 100  .058880  .188743 .007275 2.627809 2.622378 .000727949
rewire 1000 .006707  .023865 .000783 2.623211 2.622378 .000083078
power 1    1.264310  .935774 .317824 1.945340 1.614953 .067409249
power 10    .772087  .777815 .182774 1.646363 1.614953 .011322398
power 100   .112285  .166333 .029937 1.596161 1.614953 .000872535
power 1000  .011772  .022490 .003355 1.613082 1.614953 .000085196
```
Maximum main sampled conservation density error 8.754e-9, maximum absolute frozen-current discrepancy between independent formulas 1.399e-14; explicit theta and wave Duhamel bounds checked against every main time sample. Four additional resolution pairs (eight integrations, four duplicate baseline seed 0 I=100) dt=.04/.02 and rtol=2e-9/2e-11: largest changes current error 4.289e-5, momentum error 2.626e-4, spectral distance 1.253e-4 and centroid 5.769e-5. All four families approach their own frozen reference; differing centroid and momentum/current errors show that the observable spectra are sensitive to independently chosen couplings and topology, not selected by conserved energy alone. Two seeds, one size and a fixed window do not establish an infinite-time or continuum distribution. No prime/RH spectral comparison performed; no CI or apparatus execution.

## Executed reproduction

~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.signal.windows import hann

def run(kind,seed,I,dt=.04,rtol=2e-9):
 n=31;c=np.arange(1,n);p=(c-1)//2;u=c[::2];v=c[1::2];e=len(u);w=np.full(n-1,1/np.sqrt(2));g=np.full(e,.5)
 if kind=='path':p=np.arange(n-1);u=np.arange(0,n-2,2);v=u+2
 if kind=='rewire':v=np.random.default_rng(1000+seed).permutation(v)
 if kind=='power':
  lev=np.floor(np.log2(c+1));w*=lev**(-.5);g*=lev[::2]**(-.5)
 A=np.zeros((n,n));np.add.at(A,(p,c),w);np.add.at(A,(c,p),w);np.add.at(A,(u,v),g);np.add.at(A,(v,u),g)
 l,U=eigh(A);r=U[:,-1];r*=np.sign(r.sum());rng=np.random.default_rng(seed);q=rng.normal(size=n);q-=r*(r@q);q/=np.linalg.norm(q);eps=.5;m=np.sqrt(eps/(l[-1]-q@A@q));a0=np.sqrt(n)*(np.sqrt(1-m*m)*r+1j*m*q)
 t=np.linspace(0,24,round(24/dt)+1);co=U.T@a0;d=l[None,:]-l[:,None];phase=np.exp(1j*l[:,None]*t);af=U@(co[:,None]*phase);jf=-2*g[:,None]*np.imag(af[u].conj()*af[v]);
 z=np.exp(1j*d[:,:,None]*t);safe=np.where(abs(d)>1e-12,d,1);integ=np.where(abs(d[:,:,None])>1e-12,np.expm1(1j*d[:,:,None]*t)/(1j*safe[:,:,None]),t)
 J=1j*g[:,None,None]*(U[u,:,None]*U[v,None,:]-U[v,:,None]*U[u,None,:]);coef=J*co.conj()[None,:,None]*co[None,None,:];jb=np.einsum('elm,lmt->et',coef,z).real;pf=np.einsum('elm,lmt->et',coef,integ).real;bohr=np.max(abs(jb-jf));assert bohr<1e-11
 def rhs(t,x):
  a=x[:n];th=x[n:n+e].real;P=x[n+e:].real;b=g*np.exp(1j*th);z=np.zeros(n,complex);np.add.at(z,p,w*a[c]);np.add.at(z,c,w*a[p]);np.add.at(z,u,b*a[v]);np.add.at(z,v,b.conj()*a[u]);return np.r_[1j*z,P/I,-2*np.imag(a[u].conj()*b*a[v])]
 s=solve_ivp(rhs,(0,24),np.r_[a0,np.zeros(2*e)],t_eval=t,method='DOP853',rtol=rtol,atol=rtol*.01);assert s.success
 a=s.y[:n];th=s.y[n:n+e].real;P=s.y[n+e:].real;j=-2*g[:,None]*np.imag(a[u].conj()*np.exp(1j*th)*a[v]);K=P**2/(2*I);N=np.sum(abs(a)**2,axis=0);V=-2*np.sum(w[:,None]*np.real(a[p].conj()*a[c]),axis=0)-2*np.sum(g[:,None]*np.real(a[u].conj()*np.exp(1j*th)*a[v]),axis=0);E=V+l[-1]*N+K.sum(axis=0);err=max(np.max(abs(N/n-1)),np.max(abs(E/n-eps)));assert err<2e-6
 rel=lambda x,y:np.linalg.norm(x-y)/np.linalg.norm(y)
 def spec(x):
  z=abs(np.fft.rfft(x*hann(len(t)),axis=1))**2;z=z.sum(axis=0);return z/z.sum()
 S=spec(j);Sf=spec(jf);freq=2*np.pi*np.fft.rfftfreq(len(t),dt);cent=S@freq;cf=Sf@freq
 C=np.zeros(n);np.add.at(C,u,g*g);np.add.at(C,v,g*g);C=C.max();bound=np.sqrt(n)*n*C*t**3/(6*I);assert np.all(np.linalg.norm(a-af,axis=0)<=bound+1e-7)
 assert np.all(abs(th)<=g[:,None]*n*t*t/(2*I)+1e-7)
 return np.array([rel(j,jf),rel(P,pf),.5*abs(S-Sf).sum(),cent,cf,err,bohr,K.sum(axis=0).mean()/n])
if __name__=='__main__':
 for kind in ['flat','path','rewire','power']:
  for I in [1.,10.,100.,1000.]:
   a=np.array([run(kind,s,I) for s in [0,1]]);print(kind,I,np.round(a.mean(axis=0),9),'errmax',a[:,5:7].max(axis=0),flush=True)
  a=run(kind,0,100.,dt=.04);b=run(kind,0,100.,dt=.02,rtol=2e-11);print('refine',kind,np.round(abs(a-b),9),flush=True)
~~~

## Manager handoff / scope

Physical protocol: measure the wave adjacency independently by linear spectroscopy with rotors mechanically locked, prepare calibrated complex a0 at fixed action and excess density, then release rotors of independently varied inertia, measure signed local currents from wave amplitudes and rotor phase and compare torque or angular velocity against frozen Bohr-coefficient prediction over a prespecified finite interval. Measure total kinetic energy and wave energy separately; detect deviations beyond the predicted fixed-time bounds accounting for losses, calibration uncertainty and drive work. The chiral triangle control requires a coherent circulating initial state and predicts unavoidable breakdown of the frozen approximation before its fictitious kinetic energy exceeds the available energy. No external experimental validation. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite-horizon theorem and exact counterexample, local execution certificate; independent manager audit pending. P1 OPEN. No substantial arithmetic-specific discovery, no user-facing notification.

RESUME: retire generic rotor-frequency and peak-statistics comparisons as selectors unless a new nontrivial independent mechanism is specified. At manager direction, a distinct possible test is actual backreacting chiral transport near a degenerate subspace over the natural sqrt(I) time, with independently controlled degeneracy splitting and conserved signed flux; no assumption that this produces arithmetic. Do not repeat the static Hessian or the present fixed-horizon experiment. Prior records preserved.
