# Connected circulating current on a compact spatial square — native computation
Run 20261208T200129Z. Conditional new construction; manager candidate, not promoted; no physical gate closure. No RH work.

## Provenance and continuity
Read AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading RESEARCH_STATE.md 49a8725893dadb19398c6016b2cfdb822922d7a3, compute acceleration 4107762f38fb4e83a1fdc84644a709bf345456b4 and continuity 61459cfddab270c187cf628ed60b84749d290a0c. Library title search had no results; metadata listing recovered prior native 190522Z, manager 191342Z, gauge pole 192051Z, source interactions 191659Z, hidden selector 194048Z and their private archives/reports. Materialized all seven requested Dec8 archives and read their report openings. Gauge-pole public certificate blob aaeab3c5ae22fa46b6df45c2b35a7b1d18f7d1dc read. Native NOV7 source verified against original repository blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, from prior native checkpoint. Execute only geometry prefix with frozen Delta and eta definitions removed. No fitted or measured inputs. Prior manager derived two-ray dimer temporal current; this run extends the spatial cell topology to an elementary square, not a duplicate dimer. Full historical queue/CI not replayed.

## Construction, positive transfer and conserved charge
Native v61 spatial plaquettes are squares (three orientations per primitive cell); DEC coefficient is 1/2 at declared unit clock aspect. New conditional model: square tube with canonical Euclidean time step, compact unit-charge matter, one charge-two bright native history ray at each vertex, no hidden spatial hopping. Spatial and temporal matter hopping c=(pi/e)^2; temporal gauge Wilson coefficient .5 as in previous dimer. This is a declared extension of the native action, not the original full 528-link Q161 determinant. The square weight .5 uses the native relative DEC coefficient but does not select the absolute gauge scale. The ray v=(Eglobal[:,0]+Eglobal[:,3])/sqrt(2), m=v^T(D^2+Cbridge)_vertices v, g_s=||P_s(C Plinear v)^2||, b=sum g_s^2/4, mu_s=18 or 16, all from NOV7. Local potential m R^2/2+mu H^2/2-g_s R^2 H cos p+b R^4. Complete the square: b-g_s^2/(2mu)>0, confining for either retained ray. No target comparisons. Relative phases p=chi-2theta and A=link+matter phase difference. On cyclic oriented links integer flux n_i, history Fourier h_i, Gauss projection gives q_i=n_i-n_(i-1)-2h_i, so sum q_i+2 sum h_i=0 exactly. This is local Gauss law in this conditional model.

Factor Gaussian self energies into positive radial Laguerre measures; temporal D diagonal in Fourier labels, tensor of radial I_|q|(c R R') and I_|h|(c H H') and gauge I_n(.5)/I_0(.5) factors. I_l(xy) PSD from its positive power series; square root used in S=D^(1/2) W D^(1/2). Coordinate W=exp[c sum R_i R_(i+1) cos A_i + g_s sum R_i^2 H_i cos p_i - b sum R_i^4 + w cos(sum A_i+beta)]. Positive compact full coordinate transfer follows from completing quartic and bounding temporal/spatial hopping by the Gaussian self terms, as in manager dimer; pointwise integrated gauge kernel strictly positive. Unique dominant positive vacuum for this finite spatial graph follows by positivity improvement, not an infinite-volume theorem. Discrete finite radial and Fourier Galerkin transfer PSD from W>0 and PSD D, with the infinite Bessel sum; code truncates that sum at 10, checking edge terms, not a rigorous tail enclosure. Radial quadrature not interval-certified.

