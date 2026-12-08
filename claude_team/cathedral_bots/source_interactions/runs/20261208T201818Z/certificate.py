"""Cathedral source interactions / 20261208T201818Z.
CONDITIONAL LOCAL COMPUTE; manager independent reproduction requested. No gate closure.

Provenance: AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d;
claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00;
leading docs/RESEARCH_STATE.md 49a8725893dadb19398c6016b2cfdb822922d7a3.
Original OCT28 action Git blob 05b1a061552207185794f1603b7dab247694d765.
Original Q101/Q124/Q125 files and Q161 kernel from repository archive
(paths and SHA256 below). Prior 191659Z pair checkpoint, manager 191342Z,
gauge_pole 192051Z public certificate aaeab3c5ae22fa46b6df45c2b35a7b1d18f7d1dc,
native_computation 200129Z checked; all seven named Dec8 archives inspected.
Direct guessed 191659Z certificate.py URL returned 404; private source recovered.
Full historical queue/CI not retrieved. No original source files changed.
No measured inputs, target inversion, inserted Delta or multiplicity divisor.

1. Quantized P3 neutral mediator continuation.
On one actual 210-state wedge component K=|Hch|, h_x=P3(C Pl s_x)^2,
omega=sqrt(18). Hypothesis: equal/opposite charge lines share the neutral
harmonic source density coupling; unit relative time and kinetic scale
are unselected. OCT28 unit P3 gain and bare |h|²/4 give the shifted
Hamiltonian H=A tensor I + omega N_x, A=K+diag(2|h|²/9), N_x the
displaced oscillator number. Pair static potential V_x+V_y+c h_x.h_y,
c=-1/18 separate bare quartics or 4/9 shared bare quartic. Both positive
completions tested; original action does not choose between them.
Finite contact, harmonic oscillator and bounded source imply compact
resolvent, self-adjointness and lower boundedness.

New lower bound: P=direct sum displaced oscillator ground projectors.
N_x>=I-P_x, so H >= (A+omega) tensor I - omega P. For E<min(A)+omega,
conjugate by positive unperturbed resolvent square root. Positivity is
equivalent to omega ||P[(A+omega-E)^-1 tensor I]P|| <= 1. Via isometry
x->|x>|0_x>, compressed matrix equals omega [(A+omega-E)^-1] Hadamard S,
S_xy=exp(-|h_x-h_y|²/(4 omega³)). Its largest eigenvalue increases
strictly with E; root at 1 is a lower bound on true quantum energy.
Cholesky checks on conservative rounded-down endpoints are numerical,
not interval-certified. Earlier crude Schur lower bound was weaker than
static bound; the new inequality retains kinetic in complement.

Upper bound: normalized coherent pair trial z, d_xy=(h_y-h_x)/sqrt(2 omega³).
M_i=K*S*d_i, B_ij=K*S*(delta_ij-d_i*d_j). Exact displaced overlaps
<1_i,x|0_y>=d_i S, <1_i,x|1_j,y>=(delta_ij-d_i d_j)S.
r_i=M_i z+z M_i^dagger for conjugate second carrier; normalize t=r/||r||.
t orthogonal to z in four one-quantum sector. Compression [[a,||r||],
[||r||,b]] includes omega and potential in excited Rayleigh b. Minimum
is upper bound without cutting out remainder of oscillator Hilbert space.
Adjoint identity checked. Independent mediator control factorizes and
has zero binding. Numerical conservative binding estimates positive in
three cases (below); R/separate undecided. Within active component only.
24 isolated contacts remain zero-source. In conditional 1D extension,
nearest-neighbor hopping t per particle has combined norm <=4|t|;
separated block >=2L-4|t|, localized coincident trial <=U, so pair
variational advantage persists when 4|t|<2L-U. No selected physical t,
infinite-volume pole or native pair-screening claim.

2. Distinct route: all-contact barrier transport.
Original Q124 beta=0 rates exactly 1/2, all 1032 links with native
Berry transport. Define positive covariant Laplacian L with form
(1/2) sum_edges |psi_x-U_xy psi_y|². NEW hypothesis: interpret native
diffusion generator as quantum energy at same unit as |Hch|, i.e.
K'=|Hch|+L, optionally add static P3 mediator V=2|h|²/9.
No states removed. All 444 vertices connected. R kernel L is constants,
but H_R applied to constants at mask459 has exact row i(8+8sqrt5/5).
Therefore ker L intersects ker |H| trivially. L-left positive definite:
on connected graph any null vector must be covariantly constant;
loop masks 733,732,2780,2781 has nontrivial Berry phase. Trace product
of four rank-one projectors equals cyclic overlaps product. Imaginary
trace is sum of four ordered triple determinants /8 (Pauli trace).
Rational interval computation encloses it strictly positive.
Hence both K' gaps rigorously positive conditional on new kinetic law;
static V increases gaps, dynamic oscillator lower bounded by static.
No derivation that diffusion and coherent generator share physical time.

3. Predicted conditional response, not alpha: original Q161 flat graded
11-link determinant Hessian with only mass spectrum replaced at unit
scale. Use all 888 R+L masses and exact squared charge weight 16 per
chirality, v61 r,M unchanged, no k_KMS. Original conserved two-step
temporal Wilson source from eight complementary paths. Physical coframe
T_ti=-1/2; kphys=(0,.1,0,0); quotient N perpendicular to lattice gradient.
Coefficient 4pi/(.1² j^dagger (N^dagger H N)^-1 j). Midpoint off-grid
quadrature has residual Ward error. This is not stable nonflat vacuum,
continuum pole or response of dynamical oscillator theory. No physical
identification of absolute regulator, mass or clock. Independent
manager/CI validation pending. Next derive shared generator via actual
native clock dilation; compare product of Q124 reversible transfer and
Q125 unitary, log and Ward, not arbitrary sum. Then recompute complete
interacting current response. No RH work.

Reproduce from repository root:
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u certificate.py ROOT
Requires numpy, scipy, sympy, networkx. Publication assembles equivalent
local native.py, binding.py, transport.py and witness.py code; original
separate files were executed, assembled publication itself not executed.
Local exact outputs:
Q125_NATIVE_WEDGE_CHARGED_COUPLING.py 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943
MOVING_ARF_DERIVATION.py cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831
Q124_NATIVE_CHARGED_BARRIER.py 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
components Counter({1:24,210:2}); nullities [112,84]
source squared norms P3 [0,1.61783299,6.4,9.26216701] counts [24,120,180,120]
P5 [0,2.13333333,7.46666667] counts [144,180,120].
SINGLE R static 0.3595184419556123 BS root 0.38233328365403657 conservative lower 0.382 upper 0.4146947584304226 BS PD margin 7.87842088756226e-05
CONTROL R independent coherent sum 0.8293895168608452 exact binding zero by tensor factorization
PAIR R separate_quartics coherent upper 0.8290636137789931 1quantum Ritz upper 0.7706128454355196 residual 5.326366425254903e-09 coupling norm 0.8586199441195392 excited Rayleigh 13.38341896130514 binding lower estimate -0.006612845435519543 internal dipole2 1.9999763202390652
PAIR R shared_quartic coherent upper 0.8019547140922966 1quantum Ritz upper 0.7413639859164155 residual 6.658634408517033e-09 coupling norm 0.8741893979065475 excited Rayleigh 13.353971994090415 binding lower estimate 0.02263601408358451 internal dipole2 2.001718344334397
STABILITY R shared_quartic sufficient diagnostic hopping bound 0.005659003520896128
SINGLE L static 0.7653705180206152 BS root 0.8036303875340174 conservative lower 0.803 upper 0.8793050959764932 BS PD margin 0.0001493946955582115
CONTROL L independent coherent sum 1.7586101919530286 exact binding zero by tensor factorization
PAIR L separate_quartics coherent upper 1.7372408847357237 1quantum Ritz upper 1.599299258480077 residual 5.075581606817723e-09 coupling norm 1.4438549386795942 excited Rayleigh 16.71233758155923 binding lower estimate 0.00670074151992317 internal dipole2 1.9727694891006105
STABILITY L separate_quartics sufficient diagnostic hopping bound 0.0016751853799807925
PAIR L shared_quartic coherent upper 1.557237902669937 1quantum Ritz upper 1.414616263862252 residual 2.7880363302503435e-09 coupling norm 1.4974948443210503 excited Rayleigh 17.13797232340073 binding lower estimate 0.19138373613774817 internal dipole2 2.0599104506046575
STABILITY L shared_quartic sufficient diagnostic hopping bound 0.04784593403443704
Q124 full graph components Counter({444:1})
TRANSPORT R L gap [-4.34192322e-15 1.28660298e-01 1.28660298e-01 1.28660298e-01 2.57057673e-01] K+L gap [0.13463668 0.40670598 0.97569222 0.97569222 0.97569222] dressed static lower 1.4509036653522862 coherent upper 1.6770708398048209 zero V count 24
TRANSPORT L L gap [0.40273744 0.40273744 0.44743316 0.44743316 0.45769478] K+L gap [1.23739323 1.23739323 1.30370375 1.30370375 1.30370375] dressed static lower 1.931425142474761 coherent upper 2.018971362897009 zero V count 24
MASS unit_scale_original min 0.0 mean 122.52162720864429
GAUGE unit_scale_original 8 ward 0.0958878546547983 min physical eigen -9.834256738089529
GAUGE unit_scale_original 12 ward 0.0035619853400299713 min physical eigen 0.1943512008623886
WILSON inverse coefficient finite grid 1955.053029106514
GAUGE unit_scale_original 16 ward 0.00018654784086516598 min physical eigen 0.19414856883969495
WILSON inverse coefficient finite grid 1953.0146761246988
MASS transport min 0.018127035945185735 mean 167.96165187169973
GAUGE transport 8 ward 0.015445077504301408 min physical eigen -0.12441948134973385
GAUGE transport 12 ward 0.0002308978161873805 min physical eigen 0.022096557757542906
WILSON inverse coefficient finite grid 222.27772190256294
GAUGE transport 16 ward 7.5785047992020755e-06 min physical eigen 0.022095017628065323
WILSON inverse coefficient finite grid 222.26222915129793
MASS transport_static_mediator min 2.105121446132699 mean 196.21801660791795
GAUGE transport_static_mediator 8 ward 0.004170208564407766 min physical eigen 0.006752521309699805
WILSON inverse coefficient finite grid 67.92619331422439
GAUGE transport_static_mediator 12 ward 1.1633269081004483e-05 min physical eigen 0.0067526014911852015
WILSON inverse coefficient finite grid 67.92699989045624
GAUGE transport_static_mediator 16 ward 3.765933151122212e-08 min physical eigen 0.006752599805089259
WILSON inverse coefficient finite grid 67.92698292937408
R constant row witness 0 459 (Fraction(8,1),Fraction(8,5))
L Berry cycle [11,10,139,140] masks [733,732,2780,2781] phase (-0.2256714217190291+0.9742034743416352j)
loop trace (-0.05605912169447057+0.24200224692734637j)
Exact rational interval:
27288892732908671766945844202741671041449392195845654008968149567717520762919154035620709605439/112762972573453188174784828745938152713737720066479645416022434765787407036023978535206001280000
1956193027458709908847991596452801107396537399573930839246505014885894593268383541423725757/8083367209566536786722926791823523492024209323761981750252504284285835629822507421878566400
decimal enclosure (rounded) 0.2420022469266925 0.24200224692793698.
"""

