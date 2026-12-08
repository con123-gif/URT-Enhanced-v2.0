#!/usr/bin/env python3
"""Physical observables: orbit-restored flavour source, 2026-12-08T135356Z.
CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, conditional local source.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py ROOT
ROOT is repo root or final_selection/charged_native in the original
Cathedral_hidden_exchange_and_native_charge_2026-12-08.zip.
Python 3, numpy, scipy, sympy, networkx and original imports.

THEOREM. Let C be native unsigned face incidence, Pl its native dipole+
quadrupole projection, L,R orthonormal frames of the distinct real A5
triplets 3 and 3prime on the 12 vertices. The declared Q161 direct
nonlinear source is Y(s)=L^T diag(C^T (C Pl s)^2) R, square entrywise.
For any proper rotation g, Y(gs)=D3(g)Y(s)D3prime(g)^T by covariance of
incidence and projection. Thus for G=YY^T, K=Y^TY, any matrix spectral
function f and any A5-invariant probability measure on native histories,
E[f(G)] = tr(E[f(G)])/3 I and likewise K, by Schur's lemma (complexified
triplets irreducible). This holds on each orbit separately, including
degenerate spectral projectors grouped by eigenvalue. On a single orbit
with distinct squared singulars each spectral projector averages to I/3,
not a rank-one generation projector. For the 60 ground histories,
the known exact eigenvalues (107+-39 sqrt(5))/250 and 169/125 have
sum 276/125; their orbit-averaged Gram is (92/125)I, while the
averaged resolvent is (1/3) sum_i 1/(t+lambda_i) times I.
By strict scalar Jensen for t>0, the latter differs from the resolvent
of the averaged Gram (t+92/125)^-1 I. These two operations cannot
be interchanged. Full-rank residues at three local poles are not
evidence for three distinct fixed flavour directions. This does NOT
remove the three spectral peaks, rule out multiple physical pole
multiplets, or exclude relational mixing observables.

SCOPE. This is a local quenched source diagnostic, not a full moving
charged propagator or a dynamically derived vacuum measure. More
generally an actual A5-covariant propagator with invariant state and
equivariant family source/readout satisfies the same scalar two-point
constraint; applying that statement to the native charged join requires
proof of full covariance (including spin transport/Hopf phases and
grading) and the physical meaning of the family triplets. Symmetry
breaking or history-conditioned/relational observables remain possible.
Exact proof uses Schur, numeric checks on each of 12 actual native
orbits and both chiral Gram matrices; t=.1,1,10 are illustrative probes
not fitted coefficients. Single word anisotropy is a symmetry-breaking
control. No experimental inputs or desired Delta inserted into new
calculation; archived original imports print their own conditional
clock diagnostics, not used here. This does not fix the gauge coupling,
hidden reverse amplitude or species-selective interaction. It narrows
the next gap: determine whether actual native vacuum selection fixes an
orientation and distinguishes charged species, then derive gauge-invariant
pole projectors and mixing. Do not select a word to match observations.

PROVENANCE. STATE.md blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00;
docs/RESEARCH_STATE.md blob 91e1c96fdf5cc470174397d83fde377bc05685fd
(leading Q161 full-rank source and EW covariance sections, not whole
historical archive); original Q101 and Q124 SHA256 in executed output.
Seven requested packages materialized, reports inspected, prior physical
observables 115154Z and 125917Z checkpoints read. Sibling latest reports
hidden_selector commit 5922e121041bc58682c3acbccd99f1239a687121,
spectral_normalization d90abafd04daf10235fcdd4af3254bdae20ff15d,
geometric_transfer 077de788c2905aab1a7fa64e9d7476ff4f58ff4b read.
Recent ZIP title search returned no hits; direct named IDs and mounted
prior files recovered. AGENTS and protocol excerpts checked; no
registry/log changes under dedicated append-only authorization. Prior
species-blind insertion result 07e5f5e20613703c5ebcd71c4a5232c6675fb080.
No independent CI/review, no full historical audit or external validation.

EXACT CAPTURED STDOUT:
Ground state theorem: phi-centre gives 60, 30+30; robust 1<t<3: PASS
All five 190-cochain Hodge-Dirac Tr D²=720, Tr D⁴=3456: PASS
Full H64 source isometry and native 18/16 hidden energies: EXACT PASS
Moving chiral source: every minimal edge exactly ±8/√15, skew and zero divergence: EXACT PASS
Ground network 30+30 rectified icosahedron; charpoly λ^12(λ²+5)^4(λ²+8)^5: EXACT PASS
Spontaneous triplet contact spectrum: 1/2, (15±√5)/20 for ALL 60: PASS
golden epsilon 0.0032521976748036952 per-track delta 0.000135508236450153976
CONDITIONAL 24-step signed current: 0.00325219765489755466
CONDITIONAL 24-step entropy production: 8.81399137604988185e-07
Exact resolvent of iB: 12/z + 8z/(z²-5) + 10z/(z²-8)
Unitary 24-return trace: 12 + 8cos(√5 ε) + 10cos(2√2 ε)
PHYSICAL ARF STATUS: OPEN; no photon/fermion source-to-current identification
MOVING CATHEDRAL ARF CANDIDATE CERTIFICATE: PASS
Exact 444 Q(phi) source norm-square classes Counter({(np.int64(32), np.int64(-16)): 180, (np.int64(24), np.int64(-12)): 120, (np.int64(40), np.int64(-12)): 120, (np.int64(48), np.int64(-16)): 24})
All 1032 original charged Q96 links unitary+Ward, residual 4.010176434476845e-16 4.443370959115839e-16 minimum dot -0.3568220897730901
CPTP charge-preserving 444*96 Kraus instrument: conditional PASS
No singular charged axis at barrier; no physical time or 4D alpha claim
Q124 NATIVE CHARGED BARRIER EXTENSION: PASS
{"gram_isotropy": 1.1102230246251565e-15, "ground": 60, "ground_mean_gram": 0.7359999999999997, "ground_squared_singulars": [0.0791733955100323, 0.7768266044899679, 1.3519999999999968], "orbit_sizes": [12, 12, 30, 30, 30, 30, 30, 30, 60, 60, 60, 60], "orbits": 12, "projector_isotropy": 1.2133812473299107e-14, "resolvent_isotropy": 5.329070518200751e-15, "resolvents": [[0.1, 2.470122439291677, 1.1961722488038282], [1.0, 0.6382021117248343, 0.5760368663594471], [10.0, 0.09336546130637857, 0.09314456035767511]], "rotations": 60, "sha256": ["cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831", "8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298"], "single_word_anisotropy": 0.5558281719269916, "source_covariance": 4.440892098500626e-15, "states": 444}
PASS
"""
import sys,runpy,json,hashlib
from pathlib import Path
import numpy as np
import networkx as nx
from scipy.linalg import eigh
root=Path(sys.argv[1]); ar=root/'research_archive'
p=ar/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py'; q=ar/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py'
d=runpy.run_path(str(p)); b=runpy.run_path(str(q)); V=np.array(d['v'],float); assert np.allclose(V,b['xyz'])
C=np.array(d['C'],float); Pl=np.array(d['Pl'],float); P=np.array(d['P3v'],float); Pp=(np.eye(12)-np.array(d['Kv'],float))/2-P
L=eigh(P)[1][:,-3:]; R=eigh(Pp)[1][:,-3:]
masks=list(map(int,b['allowed'])); n=len(masks); idx={m:i for i,m in enumerate(masks)}; words=b['words'][masks]; E=b['H'][masks]; g=np.where(E<E.min()+1e-10)[0]
a=((words@Pl.T@C.T)**2)@C; Y=np.einsum('vi,xv,vj->xij',L,a,R); G=Y@Y.transpose(0,2,1); K=Y.transpose(0,2,1)@Y
N=nx.Graph(); N.add_nodes_from(range(12));N.add_edges_from(d['edges']); perms=[]
for m in nx.algorithms.isomorphism.GraphMatcher(N,N).isomorphisms_iter():
    perm=np.array([m[i] for i in range(12)]); O=np.linalg.lstsq(V,V[perm],rcond=None)[0]
    assert np.max(abs(V@O-V[perm]))<1e-12
    if np.linalg.det(O)>0: perms.append(perm)
