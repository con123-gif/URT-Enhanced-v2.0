"""
NOV7 quantum pair-conversion and connected-current candidate, 2026-12-08.
Work in progress, local execution, independent manager reproduction pending.
Reproduce: OPENBLAS_NUM_THREADS=1 python -u certificate.py PATH_TO_NOV7_SOURCE
NumPy, SciPy. Original source:
research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
Git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 (live branch read and local hash matched).
SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd.
This publication combines the two locally executed modules solver.py and decay.py.
Their original source and complete raw stdout are retained in the private checkpoint.

Construction (NEW HYPOTHESIS, not original Q161 or a selected real-time clock):
Use canonical complex bosonic amplitudes on the NOV7 ring, quantized with
[a,a†]=[b,b†]=1, with charge-one a and charge-two b. Keep native all-five
vertex stiffness L=D²+Cbridge, C, Plinear, P3/P5, r=pi/e, hidden H=18,16.
Unit source gains are a candidate replacing the inserted Delta gain; do
not execute the frozen rail or entropy term. Normal-order the polynomial:
 H=a†L1 a/2 + b†A2 b/2 -(b†h+h†b)/2+h†h/4,
 h=P(C Plinear a)^2, L1=vertex stiffness+r²Lclock(1),
 A2=diag(18,16)+r²Lclock(2).
All coefficients fixed by this declared quantization and unit contact test.
No fitted/experimental numbers, no target inserted; physical selection of
the quantization/gain remains unproved. Gauge links are background probes.
Q=sum a†a+2b†b is exactly conserved; local U(1) covariance follows because
h and b have identical twice-unit charge. Exact square completion:
 H=a†L1 a/2+(b-A2^-1 h)†A2(b-A2^-1 h)/2
   +h†(I/4-A2^-1/2)h.
A2>=16 implies last coefficient >=7/32. Q=0 vacuum stable, unique on
positive one-particle quotient. Its connected current vanishes identically
in this number-conserving quantization. This is not a selected nonflat
vacuum, not a four-dimensional gauge pole. Need actual neutral pair creation.

Exact Q=2 sector: two vertex bosons or one history boson. At total momentum K,
unordered normalized pairs (k,i;K-k,j) have diagonal
 E=(lambda_i+lambda_j)/2+2r²[1-cos(pi K/N-theta)cos(2pi(k-K/2)/N)].
History diagonal Y=diag(9,8)+r²[1-cos(2pi K/N-2theta)].
F is pair annihilation map, sqrt(2/N)*f_ii for identical momentum/mode,
2/sqrt(N)*f_ij otherwise, f from native source tensor. Block H=
[[E+F†F/4,-F†/2],[-F/2,Y]]. Pair blocks at equal lambda sum and relative
cosine split into invariant bright im(F†) and decoupled dark complement
for all uniform twists. SVD/grouping double precision; omitted norm
reported, not interval certified. Other quadratic source-decoupled modes
are omitted. N=24 actual native clock; N=2,4,8,12 are different size
controls at fixed hopping, not fixed-length continuum convergence.

Connected current for lowest bright multiplet P in K: average curvature
 E''=Tr(P H'')/rank(P)-2 sum_j ||<j|H'P||²/[rank(P)(E_j-E0)].
Direct finite-difference comparison; at N=2 independently diagonalize
uncompressed full pair sector (each bright eigenvalue matched, not a
multiplicity proof). At N=24,K=1 first current pole (weight>1e-12)
0.178934060389206; paramagnetic 1.0521398339854046e-7 vs diamagnetic
2.625893680675078. No-conversion control retains quartic, gives
9.589319894005775e-8 and 2.6258924400745776. K=0 derivative identically
zero. Conditional P5 in tiny history admixture ~0.0009295 is not a hidden
population. Not an alpha prediction.

Second construction: quench rank-four native history quartet at K=0,
unitarily evolve with same Q=2 Hamiltonian. Actual coherent decay to vertex
pairs and inverse production. At N=24, t=0..100 step .25, minimum total
history retention P3=.00039386557348372565, P5=.001845681158204006.
Dephased survival .042996244336769344, .06551930675433602; cross probabilities
both .00025902447763279335. Exact initial energy 9 or 8 and variance FF†/4;
numerical sum rule within 3.3e-13. Variance ~2.8416407865 and .5 consistent
with archived portal Gram, no exact-arithmetic rederivation here.
Finite recurrences and reciprocal transfer are not irreversible decay/NESS.
P5 not preferentially depleted in these controls.

Continuity: STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00; RESEARCH_STATE
91e1c96fdf5cc470174397d83fde377bc05685fd (leading Q161 records), AGENTS
a45bff80c17a9ffcfe344ffd61366806e726226d. All seven requested private package
reports inspected; not all original scripts rerun. Read previous native
optical-gap checkpoint, source_interactions 141659Z
(blob 7f4b5f41cde118cd34cc07ee0b3858c936ca5fb5) and gauge_pole 141900Z
(9fc44fe72fa34a8128080811dda39e9580c9feed) via private reports and public
certificate read. Full historic queue/CI and other sibling runs not
exhaustively inspected. No novelty claim outside checked scope.
11 low-sector and 3 quench runs locally completed; initial syntax error
in quench print fixed before execution. No independent CI or manager audit.
No RH work. No original sources edited. Neither physical gate closed.

Manager next: derive charge-neutral pair-creation/annihilation using
original Q96 conjugate carrier and Q125 transport, impose local Gauss law
on exact neutral sector; only then couple conserved current to compact
v61 faces. Do not reinterpret this charged-sector response as alpha.
"""
import sys, json, hashlib
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from collections import defaultdict
p=Path(sys.argv[1]); src=p.read_text(); env={}
# Geometry only: do not execute the frozen rail or entropy response.
prefix=src.split('# The same 64 histories')[0]
prefix='\n'.join(l for l in prefix.splitlines() if not l.startswith(('Delta=','eta=')))
exec(compile(prefix,str(p),'exec'),env)
C, P3, P5, Plinear = (env[k] for k in ('C','P3','P5','Plinear'))
r=env['r']; geom=env['geom']; D=env['D']; B=env['Cbridge']
ids=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in geom.values()])
L=(D@D+B)[np.ix_(ids,ids)]
l,U=eigh(L); G=C@Plinear@U
P=np.column_stack([eigh(Q)[1][:,-4:] for Q in (P3,P5)])
F=np.einsum('fa,fi,fj->aij',P,G,G)
active=np.linalg.norm(F,axis=(0,2))>1e-10
omit=float(np.linalg.norm(F[:,~active,:])); F=F[:,active,:][:,:,active]; l=l[active]; d=len(l)
print('source_sha256',hashlib.sha256(p.read_bytes()).hexdigest(),'active',d,'omitted_norm',omit,flush=True)
assert omit<1e-10

