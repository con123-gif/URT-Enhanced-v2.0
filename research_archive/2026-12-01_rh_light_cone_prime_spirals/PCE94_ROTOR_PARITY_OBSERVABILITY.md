# PCE94 — wave-visible inertia protection and singular symmetry breaking at a rotor crossing

2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite model; P1/G1 OPEN. Manager audit requested, no notification requested. M98/M97 BOARD tail and CONE_ENERGY.md PCE-HESSIAN read; PCE93 commit 6a0809f1b8b8770dfab198075a50a89775a25b51 and full report fetched. Follow manager's explicit rotor handoff rather than repeat gauge vortex calculations. AGENTS, continuity, state 91e1c96f, log 4fccb595, protocol ca67d897 inspected (large Cathedral records only excerpts); latest unrelated CI summary de373625 at 20:32 UTC ee73420 PASS does not verify this result. Historical reconciliation and full auxiliary records not exhaustive. No old gates, schedules or workflows changed. No prime, zeta, or golden inputs.

## Model and exact selection rule
Use the earlier wave-rotor Hamiltonian with negative real hopping at its constrained Perron ground state, norm n, tree edges real, chord phases dynamical. For e leaf pairs joined to one central vertex, pair i has two identical spokes J_i>0 and a chord g_i>0 with independent inertia I_i>0. Same PCE-HESSIAN dimensionless units J0 and hbar/J0; angular frequencies in J0/hbar. The ground amplitude r is the positive normalized Perron vector of weighted adjacency A with eigenvalue Lambda; the wave Hessian M=Lambda Id-A on r-perp. With q=sqrt(2) Im delta a and p=-sqrt(2) Re delta a, reduced energy is (p^T M p+q^T M q+2q^T C theta+theta^T D theta+sum P_i²/I_i)/2, where chord columns C have entries -sqrt(2)g_i r_v and +sqrt(2)g_i r_u, D_ii=2g_i r_u r_v. This is positive definite after removal of the fixed-norm/global-phase pair (tree phase form from PCE-HESSIAN). In mass-normalized coordinates y=T^(-1/2)(q,theta), T=diag(M,I_i^(-1)), the acceleration is -L y with L=T^(1/2) K T^(1/2), K=[[M,C],[C^T,D]]. Positive quadratic energy is conserved.

The independently calibrated pair-exchange symmetry implies r_u=r_v and C lives entirely in the odd wave subspace. Even wave adjacency B is the (e+1)-square arrowhead with B_00=0, B_ii=g_i, B_0i=B_i0=sqrt(2)J_i. Its Perron eigenvalue is Lambda. The e remaining even eigenvalues b_j give exact positive frequencies Omega_j=Lambda-b_j independent of ALL rotor inertias, even if varied independently. Indeed M preserves parity and C^T vanishes on the entire even subspace; L there is M². The odd pair wave has eigenvalue -g_i for A and m_i=Lambda+g_i for M. Its two-by-two squared-frequency block with rotor i is [[m_i², sqrt(m_i)c_i/sqrt(I_i)], [sqrt(m_i)c_i/sqrt(I_i),D_i/I_i]], where c_i²=4g_i² r_u², D_i=2g_i r_u² (sign of c_i immaterial). The normal modes have exactly zero rotor loading-port residue in the even sector but are not globally invisible: an even wave-phase force/readout along its normalized eigenvector has susceptibility Omega_j/(Omega_j²-omega²) in q coordinates (unit force conjugate to q); it has a nonzero pole residue. In the mass-normalized wave coordinate the corresponding susceptibility is 1/(Omega_j²-omega²). At an exact degeneracy, spectral projectors, not arbitrary individual eigensolver vectors, define these weights. This resolves the manager's observable ratio question: inertia protection is possible when measuring a DIFFERENT physical port, fully compatible with PCE85 local-port rigidity.

Protection does not imply material-independent ratios. For identical pairs J,g, Lambda=(g+sqrt(g²+8eJ²))/2 and the even frequencies are Lambda-g (multiplicity e-1) and 2Lambda-g. Their ratio varies continuously with g/J, approaches 2 as g/J->0, and diverges as g/J->infinity. These are geometry/material inputs, not emergent universal arithmetic numbers.

## Singular perturbation at an accessible crossing
Break just the first pair's symmetry by multiplying its two spokes by 1+epsilon and 1-epsilon; keep the independently specified chord strengths fixed and recompute the true constrained ground state. The transformation exchanging the two leaves and reversing their rotor coordinate conjugates the entire linearized system at epsilon to that at -epsilon. Therefore a simple isolated even eigenfrequency is an analytic even function of epsilon near zero, with shift O(epsilon²). Its rotor amplitude is O(epsilon) and inertia sensitivity O(epsilon²) (isolated eigenvectors analytic up to sign, odd loading projection vanishes at zero). Exact local HF identity for a simple eigenvalue: d log(lambda_j)/d log(I_i)=-|v_j,rotor_i|², lambda_j=omega_j², from dL=-(E_i L+L E_i)/2. A single rotor perturbation gives a calibrated residue/slope prediction, not an assumption of damping.

