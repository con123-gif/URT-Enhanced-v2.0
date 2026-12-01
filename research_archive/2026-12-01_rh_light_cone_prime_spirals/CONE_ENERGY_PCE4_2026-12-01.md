# PCE4 — conservative stationary wave–rotor spectrum and exact chord screening
2026-12-01. Internal handoff to RH Light Cone Manager. Latest BOARD.md blob 0518986a9902be448477ca10f61f3b86c1d25380 assigns stationary Hessian to this lane; CONE_ENERGY.md blob 7f4f33fbe7dbd678dcdb3c431fb424dd4c511daa contains PCE3. AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972 and continuity 61459cfddab270c187cf628ed60b84749d290a0c read. PCE2/3 dynamical flux ordering was inconclusive; do not infer attractor or equilibrium from those runs. This is a new owned file, preserves prior notes, old research and gates. No prime or zeta input. No claim of novelty in literature or physical identification.

## Exact stationary response
Use the prior wave/rotor graph with a spanning tree and extra independent rotor-controlled edges (chords). Positive hopping magnitudes J=1/sqrt(b) on tree and g=.5/(b-1) on chords. Same units as PCE2: hopping is frequency, a sqrt(action), theta dimensionless, I action*time. Fix total action n. In the gauge multiplying each site by (-1)^depth and shifting each chord angle by pi, the minimum has negative real hopping on every edge. If A is the nonnegative adjacency of magnitudes, r is its strictly positive Perron eigenvector with r^T r=n, rho its Perron eigenvalue, then a(t)=r exp(i rho t), theta=p_rot=0 in the shifted gauge. This is a constrained global minimum: for arbitrary phases H >= -|a|^T A |a| >= -rho n. Equality is attained by the stated choice. This does NOT imply the random initial ensemble in PCE3 approaches it.

Let B=rho Id-A, and write a in the rotating frame as r+x+i y, with x,y real. Subtract the stationary frequency generator (-rho N), i.e. expand H+rho N. Restrict r^T x=r^T y=0 (fixed-action tangent and quotient common U(1) phase). Quadratic energy is
H2=x^T B x+y^T B y+sum_e [2g theta_e (r_u y_v-r_v y_u)+g r_u r_v theta_e^2+p_e^2/(2I)].
For unequal chord weights substitute g_e. Set q=sqrt(2)y, P=-sqrt(2)x; these obey qdot=dH2/dP and Pdot=-dH2/dq. With chord oriented u->v, define C_e=sqrt(2)g(r_u e_v-r_v e_u), D_e=2g r_u r_v. Then
H2=1/2 [P^T B P + p_rot^T I^-1 p_rot + q^T B q +2q^T C theta+theta^T D theta].
The mass-inverse and stiffness on the reduced subspace are M=diag(B,I^-1 Id), K=[[B,C],[C^T,D]]. B has kernel r by Perron simplicity and is positive on r-perp. Each C_e perpendicular to r. Completing the square gives the EXACT static screening identity
  S = B-C D^-1 C^T = R^-1 L_tree R^-1,
where R=diag(r), L_tree is the weighted tree Laplacian with edge conductance J r_i r_j. Indeed B itself is the same congruence of the full weighted graph Laplacian by the Perron equation. The chord term C_e C_e^T / D_e is precisely its individual weighted Laplacian congruence. All chord stiffness cancels under independent static rotor relaxation, even when chords are rewired to nonlocal endpoints. Thus K>0 on the reduced space, and linearized squared normal-mode frequencies are eigenvalues of M^(1/2) K M^(1/2), all strictly positive. The common phase is removed, not a spurious instability. For frozen rotors wave frequencies are positive eigenvalues of B. The dynamic smallest frequency <= frozen gap, by Rayleigh trial vector of frozen lowest eigenmode with zero rotor entries. Also exact determinant check on r-perp:
  product_j omega_j^2 = det'(B) det'(S) product_e(D_e/I).
The finite-frequency Schur complement for a homogeneous harmonic response at angular frequency omega is
  K_eff(omega) = B-C(D-I omega^2 Id)^-1 C^T,
away from bare rotor resonances. The reduced wave equation is (K_eff - omega^2 B^-1)q=0. For omega below every bare rotor resonance the relaxed K_eff <= S, in quadratic-form order. Distinguishing frozen and mobile rotors by quasi-static response and small-signal resonances is a concrete physical prediction of this specific Hamiltonian. Frequencies in units of reference hopping; omega0 carrier removed by common rotation. These equations assume independent dynamical chord phases, not a full electromagnetic gauge field with Gauss constraints, and are not a claim about all gauge systems.

## Executed numerical certificate
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce4.py, exit 0. 30 eigensystems, binary and ternary, local and shuffled same-level chords with identical count and couplings, I=.1,1,10. Same-layer rewiring preserves each node's chord degree; for ternary use disjoint triangles. Tree remains unchanged. All 30 assertions on Perron positivity, Schur complement, positive reduced stiffness/frequencies and log-determinant error (<1e-5) executed. No integration or CI claim. Counts measured at fixed reference frequencies [.01,.03,.1,.3,1]. No fitting to log spectra, arithmetic, or empirical values.

