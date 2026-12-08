"""Run as: OPENBLAS_NUM_THREADS=1 python covariance.py /tmp/nov7.py.
Conditional neutral symmetric population linear noise, not quantum correlations.
"""
from pathlib import Path
import runpy
globals().update(runpy.run_path(str(Path(__file__).with_name("certificate.py"))))
mobility=C@np.diag(alpha)@C.T+2*Asto@np.diag(beta)@Asto.T
cov=np.linalg.inv(H)/2
res=np.linalg.norm(J@cov+cov@J.T+mobility)/np.linalg.norm(mobility)
print('neutral symmetric Gaussian covariance per inverse volume',cov)
print('neutral symmetric correlation matrix',cov/np.sqrt(np.outer(np.diag(cov),np.diag(cov))))
print('Lyapunov residual',res,'constituent variance',qvec@cov@qvec,'projected noise/2slow',beta.sum()/slow)
assert res<1e-12 and np.linalg.eigvalsh(cov).min()>0
assert abs((qvec@cov@qvec)/(beta.sum()/slow)-1)<1e-12
print('GAUSSIAN COVARIANCE PASS; molecular chaos, thermodynamic limit, not quantum correlation')
