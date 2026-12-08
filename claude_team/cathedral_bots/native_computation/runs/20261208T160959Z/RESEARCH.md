# Candidate: positive interacting NOV7 Euclidean transfer and neutral vacuum
Run 20261208T160959Z. Conditional model construction, local executed numerical diagnostics, manager reproduction requested; no gate closure or promotion. No RH work.

## Constructive operator
The previous first-order bosonic quantization (native_computation 150815Z) has an empty Q=0 vacuum and cannot produce vacuum fluctuations. Instead use the actual NOV7 geometric energy on its fixed positive-mode quotient, with 143 positive complex geometry modes and 62 positive history modes, and its rank-eight source portal. This uses the edge b2 b2^T term from geom_energy (not D^2 on edge cochains). Exclude spatial null modes independent of clock holonomy; this quotient is a hypothesis and is not inferred from Gauss law. Use the polynomial NOV7 energy with both source gains set to one, omit its frozen-rail entropy term, and adopt the flat Lebesgue Euclidean weight exp(-S). These choices are exposed as NEW hypotheses: unit action scale, unit source gains, quotient, and interpretation of clock as Euclidean transfer steps. None is a proof of the original physical normalization. No measured inputs, Delta-dependent gain, target or fitting enters the constructed operator.

Let z in C^143 and y in C^62 be the coordinates after orthogonal projection, L and H the original positive stiffnesses, h(z)=U_h (P3+P5)(C Plinear v(z))^2 with pointwise square. Let V(z,y)=z* L z/2+y* H y/2-Re(y* h)+||h||^2/4. The original H energies on h are 18 and 16. Thus completion of the square gives V=z*Lz/2+(y-H^-1 h)*H(y-H^-1 h)/2+h*(I/4-H^-1/2)h, with the last coefficient at least 7/32 on im h. This proves integrability of exp(-V), boundedness below and a genuine stable interacting positive transfer (not just a static Schur minimum). For X=(z,y), define T(X',X)=exp[-V(X')/2 - r^2||X'-X||^2/2 - V(X)/2], with r=pi/e as in NOV7. Gaussian convolution is a positive operator by Fourier transform. Factor T=M exp(a Laplacian) M times a positive normalization, M=exp(-V/2), a=1/(2r^2). Splitting convolution into two equal Gaussian heat kernels makes each half-factor Hilbert-Schmidt since integral exp(-V) is finite. Hence T is positive trace class and injective. Strict positivity of its integral kernel gives a simple largest eigenvalue lambda0>0 with strictly positive eigenfunction, by the positivity-improving compact-operator theorem (or the absolute-value Rayleigh argument). The remaining eigenvalues are strictly below lambda0. Define the dimensionless generator Htr=-log(T/lambda0) by spectral calculus. It has a unique normalized gapped vacuum in this finite-cell coordinate theory; no particle-number truncation forces it to be empty. This is a theorem for the specified Euclidean construction; it does not prove physical time, charge units or Q161 identification.

The common phase action z -> exp(i alpha) z, y -> exp(2i alpha) y leaves V and the Gaussian invariant. T commutes with the unitary U_alpha, its positive unique vacuum is phase invariant, and the integer charge Q is conserved by Htr. A compact temporal link enters by replacing X with U_theta X in the Gaussian. The N-link partition function is exactly Z(Phi)=Tr(T^N U_Phi) (up to the sign convention of the twist), Phi=sum theta. Haar integration projects onto the total-charge-zero sector: integral Z(Phi) dPhi/(2pi)=Tr(T^N P_Q=0). This implements the single temporal gauge constraint; no propagating spatial gauge field has been constructed. Charge-sector trace weights are nonnegative, so Z(Phi)<=Z(0), and strict inequality holds except multiples of 2pi because charge-one eigenstates have nonzero trace weight. Thus the effective holonomy energy is minimized at zero for this model. This does not select the frozen golden holonomy, but is an explicit dynamically selected gauge-invariant vacuum rather than a prescribed nonflat background. The density fluctuations below are nonzero in that vacuum. No independent review of this proof yet.

## Exact small truncation and resolution
Choose a single vertex ray from the fixed eight harmonic columns by largest norm of projected squared source, with rounded tie-break smallest index; choose history ray parallel to that source. This Galerkin slice is not claimed invariant under all original dynamics, and selects P5 only. Numerical lv=4.297872340425539, lh=16, source gain g=0.5477225575051662. N=1 integrates the hidden ray exactly, giving radial integral I=int_0^infty exp[-lv*t/2-g^2(1/4-1/(2lh))*t^2]dt. Independent quadrature and 400000 exponential proposal samples agree within two MC standard errors on mean |a|^2: .4420259427 versus .4430337103 ± .0006457504. The latter is not interval certified. Two-complex-coordinate transfer evaluated by tensor-product Gauss-Hermite Nyström at n=6,8,10,12 per real coordinate; dimension 20736 at n=12. Independent direct transfer propagation (no low-spectrum truncation) checks correlator ratios at t=11,12 against eigenvalues. At n=12, vertex gap 1.6374033352, hidden gap 2.6293267748 (direct ratio 2.6293273457), neutral density gap 3.2977133124. n=10 to 12 shifts <3.1e-5 for these gaps. Free control vertex gap 1.6131134581 (analytic arcosh(1+lv/(2r^2))), hidden 2.6323764323, density 3.2262344959. Nonzero interaction shifts arise with no target. These are Euclidean matter correlation poles in the slice, not a photon pole or physical energy in SI units. Finite Cartesian quadrature breaks exact continuous rotational symmetry; analytic symmetry is of the continuum operator, not of each discretized matrix. Ground eigen-residual tested; no rigorous quadrature enclosure.