import sys,pathlib,numpy as np,networkx as nx,hashlib,math
from collections import Counter
from math import lcm
from fractions import Fraction
from scipy.linalg import eigh
root=pathlib.Path(sys.argv[1]).resolve(); archive=root/'research_archive'
p=archive/'2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py'
p101=archive/'2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py'
p124=archive/'2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py'
for src in [p,p101,p124]: print(src.name,hashlib.sha256(src.read_bytes()).hexdigest())
s=p101.read_text();old={};exec(s.split('# Exact enumeration:')[0],old)
exec(s[s.index('# Exact native hidden face geometry.'):s.index('# All-five geometry:')],old)
exec(s[s.index('# Exact Iico Iico^T'):s.index('Pl=sp.simplify(P3v+P5v)')+len('Pl=sp.simplify(P3v+P5v)')],old)
charge={};exec(p124.read_text().split('W=words@xyz')[0],charge)
raw=p.read_text();d={'old':old,'charge':charge,'math':math,'np':np,'sp':old['sp'],'lcm':lcm,'Counter':Counter,'Fraction':Fraction};exec(raw[raw.index('V=old["v"]'):raw.index('# Q124 U96 links')],d)
n=len(d['masks']);assert n==444
masks=np.array(d['masks']);assert len(d['links'])==1032
axis=np.asarray(charge['Wcoef'],float);axis=axis[:,:,0]+float(charge['phi'])*axis[:,:,1];axis=axis[masks];axis/=np.linalg.norm(axis,axis=1)[:,None]
sigma=np.asarray([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]);S=np.einsum('xi,ijk->xjk',axis,sigma);u=np.linalg.eigh(S)[1][:,:,1]
idx=np.array([(i,j) for i,j,b in d['links']]);i,j=idx.T
J=np.array([float(a)+math.sqrt(5)*float(b) for a,b in d['jfield'].values()]);assert list(d['jfield'])==list(map(tuple,idx))
U=np.einsum('ij,ij->i',u[i].conj(),u[j])*np.sqrt(2/(1+np.einsum('ij,ij->i',axis[i],axis[j])))
assert np.max(abs(abs(U)-1))<1e-12
Hs=[]
for z in [np.ones(len(i)),U]:
    H=np.zeros((n,n),complex);H[i,j]=1j*J*z;H[j,i]=H[i,j].conj();Hs.append(H)
