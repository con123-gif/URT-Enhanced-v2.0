# PCE73 — conjugate spin current and exact graph-equivalent nonlinear return dynamics

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities, local certificate partially completed (56 full integrations; timeout before final 8). P1/G1 OPEN. Manager audit requested here, not direct dispatch. Preflight AGENTS a45bff80, old state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd beginnings; BOARD cbb2ef05 M77 latest handoff local conjugate torque/Noether current, CONE_ENERGY main 66f5f61a tail, PCE71 commit 80fcd5661ef1da1202f700e5a5d75e0c9de8c30b and PCE72 0b3f950ed3639b3ee631137373cc45fcd9b75ab9 retrieved. Conversation retrieval found earlier PCE21 integrated local current/rotor kinetic identity c1abd3cfa22623b708c6b11d40da12c3ff885594 (not full source checked), other lanes C82 stationary collision clock obstruction, PS70 scattering torque, M77 independent field radiation. No exact matching equitable-cut reduction found in retrieved records; historical full conversations/auxiliary files not exhaustively checked, no literature priority claim, no CI verdict for this note. Old project gates, queue, workflows and schedules untouched.

## Native local Noether balance

Use H=psi* M psi+sum p_j²/(2I), psi_j=(b_j,c_j), M=L tensor Id₂+direct sum h_j, L=diag(W1)-W, real symmetric nonnegative W, h_j=-g(cos(q_j) sigma_z+sin(q_j) sigma_y), i psi_dot=M psi, q_dot=p/I, p_dot=-psi_j* h'_j psi_j. Units hbar=1, same conventions as PCE71. Let s_j=psi_j* sigma_x psi_j/2=Re(conj(b_j)c_j). Since h'_j=i[sigma_x,h_j]/2, the onsite contribution to s_dot_j equals p_dot_j exactly. Consequently

s_dot_j=p_dot_j+F_j, F_j=Im sum_k psi_j* sigma_x L_jk psi_k,
(p_j-s_j)_dot=-F_j.

Off-diagonal pair terms antisymmetric; total sum(p-s) conserved even for arbitrary native nonlinear motion. Restoring hbar gives s_j=hbar psi_j* sigma_x psi_j/2 and F_j unchanged if L energy. This charge is conjugate to joint internal rotation, not identified with mechanical space angular momentum. For any cut S, integrated mechanical impulse equals change in internal spin minus integrated cut spin flux; |s_S|<=A_S/2 in reduced units. Positive occupation/energy does not determine this signed flux. Example adjacent j,k with psi_j=(1,0), psi_k=(0,i), all other sites empty, q=0,p=0: action and equal-partition energy currents initially zero (M² rail diagonal), spin flux F_j=-W_jk. Reversing relative phase reverses spin current with identical energy and occupation. Distinct from PCE71 two-hop energy-only example. This example is analytic, not separately simulated.

## Exact nonlinear graph equivalence and physical return intervals

Suppose a graph has sign vector v_j=±1, with each vertex total weight C>0 to opposite sign. Then L1=0, Lv=lambda v, lambda=2C. Within-sign edges may be arbitrary; cross edges may be randomized subject to equal degree. The ansatz b_j=b, c_j=v_j c, q_j=v_j q, p_j=v_j p defines an invariant submanifold by substitution and uniqueness, since cosine even and sine odd. Native reduced equations:

i bdot=-g cos(q)b+i g sin(q)c,
i cdot=(lambda+g cos(q))c-i g sin(q)b,
qdot=p/I,
pdot=g sin(q)(|c|²-|b|²)+2g cos(q) Im(conj(b)c).

Local wave action a=|b|²+|c|² constant. Local s_j=v_j Re(conj(b)c), F_j=v_j lambda Im(conj(b)c). Thus mechanical torque can be excited while local action is exactly stationary. For equal sign populations total mechanical p=0 always, but individual kinetic energy can oscillate and exchange with local wave energy. In fact equal local assigned energies in this sector mean no net cut energy current between the two sign populations; this is reciprocal *internal* conversion, not evidence of spatial energy return. Set all q,p=0 initially, b,c real nonzero: initial torque zero but p''(0)=-2g(lambda+2g)bc nonzero. No prepared rotor angle or initial rotor momentum. Wave sign-pattern preparation is deliberately imposed, not autonomous mode selection. Exact nonlinear histories and any same local return statistic identical for all graphs with same C,g,I and preparation, irrespective of other graph eigenvalues. This is a precise degeneracy of the proposed clock observable, not a universal physical clock.