## Full-cell nonlinear integration and connected currents
Integrate all y exactly at fixed z for any temporal holonomy. In momentum k, let C_k=Vportal* [L+r^2 ell_1(k)]^-1 Vportal, ell_q(k)=2-2cos(k-q Phi/N). The eight-dimensional portal x has Gaussian covariance C_k in each real coordinate; eliminate inactive Gaussian modes exactly by determinants. h_j=(P3+P5)(C_ico I_ico x_j)^2, in face coordinates, and the effective quartic is sum_k,p ||h_p(k)||^2 [1/4-1/(2(E_p+r^2 ell_2(k)))]. This expression is positive and nonlocal in clock time. Whiten x via positive C_k^(1/2), giving base standard real and imaginary normal w. Full action in w has Gaussian norm/2 plus Vquartic. First use independent Gaussian importance sampling N=2,4,8, two seeds, 24000 draws each. At N=12 ESS was 75.66 (<predeclared 100), so initial run stopped and no large-ring importance result claimed. Repaired with independent 16-chain HMC, analytic complex gradient checked by directional central differences, symmetric split exact Gaussian rotation and quartic kicks, reversible map checked, Metropolis correction. 28800 production samples for N=2,4,8, 14400 for N=12 and twice N=24, 7200 each for golden holonomy and conversion-off N=24 controls, after 300 burn-in updates per chain. Acceptance 98.2-99.5%. No tuning to any physical output. Chain standard errors are empirical (not rigorous confidence intervals; autocorrelation and finite-chain bias may remain).

Connected current: for free energy F=-log Z, F''(Phi)=E[S'']-Var(S') at fixed original field, where S' is the conserved uniform twist current divided by N. Exact conditional integration gives marginal effective action S_m(x)=F0+log det C + x*C^-1*x/2+Vquartic; F0 is sum log eigenvalues of all free geometry and history matrices, and log det C sums over k. Then S_m'=E[S_full'|x], S_m''=E[S_full''|x]-Var(S_full'|x). Law of total variance recovers the full connected response without dropping seagull or spectator contributions. Independent pathwise change of variables yields F''=F0''+E[Vquartic'']-Var(Vquartic') at fixed whitened w. Computed both by finite differences with flux step .02, plus direct free-energy perturbation on the same HMC samples. At N=2,4,8 pathwise results 18.2906200,1.03083428,.0201602908. The fixed-x estimates 18.2925373,1.02785183,.0188050410 agree at roughly 1-2 combined chain standard errors. N=24 estimates fluctuate within MC errors, so no resolved nonzero long-ring holonomy stiffness; the response is not a spatial photon pole. The exact analytic trace argument establishes sign of the exact zero-flux curvature, not its tiny numerical size. For N=12 pathwise estimate .00064869 and score .00213053 (roughly 1.9 SE discrepancy); finite difference discretization not fully assessed. Pathwise and free-energy finite differences agree closely but use same samples, hence not independent MC replication.

At N=24 zero flux, P5 fraction of *source-induced squared conditional mean* .182108359 (SE .000257217), independently .182317150 (SE .000259726). Full hidden squared field amplitude P5 fraction .521725726 and .521731348, including rank-four Gaussian variance 8/(E_p+r^2 ell_2). These are classical Euclidean field intensities, not a normalized hidden quantum density operator or a derived NESS. Golden control gives .182257847 and .521727411 within noise. Removing conversion while retaining quartic sets induced means identically zero; full fraction .525896442, so actual native cubic interaction produces a measurable shift. Connected portal density variance ~.620 and one-step covariance ~.0235; higher lags not well resolved, no full-cell spectral gap fitted from them. No alpha, hidden rail, continuum or gauge pole claimed.

## Next executable repair
Construct the two-spatial-cell transfer using the original Q96 conjugate charges and Q125 transport, with the actual v61 spatial-link current. Keep transfer positivity and local Gauss projection explicit; compute transverse connected correlator by exact gauge-link Haar integration in a small charge-neutral truncation, then compare against the above temporal-only Ward estimator. Derive the charge and relative spatial/temporal coefficients from native geometry rather than append an arbitrary hopping normalization. This is a distinct constructive path toward the interacting Q161 observable, not another Gaussian rescaling. Full nonflat Q161 compact vacuum work belongs to gauge_pole sibling. No claim of completed 528-link solver.

## Provenance and reproduction
Original NOV7 source path research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py, previous branch blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd, unchanged from Dec8 original-action package. Execute geometry prefix only. NumPy and SciPy. Save code below as solver.py. Run OPENBLAS_NUM_THREADS=1 python -u solver.py PATH_TO_NOV7_SOURCE ; then same with --large ; then --controls. Small and large runs first timed out after completing recorded subsets; final script splits them into separate commands without changing completed numerical methods. The control initially hit scalar broadcasting error, repaired and rerun exit 0. Initial importance failure and timeout receipts kept in private checkpoint; published outputs are completed records. Full replay of the final three commands has not been performed end-to-end; small/large code was executed before adding command split and a control-only zero-source fix. No CI claims.

STATE blob dd68baf057d534da9f1b36a4f01bb2ca747f2c00 and leading RESEARCH_STATE 91e1c96fdf5cc470174397d83fde377bc05685fd, AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d and compute acceleration 4107762f38fb4e83a1fdc84644a709bf345456b4 read. All seven named Dec8 packages materialized; report openings, original OCT28/NOV7 functions and final_two exchange/charge source read; not every historical test rerun. Prior native computation 150815Z and gauge_pole 152023Z private checkpoint reports read, source_interactions 151653Z GitHub blob 93386d2b2f68e6b4d0e1218973d1dfb29ffbfa7f read. Gauge-pole sibling direct guessed REPORT.md path returned 404, private checkpoint available instead. Worker title search empty, Library list succeeded. Full historical queue and CI reconciliation incomplete. New construction differs from the previous number-conserving Fock truncation, and no existing reviewed physical conclusion is overwritten. Manager independent validation pending. No user-facing result requested absent manager-validated gate closure.

