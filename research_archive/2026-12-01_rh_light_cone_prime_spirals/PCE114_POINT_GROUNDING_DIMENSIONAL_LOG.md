# PCE114 — dimension-selected logarithmic softness without graded materials: point grounding and receiver-dependent compliance
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic finite-model identities and asymptotics, local numerical certificate. P1/G1 OPEN. Manager audit requested. Resume PCE113 (36571922): its prescribed w_i=sqrt(i) and trace dominance are not autonomous. Here homogeneous nearest-neighbor reciprocal springs on a periodic two-dimensional lattice generate a logarithmic correction from spatial dimensionality and one fixed local support, not an imposed graded profile. Root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd inspected, prior PCE113 read in full. BOARD f420bad6 searched for point support, capacity, pseudoinverse, radial and lever terms; earlier hyperbolic collar capacity model is a different bottleneck, M117 different junction counting. CONE_ENERGY tail inspected; prior rotor inertia sensitivity is related but distinct. Latest unrelated Cathedral CI run 47673254742 at 16:54:05Z (f5c2808) does not certify this work. Full historical transcripts, all auxiliary files and exact literature priority not reconciled. Related established random-walk torus capacity/recurrence literature: https://doi.org/10.4007/annals.2004.160.433 (cover times, abstract checked; not this exact mechanical identity). No priority claim. No historical files or gates changed.

## Physical system
A periodic d-dimensional cubic spring network of side L>=3, N=L^d equal masses m, equal positive edge stiffness K (scalar displacements q), one spring of stiffness K*kappa from vertex o to a fixed support. H=m sum(qdot^2)/2+K[sum_edges(q_i-q_j)^2+kappa*q_o^2]/2. Positive conserved energy; after release no drive or feedback. Periodic connectivity is prescribed, as is one support; no graded coefficients or prime frequencies. Local internal force pairs are reciprocal, support exchanges force but does no work. Dimensionless squared frequencies lambda are eigenvalues of B=A+kappa e_o e_o^T, A ungrounded graph Laplacian; physical omega=sqrt(K/m)*sqrt(lambda). Let e=ones/sqrt(N), G=A^+ (inverse on mean-zero subspace), g=G_oo. These definitions also apply to any connected positively weighted finite graph with uniform masses.

## Exact static observable and signed spectral partition
The inverse C=B^-1 has C_ij=G_ij-G_io-G_oj+g+1/kappa. Verify A G=I-ee^T, A ones=0, and C_oj=1/kappa, so BC=I. Consequently tr C=tr G+N(g+1/kappa), whereas uniform-force response e^T C e=N(g+1/kappa). Divide both by K for physical compliance. With transitive graph, tr G=Ng. These two independent measurements need not be dominated by the same fraction of soft-mode response.
Let lambda be the smallest eigenvalue of B and u its normalized positive mode (irreducible symmetric M-matrix), p=|e^T u|². For the homogeneous torus, Fourier eigenvalues of A are mu_k=4 sum_j sin²(pi*k_j/L), k in {0,...,L-1}^d, with constant mode zero. Matrix determinant lemma, or Fourier component equations, gives the unique root in (0,mu_min_nonzero):
1/lambda=N/kappa+sum_{k!=0} 1/(mu_k-lambda).
Indeed the function lambda*(N/kappa+sum 1/(mu-lambda)) increases strictly from zero to infinity; eigenvalue interlacing or positivity identifies the lowest root. Every Fourier component magnitude relative to the constant component is lambda/(mu_k-lambda). Thus p=1/[1+sum (lambda/(mu_k-lambda))²]. The soft-mode share of total compliance F=1/[lambda*tr C], of uniform force compliance U=p/[lambda*e^T C e]. The derivative with respect to support stiffness is d log omega/d log kappa=kappa*u_o²/(2 lambda)=N*p*lambda/(2 kappa), since sum of B u=lambda u implies kappa*u_o=lambda*sqrt(N)*e^T u. This last identity holds on any connected weighted graph, without Fourier symmetry. It is a direct mechanical intervention observable.