def build(N,K):
    groups=defaultdict(list); full=[]
    for k in range(N):
        k2=(K-k)%N
        for i in range(d):
            for j in range(d):
                a,b=k*d+i,k2*d+j
                if a>b: continue
                f=F[:,i,j]*(np.sqrt(2/N) if a==b else 2/np.sqrt(N))
                c=np.cos(2*np.pi*(k-K/2)/N)
                s=(l[i]+l[j])/2
                groups[(round(s,10),round(c,10))].append((s,c,f))
                full.append((s,c,f))
    s,c,ff=[],[],[]; discarded=0.; grouping=0.
    for g in groups.values():
        A=np.column_stack([x[2] for x in g]); u,w,v=np.linalg.svd(A,full_matrices=False)
        keep=w>1e-10; discarded+=sum(w[~keep]**2)
        s.extend([g[0][0]]*sum(keep)); c.extend([g[0][1]]*sum(keep)); ff.extend((u[:,keep]*w[keep]).T)
        grouping=max(grouping,max(abs(x[0]-g[0][0])+abs(x[1]-g[0][1]) for x in g))
    assert discarded<1e-16 and grouping<1e-8
    return np.array(s),np.array(c),np.array(ff).T,full,grouping,np.sqrt(discarded)

def Hdata(s,c,f,N,K,theta=0.,convert=True):
    a=np.pi*K/N-theta
    E=s+2*r*r*(1-np.cos(a)*c)
    y=np.repeat([9.,8.],4)+r*r*(1-np.cos(2*a))
    cross=-f/2 if convert else np.zeros_like(f)
    H=np.block([[np.diag(E)+f.T@f/4,cross.T],[cross,np.diag(y)]])
    J=np.r_[-2*r*r*np.sin(a)*c,np.repeat(-2*r*r*np.sin(2*a),8)]
    J2=np.r_[2*r*r*np.cos(a)*c,np.repeat(4*r*r*np.cos(2*a),8)]
    return H,J,J2,E,y