## New mechanism: circulating matter generates static magnetic twist response at fourth order
Fourier coefficient for the spatial square is B_d(beta)=sum_k I_k(w) exp(i k beta) product_i I_(d_i-k)(c R_i R_(i+1)). This is a product BEFORE Galerkin projection; intermediate winding integers are not truncated to the external cutoff. beta is relative flux twist (not pure gauge). For Z_N=Tr[(D W_beta)^N], all weights in Fourier-radial worldlines at beta=0 nonnegative; D entries nonnegative directly, no assertion about entries of its square root. Each worldline carries total plaquette winding K=sum_t k_t, characteristic factor exp(i beta K). Reflection gives mean K=0. Therefore -d_beta^2 log Z_N / N = Var(K)/N >=0, and |Z_N(beta)|<=Z_N(0). Closed temporal trace forces sum_t d_i,t=0 for each link, hence sum_t j_i,t=-K for each i, where j_i,t=d_i,t-k_t is the matter current. A nonzero K requires sum_(i,t)|j_i,t| >=4|K|. Multiply only spatial matter hopping by an auxiliary diagnostic t (fixed radial measure and other coefficients); I_j(t a)=O(t^|j|). For a finite truncation and finite temporal N, relative magnetic response is O(t^4), strictly positive leading coefficient since e.g. one diagonal transition with k=1, j_i=-1 all four, others zero is allowed and has positive weight at w>0. Thus it is Theta(t^4) at positive radii, not a single-link normalization. At t=0 response vanishes identically. This is an exact worldline mechanism for this square model, not a claim of universal Maxwell coupling. Positivity of ground twist stiffness also follows from |D W_beta| entrywise <= D W_0 and spectral-radius comparison; D W_beta similar in nonzero spectrum to Hermitian positive S_beta. No need to assume global nonflat minima. A simple gauge phase shift would give identically zero static derivative; relative twist includes the plaquette term and matter holonomy separately.

## Connected currents and computations
For even normalized vacuum p, lambda top eigenvalue, odd T=S/lambda, define u=Im S'_beta p/lambda. Static magnetic curvature = -p^T S''p/lambda -2 u^T(1-T)^(-1)u. Independent complex finite differences and direct Fourier angular integration tested. The current at time separation k>=1 has connected C(k)=u^T T^(k-1)u. For joint phase translation of all A_i by nu/4 including the plaquette phase, generator N=sum n_i/4, z=Np, Ward commutator gives source (1-T)z; dynamic coefficient z^T(1+T)(1-T)^(-1)z. This latter source is NOT the same as relative magnetic beta twist; their ratio is not a physical photon velocity. Pole energies from 16-step reorthogonalized Krylov spectral measure, residue cutoff 1e-8, five independent direct moments. This is finite cell gapped current spectroscopy, not continuum photon. Tiny residues below threshold not excluded.

12 completed vacuum cases, 81 to 104976 dimensional, plus 16 current spectral measurements and 6 two-slice winding tests. Native constants m=3.384414077444636, c=1.3357057070547476, b=.1541742419234328, g2~(.541697,.075). No history R=2->3 magnetic .0003184223445366607 -> .00031630925747898277, joint dynamic .000021050843305545654 -> .000020919361009586156, relative current pole 6.544344560176433 ->6.547502721082362. P3 R=2,H=1 magnetic .0003224185584707411, joint dynamic .00002130666518747146, relative current pole 6.53800063299457; P5 .0003190324648475359, .000021090012853073084, 6.543363663344538. R=1,H=2 vs H=1 effect very small at frozen vertex quadrature; combined R,H refinement not yet run. Angular cutoff L=1->2 tested without hidden only. Independently integrated 16^4 angular grid agrees with Fourier blocks/derivatives within 2.23e-16. Two-slice cancellation-free winding variance divided by t^4 at t=1/16 is .00026912838365674156, at t=1/8 .0002689794889557307; direct trace derivative agrees within 1e-15. No spatial plaquette term gives zero beta response; no cubic control reproduces gauge-only sector response (separate history factor). Direct eigensolve/complex FD and moment checks in receipts. Initial full sweep hit time limit at R=2,L=2 no hidden; completed first 3 cases, resumed remaining small and separately refined cases. Two streaming attempts failed before code write; non-streaming executed. Do not claim full convergence, exact physical scale or 528-link simulation. No CI or independent manager reproduction yet.