## Dimension-selected logarithm, no arithmetic input
For d=2 the torus Green diagonal g=(1/N)sum_{k!=0}1/mu_k=(log L)/(2pi)+O(1). Proof: center the integer wavevectors in a symmetric representative square; in |k|<=L/4, Taylor and sin lower bounds give 1/mu_k=L²/(4pi²|k|²)+O(1) uniformly, while outer wavevectors contribute O(1) to g. Compare the sum of |k|^-2 over the inner disk to the integral over unit cells: beyond radius 2 the gradient bound O(|k|^-3) makes the discrepancy summable over annuli, and the boundary cells contribute O(1); integral 2pi log L+O(1). For d=3 the same Green sum tends to the finite positive integral g3=integral_[0,1]^3 [4 sum sin²(pi x_j)]^-1 dx: the singular radius eta region contributes O(eta) both discretely (shell counts O(r²)) and continuously; away from it ordinary Riemann convergence applies. In both dimensions gap mu_1=Theta(L^-2); lambda<=lambda0=1/[N(g+1/kappa)] from secular equation. Therefore lambda/mu_1 ->0 for any fixed kappa>0, and
lambda/lambda0 ->1
by sandwiching each reciprocal in the secular sum between 1/mu and (1/mu)/(1-lambda/mu_1). Also p->1 since mean-zero energy >=mu_1*(1-p) and total quadratic energy lambda; hence U->1. In d=2, F->1/2, not 1, and sensitivity ->0. In d=3 F->(g3+1/kappa)/(2*g3+1/kappa) and sensitivity ->1/[2(1+kappa*g3)]. In 2D the physical lowest frequency is asymptotic to sqrt(K/m)*sqrt(2pi)/(L sqrt(log L)), with L a dimensionless lattice count. This critical correction arises from ordinary two-dimensional Green recurrence, not from logarithmic prime modes. Contrast with PCE113: both have the same size-log frequency shape when using radial length L rather than number of sites, but total trace dominance differs (1/2 here, 1 there). Constant-mode receiver sees almost all uniform-force static compliance, not all local compliance. For d=1 no separated scale lambda/mu_1->0 is asserted: g grows linearly, not logarithmically (sum csc² gives (L²-1)/(12L)); numerics show p approaching about .811.

Matched-inventory physical control: distribute the same total grounding stiffness kappa uniformly across N sites. Bdist=A+(kappa/N)I then its exact lowest eigenvalue is kappa/N, its uniform force compliance N/kappa, and support stiffness log slope is 1/2, for any weighted connected graph. Single point support gives strictly lower lowest eigenvalue (constant test vector not eigenvector). In 2D the point/uniform frequency ratio tends to zero as sqrt(2pi/(kappa log L)), despite equal material and grounding inventory. No frequency tuning or fitted constants. For bounded positive random and smooth power-profile bond stiffnesses, forms c A0<=A<=C A0 imply c' B0<=B<=C' B0 with c'=min(c,1), C'=max(C,1); lowest frequency retains order 1/(L sqrt(log L)), and ungrounded gap remains order L^-2, so p->1. Exact homogeneous prefactor and F limit need not hold in heterogeneous samples. This is an exact scoped alternative explanation, not a broad falsification of RH as physics.

## Independent experimental prediction
Fabricate scalar periodic spring networks with a localized support and matched uniformly distributed grounding stiffness; compare L, spatial dimension and independently measured support stiffness. Release near uniform displacement to see the collective soft frequency, also measure uniform-force compliance and sum of local static point-force compliances. In 2D at fixed support stiffness the former becomes single-mode dominated, the latter only half; localized-support stiffness sensitivity decreases while uniform support sensitivity stays 1/2. Finite-size convergence is logarithmically slow; don't fit the asymptotic coefficient to small networks. Real support inertia, loss, anisotropy, periodic connections and other polarizations require calibration. No autonomous topology/support creation, no laboratory measurement, no full spectral hierarchy or arithmetic connection; spatial dimension and topology were chosen by investigator.