assert len(perms)==60
err=0.; orbitsets=[set() for _ in masks]; character=[]
for perm in perms:
    M=np.eye(12)[:,perm]; U=L.T@M@L; W=R.T@M@R
    character.append([np.trace(U),np.trace(W)])
    ids=np.array([idx[(m&4096)|sum(((m>>i)&1)<<int(perm[i]) for i in range(12))] for m in masks]); assert np.max(abs(E[ids]-E))<1e-10
    for j,k in enumerate(ids): orbitsets[j].add(int(k))
    err=max(err,float(np.max(abs(Y[ids]-U@Y@W.T))))
assert err<1e-10
chars=np.array(character); assert np.max(abs(chars.T@chars/60-np.eye(2)))<1e-10
orbits=sorted(set(tuple(sorted(o)) for o in orbitsets)); assert sum(map(len,orbits))==444
iso=lambda x:float(np.max(abs(x-np.trace(x)*np.eye(3)/3)))
worst=0.; resolvent_worst=0.; spectral_worst=0.
for o in orbits:
    o=list(o)
    for matrices in (G,K):
        A=matrices[o]; worst=max(worst,iso(A.mean(0)))
        w,v=np.linalg.eigh(A); assert np.max(abs(w-w[0]))<1e-10
        # Degenerate eigenvalues must be grouped, not rank-one labels.
        for z in np.unique(np.round(w[0],9)):
            sel=np.abs(w-z)<1e-8; Pz=(v*sel[:,None,:])@v.transpose(0,2,1); spectral_worst=max(spectral_worst,iso(Pz.mean(0)))
        for t in (0.1,1.,10.):
            B=np.linalg.inv(A+t*np.eye(3)).mean(0);resolvent_worst=max(resolvent_worst,iso(B))
assert max(worst,resolvent_worst,spectral_worst)<1e-10
assert len(g)==60; ground=G[g]; vals=np.linalg.eigvalsh(ground[0]); assert abs(np.trace(ground.mean(0))/3-92/125)<1e-12
one=iso(ground[0]); assert one>0.1
# Compare quenched local resolvent with replacing the mass matrix by its mean.
row=[]
for t in (.1,1.,10.):
    B=np.linalg.inv(ground+t*np.eye(3)).mean(0); naive=np.linalg.inv(ground.mean(0)+t*np.eye(3)); assert np.trace(B-naive)>0
    row.append([t,float(np.trace(B)/3),float(np.trace(naive)/3)])
print(json.dumps(dict(sha256=[hashlib.sha256(x.read_bytes()).hexdigest() for x in (p,q)],states=n,ground=len(g),rotations=len(perms),orbits=len(orbits),orbit_sizes=sorted(map(len,orbits)),source_covariance=err,gram_isotropy=worst,projector_isotropy=spectral_worst,resolvent_isotropy=resolvent_worst,ground_squared_singulars=vals.tolist(),ground_mean_gram=float(np.trace(ground.mean(0))/3),single_word_anisotropy=one,resolvents=row),sort_keys=True));print('PASS')
