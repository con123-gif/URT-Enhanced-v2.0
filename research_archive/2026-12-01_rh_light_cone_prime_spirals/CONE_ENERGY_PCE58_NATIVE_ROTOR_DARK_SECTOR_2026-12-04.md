# PCE58 — exact native rotor-dark subspace and signed kinetic onset
2026-12-04. Manager audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite Hamiltonian identities; P1/G1 OPEN. Return to the manager's rotor assignment after PCE57 e97d4caa019924a6b114908902ad078e2bedb439 (native string averaging, retrieved patch). Sources: CONE_ENERGY.md blob 66f5f61a (PCE-HESSIAN), BOARD e2cadbe7 (M62 tail and rotor assignments), AGENTS a45bff80, state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cf (relevant sections). Full historical discussions, auxiliary records and current unrelated Cathedral CI not independently reconciled. M59's two scalar mediators and PSI7 direct cosine rotors differ from this native Peierls graph. No claim of literature novelty; graph probability current is standard (background https://qm.qft.org/wave-mechanics/probability-current/). No change to old research, shared board, workflows, gates, or schedules.

## Model, exact identities
Use PCE-HESSIAN graph with real positive tree and chord hopping weights J,g_e, complex classical wave a, norm N=sum|a_j|², rotor angles theta_e and canonical momenta p_e, inertias I_e>0. Set action unit to one; in dimensional convention i*hbar adot=-A(theta)a, p has units action, g energy, theta dimensionless, I energy*time². Energy H=-a* A(theta)a+sum p²/(2I); A_uv=g exp(i theta_e), A_vu=conjugate; tree hopping real. In dimensionless time i adot=-A(theta)a, theta'=p/I, p'=-j_e with j_e=2g Im(conj(a_u) exp(i theta_e) a_v). H,N exactly conserved. Signed rotor work K'=-sum theta'_e j_e. No irreversible energy drain follows from this sign-indefinite exchange. Rotors initially theta=p=0. Write A=A(0); positive Perron eigenvector r, Ar=lambda_max r.

Define Cx per chord = r_v x_u-r_u x_v. Let D be the direct sum over distinct real adjacency eigenspaces E_lambda of E_lambda intersect ker C, complexified. D contains r. The earlier mixed Hessian's wave eigenmode is rotor-dark exactly when Cx=0 (nonzero chord weights; common phase removed, degeneracies treated as eigenspaces rather than arbitrary basis vectors). Now D is an EXACT finite-amplitude invariant wave sector of the fully nonlinear system: A leaves D invariant by definition, every a in D has a_u/r_u=a_v/r_v on all chords, hence conj(a_u)a_v=r_u r_v |a_u/r_u|² real. Thus a(t)=exp(iAt)a(0), theta=p=0 satisfies all coupled equations. Smooth ODE uniqueness proves exact nonlinear invariance for arbitrary complex superpositions in D, not only one infinitesimal normal mode. It is the largest A-invariant linear subspace of ker C (spectral projectors are polynomials in finite A). In fact it is the largest complex linear subspace containing r for which every preparation has frozen rotors for all times: applying zero-current condition at t=0 to r+i*x and r+x, with arbitrary complex x and arbitrary real scaling, forces both parts of Cx to vanish; repeating at all times yields spectral-projector condition. Individual real eigenvectors outside D still have frozen rotors if prepared alone, so D is NOT the entire set of zero-torque initial conditions. This distinction matters for using linear participation as a predictor of actual transport.

On the complete binary tree depth L with identical sibling chords g>0 and uniform tree weight J, r is radial by Perron uniqueness under tree automorphisms. Thus Cx=0 means equality within sibling pairs. For an eigenvector in ker C, level 1 is constant; subtracting the eigenvalue equations for two parents at any level already constant (their own parents also have constant level value) makes the child sums equal. Because children in each sibling pair have equal values, the next level is constant. Induction shows the eigenspace intersection is radial. Conversely the radial subspace is A-invariant and contained in ker C. Exactly dim D=L+1, independently of positive rotor inertias; in normalized shell coordinates its adjacency is tridiagonal, offdiagonal sqrt(2)J and diagonal (0,g,...,g). Protected energy levels are bounded ordinary chain levels, not a prime or zeta spectrum. Wave preparation in this sector does not require a small perturbation. The sector is geometry-dependent, not an autonomous selector from generic initial conditions. Unitary dynamics restricted to it does not attract other states by this argument.

## Independent observable: exact short-time rotor kinetic onset
For any real initial wave b, with theta=p=0, current vanishes at t=0 but derivative is j'_e(0)=2g_e [b_u(Ab)_v-(Ab)_u b_v]. Set w_e=g_e times that bracket. Reversibility under (a,theta,p,t)->(conj(a),-theta,p,-t) makes p even and theta odd for these initial conditions (check: transformed p'=-j transformed because j reverses). Thus p_e=-w_e t²+O(t⁴), theta_e=-w_e t³/(3I_e)+O(t⁵). Rotor kinetic K(t)=t⁴ sum w_e²/(2I_e)+O(t⁶). This is a local exact signed-current prediction without frequency fitting. If b is a single real eigenvector w=0, indeed all-time frozen rotor solution; vanishing w generally alone is not a proof of all-time invariance. For complex preparations with nonzero initial current the leading K is instead t² sum j_e(0)²/(2I_e). Consequently positive conserved H (or H shifted by norm-dependent constant) does not enforce a universal transport threshold or even a universal short-time exponent. Coherent signed overlaps and preparation, not just power or mode counts, control leakage.