## Executed certificate
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pce114.py, final exit 0. 51 homogeneous secular-root cases (d=1,2,3, three support strengths, up to L=4096,1024,96 respectively), 27 independent dense graph cases (three dimensions, three bond arrangements, three support strengths) with 54 finite-difference support stiffness eigenvalue solves and 27 distributed-support checks, 20 sparse large-cell controls. All assertions passed. Max secular equation residual 3.1633584640644585e-12, max dense identity/sensitivity discrepancy 5.807826108927827e-9, max sparse relative eigen-equation residual 2.7092162757789414e-10. At 2D L=1024 kappa=1: g=1.15194361, g/log L=.16619033 (limit .15915494), lambda=4.42795975e-7, p=.99915165, F=.65188533, U=.99999297, support slope=.23195567. At kappa=10 same L, F=.52210176, U=.99996656, slope=.03973761. At 3D L=96 kappa=1 F=.83316554, p=.999999255; at 1D L=4096 kappa=1 F=.60822415, p=.811359057. At L=128 kappa=1, lambda*N*log L for uniform 2.66136505, three random samples 2.57680611,2.58581434,2.62688800, smooth power 2.00095922; p>.9986 in all five. Random seed, profile exponent, stiffness values, sizes and tolerances chosen as controls, not fit. No independent audit, interval enclosure or fresh CI. Sparse calculations use actual physical weighted Laplacians, not synthetic named Cathedral operators.

## Executed replay
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh

def homogeneous(d,L,k):
    a=4*np.sin(np.pi*np.arange(L)/L)**2
    mu=np.zeros((L,)*d)
    for j in range(d):
        sh=[1]*d;sh[j]=L;mu+=a.reshape(sh)
    mu=mu.ravel()[1:];N=L**d;gap=mu.min();g=np.sum(1/mu)/N
    fun=lambda x: x*(gap*N/k+np.sum(gap/(mu-x*gap)))-1
    x=brentq(fun,0,1-1e-10,xtol=5e-15);lam=x*gap
    w=1/(1+np.sum((lam/(mu-lam))**2));trace=N*(1/k+2*g)
    f=1/(lam*trace);u=w/lam/(N*(1/k+g));pred=1/(N*(1/k+g));sens=N*w*lam/(2*k)
    assert 0<w<=1 and 0<f<=1 and 0<u<=1+1e-10 and lam<=pred*(1+1e-10)
    return np.array([lam,g,w,f,u,sens,pred,abs(fun(x))])

def graph(d,L,typ,seed=114):
    ids=np.arange(L**d).reshape((L,)*d);N=ids.size;rng=np.random.default_rng(seed)
    u=np.tile(ids.ravel(),d);v=np.concatenate([np.roll(ids,-1,axis=j).ravel() for j in range(d)])
    if typ=='uniform':w=np.ones(len(u))
    elif typ=='random':w=rng.uniform(.5,1.5,len(u))
    elif typ=='power':
        rr=np.sqrt(sum(np.minimum(a,L-a)**2 for a in np.indices(ids.shape))).ravel()
        w=.5+np.tile((rr/(L/2*np.sqrt(d)))**1.5,d)
    w=w/w.mean()
    return coo_matrix((np.r_[w,w,-w,-w],(np.r_[u,v,u,v],np.r_[u,v,v,u])),shape=(N,N)).tocsr()

err=0;cases=0
for d,ls in [(1,[16,64,256,1024,4096]),(2,[16,32,64,128,256,512,1024]),(3,[8,16,32,64,96])]:
    for L in ls:
        for k in [.1,1.,10.]:
            r=homogeneous(d,L,k);cases+=1;err=max(err,r[-1])
            if k==1 and L==ls[-1]: print('large',d,L,r,'g/logL',r[1]/np.log(L),'lambda*N*logL',r[0]*L**d*np.log(L))
            if d==2 and L==ls[-1]: print('2d pin sensitivity',k,r[5],'trace fraction',r[3],'uniform fraction',r[4])
