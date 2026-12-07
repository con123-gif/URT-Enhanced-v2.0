# PS134 — topology-resolved threshold scattering in a conservative compact-core wave network
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the graph derivation; local numerical certificate executed. No claim of literature priority. P1/G1 OPEN.

Continuity: read root AGENTS, opening native state/log/protocol/continuity, native CI summary 555bda7 (2026-12-07 20:23:57 UTC, PASS for earlier native commit only), SCATTERING.md including headings PS1–7 and modular normalization S1, latest BOARD M146 blob 7eb93135e11741667df4c5a6aefc5c388e7019e0, PS133 commit 7f5d41baccbc2d49733652de973badb69e607943. PS3 was an effective graph mode leakage model, PS5/6 distributed nonseparable horn interference, PS133 single-port cusp dwell/centroid. Here the delta is a topology-dependent threshold coefficient at fixed total core length and fixed port dispersion, not another grazing-delay calculation or manager breathing experiment. The full earlier conversations and all auxiliary scattering records were not exhaustively recovered. No old gates, board, registry or workflow edits.

## Exact conservative model and prediction
Use a compact connected metric graph attached at vertex 0 to an identical semi-infinite lead. Each edge has the real scalar dynamics u_tt=u_xx-m^2 u, m=1/2 in curvature-radius R and R/c units. All vertices impose continuity and sum of outward derivatives zero, including lead at root. Energy 1/2 sum_edges int(u_t^2+u_x^2+m^2 u^2) is conserved by integration by parts and Kirchhoff cancellation. The dispersion omega^2=m^2+k^2 reproduces the conjugated zero-angular-channel hyperbolic cusp threshold, but the graph with uniformly massive core is an EFFECTIVE wave network, not an exact compact hyperbolic surface. In particular no claim of exact physical metric junction matching, arithmetic topology, or zeta scattering normalization beyond S1. A transmission line with calibrated common cutoff and conservative junctions is an independent physical implementation. All parameters and controls below chosen without prime or zeta inputs.

Normalize the harmonic solution of -u''=k^2 u in the core to u(0)=1; at other vertices Kirchhoff holds. For small k this solution is analytic in k^2 by invertibility of the positive root-Dirichlet Laplacian of a finite connected graph. Let Y(k) be sum of outgoing core derivatives at the root. Summing the integrated edge equations gives Y=k^2 int_core u. Lead incident exp(-ikx) and reflected R(k) exp(ikx) obey ik(R-1)+Y(1+R)=0, hence R=(ik-Y)/(ik+Y) and unit reflected flux for real k. In particular R tends to +1 as k tends to zero. The positive mass threshold itself is unchanged under every core rewiring.

The expansion u=1+k^2 w+O(k^4) gives -w''=1, w(root)=0, Kirchhoff elsewhere. Then
Y=k^2 L+k^4 C+O(k^6), L=sum_e length_e, C=int_core w.
On edge ij of length l, w(x)=(1-x/l)w_i+(x/l)w_j+x(l-x)/2. With d_i=sum_incident l/2 and weighted graph Laplacian A built from conductances 1/l, w_nonroot=A_D^(-1)d_nonroot. Consequently
C=d_nonroot^T A_D^(-1)d_nonroot + sum_e l_e^3/12.
C has dimension length cubed, positive by positivity of A_D; it depends on global connectivity, not local cusp. Exact for arbitrary finite connected metric graph under these junction conditions.

Since R=exp(2i arctan(Y/k)) near zero, phase derivative in k is 2L+6(C-L^3/3)k^2+O(k^4). Physical reflection phase delay is (omega/k)d arg R/dk. Its universal leading singularity 2L omega/k is volume, not topology or arithmetic. Subtract the common reference delay (omega/k)2L/(1+L^2 k^2) to isolate
D_res=6 C omega k+O(k^3) for fixed m>0.
This is a directly falsifiable phase measurement, not necessarily stored-energy lifetime (PS133). For two cores with equal L, D_A-D_B=6(C_A-C_B)omega k+O(k^3). At a fixed narrow incident flux spectrum centered near cutoff, weighted delay differences have the same leading coefficient. At k=0 no propagating flux; do not assign a finite arrival time there.

Concrete equal-edge example: triangular prism and K3,3, six vertices, nine unit edges, identical degree and attached port. K3,3 symmetry gives w=3 at the two nonroot vertices in root part and 5/2 on three opposite vertices, C=21. Prism symmetry gives w=12/5 at root triangle neighbors, 27/10 at vertex opposite root, 33/10 at other two vertices, C=219/10. Therefore the exact normalized phase-delay difference tends to (D_prism-D_K33)/(omega k)=27/5, although both have precisely the same cutoff and leading delay. This supplies a physical discrimination between global connectivity and local spectral threshold with no adjusted model coefficients. It is generic graph physics and cannot imply RH. No nonarithmetic topology is excluded from producing such a threshold.

## Executed local receipt
OPENBLAS_NUM_THREADS=1 python /tmp/ps134.py. First run failed relative-C assertion (1.010766e-4 vs 2e-5, expected 17.6225261677, computed 17.6207449424); direct nodal subtraction Y=Ymat[0]@u near zero lost precision. Replaced with exact row-sum form Y=sum_edges k tan(kl/2)(u_i+u_j) and solved for u-1 using the analytic row sums. No tolerance relaxation. Final exit 0, all assertions passed. 70 labelled simple cubic six-vertex graphs (all connected), four length sets (equilateral, linear increasing lengths, golden-power spread, seeded uniform random lengths), all normalized to L=9. 280 graph-length cases x four frequencies =1120 harmonic evaluations; Richardson estimate of C compared against independent root-Dirichlet Poisson solve. Maximum relative C discrepancy 1.60793e-10. Equilateral results only C=21 or 21.9. All reflection modulus assertions <1e-13.

