# SC155b — independent mechanical coordinates and generic obstruction to compact self-tuning
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped theorem); P1/G1 OPEN. Manager handoff, independent audit pending.

Continuity: AGENTS, root state 91e1c96f, log opening 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD b9bce383 (M157), obligations 64e14b04, computation b5cf0ec0, interactions 63cdcb79. Root CI ca4f077d PASS at 3ad8cb5 unrelated to this test. SC154 aa63a4e739758e25dd7aff5e4cd733baf21cc9ed read in full. Attempted new SC155 path; GitHub returned 422 because concurrent SC155 already existed; read it (blob b856eab70963a187dc8dd3f087dd6155dc8fca86). It uses ONE shared mechanical coordinate and proves the extreme-frequency lemma. Do not count that lemma twice: this note independently derives it and extends it to TWO independent mechanical coordinates and the resulting measure-zero material-offset constraint. Preserve existing SC155 unchanged. Recovered conversation summaries: 30 Nov 17:50 prime resonator model put log(p) and p^(-1/2) in at input; 4 Dec 08:31 mobile resonators had arbitrary-position ground states. Historical raw receipts/full transcripts and exhaustive auxiliary search incomplete. No old project, board, gate, workflow, registry or schedule edits.

## Exact result
SC154 chain j in Z with real hopping J>0 and side amplitudes a,b at chain sites 0,L (L>=2), real nonzero side couplings g_j. Independent mechanical displacements q_j, momenta p_j, masses M_j>0, frequencies Omega_j>0 and real lambda_j!=0. H=z*H_lin z + sum_j [lambda_j q_j |a_j|^2 + p_j^2/(2M_j)+M_j Omega_j^2 q_j^2/2], H_lin includes bare side offsets epsilon_j. Equations i hbar dot z=partial H/partial z*, dot q=p/M, dot p=-M Omega^2 q-lambda |a|^2. Hamiltonian and optical action N=sum |z|^2 conserved by Hamilton equations and U(1). J,epsilon,g energy; q length; lambda energy/length for dimensionless action; Omega inverse time. At fixed finite N completing the spring square bounds H below. No external adjustment or arithmetic input.

Any nonzero optical motion with both exterior half-lines identically zero on a time interval must have endpoints 0,L zero by exterior neighbor equations. Interior is free finite Dirichlet evolution c_l=sum_m A_m sin(k_m l) exp(-i E_m t/hbar), k_m=m pi/L, E_m=2J cos(k_m). Endpoint equations force a=-J c_1/g_1 and b=-J c_(L-1)/g_2. Side equation i hbar dot a=(epsilon_1+lambda_1 q_1)a implies constant |a|. If two or more A_m are nonzero, the unique extreme frequency difference in |a|^2 has nonzero coefficient because all endpoint sine factors are nonzero; linear independence of exponentials on an interval contradicts constant modulus. Thus a single m survives, both side amplitudes nonzero, q_j static and p_j=0. This independently reproduces the shared-coordinate SC155 rigidity argument. New two-coordinate constraint: mechanical equilibrium and side equations force
q_j=-lambda_j |a_j|^2/(M_j Omega_j^2),
R_j(m)=(epsilon_j-E_m) M_j Omega_j^2 g_j^2/(lambda_j^2 J^2 sin^2(k_m))=|A_m|^2.
Conversely any m with R_1=R_2=R>0 gives exact compact motion (extend Dirichlet sine and endpoint side amplitudes by zero). Its action is N_B=R [L/2+J^2 sin^2(k_m)(g_1^-2+g_2^-2)]. For fixed material coefficients the admissible pair (epsilon_1,epsilon_2) lies in a finite union of rays, a Lebesgue-null set. With available action N require N_B<=N (equality for wholly compact state). This is stronger than shared-coordinate feasibility on a finite detuning interval: independent reciprocal tuning is still generically insufficient for exact compact storage. Does not exclude approximate capture, evanescent noncompact localized states, time-dependent tails, outside-band modes or asymptotic phenomena without a compact limit. Zero optical field excepted. No prime-specific mode; arbitrary L including composites; cosine energies. Falsifiable bench test: independently calibrate bare offsets, mechanical stiffness and reciprocal coefficients; vary one offset off the predicted rays and measure optical escape and mechanical shifts. Exact compact nonzero storage requires equal inferred R_j and static q_j, even with autonomous dynamics. No laboratory or arithmetic identification.

