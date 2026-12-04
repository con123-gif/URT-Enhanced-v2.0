# AS81 — subsystem conservation protects soft modes, not arithmetic multiplicity (2026-12-04)

Manager handoff, BOARD M76 blob fcf94893. Resume AS80 commit 5135111f72e41bf0753b06eeee3f433606977ad3; read prior note, root AGENTS a45bff80, research state/log/protocol/continuity excerpts and current orchestrator summary (general PASS 47432581773, not AS81). Board current arithmetic lane: geometry-dependent observable frequency. Independent RH-as-physics lane, not Cathedral gate work. Auxiliary archive search incomplete. No novelty claim: subsystem symmetry is established physics, see Seiberg and Shao, SciPost Phys. 10, 027 (2021), https://doi.org/10.21468/SciPostPhys.10.2.027 and https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2021.792621/full. No schedule, protected file, or gate edits.

Hypothesis: local row/column shift symmetry might protect AS80's integer-product resonances against physically allowed perturbations. Test on periodic square rather than pinned edges so the symmetry is genuine. Real scalar displacement u, areal mass density rho, mixed stiffness beta (length^2/time), higher-gradient length ell, ordinary tension speed c. Conservative energy H = rho/2 integral [u_t^2 + beta^2 W(x,y) u_xy^2 + beta^2 ell^2 |grad u_xy|^2 + c^2 |grad u|^2] dxdy, W strictly positive dimensionless. Local reciprocal autonomous equation. With side L, k0=2pi/L, time unit 1/(beta k0^2), eps=ell^2 k0^2, tau=c^2/(beta^2 k0^2). On a periodic N by N lattice B=D_x D_y and Ld=D_x^T D_x+D_y^T D_y, stiffness K=B^T(W+eps Ld)B+tau Ld.

Exact scoped counterexample: when tau=0, every time-independent shift u->u+a(x)+b(y) is a symmetry for arbitrary positive W and eps>=0. Row and column sums of momentum are conserved because B annihilates row and column displacements. Kernel dimension 2N-1 on the finite lattice, independently of disorder, and its projection moves ballistically. In continuum W=1, nonzero modes with signed integers m,n have omega/(beta k0^2)=|mn| sqrt(1+eps(m^2+n^2)). At eps=0 multiplicity at k is 4 d(k); eight modes iff prime k>1. But eps>0 is symmetry-preserving and splits equal-product factor pairs (1,6) and (2,3) exactly. With eps=.02 these frequencies become 7.91454357496 and 6.73498329619, instead of 6. Thus subsystem symmetry, including exact row and column charges, cannot protect factor-pair multiplicity. This is not a no-go for stronger symmetries or other models. The ordinary tension control breaks subsystem shifts and row momenta while conserving energy and total momentum; for the prepared first-harmonic row mode, displacement follows cos(sqrt(tau)t) and sin(sqrt(tau)t)/sqrt(tau), rather than free drift. Physical discriminator: excite row-uniform displacements, separately measure row impulses and the two factor-pair resonances as the higher-gradient stiffness is varied. Multichannel sensors are needed to resolve mode multiplicity; no actual driven port experiment performed. The higher-gradient length is selected by investigator, not dynamically generated. The continuum has unbounded high-wave-number group speed, not a relativistic cone.

