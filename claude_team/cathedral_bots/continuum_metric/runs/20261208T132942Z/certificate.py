"""Audit the isolated v61 response-wall pole, not the full H_local.
Run: OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/Newton_Cathedral_Full_v61.py
Requires numpy. Source: v61 blob 7d34dc24a88d2d809e2bab85c1a8073bf61ff94c,
research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py.
No experimental input or new physical parameter. Existing rail inputs conditional.

Proof: remove the zero first row and zero last column of the original
13-site lower-bidiagonal A_wall. Its active block decomposes into 24 scalar
n=12 matrices A=diag(l)-superdiag(1), up to unitary signs and the final
row rotation removing the terminal unitary mixing. The positive spectrum
of the isolated canonical Hermitian wall Hamiltonian is the singular
spectrum of A. The unused mirror endpoints and external kinetic or
interaction terms are not tested.

Static endpoint mass p=prod l_i. Define pre_i=prod_{k<i} l_k,
suf_j=prod_{k>j} l_k and B_ij=pre_i*suf_j for i<=j, zero otherwise.
Direct multiplication gives AB=BA=pI; hence smallest singular value
m=p/||B||_2. The first row and last column bound the norm from below by
max(sqrt(ZL),sqrt(ZR)), ZL=sum pre_i^2, ZR=sum suf_j^2. Entrywise
domination by pre*suf bounds it above by sqrt(ZL*ZR).
For the dynamical Schur complement of D-zI, its coefficient of -z is
I+D_EI D_II^{-2} D_IE, i.e. the Gram of the harmonic extension.
The two active endpoint coefficients are exactly ZL and ZR.
The internal block is invertible (unit triangular diagonal).
Zero-frequency elimination does not preserve canonical normalization.
For the top path all l=1, so the difference equation for A*A has
eigenvalues 2-2cos((2k-1)pi/(2n+1)), k=1..n; the lowest positive
energy is 2sin(pi/(4n+2)), not the static product 1.
Relative pole/static ratios depend on the carrier, so a single energy
calibration cannot repair them in the isolated canonical interpretation.

This does not invalidate the exact static Schur identity and does not
rule out a different fully specified interacting H_local, mirror
interactions or independently derived kinetic terms. No common metric
or physical gate closure claimed. Next: derive the actual gauged
spectral Schur complement and finite-transfer current correlator with
these residues; do not equate static endpoint operators with poles.
Source notes: read team STATE.md blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00,
leading RESEARCH_STATE.md blob 91e1c96fdf5cc470174397d83fde377bc05685fd,
manager report 20261208T130815Z and seven Dec 8 package reports. Prior
continuum checkpoint search unsuccessful; prior pole bound not rerun.
Initial AB/p numerical test was ill-conditioned at tiny p; use
componentwise backward-error check. Full spectrum comparison is
absolute, not tiny-pole relative certification. No independent CI.
"""
import hashlib, importlib.util, sys
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]); raw=p.read_bytes()
sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
assert sha=='7d34dc24a88d2d809e2bab85c1a8073bf61ff94c',sha
spec=importlib.util.spec_from_file_location('v61',p); v=importlib.util.module_from_spec(spec);sys.modules[spec.name]=v;spec.loader.exec_module(v)
r=v.microscopic_response_wall_certificate(); assert all(r['checks'].values())
n=v.N-1; print('source blob',sha,'active wall length',n)
print('name static_product isolated_pole pole/static ZL ZR pole_ratio/static_ratio')
rows={}
for name, rec in r['primitive_paths'].items():
    l=np.array(rec['factors']+[1.]*(n-len(rec['factors'])))
    prod=np.prod(l); pre=np.r_[1.,np.cumprod(l)]; suf=np.r_[np.cumprod(l[::-1])[::-1],1.]
    B=np.triu(np.outer(pre[:-1],suf[1:])); norm=np.linalg.norm(B,2)
    m=prod/norm; zl=np.dot(pre[:-1],pre[:-1]); zr=np.dot(suf[1:],suf[1:])
    A=np.diag(l)-np.diag(np.ones(n-1),1)
    assert np.all(np.abs(A@B-prod*np.eye(n))<=1e-14*(np.abs(A)@np.abs(B)+prod*np.eye(n)))
    assert np.all(np.abs(B@A-prod*np.eye(n))<=1e-14*(np.abs(B)@np.abs(A)+prod*np.eye(n)))
    assert norm>=max(np.sqrt(zl),np.sqrt(zr))-1e-12
    assert norm<=np.sqrt(zl*zr)+1e-12
    if prod>1e-10:
        direct=np.linalg.svd(A,compute_uv=False)[-1]
        assert abs(direct/m-1)<1e-6
    rows[name]=(prod,m,zl,zr)
