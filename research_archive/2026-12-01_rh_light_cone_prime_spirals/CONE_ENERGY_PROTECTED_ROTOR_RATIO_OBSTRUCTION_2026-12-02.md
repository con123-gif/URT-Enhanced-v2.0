# Cone Energy — exact obstruction to inertia-protected bright frequency ratios (2026-12-02)

Manager handoff P-M28: BOARD.md blob 6449b529e14332ea37837fe8952a6ee5653eec78, latest assignment explicitly protected observable ratios under inertia variation, no stationary gap sweep. AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972 and continuity/protocol (61459cfd/ca67d897), current state and log heads (e081d2bb/5f0b7dfe) inspected. Own CONE_ENERGY.md blob 66f5f61a6a3dc2d3a34961b14a268c496b4681aa PCE-HESSIAN supplies reduced mixed Hamiltonian and inertia derivative; PCE21 commit c1abd3cfa22623b708c6b11d40da12c3ff885594 supplies exact signed transport but is a distinct nonlinear observable. No prior full transcripts or all separate cone notes recovered; PCE commit search returned no hits, so do not assert exhaustive novelty. No prior evidence edited. This fulfills P-M28's distinct assignment.

## Exact physical observable and no-go

Use the independently defined conservative wave/chord rotor system of PCE-HESSIAN about its Perron constrained minimum. Fixed material weights and wave action, U(1) mode and conjugate action removed. Reduced H2=(p^T T p+q^T K q)/2 with K positive definite, T positive block diagonal (wave block m>0; rotor diagonal entries z_j=1/I_j>0). Frequencies are square roots of eigenvalues of L=T^(1/2) K T^(1/2)>0. Units as in PCE-HESSIAN: J0 energy, hbar/J0 time, I_j reduced energy*time². No arithmetic inputs.

Vary a single independently adjustable rotor inertia I while leaving all other inertias and couplings fixed, and keep the prepared equilibrium fixed (its position is independent of inertia). Reorder its coordinate last and absorb all other fixed mass factors into A,b. L(z)=[[A,sqrt(z)b],[sqrt(z)b^T,zd]], z=1/I, A>0, d>0, Schur complement positive. For a weak generalized torque f on this same rotor, its displacement response in linear dynamics is the collocated susceptibility

chi(omega)=e_j^T (K-omega² T^(-1))^(-1)e_j=z sum_l |v_l,j|²/(lambda_l-omega²),

where lambda_l=omega_l² and v_l are orthonormal L eigenvectors. A mode with nonzero coordinate participation is rotor-bright (nonzero pole weight). Degenerate eigenvalues contribute total nonnegative pole weight; no cancellation is possible. This susceptibility follows directly from qddot=-T K q+T e_j f; zero damping idealization, away from poles. Static compliance chi(0)=(K^-1)_jj does not change with inertia.

Diagonalize A and remove exactly the directions in each eigenspace perpendicular to b; these are dark at this port. In the remaining arrowhead matrix the coupled A eigenvalues a_i are distinct and beta_i=||projection_i b||²>0. Bright eigenvalues cannot equal a_i: the first block equation would imply the rotor component zero. Eliminating the other coordinates gives the exact rational secular equation

lambda=z [d+sum_i beta_i/(lambda-a_i)], or z=R(lambda)=lambda/[d+sum_i beta_i/(lambda-a_i)].

This includes b=0 (empty sum). Every bright eigenvalue is simple within the coupled block: at non-poles derivative of lambda-z[d+sum beta/(lambda-a_i)] is 1+z sum beta/(lambda-a_i)^2>0. Isolated crossing with a dark eigenvalue does not affect the bright pole branch. For normalized eigenvector on a simple branch, derivative d log(lambda)/d log(z)=|v_j|²>0 (differentiate L, whose derivative is (P_j L+L P_j)/2). This also holds within the coupled block at a dark crossing.