Executed 36 continuum spectral cases at Fourier cutoffs 12/20/32 (18 diagonal spectra, 18 sparse eigenvalue problems); 16 finite local lattice Verlet trajectories (N=24/32, 4 stiffness profiles, 2 stepsizes). All frequencies in calibrated beta k0^2 units; windows +/- .1 about k=1..10. Reference counts [4,8,8,12,8,16,8,16,12,16]. Exact matching windows for eps=0/.002/.02/.2: 10/4/2/0. Generic power .8/1.2 controls: 1/1. For independently seeded smooth W=1+A f, ||f||inf<=1 via coefficient l1 normalization, A=.2 all three 10/10; A=.8 seeds 17/83/121 give 3/2/3 of 10, counts respectively [4,8,4,8,8,10,6,4,6,4], [4,6,8,7,7,4,0,0,4,0], [4,6,8,6,8,2,2,0,4,0]. A is a bound on modulation, not measured RMS disorder. Initial run failed overly strong assertion requiring cutoff 12/20 exact count equality (all three strong disorder cases changed); added cutoff 32, with all six disorder counts identical at 20/32. Max relative eigenpair residual 2.51e-12. No eigenvalue enclosure or asymptotic continuum convergence theorem. Random profiles have residual reflection symmetries; not generic all-disorder samples.

All final executed assertions passed. Maximum energy drift across all resolutions 1.159e-6 relative; maximum row displacement prediction error 3.869e-8 dimensionless units. At N32 fine, pure/higher/disorder row momentum drift respectively 5.40e-16/7.67e-16/8.16e-16 RMS; tension .1 yields .231086907 RMS and ballistic prediction error .336729695, but actual harmonic prediction error 2.084e-9. Symmetry-preserving higher/disordered operators yield numerical null force <=3e-12 for these preparations. This separates genuinely protected conservation from nonprotected arithmetic resonance structure. Pure product multiplicities are not universal; logarithms and zeta modes not independently generated here. No substantial fundamental discovery or decisive falsification of broad hypothesis. No CI/lab replay. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the counterexample; broad P1/G1 OPEN.

Reproduce executed local script with Python numpy scipy, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. Eigenvectors in degenerate subspaces and numerical residuals may vary by solver seed.

~~~python
import numpy as np,json
from scipy.sparse import diags,kron,eye,csr_matrix
from scipy.sparse.linalg import eigsh
M=10
truth=np.array([4*sum(k%d==0 for d in range(1,k+1)) for k in range(1,M+1)])
prime=truth==8; comp=truth>8
def score(w):
    c=np.array([sum(abs(w-k)<.1) for k in range(1,M+1)])
    return dict(count=c.tolist(),exact=int(sum(c==truth)),prime=int(sum(c[prime]==8)),false=int(sum(c[comp]==8)))
out={'truth':truth.tolist(),'spectra':{},'dynamics':{}}
for N in [12,20,32]:
    m=np.r_[np.arange(-N,0),np.arange(1,N+1)];x,y=np.meshgrid(m,m,indexing='ij');P=diags((x*y).ravel().astype(float)); I=eye(len(m)**2,format='csr')
    for e in [0,.002,.02,.2]:
        w=abs(x*y)*np.sqrt(1+e*(x*x+y*y));out['spectra'][f'{N}_higher_{e}']=score(w.ravel())
    for power in [.8,1.2]:out['spectra'][f'{N}_power_{power}']=score(abs(x*y).ravel()**power)
    C=[csr_matrix(.5*(abs(m[:,None]-m[None,:])==i)) for i in range(1,4)]
    for seed in [17,83,121]:
        rng=np.random.default_rng(seed);a=rng.normal(size=(3,3));a/=sum(abs(a.ravel()))
        F=sum(a[i,j]*kron(C[i],C[j],format='csr') for i in range(3) for j in range(3))
        for amp in [.2,.8]:
            K=P@(I+amp*F)@P
            vals,V=eigsh(K,k=160,sigma=0,which='LM',tol=1e-10);w=np.sqrt(vals);assert w[-1]>M+.1
            row=score(w);row['residual']=float(np.max(np.linalg.norm(K@V-V*vals,axis=0)/vals));out['spectra'][f'{N}_random_{seed}_{amp}']=row;assert row['residual']<1e-7
    out['spectra'][f'{N}_split_6']=[float(6*np.sqrt(1+.02*(a*a+b*b))) for a,b in [(1,6),(2,3)]]