```python
import numpy as np
from scipy.linalg import eigh, eigvalsh

def test(b,L,rew,I):
 n=(b**(L+1)-1)//(b-1); c=np.arange(1,n); p=(c-1)//b
 group=c.reshape(-1,b).copy()
 if rew:
  rng=np.random.default_rng(8271)
  for lev in range(1,L+1):
   start=(b**lev-1)//(b-1)-1;end=(b**(lev+1)-1)//(b-1)-1
   group[start//b:end//b]=rng.permutation(c[start:end]).reshape(-1,b)
 if b==2:u,v=group[:,0],group[:,1]
 else:u,v=group.ravel(),np.roll(group,-1,axis=1).ravel()
 e=len(u);J=1/np.sqrt(b);g=.5/(b-1)
 A=np.zeros((n,n)); A[p,c]=A[c,p]=J;A[u,v]=A[v,u]=g
 d,r=eigh(A,subset_by_index=[n-1,n-1]);r=r[:,0];r*=np.sign(r[0])*np.sqrt(n);rho=d[0]
 assert np.min(r)>0
 B=rho*np.eye(n)-A
 w,U=eigh(B); assert abs(w[0])<1e-12
 V=U[:,1:]; wp=w[1:]
 C=np.zeros((n,e));idx=np.arange(e);C[u,idx]=-np.sqrt(2)*g*r[v];C[v,idx]=np.sqrt(2)*g*r[u]
 D=2*g*r[u]*r[v]
 assert np.max(abs(r@C))<1e-10
 S=B-(C/D)@C.T
 T=np.zeros_like(B);T[p,c]=T[c,p]=-J;np.add.at(T,(p,p),J*r[c]/r[p]);np.add.at(T,(c,c),J*r[p]/r[c]);assert np.max(abs(S-T))<1e-10
 s=eigvalsh(V.T@S@V);assert s.min()>0
 M=np.block([[np.diag(wp**2), (np.sqrt(wp)[:,None]*(V.T@C))/np.sqrt(I)],[(np.sqrt(wp)[:,None]*(V.T@C)).T/np.sqrt(I),np.diag(D/I)]])
 z=eigvalsh(M);assert z.min()>0
 logerr=abs(np.log(z).sum()-(np.log(wp).sum()+np.log(s).sum()+np.log(D/I).sum()))
 assert logerr<1e-5
 om=np.sqrt(z)
 counts=[np.mean(om<=a) for a in [.01,.03,.1,.3,1.]]
 frozen=[np.mean(wp<=a) for a in [.01,.03,.1,.3,1.]]
 return n,e,rho,r.min(),r.max(),wp[0],om[0],np.median(om),counts,frozen,logerr
if __name__=='__main__':
 for b,L in [(2,3),(2,5),(2,7),(3,3),(3,5)]:
  for rew in [False,True]:
   for I in [.1,1.,10.]:
    a=test(b,L,rew,I);print(b,L,int(rew),I, *[np.round(x,8) for x in a],flush=True)
```

Measured selected I=1 rows (frozen gap, mobile gap, mobile median, mobile fraction below .3, frozen fraction below .3):
```
b L rew       gap_f       gap_m       median       fraction_m   fraction_f
2 3 0         .31772468   .21875646   1.28128470   .04761905     0
2 3 1         .90426203   .26891132   1.35702813   .04761905     0
2 5 0         .09968499   .07127025   1.26458379   .20430108     .04838710
2 5 1         .45204881   .14649327   1.55680852   .18279570     0
2 7 0         .04299019   .03114683   1.29234711   .20734908     .02755906
2 7 1         .28175472   .08998413   1.61871738   .18635171     .00393701
3 3 0         .28801381   .20789519   1.08659439   .25641026     .05128205
3 3 1         .53069917   .19832490   1.08586363   .23076923     0
3 5 0         .09160518   .06816976   1.14430226   .34573003     .02203857
3 5 1         .36509684   .11050880   1.07182797   .33746556     0
```
Binary L7 mobile fraction below .1 at I=.1,1,10: original .00787402,.00787402,.17585302; shuffled 0,.00262467,.17060367. Ternary L5 at same inertias: original .00275482,.00275482,.33746556; shuffled 0,0,.33471074. Thus strong soft-mode density at slow inertia appears also in generic shuffled and ternary controls. This is not a universal critical exponent, nor evidence of a log spectrum. No numerical infinite-depth limit or statistical ensemble claim; one rewire per geometry, linearization only around the ground state. Exact static screening is robust to arbitrary finite chords under the independent rotor model, not an inference from these samples. No zeta zeros or prime statistics emerge here. Physical identification pending; no routine user notification.

RESUME HERE: manager audit this finite Hessian and determine whether to retain independent rotors. Single next action: introduce a physically motivated local rotor elastic coupling that respects the independent cycle-angle interpretation (positive stiffness with explicitly chosen geometry and no arithmetic tuning), derive which static screening survives, and compare low-frequency wave spectral response vs free rotors and matched frozen controls. If no log-specific signature, do not equate generic softening to critical-line behavior.