G0=nx.Graph();G0.add_nodes_from(range(n));G0.add_edges_from((int(x),int(y)) for x,y,w in zip(i,j,J) if abs(w)>1e-12)
components=list(map(lambda c:np.array(sorted(c)),nx.connected_components(G0)))
fa=np.array(d['fa'],float);fb=np.array(d['fb'],float)
f=(fa+np.sqrt(5)*fb)/d['D']**2
h3=f@np.array(old['P3'],float);h5=f@np.array(old['P5'],float)
assert np.linalg.norm(f-(np.array(charge['words'])[masks]@np.array(old['Pl'],float)@np.array(old['C'],float).T)**2)<1e-10
print('components',Counter(map(len,components)), 'nullities',[sum(abs(eigh(H,eigvals_only=True))<1e-8) for H in Hs])
print('source squared norms P3 P5',np.unique(np.round(np.sum(h3*h3,axis=1),10),return_counts=True),np.unique(np.round(np.sum(h5*h5,axis=1),10),return_counts=True))

def binding():
    from scipy.optimize import brentq
    from scipy.sparse.linalg import eigsh,LinearOperator
    c=next(c for c in components if len(c)==210);g=h3[c]
    _,sing,vt=np.linalg.svd(g,full_matrices=False);assert sing[4]<1e-10
    q=g@vt[:4].T;assert np.max(abs(q@q.T-g@g.T))<1e-10
    n=len(c);dot=q@q.T;n2=np.diag(dot);om=np.sqrt(18.);V=2*n2/9
    D=(q[None,:,:]-q[:,None,:])/np.sqrt(2*om**3)
    S=np.exp(-np.sum(D**2,axis=-1)/2);assert np.min(eigh(S,eigvals_only=True))>-1e-10
    for label,H in zip(('R','L'),Hs):
        e,u=eigh(H[np.ix_(c,c)]);K=(u*abs(e))@u.conj().T
        assert np.linalg.norm(K@K-H[np.ix_(c,c)]@H[np.ix_(c,c)])<1e-8
        K0=K*S;A=K0+np.diag(V);es,us=eigh(K+np.diag(V));static=es[0];upper=eigh(A,eigvals_only=True)[0]
        def BS(E):
            R=(us*(1/(es+om-E)))@us.conj().T
            return om*(R*S)
        def f(E):return eigh(BS(E),subset_by_index=[n-1,n-1],eigvals_only=True)[0]-1
        lower=brentq(f,static-1e-8,upper+1e-8,xtol=1e-12)
        ell=np.floor(lower*1000)/1000
        W=np.eye(n)-BS(ell);chol=np.linalg.cholesky(W);margin=eigh(W,eigvals_only=True)[0]
        assert margin>0 and np.linalg.norm(chol@chol.conj().T-W)<1e-10
        print('SINGLE',label,'static',static,'BS root',lower,'conservative lower',ell,'upper',upper,'BS PD margin',margin,flush=True)
        M=[K0]+[K0*D[:,:,i] for i in range(4)]
        B=[[K0*((i==j)-D[:,:,i]*D[:,:,j]) for j in range(4)] for i in range(4)]
        assert all(np.linalg.norm(x+x.conj().T)<1e-10 for x in M[1:])
        for name,coef in [('independent',0.),('separate_quartics',-1/18),('shared_quartic',4/9)]:
            P=V[:,None]+V[None,:]+coef*dot
            def op0(z):return K0@z+z@K0+P*z
            def mv(x):return op0(x.reshape(n,n)).ravel()
            op=LinearOperator((n*n,n*n),matvec=mv,dtype=np.complex128)
            z0=np.exp(1j*np.arange(n*n)*np.sqrt(2));ev,vec=eigsh(op,k=1,which='SA',tol=1e-8,maxiter=1000,v0=z0,ncv=25)
            z=vec[:,0].reshape(n,n);z/=np.linalg.norm(z);a=np.vdot(z,op0(z)).real;r0=np.linalg.norm(op0(z)-a*z);assert r0<1e-5
            if name=='independent':
                assert abs(a-2*upper)<1e-8
                print('CONTROL',label,'independent coherent sum',a,'exact binding zero by tensor factorization',flush=True);continue
            r=np.array([m@z+z@m.conj().T for m in M[1:]])
            rr=np.linalg.norm(r);t=r/rr
            y=np.array([(P+om)*t[i]+sum(B[i][j]@t[j]+t[j]@B[i][j].conj().T for j in range(4)) for i in range(4)])
            b=np.vdot(t,y).real;a2=np.linalg.eigvalsh([[a,rr],[rr,b]])[0]
            cross=sum(-M[i+1]@t[i]-t[i]@M[i+1].conj().T for i in range(4))
            assert abs(np.vdot(z,cross)-rr)<1e-9 and a2<=a+1e-12
            p=abs(z)**2;dip=np.sum(p*np.sum((axis[c,None,:]-axis[None,c,:])**2,axis=-1));gap=2*ell-a2
            print('PAIR',label,name,'coherent upper',a,'1quantum Ritz upper',a2,'residual',r0,'coupling norm',rr,'excited Rayleigh',b,'binding lower estimate',gap,'internal dipole2',dip,flush=True)
            if gap>0:print('STABILITY',label,name,'1D separated continuum margin at zero hopping',gap,'sufficient diagnostic hopping bound',gap/4,flush=True)
    print('Completed single lower and pair upper tests',flush=True)