for N in [24,32]:
    scale=1/(2*np.sin(np.pi/N));z=2*np.pi*np.arange(N)/N;x,y=np.meshgrid(z,z,indexing='ij')
    def d(u,ax):return scale*(np.roll(u,-1,axis=ax)-u)
    def adj(u,ax):return scale*(np.roll(u,1,axis=ax)-u)
    def B(u):return d(d(u,0),1)
    def BT(u):return adj(adj(u,1),0)
    def L(u):return adj(d(u,0),0)+adj(d(u,1),1)
    def null(u):return u.mean(0)[None,:]+u.mean(1)[:,None]-u.mean()
    rng=np.random.default_rng(31);a=rng.normal(size=(3,3));a/=sum(abs(a.ravel()));W=1+.8*sum(a[i-1,j-1]*np.cos(i*x)*np.cos(j*y) for i in range(1,4) for j in range(1,4))
    u0=np.cos(x)+.3*np.cos(y)+.4*np.cos(x+y);v0=.4*np.sin(x)+.2*np.sin(y)+.2*np.sin(2*x+y)
    for name,w,e,tens in [('pure',np.ones_like(W),0,0),('higher',np.ones_like(W),.02,0),('disorder',W,.02,0),('tension',W,.02,.1)]:
        def K(u):return BT(w*B(u)+e*L(B(u)))+tens*L(u)
        def E(u,v):return .5*(np.sum(v*v)+np.sum(u*K(u)))
        nulltest=float(np.max(abs(K(null(u0)))))
        lmax=8*scale**2; bmax=16*scale**4; omega=np.sqrt(bmax*(np.max(w)+e*lmax)+tens*lmax)
        for resolution in [1,2]:
            steps=int(np.ceil(3*omega*5*resolution));dt=3/steps
            u=u0.copy();v=v0.copy();energy=E(u,v);err=0.;drift=0.;a0=K(u)
            for j in range(steps):
                v-=dt/2*a0;u+=dt*v;a0=K(u);v-=dt/2*a0
                if j%20==0 or j==steps-1:
                    err=max(err,abs(E(u,v)/energy-1));drift=max(drift,float(np.sqrt(np.mean((null(v)-null(v0))**2))))
            pos=float(np.sqrt(np.mean((null(u)-null(u0)-3*null(v0))**2)))
            expected=(np.cos(x)+.3*np.cos(y))*np.cos(np.sqrt(tens)*3)+(.4*np.sin(x)+.2*np.sin(y))*(np.sin(np.sqrt(tens)*3)/np.sqrt(tens) if tens else 3)
            pred=float(np.sqrt(np.mean((null(u)-expected)**2)))
            out['dynamics'][f'{N}_{name}_{resolution}']=dict(steps=steps,energy_error=err,momentum_drift=drift,ballistic_error=pos,exact_row_prediction_error=pred,null_force=nulltest)
            assert err<.003 and pred<1e-4
            if not tens:assert drift<1e-10 and pos<1e-9 and nulltest<1e-8
            else:assert drift>.1 and pos>.1
assert out['spectra']['20_higher_0']['exact']==M
assert out['spectra']['20_higher_0.02']['exact']<M
for seed in [17,83,121]:
    for amp in [.2,.8]:
        out.setdefault("refinement",{})[f"{seed}_{amp}"]=[out["spectra"][f"{n}_random_{seed}_{amp}"]["count"] for n in [12,20,32]]
print(json.dumps(out,indent=2))
~~~

RESUME HERE: retire subsystem shift symmetry alone as protection of prime multiplicities. Next test a physically generated, time-dependent measurement clock coupled reciprocally to actual multiplicative wave energy, not taking log of a measured frequency as a definition. Check M76 and LOG_TIME/U-series overlap before starting; if overlap, instead test whether physically measurable scattering residues distinguish true factor degeneracy from unresolved frequency clusters. Manager audit AS81 exact shift-preserving counterexample and distinguish conservation from resonance protection. No notification.