## Reproduction / next gap
From repository root: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py. Use Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. Extract square.py, loop.py, pole.py below. `python -u square.py /tmp/nov7.py` runs extended sweep (may take minutes; one large case timed out here). To reproduce exact completed subdivisions: run `python -u -c 'import sys;sys.argv=["square.py","/tmp/nov7.py"];import square as q;[(print(q.Square(*a).run(),flush=True)) for a in [(1,1,1,None),(2,1,1,None),(3,1,1,None)]]'`; change case list to `[(1,1,1,0),(1,1,1,1),(1,1,1,0,0),(1,1,1,0,.5,0)]` for hidden.txt and `[(2,1,1,0),(2,1,1,1)]` for refine.txt. `python -u loop.py /tmp/nov7.py` and `python -u pole.py /tmp/nov7.py`. All completed exact stdout below. Next: exploit cyclic angular momentum, keep both bright rays simultaneously with sparse charge sectors; test two adjoining spatial squares and nonzero spatial Fourier current, use physical coframe and independently derive temporal/space action from original v61 triangle geometry. This requires replacing declared unit time/hopping/absolute plaquette coefficient by derived charged transfer; do not infer alpha from this single-square spectrum. Manager independent audit requested. No original research or protected files changed.

## square.py
```python
"""Conditional native-ray square transfer; Fourier-Bessel angular integration."""
import sys,hashlib,numpy as np
from pathlib import Path
from scipy.special import roots_laguerre,iv
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator,eigsh,cg
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(l for l in src.decode().split('# For any 50-component complex vertex scalar')[0].splitlines() if not l.startswith(('Delta=','eta='))),ns)
v=(ns['Eglobal'][:,0]+ns['Eglobal'][:,3])/np.sqrt(2);inds=[]
for name in ns['names']:
 g=ns['geom'][name];inds+=list(range(g['offset'],g['offset']+g['V']))
D=ns['D'];K=(D@D+ns['Cbridge'])[np.ix_(inds,inds)];F=ns['C']@ns['Plinear'];c=ns['r']**2;m=float(v@K@v)
g2=np.array([np.linalg.norm(ns[s]@(F@v)**2)**2 for s in ['P3','P5']]);b=g2.sum()/4
print('native',m,c,g2,b,flush=True)
class Square:
 def __init__(self,R,H,L,sector,w=.5,gain=1,tail=10):
  self.L=L;self.s=s=2*L+1;self.R=R;self.H=H;self.sector=sector;self.w=w;self.gain=gain
  nh=4 if sector is not None else 0;N=4+nh;self.nf=nf=s**N;self.nn=nn=s**4;self.nh=s**nh
  fl=np.indices((s,)*N).reshape(N,-1).T-L;n=fl[:,:4];h=fl[:,4:]
  q=n-np.roll(n,1,axis=1);q=q-2*h if nh else q
  assert np.all(q.sum(1)+2*h.sum(1)==0)
  self.gen=n.sum(1)/4;self.radshape=(R,)*4+(H,)*nh;self.nr=nr=int(np.prod(self.radshape));self.dim=nf*nr
  ur,wr=roots_laguerre(R);a=np.sqrt(ur/(m/2+2*c));rad=[a]*4;weights=[wr]*4;qs=[q[:,i] for i in range(4)]
  if nh:
   uh,wh=roots_laguerre(H);hh=np.sqrt(uh/([18,16][sector]/2+c));rad += [hh]*4;weights += [wh]*4;qs += [h[:,i] for i in range(4)]
  def root(r,ww,k):
   B=np.sqrt(ww[:,None]*ww[None,:])*iv(k,c*r[:,None]*r[None,:]);e,V=eigh(B);assert min(e)>-1e-13;return (V*np.sqrt(np.maximum(e,0)))@V.T
  self.roots=[]
  for r,ww,q in zip(rad,weights,qs):
   A=np.array([root(r,ww,k) for k in range(int(max(abs(q)))+1)]);self.roots.append(A[abs(q)])
  self.gc=np.prod(iv(abs(n),.5)/iv(0,.5),axis=1)
  rr=np.stack(np.meshgrid(*rad,indexing='ij')).reshape(N,-1);self.rr=rr;self.quart=np.exp(-b*np.sum(rr[:4]**4,axis=0))
  ff=np.indices((s,)*4).reshape(4,-1).T;self.d=ff[:,None,:]-ff[None,:,:];ar=np.stack(np.meshgrid(*([a]*4),indexing='ij')).reshape(4,-1);self.coeff=c*ar*np.roll(ar,-1,axis=0)
  self.blocks=np.zeros((3,R**4,nn,nn));self.tailerr=0
  for k in range(-tail,tail+1):
   M=self.term(k);self.blocks[0]+=M;self.blocks[1]+=k*M;self.blocks[2]-=k*k*M
   if abs(k)>=tail-1:self.tailerr=max(self.tailerr,float(np.max(abs(k*k*M))))
  assert self.tailerr<1e-12
  assert np.max(abs(self.blocks[0]-self.blocks[0].transpose(0,2,1)))<1e-12
  assert np.max(abs(self.blocks[1]+self.blocks[1].transpose(0,2,1)))<1e-12
  self.hm=[];dd=np.arange(s)[:,None]-np.arange(s)[None,:]
  for i in range(nh):self.hm.append(iv(abs(dd)[None,:,:],(gain*np.sqrt(g2[sector])*rr[i]**2*rr[4+i])[:,None,None]))
 def term(self,k):return iv(abs(k),self.w)*np.prod(iv(abs(self.d[None,:,:,:]-k),self.coeff.T[:,None,None,:]),axis=-1)
 def ax(self,x,A,j):
  y=np.moveaxis(x,j+1,-1);y=np.einsum('f...i,fai->f...a',y,A,optimize=True);return np.moveaxis(y,-1,j+1)
 def rt(self,x):
  y=x.reshape((self.nf,)+self.radshape)
  for j,A in enumerate(self.roots):y=self.ax(y,A,j)
  return y.reshape(self.nf,self.nr)*self.gc[:,None]
 def op(self,x,order=0,block=None):
  y=self.rt(x).T.reshape((self.nr,)+(self.s,)*(4+len(self.hm)))
  for j,A in enumerate(self.hm):y=self.ax(y,A,4+j)
  y=y.reshape(self.R**4,-1,self.nn,self.nh)
  M=self.blocks[order] if block is None else block
  y=np.einsum('rij,rhjz->rhiz',M,y,optimize=True).reshape(self.nr,self.nf)
  return self.rt((y*self.quart[:,None]).T).ravel()
 def parity(self,x,sign):
  y=x.reshape(self.nf,self.nr);return ((y+sign*y[::-1])/2).ravel()
 def run(self):
  N=self.dim;op=LinearOperator((N,N),matvec=self.op,dtype=float);rng=np.random.default_rng(22);x=rng.normal(size=N);y=rng.normal(size=N)
  assert abs(x@(op@y)-y@(op@x))<1e-10*max(1,abs(x@(op@y)))
  if N<=100:
   A=np.column_stack([op@e for e in np.eye(N)]);ev,V=eigh(A);assert min(ev)>-1e-12*max(ev)
  else:ev,V=eigsh(op,k=2,which='LA',v0=x,tol=1e-11)
  lam=ev[-1];p=self.parity(V[:,-1],1);p/=np.linalg.norm(p);res=np.linalg.norm(op@p/lam-p);assert res<1e-8
  def T(x):return self.parity(op@x/lam,-1)
  M=LinearOperator((N,N),matvec=lambda x:x-T(x),dtype=float)
  def inv(u):
   if np.linalg.norm(u)<1e-22:return u
   a,info=cg(M,u,rtol=1e-12,atol=0);assert info==0;assert np.linalg.norm(M@a-u)<1e-10*np.linalg.norm(u);return a
  u=self.parity(self.op(p,1)/lam,-1);seag=-float(p@self.op(p,2)/lam);relax=2*float(u@inv(u));mag=seag-relax
  z=(self.gen[:,None]*p.reshape(self.nf,self.nr)).ravel();electric=float(z@(2*inv(z)-z))
  fd=[]
  if self.dim<=20000:
   for eps in [.02,.01]:
    B=sum(np.exp(1j*k*eps)*self.term(k) for k in range(-10,11))
    J=LinearOperator((N,N),matvec=lambda x:self.op(x,block=B),dtype=complex);ell=eigsh(J,k=1,which='LA',v0=p.astype(complex),tol=1e-12,return_eigenvectors=False)[0];fd.append(float(-2*np.log(ell/lam)/eps**2))
   assert abs(fd[-1]-mag)<max(1e-7,abs(mag)*1e-4)
  assert mag>=-1e-10 and electric>=-1e-12
  if self.w==0:assert abs(mag)<1e-14
  return dict(R=self.R,H=self.H,L=self.L,sector=self.sector,w=self.w,gain=self.gain,dim=N,lambda0=lam,gap=-np.log(ev[-2]/lam),res=res,tail=self.tailerr,mag=mag,seag=seag,relax=relax,electric=electric,fd=fd)
if __name__=='__main__':
 for args in [(1,1,1,None),(2,1,1,None),(3,1,1,None),(2,1,2,None),(1,1,1,0),(1,1,1,1),(1,1,1,0,0),(1,1,1,0,.5,0),(2,1,1,0),(2,1,1,1)]:
  print(Square(*args).run(),flush=True)
```

