"""
NOV7 contact-resummed resonance and coherent inverse creation — 20261209T065554Z.
Conditional local construction, manager reproduction requested; no gate promotion.
No RH work. No measured inputs, fitted constants, or desired population.

PROVENANCE: AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d;
claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00;
docs/RESEARCH_STATE.md 3e308e61b16e9b270f3ad036d564d14143ebaafd (relevant opening).
Seven named Dec8 archives materialized and main report openings inspected. Private
checkpoint title search returned no matches; prior attached 135100Z and original
action archive consulted. NOV7 original:
research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 verified from branch and local.
Prior 145418Z finite-energy shell, 224852Z contact continuum, 235340Z moving bound
states, 004929Z recoil, 034756Z coupled MB closure, 045320Z elastic completion read.
Sibling hidden_selector 064343Z (79dd2f27b4181eaa22072feea7fc6136f160c790) opening
read; manager 061551Z, source_interactions 061216Z and spectral_normalization
063152Z bundle headers inspected, payloads not unpacked. Not exhaustive history.

CONSTRUCTION: Same explicit spatial hypothesis as 224852Z: canonical Lorentzian
external time, internal 24-clock, charge-two RWA with unit cubic nearest-neighbor
spatial difference L(p)=2 sum(1-cos p_j), common stripped unit cubic and contact
gains. Original NOV7 inserts relative gain and entropy rail, neither used here.
Not derived physical kinetic terms or normalization; not full original action.
Total spatial momentum zero, native benchmark units.
For actual NOV7 vertex eigenspaces lambda_i, let X=C Plinear U,
T(a,i,j)=sum_f Q(f,a) X(f,i) X(f,j), G_ij=ordered polarization sum T T^T.
A_i(m)=lambda_i+2r^2(1-cos(theta-2pi m/24)),
M_s(k)^2=mu_s+2r^2(1-cos(2theta-2pi k/24)), mu=(18,16).
Pair energy e=sqrt(A_i(m)+L)+sqrt(A_j(k-m)+L).
S(e)=B delta(e-E_pair) B*=sum G_ij rho(L*)/(24 e), L*=Kallen(e^2,A,B)/(4e^2)
with threshold support. rho threefold arcsine density; exact one-axis bin
masses used, numerical continuum DOS. H=[[M,dB],[B*d,E_pair+B*B]],
d=M^(-1/2), previous RWA benchmark. Strict positivity by
h*(M-d^2)h+x*E_pair x+||Bx+dh||^2.

RECIPROCAL SCATTERING: q(z)=B(z-E_pair)^-1 B*, F=(I-q)^-1,
Sigma=d F q d, R_h=(z-M-Sigma)^-1. Contact plus hidden scattering
T_eff=F+F d R_h d F by resolvent substitution (contact-free F=I,
T_eff=d R_h d). Im q=-pi S on continuum. Optical relation
T_eff-T_eff*=-2pi i T_eff S T_eff* gives unitary bright-shell scattering
U=I-2pi i B_E* T_eff B_E, B_E B_E*=S. Incoming hidden dwell amplitude
K=R_h d F B_E. A=K K*=-(R_h-R_h*)/(2pi i) from resolvent identity.
This is hidden spectral density per unit energy, not occupation of a
closed gas. Unpolarized incoming bright-shell conditional P5 share is
Tr(P5 A)/Tr(A). Inverse creation and decay use identical Hermitian
coupling. This constructs energy-selective response without choosing
a rate ratio. Probe actual bare P3/P5 energies and nine energies spanning
P3 tree width, not optimized. q analytically integrated over piecewise
constant DOS bins, no arbitrary linewidth. All optical/unitarity tests pass.
At bare P3 shell P5 share .00211191529--.00321736810; at P5 shell
.994164583--.996651510. Within P3 width .00111610462--.00495872887.
Three same-energy incoming polarizations (unpolarized, top P3/P5 singular
directions) give very different responses. Energy conservation alone does
not pick polarization or stationary bias.

DISTINCT COHERENT REPAIR: K5 numerical rank four for each k. Top singular
direction of K3 restricted to ker K5 (dimension four) gives positive P3
and P5 numerical zero, extending earlier free pair-nullspace through
contact-resummed interaction and inverse creation. Mixture with maximally
mixed bright input shows leakage. Unitary repeated return leaves uniform
input invariant. This is a conditional coherent filter, not a derived
autonomous source; singular direction is a diagnostic not physical law.

CLOSED RESERVOIR CONTROL: Finite quadrature H, 384 bins, 1825 states,
Hermitian diagonalization. Bare P3, P5+i high-energy bright packet, low+i
high bright packets; fractions equalize mean total energy E0=M3 at lowest
winding. Same charge and clock, equal energy EXPECTATION, not identical
spectral energy distributions. Norm and full energy ledger errors <1e-9
through t=100; reservoir energy, contact and interference retained.
Approximate finite diagonal ensemble preserving numerically grouped
degeneracies has preparation dependence. Bin convergence of that time
average and continuum long-time limit unproved, not an attractor. No
selected energy or polarization; no final hidden density or gate
closure, independent review or fresh CI. Q161 not addressed.

NEXT: derive coupled many-pair native source selecting resonant P3 shell
and incoming bright nullspace; test repeated scattering with correlated
spectator recoil and energy redistribution, not projection or prescribed
pump. Include antiparticles in finite-energy closure. Derive actual
kinetic normalization. No original files, schedules or RH archives altered.

REPRODUCE: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py
OPENBLAS_NUM_THREADS=1 python -u certificate.py nov7.py
Python NumPy SciPy git. Combined script below joins the two locally executed
scripts, preserving calculations; numerical ranks not interval-certified.
Captured exact local stdout:
grid 1024 4096 min [2.11273006e-03 9.94166307e-01 1.11767202e-03 3.33453294e-03
 1.19751539e-07 9.78720966e-01 2.19870406e-03 1.81664839e-02] max [3.22739828e-03 9.96652937e-01 1.72321089e-03 4.96836672e-03
 1.09981407e-06 9.87989618e-01 3.38778940e-03 2.11636337e-02]
grid 4096 16384 min [2.11191529e-03 9.94164583e-01 1.11610462e-03 3.33689728e-03
 1.20652293e-07 9.78734753e-01 2.19786327e-03 1.82199945e-02] max [3.21736810e-03 9.96651510e-01 1.72994081e-03 4.95872887e-03
 1.09946402e-06 9.87896183e-01 3.37702658e-03 2.12091174e-02]
absolute refinement discrepancy [1.00301812e-05 7.51127478e-06 6.72992131e-06 9.63784501e-06
 3.39697773e-09 1.98697848e-04 1.07628271e-05 8.30756714e-05]
t 0 P3 [1.00000000e+00 1.93566442e-30 4.16500092e-30] P5 [6.42379163e-33 9.19685896e-01 3.47162249e-31] reservoir E [1.77237918e-26 5.45568014e-01 4.20237777e+00] coherent interaction [-1.06424010e-15 -1.12954353e-16 -2.09482339e-16]
t 1 P3 [0.96687944 0.00174189 0.00724721] P5 [1.82894754e-09 9.14877485e-01 5.56714360e-08] reservoir E [0.20366883 0.57364969 4.18475182] coherent interaction [-0.0692576  -0.00716322  0.01017331]
t 10 P3 [8.58704508e-01 5.07199618e-04 6.40080638e-03] P5 [3.06376083e-07 9.04107152e-01 6.24510298e-07] reservoir E [0.64616147 0.63246566 4.21762145] coherent interaction [-0.04974844 -0.00844721 -0.00124437]
t 100 P3 [2.53572107e-01 1.59319424e-04 1.40062315e-03] P5 [2.18663154e-07 8.00717004e-01 2.22075612e-06] reservoir E [3.1814447  1.04664634 4.23803303] coherent interaction [-0.01467066 -0.00743953 -0.00016017]
diagonal ensemble approximate [[3.91813899e-01 2.55774334e-04 2.00121513e-03]
 [2.63941958e-07 5.28568759e-01 5.45002802e-06]] reservoir E [2.60247601 2.13326909 4.23496045] E0 4.243845982730506 dimension 1825
ALL ASSERTIONS PASSED
coherent P5-null input dim 4; min and max [smallest P5 singular value, optimal P3 amplitude, P5 share at eps=0,.01,.1,1]
[7.28345773e-02 1.48954894e+00 8.51055193e-39 1.04529212e-05
 1.09558211e-04 2.11139374e-03]
[8.22818690e-02 1.60932982e+00 5.26846873e-37 1.57358954e-05
 1.65029886e-04 3.21996868e-03]
ALL FILTER ASSERTIONS PASSED
"""
import sys,subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.signal import fftconvolve
from scipy.integrate import trapezoid
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(z for z in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not z.startswith(('Delta=','eta='))),ns)
D=ns['D'];idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];w,U=eigh((D@D+ns['Cbridge'])[np.ix_(idx,idx)]);X=ns['C']@ns['Plinear']@U
blocks=[]
for i,x in enumerate(w):
 if not blocks or abs(x-w[blocks[-1][0]])>1e-8:blocks.append([i])
 else:blocks[-1].append(i)
