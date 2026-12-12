# Independent numerical alternate and publication receipt
All five main files verified by branch-path readback: REPORT.md blob 3af2efcfb5fd3de72b1b3dac34211503d661c8d8; tensor_cert.py d477406e05ba202546b50624c9081fc908066179; interval_bound.py de15291ae906fdfb0d5e61a877b1b7ba45da53; CROSSWALK.md c6b143f87d864ff91e2f2edf0c2d6a8061a74b7b; OUTPUTS.txt afc5aff4c8104e09ea2ab88d546e0b6fb23d2c9d. Initial report creation 409 concurrent ref conflict; retry succeeded; no overwrite. Private checkpoint upload succeeded. Original source bytes not published.
Correction to transcription in OUTPUTS.txt: actual Qmax interval upper endpoint 4.8492964525484943260995237214340645466590558697912; lower endpoint unchanged. This does not affect the conservative rounded bound. Exact matrix output of tensor_cert.py and interval stdout in private checkpoint.
The independent floating alternate uniform all-positive-band squeeze 31/30 gives displaced trial upper56.180147891836405, free upper61.05885799903004, no displacement upper58.93801079530738 at 31/30; optimum diagnostic scalar scale1.0334478014484578, energy56.18012655452984. The floating fraction lower using rational trial and exact tensor products was 1.0323606102190216e-5. Not used in interval proof. Reproduce optional calculation with the following source as alt.py and the same pinned nov7.py. Native source only geometry/history prefix, frozen Delta/eta removed. The scale is an explicit variational choice, not a model parameter or fitted input.
```python
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar
from pathlib import Path
import sys
src=Path(sys.argv[1]).read_text().split('# The same 64 histories')[0]
exec('\n'.join(l for l in src.splitlines() if not l.startswith(('Delta=','eta='))))
vi=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in geom.values()])
K=(D@D+Cbridge)[np.ix_(vi,vi)]
lam,U=eigh(K);keep=lam>1e-9;lam=lam[keep];U=U[:,keep]
R=C@Iico;Q3=eigh(P3)[1][:,-4:]
Q5=np.column_stack([P5@(R[:,3]*R[:,3]),*[P5@(R[:,3]*R[:,i]) for i in range(5,8)]])
Q5=Q5/np.linalg.norm(Q5,axis=0);assert np.max(abs(Q5.T@Q5-np.eye(4)))<1e-10
Q=np.column_stack([Q3,Q5]);T=np.einsum('fa,fi,fj->aij',Q,R,R)
L=Eglobal.T@U;Te=np.einsum('aij,ik,jl->akl',T,L,L)
k=2*np.pi*np.arange(N)/N
w=np.sqrt(lam[None,:]+2*r*r*(1-np.cos(k[:,None]-theta)))
Om=np.sqrt(np.array([18]*4+[16]*4)[None,:]+2*r*r*(1-np.cos(k[:,None]-2*theta)))
def variational(scale,displaced=True):
 nu=w*scale;inv=1/nu
 S=np.array([2/N*sum(np.einsum('aij,i,j->a',Te**2,inv[j],inv[(i-j)%N]) for j in range(N)) for i in range(N)])
 M=4*np.einsum('aij,j->a',Te**2,inv.mean(axis=0))
 energy=np.sum((nu+w*w/nu)/2-w)+S.sum()/4
 if displaced:energy-=np.sum(S*S/(2*Om*(Om*S+M[None,:])))
 return energy
free=variational(1,False);trial=variational(31/30)
opt=minimize_scalar(variational,bounds=(1,2),method='bounded',options={'xatol':1e-12})
print(free,trial,variational(31/30,False),opt.x,opt.fun)
Lq=L[3:];P0=np.sum(Lq**2*w.mean(axis=0)[None,:]);Q0=np.sum(Lq**2*(1/w).mean(axis=0)[None,:])
B=trial/(2*N);Bq=B*max(np.linalg.eigvalsh((Lq/wi**2)@Lq.T)[-1] for wi in w)
Pmax=(np.sqrt(B)+np.sqrt(B+P0))**2;Qmax=(np.sqrt(Bq)+np.sqrt(Bq+Q0))**2
Mmax=4*N*.8*Qmax;Smin=N*9*(6/5)/((2/5)*Pmax)**2
O=Om[:,4:].max();n=Smin/(2*O*(O+Mmax/Smin)**2)
print(Pmax,Qmax,Mmax,Smin,n,n/(trial/28))
```
Active time not independently metered. Wall proxy from pickup 22:10:56 to interval output 22:18 under ten minutes; additional alternate re-execution, proof synthesis, publication and private backup followed. No idle padding. All 15 schedules intact, no RH changes, no qualifying physical breakthrough.