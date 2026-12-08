#!/usr/bin/env python3
# # Independent audit: full-rank compact history-loop response
# 2026-12-08T234428Z. Candidate for manager review; **conditional model only**, no gate closure.
# 
# ## Provenance and coordination
# Audited source_interactions/runs/20261208T231455Z/REPORT_AND_BUNDLE.txt (branch newtons-cathedral), construction C, following its request for independent reproduction. Read leading records claude_team/STATE.md (blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00) and docs/RESEARCH_STATE.md (3e308e61b16e9b270f3ad036d564d14143ebaafd); manager 230803Z bundle header (literal neutral oscillator ground, charge gaps, canonical correction), hidden_selector 233954Z header (all-winding neutral return/contact bound states), previous independent_audit 224420Z header (canonical contact repair). Their compressed reports were not fully decoded; no claim of full coordination. No competing gate work. Private title search for worker checkpoints did not recover named ZIPs; all seven named Dec 8 sources were materialized by their supplied IDs and reports inspected, especially native exchange and Wilson charge. Previous audit checkpoint attachment was available; current work is a separate constructive task, not a rerun of previous no-go findings.
# 
# Original input: research_archive/2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py from the unchanged source inside the Dec 8 hidden-exchange/native-charge package. SHA256 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298. Executed unmodified; its native Ward and charge checks passed. Independent algorithm reconstructs squares from adjacency, signed integer fluxes, finite configuration basis, exact rational ranks, and sparse ground/current solves. No Delta, measured constants, or desired inverse charge used.
# 
# ## Reproduction and extension
# Orient graph edges, B maps edge tail to minus and head to plus. States (x,y,f) with integer flux satisfying Bf=e_x-e_y. Moving x along an edge changes f by the edge; moving y changes f oppositely. Matter Hamiltonian is graph Laplacian /2; electric energy ||f||^2/2. Magnetic terms for every unoriented elementary square c are I-(T_c+T_c^*)/2. These are **new conditional Hamiltonian assumptions**, not derived Q124 time or NOV7 couplings. Finite truncation contains all states reached in <=d matter hops from any onsite zero-flux state, including all allowed internal magnetic transitions. Retain original diagonals (Dirichlet compression); global additive magnetic diagonal may be subtracted for numerical conditioning. All states obey exact Gauss. Unfrustrated connected hopping has strictly positive ground w. For arbitrary dimensionless edge probe a, phase matter edges by h a·(f'-f) and leave magnetic channels unphased. The all-phased case is conjugation by diag(exp(i h a·f)), hence no energy response.
# 
# For any finite truncation with simple ground at h=0, E''=min_theta sum_{unordered channels uv} 2t_uv w_u w_v (b_uv+theta_v-theta_u)^2, b_uv=a·(f_v-f_u) on matter and zero on magnetic. Proof: H'(0) purely imaginary, so normalized first-order eigenvector variation purely imaginary (global phase fixed); every such variation has form i w theta. Expansion of the Rayleigh quotient using H(0)w=Ew gives exactly the displayed coefficient. Equivalent seagull minus connected current form E''=<w,H''w>-2<Jw,(H-E)^+Jw>. For arbitrary a and positive magnetic amplitudes, every square gives a five-channel cycle in configuration space at depth>=2 (two 2-edge paths starting from same onsite state and ending at opposite square corner, joined by magnetic shift). Circulation is a·c. Weighted Cauchy-Schwarz gives E'' >= (a·c)^2 / R_c with R_c=sum of inverse positive channel conductances around that circuit. Summing across all cycles and dividing by max shared-channel count gives a quadratic lower bound; measured maximum overlap is 3 for our square circuit choices. Upper/null direction: when a·c=0 for every included cycle, conjugation by exp(i h a·f) removes all matter phases and induces no magnetic phase. Thus the response kernel is exactly ker C (C rows oriented cycle boundaries), not merely a numerical threshold. This argument extends to the infinite compact-resolvent configuration Hamiltonian via ground-state transform of its quadratic form, or via the same local circuit lower bound and perturbative imaginary variation; finite magnetic set and matter degrees give bounded analytic perturbations. No claim that history graph equals physical space.
# 
# Exact rank over Q: 480 independent squares, connected graph cycle rank 1032-444+1=589. Hence 109 transverse directions are entirely missing from the proposed square-only stiffness. **Constructive repair**: append every induced length-six cycle, graph-automorphism invariant, no arbitrary cycle basis. Enumeration yields 400 such hexagons. Combined exact rank 589, hence all real transverse directions acquire positive stiffness already at depth 3, since each hexagon admits the analogous seven-channel circuit consisting of two length-three paths and one magnetic transition. This is a rank/positivity theorem within the extended Hamiltonian, not an assertion about integer torsion or global nonperturbative holonomy uniqueness. Unit hexagon coefficient chosen as equal per cycle for test, not derived; positivity/rank holds for ANY strictly positive coefficients. Test probe: project first hexagon outside square span onto square-orthogonal complement and normalize in Euclidean edge norm, independent of target. Square-only response numerically zero; square+hex response 2.0599577138000202e-05 (finite-depth dimensionless), independent FD 2.0599455474723527e-05. Thus constructive route to nonzero response across all history-cycle directions without division by an upstream trace. The full tensor magnitude and physical embedding are not derived. Original square result independently reproduced at depths 2 and 3 to ~3e-14 absolute; FD agreement ~3e-8. All executed assertions passed, exact output appended. Depth-3 state count 41388. This is a new candidate for manager validation, not an established physical result.
# 
# ## Next gap
# Derive magnetic terms and relative probe from native NOV7/Q161, rather than declaring graph cycles physical spatial plaquettes. Explicitly map physical v61 Wilson-link source to a history-cycle edge probe preserving unit charge and Ward identity; test whether image projects onto new hexagon directions. If no map exists, the stiffness cannot be identified with electromagnetic coupling. Need a cutoff convergence/error bound and independent coefficient normalization, and solve hidden reverse amplitude separately. No RH work, no original sources modified. No external CI or manager reproduction of new repair yet. No measured values or frozen target amplitudes used. No user notification.
# 
# ## Run
# `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python certificate.py /path/to/Q124_NATIVE_CHARGED_BARRIER.py` using Python 3, NumPy, SciPy. Results in results.txt. Numerical assertions are not interval certification. Rank uses fractions, not tolerance. Finite differences h=.01 and solver tolerance are numerical controls only. The chosen lexicographic probe is for reproducibility, not a rotationally invariant physical normalization.