Experiment: prepare a normalized radial superposition with rotors at rest and compare random real same-norm preparations, independently calibrate A and I; measure signed p_e/t² and K/t⁴ at progressively earlier times. Compare rewired and inverse-square chord controls. Also compare individual eigenmodes outside the dark linear sector to multi-eigenmode excitations. In the ideal model the dark superposition is protected for arbitrary time/inertia; finite symmetry-breaking, damping, detector noise, rotor calibration and validity of classical-wave Hamiltonian require separate tests. No lab result or arithmetic-specific law.

## Executed certificate
Local container NumPy/SciPy DOP853, rtol 2e-12 atol 2e-14, 48 native integrations (24 dark, 24 random real). L=2,3,4; sibling, rewired, inverse-square power-law chord weight, ordinary path; two baseline inertia choices .3 and 2 with heterogeneous random multipliers. Seed 581204. Control parameters investigator-selected without fitting; random and power rewiring are independently sampled, not a matched chord inventory test, and random/power controls can accidentally have extra symmetry at small L. No prime/zeta frequencies used. Dark dims for L=2: 3,3,4,1; L=3: 4,1,1,1; L=4: 5,1,1,1. All assertions passed. Max absolute energy drift 1.6781687151024016e-11; norm drift 8.228306924706885e-12; maximum dark-wave error from independent frozen adjacency propagation 2.410205103648234e-12 (combined max with dark K, every K<1e-17). Maximum relative signed momentum or kinetic onset discrepancy at t=.005 was 6.503201879815013e-05. Max sampled generic K .5278282180467235 (L3 sibling I=.3); this is dimensionless kinetic energy, not fraction of total H. Finite sampling, no continuum or mathematical numerical enclosure. No CI replay, no independent audit yet. Code below is executed algorithm.

~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(581204)

def graph(L,kind):
    n=2**(L+1)-1; ch=np.arange(1,n); par=(ch-1)//2
    u=ch[::2];v=ch[1::2];g=np.full(len(u),.5);J=1/np.sqrt(2)
    if kind in ('random','power'):
        v=rng.permutation(v)
    if kind=='power':
        def dist(a,b):
            d=0
            while a!=b:
                if a>b:a=(a-1)//2
                else:b=(b-1)//2
                d+=1
            return d
        g/=np.array([max(1,dist(a,b)/2)**2 for a,b in zip(u,v)])
    if kind=='path':
        par=np.arange(n-1);u=np.arange(0,n-2,2);v=u+2;g=np.full(len(u),.5)
    B=np.zeros((n,n));B[par,ch]=J;B[ch,par]=J
    A=B.copy();A[u,v]+=g;A[v,u]+=g
    return B,A,u,v,g

