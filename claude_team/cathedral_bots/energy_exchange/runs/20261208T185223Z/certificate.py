"""NOV7 contact-assisted clock mixing; conditional Lorentzian benchmark.
OPENBLAS_NUM_THREADS=1 python -u certificate.py /tmp/nov7.py
"""
import sys,subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh,qr
from scipy.sparse import coo_matrix
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import xlogy
from numpy.polynomial.legendre import leggauss
p=Path(sys.argv[1]);assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
ns={};exec('\n'.join(z for z in p.read_text().split('# For any 50-component complex vertex scalar')[0].splitlines() if not z.startswith(('Delta=','eta='))),ns)
D=ns['D'];idx=[i for g in ns['geom'].values() for i in range(g['offset'],g['offset']+g['V'])];w,U=eigh((D@D+ns['Cbridge'])[np.ix_(idx,idx)]);X=ns['C']@ns['Plinear']@U
blocks=[]
for i,v in enumerate(w):
    if not blocks or abs(v-w[blocks[-1][0]])>1e-8:blocks.append([i])
    else:blocks[-1].append(i)
blocks=[b for b in blocks if np.linalg.norm(X[:,b])>1e-8];l=np.array([w[b[0]] for b in blocks]);N=ns['N'];r=ns['r'];theta=ns['theta'];n=np.arange(N);deg=np.r_[[len(b) for b in blocks[:2]],4,4]
T=[np.einsum('fa,fi,fj->aij',eigh(ns['P'+str(s)])[1][:,-4:],X,X) for s in [3,5]]
sh1=2*r*r*(1-np.cos(theta-2*np.pi*n/N));sh2=2*r*r*(1-np.cos(2*theta-2*np.pi*n/N));mass=np.sqrt(np.r_[l[:2],18,16][:,None]+[sh1,sh1,sh2,sh2]);G=np.array([[[np.linalg.norm(t[:,a][:,:,b])**2/4 for b in blocks[:2]] for a in blocks[:2]] for t in T]);print('G',G,'mass ranges',mass.min(1),mass.max(1))
# Common-gain benchmark: original half norms -> z=sqrt(2)x, y=sqrt(2)h; g=sqrt(2), contact c=1.
GG=[]
for t in T:
    B=np.array([np.einsum('ail,bjl->abij',t[:,blocks[0]][:,:,b],t[:,blocks[0]][:,:,b]).ravel() for b in blocks]);GG.append(B@B.T*(8/N)**2)
EL={}
for i in range(2):
    for j in range(2):
        B=np.array([np.einsum('aij,akl->ijkl',t[:,blocks[i]][:,:,blocks[j]],t[:,blocks[i]][:,:,blocks[j]]).ravel() for t in T]);EL[i,j]=B@B.T*(4/N)**2
print('elastic Grams',EL)
Q={g:leggauss(g) for g in [4,8,16,32]}
def angular(E,mi,mf,L,gram,contact,ng=8):
    E1,E2,E3,E4=E;assert abs(E1+E2-E3-E4)<1e-10
    p1,p2,p3,p4=np.sqrt(np.maximum(0,np.array([E1**2-mi**2,E2**2-mi**2,E3**2-mf**2,E4**2-mf**2])));lo=max(abs(p1-p2),abs(p3-p4));hi=min(p1+p2,p3+p4)
    if hi<=lo:return 0.
    x,b=Q[ng];P=(hi+lo)/2+(hi-lo)*x/2;z1=(P*P+p1*p1-p2*p2)/(2*P);z3=(P*P+p3*p3-p4*p4)/(2*P);perp=np.sqrt(np.maximum(0,p1*p1-z1*z1)*np.maximum(0,p3*p3-z3*z3))
    t=mi**2+mf**2-2*(E1*E3-z1[:,None]*z3[:,None]-perp[:,None]*np.cos(np.arange(2*ng)*np.pi/ng));assert t.max()<1e-8
    v=1/(L[None,None,:]-t[:,:,None]);v=1-2*v if contact else v
    return (hi-lo)/2*np.dot(b,np.einsum('pqi,ij,pqj->pq',v,gram,v).mean(1))