import numpy as np
from itertools import combinations,product
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,cg
from collections import defaultdict
from pathlib import Path
import runpy,sys,hashlib
# Original Q124 source; read and execute unchanged.
p=Path(sys.argv[1]); print('Q124 sha256',hashlib.sha256(p.read_bytes()).hexdigest())
r=runpy.run_path(str(p)); masks=list(map(int,r['allowed'])); idx={m:i for i,m in enumerate(masks)}
edges=[(idx[x],idx[y]) for x,y,k in r['links']]; n=len(masks); m=len(edges)
nb=[[] for _ in masks]; lookup={}
for i,(x,y) in enumerate(edges,1):
    nb[x].append((y,i));nb[y].append((x,-i));lookup[x,y]=i;lookup[y,x]=-i
# Flux is a sorted tuple of signed unit edges, repeats represent multiple units.
def add(f,g):
    z=list(f)
    for k in g:
        if -k in z:z.remove(-k)
        else:z.append(k)
    return tuple(sorted(z))
# enumerate squares without assuming hypercube coordinate structure
cycles=set()
for x in range(n):
    for (y,a),(z,b) in combinations(nb[x],2):
        for t,c in nb[y]:
            if t!=x and (t,z) in lookup:
                f=tuple(sorted((a,c,lookup[t,z],-b)))
                cycles.add(min(f,tuple(sorted(-i for i in f))))
cycles=sorted(cycles); assert len(cycles)==480
# source probe is lexicographic vertex cycle, same up to graph symmetries; explicitly choose first ordered cycle by vertices.
def vertices(c):return tuple(sorted({v for i in c for v in edges[abs(i)-1]}))
probe=min(cycles,key=vertices); a={abs(i):np.sign(i)/2 for i in probe}
print('n,m,squares,probe',n,m,len(cycles),vertices(probe),probe)
from fractions import Fraction
piv={}
for c0 in cycles:
    row={abs(i):Fraction(int(np.sign(i))) for i in c0}
    while row:
        k0=min(row); val=row[k0]
        if k0 not in piv:
            piv[k0]={k:v/val for k,v in row.items()};break
        for k,v in piv[k0].items():
            row[k]=row.get(k,0)-val*v
            if row[k]==0:del row[k]