def transport():
    from scipy.linalg import null_space
    import importlib.util
    from itertools import product
    ii,jj=idx.T
    full=nx.Graph();full.add_nodes_from(range(n));full.add_edges_from(map(tuple,idx));print('Q124 full graph components',Counter(map(len,nx.connected_components(full))),flush=True)
    Knew=[];Kold=[];Kbare=[]
    for label,H,z in zip(('R','L'),Hs,[np.ones(len(ii)),U]):
        L=np.zeros((n,n),complex);np.add.at(L,(ii,ii),.5);np.add.at(L,(jj,jj),.5);L[ii,jj]=-.5*z;L[jj,ii]=L[ii,jj].conj()
        test=np.exp(1j*np.arange(n)*np.sqrt(2));assert abs(np.vdot(test,L@test).real-.5*np.sum(abs(test[ii]-z*test[jj])**2))<1e-9
        e,u0=eigh(H);K=(u0*abs(e))@u0.conj().T;V=2*np.sum(h3*h3,axis=1)/9
        a=eigh(L,eigvals_only=True);b=eigh(K+L,eigvals_only=True);Kold.extend(abs(e));Kbare.extend(b)
        A=K+L+np.diag(V);ee,uu=eigh(A);d2=np.sum((h3[:,None]-h3[None,:])**2,axis=-1);om=np.sqrt(18.);S0=np.exp(-d2/(4*om**3));up=eigh((K+L)*S0+np.diag(V),eigvals_only=True)[0]
        assert ee[0]>0;Knew.extend(ee)
        print('TRANSPORT',label,'L gap',a[:5],'K+L gap',b[:5],'dressed static lower',ee[0],'coherent upper',up,'zero V count',sum(V<1e-12),flush=True)
        rot=np.exp(1j*np.arange(n)/13);Lrot=L*rot[:,None]*rot.conj()[None,:];assert np.max(abs(eigh(Lrot,eigvals_only=True)-a))<1e-10
    p=archive/'2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py';spec=importlib.util.spec_from_file_location('native_v61',p);v=importlib.util.module_from_spec(spec);sys.modules[spec.name]=v;spec.loader.exec_module(v)
    D=np.array(v.DIRECTIONS,int);gams,g5=v.gamma_matrices();I4=np.eye(4,dtype=complex);r=float(v.R_EXACT);M=float(v.M_EXACT)
    F=np.array([(gams[a+1]-r*I4)/2 if a<3 else (gams[0]-I4)/16 for a in range(11)])
    B=np.array([(-gams[a+1]-r*I4)/2 if a<3 else (-gams[0]-I4)/16 for a in range(11)])
    pairs=[(1.,16)]
    src=archive/'2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py';raw=src.read_text();raw=raw[raw.index('def H_original'):raw.index('def K4_original')].replace('k=2*np.pi*np.array(mode)/np.array([nt,ns,ns,ns])','k=np.asarray(mode,float)').replace('uu=momenta[pos:pos+4096]@D.T','uu=momenta[pos:pos+4096]@D.T-(D@k)[None,:]/2').replace('assert ward<1e-10,(mode,ward)','pass # off-grid diagnostic')
    ns=dict(np=np,product=product,D=D,g5=g5,I4=I4,r=r,M=M,F=F,B=B,pairs=pairs);exec(raw,ns)
    T=np.eye(4);T[0,1:]=-.5;k=np.linalg.inv(T)@np.array([0.,.1,0.,0.]);grad=1-np.exp(-1j*D@k);N=null_space(grad.conj()[None,:]);dlookup={tuple(d):a for a,d in enumerate(D)};row=np.zeros(11,complex)
    for a in range(3,11):
        b=dlookup[tuple(np.r_[1,-1-D[a,1:]])];row[a]+=1/16;row[b]+=np.exp(-1j*D[a]@k)/16
    j=N.conj().T@row.conj();assert abs(np.vdot(row.conj(),grad))<1e-13
    for label,e in [('unit_scale_original',Kold),('transport',Kbare),('transport_static_mediator',Knew)]:
        mu2=np.array(e)**2;assert len(mu2)==888;ns['mu2']=mu2
        print('MASS',label,'min',min(mu2),'mean',np.mean(mu2),flush=True)
        for grid in (8,12,16):
            H,w=ns['H_original'](grid,grid,k,False);A=N.conj().T@H@N;ev=eigh(A,eigvals_only=True);print('GAUGE',label,grid,'ward',w,'min physical eigen',ev[0],flush=True)
            if ev[0]>0:
                value=4*np.pi/(.1**2*np.vdot(j,np.linalg.solve(A,j)).real)
                print('WILSON inverse coefficient finite grid',value,flush=True)
    print('Completed conditional all-contact transport and flat determinant tests')

