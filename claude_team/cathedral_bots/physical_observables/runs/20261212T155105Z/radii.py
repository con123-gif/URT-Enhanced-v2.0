"""Numerical instrument conditioning; radii are diagnostic settings, not URT inputs."""
from scipy.special import spherical_jn as j
import numpy as np
# Exact weights from multipoles.py evaluated as doubles.
weights={3:.003705200050929011,7:7.135734789621e-5,4:.0018478311742023976,6:.0002986836051984954}
for k1,k2 in [(1.,2.),(2.,4.),(4.,8.),(6.,10.)]:
 print('radii',k1,k2);total={3:0.,5:0.}
 for l in (3,7,4,6):
  M=np.array([[k*j(l,k,derivative=True),j(l,k)]for k in (k1,k2)])
  inv=np.linalg.inv(M);w=inv[0,:];var=weights[l]*np.dot(w,w);total[3 if l%2 else 5]+=var
  print('l',l,'det',np.linalg.det(M),'condition',np.linalg.cond(M),'radial inverse',w,'var factor',var)
  rng=np.random.default_rng(l);x=rng.normal(size=(2,9))+1j*rng.normal(size=(2,9));assert np.max(abs(inv@(M@x)-x))<1e-10
 print('total per unit face coefficient variance factors',total)
print('PASS; diagnostic only, no noise measurement')