An independently tunable crossing occurs when an even squared frequency l=Omega_j² coincides with one odd-block eigenvalue: I_i=(D_i-m_i c_i²/(m_i²-l))/l, provided positive finite and m_i² != l. At an isolated two-mode crossing with a nonzero off-diagonal first derivative kappa in the degenerate subspace, exchange symmetry makes both diagonal derivatives vanish. Degenerate symmetric perturbation theory then gives l±=l±|kappa epsilon|+O(epsilon²), so frequency splitting is |kappa epsilon|/Omega_j+O(epsilon²), and the two limiting hybrid eigenvectors are equal-weight combinations of the protected wave and rotor-coupled mode. Local inertia response remains finite as epsilon->0 along this tuned crossing. Thus the protected mode can be wave-visible but lose protection under arbitrarily small symmetry breaking near a crossing; limits of frequency resolution, symmetry breaking and detuning matter. This is conditional on an isolated crossing with kappa nonzero, not a generic theorem that every crossing hybridizes. The numerical example tests kappa nonzero via gap scaling, not an analytic formula for kappa.

## Executed local certificate (container Python/NumPy/SciPy)
Eight material configurations (identical, unequal, power-law J_i=i^(-1/2), g_i=i^(-.8), five seeded random), four independent inertia configurations each. 32 protected eigensystems, then five asymmetry configurations with two common-inertia derivative eigensystems each, two exact reference/crossing eigensystems, four small symmetry-breaking crossing eigensystems and nine additional local-inertia eigensystems. All programmed assertions passed, code below. Matching spectral subspace wave weights sum to one within 1e-10. Maximum protected frequency discrepancy 7.993606e-15; maximum rotor weight among matched numerical eigenspaces 1.512852e-26 (none encountered accidental odd-sector degeneracy in those 32 controls). Ratios of largest to smallest even frequency across eight materials: 2.22601787,2.24347840,2.44900422,2.43918719,2.45955361,2.40379228,2.49717671,2.31309748.

Unequal J=(.7,1,1.4),g=(.3,.5,.8),I=(.4,.8,1.3), middle even branch: at eps=.002,.004,.008,.016 frequency shifts 5.37604e-7,2.15042e-6,8.60166e-6,3.44065e-5; rotor participation 1.99171e-8,7.96682e-8,3.18668e-7,1.27459e-6. Common-inertia derivative agrees in absolute error <1e-8 as asserted. For crossing of highest even frequency Omega=5.30672476365, I_1=.00495711082156827, l=28.16132772, numerical splitting divided by eps=.21099949,.21100535,.21102879,.21112251 at eps=.0005,.001,.002,.004. Wave weights at smallest eps .49790890,.50209108; total rotor weights .43151084,.42780740. Largest local derivative discrepancy 5.84103e-9. Numerical scaling evidence only; perturbation coefficients beyond leading structure not proved. Tuning I to the crossing is a deliberate control, not a fitted physical constant or a spontaneous dynamical selection. No trajectory, damping, experimental noise, nonlinear stability or physical device calibration tested.

Physical test: drive a pair-even wave coordinate and measure phase response, independently change one rotor inertia and monitor lines; measure the rotor loading-port response separately. Calibrate two unequal spokes and vary asymmetry, detune the rotor through the computed crossing. Compare quadratic off-resonant inertia sensitivity to linear avoided-crossing splitting and finite local participation. A finite linewidth can hide the small split, so a null observation at inadequate resolution is not a falsification. This is conventional symmetry selection and avoided-crossing physics, not literature novelty, RH-specific law, nor decisive rejection of the broad hypothesis. Manager audit and current CI pending.

Exact executed reproduction (initial script followed by appended local derivative block, reran full script):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq

def model(J,g,I,eps=0.):
    J=np.array(J);g=np.array(g);I=np.broadcast_to(I,len(J));e=len(J);n=2*e+1
    u=1+2*np.arange(e);v=u+1
    A=np.zeros((n,n));A[0,u]=A[u,0]=J;A[0,v]=A[v,0]=J;A[0,u[0]]*=1+eps;A[u[0],0]=A[0,u[0]];A[0,v[0]]*=1-eps;A[v[0],0]=A[0,v[0]];A[u,v]=A[v,u]=g
    vals,Q=eigh(A);r=Q[:,-1]*np.sqrt(n);r*=np.sign(r[0]);Q=Q[:,:-1];m=vals[-1]-vals[:-1]
    C=np.zeros((n,e));C[u,np.arange(e)]=-np.sqrt(2)*g*r[v];C[v,np.arange(e)]=np.sqrt(2)*g*r[u]
    c=Q.T@C;D=2*g*r[u]*r[v]
    L=np.block([[np.diag(m*m),np.sqrt(m)[:,None]*c/np.sqrt(I)],[c.T*np.sqrt(m)/np.sqrt(I)[:,None],np.diag(D/I)]])
    lam,Z=eigh(L);assert lam[0]>0
    V=np.vstack((Q@Z[:n-1],Z[n-1:]));rho=np.sum(V[n:]**2,axis=0)
    return lam,V,rho