pt,mt,*_=rows['t']; assert abs(mt-2*np.sin(np.pi/(4*n+2)))<1e-14
for name,(prod,m,zl,zr) in rows.items():
    print(f'{name:4} {prod:.12g} {m:.12g} {m/prod:.12g} {zl:.12g} {zr:.12g} {(m/mt)/(prod/pt):.12g}')
names=[x for x in ['u','c','t','d','s','b'] for _ in range(3)]+['e','mu','tau','nu1','nu2','nu3']
U=v.response_yukawa_matrices()['mixing_holonomy']; assert np.linalg.norm(U.conj().T@U-np.eye(24))<1e-12
full=np.zeros((24*n,24*n),complex)
for j in range(n):
    l=np.array([ (r['primitive_paths'][x]['factors']+[1.]*n)[j] for x in names ])
    full[24*j:24*(j+1),24*j:24*(j+1)]=np.diag(l) if j<n-1 else -U
    if j<n-1: full[24*j:24*(j+1),24*(j+1):24*(j+2)]=-np.eye(24)
expected=[]
for x in names:
    l=np.array((r['primitive_paths'][x]['factors']+[1.]*n)[:n]); assert l[-1]==1.
    expected.extend(np.linalg.svd(np.diag(l)-np.diag(np.ones(n-1),1),compute_uv=False))
err=np.max(np.abs(np.sort(expected)-np.sort(np.linalg.svd(full,compute_uv=False))))
assert err<1e-12
print('full active block singular spectrum max absolute error',err)
print('all assertions passed')

# Executed output 2026-12-08:
# source blob 7d34dc24a88d2d809e2bab85c1a8073bf61ff94c active wall length 12
# name static_product isolated_pole pole/static ZL ZR pole_ratio/static_ratio
# u    1.23921321233e-05 3.73632106482e-06 0.301507523293 1.0000247858 11.0000061961 2.40090005269
# c    0.00746756952126 0.00215549045155 0.288646854296 1.00061341054 12 2.29849073124
# t    1 0.125581039059 0.125581039059 12 12 1
# d    2.77617324442e-05 8.36788479722e-06 0.301417961362 1.00061961431 11.0000012439 2.40018687233
# s    0.000557645945549 0.000168080601074 0.301410962306 1.0006227163 11.0005018814 2.40013113895
# b    0.0248918984042 0.00717785809142 0.288361215961 1.00681567267 12 2.29621619731
# e    2.86378537158e-06 8.65973231222e-07 0.302387615991 1.00009913714 10.9352557678 2.40790821813
# mu   0.000594822341919 0.000179307614062 0.301447342215 1.00010267519 11.0035689341 2.40042083164
# tau  0.00995675936168 0.00287376829958 0.288624862286 1.00109050763 12 2.29831560919
# nu1  1.32649820749e-20 5.93211125265e-21 0.447200849512 1.00005576494 5.0000061961 3.56105390482
# nu2  4.95485541828e-14 1.86872422801e-14 0.377150102324 1.00005576494 7.02987046316 3.00324081686
# nu3  2.86689213684e-13 1.01357078246e-13 0.353543396152 1.00005576494 8.0000061961 2.81526095661
# full active block singular spectrum max absolute error 4.6629367034256575e-15
# all assertions passed