blocks=[b for b in blocks if np.linalg.norm(X[:,b])>1e-8];lam=np.array([w[b[0]] for b in blocks]);N=ns['N'];r=ns['r'];theta=ns['theta'];n=np.arange(N)
Q=np.column_stack([eigh(ns['P'+str(s)])[1][:,-4:] for s in [3,5]]);T=np.einsum('fa,fi,fj->aij',Q,X,X)
G=np.array([[np.einsum('aij,bij->ab',T[:,i][:,:,j],T[:,i][:,:,j]) for j in blocks] for i in blocks]);a=lam[:,None]+2*r*r*(1-np.cos(theta-2*np.pi*n/N));m=np.sqrt(np.array([18,16])[:,None]+2*r*r*(1-np.cos(2*theta-2*np.pi*n/N)));I=np.eye(8)
def dos(bins):
 e=np.linspace(0,4,bins+1);p=np.diff(np.arccos(1-e/2))/np.pi;z=fftconvolve(fftconvolve(p,p),p);h=4/bins;assert abs(z.sum()-1)<1e-12;return np.r_[0,(np.arange(len(z))+1.5)*h,12],np.r_[0,np.maximum(z,0)/h,0]
def spectrum(k,E,x,rho):
 out=np.zeros((len(E),8,8));E2=E[None,:]**2
 for i in range(len(lam)):
  for j in range(len(lam)):
   A=a[i,:,None];B=a[j,(k-n)%N,None];L=(E2-(np.sqrt(A)+np.sqrt(B))**2)*(E2-(np.sqrt(A)-np.sqrt(B))**2)/(4*E2)
   f=np.interp(L,x,rho,left=0,right=0)*(E[None,:]>=np.sqrt(A)+np.sqrt(B));out+=f.sum(axis=0)[:,None,None]*G[i,j]/(N*E[:,None,None])
 return out
