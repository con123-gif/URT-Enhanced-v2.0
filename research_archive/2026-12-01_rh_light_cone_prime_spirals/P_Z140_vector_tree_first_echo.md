# P-Z140 — 2026-12-07 — unavoidable first echo from locally matched vector-string hierarchy

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped linear-wave obstruction). P1/G1 OPEN. Manager audit requested. Previous P-Z139 commit 14f5f2dd4dbcac17bdf56118dad6f4ed43b2c7d6 read including derivation and replay; scalar P-Z138 58b26b499460231b6eaff8a66941f88d2f5709f4 not overturned. AGENTS, opening RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD d120d99b through M148, ZERO_EXCLUSION 9dcabf1b checked. Old Cathedral CI PASS 8f6f8c7 is unrelated. Recovered recent conversation confirms P-Z139 and proposed hierarchy test; no identical first-echo result recovered. Full historical transcripts and all auxiliary records not checked. Separate project, previous records untouched. No priority claim.

## Exact physical prediction

Take three identical tensile Hookean elastic strings per junction as in P-Z139. In material length coordinate the longitudinal wave speed is c_L=sqrt(E/rho), transverse c_T=r c_L, r=sqrt((lambda-1)/lambda). All junctions massless, static equal tension and 120-degree fork; each port has energy-normalized amplitudes in an orthonormal physical polarization basis with impedance eigenvalues proportional to (1,r,r). Each junction S=2 B^T(BB^T)^(-1)B-I is reciprocal and energy conserving. Here B concatenates the three rotated square roots of impedance tensors. Matched stretch lambda=9/8, r=1/3. Three junctions: root fork, each child edge of material length L_i terminating in a second fork, with four outgoing semi-infinite terminal leads. At the child nodes one can rotate the fork plane independently around the incoming edge, by psi_i relative to the root plane. Static equal-tension vector balance still holds locally in three dimensions. Assume no nonlocal string contact, bending, damping, mass or additional junctions; boundary geometry and stretch are prepared. The input and output are measured at the root, with the same energy-normalized longitudinal basis. Every edge uses the same physical velocity basis at either end (no arbitrary sign changes).

At r=1/3 the root longitudinal amplitude has zero direct reflection. It sends one quarter of incident power into each child L and one quarter into each child in-plane T mode, as follows by the projector formula (or longitudinal matching and equal symmetry split). The second fork reflects no incident L, and its reflection matrix on the transverse subspace is negative definite, eigenvalues -2/3 (in plane), -1/3 (normal). These follow from the total node impedance along the three principal axes; in units A sqrt(E rho), it is diagonal (2,2,1) at the matched Y. The incident port's own impedances are (1,1/3,1/3). In an unrotated incoming-edge frame its reflection on T is -I/3 - P_plane/3, rotated by psi. Propagation delays are L_i/c_L and L_i/c_T, identical for both transverse polarizations. Reciprocity means the root receiver L uses the transpose of its original injection vector.

For a unit incident L impulse, the earliest reflected signal at the root must traverse a transverse edge twice: direct reflection and all L roundtrip reflections vanish. The earliest nonzero L echo is at t*=6 min(L_i)/c_L. Its coefficient is exactly

    a_L(t*) = - sum_{i: L_i=min L} (1+cos(psi_i)^2)/12.

Proof: for each first-return edge, the root sends a transverse vector v_i of norm 1/2 in its plane; the return-to-L scalar is v_i^T R_i v_i, giving -(1+cos²psi_i)/12. All other possible return paths take additional positive delays after the first return. No relative twist can cancel the leading L echo because every term has the same strictly negative sign. All-L paths cannot produce any first return. For equal lengths the power fraction in the first L echo is between 1/36 and 1/9, even though all three local L reflection coefficients vanish. If only one edge is shortest, its isolated first L echo fraction is between 1/144 and 1/36. No time or frequency parameter was selected against arithmetic data. Same result holds for a finite duration incident pulse short enough to resolve distinct delays. It is a coherent amplitude result, not an incoherent summation of reflected powers. These bounds refer to the L component only; other polarizations may return as well.

For laboratory testing, measure c_L,c_T and each edge's travel times, use equal lightweight stretched cords with child fork planes adjustable from parallel to orthogonal, and excite root L with pulse duration shorter than echo spacing. At equal length predict L echo power 11.111% when both planes parallel and 2.778% when both are orthogonal. Detune r away from 1/3 to produce direct L reflection (1-3r)/(3+3r). Use matched-load terminal leads or time window before termination returns. Real cord dispersion, twist-induced birefringence, junction inertia, damping, finite pulse bandwidth and preload may modify these results; estimate those independently. The controlled twist prediction shows why single-junction matching does not propagate to global L transparency. It is a scoped mechanical obstruction, not a falsification of the broader physical-law hypothesis. No prime-log spectrum emerged or was put in, and no decay-tail estimate follows. Distinct physical time is not arithmetic T.

## Executed numerical certificate