## Executable source

```python
"""NOV7 positive Euclidean transfer hypothesis. No frozen hidden rail used.
Run: OPENBLAS_NUM_THREADS=1 python solver.py original_NOV7.py
Requires numpy scipy. All real-coordinate integration uses flat Lebesgue measure.
"""
import sys, hashlib
import numpy as np
from scipy.linalg import eigh
from scipy.special import roots_hermite, logsumexp
from scipy.sparse.linalg import LinearOperator, eigsh
from scipy.integrate import quad
src=open(sys.argv[1],'rb').read()
# Execute original geometry prefix, before entropy/rail enters any action.
d={};exec(src.decode().split('def hidden_source(v50):')[0],d)
print('source SHA256',hashlib.sha256(src).hexdigest())
r=d['r']; r2=r*r; P3=d['P3'];P5=d['P5']; C=d['C'];I=d['Iico']; E=d['Eglobal'];N0=d['N'];print('r2',r2)
L=d['Cbridge'].copy();V=np.zeros((190,8))
for g in d['geom'].values():
    o=g['offset']; n,e,f=g['V'],g['E'],g['F']; j=g['v_offset']; b1,b2=g['b1'],g['b2']
    L[o:o+n,o:o+n]+=b1@b1.T
    L[o+n:o+n+e,o+n:o+n+e]+=b2@b2.T
    L[o+n+e:o+n+e+f,o+n+e:o+n+e+f]+=b2.T@b2
    V[o:o+n]=E[j:j+n]
# Geometric energy actual NOV7 (not D^2 on edges). Fixed source-neutral null quotient.
l,U=eigh(L); assert np.linalg.norm(U[:,l<1e-9].T@V)<1e-10
l=l[l>1e-9]; U=U[:,-len(l):]; A=U.T@V;assert np.linalg.norm(A.T@A-np.eye(8))<1e-10
print('positive geometry modes',len(l),'min/max',l.min(),l.max(),'history modes',62)
F=C@I
# Single-ray exact integral and interacting two-complex-coordinate transfer.
# Select largest source norm among the eight archived harmonic columns (fixed basis,
# no target): resolve ties by smallest index. One hidden ray along the source.
H=np.array([(P3+P5)@(F[:,i]**2) for i in range(8)])
norms=np.linalg.norm(H,axis=1);i=int(np.argmax(np.round(norms,12)));g=norms[i];u=H[i]/g
lv=float(V[:,i]@L@V[:,i]);lh=float(u@(18*P3+16*P5)@u)
print('ray norms',norms,'selected',i,'lv,lh,g',lv,lh,g,'P5 fraction',u@P5@u)
def scalar_test():
    b=g*g*(.25-.5/lh)
    # radial t=|a|^2; exact after hidden complex Gaussian integration.
    Z=quad(lambda t: np.exp(-lv*t/2-b*t*t),0,np.inf,epsabs=1e-13)[0]
    mean=quad(lambda t:t*np.exp(-lv*t/2-b*t*t),0,np.inf,epsabs=1e-13)[0]/Z
    rng=np.random.default_rng(30);t=rng.exponential(2/lv,400000);w=np.exp(-b*t*t)
    m=np.average(t,weights=w);err=np.sqrt(np.sum(w*w*(t-m)**2))/np.sum(w)
    print('N1 ray exact Z/Z0,mean, MC,SE',Z*lv/2,mean,m,err);assert abs(m-mean)<5*err
if not ("--large" in sys.argv or "--controls" in sys.argv):scalar_test()
def small_transfer(n,interaction=True):
    # K(x,x')=exp[-(V(x)+V(x'))/2-r2|x-x'|²/2].
    # Product Gauss-Hermite quadrature for 4 real coordinates. Scale separately
    # by exact quadratic part of diagonal kernel. Dense operator never formed.
    x,w=roots_hermite(n);sc=np.sqrt(np.array([lv,lv,lh,lh])/2)
    X=[x/s for s in sc];W=[w/s for s in sc]
    a=X[0][:,None,None,None]+1j*X[1][None,:,None,None]
    b=X[2][None,None,:,None]+1j*X[3][None,None,None,:]
    Vint=(g*g/4*abs(a)**4-g*np.real(b.conj()*a*a)) if interaction else np.zeros((n,)*4)
    D=np.exp(-Vint/2)
    # sqrt(weight e^(x^2)) * exp(-Vquad/2) cancels exactly
    M=[np.sqrt(wi[:,None]*wi[None,:])*np.exp(-r2*(xi[:,None]-xi[None,:])**2/2) for xi,wi in zip(X,W)]
    def mat(v):
        t=D*v.reshape((n,)*4)
        for ax,m in enumerate(M):t=np.moveaxis(np.tensordot(m,t,axes=(1,ax)),0,ax)
        return (D*t).ravel()
    op=LinearOperator((n**4,n**4),matvec=mat,dtype=float)
    val,vec=eigsh(op,k=12,which='LA',tol=1e-11,v0=np.ones(n**4));idx=np.argsort(val)[::-1];val=val[idx];vec=vec[:,idx];p=vec[:,0]
    assert np.linalg.norm(mat(p)-val[0]*p)<1e-8*val[0]
    obs=[np.broadcast_to(a.real,(n,)*4).ravel(),np.broadcast_to(b.real,(n,)*4).ravel(),np.broadcast_to(abs(a)**2,(n,)*4).ravel()]
    out=[]
    for o in obs:
        mu=np.dot(p*p,o);z=(o-mu)*p;weights=abs(vec.T@z)**2;weights[0]=0
        # transfer application independently evaluates correlators without spectral truncation
        v=z.copy();cs=[np.dot(z,v)]
        for t in range(1,13):v=mat(v)/val[0];cs.append(np.dot(z,v))
        nz=np.flatnonzero(weights>1e-8*cs[0]);gap=-np.log(val[nz[0]]/val[0]) if len(nz) else np.nan
        out.append((mu,cs[0],gap,-np.log(cs[12]/cs[11]),float(weights.sum()/cs[0])))
    print('TRANSFER',n,interaction,'lambda0',val[0],'global gap',-np.log(val[1]/val[0]),'obs [mean,var,spec gap,ratio gap,captured]',out,flush=True)
    if not interaction:
        exact=np.arccosh(1+lv/(2*r2)); assert abs(out[0][2]-exact)<.03
    return np.array(out)
for n in ([] if ("--large" in sys.argv or "--controls" in sys.argv) else [6,8,10,12]):
    if n in [6,10,12]:small_transfer(n,False)
    small_transfer(n,True)
# Full 190-positive-mode x 62-history-positive-mode ring, integrated to 8 complex
# portal variables per site. Unit Euclidean weight, equal source gains one.
def setup(N,flux):
    theta=flux/N;k=2*np.pi*np.arange(N)/N
    a1=r2*(2-2*np.cos(k-theta));a2=r2*(2-2*np.cos(k-2*theta))
    cov=np.einsum('ia,ki,ib->kab',A,1/(l[None,:]+a1[:,None]),A)
    c,q=eigh(cov);root=(q*np.sqrt(c)[:,None,:])@q.swapaxes(-1,-2)
    inv=np.stack([1/(18+a2),1/(16+a2)])
    free=np.log(l[None,:]+a1[:,None]).sum()+sum(mult*np.log(en+a2).sum() for en,mult in [(10,12),(16,30),(18,20)])
    return root,inv,free

def vals(w,setupdata,details=False,decay=True):
    root,inv,free=setupdata
    # Gaussian w already in momentum representation; Re/Im each N(0,1).
    x=np.fft.ifft(np.einsum('kij,bkj->bki',root,w),axis=1,norm='ortho')
    f=(x@F.T)**2
    h=[np.fft.fft(f@p,axis=1,norm='ortho') for p in [P3,P5]]
    norms=[abs(z)**2 for z in h]
    V=sum(np.einsum('bki,k->b',v,.25-(.5*iv if decay else np.zeros_like(iv))) for v,iv in zip(norms,inv))
    if not details:return V
    # E[||conditional mean y||²] and complete hidden quadratic amplitudes.
    induced=np.stack([np.einsum('bki,k->b',v,iv**2) for v,iv in zip(norms,inv)],axis=1)/w.shape[1]
    if not decay: induced*=0
    bkg=8*inv.mean(axis=1) # rank 4 complex, Re/Im variance 1/A
    rho=abs(x)**2;rho=rho.sum(axis=2)
    correlation=np.stack([(rho*np.roll(rho,j,axis=1)).mean(axis=1) for j in range(min(5,w.shape[1]))],axis=1)
    return V,induced,bkg,rho.mean(axis=1),correlation

def run(N,flux,seed,ns=24000,decay=True):
    rng=np.random.default_rng(seed);h=.02
    setups=[setup(N,flux+j*h) for j in [-1,0,1]]
    batches=[]
    for start in range(0,ns,400):
        n=min(400,ns-start);w=rng.normal(size=(n,N,8))+1j*rng.normal(size=(n,N,8))
        v,ind,bkg,rho,cor=vals(w,setups[1],True,decay)
        vm=vals(w,setups[0],False,decay);vp=vals(w,setups[2],False,decay)
        batches.append((np.stack([vm,v,vp],axis=1),ind,rho,cor))
    vs,ind,rho,cor=[np.concatenate(z,axis=0) for z in zip(*batches)]
    weight=np.exp(-vs[:,1]+vs[:,1].min());weight/=weight.sum();ess=1/(weight@weight)
    # F_int = -log E exp(-V); pathwise connected derivative = mean V''-Var V'.
    vp=(vs[:,2]-vs[:,0])/(2*h);vpp=(vs[:,2]-2*vs[:,1]+vs[:,0])/h**2
    Fint=-logsumexp(-vs,axis=0)+np.log(ns);F0=np.array([s[2] for s in setups]);diff=lambda z:(z[2]-2*z[1]+z[0])/h**2
    der=weight@vpp;var=weight@((vp-weight@vp)**2);fd=diff(Fint)
    im=weight@ind;total=im+bkg;mean=weight@rho;conn=weight@cor-mean**2
    print('RING',N,'flux',flux,'seed',seed,'decay',decay,'ESS',ess,'Fint',Fint[1],'induced',im,'P5 induced fraction',im[1]/im.sum(),'P5 full fraction',total[1]/total.sum(),'conn',conn,'F0 curvature',diff(F0),'interaction curvature FD',fd,'pathwise',der,var,'diff',fd-(der-var),flush=True)
    assert ess>100 and abs(fd-(der-var))<1e-3
    return np.r_[ess,im,conn,fd,diff(F0)]
for N in ([] if ("--large" in sys.argv or "--controls" in sys.argv) else [2,4,8]):
    for seed in [101,202]:run(N,0,seed)

def Vgrad(w,data,decay=True):
    root,inv,_=data
    x=np.fft.ifft(np.einsum('kij,bkj->bki',root,w),axis=1,norm='ortho')
    a=x@F.T;f=a*a
    vf=np.zeros_like(f);pot=np.zeros(w.shape[0])
    for p,iv in zip([P3,P5],inv):
        h=np.fft.fft(f@p,axis=1,norm='ortho');b=.25-(.5*iv if decay else np.zeros_like(iv))
        bh=h*b[None,:,None];pot+=np.sum((h.conj()*bh).real,axis=(1,2))
        vf+=2*np.fft.ifft(bh,axis=1,norm='ortho')@p
    vx=(2*a.conj()*vf)@F
    vw=np.einsum('kij,bkj->bki',root,np.fft.fft(vx,axis=1,norm='ortho'))
    return pot,vw

def trajectory(w,p,steps,dt,data,decay):
    # Symmetric splitting of Gaussian Hamiltonian exact rotation and V kicks.
    v,g=Vgrad(w,data,decay);p=p-dt/2*g
    c,s=np.cos(dt),np.sin(dt)
    for j in range(steps):
        w,p=c*w+s*p,c*p-s*w
        v,g=Vgrad(w,data,decay);p=p-(dt if j<steps-1 else dt/2)*g
    return w,p,v

def score_at_fixed_x(w,base,other,decay):
    root,_,_=base;root2,inv,free=other
    # Same x in new whitened coordinates (both roots positive symmetric).
    rinv=np.linalg.inv(root2);w2=np.einsum('kij,bkj->bki',rinv,np.einsum('kij,bkj->bki',root,w))
    _,logdet=np.linalg.slogdet(root2)
    return .5*np.sum(abs(w2)**2,axis=(1,2))+vals(w2,other,False,decay)+free+2*logdet.sum()

def hmc(N,flux,seed,decay=True,nprod=1800):
    rng=np.random.default_rng(seed);chains=16;shape=(chains,N,8);normal=lambda: rng.normal(size=shape)+1j*rng.normal(size=shape)
    h=.02;data=[setup(N,flux+j*h) for j in [-1,0,1]];base=data[1];w=normal();p=normal();a=normal();v,g=Vgrad(w,base,decay)
    fd=(vals(w+1e-6*a,base,False,decay)-vals(w-1e-6*a,base,False,decay))/2e-6
    assert np.max(abs(fd-np.sum((g.conj()*a).real,axis=(1,2))))<1e-6
    w1,p1,_=trajectory(w,p,7,.12,base,decay);w2,p2,_=trajectory(w1,-p1,7,.12,base,decay)
    assert np.max(abs(w-w2))<1e-11 and np.max(abs(p+p2))<1e-11
    norm=lambda w: .5*np.sum(abs(w)**2,axis=(1,2))
    accepted=0;obs=[];p0=v
    for it in range(nprod+300):
        p=normal();w1,p1,v1=trajectory(w,p,int(rng.integers(5,13)),.12,base,decay)
        ok=np.log(rng.random(chains))<norm(w)+norm(p)+p0-norm(w1)-norm(p1)-v1
        w=np.where(ok[:,None,None],w1,w);p0=np.where(ok,v1,p0)
        if it<300:continue
        accepted+=ok.sum();v,ind,bkg,rho,cor=vals(w,base,True,decay)
        vm,vp=[vals(w,d0,False,decay) for d0 in (data[0],data[2])]
        s0,sm,sp=[score_at_fixed_x(w,base,d0,decay) for d0 in (base,data[0],data[2])]
        obs.append(np.column_stack([ind,rho,cor,(vp-vm)/(2*h),(vp-2*v+vm)/h**2,(sp-sm)/(2*h),(sp-2*s0+sm)/h**2,v-vm,v-vp]))
    obs=np.array(obs);nc=min(5,N);o=3+nc
    def stat(x):
        m=x.mean(axis=0);im=m[:2];tot=im+bkg;conn=m[3:o]-m[2]**2
        vvar=np.var(x[:,o]);svar=np.var(x[:,o+2]);f0=(data[0][2]+data[2][2]-2*data[1][2])/h**2
        fd=-(logsumexp(x[:,o+4])+logsumexp(x[:,o+5])-2*np.log(len(x)))/h**2
        return np.r_[im,(im[1]/im.sum() if im.sum()>0 else np.nan),tot[1]/tot.sum(),conn,f0+m[o+1]-vvar,m[o+3]-svar,f0+fd,vvar,svar]
    # Independent chain means give a practical MC uncertainty estimate (not rigorous CI).
    allstats=stat(obs.reshape(-1,obs.shape[-1]));s=np.array([stat(obs[:,j,:]) for j in range(chains)]);se=s.std(axis=0,ddof=1)/np.sqrt(chains)
    # Curvature at fixed x includes the exact conditional current of integrated modes;
    # whitening is an independent estimator of the same second derivative.
    print('HMC',N,'flux',flux,'seed',seed,'decay',decay,'acceptance',accepted/(nprod*chains),'samples',nprod*chains,flush=True)
    print('  means [ind3,ind5,p5ind,p5full,connected density t=0..4,curv_path,curv_score,curv_FD,path_var,score_var]',allstats,flush=True)
    print('  chain SE',se,flush=True)
    assert accepted/(nprod*chains)>.65
    assert abs(allstats[-5]-allstats[-3])<1e-3
    # score comparison is stochastic; do not assert it beyond reported error.
    print('  score-vs-path',allstats[-4]-allstats[-5],'combined SE',np.hypot(se[-4],se[-5]),flush=True)
    return allstats,se
if "--large" in sys.argv:
    for N in [12,24]:hmc(N,0,333+N,nprod=900)
    hmc(24,0,555,nprod=900)
elif "--controls" in sys.argv:
    hmc(24,(24*d['theta']+np.pi)%(2*np.pi)-np.pi,888,nprod=450)
    hmc(24,0,999,decay=False,nprod=450)
else:
    for N in [2,4,8]:hmc(N,0,333+N)

```