def witness():
    from itertools import combinations
    from math import isqrt
    full=nx.Graph();full.add_nodes_from(range(n));full.add_edges_from(map(tuple,idx));assert nx.is_connected(full)
    rs=[(Fraction(0),Fraction(0)) for _ in range(n)]
    for (a,b),(x,y) in d['jfield'].items():
        rs[a]=(rs[a][0]+x,rs[a][1]+y);rs[b]=(rs[b][0]-x,rs[b][1]-y)
    w=next(a for a,t in enumerate(rs) if t!=(0,0));print('R constant row witness',w,masks[w],rs[w],flush=True)
    lookup={(a,b):z for (a,b),z in zip(idx,U)};lookup.update({(b,a):z.conjugate() for (a,b),z in zip(idx,U)})
    cycles=[]
    for a in full:
        for b,c in combinations(full[a],2):
            for f0 in set(full[b])&set(full[c])-{a}:
                cyc=[a,b,f0,c];z=np.prod([lookup[x,y] for x,y in zip(cyc,cyc[1:]+cyc[:1])]);cycles.append((abs(z-1),cyc,z))
    _,cyc,z=max(cycles,key=lambda t:t[0]);print('L Berry cycle',cyc,'masks',masks[cyc],'phase',z,flush=True)
    sp=old['sp'];phi=(1+sp.sqrt(5))/2;sig=[sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-sp.I],[sp.I,0]]),sp.diag(1,-1)]
    Ps=[]
    for a in cyc:
        wv=sp.Matrix([sp.Integer(int(x))+phi*int(y) for x,y in charge['Wcoef'][masks[a]]]);nv=sp.sqrt(sp.simplify(wv.dot(wv)));Ps.append((sp.eye(2)+sum((wv[k]*sig[k]/nv for k in range(3)),sp.zeros(2)))/2)
    tr=sp.trace(Ps[0]*Ps[1]*Ps[2]*Ps[3]);val=complex(tr.evalf(25));print('loop trace',val,'normalized',val/abs(val),flush=True);assert abs(val/abs(val)-z)<1e-12
    im=sp.simplify(sp.im(tr));re=sp.simplify(sp.re(tr));print('exact real',re,'exact imaginary',im,flush=True);assert im!=0 or re.is_negative
    scale=10**12
    I=lambda x:(Fraction(x),Fraction(x))
    def add(a,b):return (a[0]+b[0],a[1]+b[1])
    def neg(a):return (-a[1],-a[0])
    def mul(a,b):
        t=[x*y for x in a for y in b];return min(t),max(t)
    def div(a,b):
        assert b[0]>0;return mul(a,(1/b[1],1/b[0]))
    def sqrt(a):
        assert a[0]>=0
        x,y=[isqrt(v.numerator*scale**2//v.denominator) for v in a];return Fraction(x,scale),Fraction(y+1,scale)
    def isum(items):
        s=I(0)
        for x in items:s=add(s,x)
        return s
    ph=div(add(I(1),sqrt(I(5))),I(2));axes=[]
    for a in cyc:
        wv=[add(I(int(x)),mul(ph,I(int(y)))) for x,y in charge['Wcoef'][masks[a]]]
        norm=sqrt(isum(mul(x,x) for x in wv));axes.append([div(x,norm) for x in wv])
    def det(a,b,c):return isum(mul(a[k],add(mul(b[(k+1)%3],c[(k+2)%3]),neg(mul(b[(k+2)%3],c[(k+1)%3])))) for k in range(3))
    imint=div(isum(det(*abc) for abc in combinations(axes,3)),I(8));assert imint[0]>0 and imint[1]<1
    print('EXACT rational interval for imaginary trace',str(imint[0]),str(imint[1]),'decimal enclosure',float(imint[0]),float(imint[1]))
    print('Exact gap mechanism: all links connected; R constant kernel excluded by H_R; L nontrivial holonomy.')

if __name__=='__main__':
    binding()
    transport()
    witness()
