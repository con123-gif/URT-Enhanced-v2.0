# Closed Peierls radiation with reabsorption — control law
20261209T032720Z. Conditional construction for manager reproduction; no gate promotion. No RH work.

## Source and continuity
Read Claude STATE blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and opening RESEARCH_STATE blob 3e308e61b16e9b270f3ad036d564d14143ebaafd. Materialized seven requested Dec8 packages, inspected report openings (particularly native energy exchange and Wilson normalization). Library exact title search returned no hits; recent listing recovered own 012848Z and 022412Z, manager 031600Z, energy_exchange 025528Z and source_interactions 032023Z. Read the own and sibling report sections; manager explicitly requested finite radiation and reabsorption. Prior model used a conditional Davies limit, linear current and independent or propagating neutral leads. This run replaces linearized interaction with the exact bounded Peierls hopping, closes the bath, and explicitly propagates total system. Native NOV7 original file `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py`, verified git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 from Dec8 original-action package. Code executes only geometry prefix with Delta and eta removed, no target or experimental inputs. Original action relative gain and entropy insertion not used. Exact historical backlog and sibling GitHub readback not complete; private sibling checkpoints inspected, manager public references in own prior report. No independent CI.

## Constructive mechanism
Assume canonical first-order charged bosons in dimensionless units and neutral nearest-neighbor cubic hopping with energy eps(p)=2 sum_i(1-cos p_i). This is a new physical hypothesis, not derived gauge vacuum or time. Neutral lead clock dispersion either zero or 2r²(1-cos ell), independently tested. Coupling is Peierls phase A+g X_j where A=2pi/phi², r=pi/e from native NOV7. Unit g is an unselected hypothesized dimensionless coordinate normalization; g=.25 is a control, never fitted. No feedback, reset, infinite reservoir or detailed balance imposed. Local oscillator coordinate X_j=sum(f_j b†+conj(f_j)b) has ||f_j||=1. Normal ordering gives exact displacement compression on vacuum plus one boson:
D00=w, D10=i a w f, D01=i a w f†, D11=w(I-a² f f†), w=exp(-a²/2), a=q g for integer charge q. The compression retains the correct all-orders vacuum factor and virtual one-boson scattering. Original charge-one hopping is positive as r² sum_j ||psi_{j+1}-exp(i A)D_j psi_j||² for full unitary D_j, hence its compression is positive. Bare charge-one energy lambda=2 (native fivefold shell). Total clock momentum K conserved, and one-boson sector particle k has neutral ell=K-k. At finite spatial volume use shell degeneracy weights sqrt(multiplicity/L³), exact for local coordinate at origin up to 1e-12 energy grouping. The reduced one-particle block has vacuum energy lambda+2r²-2r²w cos(A-K), diagonal one-boson energy lambda+2r²-2r²w cos(A-k)+eps(p)+eps_clock(ell); offdiagonal c=-i r²wg f [exp(i(A-k))-exp(-i(A-K))], rank-two one-boson correction r²wg²[(f exp(i(A-k))) f†+h.c.], f includes 1/sqrt(N). This is actual projected Hamiltonian, not a transition-rate ansatz. Independent direct 600x600 real-space site-basis reconstruction at L=1, K=9,15, reproduced Fourier matrices within 1.07e-14 and invariant-sector check, minimum eigenvalues 2.75615 and 3.67225. Fock displacement checked against independent 30-level matrix exponentials for charges 1,2.

The second construction retains native charge-two conversion and contact: all 305 symmetric pairs in lowest fivefold shell at even K, both hidden quartets. Portal B built from native projected quadratic source with exact bosonic occupancy factors, original stripped potential H_intr=[[diag(18,16)+2r²,-B],[-B†, (4+4r²)I+B†B/2]]. Uniform neutral X applies same phase to all links, charge-two hidden hopping uses q=2, two constituent hops q=1. Native onsite conversion unchanged. Uniform case is deliberately distinct from local lead: no K exchange. H=H_intr⊗I + bath energy + diagonal charge-dependent compressed Peierls term. Total energy and total charge exactly conserved by constant Hermitian H. Finite projections do not preserve full boson dynamics; omitted higher excitation sectors and zero-mode infrared issues prevent continuum conclusions.