# Exact finite-bin Hamiltonian representation of the continuum measure.
# Q(z) approximated by piecewise constant S on bins; analytic Cauchy integral.
def setup(k,bins,ne):
 x,rho=dos(bins);edges=np.linspace(.5,13,ne+1);E=(edges[1:]+edges[:-1])/2;S=spectrum(k,E,x,rho);M=np.repeat(m[:,k],4);d=np.diag(1/np.sqrt(M));return edges,E,S,M,d

def response(E0,edges,E,S,M,d,contact=True):
 # Exact integral of constant bins, with correct retarded sign inside the band.
 lo,hi=edges[:-1],edges[1:];z=E0+0j
 c=np.log(z-lo+0j)-np.log(z-hi+0j);i=np.searchsorted(edges,E0)-1
 q=np.einsum('n,nab->ab',c,S);F=np.linalg.inv(I-q) if contact else I;Sigma=d@F@q@d;R=np.linalg.inv(np.diag(E0-M)-Sigma)
 ev,V=eigh(S[i]);B=V*np.sqrt(np.maximum(ev,0));K=R@d@F@B
 A=K@K.conj().T; Aref=-(R-R.conj().T)/(2j*np.pi)
 assert np.linalg.norm(A-Aref)/max(np.linalg.norm(A),1e-30)<2e-9
 # Full pair scattering T = contact + dressed hidden propagation.
 J=F + F@d@R@d@F if contact else d@R@d
 scattering=I-2j*np.pi*B.T@J@B
 assert np.linalg.norm(scattering.conj().T@scattering-I)<2e-8
 return A,K,scattering