def network(h,emax,ng,elastic):
    bins={(s,k):range(int(mass[s,k]/h)+1,int(emax/h)+1) for s in range(4) for k in n};labels=[(s,k,j) for (s,k),bb in bins.items() for j in bb];lookup={a:i for i,a in enumerate(labels)};e=np.array([j*h for s,k,j in labels]);sp=np.array([s for s,k,j in labels]);clock=np.array([k for s,k,j in labels]);cap=deg[sp]*e*np.sqrt(e**2-mass[sp,clock]**2)*h/(2*np.pi**2)
    rx=[];ka=[];kind=[]
    def add(a,b,c,d,K,t):
        if K>0:rx.append((lookup[a],lookup[b],lookup[c],lookup[d] if d is not None else -1));ka.append(K);kind.append(t)
    for s in range(2):
        for k in n:
            M=mass[s+2,k]
            for m in n:
                t=(k-m)%N
                for a in range(2):
                    for b in range(2):
                        ma,mb=mass[a,m],mass[b,t]
                        if M<=ma+mb or G[s,a,b]<1e-12:continue
                        for ia in bins[a,m]:
                            for ib in bins[b,t]:
                                if ia+ib not in bins[s+2,k]:continue
                                A,B,H=ia*h,ib*h,(ia+ib)*h;P=np.sqrt(H*H-M*M);pa=np.sqrt(A*A-ma*ma);pb=np.sqrt(B*B-mb*mb)
                                if abs(pa-pb)<=P<=pa+pb:add((a,m,ia),(b,t,ib),(s+2,k,ia+ib),None,32*G[s,a,b]/N*h*h/(64*np.pi**3),0)
    m=int(np.argmin(mass[0]))
    for s in range(2):
        for k in n:
            for i in bins[s+2,k]:
                for j in bins[s+2,k]:
                    for a in range((i+j)//2-1,(i+j)//2+2):
                        b=i+j-a
                        if a not in bins[0,m] or b not in bins[0,m]:continue
                        v=angular(np.array([i,j,a,b])*h,mass[s+2,k],mass[0,m],l+sh1[(k-m)%N],GG[s],False,ng);add((s+2,k,i),(s+2,k,j),(0,m,a),(0,m,b),v*h**3/(256*np.pi**5),1)
    if elastic:
        species=[(s,k) for s in range(2) for k in n]
        for s,k in species:
            for t,m in species:
                for j in bins[s,k]:
                    for a,b in [(j,j),(j-1,j+1)]:
                        if a not in bins[t,m] or b not in bins[t,m] or (a==b and (s,k)>=(t,m)):continue
                        v=angular(np.array([j,j,a,b])*h,mass[s,k],mass[t,m],np.array([18,16])+sh2[(k+m)%N],EL[s,t],True,ng);add((s,k,j),(s,k,j),(t,m,a),(t,m,b),v*h**3/(256*np.pi**5),2)
    rx=np.array(rx);K=np.array(ka);kind=np.array(kind);rows=[];cols=[];data=[]
    for j,(a,b,c,d) in enumerate(rx):
        for i,v in ((a,-2),(b,-2),(c,2)) if d<0 else ((a,-1),(b,-1),(c,1),(d,1)):rows.append(i);cols.append(j);data.append(v)
    S=coo_matrix((data,(rows,cols)),shape=(len(e),len(rx)),dtype=np.int64).tocsr();S.eliminate_zeros();assert np.max(abs(np.rint(e/h).astype(np.int64)@S))==0
    used=np.asarray(abs(S).sum(1)).ravel()>0;print('grid',h,'elastic',elastic,'bins',len(e),'isolated',sum(~used),'channel counts',np.bincount(kind,minlength=3),'coefficient sums',np.bincount(kind,weights=K,minlength=3));remap=np.cumsum(used)-1
    return e[used],cap[used],sp[used],clock[used],S[used],np.where(rx<0,-1,remap[rx]),K,kind

def rank(S):
    A=(S@S.T).toarray();_,R,p=qr(A.astype(float),pivoting=True);n=int(np.sum(abs(np.diag(R))>1e-7));A=A[np.ix_(p[:n],p[:n])]%1009;r=0
    for j in range(n):
        ix=np.flatnonzero(A[r:,j])
        if len(ix):
            A[[r,r+ix[0]]]=A[[r+ix[0],r]];A[r]=(A[r]*pow(int(A[r,j]),-1,1009))%1009;A[r+1:]=(A[r+1:]-A[r+1:,j,None]*A[r])%1009;r+=1
    print('rank estimate, exact modular lower bound, n',n,r,S.shape[0]);return r

def run(h=1.,emax=8.,ng=8,elastic=True,integrate=True):
    e,c,s,k,S2,rx,K,kind=network(h,emax,ng,elastic);n=len(e);rk=rank(S2);S=S2*.5;a,b,d,f=rx.T;one=kind==0;two=~one;f=np.maximum(f,0)
    def flow(y):
        x=np.maximum(y/c,0);A=x[a];B=x[b];D=x[d];F=x[f];o=A*B-D*(1+A+B);o[two]=(A*B*(1+D+F)-D*F*(1+A+B))[two];return K*o
    def rhs(t,y):return S@flow(y)
    def jac(t,y):
        x=np.maximum(y/c,0);A=x[a];B=x[b];D=x[d];F=x[f];va=B-D;vb=A-D;vd=-(1+A+B);vf=np.zeros(len(K));va[two]=(B*(1+D+F)-D*F)[two];vb[two]=(A*(1+D+F)-D*F)[two];vd[two]=(A*B-F*(1+A+B))[two];vf[two]=(A*B-D*(1+A+B))[two];Jr=coo_matrix((np.r_[K*va/c[a],K*vb/c[b],K*vd/c[d],K*vf/c[f]],(np.tile(np.arange(len(K)),4),np.r_[a,b,d,f])),shape=(len(K),n)).tocsr();return S@Jr
    def ent(y):x=np.maximum(y/c,0);return np.sum(c*(xlogy(1+x,1+x)-xlogy(x,x)))
    def pop(y):return np.bincount(s,weights=y,minlength=4)
    def frac(y):p=pop(y);return p[3]/(p[2]+p[3])
    E=.05 # prepared initial energy density, not a selected physical datum
    def eq(T):return c/np.expm1(e/T)
    Te=brentq(lambda T:e@eq(T)-E,.02,10,xtol=1e-14);y=eq(Te);print('equilibrium',Te,pop(y),'p5',frac(y),'drift',max(abs(rhs(0,y))));assert max(abs(rhs(0,y)))<1e-15
    x=y/c;A=x[a];B=x[b];D=x[d];F=x[f];flux=np.where(one,K*A*B*(1+D),K*A*B*(1+D)*(1+F));H=1/(c*x*(1+x));M=(S.multiply(flux*np.where(one,1,2))@S.T).toarray();root=np.sqrt(H);eig=eigh(-root[:,None]*M*root[None,:],eigvals_only=True);J=jac(0,y).toarray();assert np.linalg.norm(J+M*H[None,:])/np.linalg.norm(J)<1e-10;print('linear eig endpoints',eig[0],eig[-5:])
    if rk!=n-1:return
    V=1/H;C=(np.diag(V)-np.outer(V*e,V*e)/(e@(V*e)))/2;err=np.linalg.norm(J@C+C@J.T+M)/np.linalg.norm(M);assert err<1e-9;print('noise covariance residual',err,'hidden covariance',C[np.ix_(s==2,s==3)].sum())
    if not integrate:return
    for j,ww in enumerate([[1,1,.01,.01],[.01,.01,1,.01],[.01,.01,.01,1]]):
        initial=y*np.array(ww)[s]*(1+.8*np.cos(2*np.pi*(k+5*j)/N));initial*=E/(e@initial);times=np.r_[0,np.geomspace(1e-2,1e18,60)]
        sol=solve_ivp(lambda t,z:rhs(t,z*y)/y,(0,times[-1]),initial/y,method='BDF',jac=lambda t,z:jac(t,z*y).multiply(y[None,:]).multiply(1/y[:,None]).tocsc(),rtol=2e-7,atol=1e-8,t_eval=times);assert sol.success;ys=sol.y*y[:,None];err=max(abs(e@ys-E));ss=np.array([ent(z) for z in ys.T]);assert err<1e-8 and min(np.diff(ss))>-1e-8 and ys.min()>-1e-12
        print('initial',j,'start/end p5',frac(initial),frac(ys[:,-1]),'energy err',err,'entropy gain',ss[-1]-ss[0],'max relative final difference',max(abs(sol.y[:,-1]-1)),'nfev',sol.nfev,flush=True)
if __name__=='__main__':
    for i,j in [(0,0),(0,1),(1,1)]:
        k,m=9,15;L=np.array([18,16])+sh2[(k+m)%N];mi,mf=mass[i,k],mass[j,m];E=np.array([5,5,4,6.]);a=angular(E,mi,mf,L,EL[i,j],True,8);b=angular(E,mi,mf,L,EL[i,j],True,32);rev=angular(E[[2,3,0,1]],mf,mi,L,EL[j,i],True,32);print('elastic quadrature',i,j,a,b,rev,'relative refinement',abs(a-b)/b);assert abs(rev-b)<1e-10 and abs(a-b)/b<1e-4
    run(1.,8.,8,False,False);run(1.,8.,8,True,True)
    if '--fine' in sys.argv:run(.5,8.,8,True,False)
    print('ALL PROGRAMMED ASSERTIONS PASSED')

"""
RESEARCH NOTE: NOV7 native contact-assisted all-clock relaxation.
Run 20261208T185223Z. Conditional candidate for manager independent replay; no gate closure.

PROVENANCE: original NOV7 research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 checked locally. Execute geometry prefix only, excluding Delta and eta definitions. STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00; leading RESEARCH_STATE 3de47410f083af14e172376f243d8af813c928ba; AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d. All seven named Dec8 source packages recovered and main report openings read; final_two native exchange section read. Library title search returned related notes rather than checkpoint ZIPs; earlier three attached backups accessible. Prior own 175101Z de5a39cb2cc5075566de44a078b35567848151b9 and 165623Z/155231Z/145418Z reports read; sibling hidden selector 183646Z d2ca52a5f56b6336d1204686cc86a30296c6e63d and spectral normalization 183658Z 66be90b8a049bbcb2cb334b8349980ec0fbb6f59 read. Not exhaustive historical/CI reconciliation. Prior one-clock kinetic model did not include elastic redistribution; prior pooled thermodynamic model assumed rapid thermalization. New mechanism uses actual contact-assisted elastic scattering to couple every winding and retained energy bin.

ASSUMPTIONS: conditional external canonical Lorentzian 3+1 time, 24-clock internal, complex scalar particles, weak tree kinetics, equal positive/negative sign distributions, polarization-independent occupation within each multiplet, molecular chaos. Two lowest active vertex branches external, all eight virtual, both hidden quartets, all 24 windings. Explicit reaction censoring and finite energy cutoff. No imposed bath temperature, external flux, measured input, fitted parameter or frozen odds. Original displayed NOV7 has a relative gain containing Delta and entropy feedback with target; both omitted, not derived. Common stripped unit gain is a benchmark only. With half-norm kinetic convention z=sqrt(2)x, y=sqrt(2)h, original cross term Re(y* h(z)) becomes sqrt(2) h* T(x,x)+h.c.; quarter-source contact becomes |T(x,x)|^2. Thus g=sqrt(2), c=1 in this continuation. Physical kinetic identification and units not selected.

NATIVE VERTEX: R=C Plinear, U eigenvectors of vertex block (D^2+Cbridge); T_s(a,i,j)=sum_f Q_s(f,a)(RU)(f,i)(RU)(f,j). G=||T||^2/4. Ordered polarization-summed squared cubic amplitude 32G/N. Clock conservation k=m+n mod24. Vertex masses a_i(m)^2=lambda_i+2r^2(1-cos(theta-2pi m/N)); hidden M_s(k)^2=mu_s+2r^2(1-cos(2theta-2pi k/N)), mu=(18,16). Conjugate states have opposite winding and charge, equal mass. Neutral annihilation H_s(k) anti-H_s(-k) -> v_0(m) anti-v_0(-m) has amplitude (8/N) sum_l B_l/(lambda_l+shift1(k-m)-t), B_l(a,b,i,j)=sum_{u in branch l} T_s(a,i,u)T_s(b,j,u). Prior one-clock kernel extended to all k, lowest-mass final winding.

NEW ELASTIC MECHANISM: x_i(k) anti-x_i(-k) -> x_j(m) anti-x_j(-m). One crossed charge-two history propagator at clock k+m mod24. Contact plus exchange amplitude, up to common sign, is (4/N) sum_s B_s[1-2/(M_s(k+m)^2-u)], B_s the product of two native T_s contracted over the hidden quartet, with incoming positive and outgoing anti at each vertex in all-incoming convention. Relative sign agrees with static Schur elimination c-g^2/M_s^2. Equal conjugate-pair masses give u=-|p +/- q|^2<=0 in CM, so no sequential pole. The squared amplitude uses Gram of B_s including interference. Three angular refinement and reciprocity tests agree within relative 2.06e-8; not a full all-channel quadrature error certificate.

COLLISION INTEGRALS: bin E_i=j*h, capacity c_i=d_i E_i sqrt(E_i^2-m_i^2) h/(2pi^2). Cutoff 8, h=1,.5 are regulator controls. All retained cubic channels with E_h=A+B and |p_a-p_b|<=P<=p_a+p_b; invariant integrated angular measure dA dB/(64pi^3) times ordered polarization-summed amplitude (includes unordered-pair 1/2). K=32G/N h^2/(64pi^3). Neutral pairs K=h^3/(256pi^5) integral_lo^hi dP average_az |A(u)|^2, lo=max(|p1-p2|,|p3-p4|), hi=min(p1+p2,p3+p4). With z1=(P^2+p1^2-p2^2)/(2P), z3 similarly, u=mi^2+mf^2-2(E1E3-z1z3 +/- p_perp q_perp cos az). Gauss P, periodic azimuth quadrature. Hermiticity and energy-momentum constraint give same coefficient for inverse. Restrict neutral annihilation to same-sector conjugates, balanced final shells and adjacent splits at lowest daughter winding. Elastic includes all retained vertex clock pairs with equal input energy, equal or adjacent-split final energy. Equal split counted once per reversible pair; unequal split is sign-averaged symmetrized subset (not all charge-labeled rates). Energy and total winding mod24 conserved per reaction; neutral sign symmetry. This is a censored Galerkin model, not full continuum kinetic theory.

AUTONOMOUS RATE EQUATIONS: f=y/c. S columns (-1,-1,+1) for creation, (-1/2,-1/2,+1/2,+1/2) for sign-averaged pairs. Net creation K[f_a f_b-f_h(1+f_a+f_b)]. Pair net forward K[f_a f_b(1+f_c+f_d)-f_c f_d(1+f_a+f_b)]. Duplicate labels add. y'=S R(y). Nonnegative orthant invariant, exact integer energy bin ledger e^T S=0. Entropy S_B=sum c_i[(1+f_i)ln(1+f_i)-f_i ln f_i] strictly concave. Forward/reverse log affinity = S_r^T grad S_B for creation, 2 S_r^T grad S_B for pairs; so dS_B/dt>=0, zero at positive detailed balance. When rank(S)=n-1, energy spans left nullspace, log((1+f)/f)=beta e; unique positive equilibrium for each E, beta solved from E not prescribed. J=-M H with H=diag(1/(c f(1+f))), M=S diag(R_eq*[1,2]) S^T. Similar symmetric matrix -H^1/2 M H^1/2 strictly negative on fixed-energy tangent: local exponential stability, not proof of global boundary persistence. Independent reaction-jump linear-noise covariance (per inverse volume) C=[H^-1-H^-1 e(e^T H^-1 e)^-1 e^T H^-1]/2; JC+CJ^T+M=0. Classical connected covariance, not native quantum correlation.

EXECUTED: coarse control without elastic mechanism 94 isolated of 499 bins; with contact no isolated bins, exact rank 498 of 499. Fine all 946 active, exact rank 945. Rank proof: pivoted QR merely selects principal minor of integer (2S)(2S)^T, exact modular elimination nonzero determinant mod prime 1009 gives lower bound, energy vector upper bound. Numerically derived channel support, not algebraically certified thresholds. Thus actual contact-assisted redistribution produces strict local attraction throughout retained clock/energy bins without an imposed fast-mixing closure. Prepared E=.05 per sign is a control, not selected by geometry. Coarse equilibrium p5=.5477091197906914; fine .606761540929562; odds not converged. Three coarse BDF integrations from vertex/P3/P5 dominated nonuniform clock states reach relative occupation error <=3.02e-11, energy error <=1.74e-13, entropy nondecreasing within tolerance. No rate rescaling, only coordinate scaling. Earlier 1e15 horizon insufficient; max final relative errors 2.67015131822592,3.337717125845633,.08983849004249389, recorded privately. Increased time to 1e18, not altered dynamics; fine full ODE not run. No universal physical asymmetry, no independent validation.

REPRODUCE: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > /tmp/nov7.py
OPENBLAS_NUM_THREADS=1 python -u certificate.py /tmp/nov7.py --fine
Python, NumPy, SciPy, git. The executable prefix was locally run (blob cb8238f105bc05d008a792190fee9125f826db33); notes appended for publication. Earlier horizon-only blob 29190cc0f63d5a2727f501708f983a3733fdb522. Exact final stdout follows. No fresh CI, no manager review, no physical gate closure. Next: full charge-labeled winding and momentum resolved collisions, finite native spatial regulator, and contact-assisted coherent pair transport using sibling continuum bright projection, including dynamic clock backreaction. Do not substitute prepared energy or imposed flux for native selection. No RH work, no original source changes.

G [[[1.88089170e-03 1.12339812e+00]
  [1.12339812e+00 1.65363088e-02]]

 [[1.62398809e-01 7.54990791e-04]
  [7.54990791e-04 3.40158002e-06]]] mass ranges [1.41511781 1.54383021 4.24384598 4.00127839] [2.70929224 2.77868993 4.8303824  4.61872213]
elastic Grams {(0, 0): array([[4.18472411e-07, 5.89844788e-06],
       [5.89844788e-06, 2.93192094e-03]]), (0, 1): array([[1.40300083e-01, 1.88551565e-05],
       [1.88551565e-05, 6.60580450e-08]]), (1, 0): array([[1.40300083e-01, 1.88551565e-05],
       [1.88551565e-05, 6.60580450e-08]]), (1, 1): array([[4.27554170e-05, 6.57889795e-09],
       [6.57889795e-09, 1.29438435e-12]])}
elastic quadrature 0 0 0.01781291941368099 0.017812919047464317 0.017812919047464317 relative refinement 2.0559048777766104e-08
elastic quadrature 0 1 0.8407560599811962 0.8407560529240177 0.8407560529240184 relative refinement 8.393847993953733e-09
elastic quadrature 1 1 0.0002560012714599844 0.0002560012688392333 0.0002560012688392333 relative refinement 1.0237258070204978e-08
grid 1.0 elastic False bins 499 isolated 94 channel counts [24588  2112     0] coefficient sums [5.44236773e+00 1.15524407e-04 0.00000000e+00]
rank estimate, exact modular lower bound, n 404 404 405
equilibrium 0.3210325547881222 [1.44959221e-02 7.35236474e-03 9.41758831e-06 1.14043829e-05] p5 0.547709089152139 drift 2.2982982355940673e-24
linear eig endpoints -0.0209871663703178 [-2.01972781e-07 -4.89261759e-13 -4.35270349e-14 -2.65311594e-16
 -4.91100297e-19]
noise covariance residual 4.099520149932082e-15 hidden covariance -1.1609572820670548e-08
grid 1.0 elastic True bins 499 isolated 0 channel counts [24588  2112 16965] coefficient sums [5.44236773e+00 1.15524407e-04 1.12394314e-01]
rank estimate, exact modular lower bound, n 498 498 499
equilibrium 0.32103159934837766 [1.44957137e-02 7.35226805e-03 9.41714246e-06 1.14038444e-05] p5 0.5477091197906914 drift 1.4909591488134124e-24
linear eig endpoints -0.020987165470218838 [-1.09870241e-13 -1.09821637e-13 -1.09215599e-13 -2.72146554e-16
 -8.41567713e-19]
noise covariance residual 5.953400222191652e-15 hidden covariance -1.1607985868550528e-08
initial 0 start/end p5 0.5468430185799382 0.5477091197907243 energy err 1.73451530915969e-13 entropy gain 0.004550000124892567 max relative final difference 3.0172309095632954e-11 nfev 1688
initial 1 start/end p5 0.01154541998381826 0.5477091197906934 energy err 2.2225277174214852e-14 entropy gain 0.010688614223816645 max relative final difference 8.696376951888851e-13 nfev 1931
initial 2 start/end p5 0.9916760067123506 0.547709119790676 energy err 3.391731340229853e-14 entropy gain 0.0052578425508462145 max relative final difference 1.2189360631964519e-11 nfev 1427
grid 0.5 elastic True bins 946 isolated 0 channel counts [83296  8120 35943] coefficient sums [4.59638281e+00 5.60755743e-05 3.14840042e-02]
rank estimate, exact modular lower bound, n 945 945 946
equilibrium 0.3257606780451225 [1.49532040e-02 6.48209879e-03 1.36743535e-05 2.10993396e-05] p5 0.606761540929562 drift 2.4533360528605245e-24
linear eig endpoints -0.016321280836424805 [-2.39716580e-15 -2.39553898e-15 -1.81440062e-15 -6.20680561e-16
 -1.98386327e-19]
noise covariance residual 9.185872939845498e-15 hidden covariance -2.7694005643654667e-08
ALL PROGRAMMED ASSERTIONS PASSED
"""
