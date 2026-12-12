import sys,pathlib,importlib.util
import numpy as np
import scipy.linalg as la
from itertools import product
root=pathlib.Path(sys.argv[1])/'research_archive'
p=root/'2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py'
spec=importlib.util.spec_from_file_location('v61_test',p); v=importlib.util.module_from_spec(spec);sys.modules[spec.name]=v;spec.loader.exec_module(v)
g,g5=v.gamma_matrices(); U=g[1]@g[3]; assert np.array_equal(U@U.conj(),-np.eye(4))
for x in g+[g5]: assert np.array_equal(U@x.conj()@U.conj().T,x)
assert np.array_equal(U.T,-U)
C=np.kron(np.eye(48),U);G5=np.kron(np.eye(48),g5)
# Deterministic nonflat fields, not physical vacuum.
A=.13*np.sin(np.arange(528)*.61)+.07*np.cos(np.arange(528)*.17)
def h(a,q=1):return G5@(v.wilson_operator_from_links(np.exp(1j*q*a.reshape(48,11)))-float(v.M_EXACT)*np.eye(192))
for q in (1/3,2/3,1):
 a=h(A,q); b=h(A,-q); err=la.norm(C@a.conj()@C.conj().T-b); print('Wilson charge conjugation q',q,err); assert err<1e-12
# Q124 prefix, actual all 444 histories and all 1032 connections.
p=root/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py';d={};exec(p.read_text().split('# Specified heat-bath')[0],d)
# Q101 exact geometry prefix provides actual Pl and W without later rail/time tests.
p=root/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py';old={};exec(p.read_text().split('# Original eight-dimensional source')[0],old)
# Execute Q125 exact wedge and gauge link construction using original source prefix.
p=root/'2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
src=p.read_text().split('# The original 48-site')[0];src='\n'.join(l for l in src.splitlines() if not l.startswith(('old=runpy','charge=runpy','R=Path')))
n={'old':old,'charge':d};exec(src,n)
S=n['S'];axis=n['axis'];masks=n['masks'];J=n['jfield'];links=n['links'];par=np.array([(-1)**int(x).bit_count() for x in masks]);P=np.diag(par)
# Opposite-charge conjugate representation is defined by -Q* and U* in Q124.
# H_ch has i times real wedge weights; history parity cancels the sign from conjugation.
qerr=0.; herr=0.; R=np.zeros((444,444),complex);L=R.copy(); Lc=R.copy();e=np.array([la.eigh(x)[1][:,1] for x in S]);count=0
for i,j,k in links:
 T=(np.eye(2)+S[i]@S[j])/np.sqrt(2*(1+axis[i]@axis[j]));z=np.vdot(e[i],T@e[j]);w=float(J[i,j][0])+np.sqrt(5)*float(J[i,j][1]);
 assert par[i]*par[j]==-1
 R[i,j]=1j*w;L[i,j]=1j*w*z;Lc[i,j]=1j*w*z.conjugate()
 R[j,i]=R[i,j].conjugate();L[j,i]=L[i,j].conjugate();Lc[j,i]=Lc[i,j].conjugate()
 assert abs(par[i]*par[j]*L[i,j].conjugate()-Lc[i,j])<1e-12
 count+=abs(w)>1e-12
assert count==720
for tag,H,Hc in [('R',R,R),('L',L,Lc)]:
 assert la.norm(P@H.conj()@P-Hc)<1e-12 and la.norm(P@H+H@P)<1e-12
 ev=la.eigvalsh(H);evc=la.eigvalsh(Hc);print(tag,'zeros',np.count_nonzero(abs(ev)<1e-8),'conjugate spectrum error',max(abs(ev-evc)))
 # Actual graded join Hc tensor I + P tensor h. Matrix-free on full 444x192.
 aa=h(A);bb=h(A,-1);X=np.cos(np.arange(444*192).reshape(444,192)*.37)+1j*np.sin(np.arange(444*192).reshape(444,192)*.11)
 conj=lambda x:par[:,None]*(x.conj()@C.T)
 y=H@X+par[:,None]*(X@aa.T); yy=Hc@conj(X)+par[:,None]*(conj(X)@bb.T)
 err=la.norm(conj(y)-yy)/la.norm(y); sq=la.norm(conj(conj(X))+X)/la.norm(X)
 print('graded full block',tag,err,'antiunitary square -1',sq);assert err<1e-12 and sq<1e-12
# Local spinor symplectic pair in exterior square of actual v61 (all 192 orbitals).
# This is an additional test representation, not the missing H64/Q96 bridge.
ii,jj=np.triu_indices(192,1);n2=len(ii);assert n2==18336
# Each site uses canonical U as normalized antisymmetric matrix. Wedge norm = sum_{i<j}|U_ij|^2=2.
B=np.zeros((n2,48),complex)
for site in range(48):
 x=ii//4==site;y=jj//4==site;ids=x&y;B[ids,site]=U[ii[ids]%4,jj[ids]%4]/np.sqrt(2)
