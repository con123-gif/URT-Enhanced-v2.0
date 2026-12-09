# Entropy dynamics 20261209T004121Z — autonomous reciprocal neutral collision shell
Worker candidate; conditional kinetics, not gate closure. RH work stopped; archives untouched.

## Source and coordination
Continues prior verified own 20261208T164314Z checkpoint (public commit e07872953ca217e5aebcf5ae7c39fbb00eea00e0). Read previous original STATE.md, RESEARCH_STATE.md, AGENTS and seven named private input packages in scratch, and this run manager 20261209T000932Z and energy_exchange 20261208T235340Z reports. Manager assigned conservative closed collision master equation in microcanonical shells. Manager report retrieved from private package after exact guessed GitHub report fetch gave 404. Prior checkpoint search found our 164314Z checkpoint; no later own report returned. Native geometry exact blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 at research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py. Code hash checks bytes and omits frozen Delta and eta before executing geometry prefix. No target or measured values used.

## Construction
Use manager's explicitly conditional canonical kinetic continuation and common stripped unit portal gains, cubic-lattice dispersion L(P)=2 sum(1-cos P_j), NOV7 vertex K and native Hbits 18,16, 24 windings. This is NOT yet native Lorentzian time, full v61 band or full signed Hamiltonian. Active K branches grouped numerically; hidden portal T_aij=sum_f Q_fa X_fi X_fj, X=C Plinear U. Retain all bright branches (floating precision cutoff). 

Closed neutral channels at total energy E, total spatial momentum zero, winding zero modulo 24, net charge zero:
- H(s,k): one hidden charge +2 with momentum P and winding k and conjugate at -P,-k, same sector, four polarizations each. E=2 sqrt(mu_s + c_2(k)+L(P)).
- V2(b,m): two vertex daughters +1,-1 at p,-p and m,-m, same stiffness branch b; E=2 sqrt(lambda_b+c_1(m)+L(p)).
- V4(b,m): four vertex quanta, two of each sign, each sign at p,-p, positive winding m, negative winding -m. All same b. E=4 sqrt(lambda_b+c_1(m)+L(p)).
Here c_q(k)=2r²(1-cos(q theta-2pi k/24)). All labels count ordered polarizations at distinguishable momentum/sign slots; V4 restricts momenta and paired winding. These are constrained channels of measure zero in a full multiparticle phase space, not an approximation automatically converging to the full measure.

For the diagonal reduced model P=(P,P,P), p=(p,p,p), normalized radial coordinate dp/pi on 0<p<pi, L=6(1-cos p). For channel i with count n_i and squared gap a_i, p_i=acos(1-((E/n_i)^2-a_i)/6) exists iff 0<(E/n_i)^2-a_i<12. Its unnormalized microcanonical weight W_i = d_i E/(3 pi n_i² sin p_i) follows by differentiating the dispersion, d_i polarization count. E is fixed by preparation; three trial energies use fractions .15,.45,.75 of the native bare hidden pair band's length, not data. 
Construct a symmetric nonnegative edge diagnostic A_ij by summing one ordered manager tree topology over polarizations and the two spatial orientations: for 2-to-2 use T_a i l T_b j l / d_l, and 2-to-4 use T_a i l T_b j r / (d_l d_r) times sum_c T_c l q T_c r p. Here d_l=lambda_l+c_1(k-m)+L(P±p)-(E/2-E/n_i)^2 with n_i final count. For opposite charge conjugate, energy, dispersion and virtual denominators coincide. Use squared diagnostic divided by polarization counts and conventional external-leg factors (2 omega)^-1 for squared amplitudes. Include each allowed graph edge once, reverse by transpose. This is not full amplitude, does not include all permutations or four-cubic topologies, assumes reciprocal kernel in this reduced model, near poles require sequential collision dynamics. Absolute rates meaningless. Numerical edge threshold 1e-30; every reported graph connected nonetheless. The two-vs-four controls independently use different reactions.