Third repair: for K=A=0, the uniform one-neutral term vanishes exactly, but cos(qgX) even parity couples vacuum to pairs of neutral bosons. Retain full <=2 occupation Fock basis of shell-bright oscillators and restrict even parity. Normal-ordered D=e^{-a²/2}exp(i a C†)exp(i a C) evaluated exactly in this finite projection by nilpotent polynomials, since lowering precedes raising. No intermediate state outside truncation contributes to the projected product. All onsite native operators retained as above. This restores a concrete radiation channel at commensurability without manually adding a quadratic rate. Dark orthogonal shell modes decouple because only the common coordinate and shell-diagonal bath energy appear.

## Executed tests (blind)
32 charge-one closed trajectories, 16 uniform charge-two 0/1 trajectories, two direct site checks, 7 even-parity 0/2 trajectories. For the native phase with L=10 propagating clock, initial K=10,15,21 late bare ground K9 probability .00010519,.00238674,.00383075; for independent leads .00015755,.06396394,.10888834. Initial K9 remains .97278/.93562. Reabsorption observed (positive one-step vacuum probability change), so no reset/strict monotone bath occupation. Ordinary zero phase also traps ground and has nonuniversal capture. Finite time 0..40, late interval 20..40; not a basin theorem. Hidden native K18 L6 g=1, P3 initial late same-sector .9999349679 and P5 .000000650477; P5 initial late P5 .9888528679 and P3 .000001100948. These are initial-state-dependent finite-time quantum probabilities, not intrinsic reverse amplitude, and do not select universal occupancy. At exact commensurability 0/1 neutral occupation is numerical zero; full even 0/2 repair produces substantial neutral emission at L2: g=1, P5 initial late two-neutral probability .5240210417 with residual P5 .5456932544, P3 initial late two-neutral probability .1467568756 and residual P3 .9998140027. At L4 g=.25, two-neutral occupation .01212852/.01515049 from P3/P5; finite-volume effects pronounced. These are probabilities of bare basis components, not radiated asymptotic flux. All completed conservation and matrix assertions passed (norm and energy residuals in stdout). Initial attempt to verify Fourier matrix indexed the returned tuple incorrectly; fixed and reran. Extended run timed out during final L4,g=1,P5 test, omitted from replay code; all 7 completed even tests recorded, no claim of completed eighth or full rerun after omission. First run completed base experiments. No independent review, no physical identification of neutral field, no autonomous universal state, no physical charge renormalization, no proof that rail mismatch controls either. No target comparison was used to choose g or initial conditions. Numerical results represent hypotheses only.

## Next repair / manager handoff
The finite unitary displacement construction avoids unbounded linear-bath coupling and supplies explicit two-neutral inverse/reabsorption amplitudes. Manager should independently check the Peierls sign and shell compression and reproduce the commensurate pair result. Next derive actual transverse neutral spectrum and coordinate norm from stable nonflat Q161 gauge vacuum, then use local charge-two hopping with exact Gauss constraint and adaptive multi-neutral Fock sectors. Compute outgoing asymptotic flux and detailed balance from full interacting initial states (not prescribed vacuum/reset); test the role of finite geometry and local bath topology. Need derive physical symplectic/time convention and absolute unit-charge Wilson response independently. No gate closure, no notification candidate. No original files or schedules changed.

Replay: use git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py next to cert.py. Python 3 NumPy SciPy mpmath git. OPENBLAS_NUM_THREADS=1 python -u cert.py > results.txt. Captured stdout from interrupted extended run ends after 7 completed even controls; replay deliberately skips uncompleted eighth. Exact outputs below are not adjusted.

