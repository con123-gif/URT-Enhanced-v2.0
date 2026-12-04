# AS80 — multiplicative spectrum from local plaquette elasticity (2026-12-04)

Manager handoff, BOARD M75 blob fda76e3c. Resume AS79 (de287830567c60c8ec28a3dfcdc10ea944631761); read actual prior note, AGENTS, board beginning and latest assignment, state/log/protocol/continuity excerpts. Search found U38/U39 already studying inverse-square radial scale invariance; did not repeat. No exhaustive archive review or novelty claim. Distinct from cluster sweeps: independent geometry-dependent mixed-gradient elastic response. No schedules, gates or protected files changed.

Hypothesis: local reciprocal mixed-direction stiffness rather than repeated collisions can yield multiplicative mode energies without prime inputs. A square elastic array (plaquette bending/stretching penalty proportional to (u11-u10-u01+u00)^2) with fixed edges, uniform inertia, continuum action H=1/2 integral [rho u_t² + rho beta² u_xy² + rho c²(|u_x|²+|u_y|²)] dxdy. beta units length²/time, c length/time, rho areal inertia. Real scalar, linear autonomous positive Hamiltonian; no source or damping. No assertion this is the elasticity of a conventional isotropic plate. Related plaquette/ring-exchange physics is known, e.g. Paramekanti, Balents, Fisher, Phys Rev B 66 054526 (2002), https://doi.org/10.1103/PhysRevB.66.054526. This experiment is not a literature-priority claim.

With c=0 and Dirichlet square sides L, natural mixed-gradient energy form diagonalizes in sin(m pi x/L)sin(n pi y/L), m,n>=1. omega/omega0=mn, omega0=beta pi²/L². Therefore mode multiplicity at integer k is d(k), the number of ordered divisors; precisely 2 iff k is prime (k>1). No primality or zeta terms in the local dynamics. This is an exact restricted physical arithmetic correspondence, attributable to separability and boundary mode quantization, not a universal prime law. Frequencies themselves are integer multiples, not logarithms; only a diagnostic log(omega/omega0) gives log mn. The trace of the inverse dimensionless frequency to power s is zeta(s)^2 for Re(s)>1, just the product of two independently quantized axes; no zeta-zero resonances or dynamical critical line. Square summability of amplitudes k^-sigma counted with d(k) changes at sigma=1/2, an ordinary norm threshold not RH. On a finite lattice every such norm finite. The continuum mixed derivative model lacks a finite universal propagation speed at unbounded k; finite lattice has local links but is not a relativistic light cone.

Physical perturbation: tension adds eps(m²+n²) to squared dimensionless omega, eps=c² L²/(beta² pi²). Thus even equal products with different factor pairs split generically. In particular the first-order shift for (1,p) is eps(p²+1)/(2p); a fixed absolute spectral window cannot retain arbitrarily high prime lines for any positive eps. Exchange symmetry preserves (m,n)/(n,m) degeneracy, so multiplicity alone is not a unique prime diagnostic outside the unperturbed operator. A uniform membrane and generic product powers are control dispersions, not fitted to arithmetic. Compare physically calibrated omega0 (not fitted to each spectrum), windows ±.1, k=1..40 inclusive. A count of 2 at a composite is a false prime flag. Need multiple drive/sensor channels to measure degeneracy; a single spectrum's peak height does not count modes.

Executed local numerical checks: 4 uniform lattice resolutions, 4 tension cases, 2 phenomenological product powers, membrane control, 21 real-space sparse stiffness spectra (3 grids, 3 random seeds, uniform + 10% and 50% smooth random plaquette modulus), two Verlet trajectories, 14 separate continuum sine-Galerkin calculations (two cutoffs, same seeds, k<=20). At first sparse batch 180 eigenvalues failed coverage assertion; increased to 300, changed largest real grid to 64 for runtime. First continuum Galerkin batch 48/96 and 220 eigenvalues timed out; refined successful smaller diagnostic to 24/48, 90 eigenvalues, k<=20. Thus disorder comparisons at k>20 remain mesh-sensitive. No independent CI or lab validation.