def run(bins,ne):
 rows=[]
 for k in n:
  edges,E,S,M,d=setup(k,bins,ne)
  # Independently fixed probe energies: actual bare parent masses; no optimization.
  A,K,U=response(M[0],edges,E,S,M,d); B,L,V=response(M[4],edges,E,S,M,d)
  # Unpolarized bright incoming shell; trace of hidden dwell density.
  ratio=lambda A:np.trace(A[4:,4:]).real/np.trace(A).real
  # Natural half-width scale from the tree spectral density, not a target ratio.
  width=2*np.pi*np.trace(d[:4,:4]@S[np.searchsorted(edges,M[0])-1,:4,:4]@d[:4,:4]).real/4
  vals=[]
  for z in np.linspace(M[0]-width/2,M[0]+width/2,9):
   C,_,_=response(z,edges,E,S,M,d);vals.append(ratio(C))
  # Three inequivalent incoming polarization density matrices at exactly same energy.
  # Uniform, maximally P3-bright and maximally P5-bright in the incoming basis.
  _,_,V3=np.linalg.svd(K[:4]);_,_,V5=np.linalg.svd(K[4:]);vec=[V3[0].conj(),V5[0].conj()];rr=[ratio(A)]+[np.linalg.norm((K@v)[4:])**2/np.linalg.norm(K@v)**2 for v in vec]
  C,_,_=response(M[0],edges,E,S,M,d,False)
  rows.append([ratio(A),ratio(B),min(vals),max(vals),rr[1],rr[2],ratio(C),width])
 rows=np.array(rows);print('grid',bins,ne,'min',rows.min(axis=0),'max',rows.max(axis=0),flush=True);return rows