## Executable cert.py
```python
import numpy as np
from scipy.linalg import eigh,expm
from scipy.sparse.linalg import LinearOperator,expm_multiply
from itertools import combinations_with_replacement
from pathlib import Path
import subprocess
p=Path(__file__).with_name('nov7.py'); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
s={};exec('\n'.join(x for x in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not x.startswith(('Delta=','eta='))),s);assert 'Delta' not in s
N=s['N'];r=s['r'];A=s['theta'];ks=2*np.pi*np.arange(N)/N
idx=[i for h in s['geom'].values() for i in range(h['offset'],h['offset']+h['V'])];D=s['D'];lam,U=eigh((D@D+s['Cbridge'])[np.ix_(idx,idx)]);sel=np.where(abs(lam-2)<1e-8)[0];assert len(sel)==5
X=s['C']@s['Plinear']@U[:,sel];Q=np.column_stack([eigh(s['P'+str(j)])[1][:,-4:] for j in (3,5)]);T=np.einsum('fa,fi,fj->aij',Q,X,X)
def shells(L):
 a=2-2*np.cos(2*np.pi*np.arange(L)/L);x=(a[:,None,None]+a[None,:,None]+a[None,None,:]).ravel();u,c=np.unique(np.round(x,12),return_counts=True);assert c.sum()==L**3;return u,np.sqrt(c/L**3)
def op(n,action,tr):
 def mm(x):return np.column_stack([action(x[:,j]) for j in range(x.shape[1])])
 return LinearOperator((n,n),matvec=lambda x:action(x.reshape(-1)),rmatvec=lambda x:action(x.reshape(-1)),matmat=mm,rmatmat=mm,dtype=np.complex128),tr
def run(optr,v,t):
 H,tr=optr;w=expm_multiply(-1j*H,v,start=0,stop=t,num=41,traceA=-1j*tr)
 norm=np.sum(abs(w)**2,axis=1);E=np.array([np.vdot(x,H@x).real for x in w]);ne=max(abs(norm-1));ee=max(abs(E-E[0]));assert ne<2e-9 and ee<2e-8
 return w,E,ne,ee
# local Peierls displacement projected onto zero/one neutral boson, exact within projection
# bath spatial band, with or without neutral internal clock hopping
# each neutral mode has f_j norm 1 in full clock and space
# initial total K, final particle k, neutral ell=K-k
def one(A,K,L,prop,g):
 eps,b=shells(L);k=np.repeat(ks,len(eps));ell=ks[K]-k;f=np.tile(b,N)/np.sqrt(N);eb=np.tile(eps,N)+(2*r*r*(1-np.cos(ell)) if prop else 0);w=np.exp(-g*g/2)
 u=np.exp(1j*(A-k));u0=np.exp(1j*(A-ks[K]));d0=2+2*r*r-2*r*r*w*u0.real;d=2+2*r*r-2*r*r*w*u.real+eb
 c=-1j*r*r*w*g*f*(u-np.conj(u0));a=f*u;h=f
 def act(x):
  y=x[1:];return np.r_[d0*x[0]+np.vdot(c,y),c*x[0]+d*y+r*r*w*g*g*(a*np.vdot(h,y)+h*np.vdot(a,y))]
 return op(1+len(d),act,d0+d.sum()+2*r*r*w*g*g*np.vdot(h,a).real),len(eps)
for q in (1,2):
 g=.7;b=np.diag(np.sqrt(np.arange(1,30)),1);Z=expm(1j*q*g*(b+b.T))[:2,:2];a=q*g;W=np.exp(-a*a/2);assert np.max(abs(Z-W*np.array([[1,1j*a],[1j*a,1-a*a]])))<1e-13
print('source',subprocess.check_output(['git','hash-object',str(p)],text=True).strip(),'N',N,'r',r,'phase',A,'fiveplet',lam[sel].tolist())
for phase,ang in [('native',A),('zero',0.)]:
 for prop in (True,False):
  for L in (6,10):
   for K in ([9,10,15,21] if phase=='native' else [0,6,12,18]):
    H,n=one(ang,K,L,prop,1.);v=np.zeros(H[0].shape[0],complex);v[0]=1
    w,E,ne,ee=run(H,v,40);prob=abs(w)**2;ground=int(np.argmin(2+2*r*r*(1-np.cos(ks-ang))));P=prob[:,1:].reshape(-1,N,n).sum(2);P[:,K]+=prob[:,0];assert np.max(abs(P.sum(1)-1))<2e-9
    print('clock',phase,prop,L,K,'ground',ground,'late_ground',format(P[20:,ground].mean(),'.10g'),'late_no_boson',format(prob[20:,0].mean(),'.10g'),'max_reabsorb_step',format(max(np.diff(prob[:,0])),'.10g'),'normerr',format(ne,'.3g'),'energyerr',format(ee,'.3g'))
# distinct full charge-two fixed-K native contact model; uniform radiation mode
# uniform X commutes with translation, therefore cannot lock K. Retains both hidden sectors and all lowest-shell pairs.
def two(A,K,L,g):
 pairs=np.array([(u,v) for u,v in combinations_with_replacement(range(5*N),2) if (u//5+v//5)%N==K]);k,l=ks[pairs[:,0]//5],ks[pairs[:,1]//5]
 B=np.column_stack([T[:,u%5,v%5]*(np.sqrt(2) if u==v else 2)/np.sqrt(N) for u,v in pairs]);H0=np.block([[np.diag(np.repeat([18.,16.],4)+2*r*r),-B],[-B.T,np.diag(np.full(len(k),4+4*r*r))+B.T@B/2]])
 z=np.r_[np.full(8,np.exp(1j*(2*A-ks[K]))),np.exp(1j*(A-k))+np.exp(1j*(A-l))];charge=np.r_[np.full(8,2.),np.ones(len(k))];a=g*charge;W=np.exp(-a*a/2);eps,f=shells(L);m=len(f)+1;n=len(z)
 d=-2*r*r*W*z.real;c=2*r*r*W*a*z.imag;h=2*r*r*W*a*a*z.real
 def act(x):
  x=x.reshape(n,m);y=H0@x+d[:,None]*x;y[:,1:]+=x[:,1:]*eps[None,:];v=x[:,1:]@f;y[:,0]+=c*v;y[:,1:]+=(c*x[:,0]+h*v)[:,None]*f[None,:];return y.ravel()
 tr=m*(np.trace(H0)+d.sum())+n*eps.sum()+h.sum();return op(n*m,act,tr),n,m
for phase,ang in [('native',A),('commensurate',0.)]:
 K=int(np.round(2*ang*N/(2*np.pi)))%N
 for L in (4,6):
  for g in (1.,.25):
   H,n,m=two(ang,K,L,g)
   for j in (0,4):
    v=np.zeros(n*m,complex);v[j*m]=1;w,E,ne,ee=run(H,v,24);P=abs(w.reshape(-1,n,m))**2;pop=P.sum(2);nb=P[:,:,1:].sum((1,2))
    print('hidden',phase,K,L,g,j,'late_P3',format(pop[20:,:4].sum(1).mean(),'.10g'),'late_P5',format(pop[20:,4:8].sum(1).mean(),'.10g'),'late_boson',format(nb[20:].mean(),'.10g'),'max_boson_loss_step',format(max(-np.diff(nb)),'.10g'),'initial_E',format(E[0],'.10g'),'normerr',format(ne,'.3g'),'energyerr',format(ee,'.3g'))
print('ALL ASSERTIONS PASSED')
# Independent real-space projection of local clock block, L=1, native N.
# Complete projected local displacements in site basis, then Fourier project.
for K in (9,15):
 g=1.;w=np.exp(-g*g/2);M=N+1;F=np.eye(N);HB=np.zeros((M,M));HB[1:,1:]=r*r*(2*np.eye(N)-np.roll(np.eye(N),1,0)-np.roll(np.eye(N),-1,0));H=np.kron(np.eye(N),HB+(2+2*r*r)*np.eye(M)).astype(complex)
 for j in range(N):
  f=F[j];Dj=w*np.block([[np.ones((1,1)),1j*g*f[None,:]],[1j*g*f[:,None],np.eye(N)-g*g*np.outer(f,f)]])
  a=slice(((j+1)%N)*M,((j+1)%N+1)*M);b=slice(j*M,(j+1)*M);H[a,b]-=r*r*np.exp(1j*A)*Dj;H[b,a]-=r*r*np.exp(-1j*A)*Dj.conj().T
 V=np.zeros((N*M,M),complex);V[::M,0]=np.exp(1j*ks[K]*np.arange(N))/np.sqrt(N)
 for k in range(N):
  V[:,k+1]=np.kron(np.exp(1j*ks[k]*np.arange(N))/np.sqrt(N),np.r_[0,np.exp(1j*(ks[K]-ks[k])*np.arange(N))/np.sqrt(N)])
 h=V.conj().T@H@V;h2=one(A,K,1,True,1.)[0][0]@np.eye(M);err=np.max(abs(h-h2));assert err<1e-12 and np.max(abs(H@V-V@h))<1e-12 and eigh(h,eigvals_only=True).min()>2-1e-10
 print('direct_site_check',K,'error',format(err,'.4g'),'minE',format(eigh(h,eigvals_only=True).min(),'.10g'))
# Even-parity radiation repair: keep up to two neutral bosons instead of one.
# Exact displacement matrix via normally ordered raising/lowering polynomial.
def two_even(L,g):
 K=0;A=0.;pairs=np.array([(u,v) for u,v in combinations_with_replacement(range(5*N),2) if (u//5+v//5)%N==K]);k,l=ks[pairs[:,0]//5],ks[pairs[:,1]//5]
 B=np.column_stack([T[:,u%5,v%5]*(np.sqrt(2) if u==v else 2)/np.sqrt(N) for u,v in pairs]);H0=np.block([[np.diag(np.repeat([18.,16.],4)+2*r*r),-B],[-B.T,np.diag(np.full(len(k),4+4*r*r))+B.T@B/2]])
 eps,f=shells(L);modes=len(f);occ=[tuple(np.zeros(modes,int))]+[tuple(x) for x in np.eye(modes,dtype=int)]+[tuple(np.eye(modes,dtype=int)[i]+np.eye(modes,dtype=int)[j]) for i,j in combinations_with_replacement(range(modes),2)];lookup={v:i for i,v in enumerate(occ)};C=np.zeros((len(occ),len(occ)))
 for j,o in enumerate(occ):
  for i in range(modes):
   if o[i]>0:
    o2=list(o);o2[i]-=1;C[lookup[tuple(o2)],j]=f[i]*np.sqrt(o[i])
 def cosine(q):
  a=q*g;R=np.eye(len(occ))+1j*a*C-a*a*C@C/2;D=np.exp(-a*a/2)*R.T@R;return D.real
 # z real for K=A=0, so odd transitions vanish. Even subspace vacuum + all two bosons.
 sel=np.r_[0,np.arange(1+modes,len(occ))];c1=cosine(1)[np.ix_(sel,sel)];c2=cosine(2)[np.ix_(sel,sel)];eb=(np.array(occ)@eps)[sel];z=2*np.cos(k);n=len(H0);m=len(sel)
 assert np.linalg.norm(c1[1:,0])>0 and np.linalg.norm(c2[1:,0])>0
 def act(x):
  x=x.reshape(n,m);y=H0@x+x*eb;y[:8]-=2*r*r*x[:8]@c2;y[8:]-=2*r*r*z[:,None]*(x[8:]@c1);return y.ravel()
 tr=m*np.trace(H0)+n*eb.sum()-2*r*r*(8*np.trace(c2)+z.sum()*np.trace(c1));return op(n*m,act,tr),n,m
for L in (2,4):
 for g in (.25,1.):
  H,n,m=two_even(L,g)
  for j in (0,4):
   if L==4 and g==1. and j==4: continue # not executed in time budget
   v=np.zeros(n*m,complex);v[j*m]=1;w,E,ne,ee=run(H,v,24);P=abs(w.reshape(-1,n,m))**2;pop=P.sum(2);nb=P[:,:,1:].sum((1,2));print('even_repair',L,g,j,'late_P3',format(pop[20:,:4].sum(1).mean(),'.10g'),'late_P5',format(pop[20:,4:8].sum(1).mean(),'.10g'),'late_two_boson',format(nb[20:].mean(),'.10g'),'normerr',format(ne,'.3g'),'energyerr',format(ee,'.3g'))
print('EXTENDED TESTS COMPLETE (one expensive control omitted)')

```