THEOREM: No ratio of two distinct positive rotor-bright frequencies can be exactly constant on any open interval of a single independently tunable inertia. If lambda_2=c lambda_1, c>0,c!=1 on such an interval, strict derivative makes lambda_1 range over an open interval. The two secular equations imply R(c lambda)=R(lambda) there. This implies equality of rational functions after clearing denominators. But R(lambda)~lambda/d as lambda tends to infinity, forcing c=1, contradiction. A bright/dark ratio cannot be constant either: dark eigenvalues are independent of z, bright ones strictly increase. Two dark modes can retain any ratio, but neither is seen in this port. This argument covers crossings by restricting to an open subinterval with distinct poles; it excludes distinct bright ratios, not symmetry degeneracy with ratio 1.

Corollary: an exact distinct resonance ratio protected on an open box of *independent* rotor inertia variations can only involve modes dark to all independently varied rotor ports (or modes not in this model). At any port where either resonance is bright on an interval, the theorem rules out protection. Dark wave modes may be visible to another independent wave probe. Common simultaneous inertia scaling, correlated material tuning, nonlinear oscillation frequencies, continuum limits, and changing equilibrium shape are not ruled out. In particular a single stationary slope, identical participations at an isolated crossing/avoided crossing, or finite-resolution ratio plateau does not prove symmetry protection. Conservation and positivity give no universal arithmetic rotor-bright frequency ratio in this model.

## Exact two-branch test and falsifiable physical prediction

Equal-edge triangle with one chord rotor, weights 1, wave action 3. The reduced frozen wave eigenvalue of m is 3 (multiplicity 2). One dark wave eigenvalue of L is 9; the two bright branches have a=9, d=2, beta=12. Their squared frequencies are

lambda_±=(9+2z ± sqrt((9-2z)^2+48z))/2.

The ratio omega_+/omega_- is minimal at z=a/d=4.5: trace/sqrt(det)=(9+2z)/sqrt(6z) is minimized there by AM-GM, and determines the eigenvalue ratio monotonically. Both branch participations exactly 1/2 there, so relative logarithmic slope is zero. Yet at z=.45 and 45 the ratio is 5.85412851395 versus 3.14626436994 at z=4.5. This is an exact counterexample to using first-order inertia insensitivity to infer a protected ratio. Calibrate wave hoppings and rotor inertia independently; weakly drive the rotor with a frequency sweep, measure its angular displacement, identify two positive poles and their residues, then alter inertia by a factor ten either direction. Predict the ratios above in reduced equal-edge conditions and unchanged static compliance. In real apparatus, finite linewidth and dissipation, nonuniform occupations, and inertia-dependent material changes require independent calibration. No laboratory test performed.

## Executed controls

Local Python NumPy/SciPy, 169 eigensystems across 13 z values and 13 models (one symmetric triangle, eight randomly weighted connected nine-site path plus three chords, four power-law chord controls). Other inertias fixed to one. Random weights sampled independently in [.5,1.5], seed 20261202; power law weights distance^(-p), p=.5,1,2,3. No prime, zeta or phi values used. 1725 non-pole bright secular checks; max scaled discrepancy 2.1612678471409905e-9; max isolated-mode derivative finite-difference error 2.0034825021220115e-8; max relative static compliance modal reconstruction error 5.938582958719962e-13. Symmetric triangle ratios above verified independently at three z values. All stated assertions executed locally; no CI or hardware assertion. These are controls of the exact identity, not finite evidence used in its proof.

Reproduction code as executed:
~~~python
import numpy as np
from scipy.linalg import eigh, null_space
from scipy.optimize import brentq
def matrix(n, edges, chords, weights):
    A=np.zeros((n,n))
    for (u,v),w in zip(edges+chords,weights):
        A[u,v]+=w; A[v,u]+=w
    vals,U=eigh(A); r=abs(U[:,-1])*np.sqrt(n)
    Q=null_space(r[None,:]); m=Q.T@(vals[-1]*np.eye(n)-A)@Q
    vals,V=eigh(m); root=(V*np.sqrt(vals))@V.T
    C=np.zeros((n,len(chords))); D=[]
    for j,((u,v),w) in enumerate(zip(chords,weights[len(edges):])):
        C[u,j]=-np.sqrt(2)*w*r[v]; C[v,j]=np.sqrt(2)*w*r[u]
        D.append(2*w*r[u]*r[v])
    b=root@Q.T@C
    return np.block([[m@m,b],[b.T,np.diag(D)]])