print('secular cases',cases,'max root residual',err)
assert abs(homogeneous(2,1024,1)[1]/np.log(1024)-1/(2*np.pi))<.02
assert homogeneous(2,1024,1)[2]>.99
assert homogeneous(3,96,1)[2]>.99
maxerr=0;count=0
for d,L in [(1,24),(2,12),(3,6)]:
    N=L**d;e=np.ones(N)/np.sqrt(N)
    for typ in ['uniform','random','power']:
        A=graph(d,L,typ).toarray();z,V=eigh(A);G=(V[:,1:]/z[1:])@V[:,1:].T
        for k in [.1,1.,10.]:
            B=A.copy();B[0,0]+=k;v,U=eigh(B);C=np.linalg.inv(B);g=G[0,0]
            C2=G-G[:,[0]]-G[[0],:]+g+1/k
            f=1/(v[0]*np.trace(C));p=(e@U[:,0])**2;uf=p/v[0]/(e@C@e)
            h=1e-4;Bp=B.copy();Bm=B.copy();Bp[0,0]+=k*np.expm1(h);Bm[0,0]+=k*np.expm1(-h)
            deriv=(np.log(eigh(Bp,subset_by_index=[0,0],eigvals_only=True)[0])-np.log(eigh(Bm,subset_by_index=[0,0],eigvals_only=True)[0]))/(4*h)
            errors=[np.linalg.norm(C-C2)/np.linalg.norm(C),abs(e@C@e/(N*(g+1/k))-1),abs(deriv-k*U[0,0]**2/(2*v[0])),abs(deriv-N*p*v[0]/(2*k))]
            if typ=='uniform':
                r=homogeneous(d,L,k);errors.extend(abs(np.array([v[0],g,p,f,uf,deriv])-r[:6]))
            maxerr=max(maxerr,*errors);assert max(errors)<2e-6,errors
            lam_dist=eigh(A+np.eye(N)*k/N,subset_by_index=[0,0],eigvals_only=True)[0]
            assert abs(lam_dist/(k/N)-1)<1e-8 and v[0]<lam_dist
            count+=1
            if k==1: print('dense',d,L,typ,'lambda,overlap,trace,uniform,sensitivity',v[0],p,f,uf,deriv)
print('dense cases',count,'max identity error',maxerr)
count=0;maxres=0
for L in [16,32,64,128]:
    N=L**2
    for typ in ['uniform','random','power']:
        for seed in ([114,115,116] if typ=='random' else [114]):
            A=graph(2,L,typ,seed);A=A+diags(np.r_[1.,np.zeros(N-1)]);v,U=eigsh(A,k=1,which='SA',tol=1e-10,v0=np.ones(N));lam=v[0];u=U[:,0];res=np.linalg.norm(A@u-lam*u)/lam;maxres=max(maxres,res);count+=1
            p=u.sum()**2/N;assert res<1e-6 and lam<1/N and p>.85
            print('sparse',L,typ,seed,'lambda*N*logL',lam*N*np.log(L),'overlap',p)
print('sparse cases',count,'max residual',maxres)
~~~

RESUME HERE: manager audit requested of Green identity, two compliance fractions, and comparison with PCE113. The exact half exponent and logarithm are now independently explained by standard recurrence in a homogeneous geometric medium, not selected by arithmetic. Next investigate whether a local, reciprocal dynamically mobile support can generate a nontrivial measured frequency hierarchy without a prescribed distribution; distinguish translation Goldstone motion from physical relative oscillations and respect M118 contact topology lane. No user notification unless substantial RH-specific discovery or decisive broad falsification.