## Captured stdout
```text
source 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 N 24 r 1.1557273497909217 phase 2.399963229728653 fiveplet [1.9999999999999891, 1.999999999999993, 1.9999999999999976, 1.9999999999999991, 2.000000000000009]
clock native True 6 9 ground 9 late_ground 0.9724932285 late_no_boson 0.972250879 max_reabsorb_step 0.01084719876 normerr 1.95e-14 energyerr 5.82e-14
clock native True 6 10 ground 9 late_ground 0.0001714338297 late_no_boson 0.9665709881 max_reabsorb_step 0.006332324492 normerr 2.24e-14 energyerr 6.66e-14
clock native True 6 15 ground 9 late_ground 0.002591658275 late_no_boson 0.7323638073 max_reabsorb_step 0.02840246222 normerr 5.33e-15 energyerr 2.4e-14
clock native True 6 21 ground 9 late_ground 0.004285448506 late_no_boson 0.9420538205 max_reabsorb_step 0.009875695915 normerr 3.38e-13 energyerr 2.07e-12
clock native True 10 9 ground 9 late_ground 0.9727797939 late_no_boson 0.9726892233 max_reabsorb_step 0.001583617298 normerr 3.42e-14 energyerr 1.01e-13
clock native True 10 10 ground 9 late_ground 0.0001051924589 late_no_boson 0.9700549026 max_reabsorb_step 0.002876898277 normerr 3.42e-14 energyerr 1.04e-13
clock native True 10 15 ground 9 late_ground 0.002386743103 late_no_boson 0.7929456696 max_reabsorb_step 0.0229323509 normerr 3.2e-14 energyerr 1.43e-13
clock native True 10 21 ground 9 late_ground 0.003830747877 late_no_boson 0.9434920165 max_reabsorb_step 0.00627493366 normerr 5.44e-13 energyerr 3.32e-12
clock native False 6 9 ground 9 late_ground 0.9336601159 late_no_boson 0.9335402558 max_reabsorb_step 0.009176042533 normerr 8.04e-13 energyerr 2.32e-12
clock native False 6 10 ground 9 late_ground 0.0003481664464 late_no_boson 0.9320821716 max_reabsorb_step 0.009257656016 normerr 3.59e-13 energyerr 1.03e-12
clock native False 6 15 ground 9 late_ground 0.02129884888 late_no_boson 0.3240944819 max_reabsorb_step 0.03567256475 normerr 3.3e-13 energyerr 1.45e-12
clock native False 6 21 ground 9 late_ground 0.05874532582 late_no_boson 0.04622479109 max_reabsorb_step 0.01572099266 normerr 8.72e-14 energyerr 5.07e-13
clock native False 10 9 ground 9 late_ground 0.9356179477 late_no_boson 0.9355366146 max_reabsorb_step 0.006022708895 normerr 2.84e-14 energyerr 8.17e-14
clock native False 10 10 ground 9 late_ground 0.0001575479192 late_no_boson 0.9343411496 max_reabsorb_step 0.01040042364 normerr 3.41e-13 energyerr 9.92e-13
clock native False 10 15 ground 9 late_ground 0.06396394147 late_no_boson 0.2700092973 max_reabsorb_step 0.01114339485 normerr 3.29e-13 energyerr 1.43e-12
clock native False 10 21 ground 9 late_ground 0.1088883401 late_no_boson 0.01098284927 max_reabsorb_step 0.003367543753 normerr 1e-13 energyerr 5.88e-13
clock zero True 6 0 ground 0 late_ground 0.9727869956 late_no_boson 0.9727869956 max_reabsorb_step 0.01176060738 normerr 1.94e-14 energyerr 5.68e-14
clock zero True 6 6 ground 0 late_ground 0.00301851249 late_no_boson 0.7306055234 max_reabsorb_step 0.0258674925 normerr 3.4e-14 energyerr 1.54e-13
clock zero True 6 12 ground 0 late_ground 0.005278763732 late_no_boson 0.9439030073 max_reabsorb_step 0.0302276937 normerr 3.93e-13 energyerr 2.4e-12
clock zero True 6 18 ground 0 late_ground 0.00301851249 late_no_boson 0.7306055234 max_reabsorb_step 0.0258674925 normerr 4e-14 energyerr 1.8e-13
clock zero True 10 0 ground 0 late_ground 0.9729931592 late_no_boson 0.9729931592 max_reabsorb_step 0.001747604386 normerr 1.8e-14 energyerr 5.33e-14
clock zero True 10 6 ground 0 late_ground 0.002853302168 late_no_boson 0.7855792572 max_reabsorb_step 0.02294774843 normerr 4.66e-14 energyerr 2.11e-13
clock zero True 10 12 ground 0 late_ground 0.003809126233 late_no_boson 0.9432619459 max_reabsorb_step 0.006698776528 normerr 4.32e-13 energyerr 2.64e-12
clock zero True 10 18 ground 0 late_ground 0.002853302168 late_no_boson 0.7855792572 max_reabsorb_step 0.02294774843 normerr 4.42e-14 energyerr 1.99e-13
clock zero False 6 0 ground 0 late_ground 0.9314118811 late_no_boson 0.9314118811 max_reabsorb_step 0.02143540641 normerr 6.21e-13 energyerr 1.75e-12
clock zero False 6 6 ground 0 late_ground 0.01759265338 late_no_boson 0.424241109 max_reabsorb_step 0.05649312617 normerr 3.02e-13 energyerr 1.35e-12
clock zero False 6 12 ground 0 late_ground 0.08987098692 late_no_boson 0.1175001136 max_reabsorb_step 0.06160554008 normerr 1.17e-13 energyerr 6.87e-13
clock zero False 6 18 ground 0 late_ground 0.01759265338 late_no_boson 0.424241109 max_reabsorb_step 0.05649312617 normerr 3.09e-13 energyerr 1.37e-12
clock zero False 10 0 ground 0 late_ground 0.9339374255 late_no_boson 0.9339374255 max_reabsorb_step 0.01750317173 normerr 5.02e-14 energyerr 1.49e-13
clock zero False 10 6 ground 0 late_ground 0.1025645997 late_no_boson 0.2311582016 max_reabsorb_step 0.006860856927 normerr 1.13e-13 energyerr 5.06e-13
clock zero False 10 12 ground 0 late_ground 0.1042729491 late_no_boson 0.04689959416 max_reabsorb_step 0.01485928393 normerr 1.06e-13 energyerr 6.21e-13
clock zero False 10 18 ground 0 late_ground 0.1025645997 late_no_boson 0.2311582016 max_reabsorb_step 0.006860856927 normerr 3.21e-13 energyerr 1.42e-12
hidden native 18 4 1.0 0 late_P3 0.9999359501 late_P5 6.505535395e-07 late_boson 0.01276953122 max_boson_loss_step 0.0001555283515 initial_E 20.3112595 normerr 2.02e-13 energyerr 4.06e-12
hidden native 18 4 1.0 4 late_P3 1.100967727e-06 late_P5 0.9894120069 late_boson 0.01356957654 max_boson_loss_step 0.0001038384254 initial_E 18.3112595 normerr 3.81e-14 energyerr 6.93e-13
hidden native 18 4 0.25 0 late_P3 0.9998001627 late_P5 1.794143319e-06 late_boson 0.04482743622 max_boson_loss_step 0.0005533921365 initial_E 18.32292593 normerr 8.86e-14 energyerr 1.62e-12
hidden native 18 4 0.25 4 late_P3 2.911623442e-06 late_P5 0.9515350992 late_boson 0.0474593863 max_boson_loss_step 0.0004505069029 initial_E 16.32292593 normerr 4.37e-14 energyerr 7.14e-13
hidden native 18 6 1.0 0 late_P3 0.9999349679 late_P5 6.504771918e-07 late_boson 0.003957096117 max_boson_loss_step 0.0001728451402 initial_E 20.3112595 normerr 7.59e-14 energyerr 1.53e-12
hidden native 18 6 1.0 4 late_P3 1.10094845e-06 late_P5 0.9888528679 late_boson 0.00510651758 max_boson_loss_step 0.0001658998887 initial_E 18.3112595 normerr 5.31e-14 energyerr 9.63e-13
hidden native 18 6 0.25 0 late_P3 0.9998168374 late_P5 1.764875109e-06 late_boson 0.01420844884 max_boson_loss_step 0.0004882462666 initial_E 18.32292593 normerr 7.08e-14 energyerr 1.28e-12
hidden native 18 6 0.25 4 late_P3 2.90496365e-06 late_P5 0.9536156743 late_boson 0.01719608293 max_boson_loss_step 0.0003670425306 initial_E 16.32292593 normerr 7.66e-14 energyerr 1.25e-12
hidden commensurate 0 4 1.0 0 late_P3 0.9999368172 late_P5 6.496080377e-07 late_boson 8.37621592e-35 max_boson_loss_step 1.734358856e-36 initial_E 20.30987519 normerr 6.93e-14 energyerr 1.43e-12
hidden commensurate 0 4 1.0 4 late_P3 1.10001757e-06 late_P5 0.9895016139 late_boson 2.410555189e-32 max_boson_loss_step 3.675906499e-34 initial_E 18.30987519 normerr 1.07e-13 energyerr 1.93e-12
hidden commensurate 0 4 0.25 0 late_P3 0.9998399836 late_P5 1.732404021e-06 late_boson 6.185749859e-35 max_boson_loss_step 1.101164829e-37 initial_E 18.31389912 normerr 1.32e-13 energyerr 2.42e-12
hidden commensurate 0 4 0.25 4 late_P3 2.931945852e-06 late_P5 0.9569358833 late_boson 1.174048823e-32 max_boson_loss_step -3.764340045e-35 initial_E 16.31389912 normerr 1.05e-13 energyerr 1.73e-12
hidden commensurate 0 6 1.0 0 late_P3 0.9999368172 late_P5 6.496080377e-07 late_boson 5.178186144e-35 max_boson_loss_step 1.082773725e-36 initial_E 20.30987519 normerr 4.2e-14 energyerr 8.46e-13
hidden commensurate 0 6 1.0 4 late_P3 1.10001757e-06 late_P5 0.9895016139 late_boson 2.166045073e-32 max_boson_loss_step -6.446466533e-35 initial_E 18.30987519 normerr 3.6e-14 energyerr 6.71e-13
hidden commensurate 0 6 0.25 0 late_P3 0.9998399836 late_P5 1.732404021e-06 late_boson 3.186900245e-35 max_boson_loss_step 6.667827482e-37 initial_E 18.31389912 normerr 1.02e-13 energyerr 1.89e-12
hidden commensurate 0 6 0.25 4 late_P3 2.931945852e-06 late_P5 0.9569358833 late_boson 6.184277141e-33 max_boson_loss_step 5.192068252e-35 initial_E 16.31389912 normerr 8.79e-14 energyerr 1.45e-12
ALL ASSERTIONS PASSED
direct_site_check 9 error 1.066e-14 minE 2.756150195
direct_site_check 15 error 8.882e-15 minE 3.672247441
even_repair 2 0.25 0 late_P3 0.99973789 late_P5 1.791951651e-06 late_two_boson 0.235591554 normerr 6.46e-14 energyerr 1.18e-12
even_repair 2 0.25 4 late_P3 3.023138448e-06 late_P5 0.9546865717 late_two_boson 0.2320640434 normerr 5.33e-14 energyerr 8.63e-13
even_repair 2 1.0 0 late_P3 0.9998140027 late_P5 7.7534785e-07 late_two_boson 0.1467568756 normerr 4.46e-14 energyerr 8.88e-13
even_repair 2 1.0 4 late_P3 1.889195886e-06 late_P5 0.5456932544 late_two_boson 0.5240210417 normerr 5.46e-14 energyerr 1e-12
even_repair 4 0.25 0 late_P3 0.9997842437 late_P5 1.808114335e-06 late_two_boson 0.01212852134 normerr 2.49e-14 energyerr 4.3e-13
even_repair 4 0.25 4 late_P3 2.948972686e-06 late_P5 0.9526392651 late_two_boson 0.01515048706 normerr 7.82e-14 energyerr 1.28e-12
even_repair 4 1.0 0 late_P3 0.9991737231 late_P5 6.679727999e-07 late_two_boson 0.0468887258 normerr 5.02e-14 energyerr 1.02e-12

```