## Exact finite-model theorem and constructive entropy clock
Define column weights W>0. For i!=j let G_ij=A_ij W_j, G_ii=-sum_(j!=i) G_ij. Symmetry implies detailed balance W_i G_ij=W_j G_ji. On each connected graph, pi=W/sum W unique: write f_i=p_i/pi_i, then stationary Dirichlet form -sum_i pi_i f_i (Gf)_i=1/2 sum_ij pi_i G_ij (f_i-f_j)^2, which vanishes iff f constant on graph. Real-time mixing rate not established. A conserved shell is independent of other shells, so there is a continuum of stationary distributions over conserved energies; no universal bias unless native preparation fixes shell weights. 
For positive probabilities, dD(p||pi)/dt=-1/2 sum_ij pi_i G_ij (f_i-f_j)(log f_i-log f_j) <=0. Boundary via continuity or positive-time evolution. Stationary entropy production and net flux vanish. Transient exchanges energy between H and V channels; shell total always E. The odds pi_H5/pi_H3 = sum W_H5/sum W_H3 independent of all (reciprocal) reaction matrix elements within a connected model. Thus selective depletion changes approach times but cannot alone choose stationary odds.
Raw rate evolution initially failed due to near-pole extreme scale separation; even the exact-stationary-vector deflation gave numerical gap estimates comparable to machine precision and inaccurate long-time evolution. Do not interpret negative raw scaled gap as true instability. Instead a separate idealized clock construction: each allowed edge (i,j) updates p_i,p_j to (p_i+p_j)(pi_i,pi_j)/(pi_i+pi_j), conserving all shell charges/energy and increasing relative microstate entropy. Chain rule gives exact KL drop equal to (p_i+p_j) times binary KL from conditional p to conditional pi, nonnegative. Sweep every edge then reverse order (palindrome), each binary map self-adjoint in L²(pi), so composite reciprocal. Fixed points must have constant f on each edge by strict KL drop, hence unique pi on connected component. Finite positive stationary law and strict self-loop plus graph accessibility imply convergent powers, no external reservoir or refreshed preparation. This alternate finite collision clock has no fitted gain but is a scheduling hypothesis, not native; it ignores amplitude magnitudes. Tested actual palindrome matrix powers from pure H3, H5 and V starts. Relative entropy descent is not evidence of physical irreversibility (coarse-grained stochastic update). Sweep counts not physical times.

## Results and independent geometry control
All seven graphs numerically connected: node counts 183,43,155,118,89,114,114. At E=8.5854100524, 9.7511166119, 10.9168231713 stationary hidden odds 1.4346818163, .7624147095, .5329437051 respectively. Including two-body channel changes total hidden fraction, not relative hidden odds; at highest energy two-body band closed and quartet still permits connected transport. At middle E both channels transfer from initially all-hidden to about .13307 total hidden weight, and from initially all-vertex to same weight. All three starts converge with norm, energy and KL checks; last KL <=1e-13 (negative tiny roundoff possible), no stationary driving flux. No universal odds or selective P5 law.

Different route: replace diagonal restriction of incoming hidden neutral pair with full normalized 3D momentum P, antiparticle -P. For uniform momentum measure, each 2(1-cos P_j) has arcsine distribution on [0,4], convolution three times gives rho_L. W_H(s,k)=16 (E/2) rho_L((E/2)^2-mu_s-c_2(k)). Integrate via exact 1D arcsine bin probabilities then FFT convolution; 256,1024,4096 bins for numerical control. At same three energies odds 7.6686408883,1.3863730917,.4233801916. This is a standalone DOS calculation, NOT claimed full 3D collision connectivity. Conditional on any irreducible reversible kernel with this measure these are the stationary odds, irrespective of two-/four-body final phase space. Large measure dependence changes even sign at middle energy. No frozen target inserted.

## Next repair for manager
Use manager energy and hidden_selector lanes' completed coherent on-shell diagram sum and full native dispersion when available, not this toy rate diagnostic. Test connected microcanonical graph with unrestricted multiparticle momenta and finite densities; derive Liouville/quantum measure and preparation from primitive clock evolution. Since a closed reciprocal kernel cannot select universal odds across energies, compute native deterministic initial energy/charge sectors or derive mode-selective pumping from actual rotor recoil while including reverse process and its conserved energy ledger. Test joint rotor-state microcanonical measure rather than a refresh or external bath. Specific reusable code: density(bins) and H shell weight formula, graph and reversible max-mixing test. No closure or notification candidate. Original sources and RH untouched; no schedule change.

