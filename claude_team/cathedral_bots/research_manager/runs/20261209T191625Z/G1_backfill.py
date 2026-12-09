import sys,hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
n={};exec('\n'.join(l for l in raw.decode().split('# All 4096 codewords')[0].splitlines() if not l.startswith(('Delta=','eta='))),n)
A=n['Aico']; p=n['points']; o=n['ico']['v_offset']; idx=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in n['geom'].values()]); K=(n['D']@n['D']+n['Cbridge'])[np.ix_(idx,idx)]
# Detector extension: complete POVM on 50 vertex amplitudes.
labels=[]; cols=[]; w=[]; eye=np.eye(50,dtype=complex)
for i in range(12):
 for j in range(i+1,12):
  if A[i,j]:
   for s in (1,-1):
    labels.append((i,j,s));cols.append((eye[:,o+i]+1j*s*eye[:,o+j])/np.sqrt(2));w.append(1/5)
for i in range(o):labels.append((i,));cols.append(eye[:,i]);w.append(1.)
V=np.array(cols).T;w=np.array(w); assert np.max(abs((V*w)@V.conj().T-eye))<1e-13
bar=np.array([labels.index((l[0],l[1],-l[2])) if len(l)==3 else i for i,l in enumerate(labels)])
axes=[];ant=np.argmin(np.linalg.norm(p[:,None,:]+p[None,:,:],axis=2),axis=1)
for f in n['faces']:
 a=sorted(f);b=sorted(ant[a]);
 if a>b:continue
 cap=set(a+b);belt=set(range(12))-cap;cyc=[min(belt)]
 while len(cyc)<6:cyc.append(min(j for j in belt-set(cyc) if A[cyc[-1],j]))
 assert A[cyc[-1],cyc[0]];axes.append(cyc)
assert len(axes)==10

def lab(i,j):return labels.index((min(i,j),max(i,j),1 if i<j else -1))
# Frozen prediction: prepared belt eigenstate, all six forward outcomes,
# six reverse, cap-edge clicks with equal signs; no cap-cap/outside clicks.
first=[]; eigenerr=0
for cyc in axes:
 for orientation in (1,-1):
  cy=cyc if orientation==1 else cyc[::-1]; z=np.zeros(50,complex);z[o+np.array(cy)]=np.exp(2j*np.pi*np.arange(6)/3)/np.sqrt(6)
  eigenerr=max(eigenerr,np.linalg.norm(K@z-6*z)); prob=w*abs(V.conj().T@z)**2
  fw=[lab(cy[k],cy[(k+1)%6]) for k in range(6)];rv=bar[fw]; other=[i for i,l in enumerate(labels) if len(l)==3 and ((l[0] in cy) != (l[1] in cy))]
  expected=np.zeros(len(w));expected[fw]=(1+np.sqrt(3)/2)/30;expected[rv]=(1-np.sqrt(3)/2)/30;expected[other]=1/60
  assert np.max(abs(prob-expected))<1e-13
  first.append([sum(prob[fw]),sum(prob[rv]),sum(prob[other])])
print('axes, preparations, eigenerror',len(axes),len(first),eigenerr)
print('first click forward reverse cap',first[0],'conditional belt reverse',first[0][1]/sum(first[0][:2]))
# Positive frequency linear extension, uniform k=0 clock. Times independently
# selected as fractions of the exact belt period; not physical clock claims.
r=n['r'];theta=n['theta'];cz=2*r*r*(1-np.cos(theta));lam,U=eigh(K+cz*np.eye(50));om=np.sqrt(lam);period=2*np.pi/np.sqrt(6+cz)
assert sum(abs(lam-cz)<1e-10)==1
print('belt period',period,'number of effects',len(w),'zero stiffness multiplicity',sum(abs(lam-cz)<1e-10))
for frac in (0,1/24,1/12,1/6,1/3,1/2,1):
 t=frac*period;S=(U*np.exp(-1j*om*t))@U.T; W=w[:,None]*abs(V.conj().T@S@V)**2
 assert np.max(abs(W.sum(axis=0)-1))<1e-12; assert np.max(abs(W@w-w))<1e-12
 assert np.max(abs(W/w[:,None]-(W/w[:,None])[np.ix_(bar,bar)].T))<1e-12
 # Site-only detection: after a local click, no-click returns |i> up to phase;
 # hence first subsequent distinct click conditional on exit uses this column.
 site=abs(S)**2; nbrerr=max(np.ptp(site[o+np.where(A[i])[0],o+i]) for i in range(12));assert nbrerr<1e-13
 vals=[]
 for cyc in axes:
  for cy in (cyc,cyc[::-1]):
   for k in range(6):
    a,b,c,prev=cy[k],cy[(k+1)%6],cy[(k+2)%6],cy[(k-1)%6]; q=W[:,lab(a,b)]; nex=lab(b,c); pre=lab(prev,a); vals.append([q[nex],q[pre],q[nex]+q[bar[nex]],sum(q[i] for i,l in enumerate(labels) if len(l)==3 and ((l[0] in cy)!=(l[1] in cy))),sum(q[len(w)-o:])])
 vals=np.array(vals);assert vals[:,2].max()<=.2+1e-13
 ev=np.sort(np.abs(np.linalg.eigvals(W))); print('stationary gap',frac,1-ev[-2], 'stationary reverse sign difference',np.max(abs(w-w[bar])))
 print('fraction',frac,'site neighbor spread',nbrerr,'link metrics min',vals.min(axis=0).tolist(),'max',vals.max(axis=0).tolist())
 # Same generator but independent detector update: measure then reprepare original
 # coherent mode (requires intervention) yields identical first-click probabilities.
 z=np.zeros(50,complex);z[o+np.array(axes[0])]=np.exp(2j*np.pi*np.arange(6)/3)/np.sqrt(6);p0=w*abs(V.conj().T@z)**2
 assert np.max(abs(w*abs(V.conj().T@S@z)**2-p0))<1e-12
print('ALL ASSERTIONS PASS; model-only detector, no physical identification')
