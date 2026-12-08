"""v61 bare A4 tensor sum and endpoint charge Ward audit. See report in docstring appended below.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/Newton_Cathedral_Full_v61.py
Requires numpy scipy; original source blob pinned. No target or new physical parameter.
"""
import hashlib, importlib.util, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
p=Path(sys.argv[1]); raw=p.read_bytes(); sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(); assert sha=='7d34dc24a88d2d809e2bab85c1a8073bf61ff94c'
spec=importlib.util.spec_from_file_location('v61',p); v=importlib.util.module_from_spec(spec);sys.modules[spec.name]=v;spec.loader.exec_module(v)
r,M=float(v.R_EXACT),float(v.M_EXACT); n=v.N-1
rec=v.microscopic_response_wall_certificate(); assert all(rec['checks'].values())
g,g5=v.gamma_matrices(); I=np.eye(4); roots=v.a4_roots(); roots=np.array([a for a in roots if next(x for x in a if x)!=-1]); assert roots.shape==(10,5)
# orthonormal A4 hyperplane basis; both usual Clifford normalizations are controls
basis=np.linalg.qr(np.eye(5)[:,:4]-np.eye(5)[:,4,None])[0]; coords=roots@basis
print('blob',sha,'r M',r,M,'E(pi)',8*r-M)
assert v.M_EXACT>0 and 8*v.R_EXACT-v.M_EXACT>2
paths={k:np.array((x['factors']+[1.]*n)[:n]) for k,x in rec['primitive_paths'].items()}
wall={k:np.linalg.svd(np.diag(l)-np.diag(np.ones(n-1),1),compute_uv=False) for k,l in paths.items()}
expected=2*np.sin((2*np.arange(1,n+1)-1)*np.pi/(4*n+2)); assert np.max(abs(np.sort(wall['t'])-expected))<1e-14
counts={k:int(np.sum((s>M)&(s<8*r-M))) for k,s in wall.items()}; assert counts['t']==9
print('crossing levels per carrier',counts,'color-weighted',3*sum(counts[k] for k in ('u','c','t','d','s','b'))+sum(counts[k] for k in ('e','mu','tau','nu1','nu2','nu3')))
# Direct native-root Fourier matrix checks for two explicitly conditional gamma scales.
for scale in [1.,1/np.sqrt(2)]:
    G=np.einsum('ja,abc->jbc',coords*scale,np.array(g)); maxerr=0.; minslope=np.inf
    def h(t):
        phase=t*roots[:,0]; return g5@((r*np.sum(1-np.cos(phase))-M)*I+1j*np.einsum('j,jab->ab',np.sin(phase),G))
    c2=np.linalg.norm(np.sum(coords[roots[:,0]==1],axis=0)*scale)**2
    def E(t):return np.sqrt((4*r*(1-np.cos(t))-M)**2+c2*np.sin(t)**2)
    for t in np.linspace(0,np.pi,129):
        H=h(t);maxerr=max(maxerr,np.linalg.norm(H@H-E(t)**2*I));assert np.linalg.norm(H-H.conj().T)<1e-13
    for s in expected[expected>M]:
        t=brentq(lambda t:E(t)-s,0,np.pi,xtol=1e-14); D=np.diag([s,-s]); H=np.kron(h(t),np.eye(2))+np.kron(I,D)
        assert np.min(abs(np.linalg.eigvalsh(H)))<1e-12
        x=1-np.cos(t); slope=abs(((2*c2-8*r*M)+2*((4*r)**2-c2)*x)*np.sin(t)/(2*s));minslope=min(minslope,slope)
    assert maxerr<1e-12 and minslope>0
    print('root gamma scale',scale,'Clifford square error',maxerr,'minimum crossing slope',minslope)
# Original isolated active wall after removing unused endpoints, charge scalar on each species.
# Uniform temporal potential shifts spectral argument. Exact Schur derivative Ward tested away from poles.
err=0.; chargeerr=0.; checks=0
for name,l in paths.items():
    A=np.diag(l)-np.diag(np.ones(n-1),1); D=np.block([[np.zeros((n,n)),A.T],[A,np.zeros((n,n))]])
    e=[0,2*n-1]; i=[j for j in range(2*n) if j not in e]; EE=D[np.ix_(e,e)]; EI=D[np.ix_(e,i)]; II=D[np.ix_(i,i)]
    q=2/3 if name in ('u','c','t') else -1/3 if name in ('d','s','b') else 0 if name.startswith('nu') else -1
    def S(z):return EE-z*np.eye(2)-EI@np.linalg.solve(II-z*np.eye(len(i)),EI.T)
    for z in [-.13,-.03,0.,.03,.13]:
        X=np.linalg.solve(II-z*np.eye(len(i)),EI.T); Z=np.eye(2)+X.T@X; R=np.linalg.cholesky(Z); C=np.linalg.solve(R,Z)@np.linalg.inv(R.T);chargeerr=max(chargeerr,np.linalg.norm(q*C-q*np.eye(2)))
        step=1e-6; err=max(err,np.linalg.norm((S(z-q*step)-S(z+q*step))/(2*step)-q*Z)/max(1,np.linalg.norm(q*Z)));checks+=1
