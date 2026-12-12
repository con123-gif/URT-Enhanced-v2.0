"""J1: exact common-parent joint moments and conditional 24-clock response.
Run python replay.py nov7.py; requires NumPy/SciPy. No target inputs.
"""
import sys,hashlib,time,itertools,collections,functools
import numpy as np
from scipy.linalg import eigh
from pathlib import Path
start=time.monotonic()
src=Path(sys.argv[1]).read_text(); assert hashlib.sha256(src.encode()).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
prefix=src.split('# The same 64 histories')[0]; prefix='\n'.join(l for l in prefix.splitlines() if not l.startswith(('Delta=','eta=','theta=')))
g={};exec(prefix,g)
D=g['D']; C=g['C']; X=C@g['Plinear']; P=[g['P3'],g['P5']]; R=g['r']**2; N=24
links=[(i,j) for i in range(190) for j in range(i+1,190) if D[i,j]!=0]
links += [(0,g['geom'][s]['offset']) for s in g['names'][1:]]
assert len(links)==364
adj=[[] for _ in range(190)]
for l,(i,j) in enumerate(links):adj[i].append((j,l,1));adj[j].append((i,l,-1))
dist=[-1]*190;dist[0]=0;order=[0]
for i in order:
 for j,_,_ in adj[i]:
  if dist[j]<0:dist[j]=dist[i]+1;order.append(j)
parents=[[] for _ in range(190)];counts=[0]*190;counts[0]=1
for i in order[1:]:
 parents[i]=[(j,l,sgn) for j,l,sgn in adj[i] if dist[j]==dist[i]-1]
 counts[i]=sum(counts[j] for j,_,_ in parents[i])
verts=[g['geom'][s]['offset']+i for s in g['names'] for i in range(g['geom'][s]['V'])]
geo=g['geom']['dodecahedron']; off=geo['v_offset']; sites=verts[off:off+20]; Xd=X[:,off:off+20]
w,W=eigh(geo['b1']@geo['b1'].T);W=W[:,abs(w-2)<1e-10];assert W.shape==(20,5)
assert np.linalg.norm(g['Cbridge'][np.ix_(sites,sites)]@W)<1e-10
pairs=list(itertools.combinations_with_replacement(range(20),2)); bp=list(itertools.combinations_with_replacement(range(5),2))
B=np.array([[W[i,k]*W[j,l] if k==l else (W[i,k]*W[j,l]+W[i,l]*W[j,k])/np.sqrt(2) for k,l in bp] for i,j in pairs]);F=np.array([(1 if i==j else 2)*Xd[:,i]*Xd[:,j] for i,j in pairs]).T
def moments(A):
 phase=np.exp(1j*A)
 steps=[[(j,counts[j]/counts[i],phase[l]**sgn) for j,l,sgn in parents[i]] if i else [] for i in range(190)]
 def key(items):
  d={}
  for i,a in items:
   if i:d[i]=d.get(i,0)+a
  return tuple(sorted(((i,a) for i,a in d.items() if a),key=lambda t:(dist[t[0]],t[0])))
 @functools.lru_cache(None)
 def shared(k):
  if not k:return 1.+0j
  i,a=k[-1];rest=k[:-1]
  return sum(p*u**a*shared(key((*rest,(j,a)))) for j,p,u in steps[i])
 @functools.lru_cache(None)
 def marginal(i,a):return shared(key(((i,a),)))
 def ind(k):return np.prod([marginal(i,a) for i,a in key(k)])
 return key,shared,ind,steps

