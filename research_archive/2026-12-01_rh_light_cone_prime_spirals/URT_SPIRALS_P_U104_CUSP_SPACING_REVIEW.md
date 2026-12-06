# P-U104 — independent cusp counting review and golden spiral spacing discriminator
6 Dec 2026. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic statements and finite numerical evidence; P1/G1 OPEN. Read U103 commit c3e376a, AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 24a0fb08, URT_SPIRALS bf50a2e6 and ARITHMETIC_SPECTRUM e3034a7c. Existing CI PASS ce92c73 14:17Z unrelated to this run. Late cusp commit search found AS116 (4d613448d1fd00f66770a2cb3a0078b50f10e326), whose count result overlaps this experiment. Label this an independent REVIEW (AGREE on filtered versus full count) rather than discovery; additional results are untwisted zero channel, golden scale controls, exact twist gauge argument and unfolded gap statistics. Full historical retrieval incomplete. No edits to prior notes, shared board or schedules. No claim of novelty or RH proof.

Hypothesis: exponentially narrowing, spirally labelled conservative wave guide can generate omega log omega frequency count and potentially arithmetic-like fluctuations without arithmetic input. Compare physical scale factors 1, 1/log(phi), 1/log(2), three random bounded corrugations, same area power taper, Poisson and GUE-surmise spacing controls. Prescribed geometry, NOT autonomously formed. Scalar wave on metric ds²=ell²[dx²+f(x)²(dtheta+b(x)dx)²], x>=0, theta periodic 2pi, Dirichlet mouth, no imposed holonomy. Frequency w=omega ell/c, wave speed c and standard positive wave energy conserved. For smooth b, coordinate theta'=theta+integral_0^x b(s)ds removes the twist exactly, also preserves the mouth and volume. Any scalar spectrum or intrinsic geometric measurement unchanged; a spiral seen in coordinate lines is not by itself a physically rotating anisotropy or magnetic flux. This equivalence is NOT a statement about an embedded material helix, angularly varying interactions or nontrivial transverse holonomy. No simulation of those claimed.

