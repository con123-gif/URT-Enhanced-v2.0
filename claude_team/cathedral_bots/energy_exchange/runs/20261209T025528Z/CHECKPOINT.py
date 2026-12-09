"""
NOV7 dressed-bound-pair spectator return, 20261209T025528Z
Conditional construction, manager replay requested. No gate promotion.
Source: original NOV7 git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348.
AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00,
RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd (opening) read.
Seven Dec8 packages materialized, relevant report openings read, native exchange
and original-action audit reviewed. Own 004929Z (437b791470929002d4708d1e9dfab89bc2a232ab)
and 014855Z (f9a6a1bd3797885ffd3c86b1c01a2808e1b36fa8) reports read.
Recent sibling hidden_selector 697e599c2fb5e80158361fa033b2284e42627561 and
independent audit ac43a5891b958f91adacae1c36b66c63c074e164 inspected
(commit metadata and compressed bundle headers, not full report).
Library title search empty; mounted 135100Z package supplies native source.
Historical reconciliation incomplete. No independent review or fresh CI.

The previous charge-three contact-resummed finite Hamiltonian used a bare
protected corner parent. Remove isolated dressing before measuring connected
breakup. Same conditional external Lorentzian time, internal 24-clock, unit
cubic spatial lattice, positive-charge RWA and stripped common cubic gain;
none is a derived physical normalization. Retain the whole lowest fivefold
vertex eigenspace, both history quartets, total charge=3, momentum=0, K=15.
B is actual NOV7 tensor pair map with all spectator assignments and Bose factors.
H=[[F,dB],[B^T d,E+B^T B]], d=M^-1/2; positive square completion.
Momentum groups {0,corner} or all 8 cubic 0/pi corners; formal volume group size.
No bath temperature, injected flux, measured inputs or target gain.

Freeze one spectator j, let C=B_j on supported triple columns, ee=their free
energies, ff=F_j and dd=d_j. For z<min(ee), A=C diag(1/(ee-z)) C^T>=0.
The exact Schur bound equation is
 [diag(ff)-diag(dd) A(I+A)^(-1) diag(dd)]h=z h,
 x=-diag(1/(ee-z)) C^T (I+A)^(-1) diag(dd)h.
Smallest Schur eigenvalue minus z strictly decreases since A increases
and A(I+A)^(-1)=I-(I+A)^(-1) increases. Sign change gives unique lowest root.
Normalize embedded psi, verify H0 psi=z psi for frozen spectator H0.
This removes isolated dressing exactly within projected model (not an
asymptotic continuum bound state; occupation enhancement by spectator included).
Define eps=<psi,H psi>, Q=I-|psi><psi|, v=QH psi, a=<psi,Psi>.
Exact Feshbach equation:
 a'=-i eps a-i<v,exp(-i QHQ t) Q Psi(0)>
    -integral_0^t <v,exp(-i QHQ(t-u))v> a(u)du.
Positive reciprocal spectral measure dS=<v,P_QHQ(dE)v>, zeroth moment ||v||²,
first moment <v,QHQ v>. Since H is real symmetric, transition probability
psi->v/||v|| equals reverse. Dressed survival curvature -2||v||².
Duhamel after subtracting eps gives loss <= t²||v||².
Sector signed current J_s=2 Im<d P_s h,Bx>, triple current -sum J_s.
Conserved ledger F·|h|²+E·|x|²+||Bx||²+2 Re<dh,Bx>.
Evolve three inequivalent pure starts, dressed state, normalized connected
residual, triple-only coherent energy-matched mixture (i relative phase).
First and third equal mean energies, not identical energy distributions;
second mean differs. Evolve actual reservoir amplitudes and correlations.
Smoothed Lorentzian densities are not continuum on-shell rates.

Three grids: dimensions 6175,88695,50525. Connected variance
1.4623356225626637e-6,1.0988534367637044e-7,2.522997942069259e-6.
40-step density at eta=.1 respectively 8.114575805824826e-7,
6.051790025763498e-8,1.3116855606167344e-6. Nonzero but unconverged.
At t=30 dressed survival .999961390,.999996860,.999926798.
Full-clock bare parent P5 fell to .79656503 by t=30 in prior run; dressed
P5 stays .911412865 from .911497644. Prior substantial bare loss is not
evidence for substantial connected breakup; no asymptotic stability implied.
Max frozen residual 8.16e-15, norm 7.57e-13, energy 4.33e-12,
reciprocal transition discrepancy 1.21e-17. All individual grid assertions
passed locally. Combined run timed out during third time evolution;
third rerun independently completed. No volume convergence, physical
width, stationary bias or physical gate closure. Neither physical gate
closed. No prior sources, RH archives or workflows changed.

NEXT: thermodynamic-volume scaling using density-normalized spectator wave
packet and continuous cubic momenta, all polarizations, energy-shell limit
before weak-coupling Markov limit. Include neutral sector and actual
normalization. No target insertion or fitting.
REPRODUCE: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
Place this script next to nov7.py. OPENBLAS_NUM_THREADS=1 python -u CHECKPOINT.py
(allow >60s). Python 3.10+, numpy scipy git.
Original executed code git blob e1f6992f5a284ff1014e4001cb38faf235fc993a
(the following code has the documentation prepended).
Captured stdout (first two runs, third separate):
grid 3 [0, 7] dimension 6175 nnz 129600 bare 9.515437924912371 dressed 9.511802328522112 threshold 9.554873807950722 full mean 9.51180963020352 pair residual 4.788983758661743e-15 connected residual squared 1.4623356225626637e-06 P5 dressed 0.9471541180972495
Lanczos 20 first moment 1.2740115178705291e-05 S at full mean [(0.2, 9.281539700315457e-07), (0.1, 8.131841219218311e-07), (0.05, 5.097746674265781e-07)]
Lanczos 40 first moment 1.2740115178705305e-05 S at full mean [(0.2, 9.280136257281096e-07), (0.1, 8.114575805824826e-07), (0.05, 5.117165014092005e-07)]
initial energies [9.51180963 8.71216907 9.51180963]
t 0.0 dressed overlap [1.00000000e+00 7.92725151e-36 0.00000000e+00] P5 [0.94715412 0.9684929  0.        ] AAA [0.05284359 0.02284519 1.        ] J5 [0. 0. 0.] HA conditional cov weighted [-4.44089210e-16 -5.31036027e-05  0.00000000e+00]
t 10.0 dressed overlap [9.99921163e-01 5.26515404e-05 7.41071076e-13] P5 [9.47256380e-01 9.45359815e-01 4.64551895e-05] AAA [0.05274106 0.04598198 0.99995277] J5 [ 1.35251132e-05 -1.56541064e-03 -2.18120798e-05] HA conditional cov weighted [-1.69557136e-07 -2.50441423e-04 -5.61168382e-07]
t 20.0 dressed overlap [9.99871539e-01 8.64446577e-05 1.76996819e-12] P5 [9.47292835e-01 9.50068239e-01 4.07427121e-05] AAA [0.05270482 0.04129563 0.99995909] J5 [-8.79948516e-06  2.30663023e-03  8.68695685e-06] HA conditional cov weighted [-3.75102052e-08 -1.75872821e-04 -2.08242431e-07]
t 30.0 dressed overlap [9.99961390e-01 1.93235213e-05 3.22228900e-12] P5 [9.47154289e-01 9.57624313e-01 4.93159389e-05] AAA [0.05284327 0.03376738 0.99995003] J5 [-1.11823086e-05  2.25277969e-04 -3.99102497e-05] HA conditional cov weighted [-9.73990950e-08 -1.21863424e-04  1.97765809e-07]
energy/norm/reciprocity residuals 2.282618538629322e-12 3.809175197488912e-13 7.928228386300251e-19
grid 3 [0, 1, 2, 3, 4, 5, 6, 7] dimension 88695 nnz 2054400 bare 9.515437924912371 dressed 9.513977780139406 threshold 9.554873807950722 full mean 9.513978331403148 pair residual 6.837044413576869e-15 connected residual squared 1.0988534367637044e-07 P5 dressed 0.9837850058445361
Lanczos 20 first moment 9.563563218070938e-07 S at full mean [(0.2, 6.885641756338248e-08), (0.1, 6.117511204058631e-08), (0.05, 3.8550933305022455e-08)]
Lanczos 40 first moment 9.563563218070927e-07 S at full mean [(0.2, 6.875495086009181e-08), (0.1, 6.051790025763498e-08), (0.05, 3.876500040738192e-08)]
initial energies [9.51397833 8.70322001 9.51397833]
t 0.0 dressed overlap [1.00000000e+00 1.13331843e-35 0.00000000e+00] P5 [0.98378501 0.97398802 0.        ] AAA [0.0162146  0.01732493 1.        ] J5 [0. 0. 0.] HA conditional cov weighted [ 0.00000000e+00 -5.17009428e-05  0.00000000e+00]
t 10.0 dressed overlap [9.99994193e-01 3.76300415e-06 9.66844751e-16] P5 [9.83792528e-01 9.62699201e-01 1.36277812e-05] AAA [0.01620706 0.02863797 0.9999862 ] J5 [ 1.04460302e-06  7.32830533e-04 -5.06150482e-06] HA conditional cov weighted [-1.26086905e-08 -1.23946600e-04 -2.87820628e-08]
t 20.0 dressed overlap [9.99990267e-01 6.33432097e-06 1.15415716e-16] P5 [9.83795887e-01 9.66506011e-01 1.03000355e-05] AAA [0.01620372 0.02484323 0.99998963] J5 [-5.60618154e-07  2.25882283e-03  1.03764263e-05] HA conditional cov weighted [-2.54497889e-09 -6.79597522e-05 -8.67738369e-08]
t 30.0 dressed overlap [9.99996860e-01 1.60171877e-06 3.68267171e-16] P5 [9.83785873e-01 9.63052549e-01 9.03813858e-06] AAA [0.01621372 0.02828811 0.99999083] J5 [-8.95872908e-07  2.26564443e-03 -5.35539589e-06] HA conditional cov weighted [-7.65072850e-09 -9.21328572e-05  8.56941093e-09]
energy/norm/reciprocity residuals 1.4654943925052066e-12 3.355093980417223e-13 3.197549375884984e-19
grid 1 [0, 7] dimension 50525 nnz 1156800 bare 9.515437924912371 dressed 9.506439567024428 threshold 9.554873807950722 full mean 9.506451566749137 pair residual 8.159494143810351e-15 connected residual squared 2.522997942069259e-06 P5 dressed 0.9114976442790517
Lanczos 20 first moment 2.2039328185096534e-05 S at full mean [(0.2, 1.5005626734930059e-06), (0.1, 1.311077849051335e-06), (0.05, 8.565414735985511e-07)]
Lanczos 40 first moment 2.2039328185096226e-05 S at full mean [(0.2, 1.5010648201925105e-06), (0.1, 1.3116855606167344e-06), (0.05, 8.459539652220825e-07)]
initial energies [9.50645157 8.73537303 9.50645157]
t 0.0 dressed overlap [1.00000000e+00 4.59177481e-39 0.00000000e+00] P5 [0.91149764 0.92303072 0.        ] AAA [0.08848965 0.06875248 1.        ] J5 [0. 0. 0.] HA conditional cov weighted [-4.44089210e-16 -5.16673073e-05  0.00000000e+00]
t 10.0 dressed overlap [9.99872616e-01 8.05101041e-05 3.95504223e-13] P5 [9.11668510e-01 8.68751460e-01 4.08083157e-05] AAA [0.08831835 0.12302095 0.99995777] J5 [ 2.04810781e-05 -4.01857703e-03 -1.61917992e-07] HA conditional cov weighted [-2.65455820e-07 -4.33906721e-04 -6.58192140e-07]
t 20.0 dressed overlap [9.99799961e-01 1.19569235e-04 1.30262838e-12] P5 [9.11677477e-01 8.06911395e-01 3.72543404e-05] AAA [0.08830976 0.18478999 0.99996111] J5 [-2.08882034e-05 -4.87266368e-03 -3.45566676e-05] HA conditional cov weighted [-6.34136965e-08 -7.97019213e-04  7.12203820e-07]
t 30.0 dressed overlap [9.99926798e-01 2.23745696e-05 2.17382915e-12] P5 [9.11412865e-01 7.48854829e-01 1.77986495e-05] AAA [0.08857419 0.24288575 0.99998183] J5 [-1.86990728e-05 -6.39983759e-03 -1.03561980e-05] HA conditional cov weighted [-1.50410375e-07 -1.26073916e-03  4.13218388e-07]
energy/norm/reciprocity residuals 4.321876190260809e-12 7.565059689795817e-13 1.2034644114589099e-17
THIRD GRID ASSERTIONS PASSED
"""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import LinearOperator, expm_multiply
from pathlib import Path
from itertools import combinations_with_replacement
import subprocess
p=Path('nov7.py'); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(x for x in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not x.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
idx=[i for g in s['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];D=s['D'];w,U=eigh((D@D+s['Cbridge'])[np.ix_(idx,idx)]);a=np.where(abs(w-2)<1e-8)[0];assert len(a)==5
X=s['C']@s['Plinear']@U[:,a];Q=np.column_stack([eigh(s['P'+str(j)])[1][:,-4:] for j in (3,5)]);T=np.einsum('fa,fi,fj->aij',Q,X,X);N=s['N'];r=s['r'];theta=s['theta'];K=15
# Momentum subgroups of actual cubic L=4*popcount, XOR conservation.
def run(step,ps):
 V=len(ps);ks=list(range(0,N,step)); modes=[(k,p,i) for k in ks for p in ps for i in range(5)];lookup={x:i for i,x in enumerate(modes)};n=len(modes)
 e=np.array([np.sqrt(2+2*r*r*(1-np.cos(theta-2*np.pi*k/N))+4*p.bit_count()) for k,p,i in modes]);M=np.array([np.sqrt((18 if f<4 else 16)+2*r*r*(1-np.cos(2*theta-2*np.pi*((K-k)%N)/N))+4*p.bit_count()) for k,p,i in modes for f in range(8)]);F=M+np.repeat(e,8);d=1/np.sqrt(M)
 pairs={}
 for u,v in combinations_with_replacement(range(n),2):
  k,p,i=modes[u];l,q,j=modes[v];pairs.setdefault(((k+l)%N,p^q),[]).append((u,v))
 triples={};E=[];rows=[];cols=[];vals=[]
 for j,(k,p,i) in enumerate(modes):
  for u,v in pairs[((K-k)%N,p)]:
   key=tuple(sorted((j,u,v)));c=triples.get(key)
   if c is None:c=len(E);triples[key]=c;E.append(sum(e[x] for x in key))
   bos=np.sqrt((1+(u==j))*(1+(v==j)+(v==u)))/(1+(u==v));t=T[:,modes[u][2],modes[v][2]]*bos/np.sqrt(N*V*e[u]*e[v]);rows.extend(range(8*j,8*j+8));cols.extend([c]*8);vals.extend(t)
 B=coo_matrix((vals,(rows,cols)),shape=(len(F),len(E))).tocsr();B.eliminate_zeros();E=np.array(E);J=len(F);dim=J+len(E);del rows,cols,vals,triples,pairs
 def apply(Z):
  h=Z[:J];x=Z[J:];b=B@x;return np.vstack((F[:,None]*h+d[:,None]*b,E[:,None]*x+B.T@(b+d[:,None]*h)))
 def H(z):return apply(z.reshape(dim,-1)).reshape(z.shape)
 # Exact dressed frozen-spectator bound state, solve 8x8 nonlinear Schur below threshold.
 j=lookup[(9,7,0)];sl=slice(8*j,8*j+8);B0=B[sl];supp=np.unique(B0.indices);C=B0[:,supp].toarray();ee=E[supp];dd=d[sl];ff=F[sl];assert ff.min()<ee.min()
 def mat(z):
  A=(C/(ee-z))@C.T;return np.diag(ff)-(dd[:,None]*np.linalg.solve(np.eye(8)+A,A))*dd[None,:]
 z=brentq(lambda z:eigh(mat(z),eigvals_only=True)[0]-z,ff.min()-1,ff.min(),xtol=1e-13);h=eigh(mat(z))[1][:,0];A=(C/(ee-z))@C.T;x=-(C.T@np.linalg.solve(np.eye(8)+A,dd*h))/(ee-z)
 psi=np.zeros(dim);psi[sl]=h;psi[J+supp]=x;psi/=np.linalg.norm(psi)
 def frozen(v):
  u=v[:J];a=v[J:];b=B0@a;y=np.zeros(J);y[sl]=dd*b;return np.r_[F*u+y,E*a+B0.T@(b+dd*u[sl])]
 frozenerr=np.linalg.norm(frozen(psi)-z*psi);assert frozenerr<1e-10
 # The connected residual includes spectator rearrangement and contact, excluding isolated dressing.
 v=H(psi)-z*psi;expect=psi@H(psi);v-=psi*(psi@v);nv=np.linalg.norm(v);assert nv>1e-9 and abs(psi@v)<1e-12
 def Qproj(u):return u-psi*(psi@u)
 def HQ(u):return Qproj(H(Qproj(u)))
 print('grid',step,ps,'dimension',dim,'nnz',B.nnz,'bare',ff.min(),'dressed',z,'threshold',ee.min(),'full mean',expect,'pair residual',frozenerr,'connected residual squared',nv**2,'P5 dressed',np.sum(psi[8*j+4:8*j+8]**2),flush=True)
 def lanczos(o):
  q=v/nv;old=np.zeros_like(q);basis=[];al=[];be=[];b=0
  for k in range(o):
   basis.append(q);u=HQ(q)-b*old;aa=q@u;u-=aa*q
   for y in basis:u-=y*(y@u)
   al.append(aa);b=np.linalg.norm(u)
   if b<1e-12 or k==o-1:break
   be.append(b);old,q=q,u/b
  ev,U=eigh(np.diag(al)+np.diag(be,1)+np.diag(be,-1));m=nv**2*U[0]**2;assert abs(m.sum()-nv**2)<1e-12;assert abs(ev@m-v@HQ(v))<1e-10
  print('Lanczos',o,'first moment',ev@m,'S at full mean',[(eta,float(np.sum(m*eta/np.pi/((expect-ev)**2+eta**2)))) for eta in (.2,.1,.05)],flush=True)
 for o in (20,40):lanczos(o)
 # Third pure preparation: coherent two triple states with the same energy expectation as dressed pair.
 # The i relative phase cancels all real Hamiltonian cross terms.
 Ed=E+np.asarray(B.power(2).sum(axis=0)).ravel();lo=np.argmin(Ed);hi=np.argmax(Ed);assert Ed[lo]<expect<Ed[hi];g=(expect-Ed[lo])/(Ed[hi]-Ed[lo]);Z=np.zeros((dim,3),complex);Z[:,0]=psi;Z[:,1]=v/nv;Z[J+lo,2]=np.sqrt(1-g);Z[J+hi,2]=1j*np.sqrt(g)
 energy=np.sum(Z.conj()*apply(Z),axis=0).real;assert abs(energy[0]-energy[2])<1e-11
 op=LinearOperator((dim,dim),matvec=lambda z:-1j*H(z),rmatvec=lambda z:1j*H(z),matmat=lambda z:-1j*apply(z),rmatmat=lambda z:1j*apply(z),dtype=complex);tr=-1j*(F.sum()+E.sum()+np.sum(B.data**2));print('initial energies',energy,flush=True)
 Y=expm_multiply(op,Z,start=0,stop=30,num=4,traceA=tr);P5=np.arange(J)%8>=4;atom=np.repeat(e,8);err=nr=rec=0
 for t,y in zip(np.linspace(0,30,4),Y):
  h=y[:J];x=y[J:];b=B@x;ph=abs(h)**2;px=abs(x)**2;cross=(d[:,None]*h).conj()*b;ledger=F@ph+E@px+np.sum(abs(b)**2,axis=0)+2*cross.real.sum(axis=0);err=max(err,np.max(abs(ledger-energy)));nr=max(nr,np.max(abs(ph.sum(axis=0)+px.sum(axis=0)-1)));rec=max(rec,abs(abs(psi@y[:,1])**2-abs((v/nv)@y[:,0])**2));p5=ph[P5].sum(axis=0);ha=ph.sum(axis=0);ea=atom@ph;cov=atom[P5]@ph[P5]-p5*ea/np.maximum(ha,1e-30)
  print('t',t,'dressed overlap',abs(psi@y)**2,'P5',p5,'AAA',px.sum(axis=0),'J5',2*cross[P5].imag.sum(axis=0),'HA conditional cov weighted',cov,flush=True)
 print('energy/norm/reciprocity residuals',err,nr,rec,flush=True);assert err<1e-8 and nr<1e-9 and rec<1e-9
if __name__=='__main__':
 for step,ps in [(3,[0,7]),(3,list(range(8))),(1,[0,7])]:run(step,ps)
 print('ALL ASSERTIONS PASSED')