Uniform lattice N=32/128/512/2048 exact counts among 40 windows: 11/15/40/40. Max frequency error over represented continuum factor pairs k<=40: 11.0233/1.56387/.0999951/.00627242. N=32 cannot represent all factor pairs. At N=512 eps=.001/.01/.1/1 exact windows 40/25/2/5; at eps=.01 correct prime flags 9/12, false composite flags 7/27. Product exponent .8/1.2 exact 9/2; membrane exact 2. Real grid 64 uniform 13/40, 10% random 11/40 each, 50% random 6/7/7 of 40; these are not continuum-converged. Max real-grid relative residual norm 2.81e-10. Two local autonomous trajectories for N24 seed17 50% disorder, initial low-mode superposition, energy max relative errors 6.58551e-6 and 1.64639e-6 for dt=.002/.001, duration 2 normalized time units (second order behavior). No claim of causal speed, nonlinear stability, or thermalization.

Independent sine-Galerkin (exact projected continuum stiffness) at N24 and N48: identical window counts for all seven profiles. Uniform 20/20, 10% modulus disorder all three 20/20; 50% disorder seeds17/83/121 4/3/4 of 20, correct prime flags 3/2/3 of 8 and composite false flags 5/0/3 of 11. Max relative residual 8.68e-11. Assertions completed. Modulus chosen by investigator, smooth finite Fourier series; sample normalization at 513 grid, not exact continuous maximum; at amplitude .5 still positive (bound on interpolation variation via finite Fourier derivatives, or directly use coefficient l1 bound). No random primes, no RH inputs. These results show a physically interpretable, restricted arithmetic degeneracy mechanism, and its nonuniversal sensitivity to ordinary elastic perturbations. Not a new fundamental discovery; no broad falsification or RH proof. Manager should distinguish arithmetic degeneracy from independently measured dynamical log frequencies. Next: a native local subsystem symmetry or feedback that suppresses ordinary gradient terms and nonseparable modulus disorder, if such a mechanism is independently justified; test symmetry-breaking observables and actual port response, not more arbitrary spectral fitting.

Reproduce both executed scripts (Python numpy scipy, OPENBLAS_NUM_THREADS=1). They print full window counts and diagnostics.

~~~python
import numpy as np
from scipy.sparse import diags,kron,eye
from scipy.sparse.linalg import eigsh
from scipy.stats import spearmanr
import json
M=40
truth=np.array([sum(n%d==0 for d in range(1,n+1)) for n in range(1,M+1)])
prime=truth==2
comp=truth>2
def score(w):
    c=np.array([np.sum(abs(w-n)<.1) for n in range(1,M+1)])
    return dict(count=c.tolist(),exact=int(sum(c==truth)),prime2=int(sum(c[prime]==2)),composite2=int(sum(c[comp]==2)),rho=float(spearmanr(c,truth).statistic) if np.std(c)>0 else None)
def calc(N,eps=0,p=1):
    j=np.arange(1,N+1); k=2*(N+1)/np.pi*np.sin(np.pi*j/(2*(N+1)))
    return np.sqrt((k[:,None]*k[None,:])**(2*p)+eps*(k[:,None]**2+k[None,:]**2)).ravel()
out={}
for N in [32,128,512,2048]:
    w=calc(N);out[f'pure{N}']=score(w)
    a,b=np.where(np.arange(1,N+1)[:,None]*np.arange(1,N+1)[None,:]<=M);out[f'pure{N}']['maxerr']=float(np.max(abs(w.reshape(N,N)[a,b]-(a+1)*(b+1))))
