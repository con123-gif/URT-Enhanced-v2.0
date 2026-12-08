"""Conditional energy-dependent neutral portal Hamiltonian, no target input.
Run OPENBLAS_NUM_THREADS=1 python neutral.py nov7.py
"""
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad_vec
from scipy.optimize import brentq
import subprocess,sys
from pathlib import Path
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={};exec('\n'.join(l for l in p.read_text().split('# For any 50-component')[0].splitlines() if not l.startswith(('Delta=','eta='))),d)
idx=[i for g in d['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
K=(d['D']@d['D']+d['Cbridge'])[np.ix_(idx,idx)];R=d['C']@d['Plinear'];w,U=eigh(K);X=R@U
# Remove only source-null eigenvectors, not physical modes of the full theory.
keep=np.linalg.norm(X,axis=0)>1e-10;X=X[:,keep];w=w[keep];assert min(w)>0
Q=np.column_stack([eigh(d[s])[1][:,-4:] for s in ['P3','P5']]);N,r,theta=d['N'],d['r'],d['theta']; ks=np.arange(N)
c=lambda q:2*r*r*(1-np.cos(q*theta-2*np.pi*ks/N))
print('sourced stiffness minimum, modes',min(w),len(w),'clock min',min(c(1)))
# Independently reproduce entropy worker's zero-energy raw stiffness result.
for label,sqrt,weighted in [('stiffness',False,False),('frequency',True,False),('frequency_field_weights',True,True)]:
    D=w[:,None]+c(1);D=np.sqrt(D) if sqrt else D
    D[np.abs(D-D.min())<1e-10]=D.min()
    weights=1/(2*D) if weighted else np.ones_like(D) # explicitly alternative field convention, not a derived four-leg gain
    a=D.min(); threshold=4*a
    h=np.repeat([18.,16.],1)[:,None]+c(2); h=np.sqrt(h) if sqrt else h
    bare=2*h.mean(axis=1)
    gap=np.min((D-a)[D-a>1e-10]);assert np.all(bare>threshold)
    # Fourier transform of leg propagator at each displacement; subtract minimum before exponentiating.
    # Fourier convention immaterial after conjugate pairing.
    def heat_coeff(t,minimum_only=False):
        coeff=weights*((D-a)<1e-10) if minimum_only else weights*np.exp(-t*(D-a))
        gd=np.einsum('fi,di,gi->dfg',X,np.fft.ifft(coeff,axis=1).T,X,optimize=True)
        A=np.einsum('fa,dfg,gb->dab',Q,gd*gd,Q,optimize=True)
        M=np.array([[np.sum(abs(A[:,4*s:4*s+4,4*j:4*j+4])**2,axis=(1,2))/4 for j in range(2)] for s in range(2)])
        return M
    m0=heat_coeff(0);res=heat_coeff(0,True).sum(axis=2)
    # Independent explicit lowest-shell contraction of the original F_s tensor.
    ids=np.argwhere(D-a<1e-10);assert len(set(ids[:,1]))==1
    Y=X[:,ids[:,0]]*np.sqrt(weights[ids[:,0],ids[:,1]])[None,:]
    B=np.einsum('fa,fi,fj->aij',Q,Y,Y)
    F=np.array([np.einsum('aij,akl->ijkl',B[4*s:4*s+4],B[4*s:4*s+4])/2 for s in range(2)])
    direct=np.einsum('sijkl,tijkl->st',F,F)/N**3
    assert np.max(abs(direct-res))<1e-12
    # Reproduce entropy raw heat and stationary odds in zero momentum at t=1.
    ht=heat_coeff(1).sum(axis=2)*np.exp(-threshold);e,v=eigh(ht);print(label,'t1 PF conditional fraction',v[1,-1]**2,'bare',bare,'threshold',threshold,'gap',gap,'residue',res.tolist())
    if label=='stiffness':assert abs(v[1,-1]**2-2.0032061780128674e-9)<1e-13
    # Resolvent below threshold. Tail bound for difference from lowest projection:
    # operator norm <= ||V||^2 exp(-gap*t), use tmax chosen to make exp(-gap*tmax) tiny.
    tmax=36/gap
    def kernel(t): return heat_coeff(t).sum(axis=2)-res
    # Two fixed nested-resolution quadratures; no repeated large tensor evaluation in root solver.
    from numpy.polynomial.legendre import leggauss
    def grid(order):
        x,y=leggauss(order);edges=np.r_[0.,np.geomspace(.05,tmax,24)]
        ts=np.concatenate([(a+b)/2+(b-a)*x/2 for a,b in zip(edges[:-1],edges[1:])]); ws=np.concatenate([(b-a)*y/2 for a,b in zip(edges[:-1],edges[1:])]); return ts,ws,np.array([kernel(t) for t in ts])
    coarse=grid(12);fine=grid(24)
    def S(delta,deriv=False,eps=1e-10):
        def calc(grid):
            ts,ws,ks=grid; q=ws*np.exp(-delta*ts)*(ts if deriv else 1);return np.einsum('i,ijk->jk',q,ks)
        a0=calc(fine);err=np.max(abs(a0-calc(coarse)));return res/(delta**(2 if deriv else 1))+a0,err
    if label=='stiffness':
        s,err=S(threshold);print('zero-energy self energy',s.tolist(),err)
        assert np.max(abs(s-np.array([[1.401197046511738,4.750892500595217e-6],[4.7508925005953015e-6,0.03781195716718663]])))<2e-9
    for norm in ['raw','unit_contact']:
        # Normalize by the contact-vector norms only in the control; no target.
        W=np.eye(2) if norm=='raw' else np.diag(1/np.sqrt(np.diag(m0[:,:,0])))
        def f(delta):
            s,_=S(delta);return eigh(np.diag(bare-threshold+delta)-W@s@W,eigvals_only=True)[0]
        lo=1e-12;hi=max(1.,np.linalg.norm(m0.sum(axis=2)))
        assert f(lo)<0 and f(hi)>0
        delta=brentq(f,lo,hi,xtol=1e-14,rtol=1e-13);s,err=S(delta,eps=1e-12)
        sch=np.diag(bare-threshold+delta)-W@s@W;val,u=eigh(sch);u=u[:,0];der,derr=S(delta,True,eps=1e-10);z=1/(1+u@W@der@W@u)
        # Ritz upper bound from exactly the threshold contact component only; monotonic in delta.
        trial=brentq(lambda b:eigh(np.diag(bare-threshold+b)-W@res@W/b,eigvals_only=True)[0],lo,hi,xtol=1e-14)
        print(label,norm,'binding',delta,'threshold_trial_binding',trial,'ground_energy',threshold-delta,'bare_history_weight',z,'conditional_P5',u[1]**2,'absolute_P5',z*u[1]**2,'Schur_residual',np.linalg.norm(sch@u),'quad_est',err,derr)
        assert delta>=trial-1e-10 and 0<z<1 and np.linalg.norm(sch@u)<1e-7
        # All nonzero momentum sectors: Fourier coefficient of entrywise nonnegative heat
        # kernel bounded entrywise by zero mode. Verify numerically for selected t, proof in report.
        for t in [0.,.1,1.,10.]:
            m=heat_coeff(t);assert np.max(abs(np.fft.fft(m,axis=2))-m.sum(axis=2)[:,:,None])<1e-10
print('PASS: conditional direct neutral four-leg extension, not native physical quantization')
