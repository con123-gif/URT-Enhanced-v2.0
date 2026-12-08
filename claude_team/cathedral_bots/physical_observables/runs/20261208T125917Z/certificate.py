#!/usr/bin/env python3
"""Species-blind moving Yukawa obstruction — local test, 2026-12-08.
Proof: Q125 uses real wedge weights times i. In paired spin frames
v_- = i sigma_2 conjugate(v_+), SU(2) pseudoreality gives
H_-=-conj(H_+), H_R=-conj(H_R).
For real history-dependent generation vertex F and any real common t, set
A=H_+ tensor I3, B=H_- tensor I3, D=H_R tensor I3,
U=[[A,tF],[tF^T,D]], W=[[B,tF],[tF^T,D]], Z=diag(I,-I).
Then W=-Z conj(U) Z; W^2=Z conj(U^2) Z. All squared spectra match.
Same-spin species (u,nu) and (d,e) have identical blocks before colour
multiplicity, even for a complex common vertex. This excludes a common
real generation-dependent insertion as a source of different species
internal squared spectra at zero gauge background, even for arbitrary
real linear combinations of fiveplet and hidden-quartet source maps.
This extends the generation-identity result to full history-dependent
mixing. The tested vertex is the declared Q161 nonlinear face-to-vertex
candidate, not a derived physical interaction. Its insertion need not
preserve the original Q161 grading; no physical pole mass asserted.
Different scalar coefficients can change full moving spectra but do
not change local singular ratios or left singular frames. The theorem
does not exclude genuinely species-dependent, complex or interacting
background-field terms. No observed masses or target Delta inserted
in this new certificate; inherited original imports retain their
declared constants. Controls t=0,0.5,1,2 are not physical fits.
Source provenance: Q125 SHA256
3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943.
Claude STATE blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00;
RESEARCH_STATE blob 91e1c96fdf5cc470174397d83fde377bc05685fd,
Q161 direct face-vertex generation, full EW covariance, hidden
quartet isometry. Prior source-interaction and spectral-normalization
worker reports consulted; no archive edits. Guessed paths to hidden
quartet standalone certificate returned 404; not rerun.
Reproduce: from repository root create a temporary directory ROOT
with final_selection/charged_native as a symlink to that repo root
(or use the original source archive layout). Then run
OPENBLAS_NUM_THREADS=1 python certificate.py ROOT
with numpy, scipy, sympy and original source dependencies.
All local assertions passed; external CI and independent review pending.
No gate closure. Next: derive a species-sensitive source interaction
that distinguishes e from d while maintaining full electroweak covariance,
not another common scalar or common real vertex. EM and hidden transfer
prerequisites remain open.
"""
import sys,runpy,hashlib,json
from pathlib import Path
import numpy as np
import scipy.sparse as ss
from scipy.linalg import eigh
root=Path(sys.argv[1]).resolve()
source=root/'final_selection/charged_native/research_archive/2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
d=runpy.run_path(str(source)); old=d['old']; S=np.asarray(d['S']); n=len(S); assert n==444
V=np.array(old['v'],float); P=np.array(old['P3v'],float); C=np.array(d['C'],float); Pl=np.array(d['Pl'],float)
# Complementary 3' projector in the odd antipodal subspace.
K=np.array(old['Kv'],float); Pp=(np.eye(12)-K)/2-P
assert np.linalg.norm(P@Pp)<1e-12
L=eigh(P)[1][:,-3:]; R=eigh(Pp)[1][:,-3:]
words=np.array([s for x,s in d['states']]); f=(words@Pl.T@C.T)**2; a=f@C
Y=np.einsum('vi,xv,vj->xij',L,a,R)
sv=np.linalg.svd(Y,compute_uv=False); ranks=np.sum(sv>1e-9,axis=1)
# Paired spin frames: C_2 conjugation, exact SU(2) pseudoreality.
plus=np.array([eigh(s)[1][:,1] for s in S]); J=np.array([[0,1],[-1,0]])
minus=plus.conj()@J.T
assert np.max(abs(np.einsum('xij,xj->xi',S,minus)+minus))<1e-12
Hp=np.zeros((n,n),complex); Hm=Hp.copy(); Hr=Hp.copy()
for i,j,_ in d['links']:
    U=(np.eye(2)+S[i]@S[j])/np.sqrt(2*(1+d['axis'][i]@d['axis'][j])); p,q=d['jfield'][i,j]; w=float(p)+np.sqrt(5)*float(q)
    for H,z in ((Hp,np.vdot(plus[i],U@plus[j])),(Hm,np.vdot(minus[i],U@minus[j])),(Hr,1)):
        H[i,j]=1j*w*z; H[j,i]=H[i,j].conjugate()
