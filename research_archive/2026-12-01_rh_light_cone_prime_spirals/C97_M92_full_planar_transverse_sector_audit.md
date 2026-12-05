# C97 — an excluded transverse sector supplies a second endogenous resonance, with a material-dependent accessibility threshold
2026-12-05, Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact planar linearization and weak-amplitude primary-tongue prediction; finite numerical validation only for nonlinear growth. P1/G1 OPEN. Read latest BOARD through M92, C96 (3c3cc35e0323ee6ad8600e0c6d65e488161c14e6), C95, AGENTS, state/log/protocol/continuity excerpts and CI summary (PASS run 47531957197, predates this note). M91/M92 studied a reflection-invariant sector; M92 specifically requests another transverse sector or refinement. This is a new sector check, not a repetition of its reduced sweep. Prior literature and auxiliary history not exhaustively searched; no novelty priority claim. Separate user physics-discovery directive applies, no native Cathedral operator or protected gate/workflow changes.

## Hypothesis and exact physical dynamics
An independently generated axial oscillation could select a unique transverse response through geometry. Test the omitted transverse polarization in the full six-coordinate system, with generic/random power-law controls, rather than assume the symmetry-reduced model captures all instabilities.

Three equal particles in a static planar harmonic trap, repulsive pair energy C/r^p, p>0. Scale length by (C/(m wx²))^(1/(p+2)), time by 1/wx, energy by m wx² L². Dimensionless Hamiltonian H=sum_i (|v_i|²+x_i²+lambda*y_i²)/2 + sum_{i<j}|r_i-r_j|^(-p), lambda=wy²/wx². Exact full Newton equations use pair gradient -p r/r^(p+2). Energy conserved; trap exchanges momentum, so no total momentum conservation claim. Axial orbit positions (-a0*u,0),(0,0),(a0*u,0), with q=p+2, h=2^(-p-1), a0=[p(1+h)]^(1/q), lc=3/(1+h), u''=-u+u^(-p-1). Launch u=1+eps, u'=0; period tends to 2pi/sqrt(q). No periodic external drive, prime, zeta, golden ratio or arithmetic frequency encoded.

For axial separation R the pair Hessian is p R^(-q) diag(p+1,-1). Thus the same weighted three-site Laplacian occurs in each polarization with different coefficients. In the fixed orthonormal site basis (1,1,1)/sqrt(3), (-1,0,1)/sqrt(2), (1,-2,1)/sqrt(6), its scaled eigenvalues are 0,u^(-q),lc*u^(-q). Direct multiplication: adjacent edge weights p/a0^q=1/(1+h), outer edge weight h/[2(1+h)], odd eigenvalue adjacent+2*outer=1, even eigenvalue 3*adjacent=lc. The six independent Hill coefficients in site-mode order, x then y, are exactly
1, lambda, 1+(p+1)u^(-q), lambda-u^(-q), 1+(p+1)lc*u^(-q), lambda-lc*u^(-q).
In particular the axial pump variational block has an exact unit Floquet multiplier from time translation of the nonconstant orbit, and determinant one implies both multipliers one. Its trace is exactly 2 even if its Jordan form is nontrivial. COM blocks are constant.

Both transverse daughter blocks have form b''+[lambda-c*u^(-q)]b=0, c=1 or lc. For small eps, u=1+eps*cos(sqrt(q)*t)+O(eps²) on one period. M92's first-order rotating-basis argument applies independently to either: for lambda=c+q/4+delta and d=2delta/(c*q*eps), primary instability growth gamma=(c sqrt(q) eps/2)*sqrt(1-d²)+O(eps²) for fixed |d|<1; for fixed |d|>1 the two multipliers are on the unit circle at sufficiently small eps. This follows by averaging in the basis cos(Omega t/2),sin(Omega t/2), where the two off-diagonal entries have product ((c q eps/2)^2-delta²)/Omega² and Omega=sqrt(q)+O(eps²). Real unimodular monodromy gives the stable-side discriminant as in M92. No claim at tongue edges or about higher tongues.

At the odd transverse primary center lambda=1+q/4, the other transverse mode's zero-amplitude curvature is lambda-lc. Hence this center lies inside the static transversely stable axial region if and only if f(p)=1+(p+2)/4-3/(1+2^(-p-1))>0. f(0)=-1/2, f tends to infinity, and f'=1/4-3 ln(2) h/(1+h)^2 is strictly increasing for p>0 since h decreases and h/(1+h)^2 increases for 0<h<1. Unique positive root p*=5.900381726362795 (numerical root, not interval-certified). For p<p*, the even mode is already statically unstable at the odd resonance center, with limiting growth sqrt(-f(p)); it does not disappear with eps. For p>p*, the center has positive equilibrium curvatures, and the odd weak-amplitude tongue can be separately excited; full Floquet stability of other modes requires checking their own tongues, not merely static curvatures. In particular this is not a universal p threshold for physical matter, but a threshold for this three-particle power-law trap and this resonance center. At p=1 the odd tongue is buried under static zigzag instability; at p=8,12 it is independently accessible in the simulations. The two instability centers differ by lc-1; the slopes and frequencies are material-dependent. No evidence for autonomous arithmetic selection.