print('exact square boundary rank, graph cycle rank, quotient',len(piv),m-n+1,m-n+1-len(piv))
# Symmetry-preserving repair hypothesis: add all induced hexagon boundaries,
# no selected basis. This is a topological rank test, not a native coupling.
hexes=set()
def walk(path,flux):
    x=path[-1];start=path[0]
    if len(path)==6:
        if (x,start) in lookup:
            f=tuple(sorted(flux+(lookup[x,start],)))
            hexes.add(min(f,tuple(sorted(-i for i in f))))
        return
    for y,i in nb[x]:
        if y<=start or y in path:continue
        # reject chords, except closure to start on final hop
        if any((y,z) in lookup for z in path[:-1] if not(z==start and len(path)==5)):continue
        walk(path+[y],flux+(i,))
for x in range(n):walk([x],())
for c0 in sorted(hexes):
    row={abs(i):Fraction(int(np.sign(i))) for i in c0}
    while row:
        k0=min(row);val=row[k0]
        if k0 not in piv:
            piv[k0]={k:v/val for k,v in row.items()};break
        for k,v in piv[k0].items():
            row[k]=row.get(k,0)-val*v
            if row[k]==0:del row[k]
print('induced hexagons, combined exact rank, remaining quotient',len(hexes),len(piv),m-n+1-len(piv))
assert len(piv)<=m-n+1

byedge=defaultdict(set)
for k,c in enumerate(cycles):
    for i in c:byedge[abs(i)].add(k)
def hops(s):
    x,y,f=s
    for z,i in nb[x]:yield (z,y,add(f,(i,))),i
    for z,i in nb[y]:yield (x,z,add(f,(-i,))),-i
S=[(x,x,()) for x in range(n)]; seen=set(S); front=S[:]
for depth in range(1,4):
    front=sorted({t for s in front for t,i in hops(s)}-seen); seen.update(front); S+=front
    if depth==1:continue
    index={s:i for i,s in enumerate(S)}; N=len(S); rows=[];cols=[];kind=[];ph=[]
    diag=[]
    for j,(x,y,f) in enumerate(S):
        div=defaultdict(int)
        for k in f:
            u,v=edges[abs(k)-1];div[u]-=int(np.sign(k));div[v]+=int(np.sign(k))
        assert all(v==(int(u==x)-int(u==y)) for u,v in div.items()) and (x==y or (div[x]==1 and div[y]==-1))
        # integer norm via repeated edges
        diag.append((len(nb[x])+len(nb[y])+sum(f.count(i)**2 for i in set(f)))/2)
        for t,k in hops((x,y,f)):
            i=index.get(t,-1)
            if i>j:rows.append(j);cols.append(i);kind.append(0);ph.append(a.get(abs(k),0)*np.sign(k))
        candidates=set().union(*(byedge[abs(i)] for i in f))
        for k in candidates:
            c=cycles[k]
            for g in (c,tuple(-i for i in c)):
                i=index.get((x,y,add(f,g)),-1)
                if i>j:rows.append(j);cols.append(i);kind.append(1);ph.append(0.)
    u=np.array(rows);v=np.array(cols);k=np.array(kind);b=np.array(ph);D=np.array(diag)
    def mat(values):return coo_matrix((np.r_[values,np.conj(values)],(np.r_[u,v],np.r_[v,u])),shape=(N,N)).tocsr()
    print('depth,states,matter,magnetic',depth,N,sum(k==0),sum(k==1))
    for g in (0,1):
        t=np.where(k==0,.5,g/2); H=diags(D+g*len(cycles))+mat(-t)
        E,w=eigsh(H,k=1,which='SA',v0=np.ones(N),tol=1e-12);E=E[0];w=abs(w[:,0]);assert np.linalg.norm(H@w-E*w)<1e-8
        # orientation of stored edges is matrix row->column; sign irrelevant for curvature.
        j=mat(-1j*t*b)@w; j=j.imag
        C=mat(t*b*b); contact=w@(C@w)
        A=H-E*diags(np.ones(N)); z,info=cg(A,j,rtol=1e-10,atol=1e-13,maxiter=3000);assert info==0
        chi=contact-2*j@z
        # independent phase minimization using actual graph conductance, no inverse H in objective.
        c=2*t*w[u]*w[v]; theta=np.divide(z,w,out=np.zeros_like(w),where=w>0)
        q1=np.dot(c,(b+theta[v]-theta[u])**2);q2=np.dot(c,(b-theta[v]+theta[u])**2); q=min(q1,q2)
        assert abs(q-chi)<1e-9
        # independently finite twist
        h=.01; Hh=diags(D+g*len(cycles))+mat(-t*np.exp(1j*h*b)); Eh=eigsh(Hh,k=1,which='SA',v0=w.astype(complex),tol=1e-12,return_eigenvectors=False)[0]
        fd=2*(Eh-E)/h**2
        print('g,Eminus_magdiag,onsite,contact,connected,curvature,phase_min,FD',g,E-g*len(cycles),sum(w[i]**2 for i,s in enumerate(S) if s[0]==s[1]),contact,2*j@z,chi,q,fd,flush=True)
        assert abs(fd-chi)<2e-7 and (abs(chi)<1e-9 if g==0 else chi>0)
        # Constructive bound using a particular five-edge circuit, disjoint path split of probe.
        if g==1:
            xx=min(vertices(probe)); ab=[(y,i) for y,i in nb[xx] if abs(i) in a]; (y,i),(z,l)=ab
            tt=next(vv for vv,jj in nb[y] if vv!=xx and abs(jj) in a)
            s0=(xx,xx,());s1=(y,xx,add((),(i,)));s2=(tt,xx,add(s1[2],(lookup[y,tt],)));s3=(tt,xx,add((l,),(lookup[z,tt],)));s4=(z,xx,(l,))
            ids=[index[s] for s in (s0,s1,s2,s3,s4)]; conduct=[float(w[i]*w[j]) for i,j in zip(ids,ids[1:]+ids[:1])]
            lower=4/sum(1/c0 for c0 in conduct);assert chi>=lower>0
            print('positive circuit lower bound',lower,flush=True)
            # Build one concrete five-transition circuit per square. Sum the
            # Cauchy-Schwarz bounds and divide by maximal channel overlap.
            use=defaultdict(int); bound=0.; test_bound=0.; weights=[]
            for c0 in cycles:
                xx=min(vertices(c0)); ids0={abs(i) for i in c0}
                (y,i),(z,l)=[(y,i) for y,i in nb[xx] if abs(i) in ids0]
                tt=next(vv for vv,jj in nb[y] if vv!=xx and abs(jj) in ids0)
                f1=add((i,),(lookup[y,tt],));f2=add((l,),(lookup[z,tt],))
                nodes=[index[s] for s in [(xx,xx,()),(y,xx,(i,)),(tt,xx,f1),(tt,xx,f2),(z,xx,(l,))]]
                pairs=list(zip(nodes,nodes[1:]+nodes[:1]));
                for u0,v0 in pairs:use[tuple(sorted((u0,v0)))]+=1
                R=sum(1/(w[u0]*w[v0]) for u0,v0 in pairs)
                projection=sum(a.get(abs(i),0)*np.sign(i) for i in c0)
                bound+=projection**2/R;weights.append(1/R)
            overlap=max(use.values());bound/=overlap
            assert chi>=bound>0
            print('all-square bound, overlap, min circuit conductance',bound,overlap,min(weights),flush=True)