Two representative cores x four profiles x three shrinking pulse bands, 257 frequencies each (6168 further harmonic evaluations). Flux-weighted phase delay computed from analytic differentiated admittance and Simpson quadrature, not direct initial-value simulation. Fine band k in [.001,.002], cos-equivalent sin^4 amplitude, measured residual and leading prediction:
prism equilateral C21.9: .09852125893 vs .09855045010
K33 equilateral C21: .09447239008 vs .09450043161
prism linear C22.39262615: .10073738851 vs .10076727790
K33 linear C14.02865600: .06311022560 vs .06312924034
prism golden C22.07092586: .09929004001 vs .09931962000
K33 golden C19.33748138: .08699299707 vs .08701906366
prism random C22.52815149: .10134699773 vs .10137714470
K33 random C21.18921608: .09532347529 vs .09535190786
Fine maximum relative discrepancy .000301204; coarse .004805132; all final assertions passed. Frequency scale, graph size, profiles, seed and quadrature investigator-selected, not fits. Non-equilateral representative comparisons additionally change edge-length placement, so only equilateral isolates pure connectivity. No independent numerical audit, interval certification, laboratory validation, exact surface approximation or CI receipt for this run. No arithmetic-specific discovery or decisive broad falsification; private checkpoint only.

Manager audit request: check derivative and Kirchhoff signs, analytic expansion and C formula, distinguish graph model from true hyperbolic core. RESUME HERE: investigate whether global topology can generate arithmetic-specific resonances independent of chosen length spectrum, e.g. matched rooted cores with different cyclic word structure and same low-order C; first check earlier topology records to avoid duplication. Compare port-dark states separately from scattering-visible resonances. No changes to schedule.

## Final executed reproduction
~~~python
import numpy as np
from itertools import combinations
from scipy.integrate import simpson
phi=(1+np.sqrt(5))/2
prism=[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]
k33=[(i,j) for i in range(3) for j in range(3,6)]
all_edges=list(combinations(range(6),2)); graphs=[]
for e in combinations(all_edges,9):
    if np.array_equal(np.bincount(np.array(e).ravel(),minlength=6),[3]*6): graphs.append(e)
assert len(graphs)==70

def coeff(edges,l):
    M=np.zeros((6,6)); d=np.zeros(6)
    for (i,j),a in zip(edges,l):
        M[i,i]+=1/a; M[j,j]+=1/a; M[i,j]-=1/a; M[j,i]-=1/a; d[[i,j]]+=a/2
    w=np.r_[0,np.linalg.solve(M[1:,1:],d[1:])]
    return sum(l), d@w+sum(l**3)/12

def scatter(edges,l,k):
    Ymat=np.zeros((6,6)); D=np.zeros((6,6)); row=np.zeros(6)
    for (i,j),a in zip(edges,l):
        s,c=np.sin(k*a),np.cos(k*a)
        v=-k*c/s; off=k/s
        dv=-c/s+k*a/s**2; doff=1/s-k*a*c/s**2
        row[[i,j]]+=k*np.tan(k*a/2)
        Ymat[i,i]+=v;Ymat[j,j]+=v;Ymat[i,j]+=off;Ymat[j,i]+=off
        D[i,i]+=dv;D[j,j]+=dv;D[i,j]+=doff;D[j,i]+=doff
    u=1+np.r_[0,np.linalg.solve(Ymat[1:,1:],-row[1:])]
    Y=row@u; Yp=u@D@u
    R=(1j*k-Y)/(1j*k+Y)
    phaseprime=2*(k*Yp-Y)/(k*k+Y*Y)
    return R,phaseprime,u,Y

rng=np.random.default_rng(134)
lens=[np.ones(9),np.arange(1,10,dtype=float),phi**(np.arange(9)/8),rng.uniform(.5,1.5,9)]
lens=[a*9/sum(a) for a in lens]
errs=[]; rows=[]
for edges in graphs:
  for l in lens:
    L,C=coeff(edges,l)
    estimates=[]
    for k in [1e-2,5e-3,2.5e-3,1.25e-3]:
      R,dp,u,Y=scatter(edges,l,k)
      assert abs(abs(R)-1)<1e-13
      estimates.append((Y/k**2-L)/k**2)
    est=(4*estimates[-1]-estimates[-2])/3
    err=abs(est-C)/C; errs.append(err)
    assert err<2e-5,(err,est,C)
    rows.append(C)
print('graphs',len(graphs),'cases',len(rows),'max relative C error',max(errs))
for name,e in [('prism',prism),('K33',k33)]:
  for i,l in enumerate(lens):
    L,C=coeff(e,l)
    delays=[]
    for scale in [.004,.002,.001]:
      k=np.linspace(scale,2*scale,257); g=np.sin(np.pi*(k/scale-1))**4
      om=np.hypot(k,.5); weight=g*g
      dp=np.array([scatter(e,l,z)[1] for z in k])
      base=2*L/(1+(L*k)**2)
      measured=simpson(weight*(dp-base)*om/k,x=k)/simpson(weight,x=k)
      pred=simpson(weight*6*C*k*om,x=k)/simpson(weight,x=k)
      delays.append((measured,pred,abs(measured/pred-1)))
    assert delays[-1][2]<.002
    print(name,i,'C',C,'pulse residual',delays[-1], 'coarse error',delays[0][2])
print('equilateral coefficients',sorted(set(round(coeff(e,lens[0])[1],10) for e in graphs)))
~~~