Local container Python/NumPy, 216 configurations (72 each at r=1/3,1/2,1/4), uniform, linear power-law length-ratio and seeded randomized lengths, randomized independent fork rotations. Two extra exact-angle checks. Each uses 450 time steps of coherent impulse propagation on the finite network, exact delay grid in units L0/c_L (integer material lengths and reciprocal integer r), orthogonal junction matrices, simultaneous arrivals summed before scattering. Energy ledger includes outgoing root and terminal energy plus internal waves still in transit. All assertions passed. Maximum first matched L amplitude discrepancy 2.220446049250313e-16; max total ledger error 2.220446049250313e-15; max local energy error 2.220446049250313e-16. For 45 unequal-shortest matched cases first L power range .006944535097079683 to .027777442426372617; for 27 equal-length matched cases .029515368673839863 to .09411009371946731. Extra parallel and orthogonal cases give amplitudes -.33333333333333326 and -.16666666666666655; powers .11111111111111106 and .027777777777777738. No independent PDE discretization, finite-band experimental pulse, laboratory data or CI verification. Lengths, rotations, strains, seed and preparation chosen as controls, not derived universal constants. The sampled configurations are not an exhaustive proof; exact bound proved above.

Replay (equivalent formatting to executed /tmp/pz140.py, comments clarified):

~~~python
import numpy as np
rng=np.random.default_rng(140)

def basis(u,v): return np.column_stack((u,v,np.cross(u,v)))
def scat(Q,r):
    B=np.concatenate([q*np.sqrt([1,r,r]) for q in Q],axis=1)
    return 2*B.T@np.linalg.solve(B@B.T,B)-np.eye(9)
def fork(Q,psi,r):
    u,v,w=Q.T; v=np.cos(psi)*v+np.sin(psi)*w
    q=[]
    for sign in [-1,1]:
        a=0.5*u+sign*np.sqrt(3)/2*v
        b=-sign*np.sqrt(3)/2*u+0.5*v
        q.append(basis(a,b))
    return scat([Q]+q,r),q

def simulate(r,lengths,twists,N=450):
    root,Q=fork(np.eye(3),0,r)
    children=[fork(q,p,r)[0] for q,p in zip(Q,twists)]
    ds=np.array([[l,round(l/r),round(l/r)] for l in lengths],int)
    assert np.allclose(ds[:,1],np.array(lengths)/r)
    inc=np.zeros((N,3,9)); out=np.zeros_like(inc); inc[0,0,0]=1
    err=0.; external=0.
    for t in range(N):
        for j,S in enumerate([root]+children):
            a=inc[t,j]; b=S@a; out[t,j]=b
            err=max(err,abs(a@a-b@b))
            external+=b[:3]@b[:3] if j==0 else b[3:]@b[3:]
            for k in range(2) if j==0 else range(1):
                edge=k if j==0 else j-1
                src=3+3*k if j==0 else 0
                dest=0 if j==0 else 3+3*edge
                node=edge+1 if j==0 else 0
                for pol in range(3):
                    t2=t+ds[edge,pol]
                    if t2<N: inc[t2,node,dest+pol]+=b[src+pol]
    pending=0.
    for j in range(3):
        for k in range(2) if j==0 else range(1):
            edge=k if j==0 else j-1; src=3+3*k if j==0 else 0
            for pol in range(3): pending+=np.sum(out[N-ds[edge,pol]:,j,src+pol]**2)
    assert abs(external+pending-1)<2e-12
    assert err<2e-13
    return out[:,0,:3],abs(external+pending-1),err

maxfirst=maxledger=maxlocal=0.; count=0; bounds=[]
for profile in ['uniform','power','random']:
    for j in range(24):
        lengths=[4,4] if profile=='uniform' else [2,2*(j+2)] if profile=='power' else rng.integers(2,17,2).tolist()
        twists=rng.uniform(0,2*np.pi,2)
        for r in [1/3,1/2,1/4]:
            o,ledger,local=simulate(r,lengths,twists)
            maxledger=max(maxledger,ledger);maxlocal=max(maxlocal,local);count+=1
            if r==1/3:
                t=6*min(lengths); idx=np.array(lengths)==min(lengths)
                pred=-np.sum((1+np.cos(twists[idx])**2)/12)
                assert np.max(abs(o[:t]))<2e-13
                er=abs(o[t,0]-pred);maxfirst=max(maxfirst,er);assert er<2e-13
                bounds.append((sum(idx),o[t,0]**2))
            else:
                pred=(1-3*r)/(3+3*r);assert abs(o[0,0]-pred)<2e-13
for psi in [0,np.pi/2]:
    o,_,_=simulate(1/3,[4,4],[psi,psi])
    print('equal lengths twist',psi,'first L echo',o[24,0],'power',o[24,0]**2)
print('configurations',count,'time steps per configuration',450,'max first amplitude error',maxfirst,'max total ledger error',maxledger,'max local error',maxlocal)
for n in [1,2]:
    vals=[v for k,v in bounds if k==n]; print('matched cases',n,len(vals),'power range',min(vals),max(vals))
~~~

RESUME HERE: local matching is not compositional even under arbitrary reciprocal rotations of ideal equal-material fork planes. Next distinct attempt: examine whether independently generated dispersion or polarization-dependent propagation can create a transparent subspace with robust spectral signatures, or whether causality prevents cancellation of earliest returns under passive local dynamics. Avoid further arbitrary cavity or rotor sweeps. No arithmetic tail estimate paid; no substantial new fundamental discovery, no routine notification. Manager audit requested.