assert err<1e-6 and chargeerr<1e-12
print('uniform scalar vertex checks',checks,'max relative derivative error',err,'normalized charge error',chargeerr)
print('ALL ASSERTIONS PASSED')

# PROOF AND SCOPE (2026-12-08 14:27 UTC)
# v61 explicit_local_hamiltonian_certificate gives the quadratic block
# gamma5 D_W(A4) tensor I + I tensor D_wall. Freeze flat links; omit H_Y,
# gauge/scalar/heavy interactions and transfer weights. This is a diagnostic
# of the written tensor sum, NOT the physical full positive-transfer spectrum.
# On A4 let p have coordinate phases (t,0,0,0), with the fifth phase zero.
# Exactly four positive roots have nonzero phase t. For Euclidean Clifford
# root contraction Gamma, write c^2=||sum of the four root vectors||^2 in
# its normalization. Then eigenvalues of gamma5 D_W are +/- E, each twice,
# E^2=(4r*(1-cos t)-M)^2+c^2 sin^2 t. Hence E(0)=M and
# E(pi)=8r-M=2.053123687281028>2 (exact rational inequality).
# Active top wall has all transmissions 1 and 12 singular levels
# s_k=2 sin((2k-1)pi/50), k=1..12. Nine (k>=4) satisfy M<s_k<2.
# This last comparison can also use sin x between x-x^3/6 and x for
# x=7pi/50 and 5pi/50, with 3.14<pi<22/7. For each such level E=s_k
# by continuity. E^2-s_k^2 is quadratic in x=1-cos t, negative at x=0
# and positive at x=2, so a crossing is simple and has nonzero derivative
# in t in (0,pi). Implicit function theorem gives a local codimension-one
# zero-energy sheet in continuous 4D Bloch momentum. These are spectral
# zero sheets, not a claim about a physical Fermi surface in 3D spacetime.
# This follows because commuting tensor factors ADD their eigenvalues;
# they do not produce sqrt(E^2+s_k^2). The latter would require a different
# anticommuting grading. No such modification is selected here. The
# conclusion is independent of the Clifford root scale; two conventions
# are numerical controls, not a claim to recover the v54 gamma convention.
# The original finite 13^4 cell need not hit the continuous sheets exactly.
# The diagnostic does not include H_Y or establish any interacting gap,
# physical pole, common metric, instability of the filled vacuum, or continuum.
#
# ENDPOINT WARD THEOREM: On a fixed charge sector q, let S(z)=D_EE-zI-
# D_EI(D_II-zI)^(-1)D_IE for real z outside internal spectrum.
# -S'(z)=Z=I+X^*X, X=(D_II-zI)^(-1)D_IE. Uniform temporal minimal scalar
# potential shifts z->z-q A0. Its exact vertex is q Z. After congruence
# by Z^(-1/2), vertex is q I, identically at every such z, including pole
# residues when the eliminated block is regular. This is the integrated
# charge identity, not finite-momentum form factors or vacuum polarization.
# The terminal mixing is charge-preserving and can be removed by a unitary
# on its last row. The active sector reduction is the previous checkpoint
# 20261208T132942Z, blob ef2c6ac76eb8c9268b86e2b622312c034892154c.
# This mechanism cannot justify dividing the physical inverse coupling by 64
# via endpoint wavefunction normalization. It does not rule out screening by
# new dynamics or a genuinely derived different charge/current representation.
#
# PROVENANCE: original v61 path research_archive/2026-10-17_original_oct08_source/
# canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py (blob checked above).
# Read AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, team STATE
# dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE
# 91e1c96fdf5cc470174397d83fde377bc05685fd; seven Dec 8 source package reports
# and native source inspected. Manager 141634Z REPORT blob
# 447eba3f4851400054eecf69b6f1405cd478c044; gauge_pole 141900Z and
# spectral_normalization 133506Z read. Private title search missed recent
# checkpoint ZIPs; prior public continuum certificate recovered instead.
# Full historical recovery and independent CI/review not completed.
# No external targets or new fitted constants; existing rail factors retained
# conditionally in multi-carrier checks. The top-level obstruction uses none.
# NEXT: derive gauged H_Y including its quadratic background and complete
# transfer current; test if a native anticommuting kinetic structure emerges.
# No RH work, original files or physical gates changed.
#
# EXACT CAPTURED STDOUT (local execution):
# blob 7d34dc24a88d2d809e2bab85c1a8073bf61ff94c r M 0.355508034923519 0.790940592107124 E(pi) 2.053123687281028
# crossing levels per carrier {'u': 9, 'c': 8, 't': 9, 'd': 9, 's': 9, 'b': 8, 'e': 9, 'mu': 9, 'tau': 8, 'nu1': 10, 'nu2': 10, 'nu3': 9} color-weighted 211
# root gamma scale 1.0 Clifford square error 1.4291903003978456e-14 minimum crossing slope 1.605749841697438
# root gamma scale 0.7071067811865475 Clifford square error 1.0679789065271566e-14 minimum crossing slope 1.0981624197972384
# uniform scalar vertex checks 60 max relative derivative error 2.3717575789325103e-08 normalized charge error 4.083245109443799e-14
# ALL ASSERTIONS PASSED