## loop.py
```python
"""Finite time worldline winding test and independent angular quadrature."""
import numpy as np
from scipy.special import iv
from square import Square,c
q=Square(1,1,1,None)
G=16;a=np.arange(G)*2*np.pi/G;A=np.stack(np.meshgrid(*([a]*4),indexing='ij'));flux=A.sum(0)
W=np.exp(np.einsum('i,i...->...',q.coeff[:,0],np.cos(A))+.5*np.cos(flux))
for j,f in enumerate([W,-.5*np.sin(flux)*W,(.25*np.sin(flux)**2-.5*np.cos(flux))*W]):
 C=np.fft.fftn(f)/G**4;idx=tuple((q.d%G).transpose(2,0,1));B=q.blocks[j,0]*(1j if j==1 else 1)
 err=np.max(abs(C[idx]-B));print('independent angular FFT',j,err);assert err<1e-12
# D is diagonal for radial R=1, so unsymmetrized transfer weights are positive.
diag=q.rt(np.ones(q.nf)).ravel()**2
for scale in [0,1/16,1/8,1/4,1/2,1]:
 q.coeff[:]=c*q.rr[:4,0,None]*np.roll(q.rr[:4,0,None],-1,axis=0)*scale
 terms=[q.term(k)[0]*q.quart[0] for k in range(-8,9)]
 den=num=0.
 for i,A in enumerate(terms):
  for j,B in enumerate(terms):
   P=np.sum((diag[:,None]*diag[None,:])*A*B.T);den+=P;num+=(i+j-16)**2*P
 # positive, cancellation-free two-slice winding variance per time step.
 v=num/(2*den)
 S=sum(terms);S1=sum((k-8)*A for k,A in enumerate(terms));S2=-sum((k-8)**2*A for k,A in enumerate(terms))
 R=np.sqrt(diag[:,None]*diag[None,:]);S*=R;S1*=R;S2*=R
 direct=-np.trace(S2@S-S1@S1)/np.trace(S@S)
 assert abs(v-direct)<1e-15
 print('scale',scale,'var/time',v,'var/scale^4',v/scale**4 if scale else None,'trace_check',direct,flush=True)
 if scale==0:assert v==0
# Independent radial/control refinements
for a in [(1,2,1,0),(1,2,1,1),(1,1,2,None)]:print(Square(*a).run(),flush=True)
```