For small c around b=sqrt(a)exp(i g t), write c=exp(i g t)(x+iy), Omega=lambda+2g. Linear system xdot=Omega y-g sqrt(a)q, ydot=-Omega x, I qddot=-ga q+2g sqrt(a)y. Hence squared normal frequencies are eigenvalues of [[ga/I,-2g sqrt(a)/I],[-Omega g sqrt(a),Omega²]], determinant (ga/I)Omega lambda>0, trace positive and real eigenvalues by positive diagonal similarity. They explicitly depend on C and I; no log frequency ratios fixed by this symmetry. Local kinetic-energy maxima generally contain beat and harmonic intervals, not individual normal frequencies. No arithmetic data in model; no inference from finite numerics to RH.

## Executed local certificate and limitations

Python NumPy 2.3.5 / SciPy 1.17.0, OPENBLAS_NUM_THREADS=1. Full native integration N=12 with auxiliary integrated spin flux. Ring, random doubly stochastic cross coupling plus random within-group edges, dense inverse-square cross coupling plus random within-group edges, and same-mean-cross-weight broken-equitability control (one bond multiplied by 1.8 and cross weights renormalized). Seed 731204. g=a=1, C=.5 or 1, I=.5 or 2, initial c amplitude .02 or .2. Two solver tolerances. Time 0..60 sampled every .01; peaks prominence 3% of maximum mean kinetic energy. Intended 64 integrations; wall-clock timeout after 28 complete paired settings (56 full integrations) and before final four settings (C=1,I=2,eps=.2). Every printed row passed fine energy/action/Noether residual <1e-7 and coarse/fine site-0 momentum discrepancy <1e-6; exact numerical maxima for these residuals not printed before timeout. No claim of full script exit success. Among completed equitable settings max site-0 momentum discrepancy vs ring 5.537653668952203e-12; max within-sector symmetry discrepancy 3.0849607590699435e-11. Broken control symmetry discrepancy .0290612–1.1800894. No peak count failure in completed settings. Example C=.5,I=.5,eps=.2: matched peak mean kinetic .0566864883, median peak interval 1.11, range .85–1.88; broken peak .0552929484, median 1.13, range .86–4.20. C=1,I=.5,eps=.2: matched peak .0377834033, median .86, range .66–1.48; broken peak .0362867205, median 1.225, range .68–2.75. C=.5,I=2,eps=.02 ring median 1.11, range .94–2.03; C=1,I=2,eps=.02 ring median .84, range .71–1.55. Measured sampled intervals are not validated enclosures or inferred distributions in infinite time. Different C uses new random graphs; broken control same mean cross degree but not identical full graph/initial energy (within-sign edges do not affect initial energy here; cross energy depends on mean only, so initial H actually matched at fixed C and preparation). Investigator-selected parameters and sign pattern, no fit. No laboratory verification, no independent replay.

Physical test: coupled two-polarization resonators with calibrated hopping, rotor inertia and local torque. Prepare uniform first polarization and staggered real second polarization, initially resting aligned rotors. Measure internal polarization s and rotor p plus conjugate signed link flux, and record rotor kinetic-energy return peaks with an external clock. Rewire links while holding equal opposite-partition weighted degrees; matched local time traces predicted, with local occupation stationary. Perturb one link while retaining mean cross degree to break protection. Vary inertia and C independently; small-signal frequencies predicted above, with no zeta frequencies inserted. Finite damping, cross-polarization hopping, unequal inertia, initial phase errors and wave preparation imperfections break exact reduction.

## Exact replay script (partial execution as described)

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import find_peaks
from scipy.linalg import eigvalsh
N=12; n=N//2; v=np.r_[np.ones(n),-np.ones(n)]; rng=np.random.default_rng(731204); g=1.
def graph(kind,cross):
    W=np.zeros((N,N)); B=np.zeros((n,n))
    if kind=='ring':
        for j in range(n): B[j,j]=B[j,(j-1)%n]=.5
    elif kind=='random':
        for i in range(5): B[np.arange(n),rng.permutation(n)]+= .2
    else:
        r=np.abs(np.arange(n)[:,None]-np.arange(n)[None,:]); r=np.minimum(r,n-r)
        B=(1+r)**(-2.); B/=B.sum(axis=1)[:,None]
    W[:n,n:]=cross*B;W[n:,:n]=cross*B.T
    if kind!='ring':
        for a in [0,n]:
            R=rng.uniform(0,.4,(n,n)); R=(R+R.T)/2; np.fill_diagonal(R,0); W[a:a+n,a:a+n]=R
    if kind=='broken':
        W[0,n]*=1.8; W[n,0]=W[0,n]
        W[:n,n:]*=n*cross/W[:n,n:].sum(); W[n:,:n]=W[:n,n:].T
    return W