def run(N,K,convert=True):
    s,c,f,full,group,discard=build(N,K); H,J,J2,E,y=Hdata(s,c,f,N,K,convert=convert)
    w,v=eigh(H); m=np.sum(w-w[0]<1e-8); Q=v[:,:m]; gap=w[m:]-w[0]
    trans=v[:,m:].T@(J[:,None]*Q); strength=np.sum(abs(trans)**2,axis=1)/m
    Kubo=2*np.sum(strength/gap); dia=np.sum(J2[:,None]*Q**2)/m
    hs=np.sum(Q[-8:]**2)/m; h5=np.sum(Q[-4:]**2)/m
    res=np.linalg.norm(H@Q-Q*w[0]); assert res<1e-8 and w[0]>-1e-8
    eps=1e-4
    wp=eigh(Hdata(s,c,f,N,K,eps,convert)[0],eigvals_only=True,subset_by_index=[0,m-1])
    wm=eigh(Hdata(s,c,f,N,K,-eps,convert)[0],eigvals_only=True,subset_by_index=[0,m-1])
    fd=(np.mean(wp)+np.mean(wm)-2*np.mean(w[:m]))/eps**2
    assert abs(fd-(dia-Kubo))<3e-5
    compare=None
    if N==2:
        sf,cf,ff=zip(*full); hf=Hdata(np.array(sf),np.array(cf),np.array(ff).T,N,K,convert=convert)[0]
        wf=eigh(hf,eigvals_only=True); compare=float(max(min(abs(wf-x)) for x in w)); assert compare<1e-8
    poles=np.flatnonzero(strength>1e-12)
    out=dict(N=N,K=K,conversion=convert,pair_dimension=len(full),bright_dimension=len(s),dark_dimension=len(full)-len(s),group_error=group,discarded_norm=discard,energy=float(w[0]),multiplicity=int(m),history=float(hs),P5_conditional=float(h5/hs) if hs>1e-14 else None,current_variance=float(sum(strength)),first_current_pole=float(gap[poles[0]]) if len(poles) else None,paramagnetic=float(Kubo),diamagnetic=float(dia),curvature=float(dia-Kubo),finite_difference=float(fd),full_spectrum_error=compare,eigen_residual=float(res))
    print(json.dumps(out),flush=True)
    return out
for N in (2,4,8,12,24):
    for K in (0,1): run(N,K)
run(24,1,False)