if __name__=='__main__':
 A=run(1024,4096);B=run(4096,16384);err=np.max(abs(A-B),axis=0);print('absolute refinement discrepancy',err);assert err[:4].max()<.035
 # At selected native minimum P3 winding, calculate complete spectral weight on a fine
 # finite discretization, with exact H and diagonal ensemble for three equal-energy starts.
 k=int(np.argmin(m[0]));edges,E,S,M,d=setup(k,2048,384);h=edges[1]-edges[0];v,V=eigh(S);Bmat=(V*np.sqrt(np.maximum(v,0)*h)[:,None,:]).transpose(1,0,2).reshape(8,-1);Es=np.repeat(E,8);ok=np.linalg.norm(Bmat,axis=0)>1e-12;Bmat=Bmat[:,ok];Es=Es[ok]
 H=np.block([[np.diag(M),d@Bmat],[Bmat.T@d,np.diag(Es)+Bmat.T@Bmat]]);ev,V=eigh(H);assert ev.min()>0
 # Two energy-separated normalized bright packets with disjoint supports.
 lo=Bmat[0]*(Es<M[4]);hi=Bmat[0]*(Es>M[0]+1);lo/=np.linalg.norm(lo);hi/=np.linalg.norm(hi)
 el=lo@(Es*lo)+np.linalg.norm(Bmat@lo)**2;eh=hi@(Es*hi)+np.linalg.norm(Bmat@hi)**2;E0=M[0];assert el<E0<eh
 f=(E0-M[4])/(eh-M[4]);g=(E0-el)/(eh-el);Y=np.zeros((len(ev),3),complex);Y[0,0]=1;Y[4,1]=np.sqrt(1-f);Y[8:,1]=1j*np.sqrt(f)*hi;Y[8:,2]=np.sqrt(1-g)*lo+1j*np.sqrt(g)*hi
 assert np.max(abs(np.sum(Y.conj()*(H@Y),axis=0)-E0))<1e-10
 coeff=V.T@Y; weights=abs(coeff)**2
 # Group numerical degeneracies, preserving their coherences for time average.
 groups=[]
 for j,z in enumerate(ev):
  if not groups or abs(z-ev[groups[-1][0]])>1e-9:groups.append([j])
  else:groups[-1].append(j)
 avg=np.zeros((2,3));corr=np.zeros(3)
 for j in groups:
  Z=V[:,j]@coeff[j];p3=np.sum(abs(Z[:4])**2,axis=0);p5=np.sum(abs(Z[4:8])**2,axis=0);avg+=np.array([p3,p5]);corr+=np.sum(abs(Z[8:])**2*Es[:,None],axis=0)
 for t in [0,1,10,100]:
  Yt=V@(np.exp(-1j*ev*t)[:,None]*coeff); hh=Yt[:8];xx=Yt[8:];u=Bmat@xx;led=np.sum(abs(hh)**2*M[:,None],axis=0)+np.sum(abs(xx)**2*Es[:,None],axis=0)+np.sum(abs(u)**2,axis=0)+2*np.sum((d@hh).conj()*u,axis=0).real
  assert np.max(abs(led-E0))<1e-9 and np.max(abs(np.sum(abs(Yt)**2,axis=0)-1))<1e-9
  print('t',t,'P3',np.sum(abs(hh[:4])**2,axis=0),'P5',np.sum(abs(hh[4:])**2,axis=0),'reservoir E',np.sum(abs(xx)**2*Es[:,None],axis=0),'coherent interaction',2*np.sum((d@hh).conj()*u,axis=0).real)
 print('diagonal ensemble approximate',avg,'reservoir E',corr,'E0',E0,'dimension',len(ev));print('ALL ASSERTIONS PASSED')
 # Second separately executed script: coherent nullspace of interacting transfer.
 rows=[]
 for k in n:
  edges,E,S,M,d=setup(k,2048,8192);A,K,U=response(M[0],edges,E,S,M,d)
  _,s,V=np.linalg.svd(K[4:]);null=V[4:].conj().T
  _,sv,W=np.linalg.svd(K[:4]@null,full_matrices=False);x=null@W[0].conj();out=K@x
  assert s[-1]>1e-9 and sv[0]>1e-9 and np.linalg.norm(out[4:])<1e-10
  vals=[]
  for eps in [0,.01,.1,1]:
   H=(1-eps)*np.outer(out,out.conj())+eps*A/8
   vals.append(np.trace(H[4:,4:]).real/np.trace(H).real)
  rho=I/8
  for _ in range(24):rho=U@rho@U.conj().T
  assert np.linalg.norm(rho-I/8)<1e-9
  rows.append([s[-1],sv[0],*vals])
 print('coherent P5-null input dim 4; min and max [smallest P5 singular value, optimal P3 amplitude, P5 share at eps=0,.01,.1,1]');print(np.min(rows,axis=0));print(np.max(rows,axis=0));print('ALL FILTER ASSERTIONS PASSED')