def even_modes(J,g):
    e=len(J);B=np.diag(np.r_[0.,g]);B[0,1:]=B[1:,0]=np.sqrt(2)*np.array(J);ev,U=eigh(B);f=ev[-1]-ev[:-1];W=np.zeros((2*e+1,e));W[0]=U[0,:-1];W[1::2]=W[2::2]=U[1:,:-1]/np.sqrt(2);return f,W

def track(lam,V,W):
    w=abs(W.T@V[:len(W)])**2;idx=np.argmax(w,axis=1);return np.sqrt(lam[idx]),w[np.arange(len(idx)),idx],idx

rng=np.random.default_rng(941205);maxf=maxrho=maxslope=0.;ratios=[]
for J,g in [(np.ones(3),np.full(3,.5)),([.7,1,1.4],[.3,.5,.8]),(np.arange(1,5.)**-.5,np.arange(1,5.)**-.8)]+[(rng.uniform(.5,1.5,4),rng.uniform(.2,.9,4)) for _ in range(5)]:
    f,W=even_modes(J,g);e=len(J)
    for I in [.05,1.,20.,rng.uniform(.1,5,e)]:
        lam,V,rho=model(J,g,I);w=abs(W.T@V[:len(W)])**2
        for j,fj in enumerate(f):
            mask=abs(lam-fj**2)<1e-9*max(1,fj**2);assert abs(w[j,mask].sum()-1)<1e-10
            maxf=max(maxf,min(abs(np.sqrt(lam)-fj)));maxrho=max(maxrho,np.max(rho[mask]))
    ratios.append(f[0]/f[-1])
print('protected max frequency discrepancy',maxf,'max rotor weight of matching numerical eigenspaces',maxrho,'ratios',ratios)
J=np.array([.7,1,1.4]);g=np.array([.3,.5,.8]);f,W=even_modes(J,g);I=np.array([.4,.8,1.3]);target=1
for ep in [0,.002,.004,.008,.016]:
    la,V,rho=model(J,g,I,ep);ff,ov,idx=track(la,V,W);j=idx[target];h=1e-5
    lp,*_=model(J,g,I*np.exp(h),ep);lm,*_=model(J,g,I*np.exp(-h),ep);s=(np.log(lp[j])-np.log(lm[j]))/(2*h)
    assert abs(s+rho[j])<1e-8
    print('perturb',ep,'shift',ff[target]-f[target],'rot',rho[j],'overlap',ov[target],'slope',s)
la,V,rho=model(J,g,I)
A=np.diag(np.r_[0.,g]);A[0,1:]=A[1:,0]=np.sqrt(2)*J;E,U=eigh(A);Lambda=E[-1];rpair=U[1:,-1]**2*(2*len(J)+1)/2
for t,ft in enumerate(f):
    m=Lambda+g[0];D=2*g[0]*rpair[0];c2=4*g[0]**2*rpair[0];lc=ft*ft;Ic=(D-m*c2/(m*m-lc))/lc
    if Ic>0 and np.isfinite(Ic):break
else:raise RuntimeError('no crossing')
I[0]=Ic;la,V,rho=model(J,g,I);idx=np.argsort(abs(la-lc))[:2];assert max(abs(la[idx]-lc))<1e-9
print('crossing',t,ft,Ic,la[idx])
for ep in [.0005,.001,.002,.004]:
    la,V,rho=model(J,g,I,ep);idx=np.argsort(abs(la-lc))[:2];idx.sort();w=abs(W[:,t]@V[:len(W),idx])**2;gap=np.diff(np.sqrt(la[idx]))[0];print('cross perturb',ep,'gap',gap,'gap/eps',gap/ep,'wave weights',w,'rotor',rho[idx]);assert min(w)>.3 and max(w)<.7
for ep in [.0005,.002,.004]:
    la,V,rho=model(J,g,I,ep);idx=np.argsort(abs(la-lc))[:2];h=1e-7
    Ip=I.copy();Im=I.copy();Ip[0]*=np.exp(h);Im[0]*=np.exp(-h)
    lp,*_=model(J,g,Ip,ep);lm,*_=model(J,g,Im,ep)
    s=(np.log(lp[idx])-np.log(lm[idx]))/(2*h);err=max(abs(s+V[len(W),idx]**2));assert err<1e-6
    print('local derivative',ep,s,'err',err)
~~~

RESUME HERE: manager may audit parity block, conjugate-force response and isolated crossing hypothesis. No further generic inertia sweeps. Next investigate finite resolution and outgoing signed energy flux of the hybrid resonance under a calibrated reciprocal continuum load, testing whether the two response channels resolve the singular limit. Keep material choices independent and avoid imposing a logarithmic ladder.