## pole.py
```python
"""Odd current connected spectral measure, independent moment check."""
import numpy as np
from scipy.sparse.linalg import eigsh,LinearOperator
from scipy.linalg import eigh
from square import Square
for args in [(1,1,1,None),(2,1,1,None),(3,1,1,None),(1,1,2,None),(1,1,1,0),(1,1,1,1),(2,1,1,0),(2,1,1,1)]:
 q=Square(*args);N=q.dim;op=LinearOperator((N,N),matvec=q.op,dtype=float)
 ev,V=eigsh(op,k=1,which='LA',v0=np.ones(N),tol=1e-12);lam=ev[0];p=q.parity(V[:,0],1);p/=np.linalg.norm(p)
 def T(x):return q.parity(q.op(x)/lam,-1)
 z=(q.gen[:,None]*p.reshape(q.nf,q.nr)).ravel()
 for name,u in [('relative_flux',q.parity(q.op(p,1)/lam,-1)),('joint_phase',(z-T(z)))]:
  norm=u@u;Q=[];x=u/np.sqrt(norm)
  for _ in range(16):
   Q.append(x);M=np.array(Q);y=T(x)
   for j in range(2):y-=M.T@(M@y)
   if np.linalg.norm(y)<1e-13:break
   x=y/np.linalg.norm(y)
  M=np.array(Q);Tm=M@np.column_stack([T(x) for x in M]);e,V=eigh((Tm+Tm.T)/2);wt=V[0]**2
  idx=np.flatnonzero((wt>1e-8)&(e>0))[-1];vec=M.T@V[:,idx];res=np.linalg.norm(T(vec)-e[idx]*vec);assert res<1e-8
  direct=u.copy();err=0
  for k in range(5):
   err=max(err,abs(u@direct/norm-np.sum(wt*e**k)));direct=T(direct)
  assert err<1e-10
  print(args,name,'gap',-np.log(e[idx]),'weight',wt[idx],'C1',norm,'res',res,'momenterr',err,flush=True)
```