# Full-cycle repair: projection of first induced hexagon outside square span.
# Last loop leaves depth 3 basis. Build all additional internal hexagon transitions.
from scipy.sparse.linalg import lsqr
Cmat=coo_matrix(([int(np.sign(i)) for c0 in cycles for i in c0],([j for j,c0 in enumerate(cycles) for i in c0],[abs(i)-1 for c0 in cycles for i in c0])),shape=(len(cycles),m)).tocsr()
for hc in sorted(hexes):
    raw=np.zeros(m)
    for i in hc:raw[abs(i)-1]=np.sign(i)
    aa=raw-Cmat.T@lsqr(Cmat.T,raw,atol=1e-13,btol=1e-13)[0]
    if np.linalg.norm(aa)>1e-6:break
aa/=np.linalg.norm(aa);assert np.linalg.norm(Cmat@aa)<1e-10
# Rebuild phase labels (matter edges only). Square edges remain zero.
bb=np.zeros(len(u));
for ii in np.flatnonzero(k==0):
    f0=S[u[ii]][2];f1=S[v[ii]][2];diff=add(f1,tuple(-i for i in f0));assert len(diff)==1
    i=diff[0];bb[ii]=aa[abs(i)-1]*np.sign(i)
hl=sorted(hexes);he=defaultdict(set)
for j,c0 in enumerate(hl):
    for i in c0:he[abs(i)].add(j)
hu=[];hv=[]
for j,(x,y,f) in enumerate(S):
    for l in set().union(*(he[abs(i)] for i in f)):
        for c0 in (hl[l],tuple(-i for i in hl[l])):
            i=index.get((x,y,add(f,c0)),-1)
            if i>j:hu.append(j);hv.append(i)