def run(B,A,u,v,g,I,b,times):
    n=len(b);m=len(u)
    def calc(y):
        a=y[:n];th=y[n:n+m].real;p=y[n+m:].real
        w=g*np.exp(1j*th);z=a[u].conj()*w*a[v]
        f=B@a;np.add.at(f,u,w*a[v]);np.add.at(f,v,w.conj()*a[u]);j=2*z.imag
        return a,th,p,f,j
    def fun(t,y):
        a,th,p,f,j=calc(y);return np.r_[1j*f,p/I,-j]
    y0=np.r_[b,np.zeros(2*m)].astype(complex)
    s=solve_ivp(fun,(0,times[-1]),y0,t_eval=times,rtol=2e-12,atol=2e-14,method='DOP853');assert s.success
    a,th,p,f,j=calc(y0);H0=-np.vdot(a,f).real
    N0=np.vdot(a,a).real;drift=0;ndrift=0;K=[];P=[]
    for y in s.y.T:
        a,th,p,f,j=calc(y);k=np.sum(p*p/(2*I));K.append(k);P.append(p.copy())
        drift=max(drift,abs(k-np.vdot(a,f).real-H0));ndrift=max(ndrift,abs(np.vdot(a,a).real-N0))
    assert drift<2e-9 and ndrift<2e-9
    return np.array(K),np.array(P),drift,ndrift,s.y[:n]

maxH=maxN=maxerr=maxdark=0.;count=0
for L in (2,3,4):
 for kind in ('sibling','random','power','path'):
    B,A,u,v,g=graph(L,kind);n=len(A);lam,V=eigh(A);r=abs(V[:,-1])
    C=np.zeros((len(u),n));C[np.arange(len(u)),u]=r[v];C[np.arange(len(u)),v]=-r[u]
    groups=np.split(np.arange(n),np.where(np.diff(lam)>1e-9)[0]+1);dark=[]
    for ind in groups:
        U=V[:,ind];_,s,W=np.linalg.svd(C@U,full_matrices=True);rank=np.sum(s>1e-10)
        dark.extend((U@W[rank:].T).T)
    D=np.array(dark).T;assert D.shape[1]>=1
    b=D@rng.normal(size=D.shape[1]);b/=np.linalg.norm(b)
    if kind=='sibling':assert D.shape[1]>=L+1
    for I0 in (.3,2.):
        I=I0*np.exp(rng.uniform(-.4,.4,len(u)))
        t=np.linspace(0,12,121);K,P,h,nd,a=run(B,A,u,v,g,I,b,t);count+=1
        frozen=V@(np.exp(1j*lam[:,None]*t)*(V.T@b)[:,None]);de=np.max(abs(a-frozen));maxdark=max(maxdark,np.max(K),de);assert np.max(K)<1e-17 and de<1e-8
        maxH=max(maxH,h);maxN=max(maxN,nd)
        z=rng.normal(size=n);z/=np.linalg.norm(z);Ab=A@z;w=g*(z[u]*Ab[v]-Ab[u]*z[v]);pred=np.sum(w*w/(2*I));assert pred>1e-12
        t=np.array([0.,.005,.01,.02,.04,.08, .16,.32,.64,1.28,2.56,5.12]);K,P,h,nd,a=run(B,A,u,v,g,I,z,t);count+=1
        pe=np.linalg.norm(P[1]/t[1]**2+w)/np.linalg.norm(w);ke=abs(K[1]/t[1]**4/pred-1);maxerr=max(maxerr,pe,ke);assert pe<.001 and ke<.001
        maxH=max(maxH,h);maxN=max(maxN,nd)
        print(L,kind,'dark',D.shape[1],'I',I0,'pred',pred,'relerr',pe,ke,'peakK',K.max(), 'darkK',maxdark)
print('runs',count,'maxH',maxH,'maxN',maxN,'maxerr',maxerr,'maxdark',maxdark)
~~~

RESUME HERE: exact nonlinear dark-sector persistence and generic native action leakage established, not a universal arithmetic discovery. Next distinct test: introduce physically independent symmetry-breaking bond perturbations and derive leakage scaling through spectral-projector mixing; compare prepared dark states against generic controls with matched bond inventory and assess whether stable observables persist without selected preparation. No routine notification.