for e in [.001,.01,.1,1]:out[f'tension{e}']=score(calc(512,e))
for p in [.8,1.2]:out[f'power{p}']=score(calc(512,0,p))
j=np.arange(1,513); k=2*513/np.pi*np.sin(np.pi*j/(2*513));out['membrane']=score(np.sqrt((k[:,None]**2+k[None,:]**2)/2).ravel())
for N in [24,48,64]:
    D=diags([np.ones(N),-np.ones(N)],[0,-1],shape=(N+1,N),format='csr')*(N+1)/np.pi
    B=kron(D,D,format='csr'); z=(np.arange(N+1)+.5)/(N+1); x,y=np.meshgrid(z,z,indexing='ij')
    for seed in [17,83,121]:
        rng=np.random.default_rng(seed); f=sum(rng.normal()*np.cos(np.pi*i*x)*np.cos(np.pi*j*y) for i in range(1,4) for j in range(1,4)); f/=np.max(abs(f))
        for amp in [0,.1,.5]:
            if amp==0 and seed!=17:continue
            K=B.T@diags((1+amp*f).ravel())@B
            vals,vec=eigsh(K,k=300,sigma=0,which='LM',tol=1e-10)
            w=np.sqrt(vals); assert w[-1]>M+.1,(N,seed,amp,w[-1])
            r=score(w);r['last']=float(w[-1]);r['residual']=float(np.max(np.linalg.norm(K@vec-vec*vals,axis=0)/vals));out[f'random{N}_{seed}_{amp}']=r
            if N==24 and seed==17 and amp==.5:
                u=vec[:,:10]@rng.normal(size=10); v=vec[:,:10]@rng.normal(size=10)
                E=lambda u,v:.5*(v@v+u@(K@u)); E0=E(u,v); du=u.copy();dv=v.copy()
                for dt in [.002,.001]:
                    u=du.copy();v=dv.copy();err=0.
                    for t in range(round(2/dt)):
                        v-=.5*dt*(K@u);u+=dt*v;v-=.5*dt*(K@u);err=max(err,abs(E(u,v)/E0-1))
                    out[f'energy{dt}']=err
assert out['pure2048']['exact']==40
assert out['pure2048']['maxerr']<out['pure512']['maxerr']<out['pure128']['maxerr']
assert out['energy0.001']<out['energy0.002'] and out['energy0.001']<.001
print(json.dumps(out))
~~~

~~~python
import numpy as np
from scipy.sparse import kron,diags,eye,csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.stats import spearmanr
import json
M=20; truth=np.array([sum(n%d==0 for d in range(1,n+1)) for n in range(1,M+1)]); prime=truth==2;comp=truth>2
out={}
for N in [24,48]:
    j=np.arange(1,N+1); a,b=np.meshgrid(j,j,indexing='ij'); C=[csr_matrix(.5*((abs(a-b)==i).astype(float)+(a+b==i))) for i in range(1,4)]; P=diags((a*b).ravel()); I=eye(N*N,format='csr'); z=np.linspace(0,1,513); U=np.cos(np.pi*np.outer(z,np.arange(1,4)))
    for seed in [17,83,121]:
        rng=np.random.default_rng(seed); coeff=rng.normal(size=(3,3)); coeff/=np.max(abs(U@coeff@U.T)); F=sum(coeff[i,j]*kron(C[i],C[j],format='csr') for i in range(3) for j in range(3))
        for amp in [0,.1,.5]:
            if amp==0 and seed!=17:continue
            K=P@(I+amp*F)@P; vals,V=eigsh(K,k=90,sigma=0,which='LM',tol=1e-10); w=np.sqrt(vals);assert w[-1]>20.1
            c=np.array([sum(abs(w-n)<.1) for n in range(1,M+1)]); res=np.max(np.linalg.norm(K@V-V*vals,axis=0)/vals)
            out[f'{N}_{seed}_{amp}']=dict(exact=int(sum(c==truth)),prime2=int(sum(c[prime]==2)),composite2=int(sum(c[comp]==2)),rho=float(spearmanr(c,truth).statistic),res=float(res),count=c.tolist(),first40=w[:40].tolist())
            assert res<1e-6
            if amp==0:assert np.array_equal(c,truth)
print(json.dumps(out))
~~~