For b=0 use u=e^(im theta) v/sqrt(f). Then H_m=-d²/dx²+m²/f²+ (log f)''/2+((log f)')²/4. For f=e^(-x/L), H_m=-d²/dx²+m² exp(2x/L)+1/(4L²). Zero angular momentum gives absolutely continuous spectrum [1/(4L²),infinity) (Dirichlet half-line sine transform); thus threshold 1/4 occurs in L=1 units, not universal physical energy, and full system does not have an entirely discrete spectrum. Nonzero channels are discrete and confining. In physical units zero-channel threshold omega=c/(2 ell L), directly testable by varying taper length. At fixed m!=0 put q=sqrt(w²-1/(4L²)). Phase integral from 0 to L log(q/|m|) divided by pi is A=L q/pi [arctanh(sqrt(1-m²/q²))-sqrt(1-m²/q²)]. Thus A~(L/pi)w(log(2w/|m|)-1), and standard 1D bracketing yields count (L/pi) w log w+O(w). Full nonzero angular channels give w² L/2 to leading order, by the finite-core/tail bracketing argument in AS116 (with m=0 omitted). Positive and negative m multiplicities included. Power taper f=(1+x)^-2 gives fixed m count proportional to w^(3/2). Log count is geometric, not unique to golden factor. Riemann count's leading coefficient alone cannot identify a physical system; no scale matched to zeta. Known background: https://ems.press/journals/jst/articles/13777 and AS116's exponential wall reference https://doi.org/10.3842/SIGMA.2021.057.

Numerical receipt: Python numpy/scipy local container, two final grids h<=.0005,.00025, w=20,40,80,160,320; finite outer wall well past turning points, no independent domain refinement. Initially h=.001 vs .0005 failed absolute count refinement on golden scale (difference 3 at 320); refined rather than loosening test. All final assertions passed. Counts below cutoff, not interval certified. Gap CV from independently diagonalized m=1 levels at w=20..160 using the analytic action to unfold; finite spacing samples, not formal asymptotic rigidity proof. Compare 100000 random unit exponential and chi3 samples (GUE Wigner surmise, not exact GUE bulk law). No zeta zeros used. The fixed angular channel is nearly a picket fence: CV ~0.00019, not generic random-matrix fluctuations. Changing golden factor changes count coefficient, not spacing mechanism. Strongly reject this separable golden taper as a model of random-like local arithmetic fluctuations in the tested regime; not exclusion of interacting geometries. At w=320 nonzero-channel count 50300 versus Weyl 51200; m=1 only 556. No evidence for arithmetic mode generation.

Receipt:
```
exp [17 43 104 243 557] [17 43 104 243 556] action residual [-.1146 -.0589 .2281 .1523 -.3] gaps (226,.9997278581307524,.0001878108881378691)
gold [35 89 215 505 1157] [35 89 215 504 1156] action residual [-.5773 -.4872 -.6511 -.6608 -.0411] gaps (470,.9997320806343205,.0001917751309697001)
nongold [24 62 149 350 803] [24 62 149 350 803] action residual [-.6966 -.1242 -.7131 -.3562 .4281] gaps (326,.999731647150497,.00018992955644857022)
power [18 57 173 512 1492] [18 57 173 512 1491]
rough4 [17 43 102 240 556] [17 43 102 240 556]
rough5 [17 42 102 242 558] [17 42 102 242 558]
rough6 [17 43 104 241 554] [17 43 104 241 554]
all +/- m [164 710 3012 12396 50348] [164 710 3012 12396 50300]
ratio to Weyl [.82 .8875 .94125 .9684375 .98242188]
random spacing CV poisson, GUE surmise 1.0049576687527242 .42053125746408515
assertions passed
```

Executable source (extract Python fence; OPENBLAS_NUM_THREADS=1 python u104.py):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from scipy.stats import variation
phi=(1+np.sqrt(5))/2
K=np.array([20.,40.,80.,160.,320.])
def pot(x,m,L=1.,kind='exp',seed=4):
    if kind=='power': return m*m*(1+x)**4+2/(1+x)**2
    if kind=='rough':
        rng=np.random.default_rng(seed); w=np.array([.7,1.4,2.1]); b=rng.uniform(-.07,.07,3); p=rng.uniform(0,2*np.pi,3)
        z=w[:,None]*x+p[:,None]; f=-x/L+np.sum(b[:,None]*np.sin(z),axis=0); fp=-1/L+np.sum((b*w)[:,None]*np.cos(z),axis=0); fpp=-np.sum((b*w*w)[:,None]*np.sin(z),axis=0)
        return m*m*np.exp(-2*f)+fp*fp/4+fpp/2
    return m*m*np.exp(2*x/L)+1/(4*L*L)
def counts(K,L=1.,kind='exp',seed=4,h=.001,allm=False):
    xmax=24 if kind=='power' else L*np.log(max(K))+4*L
    n=int(np.ceil(xmax/h)); h=xmax/n
    x=np.arange(1,n)*h
    kk=np.repeat(K, np.floor(K).astype(int)) if allm else K
    mm=np.concatenate([np.arange(1,int(k)+1) for k in K]) if allm else np.ones(len(K))
    v0=pot(x,0,L,kind,seed); v1=pot(x,1,L,kind,seed)-v0
    d=2+h*h*(v0[0]+v1[0]*mm**2-kk**2); c=(d<0).astype(int)
    for a,b in zip(v0[1:],v1[1:]):
        d=np.where(abs(d)<1e-100,-1e-100,d); d=2+h*h*(a+b*mm**2-kk**2)-1/d; c+=(d<0)
    if allm:return 2*np.array([c[kk==k].sum() for k in K])
    return c
def action(k,L=1.,m=1):
    q=np.sqrt(k*k-1/(4*L*L)); z=np.sqrt(1-(m/q)**2)
    return L*q*(np.arctanh(z)-z)/np.pi
def gaps(L=1.,h=.001):
    xmax=L*np.log(160)+4*L;n=int(np.ceil(xmax/h));h=xmax/n;x=np.arange(1,n)*h
    ev=eigh_tridiagonal(2/h**2+pot(x,1,L),np.full(n-2,-1/h**2),eigvals_only=True,select='v',select_range=(20**2,160**2))
    g=np.diff(action(np.sqrt(ev),L));return len(ev),np.mean(g),np.std(g)/np.mean(g)
if __name__=='__main__':
    for label,L,kind,seed in [('exp',1,'exp',4),('gold',1/np.log(phi),'exp',4),('nongold',1/np.log(2),'exp',4),('power',1,'power',4),('rough4',1,'rough',4),('rough5',1,'rough',5),('rough6',1,'rough',6)]:
        a=counts(K,L,kind,seed,h=.0005);b=counts(K,L,kind,seed,h=.00025)
        print(label,a,b,'last ratio',b[-1]/b[-2],flush=True);assert max(abs(a-b))<=2
        if kind=='exp':
            pred=action(K,L);print(' action residual',np.round(b-pred,4),'gaps',gaps(L,.0005),flush=True);assert max(abs(b-pred))<1.5
    a=counts(K,h=.0005,allm=True);b=counts(K,h=.00025,allm=True)
    print('all +/- m',a,b,'ratio to Weyl',b/(K*K/2),flush=True);assert max(abs(a-b)/b)<.01;assert abs(b[-1]/(K[-1]**2/2)-1)<.03
    rng=np.random.default_rng(189);p=rng.exponential(1,100000);g=(rng.chisquare(3,100000))**.5
    print('random spacing CV poisson, GUE surmise',variation(p),variation(g),flush=True)
    print('assertions passed')
~~~

Limitations: linear prescribed geometry, no actual helical material coupling, phase dynamics or endogenous formation; thresholds set by selected length, not physical constants; roughness only radial and three seeds; no laboratory validation. No new fundamental result. Manager: confirm overlap with AS116 and retain only independent cross-check plus spacing and pure-coordinate twist discriminator; do not repeat cusp counts. Next test only after reading peer notes: non-axisymmetric dynamical geometry or interacting oscillators where angular momentum exchange is physical and not a coordinate change; assess observable spectral weights and conservation rather than density alone. No notification.