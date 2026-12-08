from joint import *
# Exact Fourier coefficient from Bessel products, independent of sampled angles.
J=Joint(1,1,14,b,True);n=J.flux;R=J.rad[0];diff=n[:,None,:]-n[None,:,:]
W=sum(iv(k,a)*np.prod(iv(abs(diff-k),c*R*R),axis=2) for k in range(-16,17))
# R=1: T0 is diagonal in flux, known explicitly.
t=J.root(np.ones(J.dim)); T=t[:,None]*W*t[None,:]
Tfft=np.column_stack([J.apply(x) for x in np.eye(J.dim)])
print('dense analytic Bessel comparison',np.max(abs(T-Tfft)),np.max(abs(T-Tfft))/np.max(abs(T)),flush=True)
assert np.max(abs(T-Tfft))/np.max(abs(T))<1e-12
for R,L,G in [(2,2,10),(3,2,10),(4,1,10)]:
 J=Joint(R,L,G,b,True);print('refine interacting',R,L,G,J.dim,J.run(),flush=True)