# Independent quench route; original decay.py reused same definitions.
for N in (2,8,24):
    s,c,f,_,_,_=build(N,0); H,_,_,_,_=Hdata(s,c,f,N,0); w,v=eigh(H); B=v[-8:,:]
    times=np.linspace(0,100,401); phase=np.exp(-1j*times[:,None]*w)
    prop=np.einsum('ak,tk,bk->tab',B,phase,B,optimize=True)
    prob=np.empty((len(times),2,2))
    for i in range(2):
        for j in range(2): prob[:,i,j]=np.sum(abs(prop[:,4*i:4*i+4,4*j:4*j+4])**2,axis=(1,2))/4
    assert np.max(abs(prob[0]-np.eye(2)))<1e-10
    assert np.max(abs(prob[:,0,1]-prob[:,1,0]))<1e-10
    assert np.max(prob.sum(axis=1))<1+1e-10
    cut=np.r_[0,np.flatnonzero(np.diff(w)>1e-9)+1,len(w)]; avg=np.zeros((2,2))
    for a,b in zip(cut[:-1],cut[1:]):
        M=B[:,a:b]@B[:,a:b].T
        for i in range(2):
            for j in range(2): avg[i,j]+=np.linalg.norm(M[4*i:4*i+4,4*j:4*j+4])**2/4
    moment=np.diag(B@np.diag(w)@B.T); var=np.diag((B*w*w)@B.T)-moment**2
    target=np.sum(f*f,axis=1)/4
    assert np.max(abs(var-target))<1e-9
    assert np.max(abs(moment-np.repeat([9.,8.],4)))<1e-9
    print(json.dumps(dict(N=N,initial_mean_energy=moment.tolist(),initial_energy_variance=var.tolist(),min_total_history=prob.sum(axis=1).min(axis=0).tolist(),time_0_100_mean=prob.mean(axis=0).tolist(),dephased_probability=avg.tolist(),max_reciprocity_error=float(np.max(abs(prob[:,0,1]-prob[:,1,0]))),sum_rule_error=float(np.max(abs(var-target))))),flush=True)