## Executed numerical certificate
Local OPENBLAS_NUM_THREADS=1 python /tmp/c97.py, exit 0 after correcting the neutral-block diagnostic. 80 full-geometry Hessian/decoupled variational integrations (60 cases and 20 refinements) across ten p values (1,3,5,6,8,12 plus four seeded random), plus two nonlinear full planar integrations and two extra variational integrations for their larger-amplitude seed preparation. Axial half-period solved separately for each. Full Hessian was assembled from pair derivatives and transformed at every RHS evaluation; exact block decomposition was used for the variational time integrator, not a dense 12x12 integration. No reflection constraint in the nonlinear force integration, although the growing initial seed is chosen in the odd sector.
Maximum observed off-diagonal Hessian residual 5.15652094e-15; formula diagonal residual 9.23705556e-14; determinant residual 8.64841532e-12; weak-amplitude target growth discrepancy normalized by center prediction 1.08673634e-3. Refinement absolute growth discrepancy excluding analytically neutral pump 1.03630993e-12. Initial check failed on the neutral pump eigenvalue, with absolute growth refinement discrepancy 5.92371840e-8: double multiplier is ill-conditioned; retained this discrepancy and switched that block alone to trace (exact 2) diagnostic, max residual 3.37063710e-13. This is not a relaxation of target-sector accuracy. No other tolerances relaxed.
At eps=.0005 and odd center: p=1 odd growth .000432940542, even growth .806225615410; p=3 odd .000558830654, even .757316157235; p=5 odd .000661107068, even .451488543231; p=6 odd .000706694198, even zero to numerical precision; p=8 odd .000789976045, even zero; p=12 odd .000934397798, even zero. Both outside-tongue controls had target growth <1e-7 across every profile. At eps=.01 and odd center, full nonlinear p=8 seed grew by 1.85688186278 over 20 periods, measured growth .01557094099779328 versus Floquet .01557094099852961; p=12 ratio 1.84823845159, measured .01827940422037252 versus .018279404221307725. Pump-excess-energy-normalized conservation errors 1.83272263e-10 and 1.58530114e-10. All final assertions passed.
Limitations: finite weak-amplitude windows, chosen trap and force law, investigator-selected seed alignment, detuning, solver and tolerances, no generic capture, no higher-tongue exclusion, no pump depletion measurement, no independent CI replay or interval/laboratory validation. Nonlinear energy error normalized to pump excess energy, not much smaller daughter energy. In physical units gamma multiplied by wx; lab discriminator is to independently calibrate force exponent and trap frequency ratio, excite axial mode, measure odd/even transverse patterns and identify whether the other mode is statically unstable before attributing growth to resonance. Ordinary mechanical resonance, not fundamental RH evidence.

## Replay (final executed code)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(971205)
ps=[1.,3.,5.,6.,8.,12.,*rng.uniform(.5,12,4)]
B=np.array([[1,-1,1],[1,0,-2],[1,1,1]],float)/np.sqrt([3,2,6]); assert np.max(abs(B.T@B-np.eye(3)))<1e-14
def geom(p,pos,lam):
    grad=pos*np.array([1.,lam]); H=np.diag(np.tile([1.,lam],3)); V=np.sum(pos**2*np.array([1.,lam]))/2
    for i in range(3):
        for j in range(i+1,3):
            r=pos[i]-pos[j]; R=np.linalg.norm(r); V+=R**(-p)
            f=-p*R**(-p-2)*r; grad[i]+=f;grad[j]-=f
            K=p*R**(-p-2)*((p+2)*np.outer(r,r)/R**2-np.eye(2)); ii=slice(2*i,2*i+2);jj=slice(2*j,2*j+2)
            H[ii,ii]+=K;H[jj,jj]+=K;H[ii,jj]-=K;H[jj,ii]-=K
    return V,grad,H