## results.txt
```text
native 3.384414077444636 1.3357057070547476 [0.54169697 0.075     ] 0.1541742419234328
{'R': 1, 'H': 1, 'L': 1, 'sector': None, 'w': 0.5, 'gain': 1, 'dim': 81, 'lambda0': np.float64(1.2410731552908107), 'gap': np.float64(6.612449144645449), 'res': np.float64(4.86276147761547e-16), 'tail': 2.0119243918705155e-47, 'mag': 0.0002568204694224346, 'seag': 0.0002597871282766124, 'relax': 2.966658854177785e-06, 'electric': 1.722201480392825e-05, 'fd': [0.00025681190833954927, 0.00025681831493117214]}
{'R': 2, 'H': 1, 'L': 1, 'sector': None, 'w': 0.5, 'gain': 1, 'dim': 1296, 'lambda0': np.float64(1.210126471858118), 'gap': np.float64(3.614199918596293), 'res': np.float64(4.15378889715585e-16), 'tail': 1.949154160181116e-32, 'mag': 0.0003184223445366607, 'seag': 0.00032143750944046675, 'relax': 3.0151649038060092e-06, 'electric': 2.1050843305545654e-05, 'fd': [0.00031841172657647444, 0.00031841968648818554]}
{'R': 3, 'H': 1, 'L': 1, 'sector': None, 'w': 0.5, 'gain': 1, 'dim': 6561, 'lambda0': np.float64(1.2105617154530186), 'gap': np.float64(3.6466287671995716), 'res': np.float64(2.813226406152598e-16), 'tail': 7.254427259340632e-25, 'mag': 0.00031630925747898277, 'seag': 0.0003193226082293837, 'relax': 3.0133507504009495e-06, 'electric': 2.091936100958615e-05, 'fd': [0.0003162987155649791, 0.0003163066322785769]}
```

## hidden.txt
```text
native 3.384414077444636 1.3357057070547476 [0.54169697 0.075     ] 0.1541742419234328
{'R': 1, 'H': 1, 'L': 1, 'sector': 0, 'w': 0.5, 'gain': 1, 'dim': 6561, 'lambda0': np.float64(1.2654352326260785), 'gap': np.float64(6.612355736482661), 'res': np.float64(4.567431907969543e-16), 'tail': 2.0119243918705155e-47, 'mag': 0.00025682071624511503, 'seag': 0.0002597873886385994, 'relax': 2.9666723934843826e-06, 'electric': 1.722339957333841e-05, 'fd': [0.00025681215647440806, 0.0002568185902664858]}
{'R': 1, 'H': 1, 'L': 1, 'sector': 1, 'w': 0.5, 'gain': 1, 'dim': 6561, 'lambda0': np.float64(1.2672426071172331), 'gap': np.float64(6.612433156416109), 'res': np.float64(7.872219236514506e-16), 'tail': 2.0119243918705155e-47, 'mag': 0.0002568205113204242, 'seag': 0.0002597871724729034, 'relax': 2.9666611524791966e-06, 'electric': 1.722224987284382e-05, 'fd': [0.00025681195718936484, 0.00025681838598544664]}
{'R': 1, 'H': 1, 'L': 1, 'sector': 0, 'w': 0, 'gain': 1, 'dim': 6561, 'lambda0': np.float64(1.1895892347958654), 'gap': np.float64(6.616669587521913), 'res': np.float64(1.6670253559273007e-15), 'tail': 0, 'mag': -0.0, 'seag': -0.0, 'relax': 0.0, 'electric': 1.5565950673539054e-05, 'fd': [7.216449660063522e-12, 2.886579864025409e-11]}
{'R': 1, 'H': 1, 'L': 1, 'sector': 0, 'w': 0.5, 'gain': 0, 'dim': 6561, 'lambda0': np.float64(1.261952351824746), 'gap': np.float64(6.612449144645452), 'res': np.float64(2.0668405968583587e-16), 'tail': 2.0119243918705155e-47, 'mag': 0.0002568204694224344, 'seag': 0.0002597871282766122, 'relax': 2.9666588541777807e-06, 'electric': 1.7222014803928366e-05, 'fd': [0.0002568119194417801, 0.000256818339356079]}
```