## Reproduction 
Python 3 NumPy SciPy git. From unchanged branch checkout obtain exact source blob at a new scratch path using git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348. Save following code as entropy_collision_shell.py and run OPENBLAS_NUM_THREADS=1 python -u entropy_collision_shell.py /path/to/nov7.py. All final assertions passed locally. Raw rate spectral estimates illustrative only, cancellations invalidate tiny gaps; no CI or independent manager reproduction. Exact output follows.

```python
"""Conditional closed neutral collision shell; exact 1D diagonal-momentum measure.
Usage: OPENBLAS_NUM_THREADS=1 python entropy_collision_shell.py path/to/nov7.py
No target constants. Not full physical collision kernel.
"""
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.special import xlogy

p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={}; exec('\n'.join(z for z in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not z.startswith(('Delta=','eta='))),ns)
assert 'Delta' not in ns and 'eta' not in ns
D=ns['D']; idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
w,U=eigh((D@D+ns['Cbridge'])[np.ix_(idx,idx)]); X=ns['C']@ns['Plinear']@U
active=np.linalg.norm(X,axis=0)>1e-8; w=w[active]; X=X[:,active]
blocks=[np.where(abs(w-v)<1e-8)[0] for v in np.unique(np.round(w,8))]
lam=np.array([w[b[0]] for b in blocks]); N=ns['N']; r=ns['r']; theta=ns['theta']; n=np.arange(N)
Q=np.column_stack([eigh(ns['P'+str(s)])[1][:,-4:] for s in [3,5]])
T=np.einsum('fa,fi,fj->aij',Q,X,X); assert np.max(abs(T-T.transpose(0,2,1)))<1e-13
clock=lambda q,k: 2*r*r*(1-np.cos(q*theta-2*np.pi*k/N))
A=lam[:,None]+clock(1,n); H=np.array([18,16])[:,None]+clock(2,n)
print('bright branches and ranks',list(zip(lam.tolist(),map(len,blocks))))

def L(p): return 6*(1-np.cos(p))
def shell(E, a, count, d):
    x=(E/count)**2-a
    if not 1e-12<x<12-1e-12: return None
    p=np.arccos(1-x/6)
    assert abs(count*np.sqrt(a+L(p))-E)<1e-12
    # Push-forward normalized dp/pi, multiplied by number of labelled polarizations.
    rho=E/(3*np.pi*count**2*np.sin(p))
    return p,d*rho

def graph(E, four=True, two=True):
    nodes=[]; hidden=[]; final=[]
    for s in range(2):
      for k in n:
        sh=shell(E,H[s,k],2,16)
        if sh: hidden.append(len(nodes)); nodes.append(('H',s,int(k),*sh,16))
    for count,enabled in ((2,two),(4,four)):
      if not enabled: continue
      for j,ii in enumerate(blocks):
        for m in n:
          d=len(ii)**count; sh=shell(E,A[j,m],count,d)
          if sh: final.append(len(nodes)); nodes.append(('V'+str(count),j,int(m),*sh,d))
    W=np.array([z[4] for z in nodes]); S=np.zeros((len(nodes),len(nodes)))
    nedge=0; mind=np.inf
    for i in hidden:
      _,s,k,P,_,di=nodes[i]
      for j in final:
        kind,b,m,p,_,dj=nodes[j]; ii=blocks[b]; count=int(kind[1]); e=E/count; amp=0.
        for direction in (-1,1):
          # +/- final charge-one labelled orientation, both normalized equally.
          # For the selected quartet both positive daughters have winding m;
          # orientation changes spatial momentum alone.
          den=w+clock(1,k-m)+L(P-direction*p)-(E/2-e)**2
          mind=min(mind,float(np.min(abs(den))))
          if np.min(abs(den))<1e-9: raise RuntimeError('on-shell virtual pole: needs sequential dynamics')
          t=T[4*s:4*s+4][:,ii,:]
          if count==2:
            mat=np.einsum('ail,bjl,l->abij',t,t,1/den,optimize=True)
          else:
            tt=t/den[None,None,:]
            V=np.einsum('clj,cri->lrij',T[:,:,ii],T[:,:,ii],optimize=True)
            mat=np.einsum('ail,bjr,lrpq->abijpq',tt,tt,V,optimize=True)
          # Labelled-polarization mean, conventional real-component external
          # leg factors squared; deliberately one ordered topology only.
          amp+=float(np.sum(mat**2))/(2*di*dj*(2*(E/2))**2*(2*e)**count)
        if amp>1e-30: S[i,j]=S[j,i]=amp; nedge+=1
    assert np.max(abs(S-S.T))==0
    # Microscopic time reversal assumed at this tree-order level. No fresh bath.
    # Q_ij=S_ij W_j, row generator, and W_i Q_ij=W_j Q_ji.
    gen=S*W[None,:]; np.fill_diagonal(gen,-gen.sum(axis=1))
    degree=-np.diag(gen); use=degree>0
    # Leave isolated labels explicit, never redefine them as inaccessible silently.
    from scipy.sparse.csgraph import connected_components
    nc,labels=connected_components(S>0,directed=False)
    print('E',E,'four/two',four,two,'nodes',len(nodes),'edges',nedge,'components',nc,'isolated',int(sum(~use)),'min_abs_virtual_den',mind)
    print('component sizes',np.bincount(labels).tolist())
    for comp in range(nc):
      sel=np.where(labels==comp)[0]
      if len(sel)==1: continue
      wi=W[sel]; pi=wi/wi.sum(); g=gen[np.ix_(sel,sel)]
      assert np.max(abs(pi@g))<1e-8*max(degree)
      assert np.max(abs(pi[:,None]*g-pi[None,:]*g.T))<1e-8*max(degree)
      sqrtpi=np.sqrt(pi); sym=sqrtpi[:,None]*g/sqrtpi[None,:]; assert np.max(abs(sym-sym.T))<1e-8*max(degree)
      # Remove the known stationary eigenvector *before* diagonalization;
      # avoid extrapolating roundoff in the zero eigenvalue to long times.
      from scipy.linalg import null_space
      basis=null_space(sqrtpi[None,:]); vals,v=eigh(basis.T@sym@basis/max(degree))
      vec=np.column_stack((basis@v,sqrtpi)); vals=np.r_[vals,0.]
      # Exact connectivity, not floating point diagonalization, proves the gap
      # positive. If numerical gap ~ epsilon we do not report a relaxation time.
      z=[nodes[a] for a in sel]; masks=[np.array([v[0]=='H' and v[1]==s for v in z]) for s in range(2)]
      ph=[pi[m].sum() for m in masks]; out=[pi[np.array([v[0]==kind for v in z])].sum() for kind in ('V2','V4')]
      print('stationary P3 P5 V2 V4',[float(v) for v in ph+out],'hidden odds',ph[1]/ph[0] if ph[0] else np.inf,'S',-sum(xlogy(pi,pi)),'raw scaled gap estimate',-vals[-2])
      assert abs(sum(ph+out)-1)<1e-12
      starts=[]
      for m in masks+[~(masks[0]|masks[1])]:
        if np.any(m): starts.append(int(np.where(m)[0][0]))
      # Different constructive route: sequential maximal binary mixing on each
      # allowed edge, sweeping forward then backward (reversible palindrome).
      # This is an idealized collision clock, NOT the physical matrix-element
      # rate clock. It avoids ill-conditioned near-pole raw rate evolution.
      # Each edge exactly preserves mass, shell energy and the microcanonical
      # pair weight, and reduces KL by conditional binary KL.
      edges=list(zip(*np.where(np.triu(S[np.ix_(sel,sel)]>0,k=1))))
      sweepmat=np.eye(len(sel))
      for i,j in edges+edges[::-1]:
        q=sweepmat[:,i]+sweepmat[:,j]; sweepmat[:,i]=q*pi[i]/(pi[i]+pi[j]); sweepmat[:,j]=q*pi[j]/(pi[i]+pi[j])
      assert np.max(abs(sweepmat.sum(axis=1)-1))<1e-10
      assert np.max(abs(pi[:,None]*sweepmat-pi[None,:]*sweepmat.T))<1e-10
      powers=[sweepmat]
      for it in range(20):
        zpow=powers[-1]@powers[-1]; zpow/=zpow.sum(axis=1)[:,None]; powers.append(zpow)
      for st in starts:
        prob=np.eye(len(sel))[st]; ds=[sum(xlogy(prob,prob/pi))]
        initial_hidden=E*prob[masks[0]|masks[1]].sum()
        for sweep,pm in enumerate(powers):
          prob=pm[st].copy()
          assert prob.min()>=0 and abs(prob.sum()-1)<1e-10
          ds.append(sum(xlogy(prob,prob/pi)))
          assert abs(E*prob.sum()-E)<1e-9
          if ds[-1]<1e-13: break
        assert max(np.diff(ds))<1e-10 and np.linalg.norm(prob-pi,1)<1e-6
        print('start',z[st][:3],'sweeps',2**sweep,'KL initial/final',ds[0],ds[-1],'last P3/P5',[float(prob[m].sum()) for m in masks], 'hidden energy change',E*prob[masks[0]|masks[1]].sum()-initial_hidden)
      # Exact stationary population entropy production; pairwise reversible.
      assert np.max(abs(pi[:,None]*g-pi[None,:]*g.T))/max(degree)<1e-12

# Fixed native scales; all energies chosen as interior fractions of the bare
# two-hidden band determined by geometry, not by desired population ratios.
lo=2*np.sqrt(H.min()); hi=2*np.sqrt(H.max()+12)
print('overall hidden shell band',lo,hi)
for f in (0.15,0.45,0.75):
    E=lo+f*(hi-lo)
    graph(E,True,True)
    graph(E,True,False)
    if f==0.15: graph(E,False,True)
# Different geometric measure: replace diagonal restriction of hidden pair
# with uniform 3D momentum P and -P. This computes only DOS, not connectivity
# of the full 3D collision graph. At fixed E same reciprocal stationary odds
# follow IF such a full shell is connected. Three independent arcsine bins.
from scipy.signal import fftconvolve
def density(bins):
    edges=np.linspace(0,4,bins+1); one=np.diff(np.arccos(1-edges/2))/np.pi
    mass=fftconvolve(fftconvolve(one,one),one)
    assert abs(mass.sum()-1)<1e-12
    return (np.arange(len(mass))+1.5)*4/bins,np.maximum(mass,0)*bins/4
for f in (0.15,0.45,0.75):
    E=lo+f*(hi-lo); Lshell=(E/2)**2-H; prev=None
    for bins in (256,1024,4096):
        l,density_l=density(bins)
        wt=16*E/2*np.interp(Lshell,l,density_l,left=0,right=0).sum(axis=1)
        odds=wt[1]/wt[0]; print('3D reciprocal shell DOS control',E,bins,wt.tolist(),'odds',odds)
        if bins==4096: assert abs(odds-prev)<0.01
        prev=odds
print('ALL ASSERTIONS PASSED')

```