def full(A,run_mc=False):
 key,M,ind,steps=moments(A)
 q=np.array([M(key(((i,1),))) for i in range(190)])
 K=np.empty((190,190),complex)
 for i in range(190):
  for j in range(i+1):K[i,j]=M(key(((i,1),(j,-1))));K[j,i]=K[i,j].conjugate()
 print('bridge moment eig min',np.linalg.eigvalsh(K)[0], 'diag residual',np.max(abs(K.diagonal()-1)))
 uv=np.array([M(key(((i,1),(j,1)))) for i,j in itertools.combinations_with_replacement(verts,2)])
 print('full vertex mean moment count',len(uv),'norm',np.linalg.norm(uv))
 output={}
 for name,fn in [('tree',lambda k:M(key(k))),('independent',ind)]:
  m=np.array([fn(((sites[i],1),(sites[j],1))) for i,j in pairs]);Q=np.empty((len(pairs),len(pairs)),complex)
  for a,(i,j) in enumerate(pairs):
   for b in range(a+1):
    k,l=pairs[b];Q[a,b]=fn(((sites[i],1),(sites[j],1),(sites[k],-1),(sites[l],-1)));Q[b,a]=Q[a,b].conjugate()
  means=[];grams=[]
  for Ps in P:
   Fp=Ps@F;mean=(Fp*m)@B;G=B.T@((Fp.T@Fp)*Q.T)@B;G=(G+G.conj().T)/2
   means.append(mean);grams.append(G)
   assert np.linalg.eigvalsh(G-mean.conj().T@mean).min()>-1e-10
  ev=np.linalg.eigvalsh(sum(grams)); print(name,'contact eig',ev,'Q min',np.linalg.eigvalsh(Q)[0])
  output[name]=(means,grams)
 print('cache',M.cache_info())
 if run_mc:
  rng=np.random.default_rng(20261212);samples=16000; qs=np.ones((samples,190),complex)
  for i in order[1:]:
   st=steps[i];jchoice=rng.choice(len(st),samples,p=[p for j,p,u in st]); 
   for k,(j,p,u) in enumerate(st):
    mask=jchoice==k;qs[mask,i]=qs[mask,j]*u
  a=np.array([1,2j,3,-1j,2],complex);a/=np.linalg.norm(a);v=W@a
  ft=(qs[:,sites]*v)@Xd.T;ft=ft**2
  b=np.array([a[k]*a[l]*(1 if k==l else np.sqrt(2)) for k,l in bp]);
  for j,Ps in enumerate(P):
   obs=np.sum(abs(ft@Ps.T)**2,axis=1);exact=np.vdot(b,output['tree'][1][j]@b).real
   print('MC sector',j,'exact',exact,'sample',obs.mean(),'SE',obs.std(ddof=1)/np.sqrt(samples));assert abs(obs.mean()-exact)<6*obs.std(ddof=1)/np.sqrt(samples)+1e-12
  alpha=.3*np.sin(np.arange(190)*np.sqrt(3));Ap=A+np.array([alpha[j]-alpha[i] for i,j in links]);k2,m2,_,_=moments(Ap)
  res=max(abs(m2(k2(((i,1),(j,-1))))-K[i,j]*np.exp(-1j*(alpha[i]-alpha[j]))) for i,j in zip(sites,sites[::-1]))
  print('gauge pair residual',res);assert res<1e-10
 return output

def clock(means,grams,psi,m,law):
 a=np.array([1,2j,3,-1j,2],complex);a/=np.linalg.norm(a);b=np.array([a[k]*a[l]*(1 if k==l else np.sqrt(2)) for k,l in bp]);
 k=np.arange(N);ang=(2*psi-2*np.pi*k)/N;ell=2-2*np.cos(ang);der=4*np.sin(ang)/N;sec=8*np.cos(ang)/N**2
 raw=0.; energy=0.; cur=0.;stiff=0.;powers=[];coherent=[];variances=[]
 for j,d in enumerate([18,16]):
  mu=np.linalg.norm(means[j]@b)**2;p=np.vdot(b,grams[j]@b).real;var=max(0.,p-mu);A=d+R*ell;Ap=R*der;App=R*sec;idx=(2*m)%N
  weights=np.zeros(N);weights[idx]=N*mu
  if law=='frozen':weights[idx]+=N*var
  elif law=='refresh':weights+=var
  elif law!='coherent':raise ValueError(law)
  raw+=N*p/4;energy-=.5*np.sum(weights/A);cur+=.5*np.sum(weights*Ap/A**2);stiff+=.5*np.sum(weights*(App/A**2-2*Ap**2/A**3))
  coherent.append(np.sum(weights/A**2)/N);powers.append(coherent[-1]+8*np.mean(1/A));variances.append(var)
 for d,mul in [(10,12),(16,30),(18,20)]:
  aa=N*np.arccosh(1+d/(2*R));t=np.exp(-aa);den=1+t*t-2*t*np.cos(2*psi);cur+=mul*4*t*np.sin(2*psi)/den;stiff+=mul*(8*t*np.cos(2*psi)/den-(4*t*np.sin(2*psi)/den)**2)
  energy+=mul*np.log1p(t*t-2*t*np.cos(2*psi))
 return np.array([raw+energy,cur,stiff,*coherent,*powers,powers[1]/sum(powers),*variances])

if __name__=='__main__':
 for scale in [0.,.1,1.]:
  A=scale*np.sin(np.arange(len(links))*np.sqrt(2));print('\nscale',scale,flush=True);data=full(A,run_mc=scale==1.)
  for mode,(mean,gram) in data.items():
   for law in ['coherent','frozen','refresh']:
    psi=.7;m=3;v=clock(mean,gram,psi,m,law);h=1e-4;vp=clock(mean,gram,psi+h,m,law);vm=clock(mean,gram,psi-h,m,law)
    assert abs((vp[0]-vm[0])/(2*h)-v[1])<1e-10
    assert abs((vp[1]-vm[1])/(2*h)-v[2])<1e-10
    print('clock',mode,law,'E J dJ p3source p5source p3coord p5coord frac var3 var5',v)
  print('elapsed',time.monotonic()-start,flush=True)