# Raw local receipts, original two separate executions (not fabricated rerun).
"""
source_sha256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd active 31 omitted_norm 9.972900521031703e-15
{"N": 2, "K": 0, "conversion": true, "pair_dimension": 992, "bright_dimension": 466, "dark_dimension": 526, "group_error": 2.6645352591003757e-14, "discarded_norm": 8.396055958338217e-15, "energy": 2.0000779666637203, "multiplicity": 3, "history": 4.4984604108447217e-07, "P5_conditional": 0.0009270749347240153, "current_variance": 0.0, "first_current_pole": null, "paramagnetic": 0.0, "diamagnetic": 2.6714096667799017, "curvature": 2.6714096667799017, "finite_difference": 2.671411269972168, "full_spectrum_error": 2.1316282072803006e-14, "eigen_residual": 3.0628312536330795e-14}
{"N": 2, "K": 1, "conversion": true, "pair_dimension": 961, "bright_dimension": 233, "dark_dimension": 728, "group_error": 2.6645352591003757e-14, "discarded_norm": 8.44568648063448e-15, "energy": 4.67150492570859, "multiplicity": 3, "history": 3.235190461029649e-07, "P5_conditional": 0.0009257990029848039, "current_variance": 8.656512878959734e-39, "first_current_pole": null, "paramagnetic": 2.8262080242987284e-39, "diamagnetic": -1.7285049448825528e-06, "curvature": -1.7285049448825528e-06, "finite_difference": -1.9539925233402755e-06, "full_spectrum_error": 2.4868995751603507e-14, "eigen_residual": 1.3889650921926704e-14}
{"N": 4, "K": 0, "conversion": true, "pair_dimension": 1953, "bright_dimension": 699, "dark_dimension": 1254, "group_error": 2.6645352591003757e-14, "discarded_norm": 8.400585550129065e-15, "energy": 2.0000557088515882, "multiplicity": 3, "history": 4.5938403316063063e-07, "P5_conditional": 0.0009284319742065603, "current_variance": 0.0, "first_current_pole": null, "paramagnetic": 0.0, "diamagnetic": 2.6714063564218606, "curvature": 2.6714063564218606, "finite_difference": 2.6714067402622277, "full_spectrum_error": null, "eigen_residual": 3.748880603480202e-14}
{"N": 4, "K": 1, "conversion": true, "pair_dimension": 1922, "bright_dimension": 466, "dark_dimension": 1456, "group_error": 2.6645352591003757e-14, "discarded_norm": 8.406855373834087e-15, "energy": 3.335781145679241, "multiplicity": 3, "history": 4.211529333216802e-07, "P5_conditional": 0.0009269618254666172, "current_variance": 1.2455895438352198e-05, "first_current_pole": 0.3777959515309641, "paramagnetic": 6.955183282314721e-06, "diamagnetic": 1.3357007631164983, "curvature": 1.335693807933216, "finite_difference": 1.3356946659826008, "full_spectrum_error": null, "eigen_residual": 1.838828807200193e-14}
{"N": 8, "K": 0, "conversion": true, "pair_dimension": 3875, "bright_dimension": 1165, "dark_dimension": 2710, "group_error": 2.6645352591003757e-14, "discarded_norm": 8.433306232478795e-15, "energy": 2.0000330763888052, "multiplicity": 3, "history": 3.2391155777445866e-07, "P5_conditional": 0.0009292844895330204, "current_variance": 0.0, "first_current_pole": null, "paramagnetic": 0.0, "diamagnetic": 2.671405601717461, "curvature": 2.671405601717461, "finite_difference": 2.6714047862697043, "full_spectrum_error": null, "eigen_residual": 2.971631489481475e-14}
{"N": 8, "K": 1, "conversion": true, "pair_dimension": 3844, "bright_dimension": 932, "dark_dimension": 2912, "group_error": 2.6645352591003757e-14, "discarded_norm": 8.445686480634481e-15, "energy": 2.391273039991635, "multiplicity": 3, "history": 4.299761585591947e-07, "P5_conditional": 0.0009282810606625013, "current_variance": 3.4796065137469225e-06, "first_current_pole": 0.32259249810778146, "paramagnetic": 1.8007213506121479e-06, "diamagnetic": 2.2801860175427553, "curvature": 2.2801842168214046, "finite_difference": 2.2801846633058176, "full_spectrum_error": null, "eigen_residual": 2.35433969348773e-14}
{"N": 12, "K": 0, "conversion": true, "pair_dimension": 5797, "bright_dimension": 1631, "dark_dimension": 4166, "group_error": 2.6645352591003757e-14, "discarded_norm": 8.365032180694423e-15, "energy": 2.0000227831711244, "multiplicity": 3, "history": 2.3052509196651618e-07, "P5_conditional": 0.0009294654013880329, "current_variance": 0.0, "first_current_pole": null, "paramagnetic": 0.0, "diamagnetic": 2.671406596721024, "curvature": 2.671406596721024, "finite_difference": 2.6714064738087018, "full_spectrum_error": null, "eigen_residual": 2.139887377209965e-14}
{"N": 12, "K": 1, "conversion": true, "pair_dimension": 5766, "bright_dimension": 1398, "dark_dimension": 4368, "group_error": 2.6645352591003757e-14, "discarded_norm": 8.363211553224459e-15, "energy": 2.1789912682089456, "multiplicity": 3, "history": 3.666502876782189e-07, "P5_conditional": 0.0009288585897719209, "current_variance": 1.3485664535482328e-06, "first_current_pole": 0.2736745582278215, "paramagnetic": 7.165113884072138e-07, "diamagnetic": 2.4924544056519022, "curvature": 2.492453689140514, "finite_difference": 2.4924530883652096, "full_spectrum_error": null, "eigen_residual": 1.9577233400085288e-14}
{"N": 24, "K": 0, "conversion": true, "pair_dimension": 11563, "bright_dimension": 3029, "dark_dimension": 8534, "group_error": 2.6645352591003757e-14, "discarded_norm": 8.387464836222857e-15, "energy": 2.000011492123212, "multiplicity": 3, "history": 1.1730748210046485e-07, "P5_conditional": 0.0009295157368538359, "current_variance": 0.0, "first_current_pole": null, "paramagnetic": 0.0, "diamagnetic": 2.6714087795131913, "curvature": 2.6714087795131913, "finite_difference": 2.671409315979645, "full_spectrum_error": null, "eigen_residual": 2.216031266786308e-14}
{"N": 24, "K": 1, "conversion": true, "pair_dimension": 11532, "bright_dimension": 2796, "dark_dimension": 8736, "group_error": 2.6645352591003757e-14, "discarded_norm": 8.384452660316962e-15, "energy": 2.045535366726433, "multiplicity": 3, "history": 2.2081991058351656e-07, "P5_conditional": 0.0009293462844361083, "current_variance": 2.051093995094746e-07, "first_current_pole": 0.178934060389206, "paramagnetic": 1.0521398339854046e-07, "diamagnetic": 2.625893680675078, "curvature": 2.625893575461095, "finite_difference": 2.625893813501534, "full_spectrum_error": null, "eigen_residual": 2.8087750135267397e-14}
{"N": 24, "K": 1, "conversion": false, "pair_dimension": 11532, "bright_dimension": 2796, "dark_dimension": 8736, "group_error": 2.6645352591003757e-14, "discarded_norm": 8.384452660316962e-15, "energy": 2.0455367751021813, "multiplicity": 3, "history": 0.0, "P5_conditional": null, "current_variance": 2.0200670971363602e-07, "first_current_pole": 0.1789327434585113, "paramagnetic": 9.589319894005775e-08, "diamagnetic": 2.6258924400745776, "curvature": 2.6258923441813784, "finite_difference": 2.6258926588695886, "full_spectrum_error": null, "eigen_residual": 3.7141504174975616e-14}
source_sha256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd active 31 omitted_norm 9.972900521031703e-15
{"N": 2, "initial_mean_energy": [8.999999999999988, 8.999999999999982, 9.000000000000023, 9.000000000000023, 7.999999999999985, 8.000000000000016, 8.00000000000002, 7.9999999999999885], "initial_energy_variance": [2.841640786499994, 2.8416407864999798, 2.841640786499539, 2.8416407864996103, 0.500000000000071, 0.5, 0.4999999999997726, 0.5000000000001279], "min_total_history": [0.009951515610224, 0.2441129866472614], "time_0_100_mean": [[0.176224394917099, 0.0020976021829203933], [0.0020976021829203933, 0.49692835464166857]], "dephased_probability": [[0.17372301176628527, 0.00285595074362778], [0.00285595074362778, 0.4969010726450428]], "max_reciprocity_error": 1.734723475976807e-18, "sum_rule_error": 3.268496584496461e-13}
{"N": 8, "initial_mean_energy": [8.99999999999999, 8.999999999999996, 8.999999999999996, 8.999999999999998, 7.999999999999996, 8.000000000000004, 7.999999999999996, 8.000000000000004], "initial_energy_variance": [2.8416407865001077, 2.841640786500065, 2.8416407864999655, 2.8416407865000792, 0.4999999999999716, 0.5000000000000142, 0.49999999999991473, 0.49999999999968736], "min_total_history": [0.002040968124629879, 0.01918490886678071], "time_0_100_mean": [[0.07284695161760807, 0.00019070223089211392], [0.0001907022308921139, 0.1472207221051961]], "dephased_probability": [[0.06741446824974397, 0.0001979482531858264], [0.0001979482531858264, 0.141165104004866]], "max_reciprocity_error": 1.0842021724855044e-19, "sum_rule_error": 3.1230573682705653e-13}
{"N": 24, "initial_mean_energy": [8.999999999999975, 8.999999999999996, 8.999999999999996, 8.999999999999975, 7.999999999999996, 8.000000000000004, 7.999999999999996, 8.000000000000004], "initial_energy_variance": [2.841640786500136, 2.841640786499866, 2.8416407864996387, 2.841640786499923, 0.5000000000002984, 0.5000000000002274, 0.5000000000000853, 0.5], "min_total_history": [0.00039386557348372565, 0.001845681158204006], "time_0_100_mean": [[0.05332491790525398, 0.0001114145287078766], [0.0001114145287078766, 0.08423670973358774]], "dephased_probability": [[0.042996244336769344, 0.00025902447763279335], [0.00025902447763279335, 0.06551930675433602]], "max_reciprocity_error": 1.0842021724855044e-19, "sum_rule_error": 2.985389713217046e-13}
"""