```text
bright branches and ranks [(1.9999999999999891, 5), (2.38085330564538, 3), (3.9999999999999902, 3), (5.999999999999997, 8), (6.302083262050952, 3), (7.407563051786799, 3), (8.437364425517265, 3), (8.999999999999991, 3)]
overall hidden shell band 8.002556772716543 11.8882453041786
E 8.585410052435853 four/two True True nodes 183 edges 2520 components 1 isolated 0 min_abs_virtual_den 0.0012843116093801399
component sizes [183]
stationary P3 P5 V2 V4 [0.023940008476373058, 0.034346294843255874, 0.4232402990948163, 0.5184733975855546] hidden odds 1.4346818163056634 S 4.309028257138523 raw scaled gap estimate 1.322557119269967e-13
start ('H', 0, 17) sweeps 2048 KL initial/final 5.08216044231626 1.9048610526897985e-16 last P3/P5 [0.023940009194254888, 0.03434629589104213] hidden energy change -8.0849982228372
start ('H', 1, 13) sweeps 2048 KL initial/final 4.9871891790708816 1.9967768383894717e-16 last P3/P5 [0.02394000920624506, 0.034346295908542414] hidden energy change -8.084998222584012
start ('V2', 0, 0) sweeps 2048 KL initial/final 4.529187119900974 1.9048610526897985e-16 last P3/P5 [0.023940009194254888, 0.03434629589104213] hidden energy change 0.5004118295986519
E 8.585410052435853 four/two True False nodes 43 edges 420 components 1 isolated 0 min_abs_virtual_den 0.0012843116093801399
component sizes [43]
stationary P3 P5 V2 V4 [0.041507769074019735, 0.05955044152591067, 0.0, 0.8989417894000694] hidden odds 1.4346818163056632 S 3.071547405766061 raw scaled gap estimate 3.9293870679751254e-10
start ('H', 0, 17) sweeps 256 KL initial/final 4.5318308801948355 8.55939702222469e-15 last P3/P5 [0.041507776759395903, 0.05955045330711621] hidden energy change -7.717783708141444
start ('H', 1, 13) sweeps 256 KL initial/final 4.436859616949457 9.411517054972756e-15 last P3/P5 [0.04150777726758999, 0.05955045408614625] hidden energy change -7.7177836970900975
start ('V4', 0, 4) sweeps 256 KL initial/final 2.571028218527174 8.55939702222469e-15 last P3/P5 [0.041507776759395903, 0.05955045330711621] hidden energy change 0.8676263442944083
E 8.585410052435853 four/two False True nodes 155 edges 2100 components 1 isolated 0 min_abs_virtual_den 5.235462844666888
component sizes [155]
stationary P3 P5 V2 V4 [0.04971689696131912, 0.07132792803354684, 0.8789551750051341, 0.0] hidden odds 1.4346818163056636 S 4.540042343974901 raw scaled gap estimate 6.394314622891632e-06
start ('H', 0, 17) sweeps 512 KL initial/final 4.351366642089632 9.402769297435928e-14 last P3/P5 [0.04971692326916784, 0.07132796798461573] hidden energy change -7.546190026269614
start ('H', 1, 13) sweeps 1024 KL initial/final 4.256395378844253 1.4884183093276682e-16 last P3/P5 [0.04971689696132923, 0.07132792803356221] hidden energy change -7.546190595129373
start ('V2', 0, 0) sweeps 512 KL initial/final 3.7983933196743447 9.402769297435928e-14 last P3/P5 [0.04971692326916784, 0.07132796798461573] hidden energy change 1.039220026166238
E 9.751116611874469 four/two True True nodes 118 edges 3360 components 1 isolated 0 min_abs_virtual_den 0.00013591473427165823
component sizes [118]
stationary P3 P5 V2 V4 [0.07550572559004919, 0.057566675839032744, 0.08568719830672915, 0.781240400264189] hidden odds 0.7624147094696536 S 3.8185255644233083 raw scaled gap estimate 2.5873816175345635e-17
start ('H', 0, 0) sweeps 512 KL initial/final 5.9952161910144675 4.594327436152075e-17 last P3/P5 [0.07550572560899857, 0.05756667586298394] hidden energy change -8.453512107298991
start ('H', 1, 0) sweeps 512 KL initial/final 6.099045132581997 -9.393530615677317e-17 last P3/P5 [0.07550572561974145, 0.05756667587656246] hidden energy change -8.453512107061831
start ('V2', 5, 0) sweeps 512 KL initial/final 5.4790404474778756 4.594327436152075e-17 last P3/P5 [0.07550572560899857, 0.05756667586298394] hidden energy change 1.2976045045754772
E 9.751116611874469 four/two True False nodes 89 edges 1968 components 1 isolated 0 min_abs_virtual_den 0.00013591473427165823
component sizes [89]
stationary P3 P5 V2 V4 [0.08258194072117943, 0.06296168634237818, 0.0, 0.8544563729364424] hidden odds 0.7624147094696537 S 3.5657370789149803 raw scaled gap estimate 8.966375772009574e-16
start ('H', 0, 0) sweeps 256 KL initial/final 5.905633658737929 4.691612950419084e-14 last P3/P5 [0.08258197570024686, 0.06296171557572064] hidden energy change -8.331903106119853
start ('H', 1, 0) sweeps 256 KL initial/final 6.009462600305458 6.167880644469088e-14 last P3/P5 [0.08258198078808243, 0.06296171982781912] hidden energy change -8.331903015045068
start ('V4', 0, 2) sweeps 256 KL initial/final 2.787661660135837 4.691612950419084e-14 last P3/P5 [0.08258197570024686, 0.06296171557572064] hidden energy change 1.419213505754616
E 10.916823171313085 four/two True True nodes 114 edges 2888 components 1 isolated 0 min_abs_virtual_den 0.0007589287775502385
component sizes [114]
stationary P3 P5 V2 V4 [0.013983369216776103, 0.007452348599713977, 0.0, 0.9785642821835101] hidden odds 0.5329437050673924 S 2.6829059790331686 raw scaled gap estimate -4.599342126053419e-23
start ('H', 0, 0) sweeps 2048 KL initial/final 7.718012467851365 9.313256458087774e-17 last P3/P5 [0.013983369537946332, 0.007452348773624301] hidden energy change -10.682813224955591
start ('H', 1, 0) sweeps 2048 KL initial/final 7.108465719719168 4.762459014899742e-17 last P3/P5 [0.013983369546001021, 0.007452348777985831] hidden energy change -10.682813224820045
start ('V4', 0, 0) sweeps 2048 KL initial/final 4.935664511436472 9.313256458087774e-17 last P3/P5 [0.013983369537946332, 0.007452348773624301] hidden energy change 0.23400994635749453
E 10.916823171313085 four/two True False nodes 114 edges 2888 components 1 isolated 0 min_abs_virtual_den 0.0007589287775502385
component sizes [114]
stationary P3 P5 V2 V4 [0.013983369216776103, 0.007452348599713977, 0.0, 0.9785642821835101] hidden odds 0.5329437050673924 S 2.6829059790331686 raw scaled gap estimate -4.599342126053419e-23
start ('H', 0, 0) sweeps 2048 KL initial/final 7.718012467851365 9.313256458087774e-17 last P3/P5 [0.013983369537946332, 0.007452348773624301] hidden energy change -10.682813224955591
start ('H', 1, 0) sweeps 2048 KL initial/final 7.108465719719168 4.762459014899742e-17 last P3/P5 [0.013983369546001021, 0.007452348777985831] hidden energy change -10.682813224820045
start ('V4', 0, 0) sweeps 2048 KL initial/final 4.935664511436472 9.313256458087774e-17 last P3/P5 [0.013983369537946332, 0.007452348773624301] hidden energy change 0.23400994635749453
3D reciprocal shell DOS control 8.585410052435853 256 [3.9989183907987895, 30.673106030571073] odds 7.670350588085914
3D reciprocal shell DOS control 8.585410052435853 1024 [4.000422018966408, 30.678373709178274] odds 7.668784334184988
3D reciprocal shell DOS control 8.585410052435853 4096 [4.000582087049303, 30.67902736975526] odds 7.6686408883021056
3D reciprocal shell DOS control 9.751116611874469 256 [160.96778951934266, 222.91593728489707] odds 1.3848480988061926
3D reciprocal shell DOS control 9.751116611874469 1024 [160.80239904701793, 222.91302733333188] odds 1.3862543634573081
3D reciprocal shell DOS control 9.751116611874469 4096 [160.78935806494593, 222.91403944883845] odds 1.3863730916743828
3D reciprocal shell DOS control 10.916823171313085 256 [170.58035777256012, 72.14967234648627] odds 0.42296588709636534
3D reciprocal shell DOS control 10.916823171313085 1024 [170.50076236613887, 72.16700548311879] odds 0.423265001760784
3D reciprocal shell DOS control 10.916823171313085 4096 [170.45962778819307, 72.16922986587515] odds 0.4233801915580269
ALL ASSERTIONS PASSED

```