## refine.txt
```text
native 3.384414077444636 1.3357057070547476 [0.54169697 0.075     ] 0.1541742419234328
{'R': 2, 'H': 1, 'L': 1, 'sector': 0, 'w': 0.5, 'gain': 1, 'dim': 104976, 'lambda0': np.float64(1.2382717638625462), 'gap': np.float64(3.6077116124604145), 'res': np.float64(3.7125125635784506e-16), 'tail': 1.949154160181116e-32, 'mag': 0.0003224185584707411, 'seag': 0.0003254369843759448, 'relax': 3.0184259052037064e-06, 'electric': 2.130666518747146e-05, 'fd': []}
{'R': 2, 'H': 1, 'L': 1, 'sector': 1, 'w': 0.5, 'gain': 1, 'dim': 104976, 'lambda0': np.float64(1.236315300600225), 'gap': np.float64(3.613188542598314), 'res': np.float64(9.94642135755563e-16), 'tail': 1.949154160181116e-32, 'mag': 0.0003190324648475359, 'seag': 0.00032204812792049247, 'relax': 3.0156630729565366e-06, 'electric': 2.1090012853073084e-05, 'fd': []}
```

## loop.txt
```text
native 3.384414077444636 1.3357057070547476 [0.54169697 0.075     ] 0.1541742419234328
independent angular FFT 0 2.220446049250313e-16
independent angular FFT 1 1.6633996995872393e-16
independent angular FFT 2 1.8638526624248452e-16
scale 0 var/time 0.0 var/scale^4 None trace_check -0.0
scale 0.0625 var/time 4.106573236949792e-09 var/scale^4 0.00026912838365674156 trace_check 4.1065732369483344e-09
scale 0.125 var/time 6.566882054583269e-08 var/scale^4 0.0002689794889557307 trace_check 6.56688205458343e-08
scale 0.25 var/time 1.048378475367406e-06 var/scale^4 0.00026838488969405593 trace_check 1.048378475367406e-06
scale 0.5 var/time 1.662638160538105e-05 var/scale^4 0.0002660221056860968 trace_check 1.6626381605381056e-05
scale 1 var/time 0.00025681693126317437 var/scale^4 0.00025681693126317437 trace_check 0.00025681693126317453
{'R': 1, 'H': 2, 'L': 1, 'sector': 0, 'w': 0.5, 'gain': 1, 'dim': 104976, 'lambda0': np.float64(1.2656210053277803), 'gap': np.float64(5.468648059379758), 'res': np.float64(1.1132026188645664e-15), 'tail': 2.0119243918705155e-47, 'mag': 0.00025682072007854453, 'seag': 0.00025978739268231476, 'relax': 2.966672603770256e-06, 'electric': 1.722342108237979e-05, 'fd': []}
{'R': 1, 'H': 2, 'L': 1, 'sector': 1, 'w': 0.5, 'gain': 1, 'dim': 104976, 'lambda0': np.float64(1.2674827517657927), 'gap': np.float64(5.264702524735083), 'res': np.float64(2.3442835798330184e-16), 'tail': 2.0119243918705155e-47, 'mag': 0.000256820512088733, 'seag': 0.00025978717328335873, 'relax': 2.9666611946256935e-06, 'electric': 1.7222254183878456e-05, 'fd': []}
{'R': 1, 'H': 1, 'L': 2, 'sector': None, 'w': 0.5, 'gain': 1, 'dim': 625, 'lambda0': np.float64(1.2410731555126806), 'gap': np.float64(6.6124468383542), 'res': np.float64(1.5052842877890642e-16), 'tail': 2.087522365264518e-34, 'mag': 0.00025682047328406504, 'seag': 0.0002597872255964908, 'relax': 2.9667523124257416e-06, 'electric': 1.722212077239221e-05, 'fd': [0.0002568119144457762, 0.00025681832381295645]}
```

