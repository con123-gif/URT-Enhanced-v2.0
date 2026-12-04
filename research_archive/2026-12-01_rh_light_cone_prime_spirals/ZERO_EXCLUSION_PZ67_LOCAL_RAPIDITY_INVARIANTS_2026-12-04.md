# P-Z67 — 2026-12-04 — local rapidity invariants obstruct resonant momentum transport

Manager audit requested. Read AGENTS.md (a45bff80), BOARD opening (6f69335a), ZERO_EXCLUSION.md Z1–Z3 (9dcabf1b), CONTINUITY_PROTOCOL (61459cfd), RESEARCH_STATE opening (91e1c96f), RESEARCH_LOG opening (4fccb595), RESEARCH_PROTOCOL (ca67d897). Recovered predecessor P-Z66 including its code from exact commit 400c812f81a3a451c600c2fd8c4e97973619108c. Prior result: single mediator gives rank-one rapidity ladder; finite detuned networks approach exact resonant truncation at small coupling. Full board tail request disconnected, later specialist records and historical transcripts not fully retrieved. Preserve previous projects, gates and schedules. No RH premise or arithmetic input.

## Exact obstruction: dense kinematic connectivity is not transport

Use c=hbar=m=1. For two equal-mass primary species A,D and any collection of mediator masses M_s>2, on-shell 1+1 dimensional positive-energy fusion/decay B_s <-> A+D uniquely determines the unordered pair of primary rapidities y_u,y_v from mediator momentum and species, with |y_u-y_v|=2 acosh(M_s/2). Treat each allowed pair as an edge e=(u,v,s), its own mediator mode b_e. The graph may have arbitrarily many independent strides; with two irrationally related strides its orbit is dense in R. There is no assumption of ergodicity, prime spacing or golden ratio. At M_s=2 a self-loop requires a modified multiplicity count of two, not considered in the code; below threshold no on-shell reaction.

In the exact resonant classical Hamiltonian truncation each edge contributes
a'_u=i g_e b_e conj(d_v), a'_v=i g_e b_e conj(d_u),
d'_u=i g_e b_e conj(a_v), d'_v=i g_e b_e conj(a_u),
b'_e=i g_e(a_u d_v+a_v d_u).
Sum contributions to shared primary modes. Real g_e is arbitrary; can even depend explicitly on time if same for reciprocal terms. With fixed g_e the cubic Hamiltonian is -2 Re sum_e g_e conj(b_e)(a_u d_v+a_v d_u). Define
I_u=|a_u|^2+|d_u|^2+sum_{e incident u}|b_e|^2.
Then I'_u=0 individually, at every vertex: the derivative of the primary occupations from an edge is exactly the negative of that edge's mediator occupation derivative. This is stronger than total Manley–Rowe conservation or component action. For every real function f on the finite vertex set, sum_u f(y_u) I_u is conserved. Choosing f=cosh or sinh yields the quadratic free energy and momentum respectively since E_B=E_u+E_v and P_B=P_u+P_v. The finite model also conserves the cubic Hamiltonian for fixed couplings. The invariant is exact independent of amplitudes within the truncated model. For infinite networks the pointwise cancellation holds provided solutions and sums exist (finite degree for finitely many species); no continuum well-posedness claimed.