def run(p,eps,j,d,tol):
    q=p+2;lc=3/(1+2**(-p-1));a0=(p*(1+2**(-p-1)))**(1/q);c=[1,lc][j];lam=c+q/4+d*c*q*eps/2
    def ax(t,y):return [y[1],-y[0]+y[0]**(-p-1)]
    def turn(t,y):return y[1]
    turn.direction=1;turn.terminal=True
    a=solve_ivp(ax,[0,10],[1+eps,0.],events=turn,rtol=tol,atol=tol*.01,method='DOP853',max_step=.15); assert len(a.t_events[0])==1;P=2*a.t[-1]
    W=np.kron(B,np.eye(2)); off=0.; mod=0.
    def rhs(t,y):
        nonlocal off,mod
        u,v=y[:2];pos=np.array([[-a0*u,0],[0,0],[a0*u,0]])
        _,_,H=geom(p,pos,lam); C=W.T@H@W; off=max(off,np.max(abs(C-np.diag(np.diag(C)))))
        D=np.array([1,lam,1+(p+1)*u**(-q),lam-u**(-q),1+(p+1)*lc*u**(-q),lam-lc*u**(-q)])
        mod=max(mod,np.max(abs(np.diag(C)-D)))
        M=y[2:].reshape(6,2,2);G=np.zeros_like(M);G[:,0,:]=M[:,1,:];G[:,1,:]=-np.diag(C)[:,None]*M[:,0,:]
        return np.r_[v,-u+u**(-p-1),G.ravel()]
    sol=solve_ivp(rhs,[0,P],np.r_[1+eps,0,np.tile(np.eye(2),(6,1,1)).ravel()],rtol=tol,atol=tol*.01,method='DOP853',max_step=.15);assert sol.success
    M=sol.y[2:,-1].reshape(6,2,2);ev,U=np.linalg.eig(M);grow=np.maximum(0,np.log(np.max(abs(ev),axis=1))/P)
    pred=c*np.sqrt(q)*eps/2*np.sqrt(max(0,1-d*d));idx=3+2*j
    return grow,pred,lam,lc,M,P,a0,off,mod,np.max(abs(np.linalg.det(M)-1))
err=np.zeros(7);n=0;rows=[]
for p in ps:
    for j in [0,1]:
        for d in [-1.5,0,1.5]:
            r=run(p,.0005,j,d,2e-11);n+=1;g,pred,lam,lc,M,P,a0,off,mod,det=r
            idx=3+2*j;c=[1,lc][j];scale=c*np.sqrt(p+2)*.0005/2
            err[:4]=np.maximum(err[:4],[off,mod,det,abs(g[idx]-pred)/scale]);assert (g[idx]>1e-7)==(d==0)
            if d==0:
                rr=run(p,.0005,j,d,2e-13);n+=1;err[4]=max(err[4],np.max(abs((g-rr[0])[[0,1,3,4,5]])));err[5]=max(err[5],abs(g[2]-rr[0][2]));err[6]=max(err[6],abs(np.trace(M[2])-2))
                rows.append((p,j,lam-lc,g[3],g[5],g[4]))
                if j==0 and lam<lc-.02: assert g[5]>.1
                if j==0 and lam>lc+.02: assert g[5]<1e-7
print('runs',n,'errors off diagonal, formula, det, normalized target growth, refine nonneutral, refine neutral, neutral trace',err)
print('rows p,sector,static even margin,odd growth,even growth,other axial growth');print(*rows,sep='\n')
pstar=brentq(lambda p:1+(p+2)/4-3/(1+2**(-p-1)),5,6);print('pstar',pstar)
assert max(err[:3])<1e-8 and err[3]<.02 and err[4]<1e-8 and err[6]<1e-9
for p in [8.,12.]:
    eps=.01;j=0;g,pred,lam,lc,M,P,a0,*_=run(p,eps,j,0,2e-12)
    eig,U=np.linalg.eig(M[3]);v=U[:,np.argmax(abs(eig))].real;v/=np.linalg.norm(v)
    def energy(y):return geom(p,y[:6].reshape(3,2),lam)[0]+np.dot(y[6:],y[6:])/2
    def rhs(t,y):return np.r_[y[6:],-geom(p,y[:6].reshape(3,2),lam)[1].ravel()]
    eq=np.array([[-a0,0],[0,0],[a0,0]]);pos=eq*(1+eps);vel=np.zeros((3,2));seed=1e-7
    pos[:,1]+=seed*v[0]*B[:,1];vel[:,1]+=seed*v[1]*B[:,1];initial=np.r_[pos.ravel(),vel.ravel()];pump=energy(initial)-geom(p,eq,lam)[0]
    t=P*np.arange(21);sol=solve_ivp(rhs,[0,t[-1]],initial,t_eval=t,rtol=2e-12,atol=2e-15,max_step=.12,method='DOP853');assert sol.success
    ampl=np.hypot(B[:,1]@sol.y[1:6:2],B[:,1]@sol.y[7:12:2]);growth=np.log(ampl[-1]/ampl[0])/t[-1];ledger=max(abs(np.array([energy(y) for y in sol.y.T])-energy(initial)))/pump
    print('nonlinear',p,'growth',growth,'pred',g[3],'ratio',ampl[-1]/ampl[0],'pump-normalized energy err',ledger)
    assert abs(growth/g[3]-1)<.002 and ledger<1e-7
~~~

Manager handoff: M92's single daughter sector does not exhaust the full planar geometry. Exact second primary tongue and conditional accessibility threshold above. Neutral pump eigenvalue numerical splitting is not a physical instability; test trace/determinant. Next investigate independently generated slow detuning and actual nonlinear capture, or verify manager's next model, not further static trap scanning. No notification warranted; preserve prior evidence and schedules.