print('hex internal transitions',len(hu),'probe residual',np.linalg.norm(Cmat@aa),'hex overlap',raw@aa)
u0=u.copy();v0=v.copy();t0=np.full(len(u),.5)
for repair in (0,1):
    u=np.r_[u0,np.array(hu,dtype=int)] if repair else u0
    v=np.r_[v0,np.array(hv,dtype=int)] if repair else v0
    t=np.full(len(u),.5); b=np.r_[bb,np.zeros(len(hu))] if repair else bb
    # Constant magnetic diagonal removed exactly; irrelevant to derivatives.
    H=diags(D)+mat(-t); E,w=eigsh(H,k=1,which='SA',v0=np.ones(N),tol=1e-12); E=E[0];w=abs(w[:,0])
    j=(mat(-1j*t*b)@w).imag;z,info=cg(H-E*diags(np.ones(N)),j,rtol=1e-10,atol=1e-13,maxiter=3000);assert info==0
    chi=w@(mat(t*b*b)@w)-2*j@z
    h=.01;Eh=eigsh(diags(D)+mat(-t*np.exp(1j*h*b)),k=1,which='SA',v0=w.astype(complex),tol=1e-12,return_eigenvectors=False)[0];fd=2*(Eh-E)/h**2
    print('hex repair',repair,'curvature',chi,'FD',fd,'ground minus diag',E,flush=True)
    assert abs(fd-chi)<2e-7 and (chi>1e-8 if repair else abs(chi)<1e-9)
print('PASS')

# EXACT EXECUTED STDOUT
# Q124 sha256 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
# Exact 444 Q(phi) source norm-square classes Counter({(np.int64(32), np.int64(-16)): 180, (np.int64(24), np.int64(-12)): 120, (np.int64(40), np.int64(-12)): 120, (np.int64(48), np.int64(-16)): 24})
# All 1032 original charged Q96 links unitary+Ward, residual 4.010176434476845e-16 4.443370959115839e-16 minimum dot -0.3568220897730901
# CPTP charge-preserving 444*96 Kraus instrument: conditional PASS
# No singular charged axis at barrier; no physical time or 4D alpha claim
# Q124 NATIVE CHARGED BARRIER EXTENSION: PASS
# n,m,squares,probe 444 1032 480 (0, 2, 18, 22) (-65, -3, 1, 11)
# exact square boundary rank, graph cycle rank, quotient 480 589 109
# induced hexagons, combined exact rank, remaining quotient 400 589 0
# depth,states,matter,magnetic 2 10548 20208 1920
# g,Eminus_magdiag,onsite,contact,connected,curvature,phase_min,FD 0 1.9340645223120478 0.5091588505671588 0.0024510618055030562 0.002451061805503058 -1.734723475976807e-18 2.9977425561376374e-24 7.549516567451064e-11
# g,Eminus_magdiag,onsite,contact,connected,curvature,phase_min,FD 1 1.9195621546020334 0.4978945172475232 0.0024971322484273126 0.0022982461707077577 0.00019888607771955487 0.00019888607771975092 0.00019886101654265076
# positive circuit lower bound 1.8946496187699453e-05
# all-square bound, overlap, min circuit conductance 6.991519294548641e-06 3 3.026311978116742e-07
# depth,states,matter,magnetic 3 41388 81888 17520
# g,Eminus_magdiag,onsite,contact,connected,curvature,phase_min,FD 0 1.8420575048187418 0.4285118775835789 0.0027360537768073507 0.002736053776807354 -3.469446951953614e-18 1.0816385501557808e-23 -7.549516567451064e-11
# g,Eminus_magdiag,onsite,contact,connected,curvature,phase_min,FD 1 1.7377046843790822 0.36387683300329937 0.002973213697714949 0.0021295383404655727 0.0008436753572493762 0.0008436753572179077 0.0008436495591013227
# positive circuit lower bound 4.748211344581226e-05
# all-square bound, overlap, min circuit conductance 1.7859054255371862e-05 3 1.3425940773857334e-06
# hex internal transitions 2400 probe residual 4.2693645561162596e-13 hex overlap 1.036037720988292
# hex repair 0 curvature 3.0357660829594124e-18 FD -8.881784197001252e-12 ground minus diag 1.7377046843790838
# hex repair 1 curvature 2.0599577138000202e-05 FD 2.0599455474723527e-05 ground minus diag 1.7361301112379977
# PASS