## Completed local outputs

```text
source SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd
r2 1.3357057070547476
positive geometry modes 143 min/max 0.7639320225002082 9.000000000000012 history modes 62
ray norms [1.93790742e-15 2.61026027e-15 1.99698131e-15 5.47722558e-01
 5.47722558e-01 3.65148372e-01 3.65148372e-01 3.65148372e-01] selected 3 lv,lh,g 4.297872340425539 16.0 0.5477225575051662 P5 fraction 1.0
N1 ray exact Z/Z0,mean, MC,SE 0.973712204430266 0.44202594274285173 0.44303371034485256 0.0006457504258825013
TRANSFER 6 False lambda0 0.31701609003827297 global gap 1.6108793261845653 obs [mean,var,spec gap,ratio gap,captured] [(np.float64(2.949029909160572e-16), np.float64(0.1557198052831959), np.float64(1.6108793261845653), np.float64(1.6108793261845649), 0.9999990560811768), (np.float64(5.204170427930421e-18), np.float64(0.0541152273230362), np.float64(2.6323641063043923), np.float64(2.632364106304392), 0.9999999999963975), (np.float64(0.3114396105663918), np.float64(0.09417366520607773), np.float64(3.250300791571007), np.float64(3.250300791570947), 0.9999879555001373)]
TRANSFER 6 True lambda0 0.3131227581875615 global gap 1.6360579696479498 obs [mean,var,spec gap,ratio gap,captured] [(np.float64(5.117434254131581e-17), np.float64(0.151500789256624), np.float64(1.6360579696479498), np.float64(1.636057969647951), 0.9999965796126775), (np.float64(-6.765421556309548e-17), np.float64(0.0541942629736096), np.float64(2.6294716112809584), np.float64(2.62947200196693), 0.9999999999100051), (np.float64(0.30300157851324805), np.float64(0.08715122119342607), np.float64(3.3227007113604046), np.float64(3.3227007113604055), 0.9999147804219776)]
TRANSFER 8 True lambda0 0.3131284108885568 global gap 1.6374119261202473 obs [mean,var,spec gap,ratio gap,captured] [(np.float64(-1.2283336056717995e-16), np.float64(0.1512919779253339), np.float64(1.6374119261202473), np.float64(1.6374119261202484), 0.9999993965052529), (np.float64(2.3418766925686896e-17), np.float64(0.05419568008699606), np.float64(2.629332421042412), np.float64(2.62933298425356), 0.9999999999335774), (np.float64(0.3025839558506678), np.float64(0.08935955327871539), np.float64(3.2986061832992455), np.float64(3.298606183299243), 0.9999334317971543)]
TRANSFER 10 False lambda0 0.31706267584354864 global gap 1.613107980350613 obs [mean,var,spec gap,ratio gap,captured] [(np.float64(4.0549161250957866e-17), np.float64(0.155353760332331), np.float64(1.613107980350613), np.float64(1.6131079803506154), 0.9999999999925149), (np.float64(-1.431146867680866e-17), np.float64(0.05411455348485403), np.float64(2.6323764317076352), np.float64(2.6323764317076352), 1.0000000000000016), (np.float64(0.3107075206646621), np.float64(0.09652641327670756), np.float64(3.226347349785063), np.float64(3.226347349785065), 0.9999999970436187)]
TRANSFER 10 True lambda0 0.31312775345355326 global gap 1.6374060188465336 obs [mean,var,spec gap,ratio gap,captured] [(np.float64(-6.548581121812447e-17), np.float64(0.1512931140487907), np.float64(1.6374060188465336), np.float64(1.6374060188465347), 0.9999994510652088), (np.float64(-6.505213034913027e-19), np.float64(0.05419575267388661), np.float64(2.6293265833832673), np.float64(2.6293271545725334), 0.9999999999361435), (np.float64(0.30258622809758146), np.float64(0.08944164323522644), np.float64(3.2976832375389393), np.float64(3.2976832375389122), 0.9999336021881391)]
TRANSFER 12 False lambda0 0.31706274725699923 global gap 1.61311345813099 obs [mean,var,spec gap,ratio gap,captured] [(np.float64(9.372546550523655e-18), np.float64(0.15535284011726008), np.float64(1.61311345813099), np.float64(1.6131134581309912), 0.9999999999999246), (np.float64(-2.42861286636753e-17), np.float64(0.05411455345503455), np.float64(2.6323764322530097), np.float64(2.632376432253011), 1.0000000000000002), (np.float64(0.31070568023452005), np.float64(0.0965372853627894), np.float64(3.2262344959252025), np.float64(3.226234495925195), 0.9999999999825098)]
TRANSFER 12 True lambda0 0.3131277388387417 global gap 1.637403335234274 obs [mean,var,spec gap,ratio gap,captured] [(np.float64(-1.3284864744736447e-17), np.float64(0.15129354898877323), np.float64(1.637403335234274), np.float64(1.6374033352342736), 0.9999994501927386), (np.float64(3.469446951953614e-17), np.float64(0.05419575014211847), np.float64(2.629326774796717), np.float64(2.6293273457293913), 0.9999999999362399), (np.float64(0.30258709797754646), np.float64(0.0894389169111385), np.float64(3.2977133124234834), np.float64(3.2977133124234532), 0.9999335834199112)]
RING 2 flux 0 seed 101 decay True ESS 5945.354429473058 Fint 3.0509976729243755 induced [0.00970879 0.00227449] P5 induced fraction 0.1898054172699742 P5 full fraction 0.5215907776334346 conn [0.72307483 0.1079161 ] F0 curvature 18.94065851047344 interaction curvature FD -0.6453829564545543 pathwise -0.6453666045977536 0.0 diff -1.6351856800711495e-05
RING 2 flux 0 seed 202 decay True ESS 6072.678958871323 Fint 3.0617476727215465 induced [0.00984043 0.00231186] P5 induced fraction 0.19024077182412452 P5 full fraction 0.5215305449685423 conn [0.72409163 0.09067584] F0 curvature 18.94065851047344 interaction curvature FD -0.6540447883551792 pathwise -0.6540286534342956 0.0 diff -1.6134920883592585e-05
RING 4 flux 0 seed 101 decay True ESS 2953.677223638209 Fint 5.128707872585808 induced [0.00832647 0.00185406] P5 induced fraction 0.18211821295372643 P5 full fraction 0.5217014773384611 conn [ 0.63423719  0.02358247 -0.00709507  0.02358247] F0 curvature 1.0985243085315233 interaction curvature FD -0.06843184344962339 pathwise -0.053004073344742664 0.01542707522153568 diff -6.948833450454162e-07
RING 4 flux 0 seed 202 decay True ESS 2936.9485501641757 Fint 5.164553499213978 induced [0.00843034 0.00187937] P5 induced fraction 0.1822914138896981 P5 full fraction 0.521650989606594 conn [ 0.62388451  0.02049275 -0.00995555  0.02049275] F0 curvature 1.0985243085315233 interaction curvature FD -0.06971055763305145 pathwise -0.053883306427576966 0.015826542801389957 diff -7.084040845317663e-07
RING 8 flux 0 seed 101 decay True ESS 423.0802938172486 Fint 10.127379931964708 induced [0.00833311 0.00181359] P5 induced fraction 0.17873688058429446 P5 full fraction 0.5216694650921183 conn [ 5.99274660e-01  2.71444298e-02  5.75878046e-04 -8.36284984e-05
 -2.97322284e-02] F0 curvature 0.020942320588801522 interaction curvature FD -4.749240556378709e-05 pathwise 0.013363065582051813 0.013410520108016865 diff -3.7879598735468534e-08
RING 8 flux 0 seed 202 decay True ESS 258.05553001630494 Fint 10.155822238704795 induced [0.00822074 0.00181698] P5 induced fraction 0.18101553036511467 P5 full fraction 0.5217417687719033 conn [0.63333146 0.04013423 0.01763087 0.03479552 0.00473955] F0 curvature 0.020942320588801522 interaction curvature FD -0.0023142750293914105 pathwise 0.011948794274545404 0.014263033677342891 diff -3.562659392324086e-08
HMC 2 flux 0 seed 335 decay True acceptance 0.995 samples 28800
  means [ind3,ind5,p5ind,p5full,connected density t=0..4,curv_path,curv_score,curv_FD,path_var,score_var] [9.83303086e-03 2.27438729e-03 1.87850726e-01 5.21513856e-01
 7.31950805e-01 1.03291163e-01 1.82906200e+01 1.82925373e+01
 1.82906032e+01 0.00000000e+00 0.00000000e+00]
  chain SE [2.00428890e-05 1.24334138e-05 7.81864514e-04 1.19605110e-05
 5.63208537e-03 4.41201194e-03 1.30667266e-03 2.45713154e-03
 1.30664545e-03 0.00000000e+00 0.00000000e+00]
  score-vs-path 0.0019172948339836182 combined SE 0.0027829640393096334
HMC 4 flux 0 seed 337 decay True acceptance 0.9940277777777777 samples 28800
  means [ind3,ind5,p5ind,p5full,connected density t=0..4,curv_path,curv_score,curv_FD,path_var,score_var] [0.00833553 0.00185206 0.18179583 0.52169466 0.61991889 0.02580844
 0.00307202 0.02580844 1.03083428 1.02785183 1.0308336  0.01535133
 0.1508413 ]
  chain SE [2.65193765e-05 6.65996775e-06 6.09307426e-04 1.59572876e-05
 2.55523516e-03 1.90391081e-03 2.57681087e-03 1.90391081e-03
 5.99923359e-04 1.79741308e-03 5.99932540e-04 1.86087552e-04
 1.60669724e-03]
  score-vs-path -0.0029824575337022985 combined SE 0.0018948883357911952
HMC 8 flux 0 seed 341 decay True acceptance 0.9910763888888889 samples 28800
  means [ind3,ind5,p5ind,p5full,connected density t=0..4,curv_path,curv_score,curv_FD,path_var,score_var] [ 8.26810154e-03  1.84208237e-03  1.82200679e-01  5.21726519e-01
  6.18159343e-01  2.13960113e-02  4.78258814e-04  1.02042960e-03
 -4.21791246e-04  2.01602908e-02  1.88050410e-02  2.01602527e-02
  1.35462567e-02  8.90132046e-02]
  chain SE [1.71085230e-05 4.03241486e-06 4.33583925e-04 1.08034787e-05
 2.15135958e-03 1.21493434e-03 1.13822117e-03 1.38598239e-03
 1.38700349e-03 1.08360935e-04 8.70545905e-04 1.08361188e-04
 1.01134492e-04 8.74376089e-04]
  score-vs-path -0.00135524978911436 combined SE 0.0008772640793787457
source SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd
r2 1.3357057070547476
positive geometry modes 143 min/max 0.7639320225002082 9.000000000000012 history modes 62
ray norms [1.93790742e-15 2.61026027e-15 1.99698131e-15 5.47722558e-01
 5.47722558e-01 3.65148372e-01 3.65148372e-01 3.65148372e-01] selected 3 lv,lh,g 4.297872340425539 16.0 0.5477225575051662 P5 fraction 1.0
HMC 12 flux 0 seed 345 decay True acceptance 0.9883333333333333 samples 14400
  means [ind3,ind5,p5ind,p5full,connected density t=0..4,curv_path,curv_score,curv_FD,path_var,score_var] [ 0.00828072  0.00184676  0.18235161  0.52172131  0.62079125  0.02410083
  0.00100215  0.00064286 -0.00069878  0.00064869  0.00213053  0.00064868
  0.00916592  0.05749238]
  chain SE [1.17713271e-05 6.61347424e-06 5.70760624e-04 8.23301743e-06
 2.63680427e-03 1.48732017e-03 1.54869341e-03 1.82080097e-03
 1.35219439e-03 1.03731917e-04 7.72440262e-04 1.03731877e-04
 1.21155614e-04 7.15740492e-04]
  score-vs-path 0.001481835744961777 combined SE 0.0007793742803202847
HMC 24 flux 0 seed 357 decay True acceptance 0.9829861111111111 samples 14400
  means [ind3,ind5,p5ind,p5full,connected density t=0..4,curv_path,curv_score,curv_FD,path_var,score_var] [ 8.26837958e-03  1.84100309e-03  1.82108359e-01  5.21725726e-01
  6.19880036e-01  2.38572870e-02  1.71715236e-03 -5.69101259e-05
  1.27873986e-03  1.06712203e-04 -6.19193064e-05  1.06710898e-04
  4.42226553e-03  2.92846424e-02]
  chain SE [9.83978673e-06 2.66072159e-06 2.57217240e-04 6.11627328e-06
 1.80902115e-03 1.09789894e-03 7.91317207e-04 1.46634515e-03
 1.32374320e-03 8.31247909e-05 2.39284824e-04 8.31248005e-05
 5.49653380e-05 2.39241043e-04]
  score-vs-path -0.00016863150964813427 combined SE 0.0002533119778137851
HMC 24 flux 0 seed 555 decay True acceptance 0.9867361111111111 samples 14400
  means [ind3,ind5,p5ind,p5full,connected density t=0..4,curv_path,curv_score,curv_FD,path_var,score_var] [ 8.26006737e-03  1.84173111e-03  1.82317150e-01  5.21731348e-01
  6.19895790e-01  2.34398559e-02  1.15987486e-03  3.10096683e-03
  5.67152910e-06 -3.56344425e-05 -3.44328884e-04 -3.56356633e-05
  4.53610606e-03  2.97430454e-02]
  chain SE [1.05436527e-05 2.46232410e-06 2.59726090e-04 6.59509302e-06
 2.29477580e-03 9.28305819e-04 1.58513087e-03 1.08315835e-03
 7.51114640e-04 4.47197403e-05 2.82897163e-04 4.47197351e-05
 4.70994480e-05 2.85931132e-04]
  score-vs-path -0.00030869444150930566 combined SE 0.0002864099509774056
source SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd
r2 1.3357057070547476
positive geometry modes 143 min/max 0.7639320225002082 9.000000000000012 history modes 62
ray norms [1.93790742e-15 2.61026027e-15 1.99698131e-15 5.47722558e-01
 5.47722558e-01 3.65148372e-01 3.65148372e-01 3.65148372e-01] selected 3 lv,lh,g 4.297872340425539 16.0 0.5477225575051662 P5 fraction 1.0
HMC 24 flux 1.0504497488713973 seed 888 decay True acceptance 0.9844444444444445 samples 7200
  means [ind3,ind5,p5ind,p5full,connected density t=0..4,curv_path,curv_score,curv_FD,path_var,score_var] [ 8.26712612e-03  1.84257177e-03  1.82257847e-01  5.21727411e-01
  6.23470819e-01  2.16507280e-02 -3.08133133e-03  1.70855863e-03
 -1.94174038e-03 -1.89483011e-04 -3.95011975e-04 -1.89484348e-04
  4.59666660e-03  2.99114483e-02]
  chain SE [1.29698373e-05 6.63292242e-06 6.24539192e-04 9.60841326e-06
 2.12241669e-03 1.49825237e-03 1.48523747e-03 1.83355651e-03
 1.35416298e-03 1.16909522e-04 5.40096963e-04 1.16909547e-04
 9.54991755e-05 5.60800962e-04]
  score-vs-path -0.00020552896417903865 combined SE 0.0005526052529813347
HMC 24 flux 0 seed 999 decay False acceptance 0.9823611111111111 samples 7200
  means [ind3,ind5,p5ind,p5full,connected density t=0..4,curv_path,curv_score,curv_FD,path_var,score_var] [ 0.00000000e+00  0.00000000e+00             nan  5.25896442e-01
  5.92003376e-01  2.08154421e-02 -2.14841668e-03 -2.39489051e-03
 -4.52843472e-03  1.99869269e-04 -1.70346499e-04  1.99868033e-04
  4.94702588e-03  2.82074675e-02]
  chain SE [0.00000000e+00 0.00000000e+00            nan 0.00000000e+00
 1.56110897e-03 1.81904006e-03 1.70943756e-03 1.70851755e-03
 1.73462528e-03 8.41922539e-05 7.25309342e-04 8.41921989e-05
 8.12756314e-05 6.99058102e-04]
  score-vs-path -0.00037021576786793343 combined SE 0.0007301794142611572

```