## Executed local Python experiment
Five coupling ratios golden phi, sqrt2, power 2^.75, equal, random seed155; g_1²+g_2²=1. hbar=J=M=1, L=11,m=4, lambda=.8, Omega=1.1. Positive control deliberately prepared stationary with correct offsets, and same preparation with second side phase shifted. Generic side-only launches have independently chosen offsets (.8,1.2), zero initial mechanical coordinates, phases 0,pi,random. Equal action and energy within each generic phase triplet; not energy matched to stationary controls. Code checks all ten geometric modes for feasible compact state. Two numerical resolutions, 50 completed trajectories through t=60, 121 samples. All final assertions passed. Initial diagnostic broadcasting bug corrected eps[:,None,None]; reran all, no thresholds relaxed. Fine maximum absolute H drift 8.62729888e-11, action drift 4.69709827e-11, joint inter-resolution trace discrepancy 5.30676514e-9. All exact positive controls retained action 1 to tolerance. Generic final local action at phases 0,pi,random:
gold .08034767,.04535728,.05607154
sqrt2 .08621949,.03928609,.05393415
power .07612766,.04815441,.03929990
equal .08903077,.04390513,.06909382
random .09087329,.04247625,.05866174
Minimum sampled two-offset distance to any common geometric frequency across generic launches respectively .16395938,.19489986,.14772280,.13818514,.16827417. Minimum R mismatch across all m respectively .20353655,.17789249,.17239147,.38594167,.43919437. Phase-perturbed positive control final local actions .87206151,.58089632,.50786195,.71668519,.59891861; phases differ, no golden advantage inferred. Analytic theorem, not finite residence, supplies obstruction. No generated log spectrum; no postselected prime diagnostic.

Exact replay executed locally with OPENBLAS_NUM_THREADS=1:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import diags
rng=np.random.default_rng(155)
phi=(1+np.sqrt(5))/2
L=11; m=4; k=np.pi*m/L; E=2*np.cos(k); lam=.8; Om=1.1
profiles=[('gold',phi),('sqrt2',np.sqrt(2)),('power',2**.75),('equal',1.),('random',rng.uniform(.65,1.9))]
# units hbar=J=M=1; mechanical stiffness Om**2