assert np.max(abs(Hm+Hp.conj()))<1e-12 and np.max(abs(Hr+Hr.conj()))==0
A=ss.kron(ss.csr_matrix(Hp),ss.eye(3),format='csr'); B=ss.kron(ss.csr_matrix(Hm),ss.eye(3),format='csr'); D=ss.kron(ss.csr_matrix(Hr),ss.eye(3),format='csr'); F=ss.block_diag(list(Y),format='csr')
# Native spin transport does not make the source covariantly constant.
# Compare generation operator on right and on left in their actual frames.
# Offdiagonal support from source Y vs history edge hopping.
comm=D@F-F@D; intertw=A@F-F@D
norm=lambda x:float(np.linalg.norm(x.data))
assert norm(comm)>1 and norm(intertw)>1
# Two full conditional chiral operators on 444 x 3 x 2. Unit controls, not physical coefficients.
rows=[]
for t in (0,0.5,1,2):
    U=ss.bmat([[A,t*F],[t*F.T,D]],format='csr'); W=ss.bmat([[B,t*F],[t*F.T,D]],format='csr'); Z=ss.diags(np.r_[np.ones(3*n),-np.ones(3*n)],format='csr')
    err=norm(W+Z@U.conjugate()@Z); assert err<1e-10
    # Squared full internal operators: exact conjugation, tested independently by moments.
    UU=U@U; WW=W@W; err2=norm(WW-Z@UU.conjugate()@Z); assert err2<1e-8
    m1=float(UU.diagonal().real.sum()); m2=float(np.sum(abs(UU.data)**2)); n1=float(WW.diagonal().real.sum()); n2=float(np.sum(abs(WW.data)**2))
    assert abs(m1-n1)<1e-8 and abs(m2-n2)<1e-6
    rows.append(dict(t=t,conjugacy_residual=err,squared_residual=err2,trace_mass_squared=m1,trace_mass_fourth=m2))
# Ground spectrum cross-check (all actual Q124 ground words, including centres).
energies=d['charge']['H'][d['masks']]; g=np.flatnonzero(abs(energies-min(energies))<1e-10)
expect=np.sort([np.sqrt((107-39*np.sqrt(5))/250),np.sqrt((107+39*np.sqrt(5))/250),13*np.sqrt(5)/25])[::-1]
assert np.max(abs(sv[g]-expect))<1e-10
res=dict(source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),n=n,ground_count=len(g),ground_singular_values=expect.tolist(),rank_counts={str(k):int(sum(ranks==k)) for k in range(4)},real_source_commutator_Fro=norm(comm),spin_source_intertwiner_Fro=norm(intertw),rows=rows)
print(json.dumps(res,indent=2));print('PASS')

# Captured new certificate output (original imports' 1032 Ward and 528-link
# gauge covariance assertions also passed):
"""
{
  "source_sha256": "3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943",
  "n": 444,
  "ground_count": 60,
  "ground_singular_values": [
    1.1627553482998907,
    0.8813776741499453,
    0.28137767414994524
  ],
  "rank_counts": {
    "0": 0,
    "1": 24,
    "2": 0,
    "3": 420
  },
  "real_source_commutator_Fro": 458.9534611863896,
  "spin_source_intertwiner_Fro": 498.50710048087956,
  "rows": [
    {
      "t": 0,
      "conjugacy_residual": 3.041443767332858e-14,
      "squared_residual": 7.397297291742771e-13,
      "trace_mass_squared": 326397.61488382844,
      "trace_mass_fourth": 86044727.96282509
    },
    {
      "t": 0.5,
      "conjugacy_residual": 3.041443767332858e-14,
      "squared_residual": 7.400890512312142e-13,
      "trace_mass_squared": 326991.3128341192,
      "trace_mass_fourth": 86309711.41113222
    },
    {
      "t": 1,
      "conjugacy_residual": 3.041443767332858e-14,
      "squared_residual": 7.412000306492584e-13,
      "trace_mass_squared": 328772.40668499155,
      "trace_mass_fourth": 87108093.18435188
    },
    {
      "t": 2,
      "conjugacy_residual": 3.041443767332858e-14,
      "squared_residual": 7.461688855279207e-13,
      "trace_mass_squared": 335896.7820884811,
      "trace_mass_fourth": 90353091.70170437
    }
  ]
}
PASS
"""
# Numerical ranks use 1e-9 threshold, not exact rank certificates.
# DF-FD uses a selected common frame; AF-FD is the source intertwiner
# residual in the specified paired spin gauge. Neither is a physical mass.