Complete diagonal quadratic invariant classification for a finite graph with nonzero couplings in both orientations, no duplicate identical monomials: write coefficients alpha_u,delta_u,beta_e for |a_u|^2,|d_u|^2,|b_e|^2. Vanishing derivative identically as a polynomial in complex amplitudes requires alpha_u+delta_v=beta_e=alpha_v+delta_u. Thus alpha_u-delta_u is constant on each connected component. Write f_u=(alpha_u+delta_u)/2 and c=(alpha_u-delta_u)/2. Then beta_e=f_u+f_v, and the invariant is sum f_u I_u plus c times the global A-D occupation difference per component. Hence N+C independent diagonal quadratic invariants for N vertices, C components (including isolated vertices). This is a direct specialization of established cluster null-space theory (Harper, Bustamante, Nazarenko, J Phys A 46 245501, 2013, doi:10.1088/1751-8113/46/24/245501, https://wrap.warwick.ac.uk/id/eprint/55874/; abstract inspected). No literature priority claim.

Consequences: if mediator modes initially empty, I_u is precisely the initial combined primary occupation. For any rapidity set S the total primary occupation in S is at most the initial occupation in S, not merely bounded by global energy. No originally empty vertex can ever be populated, despite exact graph connectivity. A tiny initial broadband tail cannot grow beyond its initial vertex-wise primary occupation. Pair conversion may redistribute species and phases and populate mediator midpoints, but cannot produce a new primary momentum spectrum. For a rank-two dense graph even at bounded rapidity, the infinitely many kinematically allowed sites carry only their initially supplied occupation budgets. This rules out the exact 1D equal-primary-mass 2<->1 resonance network as a generator of a new primary logarithmic spectrum, even for many mediators; it does not exclude temporal modulation frequencies, nonresonant interactions, higher dimensions, unequal primary masses, higher-order scattering, or RH as a physical law. Physical test: resolve primary and mediator occupations, assign each mediator to its two on-shell primary rapidities and measure I_u; an increase in primary occupation at a previously weakly seeded rapidity beyond its initial I_u disproves exact model adequacy. Near-resonant sharing of a mediator among multiple primary pairs is a specific way around the obstruction.

## Executed numerical controls

Python NumPy/SciPy local sandbox, 13 exact network evolutions and 3 detuned/shared-mediator controls (16 distinct runs; exact runs repeated once when adding controls). Dimensionless time 0..40, 401 samples, fixed initial total free energy 1, mediator empty, reciprocal g_e=(E_u E_v E_B)^(-1/2) in chosen units, not claimed to be a derived physical coupling normalization. Rank-two y=.4(i+sqrt(2)j), i,j=-R..R; edges increment either coordinate. Rank-one commensurate control y=.4i, i=-2R..2R, edges +1,+2. Strides chosen for comparison, masses 2cosh(stride/2), not fitted or predicted by dynamics. Truncation discards exterior edges. Compact, power-law and seeded random complex Gaussian-envelope controls. The primary energy normalizations are independent per species. All local invariant, global MR, energy, momentum and cubic checks passed. Columns rank,R,shape,N,edges, peak mediator free energy fraction:
1 3 compact 13 23 .885502553
1 3 power 13 23 .798518086
1 3 random 13 23 .298685296
1 6 compact 25 47 .885502552
1 6 power 25 47 .740927431
1 6 random 25 47 .625118567
2 3 compact 49 84 .728629020
2 3 power 49 84 .802214375
2 3 random 49 84 .481538138
2 6 compact 169 312 .820752600
2 6 power 169 312 .741229419
2 6 random 169 312 .406770135
Rank-two R=6 compact refinement tolerance 1e-11 peak .820752600258 versus .820752600420 at 1e-9; max local occupation error 1.32e-11 refined. Across all exact runs maximum local error 5.89e-9, MR 5.92e-9, free energy 1.23e-8, momentum 2.21e-9, cubic 3.54e-10. Zero primary occupation at initially empty vertices remained exactly zero in sampled trajectories. High conversion does not imply transport. Increasing R changes the initial energy distribution, so the two truncations are not a continuum convergence test; only tolerance refinement is numerical convergence evidence.

Detuned control: one q=0 mediator can interact with two opposite-momentum pairs, rapidities +/- .2 and +/- .5. M=2cosh(.2), second pair mismatch 0.2151184191746096. One orientation per pair retained, equal coupling g for both; exact control suppresses the detuned pair. Initial A,D amplitudes ratio 1:.001, total initial energy 1, B empty. Time 0..150. Peak outer primary occupation (initial 9.80326913949e-7): exact control g=.4 unchanged; full g=.02 1.12124727226e-6; full g=.4 .835703080834. Max absolute full Hamiltonian drift 4.34e-10 and MR drift 2.15e-10 over three runs. Thus the exact local invariant breaks when a shared mediator couples off shell to an independent pair; this is an explicit coherent nonlinear control, not a universal threshold. Strong coupling need not be in a quantitatively valid weak-envelope regime. The control uses only a finite model, selected initial seed and parameters, and demonstrates possible redistribution, not a fundamental law or arithmetic spectrum. No laboratory validation.

## Reproduction (executed local script, equivalent whitespace and unused import removed)
```python
import numpy as np
from scipy.integrate import solve_ivp

def graph(rank,R):
    if rank==2:
        pts=[(i,j) for i in range(-R,R+1) for j in range(-R,R+1)]
        y=np.array([.4*(i+np.sqrt(2)*j) for i,j in pts]); steps=[(1,0),(0,1)]; strides=[.4,.4*np.sqrt(2)]
    else:
        pts=[(i,) for i in range(-2*R,2*R+1)]
        y=np.array([.4*i for i, in pts]); steps=[(1,),(2,)]; strides=[.4,.8]
    loc={p:i for i,p in enumerate(pts)}
    edges=[(u,loc[q],s) for u,p in enumerate(pts) for s,step in enumerate(steps) if (q:=tuple(a+b for a,b in zip(p,step))) in loc]
    u,v,s=np.array(edges).T; E=np.cosh(y); P=np.sinh(y); EB=E[u]+E[v]; PB=P[u]+P[v]; masses=2*np.cosh(np.array(strides)/2)
    assert np.max(abs(EB**2-PB**2-masses[s]**2))<1e-8
    return y,u,v,E,P,EB,PB

def run(rank,R,shape,tol):
    y,u,v,E,P,EB,PB=graph(rank,R); N=len(y); M=len(u); g=1/np.sqrt(E[u]*E[v]*EB); rng=np.random.default_rng(67)
    if shape=='compact':
        a=(abs(y)<.61).astype(complex); d=(abs(y-.15)<.48).astype(complex)
    elif shape=='power':
        a=(1+y*y)**(-1.25); d=(1+(y-.2)**2)**(-1.25)
    else:
        a=(rng.normal(size=N)+1j*rng.normal(size=N))*np.exp(-y*y/2); d=(rng.normal(size=N)+1j*rng.normal(size=N))*np.exp(-y*y/2)
    a=a/np.sqrt(2*np.dot(E,abs(a)**2)); d=d/np.sqrt(2*np.dot(E,abs(d)**2)); z0=np.r_[a,d,np.zeros(M)].astype(complex)
    def scatter(x,j):
        return np.bincount(j,x.real,minlength=N)+1j*np.bincount(j,x.imag,minlength=N)
    def rhs(t,z):
        a,d,b=np.split(z,[N,2*N]); w=g*b
        return 1j*np.r_[scatter(w*d[v].conj(),u)+scatter(w*d[u].conj(),v),scatter(w*a[v].conj(),u)+scatter(w*a[u].conj(),v),g*(a[u]*d[v]+a[v]*d[u])]
    sol=solve_ivp(rhs,(0,40),z0,t_eval=np.linspace(0,40,401),method='DOP853',rtol=tol,atol=tol*.03); assert sol.success
    a,d,b=np.split(sol.y,[N,2*N]); A,D,B=abs(a)**2,abs(d)**2,abs(b)**2
    I=A+D; np.add.at(I,u,B); np.add.at(I,v,B)
    err=np.max(abs(I-I[:,0,None])); energy=E@(A+D)+EB@B; momentum=P@(A+D)+PB@B
    mr=max(np.max(abs((A.sum(0)+B.sum(0))-(A[:,0].sum()))),np.max(abs((D.sum(0)+B.sum(0))-(D[:,0].sum()))))
    cubic=2*np.real(np.sum(g[:,None]*b.conj()*(a[u]*d[v]+a[v]*d[u]),axis=0)); ce=max(abs(cubic-cubic[0])); en=max(abs(energy-1)); pe=max(abs(momentum-momentum[0])); peak=(EB@B).max(); outside=np.max((A+D)[I[:,0]==0].sum(0)); assert max(err,mr,ce,en,pe)<1e-7 and outside<1e-24
    print(rank,R,shape,N,M,'peak',peak,'local',err,'MR',mr,'energy',en,'momentum',pe,'cubic',ce,'outside',outside)
    return peak

def shared_mediator(g,exact=False):
    E=np.cosh([.2,.5]); M=2*E[0]; gap=2*E-M; gvec=np.array([g,0 if exact else g]); w0=np.array([1,.001]); w0=w0/np.sqrt(2*np.dot(E,w0*w0)); z0=np.r_[w0,w0,0].astype(complex)
    def rhs(t,z):
        a,d,b=z[:2],z[2:4],z[4]; ph=np.exp(1j*gap*t)
        return 1j*np.r_[gvec*b*d.conj()*ph,gvec*b*a.conj()*ph,np.dot(gvec,a*d*ph.conj())]
    t=np.linspace(0,150,1501); sol=solve_ivp(rhs,(0,150),z0,t_eval=t,method='DOP853',rtol=1e-10,atol=1e-12); assert sol.success
    a,d,b=sol.y[:2],sol.y[2:4],sol.y[4]; A,D,B=abs(a)**2,abs(d)**2,abs(b)**2
    H=E@(A+D)+M*B-2*np.real(b.conj()*np.sum(gvec[:,None]*a*d*np.exp(-1j*gap[:,None]*t),axis=0)); err=max(abs(H-H[0])); mr=max(max(abs(A.sum(0)+B-A[:,0].sum())),max(abs(D.sum(0)+B-D[:,0].sum()))); peak=(A[1]+D[1]).max(); assert max(err,mr)<1e-8
    print('shared',g,exact,'gap',gap[1],'outer peak',peak,'initial',A[1,0]+D[1,0],'H',err,'MR',mr)
    return peak
if __name__=='__main__':
    for rank in [1,2]:
        for R in [3,6]:
            for shape in ['compact','power','random']:
                peak=run(rank,R,shape,1e-9)
                if rank==2 and R==6 and shape=='compact':
                    refined=run(rank,R,shape,1e-11); assert abs(peak-refined)<1e-7
    q=shared_mediator(.4,True); l=shared_mediator(.02); h=shared_mediator(.4); assert h>100*q and l<h
```

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact restricted model and executed finite certificate. P1/G1 remain open, no estimate on H beyond preceding archive, no RH closure. This is a decisive model-specific obstruction, not a general physical discovery; related quadratic invariant framework is established. RESUME HERE: derive the effective four-wave interaction from eliminating a virtual mediator far from resonance; check whether 1D equal-mass elastic kinematics still prohibits momentum redistribution and identify the first physically allowed channel that avoids the invariant. No arithmetic frequencies or fitted constants; independent measurements and controls.