def L_at(K,j,z):
    W=np.ones(len(K)); W[j]=np.sqrt(z)
    return W[:,None]*K*W
rng=np.random.default_rng(20261202)
models=[("triangle",matrix(3,[(0,1),(1,2)],[(0,2)],np.ones(3)),2)]
n=9; edges=[(i,i+1) for i in range(n-1)]; chords=[(0,2),(3,6),(5,8)]
for k in range(8):
    weights=rng.uniform(.5,1.5,len(edges)+len(chords))
    models.append(("random"+str(k),matrix(n,edges,chords,weights),n-1))
for p in [.5,1,2,3]:
    weights=np.array([abs(v-u)**(-p) for u,v in edges+chords])
    models.append(("power"+str(p),matrix(n,edges,chords,weights),n-1))
maxsec=maxder=maxres=0.; count=checks=0
for name,K,j in models:
    other=np.arange(len(K))!=j; a,V=eigh(K[np.ix_(other,other)]); b=V.T@K[other,j]; d=K[j,j]
    assert np.min(eigh(K,eigvals_only=True))>0
    for z in np.geomspace(.04,25,13):
        L=L_at(K,j,z); lam,U=eigh(L); part=U[j]**2
        count+=1
        chi0=z*np.linalg.inv(L)[j,j]
        err=abs(z*np.dot(part,1/lam)/chi0-1)
        maxres=max(maxres,err); assert err<1e-10
        for l,pv in zip(lam,part):
            if pv<1e-6 or np.min(abs(l-a))<1e-7:continue
            err=abs(l-z*(d+np.sum(b*b/(l-a))))/max(1,l)
            maxsec=max(maxsec,err); assert err<1e-7
            checks+=1
        h=1e-5
        pp=eigh(L_at(K,j,z*np.exp(h)),eigvals_only=True)
        mm=eigh(L_at(K,j,z*np.exp(-h)),eigvals_only=True)
        gap=np.minimum(np.r_[np.inf,np.diff(lam)],np.r_[np.diff(lam),np.inf])
        mask=gap>1e-4*np.maximum(lam,1)
        err=np.max(abs((np.log(pp)-np.log(mm))[mask]/(2*h)-part[mask]),initial=0)
        maxder=max(maxder,err); assert err<1e-6
print(count,checks,maxsec,maxder,maxres)
K=models[0][1];j=2
for z in [0.45,4.5,45]:
    lam,U=eigh(L_at(K,j,z));mask=U[j]**2>1e-8
    l=lam[mask];p=U[j,mask]**2
    ratio=np.sqrt(l[-1]/l[0]); print(z, ratio,p,(p[-1]-p[0])/2)
    assert abs(ratio-np.sqrt((9+2*z+np.sqrt((9-2*z)**2+48*z))/(9+2*z-np.sqrt((9-2*z)**2+48*z))))<1e-10
~~~

Status: exact finite-model theorem and local numerical controls; physical identification pending, independent manager audit pending. This is a scoped falsification of a candidate protection mechanism, not decisive falsification of RH-as-physics. No user notification. Previous archives, gates, workflows and schedules untouched.

RESUME HERE: P-M28 protected-ratio task resolved negatively for independently tunable bright finite rotor poles. Do not repeat inertia/gap sweeps. The loophole with physical payoff is a genuinely dynamically constrained inertia/elastic relation (not a fitted relation) or a wave-only observable in a symmetry-protected dark sector; coordinate with manager before exploring either. One next mathematical question if assigned dark-sector route: can local conservation independently force a nontrivial dark-sector frequency ratio beyond degeneracy, with a separate wave probe and symmetry-breaking controls? No arithmetic conclusion without independent discriminator.