## pole.txt
```text
native 3.384414077444636 1.3357057070547476 [0.54169697 0.075     ] 0.1541742419234328
(1, 1, 1, None) relative_flux gap 6.635780205693606 weight 0.005853549027561916 C1 1.4832984958217742e-06 res 4.663336197118264e-19 momenterr 1.0164395367051604e-20
(1, 1, 1, None) joint_phase gap 6.635780205693607 weight 0.9141549473068156 C1 1.7139433150595757e-05 res 1.4709419984872453e-18 momenterr 3.3306690738754696e-16
(2, 1, 1, None) relative_flux gap 6.544344560176433 weight 0.008659392650522499 C1 1.5075426575898738e-06 res 2.6644677517775493e-18 momenterr 1.3552527156068805e-19
(2, 1, 1, None) joint_phase gap 6.5443445601764365 weight 0.9288483846375798 C1 2.0938511168191287e-05 res 2.8769352089110024e-18 momenterr 1.1102230246251565e-16
(3, 1, 1, None) relative_flux gap 6.547502721082362 weight 0.008549718202702651 C1 1.5066359504946269e-06 res 1.3887610274124708e-18 momenterr 2.220446049250313e-16
(3, 1, 1, None) joint_phase gap 6.547502721082362 weight 0.9284350317235609 C1 2.0808130414834257e-05 res 9.984721931207255e-19 momenterr 8.470329472543003e-22
(1, 1, 2, None) relative_flux gap 6.635777914953306 weight 0.005853753853625079 C1 1.483345222997344e-06 res 9.266041627104545e-19 momenterr 2.220446049250313e-16
(1, 1, 2, None) joint_phase gap 6.635777914953305 weight 0.9141527988458604 C1 1.713953861113257e-05 res 8.248063882229123e-19 momenterr 2.220446049250313e-16
(1, 1, 1, 0) relative_flux gap 6.635687165964511 weight 0.0058540217482693155 C1 1.4833052630054168e-06 res 3.6515020571717393e-19 momenterr 3.3881317890172014e-20
(1, 1, 1, 0) joint_phase gap 6.635687165964511 weight 0.9141610830334479 C1 1.7140803067981724e-05 res 6.387042216816648e-19 momenterr 1.1102230246251565e-16
(1, 1, 1, 1) relative_flux gap 6.635764295208682 weight 0.005853629092054268 C1 1.4832996445520868e-06 res 1.1876553735150936e-18 momenterr 2.150669592637872e-23
(1, 1, 1, 1) joint_phase gap 6.635764295208682 weight 0.9141559731222944 C1 1.7139665690144856e-05 res 4.585799606702525e-19 momenterr 2.220446049250313e-16
(2, 1, 1, 0) relative_flux gap 6.53800063299457 weight 0.008870891708857642 C1 1.5091724584629867e-06 res 1.4647034170842214e-18 momenterr 3.3306690738754696e-16
(2, 1, 1, 0) joint_phase gap 6.538000632994568 weight 0.9296411193100532 C1 2.119214998721582e-05 res 3.883202715125369e-18 momenterr 4.440892098500626e-16
(2, 1, 1, 1) relative_flux gap 6.543363663344538 weight 0.008691582189691743 C1 1.5077916358222503e-06 res 3.599417218567803e-18 momenterr 6.776263578034403e-21
(2, 1, 1, 1) joint_phase gap 6.543363663344539 weight 0.9289709115105345 C1 2.0977346892476786e-05 res 3.0024720373912683e-18 momenterr 2.220446049250313e-16
```