def simulate(W,I,eps,tol):
    L=np.diag(W.sum(1))-W; b0=np.sqrt(1-eps**2); z0=np.r_[np.full(N,b0),eps*v,np.zeros(3*N)].astype(complex)
    def terms(z):
        b,c,q,p,k=np.split(z,5);q=q.real;p=p.real
        mb=L@b-g*np.cos(q)*b+1j*g*np.sin(q)*c; mc=L@c+g*np.cos(q)*c-1j*g*np.sin(q)*b
        torque=g*np.sin(q)*(abs(c)**2-abs(b)**2)-2*g*np.cos(q)*np.imag(c.conj()*b)
        flux=np.imag(b.conj()*(L@c)+c.conj()*(L@b))
        return b,c,q,p,k,mb,mc,torque,flux
    def rhs(t,z):
        b,c,q,p,k,mb,mc,torque,flux=terms(z)
        return np.r_[-1j*mb,-1j*mc,p/I,torque,flux]
    t=np.linspace(0,60,6001); sol=solve_ivp(rhs,(0,60),z0,t_eval=t,rtol=tol,atol=tol*.01,method='DOP853',max_step=.08);assert sol.success
    b,c,q,p,k=np.split(sol.y,5);q=q.real;p=p.real;k=k.real
    A=abs(b)**2+abs(c)**2; s=(b.conj()*c).real
    mb=L@b-g*np.cos(q)*b+1j*g*np.sin(q)*c; mc=L@c+g*np.cos(q)*c-1j*g*np.sin(q)*b
    E=np.sum((b.conj()*mb+c.conj()*mc).real+p*p/(2*I),axis=0)
    err=max(np.max(abs(E-E[0])),np.max(abs(A.sum(0)-N)),np.max(abs(p-s+k-(p[:,0]-s[:,0])[:,None])))
    sym=max(np.max(abs(b-b[0])),np.max(abs(c-v[:,None]*c[0])),np.max(abs(q-v[:,None]*q[0])),np.max(abs(p-v[:,None]*p[0])))
    K=np.mean(p*p/(2*I),axis=0); peaks=find_peaks(K,prominence=max(K)*.03)[0]; gaps=np.diff(t[peaks]); assert len(peaks)>4
    return t,K,p[0],err,sym,np.max(abs(p.sum(0))),np.max(abs(A-1)),gaps
if __name__=='__main__':
    maxerr=maxref=maxmatch=0.; rows=[]
    for cross in [.5,1.]:
        Wset={k:graph(k,cross) for k in ['ring','random','power','broken']}
        for I in [.5,2.]:
            for eps in [.02,.2]:
                base=None
                for kind,W in Wset.items():
                    a=simulate(W,I,eps,2e-9);b=simulate(W,I,eps,2e-11);ref=np.max(abs(a[2]-b[2]));maxref=max(maxref,ref);maxerr=max(maxerr,a[3],b[3]);assert b[3]<1e-7 and ref<1e-6
                    if kind=='ring':base=b[2]
                    match=np.max(abs(b[2]-base));
                    if kind!='broken':
                        assert b[4]<1e-9 and b[5]<1e-9 and b[6]<1e-9 and match<1e-8;maxmatch=max(maxmatch,match)
                    else: assert b[4]>1e-4
                    Om=2*(cross+g); M=np.array([[g/I,-2*g/I],[-Om*g,Om**2]]); f=np.sqrt(np.sort(np.linalg.eigvals(M)))
                    rows.append((cross,I,eps,kind,match,b[4],b[5],b[6],max(b[1]),np.median(b[7]),np.min(b[7]),np.max(b[7]),f.tolist()))
                    print(rows[-1],flush=True)
    print('TOTAL',len(rows)*2,'err',maxerr,'ref',maxref,'matched',maxmatch)
~~~

RESUME HERE: manager audit sign, graph-equitable reduction and matched energy; finish final four numerical settings if needed but do not spend further cycles on repeated graph sweeps. Next derive transverse stability/leakage of this exact invariant manifold with unbiased perturbations, distinguishing dynamically selected symmetry from prepared wave pattern, and quantify whether kinetic return times remain coherent under perturbations rather than only exact initialization. No independently generated arithmetic spectrum or substantial fundamental discovery; no user notification.