def run(r, mode, phase, tol, ext):
    g=np.array([1,r])/np.sqrt(1+r*r); i=ext; j=i+L; n=j+ext+1
    B=np.zeros(n+2,complex); B[i+1:j]=np.sin(k*np.arange(1,L)); B[-2:]=-np.array([np.sin(k),np.sin(k*(L-1))])/g; B/=np.linalg.norm(B)
    # independent generic offsets; positive control prepared from exact stationary equation
    qb=-lam*abs(B[-2:])**2/Om**2
    eps=E-lam*qb if mode in ('fixed','perturb') else np.array([.8,1.2])
    if mode=='fixed': a=B.copy(); q=qb.copy()
    elif mode=='perturb': a=B.copy(); a[-1]*=np.exp(1j*phase); q=qb.copy()
    else:
        a=np.zeros(n+2,complex); a[-2:]=B[-2:]/np.linalg.norm(B[-2:]); a[-1]*=np.exp(1j*phase); q=np.zeros(2)
    y0=np.r_[a,q,np.zeros(2)]
    def rhs(t,y):
        z=y[:n+2]; q=y[-4:-2].real; p=y[-2:].real
        h=np.zeros_like(z); h[1:n]=z[:n-1]; h[:n-1]+=z[1:n]; h[[i,j]]+=g*z[-2:]; h[-2:]=g*z[[i,j]]+(eps+lam*q)*z[-2:]
        return np.r_[-1j*h,p,-Om**2*q-lam*abs(z[-2:])**2]
    def energy(y):
        z=y[:n+2];q=y[-4:-2].real;p=y[-2:].real
        return 2*np.real(np.vdot(z[:n-1],z[1:n])+np.vdot(z[[i,j]],g*z[-2:]))+np.dot(eps+lam*q,abs(z[-2:])**2)+.5*np.sum(p*p+Om**2*q*q)
    def allowed():
        es=2*np.cos(np.pi*np.arange(1,L)/L); ks=np.pi*np.arange(1,L)/L
        A=(eps[None,:]-es[:,None])*g[None,:]**2*Om**2/(lam**2*np.sin(ks[:,None])**2)
        # A entries are independent predictions for |interior amplitude|^2
        S=L/2+np.sin(ks)**2*np.sum(1/g**2)
        valid=(abs(A[:,0]-A[:,1])<1e-12)&(A[:,0]>0)&(A[:,0]*S<=1+1e-12)
        return es[valid], A[valid,0]*S[valid], np.min(abs(A[:,0]-A[:,1]))
    vals, Ns, mismatch=allowed()
    if mode in ('fixed','perturb'): assert np.any(abs(vals-E)<1e-12) and np.any(abs(Ns-1)<1e-12)
    else: assert len(vals)==0
    t=np.linspace(0,60,121); sol=solve_ivp(rhs,[0,60],y0,t_eval=t,rtol=tol,atol=tol/100,method='DOP853',max_step=.35); assert sol.success
    z=sol.y[:n+2]; q=sol.y[-4:-2].real
    norm=np.sum(abs(z)**2,axis=0); en=np.array([energy(y) for y in sol.y.T]); local=np.sum(abs(z[i:j+1])**2,axis=0)+np.sum(abs(z[-2:])**2,axis=0); proj=abs(B.conj()@z)**2
    gap=np.min(np.max(abs(eps[:,None,None]+lam*q[:,None,:]-2*np.cos(np.pi*np.arange(1,L)/L)[None,:,None]),axis=0),axis=0)
    drift=max(abs(en-en[0])); nd=max(abs(norm-1)); assert drift<2e-8 and nd<2e-8
    if mode=='fixed': assert max(abs(proj-1))<2e-8 and max(abs(q-qb[:,None]).ravel())<2e-8
    return np.array([drift,nd,local[-1],proj[-1],gap[-1],min(gap),mismatch]),np.stack([local,proj,gap])
rows=[]; worst=np.zeros(3)
for name,r in profiles:
    phases=[rng.uniform(0,2*np.pi),0.,np.pi]
    for mode,phase in [('fixed',0.),('perturb',phases[0]),('generic',phases[1]),('generic',phases[2]),('generic',phases[0])]:
        a,x=run(r,mode,phase,2e-9,100); b,y=run(r,mode,phase,2e-11,140)
        diff=np.max(abs(x-y)); assert diff<3e-7
        worst=np.maximum(worst,[b[0],b[1],diff]); rows.append(b)
        print(name,mode,round(phase,6),np.array2string(b,precision=9), 'ref',diff)
print('runs',2*len(rows),'worst',worst)
~~~

Limitations: prescribed geometry/material coefficients, selected positive control and unmatched material offsets, one seed, finite time/space, joint refinement rather than rigorous error bound, no outgoing flux sampled (local action only), no independent audit/CI/lab. No fundamental discovery. RESUME HERE: manager audit two-coordinate ray constraint, avoid counting shared lemma twice; next genuinely distinct noncompact broadband conversion with calibrated couplings and outgoing flux, not more compact-cavity sweeps. No schedule changes. No notification.