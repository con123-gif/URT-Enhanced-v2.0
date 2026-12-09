import numpy as np
from pathlib import Path
# Load only source reconstruction, not the pair eigensolver.
exec(Path(__file__).with_name('certificate.py').read_text().split('nc,labs=')[0])
N=24;r=np.pi/np.e;theta=2*np.pi/((1+np.sqrt(5))/2)**2
raw=E+.25*(np.sum(h3*h3,1)+np.sum(h5*h5,1)); D=raw-np.sum(h3*h3,1)/36-np.sum(h5*h5,1)/32
idx=np.argmin(D);g=np.isclose(D,D[idx],rtol=0,atol=1e-10);print('flat onsite min',D[idx],'multiplicity',g.sum(),'contact ground among minimizers',np.sum(E[g]<1e-10))
# One discrete contact word per clock site; use native quadratic clock and unit gains.
rng=np.random.default_rng(921);I=np.eye(N);shift=np.roll(I,1,axis=0)
for phase in (0.,theta):
 A=[m*I+r*r*(2*I-np.exp(2j*phase)*shift-np.exp(-2j*phase)*shift.T) for m in (18,16)];Z=[np.linalg.inv(a) for a in A];G=[z.real for z in Z];h=[h3,h5]
 def energy(w):return raw[w].sum()-.5*sum(np.sum((a@v[w])*v[w]) for a,v in zip(G,h))
 def costs(w,k):
  c=raw.copy()
  for a,v in zip(G,h):
   z=a[k]@v[w]-a[k,k]*v[w[k]];c-=v@z+.5*a[k,k]*np.sum(v*v,1)
  return c
 def optimize(w):
  w=w.copy();last=energy(w)
  for sweep in range(100):
   for k in range(N):
    c=costs(w,k);j=np.argmin(c)
    if c[j]<c[w[k]]-1e-11:w[k]=j
   en=energy(w);assert en<=last+1e-9
   if last-en<1e-10:break
   last=en
  residual=max(costs(w,k)[w[k]]-costs(w,k).min() for k in range(N));assert residual<1e-9
  return energy(w),w,sweep,residual
 uniform=np.array([energy(np.full(N,j)) for j in range(len(E))]);u=int(np.argmin(uniform));
 starts=[np.full(N,u)]+[rng.choice(np.flatnonzero(g),N) for _ in range(12)]+[rng.integers(len(E),size=N) for _ in range(12)]
 results=[optimize(w) for w in starts];val,w,sweep,residual=min(results,key=lambda x:x[0]);
 # Exact lower bound: use top eigenvalue of each real inverse, retaining local norms.
 lower=N*np.min(raw-.5*sum(np.linalg.eigvalsh(a)[-1]*np.sum(v*v,1) for a,v in zip(G,h)))
 direct=raw[w].sum()
 for a,z,v in zip(A,Z,h):
  x=z@v[w];direct+=.5*np.vdot(x,a@x).real-np.vdot(x,v[w]).real
 assert abs(direct-val)<1e-9
 eq=sum(np.linalg.norm(v[w]-v[np.roll(w,1)])**2 for v in h)
 if phase==0:assert abs(val-N*D[idx])<1e-9 and abs(val-lower)<1e-9 and eq<1e-9
 print('phase',phase,'uniform',uniform[u],'best',val,'lower',lower,'sweep',sweep,'residual',residual,'distinct',len(np.unique(w)),'source mismatch squared',eq,'starts',len(starts),'range',[min(x[0] for x in results),max(x[0] for x in results)],'direct error',abs(direct-val),'word indices',w.tolist())
 # Relational source projectors: squared overlaps of distinct local eigenlines.
 gram=Y[w]@Y[w].transpose(0,2,1);lam,vec=np.linalg.eigh(gram)
 assert np.min(np.diff(lam,axis=1))>1e-8
 overlaps=abs(np.einsum('aik,ail->akl',vec,np.roll(vec,1,axis=0)))**2
 assert np.max(abs(overlaps.sum(1)-1))<1e-10 and np.max(abs(overlaps.sum(2)-1))<1e-10
 print('contact-ground count',int(np.sum(E[w]<1e-10)),'local squared spectra range',lam.min(0).tolist(),lam.max(0).tolist(),'adjacent mean overlap',overlaps.mean(0).tolist())
 # Domain wall: pick two distinct minimizer sources with minimal positive mismatch.
 if phase==0:
  d=np.sum((h3-h3[idx])**2,1)+np.sum((h5-h5[idx])**2,1);j=np.flatnonzero(g&(d>1e-9))[np.argmin(d[g&(d>1e-9)])];
  for n in (1,6,12):
   w=np.full(N,idx);w[:n]=j;excess=energy(w)-val;formula=.25*sum(np.sum(a*np.sum((v[w][:,None,:]-v[w][None,:,:])**2,axis=2)) for a,v in zip(G,h));assert abs(excess-formula)<1e-9
   print('flat domain length',n,'cost',excess,'formula',formula)
print('PASS')