assert la.norm(B.conj().T@B-np.eye(48))<1e-12
# Energies of positive |h|; both signs of Hermitian Wilson retained, not claimed physical Hamiltonian.
def response(a,q,t):
 E,V=la.eigh(h(a,q));E=np.abs(E); coeff=np.empty((n2,48),complex)
 for site in range(48):
  W=V[4*site:4*site+4,:]; mat=W.conj().T@U@W.conj()/np.sqrt(2);coeff[:,site]=mat[ii,jj]
 assert la.norm(coeff.conj().T@coeff-np.eye(48))<1e-11
 energies=E[ii]+E[jj];F=coeff.conj().T@(coeff/(energies[:,None]+t));return F,energies,coeff
F,E,c=response(A,1,0);Fc,Ec,cc=response(A,-1,0)
print('pair gap',min(E),'resolvent eig range',la.eigvalsh(F)[[0,-1]],'C pair difference',la.norm(Fc-F.conj()))
assert la.norm(Fc-F.conj())<1e-10
lam=.1*np.sin(np.arange(48)*.29+.3); grad=np.empty((48,11))
for site,x in enumerate(v.SITES):
 for k,dd in enumerate(v.DIRECTIONS):grad[site,k]=lam[site]-lam[v.SITE_INDEX[v.periodic_shift(x,dd)]]
grad=grad.ravel();G=np.diag(np.exp(2j*lam));Fp,_,_=response(A+grad,1,0)
err=la.norm(Fp-G@F@G.conj().T); print('pair C10 exact-gauge numerical',err);assert err<1e-10
# Pure gauge first and second derivative Ward; derivative wrt a scalar multiplying grad.
eps=1e-3;plus,_,_=response(A+eps*grad,1,0);minus,_,_=response(A-eps*grad,1,0);O=np.diag(2*lam);D1=1j*(O@F-F@O);D2=-(O@(O@F-F@O)-(O@F-F@O)@O)
print('pair Ward finite differences',la.norm((plus-minus)/(2*eps)-D1),la.norm((plus+minus-2*F)/eps**2-D2))
# Pole/residue of local pair source (discrete spectral measure). Not a photon.
weights=abs(c[:,0])**2;print('local source sum',weights.sum(),'weighted energy',weights@E,'inverse moment',weights@(1/E),'lowest nonzero-weight pole',min(E[weights>1e-14]))
assert abs(weights.sum()-1)<1e-12
# Complete same-charge q=+1 internal symmetric pair source: 3 generations
# per chirality, all 444 R and 444 L modes. This is a diagnostic family of
# source operators, not a choice of physical H64 coupling or trace normalization.
msq=np.r_[la.eigvalsh(R)**2,la.eigvalsh(L)**2];raw=np.repeat(msq,3)
assert len(raw)==2664 and sum(raw<1e-14)==588
key,inv=np.unique(np.round(raw,10),return_inverse=True);mult=np.bincount(inv);mass=np.bincount(inv,weights=raw)/mult
spread=max(abs(raw-mass[inv]));mass[mass<1e-14]=0
print('full q+1 internal count',len(raw),'mass groups',len(mass),'spread',spread)
M=len(raw);Z=588;dim=M*(M+1)//2;zdim=Z*(Z+1)//2
# Every local symplectic spinor singlet tensored with Sym^2(internal).
# In mass eigenbasis the internal pair a<b averages the two energy denominators.
# Diagonal a=b counts once; result = half ordered double sum + half diagonal.
ener=la.eigvalsh(h(A));ener=abs(ener);emin=min(ener);wsite=abs(c)**2;wsum=wsite.sum(axis=1)
for k2 in (0,1):
 Aen=np.sqrt(ener[:,None]**2+k2*mass[None,:]);rv=np.zeros(n2)
 for start in range(0,n2,512):
  i=ii[start:start+512];j=jj[start:start+512];aa=Aen[i];bb=Aen[j]
  rv[start:start+len(i)]=.5*np.einsum('bij,i,j->b',1/(aa[:,:,None]+bb[:,None,:]),mult,mult)+.5*np.sum(mult[None,:]/(aa+bb),axis=1)
 tr=wsum@rv;zr=zdim*np.trace(F).real
 # Round-group contribution only; not a certified floating error or spectral rank proof.
 bound=48*dim*k2*(spread+1e-14)/(4*emin**3)
 print('full internal pair trace k^2',k2,'total',tr,'zero-zero contribution',zr,'fraction',zr/tr,'grouping bound',bound,'dim/site',dim,'zero-zero/site',zdim)
 assert tr>=zr-1e-6
 if k2==0: assert abs(tr-dim*np.trace(F).real)<1e-6
# Charge-unit ambiguity: count symmetric internal pairs using full Q96 charges
# in units of 1/3. All zero labels retained including the neutral ones.
from collections import Counter
counts=Counter({-3:3,-2:9,-1:9,0:6,1:9,2:9,3:3})
for nlabel in (196,888):
 D={q:m*nlabel for q,m in counts.items()}
 for Q in (2,6):
  terms=[(a,b,D[a]*D[b] if a<b else D[a]*(D[a]+1)//2) for a in D for b in D if a<=b and a+b==Q]
  print('labels',nlabel,'pair total in 1/3 units',Q,'terms',terms,'dimension',sum(t[2] for t in terms))
